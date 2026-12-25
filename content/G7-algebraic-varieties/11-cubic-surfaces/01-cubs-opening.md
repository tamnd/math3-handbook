---
title: The lines of the Fermat cubic
---

## A surface with many lines

Which straight lines lie on the surface
$$ x^3 + y^3 + z^3 + w^3 = 0 $$ {#eq:cubs-fermat}
in $\mathbb{P}^3$? One is easy to see. If $y = -x$ and $w = -z$, then the cubes cancel in pairs. So the line of the points $[s : -s : t : -t]$ lies on the surface. There are other ways to make the cubes cancel. We can pair $x$ with $z$ or with $w$. And we can use other cube roots: if $\omega^3 = 1$ and $x = -\omega y$, then $x^3 + y^3 = 0$ too.

Let $\operatorname{char} k \ne 3$. Then the equation $\omega^3 = 1$ has three solutions in $k$. For the pairing of $x$ with $y$ and of $z$ with $w$ we get the lines
$$ x + \omega y = z + \omega' w = 0 , \qquad \omega^3 = \omega'^3 = 1 . $$ {#eq:cubs-fermat-lines}
These are $3 \cdot 3 = 9$ lines. The other two pairings give $9$ lines each (@fig:cubs-opening). A line of one pairing is not a line of another one: on the line @eq:cubs-fermat-lines the coordinates $x$ and $z$ are independent, and so are $x$ and $w$. In all we have found $27$ lines.

::: figure fig:cubs-opening {fig=g7-cubs-opening width=0.95}
The three ways to pair the four variables, and the nine lines for each. A cell stands for the line with the given $\omega$ and $\omega'$, where $\zeta$ is a cube root of $1$ other than $1$. The three marked cells are the real lines.
:::

::: proposition prop:cubs-fermat (The lines of the Fermat cubic) {lean="none: the 27 lines of the Fermat cubic need the solution of the equations of a line in the surface over k with char k not 3, a computation that Mathlib does not give as a short proof"}
Let $\operatorname{char} k \ne 3$. The surface $x^3 + y^3 + z^3 + w^3 = 0$ contains exactly $27$ lines: the lines @eq:cubs-fermat-lines and those of the other two pairings.
:::

::: proof
Let $L$ be a line on the surface. On $L$ the coordinates are linear forms $x, y, z, w \in k[s, t]$ that span the two-dimensional space of all linear forms, and $x^3 + y^3 = -(z^3 + w^3)$.

*First case: $x^3 + y^3 = 0$ on $L$.* This form is the product of the three factors $x + \omega y$. So one of them is $0$ on $L$. The same holds for $z^3 + w^3$. So $L$ is one of the lines @eq:cubs-fermat-lines.

*Second case: $x^3 + y^3 \ne 0$ on $L$.* We show first that $x$ and $y$ are independent. If not, both are multiples of one linear form $g$. Then the three factors $z + \omega' w$ divide a multiple of $g^3$, so they are multiples of $g$. Then $z$ and $w$ are multiples of $g$ too, and the four coordinates do not span the space. This is a contradiction.

So $z = \alpha x + \beta y$ and $w = \gamma x + \delta y$ with constants. We compare the coefficients in $x^3 + y^3 + z^3 + w^3 = 0$ and divide by $3$ where we can:
$$ \alpha^3 + \gamma^3 = -1 , \quad \alpha^2\beta + \gamma^2\delta = 0 , \quad \alpha\beta^2 + \gamma\delta^2 = 0 , \quad \beta^3 + \delta^3 = -1 . $$ {#eq:cubs-fermat-system}
Suppose that none of the four constants is $0$. The two equations in the middle give $\alpha/\beta = \gamma/\delta$. So $z$ and $w$ are proportional, and $z^3 + w^3$ is a constant times a cube. But $x^3 + y^3$ has three different factors. So one constant is $0$. If $\beta = 0$, then $\delta^3 = -1$, so $\gamma = 0$ and $\alpha^3 = -1$. Then $z = \alpha x$ and $w = \delta y$, and $L$ is a line of the pairing of $x$ with $z$. The case $\gamma = 0$ is the same. If $\alpha = 0$ or $\delta = 0$, then in the same way $\alpha = \delta = 0$ and $\beta^3 = \gamma^3 = -1$. So $L$ is a line of the pairing of $x$ with $w$.
:::

Over $\mathbb{R}$ the only cube root of $1$ is $1$. So only three of the $27$ lines are real, one for each pairing. But we still see a part of the pattern: each two of these three lines meet. For example $x + y = z + w = 0$ and $x + z = y + w = 0$ meet in $[1 : -1 : -1 : 1]$. All three lie in the plane $x + y + z + w = 0$.

The proof used the special equation. For another cubic surface we have no formula for the lines. Is the number $27$ a feature of this equation? The following sections show that it is not.

::: check chk:cubs-opening
1. Give the coordinates of the points on the three real lines.
2. Which lines of the surface pass through the point $[1 : -1 : 0 : 0]$? In which plane do they lie?
3. What is the surface @eq:cubs-fermat in characteristic $3$, and how many lines does it contain?
:::
