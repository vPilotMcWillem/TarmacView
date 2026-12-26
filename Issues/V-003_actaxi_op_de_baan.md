# V-003 Nog te beslissen: ACTaxi-melding "op de baan"

- Segment: TarmacView / Recht op de baan
- **Status:** plan klaar
- **Gevonden door:** het nalopen van de spec, 26-12-2026

**Wat er gebeurt:** meldt de add-on ACTaxi dat je op een baan staat, dan blijft het beeld ook recht. Dat staat niet in de handleiding.
**Hoort zo:** nog niet vastgelegd.
**Aangetoond met:** `Scripts/TarmacView/modules/tarmacview_core.lua` regel 334, en `tests/test_straight.py::test_actaxi_can_also_say_runway` (slaagt).

## Plan
- **Advies:** zo houden (het maakt "recht op de baan" alleen zekerder) en er een zin over in de handleiding zetten.
- **Blijft gelijk:** het gedrag van TarmacView.
- **Risico:** meldt ACTaxi ten onrechte "op de baan", dan kijkt je beeld niet mee.
- **Test:** bestaat al.

**Nog te beslissen (1):** of de melding 'op de baan' van de add-on ACTaxi het beeld ook recht moet houden.
