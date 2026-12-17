"""Kevyt tarkistus: onko opintosuunnitelmalomake auki Chromessa ja kenen se on.

Pääikkuna kysyy tätä parin sekunnin välein, joten tarkistus ei saa vaikuttaa Wilmaan mitenkään.
Siksi tässä ei käytetä Playwrightia: se kytkeytyisi jokaiseen välilehteen ja kuittaisi sivun
omat vahvistusikkunat käyttäjän puolesta. Välilehdeltä vain luetaan yhdellä
``Runtime.evaluate``-kutsulla, löytyykö lomakkeen taulukko ja mikä nimi leivänmurupolussa on.
Ennen täyttöä ja lukua lomake haetaan yhä Playwrightilla (``browser.find_form_page``), joka
ratkaisee.
"""

from __future__ import annotations

import base64
import json
import logging
import os
import re
import socket
import struct
import urllib.error
import urllib.request
from dataclasses import dataclass
from enum import Enum
from typing import Any
from urllib.parse import urlsplit

from .browser import STUDENT_LINK, cdp_url
from .config import BrowserConfig

log = logging.getLogger("suunnitelmoittaja.formwatch")

HOST = "127.0.0.1"
MAX_MESSAGE = 1_000_000  # vastaus on muutama sata tavua; suurempi on virhe
_HAS_TEXT = re.compile(r""":has-text\(\s*(["'])(.*?)\1\s*\)""")


class FormStatus(Enum):
    NO_CHROME = "no_chrome"  # Chrome ei vastaa
    NO_FORM = "no_form"  # Chrome on auki, mutta lomaketta ei ole millään välilehdellä
    OPEN = "open"
    UNKNOWN = "unknown"  # ei voitu päätellä; käyttöä ei estetä


@dataclass(frozen=True, slots=True)
class FormState:
    status: FormStatus
    students: tuple[str, ...] = ()  # auki olevien lomakkeiden opiskelijat, kukin kerran

    @property
    def student(self) -> str:
        return self.students[0] if self.students else ""

    @property
    def can_fill(self) -> bool:
        return self.status in (FormStatus.OPEN, FormStatus.UNKNOWN)


def check_form(cfg: BrowserConfig, form_selector: str, *, timeout_s: float = 1.5) -> FormState:
    """Käy välilehdet läpi ja kerro, onko lomake auki ja kenen."""
    try:
        with urllib.request.urlopen(f"{cdp_url(cfg)}/json/list", timeout=timeout_s) as resp:
            targets = json.load(resp)
    except (urllib.error.URLError, OSError, ValueError):
        return FormState(FormStatus.NO_CHROME)

    script = _script(form_selector)
    found = False
    unsure = False
    students: list[str] = []
    for target in targets if isinstance(targets, list) else []:
        url = str(target.get("url", ""))
        if target.get("type") != "page" or not url.startswith(("http://", "https://", "file://")):
            continue
        if cfg.page_url_contains and cfg.page_url_contains not in url:
            continue
        try:
            result = _evaluate(
                cfg.remote_debugging_port,
                str(target.get("webSocketDebuggerUrl", "")),
                script,
                timeout_s=timeout_s,
            )
        except (OSError, ValueError, struct.error) as exc:
            # Osoitetta ei kirjata: siinä on opiskelijan tunnus
            log.debug("Välilehteä ei voitu tarkistaa: %s", type(exc).__name__)
            unsure = True
            continue
        is_open = result.get("open")
        if is_open is None:
            unsure = True
        if not (is_open or cfg.page_url_contains):
            continue
        found = True
        name = " ".join(str(result.get("student", "")).split())
        if name and name not in students:
            students.append(name)
    if found:
        return FormState(FormStatus.OPEN, tuple(students))
    return FormState(FormStatus.UNKNOWN if unsure else FormStatus.NO_FORM)


