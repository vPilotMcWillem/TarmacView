# X-Camera

Met de plugin X-Camera draait het script een gekozen camera in plaats van het gewone beeld.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-XCAM-01 | X-Camera gebruiken staat standaard aan, met Script ID 77. | handleiding §4 Camera | `test:tests/test_xcamera.py::test_the_chosen_camera_is_turned_through_x_camera` `test:tests/test_settings_file.py::test_a_first_start_writes_the_defaults` |
| V-XCAM-02 | Op een camera met het ingestelde Script ID draait het beeld via X-Camera; op een andere camera gewoon. | handleiding §4 Camera | `test:tests/test_xcamera.py::test_the_chosen_camera_is_turned_through_x_camera` `test:tests/test_xcamera.py::test_your_own_script_id` `test:tests/test_xcamera.py::test_another_camera_gets_the_normal_turn` |
| V-XCAM-03 | Op zo'n camera gaat X-Camera voor: het gewone beeld wordt niet ook gedraaid. | alleen uit de code | `test:tests/test_xcamera.py::test_the_chosen_camera_is_turned_through_x_camera` |
| V-XCAM-04 | Ook via X-Camera blijft het beeld in de lucht recht, en 'Enabled' uit geeft X-Camera vrij. | changelog 2.4 | `test:tests/test_xcamera.py::test_in_the_air_x_camera_looks_straight` `test:tests/test_xcamera.py::test_switching_tarmacview_off_releases_x_camera` |
| V-XCAM-05 | Staat het vinkje X-Camera uit, dan gebruikt het script X-Camera niet. | handleiding §4 Camera | `test:tests/test_xcamera.py::test_x_camera_can_be_switched_off` |
| V-XCAM-06 | Zet je het vinkje X-Camera uit terwijl het beeld gedraaid staat, dan gaat de draai uit X-Camera. | handleiding §4 Camera (Off: does not use the offset) | `eigen:check_view_spec.py::test_unticking_x_camera_takes_the_offset_away` `nu:De draai blijft in X-Camera staan.` |
| V-XCAM-07 | Of X-Camera aanwezig is wordt elke 5 seconden nagekeken, dus later laden mag. | handleiding §4 Performance | `test:tests/test_xcamera.py::test_x_camera_that_loads_later_is_found` `eigen:check_view_spec.py::test_x_camera_is_looked_for_every_five_seconds` |

## Hangt af van

- X-Camera (niet verplicht).
- Kijk in de bocht.
- Recht op de baan.
