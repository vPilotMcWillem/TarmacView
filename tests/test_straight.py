"""In the air, on a runway and at speed the view looks straight ahead."""
import pytest

from conftest import turn
from sim import ACTAXI, GROUND, offset, runway_line

LAT, LON = 52.0, 4.0
LENGTH = 2000


def runway(displaced_ft=0, names=("09", "27")):
    """An east-west runway of 2 km that starts at (LAT, LON)."""
    return [runway_line(names[0], LAT, LON, displaced_ft),
            runway_line(names[1], *offset(LAT, LON, east=LENGTH))]


def at(sim, north=0, east=1000):
    sim.place(*offset(LAT, LON, north, east))
    sim.run(4)                       # look up the airports, then decide
    return turn(sim)


@pytest.fixture
def field(quick):
    quick.airport("EHXX", *offset(LAT, LON, north=300, east=1000), runways=runway())
    return quick


def test_in_the_air_the_view_never_turns(quick):
    quick.set(GROUND, 0)
    assert turn(quick, seconds=10) == 0 and quick.writes() == []


def test_taking_off_in_a_turn_brings_the_view_back(quick):
    assert turn(quick) == pytest.approx(15)
    quick.set(GROUND, 0)
    quick.run(0.2)
    assert quick.heading == pytest.approx(0)


@pytest.mark.parametrize("delay, settings", [(2, {}), (5, {"back_delay_s": 5})])
def test_after_landing_the_view_waits_before_it_turns_again(new_sim, delay, settings):
    new_sim.settings(smooth_sec=0, **settings)
    quick = new_sim.load()
    quick.set(GROUND, 0)
    turn(quick)
    quick.set(GROUND, 1)
    quick.run(delay - 0.3)
    assert quick.heading == 0
    quick.run(0.6)
    assert quick.heading == pytest.approx(15)


@pytest.mark.parametrize("north, east", [
    (0, 1000), (20, 1000), (-20, 1000),      # on it, also 20 m beside the centre line
    (0, -20), (0, LENGTH + 20)])             # 20 m past either end
def test_on_the_runway_the_view_stays_straight(field, north, east):
    assert at(field, north, east) == 0


@pytest.mark.parametrize("north, east", [
    (40, 1000), (-40, 1000), (0, -100), (0, LENGTH + 100), (200, 500)])
def test_beside_the_runway_the_view_turns(field, north, east):
    assert at(field, north, east) == pytest.approx(15)


def test_lining_up_and_leaving_the_runway(field):
    assert at(field, north=100) == pytest.approx(15)
    field.place(*offset(LAT, LON, east=1000))
    field.run(0.5)
    assert field.heading == pytest.approx(0)
    field.place(*offset(LAT, LON, north=100, east=1000))
    field.run(1.5)
    assert field.heading == 0
    field.run(1.5)
    assert field.heading == pytest.approx(15)


def test_the_displaced_threshold_counts_as_runway(quick):
    quick.airport("EHXX", LAT, LON, runways=runway(displaced_ft=1000))      # 305 m
    assert at(quick, east=-300) == 0
    assert at(quick, east=-400) == pytest.approx(15)


@pytest.mark.parametrize("names", [("18L", "36R"), ("18R", "36L"), ("18C", "36C"), ("18", "36")])
def test_left_and_right_runway_ends_pair_up(quick, names):
    quick.airport("EHXX", LAT, LON, runways=runway(names=names))
    assert at(quick) == 0


def test_a_runway_with_one_end_in_the_file_is_not_used(quick):
    quick.airport("EHXX", LAT, LON, runways=runway()[:1])
    assert at(quick) == pytest.approx(15)


def test_custom_data_wins_over_the_default_data(quick):
    quick.airport("EHXX", LAT, LON, runways=runway())
    far = [runway_line("09", *offset(LAT, LON, north=800)),
           runway_line("27", *offset(LAT, LON, north=800, east=LENGTH))]
    quick.cifp("EHXX", far, folder="Custom Data/CIFP")
    assert at(quick, north=800) == 0
    assert at(quick, north=0) == pytest.approx(15)


def test_a_nearby_heliport_does_not_hide_the_airport(quick):
    quick.airport("EHHP", *offset(LAT, LON, east=1000))                      # no runway file
    quick.airport("EHXX", *offset(LAT, LON, north=2500, east=1000), runways=runway())
    assert at(quick) == 0


def test_flying_to_another_airport_reads_its_runways(field):
    there = (50.0, 8.0)
    field.airport("EDXX", *there, runways=[
        runway_line("09", *there), runway_line("27", *offset(*there, east=LENGTH))])
    assert at(field) == 0
    field.place(*offset(*there, east=1000))
    field.run(5)
    assert field.heading == 0 and "runways around the aircraft: 1" in field.log
    field.place(*offset(*there, north=200, east=1000))
    field.run(3)
    assert field.heading == pytest.approx(15)


def test_runways_work_west_and_south_of_zero(quick):
    lat, lon = -33.9, -70.7
    quick.airport("SCXX", lat, lon, runways=[
        runway_line("09", lat, lon), runway_line("27", *offset(lat, lon, east=LENGTH))])
    quick.place(*offset(lat, lon, east=1000))
    quick.run(4)
    assert turn(quick) == 0


@pytest.mark.parametrize("knots, limit, angle", [
    (34, None, 15), (36, None, 0), (20, 15, 0), (50, 60, 15)])
def test_at_speed_the_view_stays_straight(new_sim, knots, limit, angle):
    new_sim.settings(smooth_sec=0, **({} if limit is None else {"runway_kt": limit}))
    quick = new_sim.load()
    quick.speed(knots)
    assert turn(quick) == pytest.approx(angle)


def test_actaxi_can_also_say_runway(quick):
    quick.other_plugin(ACTAXI)
    quick.set(ACTAXI, 1)
    assert turn(quick) == 0
    quick.set(ACTAXI, 0)
    quick.run(3)
    assert quick.heading == pytest.approx(15)


def test_the_log_names_the_runway(field):
    at(field)
    assert "-> EHXX 09" in field.log or "-> EHXX 27" in field.log
