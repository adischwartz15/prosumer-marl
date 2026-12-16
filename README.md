# prosumer-marl

MSc thesis code: decentralized energy management for a household prosumer using
multi-agent RL, with an internal price learned by a coordinator. CLAIR lab, Technion.

## Setup (Windows PowerShell)

Expected layout:

```
thesis/
├── energy-net/      # fork of CLAIR-LAB-TECHNION/energy-net
└── prosumer-marl/   # this repo
```

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e "..\energy-net[rl]"
pip install -e ".[dev]"
pre-commit install
pytest -q
```

## Layout

| Folder | Contents |
|---|---|
| `src/prosumer/models` | Units (battery, shiftable, curtailable) and the prosumer |
| `src/prosumer/signals` | Signal generators for realism levels 1-3 |
| `src/prosumer/solvers` | Perfect-foresight solver (cvxpy), MPC |
| `src/prosumer/agents` | Per-unit agents, coordinator, baselines |
| `src/prosumer/envs` | Multi-agent wrapper around Energy-Net |
| `configs` | Hydra configs: prosumer P0-P3, signals level 1-3, agent |
| `experiments` | Runnable scripts |

## Run

```powershell
python experiments/dummy.py prosumer=p2 seed=3
```
