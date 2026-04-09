import numpy as np
import gymnasium as gym
from gymnasium import spaces
from stable_baselines3 import PPO

class TrafficEnv(gym.Env):
    """
    Custom Environment that follows gym interface.
    This is a mocked environment for traffic signal optimization.
    """
    metadata = {'render.modes': ['console']}

    def __init__(self):
        super(TrafficEnv, self).__init__()
        
        # Action space: Increase or Decrease signal time for N intersections
        # Example: 3 intersections, discrete actions 0=Decrease, 1=Keep, 2=Increase
        self.n_intersections = 3
        self.action_space = spaces.MultiDiscrete([3] * self.n_intersections)
        
        # Observation space: Traffic density (0-100) for each intersection
        self.observation_space = spaces.Box(low=0, high=100, shape=(self.n_intersections,), dtype=np.float32)
        
        self.state = np.array([50.0, 50.0, 50.0])

    def step(self, action):
        # Apply action logic (mocked)
        # Action 2 (increase time) reduces density, Action 0 (decrease) increases density
        for i, a in enumerate(action):
            if a == 2:
                self.state[i] = max(0, self.state[i] - 10)
            elif a == 0:
                self.state[i] = min(100, self.state[i] + 10)
        
        # Random noise simulating traffic influx
        noise = np.random.normal(0, 5, self.n_intersections)
        self.state = np.clip(self.state + noise, 0, 100)
        
        # Reward: penalize high density
        reward = -np.sum(self.state)
        
        done = False # Continuous environment or set a limit
        truncated = False
        info = {}
        
        return self.state, reward, done, truncated, info

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.state = np.array([50.0, 50.0, 50.0])
        return self.state, {}

def train_agent():
    print("Initializing Environment...")
    env = TrafficEnv()
    
    print("Setting up PPO Agent...")
    model = PPO("MlpPolicy", env, verbose=1)
    
    print("Training Agent for 1000 timesteps...")
    model.learn(total_timesteps=1000)
    
    print("Saving Model...")
    model.save("traffic_ppo_model")
    print("Training Complete!")

if __name__ == "__main__":
    train_agent()
