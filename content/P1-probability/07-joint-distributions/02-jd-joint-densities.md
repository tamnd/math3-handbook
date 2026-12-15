---
title: Joint mass functions, joint densities and marginals
---

Toss a fair coin three times. Let $X$ be the number of heads in the first two tosses and $Y$ the number of heads in all three. Each of the 8 sequences has the probability $\frac18$. The pair $(X, Y)$ takes only six values, and we can list the probability of each one in a table. For one variable, a list of probabilities is a probability mass function. For a pair, it is a table with two entries.

## Joint probability mass functions

::: definition def:jd-joint-pmf (Joint probability mass function)
A random vector $(X, Y)$ is discrete if it takes its values in a countable set $S \subseteq \mathbb{R}^2$. Its **joint probability mass function**, or joint pmf, is
$$ p_{X,Y}(x, y) = \mathbb{P}(X = x, \ Y = y) , \qquad (x, y) \in \mathbb{R}^2 . $$
:::

The pair is discrete exactly when $X$ and $Y$ are discrete: if $X$ takes the values in $S_1$ and $Y$ in $S_2$, then $(X, Y)$ takes its values in the countable set $S_1 \times S_2$. The joint pmf is at least 0, it is 0 outside $S$, and its values add up to 1 by countable additivity. For a set $B$ of the plane,
$$ \mathbb{P}\big((X, Y) \in B\big) = \sum_{(x, y) \in B \cap S} p_{X,Y}(x, y) . $$

In the coin example, $X = Y$ when the third toss is a tail, and $Y = X + 1$ when it is a head. So $p_{X,Y}(x, x) = p_{X,Y}(x, x + 1) = \frac12 \, \mathbb{P}(X = x)$, which is $\frac18$, $\frac28$, $\frac18$ for $x = 0, 1, 2$. @fig:jd-joint-pmf-table shows the table. The sums of the rows and of the columns, written in the margins, are the probabilities of $X$ and of $Y$.

::: figure fig:jd-joint-pmf-table {fig=p1-joint-pmf-table width=0.8}
The joint pmf of $X$, the number of heads in the first two of three tosses, and $Y$, the number of heads in all three, in units of $\frac18$. Each row adds up to the probability of $X$ (right margin), each column to the probability of $Y$ (bottom margin). The empty cells have the probability 0.
:::

## Marginals

::: definition def:marginal (Marginal distribution)
Let $(X, Y)$ be a random vector. The distribution of $X$ and the distribution of $Y$ are the **marginal distributions** of $(X, Y)$, or the marginals. In the same way, the marginals of $(X_1, \ldots, X_n)$ are the distributions of the coordinates $X_i$.
:::

The name comes from tables like the one of the figure, where the laws of $X$ and $Y$ stand in the margins. For a discrete pair, the marginals are sums over the rows and the columns.

::: proposition prop:jd-marginal-pmf (Marginal pmfs)
Let $(X, Y)$ be discrete with the values in $S_1 \times S_2$. Then
$$ p_X(x) = \sum_{y \in S_2} p_{X,Y}(x, y) , \qquad p_Y(y) = \sum_{x \in S_1} p_{X,Y}(x, y) . $$
:::

::: proof
The event $\{X = x\}$ is the disjoint union of the countably many events $\{X = x, Y = y\}$, $y \in S_2$, since $Y$ takes one value in $S_2$. Countable additivity gives the first formula. The second one is the same with the roles exchanged.
:::

In the coin example, $p_X = (\frac14, \frac12, \frac14)$ on $\{0, 1, 2\}$ and $p_Y = (\frac18, \frac38, \frac38, \frac18)$ on $\{0, 1, 2, 3\}$. These are the laws $\operatorname{Bin}(2, \frac12)$ and $\operatorname{Bin}(3, \frac12)$ of Chapter 5, as they must be.

## Joint densities

For a point in a region of the plane, such as the dart of @sec:jd-random-vectors, a table does not work: each single point has the probability 0. As for one variable, we use a density, now a function of two variables, and we compute probabilities as volumes under its graph.

We need double integrals, from N2, Chapter 10. A function $f$ on the plane is piecewise continuous if it is continuous except on finitely many lines and graphs of continuous functions. For such an $f \ge 0$ and a region $B$ bounded by finitely many such curves, the double integral $\iint_B f(x, y) \, dx \, dy$ is the volume under the graph of $f$ over $B$. It can be computed as an iterated integral in either order, also when $B$ is unbounded, with the value $\infty$ allowed. N2 proves this for bounded regions, and the unbounded case follows by letting the region grow. We use this fact without further comment, and only for functions $f \ge 0$ or for integrals that converge absolutely.

