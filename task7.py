import random
stats = [0] * 11
roles=10000

for _ in range(roles):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    v=dice1+dice2
    stats[v-2] += 1

for i, count in enumerate(stats):
    perc_count=(count/roles)*100
    print(f"sum {i+2}: {count}. percentage of rate: {perc_count:.2f}%")