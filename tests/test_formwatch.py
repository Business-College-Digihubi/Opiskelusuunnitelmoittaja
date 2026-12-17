"""Onko opintosuunnitelma auki Chromessa ja kenen: oikea Chromium ja lomakkeen rakennekopio."""

from __future__ import annotations

import subprocess
import threading
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

from opiskelusuunnitelmoittaja.browser import is_chrome_listening
from opiskelusuunnitelmoittaja.config import BrowserConfig
from opiskelusuunnitelmoittaja.formwatch import FormState, FormStatus, _script, check_form
from test_browser import (
    FIXTURES,
    FORM,
    _chrome_executable,
    _free_port,
    _Handler,
    _in_thread,
    _wait,
)


def _open(cfg: BrowserConfig, url: str) -> None:
    request = urllib.request.Request(
        f"http://127.0.0.1:{cfg.remote_debugging_port}/json/new?{url}", method="PUT"
    )
    urllib.request.urlopen(request, timeout=5).close()


@pytest.fixture
def chrome(tmp_path: Path):
    """Chrome, jossa on auki Wilman etusivu, sekä palvelin testilomakkeille."""
    executable = _in_thread(_chrome_executable)
    if not Path(executable).exists():
        pytest.skip(f"Chromea ei löydy: {executable}")
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Handler, directory=str(FIXTURES)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    cfg = BrowserConfig(remote_debugging_port=_free_port(), user_data_dir=str(tmp_path / "p"))
    base = f"http://127.0.0.1:{server.server_port}"
    process = subprocess.Popen(
        [
            executable,
            "--headless=new",
            "--no-sandbox",  # CI:n Ubuntu estää Chromen hiekkalaatikon; vain paikallinen testisivu
            "--no-first-run",
            "--no-default-browser-check",
            f"--remote-debugging-port={cfg.remote_debugging_port}",
            f"--user-data-dir={cfg.user_data_dir}",
            f"{base}/",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        _wait(lambda: is_chrome_listening(cfg), "käynnistynyt")
        yield cfg, base
    finally:
        process.terminate()
        process.wait(10)
        server.shutdown()


def test_chrome_not_running() -> None:
    cfg = BrowserConfig(remote_debugging_port=_free_port())
    assert check_form(cfg, FORM, timeout_s=0.5) == FormState(FormStatus.NO_CHROME)


def test_form_found_with_student_name(chrome: tuple[BrowserConfig, str]) -> None:
    cfg, base = chrome
    _wait(lambda: check_form(cfg, FORM).status is FormStatus.NO_FORM, "avannut etusivua")
    assert not check_form(cfg, FORM).can_fill

    _open(cfg, f"{base}/wilma-lomake.html")
    _wait(lambda: check_form(cfg, FORM).status is FormStatus.OPEN, "avannut lomaketta")
    state = check_form(cfg, FORM)
    assert state.can_fill and state.students == ("Testi Oppilas",)
    # Taulukko löytyy otsikon tekstillä; toisella tekstillä sitä ei ole
    other = FORM.replace("Osaamistavoite", "Jotain muuta")
    assert check_form(cfg, other).status is FormStatus.NO_FORM


def test_open_dialog_is_left_to_the_user(chrome: tuple[BrowserConfig, str]) -> None:
    """Sivun oma vahvistusikkuna ei saa sulkeutua tarkistuksesta; tila on silloin tuntematon."""
    cfg, base = chrome
    _open(cfg, f"{base}/vahvistus.html")
    _wait(lambda: "/vahvistus.html" in _Handler.requested, "avannut vahvistusta")
    _wait(
        lambda: check_form(cfg, FORM, timeout_s=0.5).status is FormStatus.UNKNOWN,
        "näyttänyt vahvistusta",
    )
    assert check_form(cfg, FORM, timeout_s=0.5) == FormState(FormStatus.UNKNOWN)
    assert "/vahvistus-suljettu" not in _Handler.requested


def test_selector_that_is_not_css_does_not_block_use() -> None:
    script = _script("xpath=//table")
    assert "open: null" in script
    assert FormState(FormStatus.UNKNOWN).can_fill
