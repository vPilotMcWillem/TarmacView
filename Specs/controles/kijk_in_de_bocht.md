# Kijk in de bocht

Tijdens het taxiën draait het cockpitbeeld mee naar de kant waarheen je stuurt.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-BOCHT-01 | Bij volle uitslag draait het beeld standaard 15 graden. | handleiding §4 How it works | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` |
| V-BOCHT-02 | De grootste hoek is in te stellen van 0 tot 35 graden. | handleiding §5 Settings | `test:tests/test_look_into_turn.py::test_the_settings_shape_the_angle` `test:tests/test_settings_window.py::test_every_setting_is_in_the_window` |
| V-BOCHT-03 | Stuuruitslag van 0,04 (4%) of kleiner telt niet; het beeld blijft recht. | handleiding §5 Settings | `test:tests/test_look_into_turn.py::test_a_small_wobble_is_ignored` `test:tests/test_look_into_turn.py::test_just_outside_the_deadzone_counts` |
| V-BOCHT-04 | Curve staat standaard op 1 (recht evenredig); hoger is rustiger rond het midden. | handleiding §5 Settings | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` `test:tests/test_look_into_turn.py::test_the_settings_shape_the_angle` |
| V-BOCHT-05 | Het beeld draait met de bocht mee. | handleiding §4 (view turns with the turn) | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` |
| V-BOCHT-06 | 'Invert direction' (standaard uit) keert de draairichting om. | handleiding §5 Settings | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` `test:tests/test_look_into_turn.py::test_the_settings_shape_the_angle` |
| V-BOCHT-07 | Het beeld volgt vloeiend met een volgtijd van 0,35 seconde; hoger is trager. | handleiding §5 Settings | `test:tests/test_look_into_turn.py::test_the_view_follows_smoothly_by_default` `eigen:check_view_spec.py::test_follow_time` |
| V-BOCHT-08 | Volgtijd 0 volgt direct; na een hapering springt het beeld niet. | alleen uit de code | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` `test:tests/test_look_into_turn.py::test_a_stutter_does_not_make_the_view_jump` |
| V-BOCHT-09 | Stuur je weer recht, dan staat het beeld weer precies zoals je het had. | handleiding §4 Camera (takes it away again) | `test:tests/test_look_into_turn.py::test_straightening_puts_the_view_back_exactly` |
| V-BOCHT-10 | De hoofdschakelaar 'Enabled' staat standaard aan; uit betekent dat er niet meer gedraaid wordt. | handleiding §5 Settings | `test:tests/test_switched_off.py::test_nothing_happens_when_switched_off` `test:tests/test_switched_off.py::test_switching_on_again_works` `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` |
| V-BOCHT-11 | Zet je 'Enabled' uit terwijl het beeld gedraaid staat, dan haalt het script zijn draai er weer af (gewoon beeld en X-Camera). | handleiding §4 Camera (takes it away again) | `eigen:check_view_spec.py::test_switching_off_during_a_turn_takes_the_turn_away` `nu:De X-Camera-draai gaat naar 0, maar in het gewone cockpitbeeld blijft het beeld scheef staan.` |

## Hangt af van

- Stuurbronnen.
- Recht op de baan.
- Cockpitbeeld of X-Camera.
