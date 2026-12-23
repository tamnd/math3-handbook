---
title: Where does the conic have a point?
---

Take the equation
$$ x^2 + y^2 = 3z^2 . $$ {#eq:lqfm-opening}
It always has the solution $(0, 0, 0)$, so from now on a *zero* or a *point* is a solution with at least one coordinate that is not $0$. If $(x, y, z)$ is a zero, then so is $(cx, cy, cz)$ for $c \neq 0$. So a zero in $\mathbb{Q}_p$ gives a primitive zero, with coordinates in $\mathbb{Z}_p$ that are not all divisible by $p$. We go through the places of $\mathbb{Q}$.

*The real numbers.* $(\sqrt3, 0, 1)$ is a zero.

*The primes $p > 3$.* We look for a zero modulo $p$ with $z = 1$. The expression $x^2$ takes $\frac{p + 1}2$ values modulo $p$, and $3 - y^2$ takes $\frac{p + 1}2$ values too. Together this is more than $p$, so there are $x$ and $y$ with $x^2 \equiv 3 - y^2$. As $3 \not\equiv 0$, one of them is a unit, and the derivative $2x$ or $2y$ is a unit. We keep the other variables, and by @prop:lhen-newton we can change this one to get a zero in $\mathbb{Z}_p$. For $p = 5$ we can take $x = 2$, $y = 2$ modulo $5$, because $4 + 4 = 8 \equiv 3$.

*The prime $3$.* Let $(x, y, z)$ be a primitive zero in $\mathbb{Z}_3$. Then $x^2 + y^2 \equiv 0 \pmod 3$. The squares modulo $3$ are $0$ and $1$, so $3$ divides $x$ and $y$. Now $9$ divides $3z^2$, so $3$ divides $z$ as well. This is a contradiction, and there is no zero in $\mathbb{Q}_3$.

*The prime $2$.* Let $(x, y, z)$ be a primitive zero in $\mathbb{Z}_2$. Since $-3 \equiv 1 \pmod 4$, we have $x^2 + y^2 + z^2 \equiv 0 \pmod 4$. Squares are $0$ or $1$ modulo $4$. So the sum is the number of odd coordinates, which is $1$, $2$ or $3$. This is not $0$ modulo $4$, and there is no zero in $\mathbb{Q}_2$.

We say that $2$ and $3$ are the *bad places* of @eq:lqfm-opening. One bad place is enough to see that there is no rational zero.

::: example ex:lqfm-minus-one (The equation $x^2 + y^2 = -z^2$)
Over $\mathbb{R}$ there is no zero, since the left side is not negative and the right side is not positive. For $p = 2$ the argument is the one from above, with the same sum $x^2 + y^2 + z^2$. For an odd prime $p$ we find $x$ and $y$ with $x^2 + y^2 \equiv -1$ by the same count, and this zero lifts. So the bad places are $2$ and $\mathbb{R}$.
:::

In both examples there were two bad places, and $\mathbb{R}$ counts as a place. The last two rows of @fig:lqfm-opening show $\mathbb{R}$ with $2$ and $\mathbb{R}$ with $3$. The first row, $x^2 + y^2 = 5z^2$, has the zero $(2, 1, 1)$ in $\mathbb{Q}$, so no place is bad. Is the number of bad places always even? It is. This is a theorem of Hilbert, and Chapter 12 proves it. It means that the places know about each other: if we have checked all places except one, then we know the answer at the last one.

To prove such a theorem we need a way to compute with the answers. We write the answer at a place $v$ as a sign. For $a, b \in \mathbb{Q}^\times$ let
$$ (a, b)_v = \begin{cases} 1 & \text{if } z^2 = ax^2 + by^2 \text{ has a zero in the field } \mathbb{Q}_v , \\ -1 & \text{if not.} \end{cases} $$ {#eq:lqfm-sign}
Here $v$ is a prime $p$, or $v = \infty$ with $\mathbb{Q}_\infty = \mathbb{R}$. The equation @eq:lqfm-opening is $x^2 = 3z^2 - y^2$. So its sign at $v$ is $(3, -1)_v$, and we have found that this is $-1$ for $v = 2$ and $v = 3$, and $1$ for all other $v$. An even number of bad places means that the product of all signs is $1$.

The definition does not show how the sign for $bb'$ depends on the signs for $b$ and for $b'$. The answer is the best that one could hope for: the sign of the product is the product of the signs. The proof in @sec:lqfm-symbol uses what we know about norms from quadratic extensions. Before this we need some algebra of quadratic forms that holds over each field.

::: check chk:lqfm-opening
1. Find a zero of $x^2 + y^2 = 3z^2$ modulo $7$ with $z = 1$. Which coordinate can you correct to get a zero in $\mathbb{Z}_7$?
2. Show that $3$ is a bad place of $x^2 + y^2 = -3z^2$, and that $2$ is not one. Hint: $-7$ is a square in $\mathbb{Q}_2$.
3. Which primes can be bad places of $x^2 + y^2 = 15z^2$? Decide for the odd ones. What does the theorem of Hilbert then say about $2$?
:::
