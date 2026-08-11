import random

rows = 3
cols = 3

goal = (2,2)
obstacle = (1,1)

Q = {}

actions = ["UP","DOWN","LEFT","RIGHT"]

alpha = 0.1
gamma = 0.9
epsilon = 0.2

def next_position(state, action):

    r,c = state

    if action=="UP":
        r=max(0,r-1)

    elif action=="DOWN":
        r=min(rows-1,r+1)

    elif action=="LEFT":
        c=max(0,c-1)

    elif action=="RIGHT":
        c=min(cols-1,c+1)

    if (r,c)==obstacle:
        return state

    return (r,c)

# Initialize Q-table
for r in range(rows):
    for c in range(cols):
        for a in actions:
            Q[((r,c),a)] = 0

# Training
for episode in range(500):

    state = (0,0)

    while state != goal:

        if random.random() < epsilon:
            action = random.choice(actions)
        else:
            values = [Q[(state,a)] for a in actions]
            action = actions[values.index(max(values))]

        next_state = next_position(state,action)

        reward = 100 if next_state==goal else -1

        future = max(Q[(next_state,a)] for a in actions)

        Q[(state,action)] += alpha * (
            reward + gamma*future - Q[(state,action)]
        )

        state = next_state

# Test
print("Learned Path")

state=(0,0)

while state!=goal:

    print(state,end=" -> ")

    values=[Q[(state,a)] for a in actions]
    action=actions[values.index(max(values))]

    state=next_position(state,action)

print(goal)