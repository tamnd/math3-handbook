---
title: Solutions
---

## Check yourself

::: answer chk:ldiff-averages
1. $A_r f(x) = \frac{1}{2r} \int_{x - r}^{x + r} y^2 \, dy = x^2 + \frac{r^2}{3}$. It tends to $x^2$, with the error $\frac{r^2}{3}$.
2. The half plane holds exactly half of the disc $B(0, r)$, so $A_r f(0) = \frac12$ for every $r$, while $f(0) = 1$.
3. Yes. It is bounded away from $0$, and $\int_{-1}^{1} |x|^{-1/2} \, dx = 4$. So its integral over each bounded set is finite.
:::

::: answer chk:ldiff-vitali-lemma
1. The radii are $1.5$, $1$ and $0.5$, so the order is $(1, 4)$, $(0, 2)$, $(3.5, 4.5)$. It chooses $(1, 4)$, and the other two meet it. Then $3B = (-2, 7)$ holds the union $(0, 4.5)$, and $4.5 \le 3 \cdot 3 = 9$.
2. Take $I = (0, 1)$ and $J = (0, 10)$. If $I$ comes first, then $J$ meets $I$ and is not chosen, but $J$ does not lie in $3I = (-1, 2)$.
:::

::: answer chk:ldiff-maximal
1. $B(3, 3) = (0, 6)$ holds $[0, 1]$ up to the point $0$, so the average of $f$ over it is $\frac16$. So $Mf(3) \ge \frac16$.
2. By @prop:ldiff-continuous-averages, $A_r |f|(x) \to |f(x)|$ as $r \to 0$, and $Mf(x) \ge A_r |f|(x)$ for each $r$.
3. At the middle point the window $k = 0$ gives $3$. At each end the window $k = 1$ gives $\frac33 = 1$, and the larger windows give $\frac{3}{2k + 1} \le 1$. So $Ma = (1, 3, 1)$.
:::

::: answer chk:ldiff-theorem
1. Every point except $0$ and $1$. Near the other points $f$ is constant. At $0$ and $1$ the mean of $|f - f(x)|$ over $B(x, r)$ is $\frac12$ for $r \le 1$.
2. No: $f(0) = 1$, and $|f(y) - 1| = 1$ for almost every $y$, so the mean is $1$. For the function $0$ the point $0$ is a Lebesgue point. So the Lebesgue points depend on the function, not only on its class in $L^1_{\mathrm{loc}}$.
3. The continuity of $g$ gives $\Omega g = 0$, through @eq:ldiff-average-error. The small norm $\lVert h \rVert_1$ makes the sets $\{ Mh > \alpha \}$ and $\{ |h| > \alpha \}$ small, through @thm:ldiff-maximal-inequality and @prop:lint-markov.
:::

::: answer chk:ldiff-nicely
1. Yes. The interval $(x + h, x + 2h)$ lies in $B(x, 2h)$, and its length $h$ is $\frac14$ of the length $4h$ of the ball. So $r = 2h$ and $c = \frac14$.
2. Yes for both. For $B(x, h^2)$ take $r = h^2$ and $c = 1$. The disc $B(x + (h, 0), h)$ lies in $B(x, 2h)$, and its area is $\frac14$ of the area of $B(x, 2h)$, so $c = \frac14$.
:::

::: answer chk:ldiff-ftc
1. $F(x) = \min(x, \frac12)$. Then $F'(x) = f(x)$ at every $x \in (0, 1)$ except $\frac12$, where $F$ has no derivative. These are the Lebesgue points of $f$ in $(0, 1)$.
2. With one interval, $k = 1$, the definition says that an absolutely continuous function is continuous.
3. No. A Lipschitz function is absolutely continuous, and $c$ is not (@prop:ldiff-cantor). For example, $c$ rises by $2^{-n}$ on $[0, 3^{-n}]$, and $(3/2)^n \to \infty$.
:::

::: answer chk:ldiff-monotone
1. $F' = 0$ at every $x \ne \frac12$. So $\int_0^1 F' = 0 < 1 = F(1) - F(0)$.
2. $F' = 1 + c' = 1$ almost everywhere, so $\int_0^1 F' = 1$, while $F(1) - F(0) = 2$.
3. Part 1 needs a finite family of balls. To get one, the proof of @thm:ldiff-maximal-inequality takes a compact set inside a measurable set. We do not know yet that $F_\alpha$ is measurable. Part 2 takes the whole infinite family, and it bounds the outer measure $m^*(F_\alpha)$ directly.
:::

## Exercises

