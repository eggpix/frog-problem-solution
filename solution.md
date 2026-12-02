# Solution

Before we can write an equation for the solution, we should first explain exactly what that equation should accomplish. This file intuitively explains the solution and provides a recurrent relation formula (A non-recurrent formula can be found in [math_equation.md](math_equation.md)).

## Assigning Values to Lily Pads

The first step is to understand what a lily pad represents. Though they are distinguished in the problem explanation, the two ends of the river bank effectivey function as lily pads and can be represented the same way. We can imagine the frog starting on the first of 12 lily pads rather than one end of a river, and our problem still functions identically.

This allows us to better understand how a solution can be generalized to any $n$ number of lily pads. We can imagine each lily pad holding its own unique value which equals the expected number of jumps to reach the final lily pad. The rightmost lily pad, representing the right end of the river bank, has a value of 0, because there are no more positions the frog can jump to. The lily pad to the left of the rightmost has a value of one, since there's only one lily pad remaining to jump to, and thus an expected value of one.

To the left of that one, ie. the lily pad at position 10 of 12, there are two ways the frog can jump. It can either jump straight to the end, yielding a jump count of 1, or it can jump to the lily pad at position 11, which means it will jump twice. The frog always makes one jump to a lily pad, then jumps the expected number of times defined by that lily pad (if a frog jumps to a lily pad with an expected value of 1.5, we can expect 1.5 more jumps to reach the end. That path has a total of 2.5 expected jumps, counting the initial jump to the lily pad of value 1.5).

Below are the expected values for each of our 12 lily pads:

3.02, 2.93, 2.83, 2.72, 2.59, 2.45, 2.28, 2.08, 1.83, 1.50, 1.00, 0.00
