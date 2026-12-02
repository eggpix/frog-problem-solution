"""
Simulate 1,000,000 random trials and compute the average number of jumps
"""

import random

def run(n):
    # Lily pad num = n
    position = n
    jumps = 0
    while position != 0:
        jumps += 1
        position = random.randint(0, position - 1)
    return jumps

trials = 1_000_000
pads = 11
total = 0
for i in range(trials):
    total += run(pads)
average = total / trials
print(f"Average jumps after {trials} randomized trials: {average}")