::: solution exr:ldiff-indicator-maximal
For $0 < x < 1$, the small balls around $x$ lie in $[0, 1]$, so $Mf(x) = 1$, the largest value. Let $x \le 0$ and $s = |x|$. For $r \le s$ the average over $(x - r, x + r)$ is $0$. For $s \le r \le s + 1$ it is $\frac{r - s}{2r}$, which increases with $r$. For $r \ge s + 1$ it is $\frac{1}{2r}$, which decreases. So $Mf(x) = \frac{1}{2(1 + s)}$. The case $x \ge 1$ is the same by symmetry about $\frac12$, so
$$ Mf(x) = 1 \text{ on } (0, 1) , \qquad Mf(x) = \frac{1}{1 + |2x - 1|} \text{ otherwise} . $$
At $0$ and $1$ the value is $\frac12$, although $f = 1$ there. The set $\{ Mf > \alpha \}$ is empty for $\alpha \ge 1$, it is $(0, 1)$ for $\frac12 \le \alpha < 1$, and it is the open interval $|2x - 1| < \frac1\alpha - 1$ for $\alpha < \frac12$. So $Mf$ is lower semicontinuous. Since $Mf(x) \ge \frac{1}{4|x|}$ for $x \le -1$, $Mf$ is not integrable.
:::

::: solution exr:ldiff-step-points
Put $c_0 = c_{k+1} = 0$, so that $f = c_i$ just left of $t_i$ and $f = c_{i+1}$ at $t_i$ and just right of it. Each point that is not one of $t_0, \dots, t_k$ has a neighbourhood where $f$ is constant, so it is a Lebesgue point. At $t_i$ and for small $r$, the mean of $|f - f(t_i)|$ over $B(t_i, r)$ is $\frac12 |c_i - c_{i+1}|$. So $t_i$ is a Lebesgue point exactly when $c_i = c_{i+1}$.
:::

::: solution exr:ldiff-square-corner
Let $r < \frac12$. At the corner, $E \cap B(x, r)$ is a quarter of the disc, so the ratio is $\frac14$. At $(\frac12, 0)$ it is half of the disc, so the ratio is $\frac12$. At the interior points the limit is $1$, and outside $E$ it is $0$, as @thm:ldiff-density says for almost every point.
:::

::: solution exr:ldiff-sqrt
The function $f(t) = \frac{1}{2\sqrt{t}}$ is in $L^1[0, 1]$, with integral $1$, and $\sqrt{x} = \int_0^x f$. An integral of this form is absolutely continuous. But $\frac{\sqrt{h} - \sqrt{0}}{h} = h^{-1/2}$ tends to $\infty$ as $h \to 0$, so no Lipschitz constant works.
:::

::: solution exr:ldiff-maximal-log
For $0 < y < 1$, the derivative of $-\frac{1}{\log t}$ is $\frac{1}{t \log^2 t}$, so $\int_0^y f = \frac{1}{|\log y|}$ for $y \le \frac12$. In particular $\lVert f \rVert_1 = \frac{1}{\log 2}$. For $0 < x < \frac14$, the ball $B(x, x) = (0, 2x)$ gives
$$ Mf(x) \ge \frac{1}{2x} \int_0^{2x} f = \frac{1}{2x \lvert \log 2x \rvert} \ge \frac{1}{2x \lvert \log x \rvert} , $$
since $|\log 2x| = |\log x| - \log 2$. The integral of $\frac{1}{2x |\log x|}$ over $(0, \frac14)$ is infinite, because $\frac12 \log |\log x|$ is a primitive. So $Mf$ is not integrable on the bounded set $(0, \frac14)$. A function in $L^1$ can have a maximal function that is not locally integrable.
:::

::: solution exr:ldiff-two-indicators
The function is symmetric about $\frac32$. At $\frac32$, the ball of radius $r$ holds the mass $0$ for $r \le \frac12$, the mass $2(r - \frac12)$ for $\frac12 \le r \le \frac32$, and the mass $2$ for larger $r$. The average $\frac{r - 1/2}{r}$ increases up to $\frac23$ at $r = \frac32$, and $\frac1r$ decreases after it. So $Mf(\frac32) = \frac23$.

