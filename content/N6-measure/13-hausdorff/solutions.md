---
title: Solutions
---

## Check yourself

::: answer chk:haus-thin
1. $\sum_j d_j = 2^k 3^{-k} = (2/3)^k \to 0$. This agrees with $m(C) = 0$ (@prop:omeas-cantor).
2. $\sum_j d_j^{\,s} = k \cdot k^{-s} = k^{1 - s}$. For $s = \frac12$ it is $\sqrt k \to \infty$, for $s = 1$ it is $1$, and for $s = 2$ it is $1/k \to 0$.
3. Each computation used one cover for each $k$. Another cover might give smaller sums, and the measure takes the infimum over all covers.
:::

::: answer chk:haus-metric-outer
1. The diameter is $\sqrt2$, the distance between two opposite corners. The distance is $1$.
2. No. Their distance is $0$, so the definition asks nothing of them.
3. In the step $\operatorname{dist}(x, A) > 0$ for $x \notin A$. It makes $E \setminus A$ the union of $E_k$ and the rings $R_j$ with $j \ge k$.
:::

::: answer chk:haus-measure
1. $\mathcal{H}^0 = 3$ by @prop:haus-counting. $\mathcal{H}^1 = 0$, since the three points form a δ-cover with sum $0$ for every $\delta$.
2. Each side is a segment with $\mathcal{H}^1 = 1$ (@ex:haus-segment), and the corners have $\mathcal{H}^1 = 0$. So the four sides without their corners are disjoint Borel sets, and $\mathcal{H}^1 = 4$ by @thm:haus-properties.
3. $\mathcal{H}^2 = \kappa_2 m_2 = \frac4\pi \cdot \pi = 4$.
:::

::: answer chk:haus-dimension
1. $\mathcal{H}^{1/2}(E) = \infty$ and $\mathcal{H}^2(E) = 0$ by @thm:haus-jump, and $\dim_H E = 1$.
2. The segment has dimension $1$ and $\mathbb{Q}^2$ is countable, so the union has dimension $\max(1, 0) = 1$ by @prop:haus-countable-stability.
3. The map $(x, y) \mapsto (x, 0)$ is Lipschitz with $L = 1$ and sends the square, of dimension $2$, onto a segment of dimension $1$.
:::

::: answer chk:haus-self-similar
1. $5 \cdot 3^{-s} = 1$ gives $s = \log 5/\log 3 \approx 1.4650$.
2. $\operatorname{diam} U = 0.07$ and $3^{-3} \le 0.07 < 3^{-2}$, so $k = 2$ and $\mu_c(U) \le 2^{-2} = \frac14$.
3. With $V = (0, 1)$ the images $(0, \frac12)$ and $(\frac12, 1)$ lie in $V$ and are disjoint. The attractor is $[0, 1] = [0, \frac12] \cup [\frac12, 1]$, of dimension $1$, and $2 \cdot 2^{-1} = 1$ gives $s = 1$.
:::

::: answer chk:haus-box
1. $5$: the squares $[\frac j4, \frac{j+1}4) \times [0, \frac14)$ for $j = 0, \dots, 4$. The last one meets the segment only at $(1, 0)$.
2. $0$. A set of $k$ points has $N_\delta \le k$, so $\log N_\delta / \log(1/\delta) \to 0$.
3. $P$ points meet at most $P$ boxes, so $N_\delta \le P$. For small $\delta$ the count stops growing and the slope falls towards $0$.
:::

::: answer chk:haus-next
1. The test of Carathéodory (@thm:omeas-caratheodory), in the proof of @thm:haus-metric-borel. The uniqueness of translation invariant measures (@thm:omeas-translation-unique) also came back in @prop:haus-lebesgue-line.
2. The measure $\frac{\alpha_n}{2^n} \mathcal{H}^n$, by the exact constant $\kappa_n = 2^n/\alpha_n$.
:::

## Exercises

