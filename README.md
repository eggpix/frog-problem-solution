# Solution to The Frog Problem

In the Stand-up Maths video, [*Can you solve The Frog Problem?*](https://www.youtube.com/watch?v=ZLTyX4zL2Fc&t=107s), A fun math puzzle about a frog jumping across a river bank is explained by Timandra Harkness, who was given the problem by Ben Gillott. In this repository, I explain the solution to this problem and an intuitive way to comprehend the math behind it. No online help or explanations were used when deriving this solution, though official resources regarding this problem can be found on Matt Parker's website, [*Think Maths*](https://think-maths.co.uk/resources/frog-jumps/).

## The Problem

A frog lies on one end of a river bank, and would like to cross to the other side. Between it and the river bank, there are 10 lily pads. On each jump, the frog has an equally likely chance of jumping to any of the lily pads ahead of it, as well as the end of the river bank. (With 10 lily pads, there are 11 possible states after the first jump). The frog keeps jumping until it reaches the other side of the river bank, and cannot go backwards.

![A drawing of a frog at the left end of a river bank. Five lily pads separate the two ends of the river.](images/river_model.png)

To solve this problem, you must fulfill the following requirements:

1. Determine the **expected** (average) number of jumps the frog will take to reach the other side of the river bank.
2. Create a non-recurrent formula for a relation that calculates the expected number of jumps for any $n$ number of lily pads.

## The Solution

Below is the fully-simplified formula for the relation:

$$j_n=\sum_{x=1}^{n}\frac{1}{x}$$

Inputting a value of 11 for each remaining position, we get a value of 3.02, which is the correct expected number of jumps for 10 lily pads. Here's how we arrive at this result:

### Assigning Values to Lily Pads

The first step is to understand what each lily pad represents. Though they are distinguished in the problem explanation, the two ends of the river bank effectively function as lily pads and can be represented the same way. We can imagine the frog starting on the first of 12 lily pads rather than one end of a river, and our problem still functions identically.

This allows us to better understand how a solution can be generalized to any $n$ number of lily pads. We can imagine each lily pad holding its own unique value which equals the expected number of jumps to reach the final lily pad.

![Seven lily pads with values assigned to them and a frog on the second lily pad. The image indicates that the lily pads extend leftward to a total of twelve.](images/lily_values.png)

### The Pattern

The rightmost lily pad at position 12, representing the right end of the river bank, has a value of 0, because there are no more positions the frog can jump to. The lily pad at position 11 has a value of 1, because there's only one remaining position the frog can jump to: the final lily pad.

To the left of that one, ie. the lily pad at position 10 of 12, there are two ways the frog can jump. It can either jump straight to the end, yielding a total jump count of 1, or it can jump to the lily pad at position 11, which means it will jump twice. The frog always makes one jump to a lily pad, then the expected remaining amount of jumps is the value of that lily pad. (if a frog jumps to a lily pad with an expected value of 1.5, we can expect 2.5 total jumps to reach the end, counting the initial jump to that lily pad).

We can continue this pattern by calculating each expected value. Below are the expected number of remaining jumps for each of our 12 lily pads:

$(3.02, 2.93, 2.83, 2.72, 2.59, 2.45, 2.28, 2.08, 1.83, 1.50, 1.00, 0.00)$

### Self-Referential Formula

It's easy to calculate each new item in the sequence. For each lily pad, we simply add 1 to all the lily pads to the right, then average the result. For example, the lily pad with the value *2.08* is calculated by averaging 2.83, 2.50, 2.00, and 1.00 together. Since each new lily pad relies on the ones before it, we can represent this as a recursive function $j_n$:

$$j_n=1+\sum_{x=1}^{n-1}\frac{j_x}{n}$$

### Simplifying the Equation

We've successfully written a formula for the sequence and determined the expected jumps for a 10-lily-pad river bank gap, but we're not done yet. The problem states we need the formula for a **non-self-referential relation** to be a valid solution. See [formula.md](formula.md) to learn how we can simplify our equation to remove recurrence.

### Python Scripts

- A quick way to estimate the answer to requirement #1 is to simulate many random trials and return the average number of jumps. You can do this by running [simulation.py](scripts/simulation.py).
- An implementation of a recursive algorithm can be found in [recursive_solver.py](scripts/recursive_solver.py). This produces a precise result, but does not adequately fulfill requirement #2 since it requires a **non-recurrent formula**.
