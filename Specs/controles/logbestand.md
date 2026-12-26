# Logbestand

Een logbestand in de eigen map om problemen uit te zoeken.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-LOG-01 | Het logbestand staat standaard aan; uit betekent dat er niets in geschreven wordt. | handleiding §7 Debug log | `test:tests/test_log.py::test_the_log_starts_with_version_and_date` `test:tests/test_log.py::test_no_file_when_the_log_is_off` |
| V-LOG-02 | Elke sessie begint het logbestand leeg. | handleiding §7 Debug log | `test:tests/test_log.py::test_every_session_starts_a_fresh_log` |
| V-LOG-03 | Bovenaan staan versie, datum en tijd. | alleen uit de code | `test:tests/test_log.py::test_the_log_starts_with_version_and_date` |
| V-LOG-04 | Binnen 1 sessie wordt het logbestand niet gewist, ook niet na 'Defaults' of uit en weer aan. | handleiding §7 Debug log (fresh every session) | `eigen:check_view_spec.py::test_the_log_is_not_wiped_within_a_session` `nu:Na 'Defaults' of log uit en weer aan begint het bestand opnieuw leeg.` |
| V-LOG-05 | Elke seconde komt er een regel met stand, stuurwaarden, snelheid, op de grond, reden voor recht en draaihoek. | handleiding §7 Debug log | `test:tests/test_log.py::test_one_line_a_second_with_what_happens` |
| V-LOG-06 | Die regel komt ook terwijl het script wijkt voor muis of head tracking. | handleiding §7 Debug log (every second) | `eigen:check_view_spec.py::test_a_log_line_each_second_while_waiting` `nu:Tijdens het wijken komt er geen regel per seconde.` |
| V-LOG-07 | Elke wisseling van stand (mode) komt erin. | handleiding §7 Debug log | `test:tests/test_log.py::test_changes_of_mode_and_reason_are_logged` |
| V-LOG-08 | Elke wisseling van de reden om recht te blijven komt erin. | alleen uit de code | `test:tests/test_log.py::test_changes_of_mode_and_reason_are_logged` |
| V-LOG-09 | Het aantal gevonden tiller-assen en stuurwielen komt erin. | handleiding §7 Debug log | `test:tests/test_log.py::test_changes_of_mode_and_reason_are_logged` |
| V-LOG-10 | Ook het aantal gevonden banen komt erin. | alleen uit de code | `test:tests/test_straight.py::test_flying_to_another_airport_reads_its_runways` |
| V-LOG-11 | Het vinkje in het venster zet het log meteen aan of sluit het bestand. | alleen uit de code | `test:tests/test_log.py::test_the_checkbox_stops_and_starts_the_log` |
| V-LOG-12 | Een fout in het venster komt ook in het logbestand. | handleiding §7 Debug log (errors) | `eigen:check_view_spec.py::test_a_window_error_is_in_the_log_file` `nu:Een vensterfout komt alleen in Log.txt van X-Plane, niet in het logbestand.` |

## Hangt af van

- Instellingen bewaren.
