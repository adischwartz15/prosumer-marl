"""Smoke tests: package imports, seeding is reproducible, configs compose."""

import numpy as np
from hydra import compose, initialize

from prosumer.utils import set_seed


def test_seed_reproducible():
    set_seed(7)
    a = np.random.rand(5)
    set_seed(7)
    b = np.random.rand(5)
    assert np.allclose(a, b)


def test_configs_compose():
    with initialize(version_base=None, config_path="../configs"):
        for name in ["p0", "p1", "p2", "p3"]:
            cfg = compose(config_name="config", overrides=[f"prosumer={name}"])
            assert cfg.prosumer.name == name
        cfg = compose(config_name="config", overrides=["prosumer=p3"])
        assert set(cfg.prosumer.units) == {"battery", "shiftable", "curtailable"}


def test_energy_net_importable():
    from energy_net.gym_envs.pcs_env import PCSEnv  # noqa: F401
