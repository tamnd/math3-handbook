---
title: Three votes as a polynomial
---

Three voters answer a question with yes or no, and the majority decides. We write each vote as a sign: $-1$ for yes, which is "true", and $1$ for no, which is "false". The result is the sign of the sum $x_1 + x_2 + x_3$, which is never $0$. We call this function $\mathrm{Maj}_3$. @fig:wcub-majority shows its eight values at the corners of a cube.

The function has a short formula with no case distinction:

$$ \mathrm{Maj}_3(x_1, x_2, x_3) = \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_3 - \frac{1}{2} x_1 x_2 x_3 . $$ {#eq:wcub-maj3}

Check it at two inputs. At $(1, 1, 1)$ the right side is $\frac{3}{2} - \frac{1}{2} = 1$, and three votes "no" give "no". At $(-1, 1, 1)$ it is $\frac{1}{2} + \frac{1}{2} = 1$, since the first term is $-\frac{1}{2}$ and the last term is $+\frac{1}{2}$. One vote "yes" loses.

These two checks cover all eight inputs. Both sides of @eq:wcub-maj3 stay the same when we permute the three variables. Both sides change their sign when we change the signs of all three variables, since each term has an odd number of factors. The point $(1, 1, 1)$ and its negative are the inputs with three equal votes. The point $(-1, 1, 1)$, its permutations and their negatives are the six other inputs.

The formula is a polynomial in which no variable has a power above 1. Its four coefficients are $\frac{1}{2}, \frac{1}{2}, \frac{1}{2}$ and $-\frac{1}{2}$, and their squares have the sum $4 \cdot \frac{1}{4} = 1$.

This raises questions. Does every function of signs have such a polynomial, and is there only one? Is the sum of the squares 1 by accident? What do the coefficients say about the function, for example about the power of one voter? This chapter answers the first two questions for all functions on $\{-1, 1\}^n$ and starts on the third.

@sec:wcub-cube and @sec:wcub-expansion set up the cube and prove that the polynomial exists and is unique. @sec:wcub-parseval explains the sum of squares, and @sec:wcub-restrictions treats means and fixed votes. @sec:wcub-catalogue computes the standard examples. @sec:wcub-transform computes fast and proves an uncertainty principle, and @sec:wcub-group views the cube as a group.

::: check chk:wcub-opening

1. Evaluate the right side of @eq:wcub-maj3 at $(-1, -1, 1)$ and at $(-1, -1, -1)$.
2. Is the polynomial $x_1 x_2 x_3$ the majority of three bits, the parity (which is $-1$ when an odd number of inputs are $-1$), or neither? Count the inputs where it equals $\mathrm{Maj}_3$.
3. Which polynomial of the same form gives the rule "the result is the vote of the first voter"? What is the sum of the squares of its coefficients?
:::
