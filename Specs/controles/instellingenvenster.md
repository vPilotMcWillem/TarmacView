# Instellingenvenster

Het venster om alles aan en uit te zetten en bij te stellen.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-SCHERM-01 | Bovenaan staan de huidige stand (mode) en de draaihoek in graden. | handleiding §5 Settings | `test:tests/test_settings_window.py::test_it_shows_the_mode_the_angle_and_the_inputs` |
| V-SCHERM-02 | Er zijn 4 groepen: Turning, Runway, Sources en Camera, en een vinkje Debug log. | handleiding §5 Settings | `test:tests/test_settings_window.py::test_headings_version_and_footer` `test:tests/test_settings_window.py::test_every_setting_is_in_the_window` |
| V-SCHERM-03 | Elke bron en elke beeldsoort heeft een eigen vinkje, net als 'Enabled' en 'Invert direction'. | alleen uit de code | `test:tests/test_settings_window.py::test_every_setting_is_in_the_window` |
| V-SCHERM-04 | Schuifbereiken: curve 0,5 tot 3; volgtijd 0 tot 2 s; dode zone 0 tot 0,3; snelheid 10 tot 100 kt; wachttijd 0 tot 10 s; wijktijd 0,2 tot 5 s; X-Camera Script ID 1 tot 999. | alleen uit de code | `test:tests/test_settings_window.py::test_every_setting_is_in_the_window` |
| V-SCHERM-05 | Een wijziging werkt meteen; 'Save' bewaart de instellingen. | handleiding §5 Settings | `test:tests/test_settings_window.py::test_a_change_works_at_once_and_is_marked` `test:tests/test_settings_file.py::test_a_change_is_not_written_before_save` |
| V-SCHERM-06 | 'Defaults' zet alle instellingen terug naar de standaardwaarden. | handleiding §5 Settings | `test:tests/test_settings_file.py::test_defaults_button_puts_everything_back` |
| V-SCHERM-07 | Zolang er niet bewaarde wijzigingen zijn staat er '(not saved)'. | alleen uit de code | `test:tests/test_settings_window.py::test_a_change_works_at_once_and_is_marked` |
| V-SCHERM-08 | Onder Sources staan de actuele waarden van de 4 bronnen. | alleen uit de code | `test:tests/test_settings_window.py::test_it_shows_the_mode_the_angle_and_the_inputs` |
| V-SCHERM-09 | Het venster gebruikt de kleuren van de Tarmac-huisstijl. | changelog 2.3 | `test:tests/test_settings_window.py::test_house_colours_are_put_back_after_drawing` |
| V-SCHERM-10 | Die kleuren zijn onder meer geel FFB323, blauw 1E8CFF en donkerblauw 16243F. | alleen uit de code | `test:tests/test_settings_window.py::test_house_colours_are_put_back_after_drawing` |
| V-SCHERM-11 | Bij elke groep staat een plaatje, als FlyWithLua plaatjes kan tonen; anders werkt het venster zonder. | changelog 2.3 | `test:tests/test_settings_window.py::test_icons_are_shown_and_cleaned_up` `test:tests/test_settings_window.py::test_without_picture_support_the_window_works` |
| V-SCHERM-12 | Plaatjes zijn 24 pixels; een kapot plaatje wordt overgeslagen. | alleen uit de code | `eigen:check_view_spec.py::test_pictures_are_24_pixels` `test:tests/test_settings_window.py::test_a_broken_picture_is_left_out` |
| V-SCHERM-13 | Onderaan staan in kleine letters de versie (2.4), het copyright en de licentie (MPL 2.0). | changelog 2.4 | `test:tests/test_settings_window.py::test_headings_version_and_footer` |
| V-SCHERM-14 | Het venster is 490 x 815 en er is er maar 1 tegelijk open. | alleen uit de code | `test:tests/test_start_and_menu.py::test_menu_opens_one_window_and_closes_it` |
| V-SCHERM-15 | Gaat het venster stuk, dan toont het de foutmelding, komt die in Log.txt en blijft het beeld draaien. | alleen uit de code | `test:tests/test_settings_window.py::test_a_broken_window_shows_the_error_and_the_view_keeps_turning` |

## Hangt af van

- FlyWithLua met ImGui-vensters.
- Instellingen bewaren.
