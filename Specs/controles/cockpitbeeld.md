# Gewoon cockpitbeeld en VR

Zonder X-Camera draait het script het standaard 3D-cockpitbeeld van X-Plane.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-BEELD-01 | Het gewone 3D-cockpitbeeld draaien staat standaard aan en werkt zonder instellen; het vinkje uit zet het uit. | handleiding §4 Camera | `test:tests/test_look_into_turn.py::test_the_view_turns_with_the_steering` `test:tests/test_cockpit_views.py::test_the_standard_view_can_be_switched_off` |
| V-BEELD-02 | Dat draaien gebeurt alleen in het 3D-cockpitbeeld, niet in een buitenbeeld. | alleen uit de code | `test:tests/test_cockpit_views.py::test_other_views_are_not_touched` |
| V-BEELD-03 | Het script telt alleen zijn eigen draai bij jouw kijkrichting op en haalt die er ook weer af. | handleiding §4 Camera | `test:tests/test_look_into_turn.py::test_straightening_puts_the_view_back_exactly` `test:tests/test_look_into_turn.py::test_turning_past_north_of_the_head_works` |
| V-BEELD-04 | Het beeld wordt alleen aangeraakt als er gedraaid wordt; muis, toetsen en head tracking werken verder gewoon. | changelog 2.1 | `test:tests/test_look_into_turn.py::test_after_straightening_the_view_is_left_alone` `test:tests/test_start_and_menu.py::test_a_parked_aircraft_keeps_the_view_as_it_is` `test:tests/test_cockpit_views.py::test_continuous_head_tracking_is_never_overruled` |
| V-BEELD-05 | Beweegt iets anders het hoofd (muis, head tracking), dan wijkt het script meteen even en draait daarna verder vanaf die nieuwe stand. | handleiding §4 Camera | `test:tests/test_cockpit_views.py::test_the_mouse_takes_over_and_tarmacview_waits` `eigen:check_view_spec.py::test_it_backs_off_for_a_head_move_while_looking_straight` `nu:Het script wijkt alleen als het zelf al gedraaid had; staat het recht, dan merkt het muis of head tracking niet op.` |
| V-BEELD-06 | Heeft muis of head tracking het beeld verzet, dan is die nieuwe stand het uitgangspunt: daar draait het weer vanaf en naar terug. | handleiding §4 Camera (turns again from that new position) | `test:tests/test_cockpit_views.py::test_the_mouse_takes_over_and_tarmacview_waits` |
| V-BEELD-07 | Het wijken duurt 1 seconde. | handleiding §5 Settings | `test:tests/test_cockpit_views.py::test_the_mouse_takes_over_and_tarmacview_waits` `test:tests/test_cockpit_views.py::test_how_long_it_waits_can_be_set` |
| V-BEELD-08 | Zet je het vinkje 'Standard 3D cockpit view' uit terwijl het beeld gedraaid staat, dan haalt het script zijn draai er weer af. | handleiding §4 Camera (takes it away again) | `eigen:check_view_spec.py::test_switching_the_standard_view_off_takes_the_turn_away` `nu:Het script vergeet zijn draai en het beeld blijft scheef staan.` |
| V-BEELD-09 | In een ander beeld (buiten, 2D) doet het niets; terug in de cockpit draait het verder vanaf de stand die het dan aantreft. | handleiding §4 Camera (switching views: turns again from that new position) | `test:tests/test_cockpit_views.py::test_other_views_are_not_touched` `eigen:check_view_spec.py::test_after_another_view_it_turns_from_what_it_finds` |
| V-BEELD-10 | In VR draait het standaard niet; aanzetten kan met 'Also in VR'. | changelog 2.2 | `test:tests/test_cockpit_views.py::test_other_views_are_not_touched` `test:tests/test_cockpit_views.py::test_vr_turns_when_asked` |
| V-BEELD-11 | Staat 'Also in VR' uit, dan draait het beeld in VR ook met X-Camera niet. | handleiding §7 (VR is off by default) | `eigen:check_view_spec.py::test_no_turn_in_vr_with_x_camera_unless_asked` `nu:Met X-Camera draait het beeld ook in VR, ook als 'Also in VR' uit staat.` |
| V-BEELD-12 | Staat VR aan, dan wijkt het niet voor hoofdbewegingen, want de bril beweegt altijd. | alleen uit de code | `test:tests/test_cockpit_views.py::test_in_vr_a_moving_head_does_not_stop_the_turn` |

## Hangt af van

- Kijk in de bocht.
- Recht op de baan.