::: solution exr:haus-middle-half
$2 \cdot 4^{-s} = 1$ gives $s = \log 2/\log 4 = \frac12$. With $V = (0, 1)$ the images $(0, \frac14)$ and $(\frac34, 1)$ lie in $V$ and are disjoint. So the open set condition holds, and @thm:haus-self-similar gives $\dim_H = \frac12$.
:::

::: solution exr:haus-finite
$\mathcal{H}^0(E) = k$ by @prop:haus-counting. For $s > 0$ the $k$ one-point sets form a δ-cover for every $\delta$, with sum $k \cdot 0^s = 0$. So $\mathcal{H}^s(E) = 0$ and $\dim_H E = 0$.
:::

::: solution exr:haus-delta-not-metric
$\operatorname{dist}(A, B) = \frac12 > 0$. The one set $\{0, \frac12\}$ has diameter $\frac12 \le 1$ and covers $A \cup B$, so $\mathcal{H}^0_1(A \cup B) = 1$. But $\mathcal{H}^0_1(A) + \mathcal{H}^0_1(B) = 2$.
:::

::: solution exr:haus-heuristic
Each $f_i(F)$ is compact, so it is a Borel set. By @thm:haus-properties and @prop:haus-scaling,
$$ \mathcal{H}^t(F) = \sum_i \mathcal{H}^t(f_i(F)) = \sum_i r_i^t \, \mathcal{H}^t(F) . $$
Divide by $\mathcal{H}^t(F) \in (0, \infty)$. Then $\varphi(t) = 1$, and $\varphi$ has one root.
:::

::: solution exr:haus-even-digits
Let $f_a(x) = (x + a)/10$ for $a \in \{0, 2, 4, 6, 8\}$, similarities of ratio $\frac1{10}$. The set $E$ is compact, as the image of the compact space $\{0, 2, 4, 6, 8\}^{\mathbb{N}}$ under the continuous map $(a_k) \mapsto \sum_k a_k 10^{-k}$. A number is in $E$ if and only if it is $(a_1 + y)/10$ with $y \in E$, so $E = \bigcup_a f_a(E)$, and $E$ is the attractor by @thm:cmap-hutchinson. With $V = (0, 1)$ the images $(\frac{a}{10}, \frac{a + 1}{10})$ are disjoint, so the open set condition holds. Then $5 \cdot 10^{-s} = 1$ and $\dim_H E = \log 5/\log 10 \approx 0.6990$. The Go tests find $0.698970004336$ by bisection.
:::

::: solution exr:haus-carpet
The carpet is the attractor of the $8$ maps $x/3 + a$ with $a \in \{0, \frac13, \frac23\}^2$ and $a \ne (\frac13, \frac13)$. Indeed the stages are the images of $[0, 1]^2$ under the powers of the Hutchinson operator of @thm:cmap-hutchinson. They decrease, and so they converge to their intersection. With $V = (0, 1)^2$ the images are disjoint open squares in $V$. So $8 \cdot 3^{-s} = 1$ gives $\dim_H = \log 8/\log 3 \approx 1.8928$.
:::

