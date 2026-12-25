---
title: The measure of Gauss
---

Lebesgue measure is not invariant: the set $\{ x : a_1(x) = 1 \}$ has the length $\frac12$, but its preimage has the length $\sum_k m(I(k, 1)) = \sum_k \frac{1}{(k + 1)(2k + 1)} = 0.386$.

::: definition def:gkm-gauss-measure (Gauss measure)
The **Gauss measure** is the probability $\mu$ on $[0, 1)$ with
$$ \mu(E) = \frac{1}{\log 2} \int_E \frac{dx}{1 + x} . $$ {#eq:gkm-gauss-measure}
:::

An interval $(a, b)$ has $\mu((a, b)) = \log_2 \frac{1 + b}{1 + a}$. The density lies between $\frac{1}{2 \log 2} = 0.7213$ and $\frac{1}{\log 2} = 1.4427$, so
$$ \frac{1}{2 \log 2} \, m(E) \le \mu(E) \le \frac{1}{\log 2} \, m(E) $$ {#eq:gkm-compare}
for each Borel set $E$. So $m$ and $\mu$ have the same null sets.

::: theorem thm:gkm-gauss-measure (Invariance of the Gauss measure)
The map $G$ keeps the Gauss measure, so $([0, 1), \mu, G)$ is a system.
:::

::: proof
@ex:mps-gauss checks that $\mathcal{L}\rho = \rho$ for the density $\rho$ of $\mu$. Here is a proof with intervals. The sets $[0, t)$ with $0 < t \le 1$ form a π-system that generates the Borel sets, so by @prop:mps-pi-system it is enough to test them. Apart from the rational numbers, the set $G^{-1}[0, t)$ is the union of the intervals $(\frac{1}{k + t}, \frac1k)$, $k \ge 1$. So
$$ \mu(G^{-1}[0, t)) = \sum_{k \ge 1} \log_2 \frac{1 + \frac1k}{1 + \frac{1}{k + t}} = \sum_{k \ge 1} \Big( \log_2 \frac{k + 1}{k + 1 + t} - \log_2 \frac{k}{k + t} \Big) . $$
The sum telescopes to $\log_2(1 + t) = \mu([0, t))$, since $\log_2 \frac{K + 1}{K + 1 + t} \to 0$.
:::

In @fig:gkm-map the Gauss measures of the preimages of $E$ add up to the measure of $E$.

::: figure fig:gkm-map {fig=n16-gkm-map width=0.75}
The first branches of $G$ with $E = [0.4, 0.7]$ on the vertical axis and its preimages on the horizontal axis. We have $\mu(E) = 0.2801$, and the first three preimages have the measures $0.1102$, $0.0479$ and $0.0268$.
:::

## Where the density comes from

The proof checks the density, but it does not say how to find it. The map $G$ forgets the first digit. Let us keep the digits that it forgets in a second coordinate $y$: when $x$ becomes $Gx$, then $y$ gets the new first digit $a_1(x)$.

::: proposition prop:gkm-extension (Natural extension of the Gauss map)
On $X \times X$ let
$$ \widehat{G}(x, y) = \Big( Gx, \ \frac{1}{a_1(x) + y} \Big) , \qquad \widehat\mu(E) = \frac{1}{\log 2} \iint_E \frac{dx \, dy}{(1 + xy)^2} . $$ {#eq:gkm-extension}

1. The map $\widehat{G}$ is one-to-one from $X \times X$ onto itself, and it keeps the probability $\widehat\mu$.
2. The first coordinate sends $\widehat\mu$ to $\mu$.
3. The system $(X \times X, \widehat\mu, \widehat{G})$ is isomorphic to the natural extension of $(X, \mu, G)$.
:::

::: proof
1. A point $(u, v) \in X \times X$ has exactly one preimage: $a_1(x)$ must be $k = a_1(v)$, and then $y = \frac1v - k$ and $x = \frac{1}{k + u}$. On the strip $a_1(x) = k$ we have $u = \frac1x - k$ and $v = \frac{1}{k + y}$. So the Jacobian determinant has the absolute value $x^{-2} (k + y)^{-2}$, and $1 + uv = \frac{1/x + y}{k + y} = \frac{1 + xy}{x (k + y)}$. So $(1 + uv)^{-2} \, du \, dv = (1 + xy)^{-2} \, dx \, dy$. By the change of variables (@thm:cvar-change-of-variables) $\widehat{G}$ keeps $\widehat\mu$ on each strip. The images of the strips are disjoint, and they fill $X \times X$.
2. For $0 < x < 1$ we have $\int_0^1 \frac{dy}{(1 + xy)^2} = \frac1x \big( 1 - \frac{1}{1 + x} \big) = \frac{1}{1 + x}$. So the image has the density of $\mu$, and $\widehat\mu$ is a probability.
3. A point of the natural extension of @thm:mps-natural-extension is a history $(x_0, x_1, \dots)$ in $X$ with $G x_{i+1} = x_i$. Send $(x, y)$ to the history of the first coordinates of $\widehat{G}^{-i}(x, y)$. With $y = [0; b_1, b_2, \dots]$ it is $x_0 = x$ and $x_i = [0; b_i, \dots, b_1, a_1, a_2, \dots]$. So the map is one-to-one, and it is onto, since $b_i = a_1(x_i)$ can be read from the history. It is measurable, and so is its inverse, since $y$ is the limit of the numbers $[0; a_1(x_1), \dots, a_1(x_n)]$. It carries $\widehat{G}$ to the map of the natural extension. For each $n$ the coordinate $x_n$ has the law $\mu$, by 1 and 2. By part 1 of @thm:mps-natural-extension there is only one such probability.
:::

The density $(1 + xy)^{-2}$ is symmetric in $x$ and $y$. So the digits have the same law when we read them from right to left.

By @fig:gkm-extension $\widehat{G}$ works like the baker's map of @prop:mps-baker, with infinitely many strips.

::: figure fig:gkm-extension {fig=n16-gkm-extension width=0.95}
Left: the square with curves on which the density of $\widehat\mu$ is constant, and the strips $a_1(x) = 1, 2, 3$. Right: their images under $\widehat{G}$, which are the strips $a_1(y) = 1, 2, 3$. A strip and its image have the same measure.
:::

The factors in @eq:gkm-matrix are symmetric. So the transposed product, with the rows $(p_{n-1}, q_{n-1})$ and $(p_n, q_n)$, is the product for the digits in the reverse order. Its second column gives
$$ \frac{q_{n-1}}{q_n} = [0; a_n, a_{n-1}, \dots, a_1] . $$ {#eq:gkm-reverse}
If we use the formula of $\widehat{G}$ also for $y = 0$, then $\widehat{G}^n(x, 0) = \big( G^n x, \frac{q_{n-1}(x)}{q_n(x)} \big)$ (see @exr:gkm-pair-law).

::: check chk:gkm-gauss-measure
1. Compute $\mu(I(k))$ for the interval $I(k)$ of rank $1$.
2. Compute $\mu(I(1, 2))$ and compare it with the length $\frac{1}{12}$.
3. Which point of $X \times X$ does $\widehat{G}$ keep in the strip $a_1(x) = 1$?
:::
