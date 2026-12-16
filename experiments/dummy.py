"""Dummy experiment: checks that Hydra, seeding and W&B work end to end.

Run:
    python experiments/dummy.py
    python experiments/dummy.py prosumer=p2 seed=3
"""

import hydra
import numpy as np
import wandb
from omegaconf import DictConfig, OmegaConf

from prosumer.utils import set_seed


@hydra.main(version_base=None, config_path="../configs", config_name="config")
def main(cfg: DictConfig) -> None:
    set_seed(cfg.seed)
    print(OmegaConf.to_yaml(cfg))

    run = wandb.init(
        project=cfg.wandb.project,
        entity=cfg.wandb.entity,
        mode=cfg.wandb.mode,
        config=OmegaConf.to_container(cfg, resolve=True),
        tags=list(cfg.wandb.tags) + [cfg.prosumer.name],
    )
    for step in range(cfg.time.steps_per_day):
        wandb.log({"random_value": float(np.random.rand()), "step": step})
    run.finish()
    print(f"done: prosumer={cfg.prosumer.name}, seed={cfg.seed}")


if __name__ == "__main__":
    main()
