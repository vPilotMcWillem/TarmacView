# V-005 Logbestand bewaart niet de hele sessie

- Segment: TarmacView / Logbestand
- **Status:** reparatie ligt klaar, niet geinstalleerd; wacht op ja
- **Gevonden door:** de automatische test, 26-12-2026

**Wat er gebeurt:**
1. Na "Defaults", of het logbestand uit en weer aan, begint het opnieuw leeg.
2. Terwijl TarmacView wacht op muis of head tracking komt er geen regel per seconde.
3. Een fout in het instellingenvenster staat niet in het logbestand, alleen in Log.txt van X-Plane.

**Hoort zo:** het logbestand bevat de hele sessie, elke seconde een regel, en ook fouten. (Spec nog voorlopig.)
**Aangetoond met:** in `Specs/TarmacView/checks/check_view_spec.py` falen `test_the_log_is_not_wiped_within_a_session`, `test_a_log_line_each_second_while_waiting` en `test_a_window_error_is_in_the_log_file`.
**Oorzaak (bewezen),** `Scripts/TarmacView/modules/tarmacview_core.lua`:
1. regel 60: openen wist het bestand; regel 554 en 635 sluiten het tijdens de sessie.
2. regel 409-413: tijdens het wachten stopt de ronde voor de logregel.
3. regel 661-662: de vensterfout gaat alleen naar Log.txt.

## Plan
- **Kleinste oplossing:** binnen een sessie achteraan bijschrijven; de logregel ook tijdens het wachten schrijven; de vensterfout ook loggen.
- **Blijft gelijk:** de inhoud van de regels; elke nieuwe sessie begint leeg.
- **Risico:** klein; alleen het logbestand.
- **Test:** de drie tests hierboven slagen.

**Open werk:** `V-005.patch`, na `V-002.patch`. Gebouwd, niet geinstalleerd, wacht op ja van de eigenaar.
