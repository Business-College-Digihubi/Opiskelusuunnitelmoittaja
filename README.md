# Opintosuunnitelman muokkaaja

Opettajan työpöytäsovellus Wilman opintosuunnitelman täyttämiseen. Voit esikatsella Excel-pohjan rivejä, hakea nykyiset rivit Wilmasta ja muokata niitä ennen täyttöä. **Sovellus ei tallenna Wilmaan. Tarkistat muutokset ja tallennat ne itse.**

## Asenna

Lataa valmis sovellus [GitHubin julkaisusivulta](https://github.com/Business-College-Digihubi/Opiskelusuunnitelmoittaja/releases/latest). Valitse kohdasta **Assets** oman koneesi paketti, ei **Source code**. Tarvitset Google Chromen. Pythonia ei tarvitse asentaa erikseen.

| Kone | Paketti | Asennus |
| --- | --- | --- |
| Windows 10 tai 11, x64 | `…-windows-x64.zip` | Pura koko ZIP pysyvään kansioon ja käynnistä `OpintosuunnitelmanTayttaja.exe` sieltä. |
| Mac, Apple Silicon | `…-macos-arm64.dmg` | Avaa DMG ja vedä sovellus Ohjelmat-kansioon. |

Jos työkone estää asennuksen tai tietoturvaohjelma varoittaa tiedostosta, pyydä IT-tukea tarkistamaan paketti ja sallittu asennustapa. Älä ohita suojausta tai lisää poikkeuksia itse. Paketoidulle sovellukselle ei ole tässä jakelussa Intel-Mac- tai Linux-latausta.

## Ensimmäinen täyttö

1. Avaa sovellus ja valitse **Käynnistä Chrome**. Kirjaudu Wilmaan sovelluksen avaamassa Chrome-ikkunassa.
2. Avaa oikean opiskelijan **Opintosuunnitelma** muokkaustilaan. Jätä lomake auki.
3. Valitse Excel-pohja, hae nykyiset rivit Wilmasta tai käytä molempia. Tarkista esikatselusta, että mukaan tulevat vain haluamasi rivit.
4. Valitse täyttötapa. **Lisää lomakkeen loppuun** jättää vanhat rivit paikalleen. **Täydennä puuttuvat** lisää vain puuttuviksi tunnistetut rivit. **Korvaa lomakkeen nykyiset rivit** muuttaa nykyistä lomaketta, joten käytä sitä vain, kun haluat korvata suunnitelman.
5. Paina **Täytä lomake** ja tarkista vahvistusikkunasta opiskelijan nimi. Jos nimi ei täsmää, peruuta. Tarkista tulos Wilmassa ennen kuin painat Wilman **Tallenna tiedot**.

Harjoittele ensin keksityillä tiedoilla hyväksytyssä testiympäristössä. Älä lisää GitHubiin opiskelijatietoja, oikeita Excel-aineistoja, kuvakaappauksia Wilmasta tai käyttölokeja.

![Sovelluksen pääikkuna keksityillä esimerkkitiedoilla](docs/kuvat/01-paaikkuna.png)

## Päivitä

Valitse **Ohje → Tarkista päivitykset…**. Valmis sovellus ohjaa lataamaan uuden paketin. Päivitys ei korvaa käyttäjäkansiosi asetuksia eikä Excel-pohjaa. Löydät kansion kohdasta **Tiedosto → Avaa asetuskansio**. Sulje sovellus ennen kuin vaihdat paketin uudempaan.

## Tarvitsetko tarkempia ohjeita?

- [Excel-pohjan sarakkeet](docs/tarkemmat-ohjeet.md#excel-tiedoston-rakenne)
- [Täyttötavat ja esikatselu](docs/tarkemmat-ohjeet.md#käyttö-ikkunassa)
- [Vianetsintä](docs/tarkemmat-ohjeet.md#vianetsintä)
- [Kehitys, testit ja julkaisu](docs/tarkemmat-ohjeet.md#kehittäjille)
