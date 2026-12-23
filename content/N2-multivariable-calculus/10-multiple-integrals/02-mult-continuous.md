---
title: Continuous functions are integrable
---

The proof that a continuous function on $[a, b]$ is integrable (@thm:continuous-integrable) used one fact: a continuous function on a compact set is uniformly continuous. That fact holds on each compact set of $\mathbb{R}^n$ (@thm:uniform-continuity-rn), so the proof carries over to boxes. We need one more word. The diameter of a box $R$ with sides of lengths $h_1, \dots, h_n$ is $\operatorname{diam} R = \sqrt{h_1^2 + \dots + h_n^2}$, the length of its longest diagonal. Two points of $R$ differ by at most $h_i$ in the coordinate $i$, so their distance is at most $\operatorname{diam} R$.

::: theorem thm:continuous-integrable-box (Continuous functions on a box are integrable)
Let $Q$ be a box in $\mathbb{R}^n$ and let $f \colon Q \to \mathbb{R}$ be continuous. Then $f$ is integrable on $Q$. More precisely, for each $\varepsilon > 0$ there is a $\delta > 0$ such that $U(f, P) - L(f, P) \le \varepsilon \, v(Q)$ for each partition $P$ of $Q$ whose sub-boxes all have diameter less than $\delta$.
:::

::: proof
The box $Q$ is compact, so $f$ is bounded on $Q$ by @thm:extreme-value-rn and uniformly continuous by @thm:uniform-continuity-rn. Let $\varepsilon > 0$, and choose $\delta > 0$ such that $|f(\mathbf{x}) - f(\mathbf{y})| < \varepsilon$ for all $\mathbf{x}, \mathbf{y}$ in $Q$ with $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$. Let $P$ be a partition whose sub-boxes have diameter less than $\delta$. Each sub-box $R$ is compact, so by @thm:extreme-value-rn there are points $\mathbf{x}$ and $\mathbf{y}$ in $R$ with $f(\mathbf{x}) = M_R(f)$ and $f(\mathbf{y}) = m_R(f)$. Their distance is less than $\delta$, so $M_R(f) - m_R(f) < \varepsilon$. Hence
$$ U(f, P) - L(f, P) = \sum_R \big( M_R(f) - m_R(f) \big) v(R) \le \varepsilon \sum_R v(R) = \varepsilon \, v(Q) , $$
by @lem:mult-volume-sum. Partitions with small sub-boxes exist: cut each side into $k$ equal pieces, with $k$ so large that $\operatorname{diam} Q / k < \delta$. Since $\varepsilon$ is arbitrary, $f$ is integrable by @prop:mult-riemann-criterion.
:::

::: lean thm:continuous-integrable-box
:::

The proof gives more than integrability. Each Riemann sum $S$ for $P$ and the integral both lie between $L(f, P)$ and $U(f, P)$, so
$$ \Big| S - \int_Q f \Big| \le \varepsilon \, v(Q) $$ {#eq:mult-riemann-sum-error}
as soon as all sub-boxes have diameter less than $\delta$. In words: for a continuous function, Riemann sums converge to the integral as the sub-boxes shrink, whatever points we choose in them. @sec:mult-cubature uses this to compute integrals.

## Rules for the integral

The rules of N1 (@thm:integral-properties) hold on boxes, with the same proofs.

::: theorem thm:mult-integral-properties (Properties of the integral over a box)
Let $f$ and $g$ be integrable on the box $Q$, and let $c$ be a real number.

1. The functions $f + g$ and $cf$ are integrable, and $\int_Q (f + g) = \int_Q f + \int_Q g$ and $\int_Q cf = c \int_Q f$.
2. If $f \le g$ on $Q$, then $\int_Q f \le \int_Q g$.
3. The function $|f|$ is integrable, and $\big| \int_Q f \big| \le \int_Q |f|$.
4. If $m \le f \le M$ on $Q$, then $m \, v(Q) \le \int_Q f \le M \, v(Q)$.
5. If $P$ is a partition of $Q$, then $f$ is integrable on each sub-box $R$ of $P$, and $\int_Q f = \sum_R \int_R f$.
:::

::: proof
The proofs of parts 1 to 3 are those of @thm:integral-properties, with sub-boxes in place of intervals. Part 4 follows from part 2 and part 2 of @chk:mult-boxes. For part 5, let $\varepsilon > 0$ and choose a partition $P'$ with $U(f, P') - L(f, P') < \varepsilon$. By @lem:mult-refinement we may replace $P'$ by its common refinement with $P$, so we may take $P'$ to be a refinement of $P$. The sub-boxes of $P'$ that lie in one sub-box $R$ of $P$ form a partition $P'_R$ of $R$, and
$$ L(f, P') = \sum_R L(f, P'_R) , \qquad U(f, P') = \sum_R U(f, P'_R) . $$
Each term $U(f, P'_R) - L(f, P'_R)$ is at least 0 and the sum of these terms is less than $\varepsilon$, so each term is less than $\varepsilon$, and $f$ is integrable on $R$. The numbers $\int_Q f$ and $\sum_R \int_R f$ both lie between $L(f, P')$ and $U(f, P')$, so they differ by less than $\varepsilon$. Since $\varepsilon$ is arbitrary, they are equal.
:::

::: lean thm:mult-integral-properties
:::

::: pitfall pit:mult-bounded-needed
A function must be bounded for the sums of @eq:mult-sums to be numbers, and boundedness is not enough for integrability. Let $f(x, y) = 1$ when $x$ and $y$ are both rational and $f(x, y) = 0$ otherwise, on $Q = [0, 1]^2$. Each sub-box contains points of both kinds, so $L(f, P) = 0$ and $U(f, P) = 1$ for each partition, and $f$ is not integrable. This is the function of @prop:ri-dirichlet in two variables.
:::

::: example ex:mult-midpoint-sum (A Riemann sum)
Let $f(x, y) = e^{x + y}$ on $Q = [0, 1]^2$, cut into four squares of side $\frac12$, and choose the centre of each square. The centres have $x + y$ equal to $\frac12$, 1, 1 and $\frac32$, so the Riemann sum is
$$ \tfrac14 \big( e^{1/2} + 2e + e^{3/2} \big) \approx 2.892 . $$
The integral is $(e - 1)^2 \approx 2.952$, as @sec:mult-fubini will show, so this coarse sum is already within $0.07$ of it.
:::

::: check chk:mult-continuous
1. Let $f$ be continuous on $Q$ with $f \ge 0$, and suppose that $f(\mathbf{a}) > 0$ at one point $\mathbf{a}$ of $Q$. Show that $\int_Q f > 0$.
2. Let $f(x, y) = x^2 + y^2$ on $Q = [0, 1]^2$. How small must the sub-boxes be for $U(f, P) - L(f, P) \le 0.01$? Use the bound $|f(\mathbf{x}) - f(\mathbf{y})| \le 2\sqrt2 \lVert \mathbf{x} - \mathbf{y} \rVert$ on $Q$.
:::
