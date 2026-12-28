---
title: Four conditions on a line
---

## Lines on a cubic surface

Let $K$ be algebraically closed and $S = V_+(F) \subset \mathbb{P}^3$ a cubic surface. Which lines lie on $S$? The lines in $\mathbb{P}^3$ are the points of the Grassmannian $G = \operatorname{Gr}(2, 4)$, and $G$ is smooth of dimension $4$ (@thm:fop-grassmannian).

On a chart of $G$ the line has the points $(s : t : as + ct : bs + dt)$, and $a, b, c, d$ are the coordinates. We put this into $F$ and get
$$ F(s, t, as + ct, bs + dt) = \varphi_0s^3 + \varphi_1s^2t + \varphi_2st^2 + \varphi_3t^3 $$ {#eq:chrn-four}
with four polynomials $\varphi_i$ in $a, b, c, d$. The line lies on $S$ if and only if all four are $0$. These are four equations for four unknowns, so we expect finitely many lines. For a smooth $S$ there are exactly $27$ by @thm:cubs-27.

For the cubic $F = x_0^3 + x_1^3 + x_2^3 + x_3^3$ the equations are $1 + a^3 + b^3 = 0$, $3(a^2c + b^2d) = 0$, $3(ac^2 + bd^2) = 0$ and $1 + c^3 + d^3 = 0$.

## One condition, and four

One equation on $G$ is easy. It is a section of an invertible sheaf $\mathcal{L}$. If no component of $G$ lies in its zeros, the class of the zeros is $c_1(\mathcal{L}) \cap [G]$ (@prop:chgr-chern-rules).

The four functions $\varphi_i$ depend on the coordinates $s, t$ of the line. Without coordinates we have this. The restriction of $F$ to a line is an element of the space of cubic forms on the line, and this space has dimension $4$. These spaces form a locally free sheaf $\mathcal{E}$ of rank $4$ on $G$. The form $F$ gives a section of $\mathcal{E}$, and the lines on $S$ are its zeros.

Suppose that $\mathcal{E}$ had a filtration on $G$ with invertible quotients $\mathcal{L}_1, \dots, \mathcal{L}_4$. Then we could cut four times. The image of the section in the last quotient $\mathcal{L}_4$ gives a first divisor. On it the section lies in the next step of the filtration, and so on. The number would be the degree of $c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_4) \cap [G]$. But no such filtration is in sight. What is the class of the zeros of a section of a bundle of rank $4$?

Four questions lead through the chapter.

1. Which classes does a bundle of rank $e$ have, and which of them is the class of the zeros of a section?
2. A section is zero where its graph meets the graph of the section $0$. How do we intersect with a closed subscheme that is given locally by $d$ equations, if the intersection is too large?
3. Can we multiply all cycles on a smooth variety? Which multiplicity does a common point get?
4. How do these classes give Euler characteristics?

## Conventions

The conventions of Section 12.1 hold: $K$ is a field, $k$ is the dimension of a cycle, and all schemes are separated and of finite type over $K$. A *bundle* on $X$ is a locally free sheaf of constant finite rank. All components of a scheme *of pure dimension $k$* have dimension $k$. If a class has negative dimension, it is $0$.

::: check chk:chrn-opening

1. How many conditions is it for a line in $\mathbb{P}^3$ to lie on a quadric surface? Which dimension do you expect for the family of lines on a quadric?
2. Which number of lines do you expect on a surface of degree $4$ in $\mathbb{P}^3$?
3. Find all solutions of the four equations for $x_0^3 + x_1^3 + x_2^3 + x_3^3$ if $\operatorname{char}K \neq 3$. Why are there fewer than $27$?
:::
