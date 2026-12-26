# Recht op de baan

In de lucht, op een start- of landingsbaan en bij hoge snelheid blijft het beeld recht vooruit.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-BAAN-01 | In de lucht draait het beeld nooit, op geen enkele hoogte. | changelog 2.4 | `test:tests/test_straight.py::test_in_the_air_the_view_never_turns` |
| V-BAAN-02 | Moet het beeld recht blijven, dan gaat de draai eraf, wat je ook stuurt. | handleiding §4 On the runway | `test:tests/test_straight.py::test_taking_off_in_a_turn_brings_the_view_back` `test:tests/test_straight.py::test_on_the_runway_the_view_stays_straight` |
| V-BAAN-03 | Op een baan blijft het beeld recht, ook stilstaand of langzaam: bij het oplijnen, starten, landen en oversteken. | changelog 2.4 | `test:tests/test_straight.py::test_on_the_runway_the_view_stays_straight` `test:tests/test_straight.py::test_lining_up_and_leaving_the_runway` |
| V-BAAN-04 | 'Op de baan' is: minder dan 30 m naast de middellijn en tot 30 m voorbij het einde. | alleen uit de code | `eigen:check_view_spec.py::test_the_edges_of_a_runway` |
| V-BAAN-05 | Of je op een baan staat wordt elke 0,25 seconde nagekeken. | handleiding §4 Performance | `eigen:check_view_spec.py::test_the_runway_is_checked_every_quarter_second` |
| V-BAAN-06 | Meldt de plugin ACTaxi 'op de baan', dan blijft het beeld ook recht. | alleen uit de code | `test:tests/test_straight.py::test_actaxi_can_also_say_runway` `beslissen:Moet de melding 'op de baan' van de plugin ACTaxi het beeld recht houden? Dat staat in geen handleiding.` |
| V-BAAN-07 | Sneller dan 35 knopen over de grond blijft het beeld recht, ook buiten een baan. | handleiding §5 Settings | `test:tests/test_straight.py::test_at_speed_the_view_stays_straight` |
| V-BAAN-08 | Na de baan of de landing wacht het 2 seconden voor het beeld weer draait. | changelog 2.4 | `test:tests/test_straight.py::test_after_landing_the_view_waits_before_it_turns_again` `test:tests/test_straight.py::test_lining_up_and_leaving_the_runway` |
| V-BAAN-09 | Ook na te hard rijden (boven de snelheidsgrens) wacht het zo lang. | alleen uit de code | `eigen:check_view_spec.py::test_it_also_waits_after_speed` |
| V-BAAN-10 | Waar de banen liggen komt uit de vliegveldgegevens van X-Plane zelf; een veld zonder die gegevens gaat alleen op snelheid. | handleiding §4 On the runway | `test:tests/test_straight.py::test_on_the_runway_the_view_stays_straight` `eigen:check_view_spec.py::test_an_airport_without_data_goes_by_speed` |
| V-BAAN-11 | Eerst Custom Data, anders de standaardgegevens. | alleen uit de code | `test:tests/test_straight.py::test_custom_data_wins_over_the_default_data` |
| V-BAAN-12 | Een baan telt alleen als beide uiteinden in het bestand staan (06 met 24, links hoort bij rechts). | alleen uit de code | `test:tests/test_straight.py::test_a_runway_with_one_end_in_the_file_is_not_used` `test:tests/test_straight.py::test_left_and_right_runway_ends_pair_up` |
| V-BAAN-13 | Een verschoven drempel hoort bij de baan (het bestand geeft die in voeten). | alleen uit de code | `test:tests/test_straight.py::test_the_displaced_threshold_counts_as_runway` |
| V-BAAN-14 | Er wordt gezocht naar velden bij het toestel en op 2500 en 5000 m in 8 richtingen, 1 zoekpunt per beeld, zodat een heliport het echte veld niet verbergt. | alleen uit de code | `eigen:check_view_spec.py::test_the_search_points` `test:tests/test_straight.py::test_a_nearby_heliport_does_not_hide_the_airport` |
| V-BAAN-15 | De lijst met banen wordt op de grond ververst zodra het toestel meer dan 1000 m verplaatst is. | alleen uit de code | `eigen:check_view_spec.py::test_the_runway_list_is_renewed_after_a_kilometre` `test:tests/test_straight.py::test_flying_to_another_airport_reads_its_runways` |

## Hangt af van

- X-Plane's vliegveldgegevens (CIFP).
- ACTaxi alleen als die er is.
