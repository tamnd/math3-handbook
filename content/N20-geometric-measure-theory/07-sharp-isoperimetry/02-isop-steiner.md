---
title: Symmetrization
---

In Chapter 1 the Steiner symmetrization turned a set into a symmetric one of the same volume. There we needed the diameter. Now we study the perimeter.

We write a point of $\mathbb{R}^n$ as $x = (z, t)$ with $z \in \mathbb{R}^{n-1}$ and $t \in \mathbb{R}$. Let $E$ be measurable with $|E| < \infty$. Its *section* over $z$ is $E_z = \{ t : (z, t) \in E \}$, and $v(z) = |E_z|$ is the length of the section. By Tonelli's theorem $v$ is measurable with $\int v = |E|$. The symmetrization in the direction $e_n$ is
$$ E^s = \{ (z, t) : |t| < \tfrac12 v(z) \} . $$ {#eq:isop-symmetrization}
Up to a null set it is the set of @def:hcov-steiner. For another direction we turn the space first. @fig:isop-steiner shows a polygon after some symmetrizations in several directions.

::: figure fig:isop-steiner {fig=n20-isop-steiner width=0.95}
A polygon, and the sets after one, two and six symmetrizations in random directions. The dashed line is the axis of the last symmetrization. The area is the same each time, and the perimeter falls.
:::

## What the sections know

For a smooth set the perimeter is the integral of the length of the unit normal $\nu = (\nu', \nu_n)$ over the boundary. The projection of the boundary to $\mathbb{R}^{n-1}$ turns $|\nu_n|$ into the number of the boundary points over $z$. The part $\nu'$ belongs to the change of $v$. So we collect both numbers in one vector measure. For $h \in L^1(\mathbb{R}^{n-1})$ and $v \in BV(\mathbb{R}^{n-1})$ let $(h \, dz, Dv)$ be the measure on $\mathbb{R}^{n-1}$ with values in $\mathbb{R} \times \mathbb{R}^{n-1}$ whose first component has the density $h$, and whose other components are those of $Dv$.

::: lemma lem:isop-sections (Perimeter and sections)
Let $|E| < \infty$ and $P(E) < \infty$, and let $N(z) \in [0, \infty]$ be the perimeter of the section $E_z$ on the line. Then $N$ is measurable, $\int N \le P(E)$, and $v \in BV(\mathbb{R}^{n-1})$. Moreover:

1. For every open set $W \subset \mathbb{R}^{n-1}$ we have $|(N \, dz, Dv)|(W) \le P(E; W \times \mathbb{R})$.
2. The set $\{v > 0\}$ has finite measure, and $P(E^s) \le |(2 \cdot 1_{\{v > 0\}} \, dz, Dv)|(\mathbb{R}^{n-1})$.
:::

::: proof
We may take $E$ as a Borel set, and $v < \infty$ everywhere, since we can remove a null set.

*Part 1.* The functions $\varphi \in C_c^1(\mathbb{R})$ with $|\varphi| \le 1$ form a separable space for the norm $\sup |\varphi| + \sup |\varphi'|$. Let $\varphi_1 = 0, \varphi_2, \varphi_3, \dots$ be dense in it, and let $a_j(z) = \int_{E_z} \varphi_j' \, dt$. These functions are measurable and at most $C_j v$, so they are integrable. Because $|E_z| < \infty$, uniform convergence of the derivatives is enough for the convergence of these integrals. So $N(z) = \sup_j a_j(z)$, and $N$ is measurable. Let $N_k = \max_{j \le k} a_j \ge 0$. There are disjoint measurable sets $A_1, \dots, A_k$ with union $\mathbb{R}^{n-1}$ such that $N_k = a_j$ on $A_j$.

Take $\eta \in C_c^1(W)$ and $Y \in C_c^1(W; \mathbb{R}^{n-1})$ with $\eta \ge 0$ and $\eta^2 + |Y|^2 \le 1$. Let $g_j = 1_{A_j} * \rho_\varepsilon$. So $g_j \ge 0$ and $\sum_j g_j = 1$. Let $\chi \in C_c^1(\mathbb{R})$ with $0 \le \chi \le 1$ and $\chi = 1$ on $[-1, 1]$. The field
$$ X(z, t) = \Big( \chi \big( \tfrac tR \big) Y(z) , \ \eta(z) \sum_{j \le k} g_j(z) \varphi_j(t) \Big) $$ {#eq:isop-test-field}
is in $C_c^1(W \times \mathbb{R}; \mathbb{R}^n)$ with $|X| \le 1$. So
$$ P(E; W \times \mathbb{R}) \ge \int_E \operatorname{div} X = \int_W \int_{E_z} \chi \big( \tfrac tR \big) \operatorname{div} Y \, dt \, dz + \int_W \eta \sum_{j \le k} g_j a_j \, dz . $$
Let $R \to \infty$. Then let $\varepsilon \to 0$ along a sequence with $g_j \to 1_{A_j}$ almost everywhere, and at last $k \to \infty$. The convergence theorems give
$$ P(E; W \times \mathbb{R}) \ge \int_W v \operatorname{div} Y \, dz + \int_W \eta N \, dz . $$ {#eq:isop-sections}
With $\eta = 0$ we see that $v \in BV(\mathbb{R}^{n-1})$, and with $Y = 0$ that $\int N \le P(E)$. So the right side of @eq:isop-sections is the integral of $(\eta, Y)$ with respect to the vector measure $\lambda = (N \, dz, -Dv)$. By @eq:hcov-variation-sup the number $|\lambda|(W)$ is the supremum of $\int \psi \cdot d\lambda$ over all $\psi \in C_c(W; \mathbb{R}^n)$ with $|\psi| \le 1$. If we replace the first component of $\psi$ by its absolute value, then the integral does not fall. A mollification makes $\psi$ smooth. So the pairs $(\eta, Y)$ of the proof give the whole supremum. Hence $|\lambda|(W) \le P(E; W \times \mathbb{R})$, and $|\lambda| = |(N \, dz, Dv)|$.

*Part 2.* If $0 < v(z) < \infty$, then neither $E_z$ nor its complement is a null set. So $N(z) \ge 2$ by @prop:fper-line, and $|\{v > 0\}| \le \frac12 P(E)$. Write $g = 1_{\{v > 0\}}$ and $\lambda_2 = (2g \, dz, Dv)$.

First let $w \ge 0$ be a Lipschitz function on $\mathbb{R}^{n-1}$ with compact support, and let $E_w = \{ |t| < \frac12 w(z) \}$. We show
$$ P(E_w) \le \int_{\{w > 0\}} \sqrt{4 + |\nabla w|^2} \, dz . $$ {#eq:isop-two-graphs}
Let $X = (X', X_n) \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ with $|X| \le 1$. The field $I(z) = \int_{-w/2}^{w/2} X'(z, t) \, dt$ is Lipschitz with compact support, so $\int \operatorname{div} I = 0$. We write $X^\pm$ for the values of $X$ at $(z, \pm \frac12 w(z))$. The derivative of an integral with moving ends gives
$$ \int_{E_w} \operatorname{div} X = \int_{\{w > 0\}} \Big( X_n^+ - X_n^- - \tfrac12 \nabla w \cdot (X'^+ + X'^-) \Big) \, dz . $$
Each of the two signs contributes at most $\sqrt{1 + \frac14 |\nabla w|^2}$. This proves @eq:isop-two-graphs.

Now let $v_\varepsilon = v * \rho_\varepsilon$ and $g_\varepsilon = g * \rho_\varepsilon$, and fix $\delta > 0$. The smooth function $v_\varepsilon$ tends to $0$ at infinity because $v$ is integrable. So $w = (v_\varepsilon - \delta)^+$ is Lipschitz with compact support, and $\nabla w = \nabla v_\varepsilon$ on $\{v_\varepsilon > \delta\}$. The function $(2 g_\varepsilon, \nabla v_\varepsilon)$ is the mollification of $\lambda_2$, so the integral of its length is at most $|\lambda_2|(\mathbb{R}^{n-1})$. On $\{v_\varepsilon > \delta\}$ the change from $g_\varepsilon$ to $1$ costs at most $2(1 - g_\varepsilon) = 2(1 - g) + 2(g - g_\varepsilon)$. Hence
$$ P(E_w) \le |\lambda_2|(\mathbb{R}^{n-1}) + 2 \, |\{v_\varepsilon > \delta, \, v = 0\}| + 2 \int |g - g_\varepsilon| \, dz . $$
The middle term is at most $\frac2\delta \int |v_\varepsilon - v|$. So for $\varepsilon \to 0$ the last two terms tend to $0$. The volume of $E_w \Delta E_{w'}$ is $\int |w - w'|$. So by @prop:fper-semicontinuous the set $E_{(v - \delta)^+}$ has at most the perimeter $|\lambda_2|(\mathbb{R}^{n-1})$. Let $\delta \to 0$ and use the semicontinuity again.
:::

## The theorem

::: theorem thm:isop-steiner (Symmetrization and perimeter)
Let $E \subset \mathbb{R}^n$ be measurable with $|E| < \infty$. Then $|E^s| = |E|$ and $P(E^s) \le P(E)$. If $P(E^s) = P(E) < \infty$, then for almost every $z$ with $v(z) > 0$ the section $E_z$ is an interval, up to a null set.
:::

::: proof
The volumes are equal by Tonelli's theorem. Let $P(E) < \infty$. We use the decomposition of Lebesgue (@thm:radn-lebesgue-decomposition) for the positive and the negative part of each component. So $Dv = p \, dz + \mu$ with $p \in L^1(\mathbb{R}^{n-1}; \mathbb{R}^{n-1})$ and a measure $\mu$ that lives on a null set. For $h \in L^1$ this gives
$$ |(h \, dz, Dv)|(\mathbb{R}^{n-1}) = \int \sqrt{h^2 + |p|^2} \, dz + |\mu|(\mathbb{R}^{n-1}) . $$ {#eq:isop-variation-pair}
Let $h_0 = 2 \cdot 1_{\{v > 0\}}$. We have $N \ge h_0$, because $N(z) \ge 2$ for $v(z) > 0$. So @lem:isop-sections and @eq:isop-variation-pair give
$$ P(E) - P(E^s) \ge \int \Big( \sqrt{N^2 + |p|^2} - \sqrt{h_0^2 + |p|^2} \Big) \, dz \ge 0 . $$ {#eq:isop-steiner-gap}
If $P(E) = P(E^s)$, then $N = 2$ almost everywhere on $\{v > 0\}$. By @prop:fper-line a set on the line with the perimeter $2$ and a finite positive length is an interval, up to a null set.
:::

::: example ex:isop-kept-perimeter (The perimeter can stay the same)
Let $E = ([0, 1] \times [0, 1]) \cup ([1, 2] \times [y, y + 2])$ in the plane with $-1 \le y \le 0$, and symmetrize in the vertical direction. Each vertical line meets $E$ in a segment. The horizontal edges have the total length $4$. The vertical edges have the lengths $1$ and $2$, and the step between the two rectangles gives $|y| + |y + 2 - 1| = 1$. So $P(E) = 8$. The set $E^s$ is the union of $[0, 1] \times [-\frac12, \frac12]$ and $[1, 2] \times [-1, 1]$, up to its boundary, and it is the case $y = -\frac12$ after a shift. So $P(E^s) = 8$ too. For $y = 0$ the set $E$ has the shape of the letter L, and no horizontal line is an axis of symmetry.

For $y = \frac12$ the step gives $\frac12 + \frac32 = 2$, so $P(E) = 9$. All sections are segments, and the perimeter still falls to $8$. So the condition of @thm:isop-steiner is necessary for equality, and it is not sufficient.
:::

The right triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ has the perimeter $2 + \sqrt2 = 3.414$. The vertical symmetrization is the triangle with the corners $(0, \pm\frac12)$ and $(1, 0)$. Its perimeter is $1 + \sqrt5 = 3.236$. The disc of the same area has the perimeter $\sqrt{2\pi} = 2.507$. So one symmetrization gives a better set, and not at once the best one.

::: check chk:isop-steiner
1. Two disjoint discs of radius $1$ lie one above the other. Which number is $N(z)$, and what is the perimeter of $E^s$?
2. The same two discs lie next to each other with disjoint projections. What is $E^s$?
3. Where does the proof of part 2 of @lem:isop-sections use that $\{v > 0\}$ has finite measure?
:::