Let $x \ge 3$. The best ball that reaches only $[2, 3]$ is $B(x, x - 2)$, with average $\frac{1}{2(x - 2)}$. The best ball that reaches both intervals is $B(x, x)$, with average $\frac1x$. A ball that holds part of an interval can grow to hold all of it, with a larger average. So
$$ Mf(x) = \max\Big( \frac{1}{2(x - 2)}, \frac1x \Big) , $$
which is $\frac{1}{2(x - 2)}$ on $[3, 4]$ and $\frac1x$ for $x \ge 4$. On $[0, 3]$ we have $Mf \ge \frac12$. So for $\alpha \le \frac14$, $\{ Mf > \alpha \} = (3 - \frac1\alpha, \frac1\alpha)$, of length $\frac2\alpha - 3$. The bound of @thm:ldiff-maximal-inequality is $\frac{3}{\alpha} \lVert f \rVert_1 = \frac6\alpha$, about three times larger.
:::

::: solution exr:ldiff-window-average
We have $\varphi_\varepsilon(x - y) = \frac{1}{2\varepsilon}$ for $|x - y| \le \varepsilon$ and $0$ otherwise. So
$$ f * \varphi_\varepsilon(x) = \frac{1}{2\varepsilon} \int_{x - \varepsilon}^{x + \varepsilon} f(y) \, dy = A_\varepsilon f(x) , $$
since the two end points form a null set. For $f = \mathbf{1}_{[0, 1]}$ and $\varepsilon \le 1$, $f * \varphi_\varepsilon(0) = \frac12$, so the limit is $\frac12 \ne f(0)$. The point $0$ is not a Lebesgue point, and @prop:ldiff-approximate-identity says nothing there.
:::

::: solution exr:ldiff-ac-bv
Take $\delta$ for $\varepsilon = 1$, and cut $[a, b]$ into $N$ intervals of length less than $\delta$. Let $P$ be a partition, and add the $N - 1$ cut points to it. This does not make $V(F, P)$ smaller. The pieces of the new partition inside one of the $N$ intervals are disjoint with total length less than $\delta$, so their sum is less than $1$. So $V(F, P) < N$, and $V_a^b(F) \le N$.

The function $\mathbf{1}_{[1/2, 1]}$ has variation $1$ on $[0, 1]$, but it is not continuous, so it is not absolutely continuous. The Cantor function is a continuous example.
:::

::: solution exr:ldiff-half-density
Suppose that $m(E) > 0$. By @thm:ldiff-density, almost every point of $E$ is a point of density of $E$, so there is such a point $x$. Then $m(E \cap (x - r, x + r)) / 2r \to 1$, so this ratio is larger than $\frac12$ for a small $r$. This is against the hypothesis, so $m(E) = 0$.
:::

::: solution exr:ldiff-jump-derivative
The function $J$ is increasing and right continuous, and $J(x) \le \sum_k d_k$. Its Lebesgue-Stieltjes measure is $\mu_J = \sum_k d_k \delta_{x_k}$, since both give $(s, t]$ the mass $\sum_{s < x_k \le t} d_k$. The measure $\mu_J$ lives on the countable set $\{ x_1, x_2, \dots \}$, which is null, so $\mu_J \perp m$, and $g = 0$ in @prop:ldiff-measure-derivative. The intervals $(x, x + h]$ and $(x - h, x]$ shrink nicely to $x$, and $\mu_J$ gives them the masses $J(x + h) - J(x)$ and $J(x) - J(x - h)$. So for almost every $x$ both one-sided difference quotients tend to $0$, and $J'(x) = 0$.
:::

::: solution exr:ldiff-vitali-proof
Let $R$ be the largest radius, or the supremum of the radii, and let $\mathcal{F}_j$ hold the balls of $\mathcal{F}$ with radius in $(2^{-j-1} R, 2^{-j} R]$, for $j \ge 0$. By Zorn's lemma, let $\mathcal{G}_0$ be a maximal disjoint subfamily of $\mathcal{F}_0$. For $j \ge 1$, let $\mathcal{G}_j$ be a maximal disjoint subfamily of the balls in $\mathcal{F}_j$ that meet no ball of $\mathcal{G}_0 \cup \dots \cup \mathcal{G}_{j-1}$. Let $\mathcal{G}$ be the union of all $\mathcal{G}_j$. Its balls are disjoint.

Let $B = B(x, r)$ be in $\mathcal{F}_j$. If $B$ met no ball of $\mathcal{G}_0 \cup \dots \cup \mathcal{G}_j$, we could add it to $\mathcal{G}_j$. So $B$ meets a ball $B' = B(x', r')$ of $\mathcal{G}_i$ with $i \le j$. Then $r' > 2^{-i-1} R \ge 2^{-j-1} R \ge \frac{r}{2}$, so $r \le 2r'$. A point $y \in B$ has $|y - x'| < 2r + r' \le 5r'$, so $B \subseteq 5B'$.

