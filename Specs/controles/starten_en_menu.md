# Starten en menu

Het script start vanzelf met FlyWithLua en heeft een menu-item en een toets-opdracht voor het venster.

Modules: `Scripts/TarmacView.lua` `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-START-01 | Het kleine startbestand in de map Scripts laadt het eigenlijke script uit de submap. | changelog 2.1 | `test:tests/test_start_and_menu.py::test_starts_quietly_and_offers_menu_and_command` |
| V-START-02 | Lukt het laden niet, dan komt de fout in Log.txt van X-Plane en blijft FlyWithLua draaien. | alleen uit de code | `test:tests/test_start_and_menu.py::test_a_missing_script_is_reported_in_log_txt` |
| V-START-03 | Het script rekent bij elk beeld (frame) opnieuw. | alleen uit de code | `test:tests/test_start_and_menu.py::test_starts_quietly_and_offers_menu_and_command` |
| V-START-04 | In FlyWithLua Macros staat het item 'settings' dat het venster opent. | handleiding §3 Open the settings | `test:tests/test_start_and_menu.py::test_starts_quietly_and_offers_menu_and_command` `test:tests/test_start_and_menu.py::test_menu_opens_one_window_and_closes_it` |
| V-START-05 | Dat menu-item staat bij het starten uit; uitzetten sluit het venster. | alleen uit de code | `test:tests/test_start_and_menu.py::test_starts_quietly_and_offers_menu_and_command` `test:tests/test_start_and_menu.py::test_menu_opens_one_window_and_closes_it` |
| V-START-06 | Er is een opdracht toggle_settings voor een toets of knop: venster open wordt dicht, dicht wordt open. | handleiding §3 Open the settings | `test:tests/test_start_and_menu.py::test_command_switches_the_window_on_and_off` |
| V-START-07 | Een fout tijdens het rekenen komt in Log.txt van X-Plane en in het logbestand. | handleiding §7 Debug log | `test:tests/test_start_and_menu.py::test_an_error_while_running_is_reported_once` |
| V-START-08 | Zo'n fout wordt 1 keer gemeld, ook in het logbestand als dat uit staat; gaat de fout over, dan draait het script weer. | alleen uit de code | `test:tests/test_start_and_menu.py::test_an_error_while_running_is_reported_once` `test:tests/test_start_and_menu.py::test_it_keeps_working_after_an_error_has_passed` |

## Hangt af van

- X-Plane 12 met FlyWithLua NG.
