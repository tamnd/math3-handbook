---
title: A polynomial that does not vanish
---

## Zeros on a grid

A polynomial of degree $t$ in one variable, not zero, has at most $t$ zeros in a field. So on each set of $t + 1$ elements it has a value that is not 0. What can we say with more variables? The polynomial $xy$ is 0 on two whole lines, so a count of the zeros does not help. We put the variables in a grid.

For finite sets $S_1, \dots, S_m \subseteq F$ the *grid* $S_1 \times \dots \times S_m$ is the set of all points $(s_1, \dots, s_m)$ with $s_i \in S_i$. The [total degree]{.idx} of a monomial $x_1^{t_1} \cdots x_m^{t_m}$ is $t_1 + \dots + t_m$, and the total degree $\deg f$ of a polynomial $f \ne 0$ is the largest total degree of its monomials. The Schwartz-Zippel lemma (@thm:gmx-schwartz-zippel) says that $f$ is rarely 0 on a grid $S^m$ with $\lvert S \rvert > \deg f$. The next theorem asks for less: the sets $S_i$ may be much smaller, if we know one coefficient of $f$. The simplest case shows how a coefficient can be read off from values.

::: example ex:capm-two-by-two (The coefficient of $xy$ on a 2 by 2 grid)
Let $f(x, y) = a + bx + cy + dxy + ex^2 + gy^2$ be a polynomial of total degree at most 2. Then
$$ f(1, 1) - f(1, 0) - f(0, 1) + f(0, 0) = d . $$
The terms $a$, $bx$, $cy$, $ex^2$ and $gy^2$ cancel, because each of them does not depend on one of the variables. So if $d \ne 0$, then $f$ is not 0 on all four points of $\{0, 1\}^2$. The polynomial may contain $x^2$ and $y^2$, and we need no information on them.
:::

::: theorem thm:capm-nullstellensatz (Combinatorial Nullstellensatz)
Let $F$ be a field, $m \ge 1$, and $f \in F[x_1, \dots, x_m]$. Let $t_1, \dots, t_m \ge 0$ be whole numbers such that $\deg f = t_1 + \dots + t_m$ and the coefficient of $x_1^{t_1} \cdots x_m^{t_m}$ in $f$ is not 0. Let $S_1, \dots, S_m$ be finite subsets of $F$ with $\lvert S_i \rvert > t_i$ for all $i$. Then there is a point $s \in S_1 \times \dots \times S_m$ with $f(s) \ne 0$.
:::

This is the **Combinatorial Nullstellensatz** of N. Alon [@alon1999]. The proof writes the coefficient as a sum of the values of $f$ on the grid with fixed weights, as in the example.

::: proof
We may remove elements from the sets $S_i$, so let $\lvert S_i \rvert = t_i + 1$.

*One variable.* Let $S \subseteq F$ have $t + 1$ elements. For $a \in S$ let
$$ w_S(a) = \prod_{b \in S, \, b \ne a} \frac{1}{a - b} . $$
We claim that $\sum_{a \in S} w_S(a) \, a^k$ is 0 for $0 \le k < t$ and 1 for $k = t$. The polynomial
$$ g(x) = \sum_{a \in S} a^k \prod_{b \in S, \, b \ne a} \frac{x - b}{a - b} $$
has degree at most $t$ and the value $a^k$ at each $a \in S$. So $g(x) - x^k$ has degree at most $t$ and $t + 1$ zeros, and it is the zero polynomial. The coefficient of $x^t$ in $g(x)$ is $\sum_a w_S(a) a^k$. In $x^k$ it is 0 for $k < t$ and 1 for $k = t$.

