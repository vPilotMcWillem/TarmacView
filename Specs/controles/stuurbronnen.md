# Stuurbronnen

Waaraan het script ziet dat je een bocht maakt.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-STUUR-01 | Van de 4 bronnen (richtingsroer, tiller, neuswiel, draaisnelheid) wint de grootste uitslag. | handleiding §4 Steering input | `test:tests/test_control_sources.py::test_the_largest_input_wins` `eigen:check_view_spec.py::test_the_largest_of_the_sources_wins` |
| V-STUUR-02 | Alle 4 bronnen staan standaard aan. | handleiding §5 Settings | `test:tests/test_settings_file.py::test_a_first_start_writes_the_defaults` `test:tests/test_control_sources.py::test_the_tiller_axis_turns_the_view` `test:tests/test_control_sources.py::test_the_nosewheel_angle_turns_the_view` `test:tests/test_control_sources.py::test_the_turning_of_the_aircraft_turns_the_view` |
| V-STUUR-03 | Een uitgezette bron telt niet; de andere blijven werken. | handleiding §5 Settings | `test:tests/test_control_sources.py::test_a_source_that_is_off_is_ignored_and_the_others_still_work` |
| V-STUUR-04 | De uitslag wordt begrensd tussen vol links en vol rechts. | alleen uit de code | `test:tests/test_control_sources.py::test_no_input_goes_past_the_maximum` |
| V-STUUR-05 | Richtingsroer: pedalen, draaistick of iets anders dat in X-Plane als yaw is ingesteld. | handleiding §4 Steering input | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` |
| V-STUUR-06 | Tiller: elke as die in X-Plane op Nosewheel Tiller staat. | handleiding §4 Steering input | `test:tests/test_control_sources.py::test_the_tiller_axis_turns_the_view` |
| V-STUUR-07 | Er worden 500 assen nagekeken; een omgekeerd ingestelde as telt ook omgekeerd. | alleen uit de code | `test:tests/test_control_sources.py::test_the_last_of_500_axes_can_be_the_tiller` `test:tests/test_control_sources.py::test_a_reversed_tiller_counts_reversed` |
| V-STUUR-08 | Draait het neuswiel al (meer dan de dode zone), dan bepaalt het neuswiel de kant; de tiller alleen de grootte. | alleen uit de code | `test:tests/test_control_sources.py::test_a_turning_wheel_decides_the_direction_of_the_tiller` |
| V-STUUR-09 | Neuswiel: de echte wielhoek gedeeld door de grootste stuurhoek van het toestel. | handleiding §4 Steering input | `test:tests/test_control_sources.py::test_the_nosewheel_angle_turns_the_view` |
| V-STUUR-10 | Het neuswiel telt alleen bij een stuurhoek van meer dan 1 graad; alleen stuurbare wielen tellen, en meldt het toestel er geen, dan allemaal. | alleen uit de code | `eigen:check_view_spec.py::test_the_wheel_needs_more_than_one_degree` `test:tests/test_control_sources.py::test_only_steering_wheels_count` `test:tests/test_control_sources.py::test_when_no_wheel_is_marked_as_steering_all_count` |
| V-STUUR-11 | Draaisnelheid: bij 12 graden per seconde telt dat als volle uitslag, ook bij remmen, pushback of een taxi-plugin. | handleiding §4 Steering input | `test:tests/test_control_sources.py::test_the_turning_of_the_aircraft_turns_the_view` |
| V-STUUR-12 | Die draaisnelheid is in te stellen van 3 tot 30 graden per seconde. | handleiding §5 Settings | `test:tests/test_settings_window.py::test_every_setting_is_in_the_window` |
| V-STUUR-13 | Tiller-assen, stuurwielen en stuurhoek worden elke 2 seconden opnieuw gelezen. | handleiding §4 Performance | `eigen:check_view_spec.py::test_axes_are_read_again_every_two_seconds` |

## Hangt af van

- De as-instellingen van X-Plane en de gegevens van het toestel.
