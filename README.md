# Solution to The Frog Problem

In the Stand-up Maths video, [*Can you solve The Frog Problem?*](https://www.youtube.com/watch?v=ZLTyX4zL2Fc&t=107s), A fun math puzzle about a frog jumping across a river bank is explained by Timandra Harkness, who was given the problem by Ben Gillott. In this repository, I explain the solution to this problem and an intuitive way to comprehend the math behind it. No online help or explanations were used when deriving this solution, though official resources regarding this problem can be found on Matt Parker's website, [*Think Maths*](https://think-maths.co.uk/resources/frog-jumps/).

## The Problem

A frog lies on one end of a river bank, and would like to cross to the other side. Between it and the river bank, there are 10 lily pads. On each jump, the frog has an equally likely chance of jumping to any of the lily pads ahead of it, as well as the end of the river bank. (With 10 lily pads, there are 11 possible states after the first jump). The frog keeps jumping until it reaches the other side of the river bank, and cannot go backwards.

![A drawing of a frog at the left end of a river bank. Five lily pads separate the two ends of the river.](extra/river_model.png)

To solve this problem, you must fulfill the following requirements:

1. Determine the **expected** (average) number of jumps the frog will take to reach the other side of the river bank.
2. Create a non-recurrent formula for a relation that calculates the expected number of jumps for any $n$ number of lily pads.

## The Solution

The solution to this problem and my explanation can be found in [solution.md](solution.md). An explanation and guide to creating a non-reccurent formula can be found in [math_equation.md](math_equation.md).

### Python Scripts

A quick way to estimate the answer to requirement #1 is to simulate random trials and generate an average result. You can do this by running [simulation.py](scripts/simulation.py).

An implementation of a recursive algorithm can be found in [recursive_solver.py](scripts/recursive_solver.py). This produces an exact result, but does not fit the requirements for #2.
