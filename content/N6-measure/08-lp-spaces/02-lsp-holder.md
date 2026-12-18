---
title: The inequalities of Young, Hölder and Minkowski
---

Two exponents $p, q \in [1, \infty]$ with $\frac1p + \frac1q = 1$, where $\frac1\infty = 0$, are **conjugate exponents**. So $1$ and $\infty$ are conjugate, $2$ is its own conjugate, and $3$ and $\frac32$ are conjugate. For $1 < p < \infty$ the conjugate is $q = \frac{p}{p - 1}$, and $(p - 1)(q - 1) = 1$.

## Young's inequality for products

@fig:lsp-young draws the curve $y = x^{p - 1}$ for $p = 3$. Since $(p - 1)(q - 1) = 1$, the same curve is $x = y^{q - 1}$.

::: figure fig:lsp-young {fig=n6-lsp-young width=0.85}
The curve $y = x^{p - 1}$ for $p = 3$, with $a = 1.2$. The area under the curve over $[0, a]$ is $\frac{a^p}{p}$ (blue), and the area to the left of the curve up to the height $b$ is $\frac{b^q}{q}$ (orange). Together they cover the rectangle $[0, a] \times [0, b]$. Left: $b = 1 < a^{p - 1}$. Right: $b = 2 > a^{p - 1}$. The part outside the rectangle is the gap in @eq:lsp-young-ab.
:::

