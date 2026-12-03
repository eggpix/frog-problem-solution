"""
Define a recursive function to output the expected number of jumps for any value of positions ahead
"""

def avg_jumps(num):
    if num == 0:
        return 0
    total = 0
    for i in range(1, num):
        total += avg_jumps(i)
    return 1 + total / num

print(f"Expected average jumps for 10 lily pads: {avg_jumps(11)}")
