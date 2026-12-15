---
title: Rational points on conics
---

A curve $C$ given by $f(x, y) = 0$, where $f$ has rational coefficients, has a **rational point** $(x, y)$ if both coordinates are rational and $f(x, y) = 0$. We write $C(\mathbb{Q})$ for the set of rational points. A conic is a curve of degree 2. The method of @prop:dio-rational-circle works for every conic.

::: proposition prop:dio-conic-line (A line through one point)
Let $C$ be a conic $f(x, y) = 0$ with rational coefficients that is not a union of two lines, and let $P \in C(\mathbb{Q})$. Then every line through $P$ with rational slope, and the vertical line, meets $C$ in at most one more point, and that point is rational. Every point of $C(\mathbb{Q})$ other than $P$ arises in this way.
:::

::: proof
Let $P = (x_0, y_0)$ and take the line $x = x_0 + s$, $y = y_0 + ts$ with rational $t$. Since $f(x_0, y_0) = 0$, the polynomial $g(s) = f(x_0 + s, y_0 + ts)$ has no constant term. It has degree at most 2, so $g(s) = s\bigl(A(t)s + B(t)\bigr)$ with rational $A(t)$ and $B(t)$. If $A(t) \neq 0$, the second point has $s = -B(t)/A(t)$, which is rational. If $A(t) = 0$, there is no second point, or the line lies on $C$, which the hypothesis excludes. The vertical line is treated in the same way. Conversely, the line through $P$ and a rational point $Q$ has rational slope or is vertical.
:::

So a conic with one rational point has infinitely many, given by rational functions of one parameter $t$. For example, $x^2 - 2y^2 = 1$ has the point $(-1, 0)$, and the lines through it give all its rational points (@exr:dio-rational-slope).

## When is there a first point?

Clearing denominators turns a rational point of $x^2 + y^2 = 3$ into an integer solution of $x^2 + y^2 = 3z^2$ with $z \neq 0$. Every conic leads in the same way, after a change of variables, to an equation $ax^2 + by^2 + cz^2 = 0$. Dividing out squares and common factors, we may take $a$, $b$, $c$ squarefree and pairwise coprime. Legendre found the exact conditions for a solution other than $(0, 0, 0)$. He proved them in a memoir for the year 1785 and gave them again in his Essai of 1798 [@legendre1798; @weil1984].

::: theorem thm:dio-legendre (Legendre's theorem)
Let $a$, $b$, $c$ be nonzero integers, squarefree and pairwise coprime. Then $ax^2 + by^2 + cz^2 = 0$ has a solution in integers, not all zero, if and only if

1. $a$, $b$, $c$ do not all have the same sign, and
2. $-bc$ is a square modulo $|a|$, $-ca$ is a square modulo $|b|$, and $-ab$ is a square modulo $|c|$.
:::

::: proof
We prove that the conditions are necessary. If $a, b, c$ have the same sign, the left side is zero only at $(0, 0, 0)$. Now let $(x, y, z)$ be a solution, not all zero, and divide by the gcd so that $\gcd(x, y, z) = 1$. Let $p$ be a prime dividing $a$. Then $by^2 + cz^2 \equiv 0 \pmod p$. If $p \mid z$, then $p \mid by^2$, and $p \nmid b$, so $p \mid y$. Then $p^2$ divides $by^2 + cz^2 = -ax^2$. Since $a$ is squarefree, $p \mid x$, against $\gcd(x, y, z) = 1$. So $p \nmid z$, and with $w \equiv byz^{-1} \pmod p$ we get
$$
w^2 \equiv b^2 y^2 z^{-2} \equiv b \cdot (-c) \pmod p .
$$
So $-bc$ is a square modulo each prime factor of $a$. Since $a$ is squarefree, the Chinese remainder theorem makes it a square modulo $|a|$. The other two conditions follow by symmetry. We do not prove that the conditions suffice. [@irelandrosen1990] gives a proof.
:::

The conditions say that the equation has a nonzero solution over the real numbers and modulo every power of every prime. @fig:dio-conic-local tests six equations.

::: figure fig:dio-conic-local {fig=t1-dio-conic-local width=0.95}
The conditions of @thm:dio-legendre for six equations. A failed condition is coloured. When all four conditions hold, a search finds a small solution, as the theorem promises.
:::

For example, $x^2 + y^2 - 3z^2 = 0$ fails the condition on $-ab = -1$ modulo 3, since $-1$ is not a square modulo 3. So $x^2 + y^2 = 3z^2$ has only the solution $(0, 0, 0)$, and the circle $x^2 + y^2 = 3$ has no rational point. The equation $x^2 + y^2 = 5z^2$ passes, since $-1 \equiv 2^2 \pmod 5$, and indeed $1 + 4 = 5$.

The statement that a solution over the reals and modulo all prime powers implies a rational solution is the Hasse principle for conics. It holds for quadratic forms in any number of variables, and it fails for some curves of degree 3.

::: check chk:dio-conics
1. Use the point $(1, 1)$ of $x^2 + y^2 = 2$ and the line of slope $t$ through it to find another rational point.
2. Does $x^2 + y^2 = 7z^2$ have a nonzero solution?
3. Why must $a$, $b$, $c$ not all have the same sign?
:::
