# ReinforceLab
ReinforceLab — A Reproducible RL/LLM Experiment Platform

# ReinforceLab


Starter repo for building reproducible RL & LLM experiments with containerized infra, CI/CD, and experiment tracking.


See `docs/ARCHITECTURE.md` for design details.


Quick start:


```bash
# build
docker build -t reinforcelab:dev -f docker/Dockerfile .


# run training container locally
docker-compose -f docker/docker-compose.yml up --build

---


## `dvc.yaml` (basic pipeline example)


```yaml
stages:
preprocess:
cmd: python -m src.data.datasets preprocess --out data/processed
deps:
- src/data/datasets.py
outs:
- data/processed