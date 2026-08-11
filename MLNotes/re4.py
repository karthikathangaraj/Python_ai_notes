import random

rows = 4
cols = 4

goal = (3, 3)
obstacle = (1, 1)

actions = ["UP", "DOWN", "LEFT", "RIGHT"]

Q = {}

alpha = 0.1
gamma = 0.9
epsilon = 0.2

# Initialize Q-table
for r in range(rows):
    for c in range(cols):
        for a in actions:
            Q[((r, c), a)] = 0


def next_position(state, action):
    r, c = state

    if action == "UP":
        r = max(0, r - 1)

    elif action == "DOWN":
        r = min(rows - 1, r + 1)

    elif action == "LEFT":
        c = max(0, c - 1)

    elif action == "RIGHT":
        c = min(cols - 1, c + 1)

    # Obstacle
    if (r, c) == obstacle:
        return state

    return (r, c)


def choose_action(state):
    if random.random() < epsilon:
        return random.choice(actions)

    values = [Q[(state, a)] for a in actions]
    return actions[values.index(max(values))]


# ----------- TRAINING ------------

episodes = 500

for episode in range(episodes):

    state = (0, 0)

    action = choose_action(state)

    while state != goal:

        next_state = next_position(state, action)

        reward = 100 if next_state == goal else -1

        next_action = choose_action(next_state)

        # SARSA UPDATE
        Q[(state, action)] += alpha * (
            reward
            + gamma * Q[(next_state, next_action)]
            - Q[(state, action)]
        )

        state = next_state
        action = next_action


# -------- TEST --------

print("Learned Path")

state = (0, 0)

while state != goal:

    print(state, end=" -> ")

    values = [Q[(state, a)] for a in actions]

    action = actions[values.index(max(values))]

    state = next_position(state, action)

print(goal)