Each ball of $\mathcal{G}$ holds a point with rational coordinates, and disjoint balls hold different points. There are countably many such points, so $\mathcal{G}$ is countable.
:::

::: solution exr:ldiff-dyadic-maximal
The set $\{ M_d f > \alpha \}$ is the union of the dyadic intervals $Q$ with $\frac{1}{m(Q)} \int_Q |f| > \alpha$. Such a $Q$ has $m(Q) < \lVert f \rVert_1 / \alpha$. The dyadic intervals that hold a given $Q$ form a chain whose lengths double, so only finitely many of them have this property, and $Q$ lies in a largest one. Two dyadic intervals are disjoint or one holds the other. So the largest intervals $Q_1, Q_2, \dots$ are disjoint, and they cover the set. Then
$$ m\{ M_d f > \alpha \} = \sum_j m(Q_j) < \sum_j \frac{1}{\alpha} \int_{Q_j} |f| \le \frac{1}{\alpha} \lVert f \rVert_1 . $$
Here we need no covering lemma, and the constant is $1$, not $3$.
:::

::: solution exr:ldiff-lp-points
For each rational $q$, $|f - q|^p \le 2^{p-1} (|f|^p + |q|^p)$ is locally integrable. By @thm:ldiff-lebesgue-differentiation there is a null set $N_q$ off which $A_r(|f - q|^p)(x) \to |f(x) - q|^p$. The union $N$ of all $N_q$ is null. Let $x \notin N$ and $\varepsilon > 0$, and take a rational $q$ with $|f(x) - q| < \varepsilon$. On $B(x, r)$ with the measure $m / m(B(x, r))$, @thm:lsp-minkowski gives
$$ \big( A_r(|f - f(x)|^p)(x) \big)^{1/p} \le \big( A_r(|f - q|^p)(x) \big)^{1/p} + |q - f(x)| . $$
As $r \to 0$ the right side tends to $2 |f(x) - q| < 2\varepsilon$. So the left side tends to $0$.
:::

::: solution exr:ldiff-ftc-proof
By @thm:ldiff-ftc, $F(t) - F(s) = \int_s^t F'$. For a partition $P$,
$$ V(F, P) = \sum_i \Big| \int_{x_{i-1}}^{x_i} F' \Big| \le \int_a^b |F'| , $$
so $V_a^b(F) \le \int_a^b |F'|$. The proof of @thm:ldiff-ftc shows that the variation function $v$ is absolutely continuous, and it is increasing. So $v(b) - v(a) = \int_a^b v'$, with $v(a) = 0$ and $v(b) = V_a^b(F)$. For $h > 0$, the partition $\{ a, x, x + h \}$ of $[a, x + h]$ gives $|F(x + h) - F(x)| \le v(x + h) - v(x)$. So $|F'(x)| \le v'(x)$ wherever both derivatives exist, which is almost everywhere. Then $\int_a^b |F'| \le \int_a^b v' = V_a^b(F)$.
:::

::: solution exr:ldiff-hardylittlewood1930
Let $G(x) = \int_0^x |f| - \alpha x$, a continuous function, with the integral taken with a sign for $x < 0$. A point $x$ has $M^+ f(x) > \alpha$ exactly when $G(y) > G(x)$ for some $y > x$. Let $O$ be the set of these points. It is open, since $G$ is continuous.

As $x \to \infty$, $G(x) \le \lVert f \rVert_1 - \alpha x \to -\infty$, and as $x \to -\infty$, $G(x) \ge \alpha |x| - \lVert f \rVert_1 \to \infty$. Let $(a, b)$ be a connected part of $O$ that is as large as possible. If $b = \infty$, take $x > a$ and a point $z \ge x$ where $G$ is largest on $[x, \infty)$. Then $z \in O$, which is impossible. So $b$ is finite and $b \notin O$, that is, $G(y) \le G(b)$ for all $y > b$.

This is the rising sun lemma: $G \le G(b)$ on $(a, b)$. Suppose that $G(x) > G(b)$ for some $x \in (a, b)$, and let $z$ be a point where $G$ is largest on $[x, b]$. Then $z < b$ and $z \in O$, so some $y > z$ has $G(y) > G(z) \ge G(x) > G(b)$. Then $y > b$, which is impossible.