*Several variables.* We show that
$$ \sum_{s \in S_1 \times \dots \times S_m} w_{S_1}(s_1) \cdots w_{S_m}(s_m) \, f(s) = \text{the coefficient of } x_1^{t_1} \cdots x_m^{t_m} \text{ in } f . $$ {#eq:capm-coefficient}
Both sides are linear in $f$, so we may take a monomial $f = x_1^{k_1} \cdots x_m^{k_m}$ with $k_1 + \dots + k_m \le t_1 + \dots + t_m$. The left side is the product of the $m$ sums $\sum_{a \in S_i} w_{S_i}(a) a^{k_i}$. If $k_i = t_i$ for all $i$, each factor is 1. Otherwise $k_i < t_i$ for some $i$, because $k_i \ge t_i$ for all $i$ together with the bound on the sum gives $k_i = t_i$ for all $i$. Then the factor of this $i$ is 0. So @eq:capm-coefficient holds.

The right side is not 0. So some value $f(s)$ on the grid is not 0.
:::

@fig:capm-nullstellensatz shows a case with one point left. The polynomial $f = (x^2 + y^2 - 1)(x^2 + y^2 - 2)$ over $\mathbb{R}$ has total degree 4, and $x^2 y^2$ has the coefficient 2. So it cannot be 0 on all of $\{-1, 0, 1\}^2$, and indeed $f(0, 0) = 2$. The weight of the origin in @eq:capm-coefficient is $w_S(0)^2 = \big( \frac{1}{(0 + 1)(0 - 1)} \big)^2 = 1$.

::: figure fig:capm-nullstellensatz {fig=d7-capm-nullstellensatz width=1}
The grid $\{-1, 0, 1\}^2$ and the zero set of $f = (x^2 + y^2 - 1)(x^2 + y^2 - 2)$, two circles with the radii $1$ and $\sqrt 2$. They pass through eight points of the grid. The hollow point is the only one with $f \ne 0$.
:::

::: pitfall pit:capm-top-degree (The monomial must have the top degree)
Let $f = x^2 - x$ over any field, and $S = \{0, 1\}$. The monomial $x$ has the coefficient $-1 \ne 0$, and $\lvert S \rvert > 1$. But $f$ is 0 on $S$. The theorem does not apply, since the total degree of $f$ is 2 and not 1. In the proof the monomials of higher degree are not under control: here $k = 2 > t = 1$. Always check two things: the sum of the $t_i$ is the total degree of $f$, and each $S_i$ has more than $t_i$ elements.
:::

To use the theorem we look for a polynomial $f$ which is 0 on the whole grid if our claim is false. Then we compute one coefficient.

## Covering the cube

How many planes cover the eight vertices of a cube in $\mathbb{R}^3$? Two are enough, $x_1 = 0$ and $x_1 = 1$. Now let the planes cover seven vertices and miss the last one. @fig:capm-cube shows two ways with three planes.

::: figure fig:capm-cube {fig=d7-capm-cube width=1}
Three planes that cover all vertices of the cube but the origin. Left: $x_1 = 1$, $x_2 = 1$ and $x_3 = 1$. Right: $x_1 + x_2 + x_3 = k$ for $k = 1, 2, 3$. The picture shows a small piece of the plane for $k = 3$.
:::

::: theorem thm:capm-cube-cover (Alon and Füredi)
Let $n \ge 1$. Let $H_1, \dots, H_m$ be hyperplanes in $\mathbb{R}^n$ that together contain all vertices of the cube $\{0, 1\}^n$ except exactly one. Then $m \ge n$. For each $n$ there are $n$ such hyperplanes.
:::

::: proof
*Enough.* The hyperplanes $x_i = 1$ for $i = 1, \dots, n$ cover every vertex except $(0, \dots, 0)$. For $n = 1$ this is the point 1 in the line $\mathbb{R}$, a hyperplane of dimension 0.

*Needed.* The map $x_i \mapsto 1 - x_i$ keeps the cube and sends hyperplanes to hyperplanes. So we may assume that the missing vertex is $0$. Then $H_j$ has an equation $a_j \cdot x = b_j$ with $a_j \in \mathbb{R}^n$ and $b_j \ne 0$, where $a \cdot x$ is the usual scalar product. We divide by $b_j$ and get $b_j = 1$. Suppose that $m < n$. Let
$$ f(x) = \prod_{j=1}^{m} (1 - a_j \cdot x) - \prod_{i=1}^{n} (1 - x_i) . $$
The first product has total degree at most $m < n$. So $f$ has total degree $n$, and the coefficient of $x_1 x_2 \cdots x_n$ in $f$ is $-(-1)^n \ne 0$. By @thm:capm-nullstellensatz with $t_i = 1$ and $S_i = \{0, 1\}$ there is a vertex $s$ with $f(s) \ne 0$. For $s = 0$ both products are 1, so $f(0) = 0$. For each other vertex the first product is 0, since $s$ lies in some $H_j$, and the second product is 0, since some $s_i$ is 1. So $f$ is 0 on the whole cube, a contradiction.
:::

Two hyperplanes cover the whole cube for every $n$. So it is expensive to miss exactly one vertex. N. Alon and Z. Füredi proved the theorem in 1993, for more general grids [@alonfuredi1993]. If each of the other vertices must be covered twice, one more hyperplane is needed (@exr:capm-double-cover).

::: check chk:capm-nullstellensatz
1. Let $f = x^2 y + x y^2 + 1$ over $\mathbb{R}$. How large must $S_1$ and $S_2$ be, so that @thm:capm-nullstellensatz gives a point with $f \ne 0$?
2. Where does the proof of @thm:capm-nullstellensatz use that $F$ is a field?
3. In the proof of @thm:capm-cube-cover, what goes wrong for $m = n$?
:::