::: definition def:joint-density (Joint density)
A **joint density** of a random vector $(X, Y)$ is a piecewise continuous function $f : \mathbb{R}^2 \to [0, \infty)$ such that
$$ \mathbb{P}(a < X \le b, \ c < Y \le d) = \int_a^b \!\! \int_c^d f(x, y) \, dy \, dx $$
for all $a < b$ and $c < d$. We write $f_{X,Y}$ for a joint density of $(X, Y)$. A joint density of $(X_1, \ldots, X_n)$ is defined in the same way with boxes in $\mathbb{R}^n$.
:::

From the rectangles we get the other regions. Let $B$ be a region bounded by finitely many lines and graphs. Then
$$ \mathbb{P}\big((X, Y) \in B\big) = \iint_B f_{X,Y}(x, y) \, dx \, dy . $$
For a half-plane or a quadrant this follows from the definition and the continuity of probability. In general both sides are probabilities on the Borel sets that agree on rectangles, and N6 proves that they agree everywhere. In particular $F_{X,Y}(x, y) = \int_{-\infty}^x \int_{-\infty}^y f$, the total volume under $f$ is 1, and at a point where $f$ is continuous, $\partial^2 F_{X,Y} / \partial x \, \partial y = f$. @fig:jd-joint-density-surface shows a joint density as a surface.

::: figure fig:jd-joint-density-surface {fig=p1-joint-density-surface width=0.85}
The joint density $f(x, y) = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$ of the two coordinates of a dart, over the square $[-3, 3]^2$. The volume over the dark square $(0, 1] \times (0, 1]$ is the probability that the dart lands there, about $0.117$.
:::

The density of the figure is the product $\varphi(x) \varphi(y)$ of two standard normal densities $\varphi(t) = e^{-t^2/2} / \sqrt{2\pi}$ of Chapter 6. The volume over the square $(0, 1]^2$ is $\big(\int_0^1 \varphi\big)^2 \approx 0.3413^2 \approx 0.1165$.

::: proposition prop:jd-marginal-density (Marginal densities)
Let $(X, Y)$ have the joint density $f$. Then $X$ and $Y$ have densities, and
$$ f_X(x) = \int_{-\infty}^{\infty} f(x, y) \, dy , \qquad f_Y(y) = \int_{-\infty}^{\infty} f(x, y) \, dx $$
are densities of $X$ and $Y$, at each point where the integrals are piecewise continuous functions.
:::

::: proof
The event $\{X \le x\}$ is $\{(X, Y) \in B\}$ for the half-plane $B = (-\infty, x] \times \mathbb{R}$. Compute the volume over $B$ as an iterated integral with the integral in $y$ inside:
$$ F_X(x) = \iint_B f = \int_{-\infty}^{x} \Big( \int_{-\infty}^{\infty} f(u, y) \, dy \Big) du = \int_{-\infty}^{x} f_X(u) \, du . $$
This is the definition of a density (@def:density). The proof for $Y$ is the same with the integral in $x$ inside.
:::

The density version is the sum over a row, with the sum replaced by an integral. The marginal density "projects" the joint density onto an axis: it collects the volume along each line $x = $ const.

::: example ex:jd-x-plus-y (A density on the square)
Let $(X, Y)$ have the joint density $f(x, y) = x + y$ on the unit square $[0, 1]^2$, and 0 outside. The total volume is $\int_0^1 \int_0^1 (x + y) \, dy \, dx = \int_0^1 (x + \frac12) \, dx = 1$, so $f$ is a density. The inner integral is the marginal: $f_X(x) = x + \frac12$ on $[0, 1]$, and by symmetry $f_Y(y) = y + \frac12$. The probability that $X + Y \le 1$ is the volume over the triangle under the line $x + y = 1$:
$$ \mathbb{P}(X + Y \le 1) = \int_0^1 \int_0^{1-x} (x + y) \, dy \, dx = \int_0^1 \Big( x(1 - x) + \frac{(1 - x)^2}{2} \Big) dx = \int_0^1 \frac{1 - x^2}{2} \, dx = \frac13 . $$
:::

