# Opintosuunnitelman täyttäjä

Opettajan työpöytäsovellus Wilman opintosuunnitelman täyttämiseen. Voit esikatsella Excel-pohjan rivejä, hakea nykyiset rivit Wilmasta ja muokata niitä ennen täyttöä. **Sovellus ei tallenna mitään Wilmaan. Sinä tarkistat muutokset ja tallennat ne itse.**

![Sovelluksen pääikkuna: yläpalkissa opiskelijan nimi, vasemmalla vaiheet 1–3, oikealla esikatselu ja täyttö](docs/kuvat/01-paaikkuna.png)

Sovelluksen aiempi nimi oli Opintosuunnitelman muokkaaja. Asetukset ja Excel-pohja säilyvät nimen vaihtuessa.

## Mitä hyötyä tästä on?

- **Samoja rivejä ei tarvitse kirjoittaa käsin jokaiselle opiskelijalle.** Suunnitelman pohja on Excelissä, ja sovellus täyttää rivit Wilmaan.
- **Jokaisen suunnitelman voi silti muokata opiskelijalle sopivaksi.** Voit muuttaa, poistaa, lisätä ja järjestää rivejä ennen täyttöä.
- **Vanhaa suunnitelmaa on helppo päivittää.** Sovellus hakee nykyiset rivit Wilmasta ja lisää tarvittaessa vain ne rivit, jotka puuttuvat.

## Tilanne

<!-- Tämä osio näkyy julkisella sivulla https://business-college-digihubi.github.io/tyokalut/tilanne.html. Päivitä se, kun tilanne muuttuu. Kirjoita rooleja, ei henkilöiden nimiä. -->

- [x] Sovellus on julkaistu Windowsille ja Macille
- [x] Käyttöohje on valmis
- [ ] Kokeile versiota 2.7.0 oikeassa Wilmassa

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
   Sovellus huomaa avoimen opintosuunnitelman itse. Yläpalkissa näkyy, **kenen suunnitelma näytöllä on** ja mistä rivit on haettu. Jos opintosuunnitelma ei ole auki, taulukko ja **Täytä lomake** -nappi ovat harmaita.

   ![Yläpalkissa lukee, ettei opintosuunnitelma ole auki. Taulukko ja täyttönappi ovat harmaita.](docs/kuvat/06-ei-auki.png)

3. Valitse Excel-pohja, hae nykyiset rivit Wilmasta tai käytä molempia. Tarkista esikatselusta, että mukaan tulevat vain haluamasi rivit. Muokkaa solua kaksoisnapsauttamalla ja siirrä riviä raahaamalla.

   ![Esikatselu koko ruudussa: osa riveistä on haettu Wilmasta ja osa Excelistä](docs/kuvat/02-esikatselu-muokattu.png)

4. Valitse täyttötapa. **Lisää lomakkeen loppuun** jättää vanhat rivit paikalleen. **Täydennä puuttuvat** lisää vain puuttuviksi tunnistetut rivit. **Korvaa lomakkeen nykyiset rivit** muuttaa nykyistä lomaketta, joten käytä sitä vain, kun haluat korvata suunnitelman.
5. Paina **Täytä lomake** ja tarkista vahvistusikkunasta opiskelijan nimi. Jos nimi ei täsmää, peruuta. Tarkista tulos Wilmassa ennen kuin painat Wilman **Tallenna tiedot**.

   ![Täyttö käynnissä: edistymispalkki näyttää, montako riviä on täytetty](docs/kuvat/03-taytto.png)

Kuvien tiedot on keksitty.

Harjoittele ensin keksityillä tiedoilla hyväksytyssä testiympäristössä. Älä lisää GitHubiin opiskelijatietoja, oikeita Excel-aineistoja, kuvakaappauksia Wilmasta tai käyttölokeja.

## Päivitä

Valitse **Ohje → Tarkista päivitykset…**. Valmis sovellus ohjaa lataamaan uuden paketin. Päivitys ei korvaa käyttäjäkansiosi asetuksia eikä Excel-pohjaa. Löydät kansion kohdasta **Tiedosto → Avaa asetuskansio**. Sulje sovellus ennen kuin vaihdat paketin uudempaan.

## Tarvitsetko tarkempia ohjeita?

- [Excel-pohjan sarakkeet](docs/tarkemmat-ohjeet.md#excel-tiedoston-rakenne)
- [Täyttötavat ja esikatselu](docs/tarkemmat-ohjeet.md#käyttö-ikkunassa)
- [Vianetsintä](docs/tarkemmat-ohjeet.md#vianetsintä)
- [Kehitys, testit ja julkaisu](docs/tarkemmat-ohjeet.md#kehittäjille)
