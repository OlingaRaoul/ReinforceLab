from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv
import gym




def make_and_train(env_id: str, total_timesteps: int = 10000, seed: int = 0, save_path: str = "models/ppo.zip"):
    env = DummyVecEnv([lambda: gym.make(env_id)])
    model = PPO('MlpPolicy', env, verbose=1, seed=seed)
    model.learn(total_timesteps=total_timesteps)
    model.save(save_path)
    return save_path