Since $G \to \infty$ at $-\infty$, $a$ is finite. Then $a \notin O$ gives $G(b) \le G(a)$, and continuity gives $G(a) \le G(b)$. So $G(a) = G(b)$, that is, $\int_a^b |f| = \alpha (b - a)$. Adding over the disjoint parts $(a_k, b_k)$ of $O$,
$$ m\{ M^+ f > \alpha \} = \sum_k (b_k - a_k) = \frac{1}{\alpha} \sum_k \int_{a_k}^{b_k} |f| \le \frac{1}{\alpha} \lVert f \rVert_1 . $$
:::

::: solution exr:ldiff-vitali1908
Let $U$ be a bounded open interval that holds $E$. The intervals of $\mathcal{V}$ that lie in $U$ still form a Vitali cover of $E$, so we use only these. Choose $I_1$. If $I_1, \dots, I_k$ are chosen and do not cover $E$, let $s_k$ be the supremum of the lengths of the intervals of $\mathcal{V}$ that meet none of them. A point of $E$ outside the closed set $I_1 \cup \dots \cup I_k$ lies in such intervals, so $0 < s_k \le m(U)$. Choose $I_{k+1}$ among them with length more than $\frac12 s_k$. If the choice stops, $E$ is covered. Otherwise the $I_k$ are disjoint and lie in $U$, so $\sum_k m(I_k) \le m(U)$, and $m(I_k) \to 0$.

Fix $N$, and let $x \in E$ be outside $I_1 \cup \dots \cup I_N$. There is $I \in \mathcal{V}$ that holds $x$ and meets none of $I_1, \dots, I_N$. If $I$ met no $I_k$, then $m(I) \le s_k < 2 m(I_{k+1})$ for every $k$, so $m(I) = 0$, which is impossible. Let $k > N$ be the first index with $I \cap I_k \ne \emptyset$. Then $I$ meets none of $I_1, \dots, I_{k-1}$, so $m(I) \le s_{k-1} < 2 m(I_k)$. An interval that meets $I_k$ and is less than twice as long lies in $5 I_k$, the interval with the same centre and $5$ times the length. So
$$ m^*\Big( E \setminus \bigcup_k I_k \Big) \le \sum_{k > N} 5 \, m(I_k) , $$
which tends to $0$ as $N \to \infty$.
:::

::: solution exr:ldiff-compute
The sequence has $13$ ones, so $\sum_j |a_j| = 13$, and no two ones are neighbours. The counts were:

| $\alpha$ | $\#\{ Ma > \alpha \}$ | $\frac{3}{\alpha} \sum_j \lvert a_j \rvert$ |
| --- | --- | --- |
| $0.05$ | $255$ | $780$ |
| $0.1$ | $119$ | $390$ |
| $0.25$ | $39$ | $156$ |
| $0.5$ | $13$ | $78$ |

A single one at $j$ gives $Ma(i) \ge \frac{1}{2|i - j| + 1}$, with equality when no other one is near. So for $\alpha = \frac12$ only the $13$ ones count, and for $\alpha = \frac14$ each one adds itself and its $2$ neighbours, $3 \cdot 13 = 39$. For $\alpha = 0.1$ the distances $|i - j| \le 4$ give $9 \cdot 13 = 117$ points. Counted from $0$, the ones at $245$ and $253$ share the point $249$. The ones at $879$ and $891$ add the $3$ points between their ranges, since $\frac{2}{13} > 0.1$. So the count is $119$. The counts stay well below the bound, which also holds for the worst sequences.
:::

::: solution exr:ldiff-lean
The average over a set $s$ is `⨍ x in s, f x`, and `MeasureTheory.setAverage_const` says that the average of a constant over a set of finite positive measure is the constant. A ball of positive radius has positive and finite measure. We checked this with Lean 4.36.0 and Mathlib.

```lean
import Mathlib.MeasureTheory.Integral.Average
import Mathlib.MeasureTheory.Covering.Differentiation
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory

theorem average_const_ball (x : ℝ) {r : ℝ} (hr : 0 < r) (c : ℝ) :
    ⨍ _ in Metric.ball x r, c = c :=
  setAverage_const (Metric.measure_ball_pos volume x hr).ne' measure_ball_lt_top.ne c

#check @VitaliFamily.ae_tendsto_average
```

The `#check` prints the theorem for a Vitali family `v`: if `f` is locally integrable, then for almost every `x` the averages `⨍ y in a, f y ∂μ` tend to `f x` along `v.filterAt x`, the filter of the sets of `v` that shrink to `x`. The balls of $\mathbb{R}^n$, or more generally the sets that shrink nicely, form such a family, through `IsUnifLocDoublingMeasure.vitaliFamily`. The version for balls is `IsUnifLocDoublingMeasure.ae_tendsto_average`.
:::