::: proposition prop:lsp-young-ab (Young's inequality for products)
Let $1 < p < \infty$, let $q$ be its conjugate, and let $a, b \ge 0$. Then
$$ ab \le \frac{a^p}{p} + \frac{b^q}{q} , $$ {#eq:lsp-young-ab}
with equality exactly when $b = a^{p - 1}$.
:::

::: proof
The areas are $\int_0^a x^{p - 1} \, dx = \frac{a^p}{p}$ and $\int_0^b y^{q - 1} \, dy = \frac{b^q}{q}$. Each point $(x, y)$ of the rectangle $[0, a] \times [0, b]$ has $y \le x^{p - 1}$, so it lies under the curve, or $y > x^{p - 1}$, that is, $x < y^{q - 1}$, so it lies to the left of the curve. Hence $ab \le \frac{a^p}{p} + \frac{b^q}{q}$. The two regions meet only on the curve, which has area $0$, so the difference of the two sides is the area of the parts of the regions outside the rectangle. If $b = a^{p - 1}$, the curve passes through the corner $(a, b)$. Then the region under the curve lies below the height $b$, and the region to the left of the curve lies to the left of $x = a$, so the difference is $0$. If $b < a^{p - 1}$, then $b^{q - 1} < a$, and the region under the curve contains the points with $b^{q - 1} < x < a$ and $b < y < x^{p - 1}$. This set has positive area and lies above the rectangle. If $b > a^{p - 1}$, the region to the left of the curve contains in the same way a set of positive area to the right of the rectangle. In both cases the inequality is strict.
:::

## Hölder's inequality

For example, let $f(x) = x$ and $g(x) = x^2$ on $[0, 1]$. Then $\int f g = \frac14$, while $\lVert f \rVert_2 \lVert g \rVert_2 = (\frac13 \cdot \frac15)^{1/2} \approx 0.258$. The theorem says that the first number never exceeds the second.

::: theorem thm:lsp-holder (Hölder's inequality)
Let $p$ and $q$ be conjugate exponents, and let $f$ and $g$ be functions. Then
$$ \lVert f g \rVert_1 \le \lVert f \rVert_p \, \lVert g \rVert_q . $$ {#eq:lsp-holder}
For $1 < p < \infty$ and $0 < \lVert f \rVert_p, \lVert g \rVert_q < \infty$, equality holds exactly when $|f|^p / \lVert f \rVert_p^p = |g|^q / \lVert g \rVert_q^q$ almost everywhere.
:::

::: proof
For $p = 1$, $|f g| \le |f| \, \lVert g \rVert_\infty$ almost everywhere; integrate. The case $p = \infty$ is the same. Let $1 < p < \infty$. If $\lVert f \rVert_p = 0$, then $f = 0$ almost everywhere, and both sides are $0$. The same holds for $g$. If one norm is $\infty$ and the other is not $0$, there is nothing to prove. Otherwise put $F = |f| / \lVert f \rVert_p$ and $G = |g| / \lVert g \rVert_q$, so that $\int F^p = \int G^q = 1$. By @eq:lsp-young-ab at each point,
$$ \int F G \, d\mu \le \frac1p \int F^p \, d\mu + \frac1q \int G^q \, d\mu = 1 , $$
and @eq:lsp-holder follows. Equality holds exactly when the function $\frac{F^p}{p} + \frac{G^q}{q} - F G \ge 0$ has integral $0$, so it is $0$ almost everywhere. By @prop:lsp-young-ab this means $G = F^{p - 1}$, that is $G^q = F^p$, almost everywhere.
:::

This is **Hölder's inequality**. For $p = q = 2$ it is the Cauchy-Schwarz inequality $\int |f g| \le \lVert f \rVert_2 \lVert g \rVert_2$. In the example above, $g / f = x$ is not constant, so the inequality is strict.

## Minkowski's inequality

::: theorem thm:lsp-minkowski (Minkowski's inequality)
Let $1 \le p \le \infty$ and $f, g \in L^p(\mu)$. Then $\lVert f + g \rVert_p \le \lVert f \rVert_p + \lVert g \rVert_p$.
:::

::: proof
For $p = 1$, integrate $|f + g| \le |f| + |g|$. For $p = \infty$, this is the bound of @sec:lsp-norms. Let $1 < p < \infty$. By @eq:lsp-sum-bound, $\lVert f + g \rVert_p < \infty$. Since $(p - 1) q = p$, Hölder's inequality gives
$$ \int |f| \, |f + g|^{p - 1} \le \lVert f \rVert_p \Big( \int |f + g|^p \Big)^{1/q} = \lVert f \rVert_p \, \lVert f + g \rVert_p^{p - 1} , $$
and the same with $g$ in place of $f$. Add the two and use $|f + g|^p \le (|f| + |g|) \, |f + g|^{p - 1}$:
$$ \lVert f + g \rVert_p^p \le \big( \lVert f \rVert_p + \lVert g \rVert_p \big) \lVert f + g \rVert_p^{p - 1} . $$
If $\lVert f + g \rVert_p > 0$, divide by $\lVert f + g \rVert_p^{p - 1}$.
:::

This is **Minkowski's inequality**, the triangle inequality of $\lVert \cdot \rVert_p$. So $L^p(\mu)$ is a normed space for $1 \le p \le \infty$, with the distance $\lVert f - g \rVert_p$. For $p = 1$, equality holds whenever $f g \ge 0$. This is why the unit ball of $p = 1$ in @fig:lsp-unit-balls has flat sides.

## Jensen's inequality

On a probability space the integral is a mean, and a convex function of a mean is at most the mean of the convex function. With $\varphi(t) = t^2$ this says $(\int f)^2 \le \int f^2$.

::: proposition prop:lsp-jensen (Jensen's inequality)
Let $\mu(X) = 1$, let $\varphi$ be convex on an open interval $I$, and let $f$ be integrable with values in $I$. Then $\int f \, d\mu \in I$, and
$$ \varphi\Big( \int f \, d\mu \Big) \le \int \varphi \circ f \, d\mu , $$ {#eq:lsp-jensen}
where the right side may be $\infty$.
:::

::: proof
Let $t_0 = \int f$. If $I$ has a left end $\alpha$, then $f - \alpha > 0$, so $\int (f - \alpha) > 0$ by @prop:lint-zero-ae, and $t_0 > \alpha$. The same holds at a right end, so $t_0 \in I$. By @lem:mvt-three-chords, each slope of a chord of $\varphi$ to the left of $t_0$ is at most each slope of a chord to the right. So there is a number $c$ between them with
$$ \varphi(t) \ge \varphi(t_0) + c \, (t - t_0) \qquad (t \in I) . $$
These bounds on the slopes also make $\varphi$ continuous, so $\varphi \circ f$ is measurable. It lies above the integrable function $\varphi(t_0) + c (f - t_0)$, so its integral is defined, and integrating gives $\int \varphi \circ f \ge \varphi(t_0) + c (t_0 - t_0) = \varphi(t_0)$.
:::

This is **Jensen's inequality**. P1 states it for expectations (@thm:jensen), and @sec:lsp-link-p1 compares the two.

## Inclusions

On $(0, 1)$ the function $x^{-a}$ with $a > 0$ lies in $L^p$ exactly when $a p < 1$, since $\int_0^1 x^{-ap} \, dx$ is finite exactly then. On $(1, \infty)$ it lies in $L^p$ exactly when $a p > 1$. Near $0$ a large power makes a peak worse. Near $\infty$ it makes a tail better. @fig:lsp-inclusions draws the two cases.

::: figure fig:lsp-inclusions {fig=n6-lsp-inclusions width=0.95}
Left: $x^{-1/2}$ on $(0, 1]$ (blue) has area $2$, but its square $x^{-1}$ (orange) has infinite area, so $x^{-1/2}$ lies in $L^1(0, 1)$ and not in $L^2(0, 1)$. Right: $x^{-1}$ on $[1, \infty)$ (blue) has infinite area, but its square $x^{-2}$ (orange) has area $1$, so $x^{-1}$ lies in $L^2(1, \infty)$ and not in $L^1(1, \infty)$.
:::

Neither of $L^1(\mathbb{R})$ and $L^2(\mathbb{R})$ contains the other. A finite measure has no tails, and counting measure has no peaks, so in these two cases one inclusion holds.

::: proposition prop:lsp-inclusions (Inclusions)
Let $1 \le p < r \le \infty$.

1. If $\mu(X) < \infty$, then $\lVert f \rVert_p \le \mu(X)^{1/p - 1/r} \lVert f \rVert_r$, so $L^r(\mu) \subseteq L^p(\mu)$.
2. For counting measure on $\mathbb{N}$, $\lVert x \rVert_r \le \lVert x \rVert_p$, so $\ell^p \subseteq \ell^r$.
:::

::: proof
1. For $r = \infty$, $\int |f|^p \le \lVert f \rVert_\infty^p \, \mu(X)$. For $r < \infty$, apply Hölder's inequality to $|f|^p \cdot 1$ with the exponent $\frac{r}{p}$ and its conjugate $\frac{r}{r - p}$:
$$ \int |f|^p \le \Big( \int |f|^r \Big)^{p/r} \mu(X)^{1 - p/r} . $$
Take the power $\frac1p$ of both sides.
2. Both sides scale with $x$, so let $\lVert x \rVert_p = 1$. Then each $|x_k| \le 1$, so $|x_k|^r \le |x_k|^p$ and $\sum_k |x_k|^r \le 1$. For $r = \infty$, each $|x_k| \le \lVert x \rVert_p$.
:::

On a probability space part 1 says that $\lVert f \rVert_p$ increases with $p$, as for the $f$ of @fig:lsp-opening.

::: check chk:lsp-holder
1. Find the conjugates of $4$ and of $\frac54$.
2. Check @eq:lsp-young-ab for $p = 2$, $a = 3$ and $b = 1$. When is it an equality for $a = 3$?
3. For which $p$ does $x^{-1/3}$ lie in $L^p(0, 1)$?
:::
