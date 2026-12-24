# Trio TEST: experimentele Watch Mode

Niet voor productie. Niet aansluiten op een actieve pomp.

- Basis: `kristinkand/Trio`, `tester/watchmode`, commit `eeec408` (22 december 2026).
- Eigen app-id `triowatchtest`, eigen app group, naam Trio TEST. Geen overlap met de productie-app.
- Alle oorspronkelijke workflows zijn verwijderd: geen planning, synchronisatie of intrekken van certificaten.
- Therapie-instellingen, algoritme en waarschuwingen zijn ongewijzigd.
- `release-prep/testflight.yml` kan niet draaien zolang het buiten `.github/workflows` staat.
