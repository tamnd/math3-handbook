---
title: Systems of parameters
---

By the dimension theorem, a Noetherian local ring of dimension $d$ has an ideal of definition with $d$ generators, and none with fewer. Such generators play the part of coordinates.

::: definition def:hsam-parameters (System of parameters)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring of dimension $d$. A **system of parameters** of $A$ is a sequence of $d$ elements $x_1, \dots, x_d \in \mathfrak{m}$ that generate an ideal of definition of $A$.
:::

::: lean def:hsam-parameters
:::

The elements need not generate $\mathfrak{m}$. They must cut out the closed point, so $A/(x_1, \dots, x_d)$ must have finite length. If $d = 0$, the empty sequence is the one system of parameters. In $k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$ the variables form a system of parameters, and so do any powers $x_1^{a_1}, \dots, x_r^{a_r}$ with $a_i \ge 1$.

::: proposition prop:hsam-parameters-exist (Existence and extension of parameters)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring of dimension $d$.

1. $A$ has a system of parameters.
2. For all $x_1, \dots, x_i \in \mathfrak{m}$ we have $\dim A/(x_1, \dots, x_i) \ge d - i$.
3. Elements $x_1, \dots, x_i \in \mathfrak{m}$ with $i \le d$ are the beginning of a system of parameters if and only if $\dim A/(x_1, \dots, x_i) = d - i$.
:::

::: proof
1. This is the equality $\delta(A) = \dim A$ of @thm:hsam-dimension.
2. Apply part 1 of @prop:hsam-hypersurface $i$ times.
3. Put $B = A/(x_1, \dots, x_i)$. Let $x_1, \dots, x_d$ be a system of parameters. Then dividing $B$ by $d - i$ elements gives a ring of dimension $0$, so part 2 for $B$ gives $0 \ge \dim B - (d - i)$. With part 2 for $A$, $\dim B = d - i$. Conversely, let $\dim B = d - i$. By part 1 for $B$ there are $x_{i + 1}, \dots, x_d \in \mathfrak{m}$ whose images form a system of parameters of $B$. Then $A/(x_1, \dots, x_d)$ has finite length, so $x_1, \dots, x_d$ is a system of parameters of $A$.
:::

::: lean prop:hsam-parameters-exist
:::

By part 3 and @prop:hsam-hypersurface, a nonzerodivisor $f \in \mathfrak{m}$ is the first member of a system of parameters.

## Two pairs on the cone

Let $A$ be the local ring of the cone $xz = y^2$ at the origin, so $\dim A = 2$.

The pair $(x, z)$ is a system of parameters. The quotient $A/(x, z)$ is $k[y]/(y^2)$, of length $2$. In other words, $y^2 = xz$ gives $\mathfrak{m}^2 \subseteq (x, z)$.

The pair $(x, y)$ is not a system of parameters. The quotient $A/(x, y)$ is $k[z]_{(z)}$, of dimension $1$. Geometrically, the plane $x = 0$ touches the cone along the line $x = y = 0$, on which $y$ vanishes already, so the second equation cuts nothing away. The plane $z = 0$ meets that line only in the vertex (@fig:hsam-parameters).

::: figure fig:hsam-parameters {fig=a7-hsam-parameters width=0.55}
The cone $xz = y^2$ with the two lines that the planes $x = 0$ and $z = 0$ cut out of it. The lines meet in the vertex. The equations $x = z = 0$ leave the ring $k[y]/(y^2)$ of length $2$, a fat point, marked by the circle around the vertex.
:::

::: check chk:hsam-parameters
1. For which $a, b \ge 1$ is $(x^a, z^b)$ a system of parameters of the cone at the origin?
2. Which of $x$, $y$ and $y - x$ are systems of parameters of the node at the origin?
3. Find a system of parameters of the local ring of $k[x, y, z]/(xy, xz)$ at the origin.
:::
