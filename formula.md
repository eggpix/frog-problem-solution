# Mathematical Equations

## Self-Referential Frog Problem Equation

This equation is the mathematical representation of the function `avg_jumps(num)` in [recursive_solver.py](scripts/recursive_solver.py).

### $$j_n=1+\sum_{x=1}^{n-1}\frac{j_x}{n}$$

## Simplified Equation

To remove self-references in our equation, we want to determine how each new term in sequence $j$ relates to the preceding term. In other words, we want to derive an equation where $j_n$ is defined in terms of $j_{n-1}$.

First, we can extract division by $n$ from the summation since it never changes:

$$j_n=1+\frac{1}{n}\sum_{x=1}^{n-1}j_x$$

Next, we can derive a formula for $j_{n-1}$:

$$j_{n-1}=1+\frac{1}{n-1}\sum_{x=1}^{n-2}j_x$$

Now we have an equation for both $j_n$ and $j_{n-1}$. We now need to find the difference between them to see how $j_n$ changes. First, let's isolate the summations so we can subtract them:

$$n\cdot(j_n-1)=\sum_{x=1}^{n-1}j_x$$

And for the second equation:

$$(n-1)\cdot(j_{n-1}-1)=\sum_{x=1}^{n-2}j_x$$

Now let's subtract them. Since $n-1$ is the only additional value of $x$ calculated in the first equation, the difference is simply $j_{n-1}$:

$$\sum_{x=1}^{n-1}j_x-\sum_{x=1}^{n-2}j_x=j_{n-1}$$

Now we can subtract the left side of our previous two equations and equate them to $j_{n-1}$.

$$n\cdot(j_n-1)-(n-1)\cdot(j_{n-1}-1)=j_{n-1}$$

Distribute and simplify the left side:

$$n\cdot(j_n-1)-(n-1)\cdot(j_{n-1}-1)$$

$$(n\cdot j_n-n)-(n\cdot j_{n-1}-n-j_{n-1}+1)$$

$$n\cdot j_n-n-n\cdot j_{n-1}+n+j_{n-1}-1$$

$$n\cdot j_n-n\cdot j_{n-1}+j_{n-1}-1$$

And then solve for $j_n$:

$$n\cdot j_n-n\cdot j_{n-1}+j_{n-1}-1=j_{n-1}$$

$$n\cdot j_n+j_{n-1}-1=j_{n-1}+n\cdot j_{n-1}$$

$$n\cdot j_n-1=n\cdot j_{n-1}$$

$$n\cdot j_n=1+n\cdot j_{n-1}$$

$$j_n=\frac{1+n\cdot j_{n-1}}{n}$$

$$j_n=\frac{1}{n}+j_{n-1}$$

Finally, we can rewrite this in sigma notation:

$$j_n=\sum_{x=1}^{n}\frac{1}{x}$$

## Final Result

Below is the fully simplified equation:

### $$j_n=\sum_{x=1}^{n}\frac{1}{x}$$

This equation is equivalent to the harmonic series, commonly written as $H_n$
