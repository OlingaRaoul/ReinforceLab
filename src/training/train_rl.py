"""
Simple RL training script using Stable-Baselines3
Usage:
python -m src.training.train_rl --config configs/ppo.yaml
"""
import argparse
from src.config import Config
from src.utils.seed import set_seed
from src.utils.logging_utils import get_logger
from src.agents.gym_agent import make_and_train
import wandb
import os


logger = get_logger(__name__)




def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, required=True)
    args = parser.parse_args()


    cfg = Config.load(args.config).raw
    seed = cfg.get("seed", 0)
    set_seed(seed)


    # wandb init
    if cfg.get("logging", {}).get("wandb"):
        wandb.init(project=cfg["logging"].get("project", "reinforcelab-rl"), config=cfg)


    env = cfg.get("env", "CartPole-v1")
    timesteps = cfg.get("total_timesteps", 10000)
    model_path = os.environ.get("MODEL_OUT", "models/ppo.zip")


    logger.info(f"Starting RL training: env={env} timesteps={timesteps}")
    saved = make_and_train(env, total_timesteps=timesteps, seed=seed, save_path=model_path)
    logger.info(f"Saved model to {saved}")


    if cfg.get("logging", {}).get("wandb"):
        wandb.finish()




if __name__ == '__main__':
    main()