def _script(form_selector: str) -> str:
    """JavaScript, joka vastaa Playwrightin valitsinta. ``:has-text("…")`` ei ole CSS:ää, joten
    teksti etsitään erikseen taulukosta. Jos valitsin ei muutenkaan ole CSS:ää, open = null."""
    texts = [m.group(2) for m in _HAS_TEXT.finditer(form_selector)]
    css = _HAS_TEXT.sub("", form_selector)
    return f"""(() => {{
      const norm = (s) => (s || '').replace(/\\s+/g, ' ').toLowerCase();
      const link = document.querySelector({json.dumps(STUDENT_LINK)});
      const student = link ? (link.innerText || '').trim() : '';
      let found;
      try {{ found = [...document.querySelectorAll({json.dumps(css)})]; }}
      catch (e) {{ return JSON.stringify({{open: null, student}}); }}
      const texts = {json.dumps(texts)}.map(norm);
      const open = found.some((el) => {{
        const all = norm((el.closest('table') || el).textContent);
        return texts.every((t) => all.includes(t));
      }});
      return JSON.stringify({{open, student}});
    }})()"""


def _evaluate(port: int, ws_url: str, script: str, *, timeout_s: float) -> dict[str, Any]:
    """Aja lukeva lauseke yhdellä välilehdellä. Yhteys avataan vain omaan koneeseen."""
    path = urlsplit(ws_url).path
    if not path.startswith("/devtools/page/"):
        raise ValueError("välilehdellä ei ole yhteysosoitetta")
    with socket.create_connection((HOST, port), timeout=timeout_s) as sock:
        sock.settimeout(timeout_s)
        _handshake(sock, port, path)
        params = {"expression": script, "returnByValue": True, "timeout": int(timeout_s * 1000)}
        request = {"id": 1, "method": "Runtime.evaluate", "params": params}
        _send_text(sock, json.dumps(request))
        for _ in range(50):
            message = json.loads(_receive_text(sock))
            if message.get("id") == 1:
                value = message.get("result", {}).get("result", {}).get("value")
                parsed = json.loads(value) if isinstance(value, str) else {}
                return parsed if isinstance(parsed, dict) else {}
    raise ValueError("välilehti ei vastannut")


# --- WebSocket (RFC 6455) siltä osin kuin yksi pyyntö ja vastaus tarvitsevat ---------------------


def _handshake(sock: socket.socket, port: int, path: str) -> None:
    key = base64.b64encode(os.urandom(16)).decode()
    sock.sendall(
        (
            f"GET {path} HTTP/1.1\r\nHost: {HOST}:{port}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        ).encode()
    )
    head = b""
    while not head.endswith(b"\r\n\r\n"):  # tavu kerrallaan, ettei ensimmäistä viestiä lueta tähän
        head += _read(sock, 1)
        if len(head) > 8192:
            raise ValueError("liian pitkä vastaus")
    if b" 101 " not in head.split(b"\r\n", 1)[0]:
        raise ValueError("Chrome ei avannut yhteyttä")


def _send_text(sock: socket.socket, text: str) -> None:
    data = text.encode()
    mask = os.urandom(4)
    if len(data) < 126:
        size = struct.pack("!B", 0x80 | len(data))
    elif len(data) < 65536:
        size = struct.pack("!BH", 0x80 | 126, len(data))
    else:
        size = struct.pack("!BQ", 0x80 | 127, len(data))
    body = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    sock.sendall(b"\x81" + size + mask + body)


def _receive_text(sock: socket.socket) -> str:
    parts = b""
    while True:
        first, second = _read(sock, 2)
        size = second & 0x7F
        if size == 126:
            (size,) = struct.unpack("!H", _read(sock, 2))
        elif size == 127:
            (size,) = struct.unpack("!Q", _read(sock, 8))
        if size + len(parts) > MAX_MESSAGE:
            raise ValueError("liian suuri viesti")
        data = _read(sock, size)
        opcode = first & 0x0F
        if opcode == 0x8:
            raise ValueError("Chrome sulki yhteyden")
        if opcode in (0x0, 0x1):  # teksti ja sen jatko; ping ja pong ohitetaan
            parts += data
            if first & 0x80:
                return parts.decode()


def _read(sock: socket.socket, size: int) -> bytes:
    data = b""
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise ValueError("yhteys katkesi")
        data += chunk
    return data
