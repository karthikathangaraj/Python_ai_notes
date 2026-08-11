import numpy as np
import random

R = np.array([
    [-1,  0, -1, -1, -1, -1],
    [ 0, -1,  0, -1, -1,100],
    [-1,  0, -1,  0, -1, -1],
    [-1, -1,  0, -1,  0, -1],
    [-1, -1, -1,  0, -1,100],
    [-1,  0, -1, -1,  0,100]
])
Q = np.zeros((6, 6))

gamma = 0.8      # Discount factor
episodes = 1000

# Training
for episode in range(episodes):

    state = random.randint(0, 5)

    while state != 5:

        possible_actions = np.where(R[state] >= 0)[0]

        action = random.choice(possible_actions)

        next_state = action

        Q[state, action] = R[state, action] + gamma * np.max(Q[next_state])

        state = next_state

# Print Q Table
print("Q Table")
print(Q)

# Testing
print("\nOptimal Path")

state = 0
path = [state]

while state != 5:
    state = np.argmax(Q[state])
    path.append(state)

print(path)