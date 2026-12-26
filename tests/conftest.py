import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from sim import Sim, YAW      # noqa: E402


@pytest.fixture
def new_sim(tmp_path):
    """An installed, not yet started TarmacView in its own temporary folder."""
    return Sim(tmp_path)


@pytest.fixture
def sim(new_sim):
    """Started with the default settings."""
    return new_sim.load()


@pytest.fixture
def quick(new_sim):
    """Started, with a view that follows at once, so that angles can be checked exactly."""
    new_sim.settings(smooth_sec=0)
    return new_sim.load()


def turn(sim, yaw=1.0, seconds=0.2):
    sim.set(YAW, yaw)
    sim.run(seconds)
    return sim.heading
