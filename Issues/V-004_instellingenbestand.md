# V-004 Instellingenbestand: onmogelijke getallen en twee ontbrekende regels

- Segment: TarmacView / Instellingen
- **Status:** plan klaar
- **Gevonden door:** het nalopen van de spec, 26-12-2026

**Wat er gebeurt:**
1. Zet je met de hand een onmogelijk getal in het bestand (bijvoorbeeld een draaisnelheid van 100, terwijl de handleiding 3 tot 30 noemt), dan wordt het gewoon gebruikt. Alleen de grootste hoek wordt begrensd.
2. Het meegeleverde bestand mist de twee regels voor de draaisnelheid (`use_turn`, `turn_full_dps`), die de handleiding wel noemt. Ze staan er pas in na een keer bewaren.

**Hoort zo:** nog niet vastgelegd (twee keuzes).
**Aangetoond met:** `Scripts/TarmacView/modules/tarmacview_core.lua` regel 104 (alleen de grootste hoek wordt begrensd); `Scripts/TarmacView/TarmacView.ini` (de twee regels ontbreken).

## Plan
- **Advies:** (1) elk getal bij het lezen begrenzen tot het bereik van zijn schuif. (2) de twee regels aan het meegeleverde bestand toevoegen.
- **Blijft gelijk:** het venster en eigen instellingen binnen de grenzen; een update overschrijft het eigen bestand niet.
- **Risico:** wie bewust buiten het bereik ging, krijgt de grens.
- **Test:** een onzinwaarde wordt begrensd; het meegeleverde bestand bevat alle instellingen.

**Nog te beslissen (2):** of een onmogelijk getal in het instellingenbestand begrensd moet worden; of het meegeleverde bestand alle instellingen moet bevatten.