::: solution exr:haus-one-over-n
$E$ is countable, so $\dim_H E = 0$. Let $M = \lfloor \delta^{-1/2} \rfloor$. For $1 \le n < n' \le M$,
$$ \frac1n - \frac1{n'} \ge \frac{1}{n(n+1)} > \frac{1}{M^2} \ge \delta , $$
and two points in one grid interval differ by less than $\delta$. So the points $1/n$ with $n \le M$ lie in $M$ different intervals, and $N_\delta(E) \ge M$. The other points lie in $[0, \frac{1}{M+1}] \subseteq [0, \delta^{1/2}]$, which meets at most $\delta^{1/2}/\delta + 1$ grid intervals. So $N_\delta(E) \le 2\delta^{-1/2} + 1$. Both bounds give $\log N_\delta(E)/\log(1/\delta) \to \frac12$. The Go tests count $N_\delta = 2^{k/2 + 1}$ for $\delta = 2^{-k}$ and $k = 10, 12, \dots, 24$, with the slope $0.5000$.
:::

::: solution exr:haus-cantor-box
The intervals of $C_k$ are $[a, a + 3^{-k}]$, where $a = \sum_{j \le k} e_j 3^{-j}$ with $e_j \in \{0, 2\}$ is a multiple of $3^{-k}$. Both endpoints lie in $C$. So each of the $2^k$ intervals puts its own point $a$ in its own grid interval $[a, a + 3^{-k})$, and $N_{3^{-k}}(C) \ge 2^k$. Each interval meets only the grid intervals that start at $a$ and at $a + 3^{-k}$, so $N_{3^{-k}}(C) \le 2^{k+1}$. Then
$$ \frac{k \log 2}{k \log 3} \le \frac{\log N_{3^{-k}}(C)}{\log 3^k} \le \frac{(k + 1) \log 2}{k \log 3} , $$
and by @sec:haus-box the powers $\delta = 3^{-k}$ are enough. The Go tests check the two bounds for $k = 1, \dots, 7$ on points of the chaos game.
:::

::: solution exr:haus-unequal
Put $u = 2^{-s}$. Then $2^{-s} + 4^{-s} = u + u^2 = 1$, so $u = (\sqrt5 - 1)/2$ and $2^s = 1/u = (1 + \sqrt5)/2$. With $V = (0, 1)$ the images $(0, \frac12)$ and $(\frac34, 1)$ are disjoint, so @thm:haus-self-similar gives $\dim_H F = \log\frac{1 + \sqrt5}{2}/\log 2 \approx 0.6942$.
:::

::: solution exr:haus-graph
The map $g(x) = (x, f(x))$ has $|g(x) - g(y)| \le \sqrt{1 + L^2} \, |x - y|$. So $\mathcal{H}^1(G) \le \sqrt{1 + L^2} \, \mathcal{H}^1([0, 1]) = \sqrt{1 + L^2}$ by @prop:haus-lipschitz and @prop:haus-lebesgue-line. The projection $(x, y) \mapsto x$ is Lipschitz with $L = 1$ and maps $G$ onto $[0, 1]$, so $1 \le \mathcal{H}^1(G)$. Then $\dim_H G = 1$.
:::

::: solution exr:haus-metric-converse
Let $\operatorname{dist}(A, B) > 0$ and let $K = \overline{A}$, a closed set. Each point of $K$ has distance $0$ from $A$, so $K \cap B = \varnothing$. Use $E = A \cup B$ as a test set for $K$: $E \cap K = A$ and $E \setminus K = B$. So $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$.
:::

::: solution exr:haus-content
Since $\mathcal{H}^s_\infty \le \mathcal{H}^s_\delta \le \mathcal{H}^s$, one direction is clear. For $s = 0$, both are $0$ only for $E = \varnothing$. Let $s > 0$ and $\mathcal{H}^s_\infty(E) = 0$, and let $\varepsilon > 0$. Some cover has $\sum_j (\operatorname{diam} U_j)^s < \varepsilon$. Then each $(\operatorname{diam} U_j)^s < \varepsilon$, so the cover is an $\varepsilon^{1/s}$-cover, and $\mathcal{H}^s_{\varepsilon^{1/s}}(E) < \varepsilon$. For a fixed $\delta$ and $\varepsilon \le \delta^s$ this gives $\mathcal{H}^s_\delta(E) \le \mathcal{H}^s_{\varepsilon^{1/s}}(E) < \varepsilon$. So $\mathcal{H}^s_\delta(E) = 0$ for every $\delta$, and $\mathcal{H}^s(E) = 0$.
:::

::: solution exr:haus-hausdorff
The Cantor function has $c(x/3) = c(x)/2$ and $c(\frac23 + \frac{x}{3}) = \frac12 + c(x)/2$ for $x \in [0, 1]$, and $3^s = 2$.

1. For $k = 0$ the endpoints are $0$ and $1$, and $c(1) - c(0) = 1 = 1^s$. The endpoints of $C_{k+1}$ are $x'/3$ and $\frac23 + x'/3$ for endpoints $x'$ of $C_k$. If $x = x'/3$ and $y = y'/3$, then $c(y) - c(x) = \frac12 (c(y') - c(x')) \le \frac12 (3(y - x))^s = (y - x)^s$. The case $x, y \ge \frac23$ is the same. If $x = x'/3$ and $y = \frac23 + y'/3$, then in the same way $c(\frac13) - c(x) = \frac12 (c(1) - c(x')) \le u^s$ and $c(y) - c(\frac23) = \frac12 (c(y') - c(0)) \le v^s$, with $u = \frac13 - x$ and $v = y - \frac23$ in $[0, \frac13]$. Since $c(\frac13) = c(\frac23)$ and $t^s$ is concave,
$$ c(y) - c(x) \le u^s + v^s \le 2 \Big( \frac{u + v}{2} \Big)^s = \Big( \frac{3 (u + v)}{2} \Big)^s \le \Big( u + v + \frac13 \Big)^s = (y - x)^s , $$
where $2 = 3^s$ was used, and $\frac32 (u + v) \le u + v + \frac13$ because $u + v \le \frac23$.
2. The endpoints are dense in $C$ and $c$ is continuous, so the bound holds for $x \le y$ in $C$. For $0 \le x \le y \le 1$, if $[x, y]$ misses $C$, then $c(x) = c(y)$. Otherwise let $x^*$ and $y^*$ be the least and the largest points of $C \cap [x, y]$. Then $c(x) = c(x^*)$, $c(y) = c(y^*)$ and $y^* - x^* \le y - x$.

Now let $U \subseteq \mathbb{R}$ be closed and $[x_0, x_1] = [\inf U, \sup U] \cap [0, 1]$. Then $\mu_c(U) \le \mu_c([x_0, x_1]) = c(x_1) - c(x_0) \le (\operatorname{diam} U)^s$, and $\mu_c(U) = 0$ if $U$ misses $[0, 1]$. @thm:haus-mass-distribution with $b = 1$ gives $\mathcal{H}^s(C) \ge 1$, and @prop:haus-cantor gives $\mathcal{H}^s(C) \le 1$.
:::

::: solution exr:haus-hutchinson
$3 \cdot 2^{-s} = 1$ gives $s = \log 3/\log 2 \approx 1.585$. Since $[0, 1] = [0, \frac12] \cup [\frac14, \frac34] \cup [\frac12, 1]$, the attractor is $[0, 1]$, of dimension $1 < s$. If the open set condition held, part (2) of @thm:haus-self-similar would give $\dim_H [0, 1] = s > 1$. So it fails. Directly: if $V$ were a nonempty bounded open set with disjoint images $f_i(V) \subseteq V$, then @eq:omeas-dilation would give $m(V) \ge 3 \cdot \frac12 m(V)$, which is false since $0 < m(V) < \infty$.
:::

::: solution exr:haus-compute
The Go test runs `ChaosGame` with seed $1$, $10^6$ points after $100$ first steps, and `BoxDim` with base $2$. The counts for $k = 4, \dots, 14$ are $8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987$, the Fibonacci numbers. The fitted slope is $0.6944$, against $\log\frac{1 + \sqrt5}{2}/\log 2 \approx 0.6942$. The Fibonacci numbers are no accident. Since $F = f_1(F) \cup f_2(F)$ with copies of ratios $\frac12$ and $\frac14$, one expects $N_{2^{-k}} = N_{2^{-k+1}} + N_{2^{-k+2}}$. The ratios of these counts tend to $\frac{1 + \sqrt5}{2}$, so the slope tends to the dimension.
:::

::: solution exr:haus-lean
The proof uses that the range of a map from a countable type is countable.

```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

theorem dimH_rationals : dimH (Set.range ((↑) : ℚ → ℝ)) = 0 :=
  (Set.countable_range _).dimH_zero
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
