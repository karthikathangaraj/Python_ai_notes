import gymnasium as gym
import numpy as np
import random

env = gym.make("FrozenLake-v1", is_slippery=False)

Q = np.zeros((16,4))

alpha = 0.8
gamma = 0.95
epsilon = 0.1

episodes = 5000

for episode in range(episodes):

    state, _ = env.reset()
    done = False

    while not done:

        if random.uniform(0,1) < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(Q[state])

        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

        Q[state,action] += alpha * (
            reward +
            gamma*np.max(Q[next_state]) -
            Q[state,action]
        )

        state = next_state

print("Training Complete!")
print(Q)

# Q(s,a)=Q(s,a)+α[R+γQ(s′,a′)−Q(s,a)]