::: example ex:jd-min-max-density (A worked example: the smaller and the larger value)
In @ex:jd-min-max-cdf we found $F_{X,Y}(x, y) = 2xy - x^2$ for $0 \le x \le y \le 1$, where $X$ and $Y$ are the smaller and the larger coordinate of a uniform point of the square. There $\partial^2 F / \partial x \, \partial y = 2$. Where $x > y$, the function $F = y^2$ does not depend on $x$, so the mixed derivative is 0. This suggests the joint density
$$ f_{X,Y}(x, y) = 2 \quad \text{for } 0 \le x \le y \le 1 , \qquad 0 \text{ otherwise} . $$
We check the definition on a quadrant: for $0 \le x \le y \le 1$, $\int_0^x \int_u^y 2 \, dv \, du = \int_0^x 2(y - u) \, du = 2xy - x^2$, as required, and the rectangle formula of @thm:jd-joint-cdf-properties gives the rectangles. The marginals are
$$ f_X(x) = \int_x^1 2 \, dy = 2(1 - x) , \qquad f_Y(y) = \int_0^y 2 \, dx = 2y , \qquad 0 \le x, y \le 1 . $$
So the smaller value tends to be near 0 and the larger near 1. @fig:jd-marginal-projection shows the triangle and the two marginals.
:::

::: figure fig:jd-marginal-projection {fig=p1-marginal-projection width=0.8}
The smaller value $X$ and the larger value $Y$ of two independent uniform numbers. The joint density is 2 on the shaded triangle, and the dots are 300 simulated pairs. Below the triangle is the marginal density $f_X(x) = 2(1 - x)$, and on the left, turned by a right angle, the marginal density $f_Y(y) = 2y$.
:::

A non-example: let $X$ be uniform on $[0, 1]$ and $Y = X$. Each of $X$ and $Y$ has a density, but the pair has no joint density. All the probability is on the diagonal $\{y = x\}$, so $\mathbb{P}((X, Y) \in D) = 1$ for the diagonal $D$. If a joint density $f$ existed, the probability of a thin strip $D_\varepsilon = \{|y - x| \le \varepsilon\}$ inside the square would be $\iint_{D_\varepsilon} f$, and this tends to 0 as $\varepsilon \to 0$. But the strip contains $D$, so its probability is 1.

## Expectations of functions of two variables

For one variable, the law of the unconscious statistician (@thm:lotus) computes $\mathbb{E}[g(X)]$ from the law of $X$. The same holds for a pair.

::: theorem thm:jd-lotus (Expectation of a function of two variables)
Let $(X, Y)$ be a random vector and $g : \mathbb{R}^2 \to \mathbb{R}$ a function such that $g(X, Y)$ is a random variable.

1. If $(X, Y)$ is discrete with the values in $S$, then $g(X, Y)$ is integrable exactly when $\sum_{(x, y) \in S} |g(x, y)| \, p_{X,Y}(x, y) < \infty$, and then $\mathbb{E}[g(X, Y)] = \sum_{(x, y) \in S} g(x, y) \, p_{X,Y}(x, y)$.
2. If $(X, Y)$ has the joint density $f$ and $g$ is piecewise continuous, then $g(X, Y)$ is integrable exactly when $\iint |g| f < \infty$, and then
$$ \mathbb{E}[g(X, Y)] = \iint_{\mathbb{R}^2} g(x, y) \, f(x, y) \, dx \, dy . $$
:::

::: proof
Part 1 has the proof of part 1 of @thm:lotus, word for word: group the points $(x, y)$ of $S$ by the value of $g$. Part 2 is proved in N6. For a $g$ that takes finitely many values $v_k$ on regions $B_k$, it follows from $\mathbb{P}(g(X, Y) = v_k) = \iint_{B_k} f$.
:::

For the density $x + y$ of @ex:jd-x-plus-y, for example, $\mathbb{E}[XY] = \int_0^1 \int_0^1 xy(x + y) \, dy \, dx = 2 \int_0^1 \int_0^1 x^2 y \, dy \, dx = \frac13$.

::: pitfall pit:jd-no-joint-density (Two densities do not give a joint density)
If $X$ and $Y$ each have a density, the pair $(X, Y)$ need not have a joint density, as the non-example $Y = X$ shows. Also, a joint density must integrate to 1 over the plane, not over a line. Before you integrate, check that the formula you use is a joint density of the pair, and find the region where it is not 0.
:::

::: check chk:jd-joint-densities
1. In the coin example, find $\mathbb{P}(X = Y)$ and $\mathbb{P}(Y - X = 1)$ from the table.
2. Let $f(x, y) = c\,xy$ on $[0, 1] \times [0, 2]$ and 0 outside. Find $c$ and the marginal densities.
3. For the smaller and the larger value of @ex:jd-min-max-density, find $\mathbb{P}(Y > 2X)$.
4. Use @thm:jd-lotus to find $\mathbb{E}[\max(X, Y)]$ for two fair dice.
:::
