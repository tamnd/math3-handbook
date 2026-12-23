---
title: Solutions
---

## Check yourself

::: answer chk:gnc-opening
1. $T_1 = \{t_{100}, t_1, t_2, t_3\}$ and $T_2 = \{t_{100}, t_1, \ldots, t_{15}\}$.
2. For $t_1$ only $m = 0$ gives a term, $\lvert t_1 - t_{100} \rvert = \sqrt{1 + 1/(1 + \log 100)} = 1.09$. The point $t_4$ is reached at the level $2$, so its sum is $(1 + \sqrt2) \sqrt{a_4^2 + a_{100}^2} = 2.414 \cdot 0.773 = 1.87$.
3. The maximum of $N$ Gaussian variables with the standard deviation $\delta$ has a mean of at most $\delta \sqrt{2 \log N}$, by the union bound. The tails are so small that the number of variables enters only through its logarithm.
:::

::: answer chk:gnc-gamma
1. From $n = 1$ on all three points are allowed. So only the term $n = 0$ is left, and $\gamma_2$ is the least largest distance from one point. The point $1$ gives $\gamma_2 = 2$.
2. It bounds the number of links in @eq:gnc-failure. For $2^{4^n}$ points the terms are $\exp(1.25 \cdot 4^n \log 2 - 2^n u^2)$, and their sum is infinite for each $u$. The weights would have to be $2^n$ in place of $2^{n/2}$.
3. No. It uses only the numbers of points. If a sequence does not increase, then the unions $V_0 \cup \cdots \cup V_{n-1}$ give an increasing one after a shift of the index.
:::

::: answer chk:gnc-growth
1. As $F(\{t_l\}) = 0$, it is Sudakov's inequality for the points $t_1, \ldots, t_N$.
2. The left side is $F(H)$, and the right side is $F(H)$ plus a positive number. For $r \ge 2$ the balls around different $t_l$ are disjoint, so this cannot happen.
3. The largest $X_{t_l}$ can belong to any $l$. If $H_1$ is large and the other sets have one point, then the supremum is not the sum of $F(H_1)$ and the gain from the points: the centre $t_1$ is seldom the best one.
:::

::: answer chk:gnc-partition
1. The proof needs $F(H_l) \ge F(H_N) - \eta$, so the small balls that are taken must be at least as large for $F$ as the small balls that stay. For another choice the minimum in @eq:gnc-growth-condition could belong to a ball with a small $F$, and nothing would follow for the points of the rest.
2. The indices on a branch tend to $\infty$, so the diameters tend to $0$. There are finitely many distances, so from some level on all diameters are $0$. The sum then has finitely many terms.
3. $F(T) < \infty$ is used for the greedy choice, for the end of each run and for the sum of the decreases. $\Delta(T) < \infty$ is used for the radii $\frac12 \Delta s^{-k-1}$ at the start.
:::

::: answer chk:gnc-majorizing
1. Let $S > \gamma_2(T, d)$. For a suitable sequence $d(t, T_n) \le 2^{-n/2} S$ for all $t$. So $N(T, d, \varepsilon) \le 2^{2^n}$ for $\varepsilon > 2^{-n/2} S$. Hence $\varepsilon \sqrt{\log N(T, d, \varepsilon)} \le CS$, and this is Sudakov's inequality again.
2. @thm:gcp-sudakov-fernique gives $\mathbb{E} \sup X_t \le 2 \, \mathbb{E} \sup Y_t$. From $\gamma_2(T, d_X) \le 2 \gamma_2(T, d_Y)$ and @thm:gnc-majorizing only the constant $10/c$ follows.
3. Yes. The two sets have the same width, so @thm:gnc-majorizing gives it. @exr:gnc-subset gives it without a Gaussian process.
:::

::: answer chk:gnc-comparison
1. $\mathbb{E} \max(X_s, X_t) = \frac12 \mathbb{E} \lvert X_s - X_t \rvert$. So it is $\mathbb{E} \lvert X_s - X_t \rvert \le CK \lVert Y_s - Y_t \rVert_{L^2}$, which already follows from $\lVert \cdot \rVert_{L^1} \le \lVert \cdot \rVert_{L^2} \le \lVert \cdot \rVert_{\psi_2}$.
2. No. These variables have variances below $1$, so the second moments of the differences are at most those of $Y_i = g_i$. But the maximum before the subtraction is $\sqrt n$ with the probability $1 - (1 - \frac1n)^n \ge 0.63$. So its mean is at least $0.63 \sqrt n - 1$, and $\mathbb{E} \max_i g_i \le \sqrt{2 \log n}$.
3. $Y_k = X_{t_k}$ with $\lVert Y_k \rVert_{L^2} = 1/\sqrt{1 + \log k}$. Here $M \ge \mathbb{E} \max(0, X_{t_1}) = 1/\sqrt{2\pi}$, so $C = \sqrt{2\pi}$ is enough.
:::

::: answer chk:gnc-deviation
1. In $\mathbb{E} \xi_i = (\lvert x \rvert^2 - \lvert y \rvert^2)/\delta = 0$. Bernstein's inequality needs the mean $0$.
2. The bound $\gamma_2(T_*, d) \le W/c$ has no analogue. The entropy integral of $T_*$ can be much larger than $W$.
3. $r = n$. The bound is at most $\frac{1}{10}$ if $\frac nN$ is at most a small constant divided by $K^8$. So $N \ge C K^8 n$ samples are enough.
:::

::: answer chk:gnc-measures
1. The ball $B(t, \varepsilon)$ is $\{t\}$ for $\varepsilon \le a$ and the whole set for $\varepsilon > a$. So the integral is $a \sqrt{\log N}$.
2. $\sum_i i^{-2} \le \pi^2/6$ for all $n$. So $\gamma_2$ is between two positive constants that do not depend on $n$.
3. For the ball of $\ell^1$ take $T_1 = T$ and $T_2 = \{0\}$. For the ball of $\ell^2$ take $T_1 = \{0\}$ and $T_2 = T$, because $b(T) = \sqrt n \ge w(T)$.
:::

::: answer chk:gnc-computing
1. The largest distances from $0$, $1$, $3$ are $3$, $2$, $3$. So $c_1$ is the point $1$, and the sums are $1, 0, 2$. At the level $1$ first the point $3$ and then the point $0$ becomes a centre. All distances are $0$ now, and $Q = 2$.
2. Step 7 takes only points with a positive distance from their centre. Each step adds a new centre, and a copy of a centre has the distance $0$. So there are at most $V$ steps.
3. We have $s(t) \ge d(t, c_1)$ from the start, and $d(s, t) \le d(s, c_1) + d(t, c_1) \le 2Q$.
:::

## Exercises

::: solution exr:gnc-two-points
One of the points is $T_0$, and $T_1 = T$. So $\gamma_2(T, d) = a$. The mean is $\mathbb{E} \max(X_s - X_t, 0) = a/\sqrt{2\pi}$. The ratio is $\sqrt{2\pi} = 2.51$.
:::

::: solution exr:gnc-sizes
1. The numbers $2^{2^n}$ are $2, 4, 16, 256, 65{,}536$. The roots $\sqrt{\log 2^{2^n}}$ are $0.83, 1.18, 1.67, 2.35, 3.33$, and $2^{n/2}$ is $1, 1.41, 2, 2.83, 4$. The ratio is always $\sqrt{\log 2} = 0.833$.
2. For $n < k$ the set $V_n$ does not hold all points, and a point that is missing in $V_{k-1}$ is missing in all sets before. So the least supremum is $1 + \sum_{n=1}^{k-1} \sqrt n$, which has the order $k^{3/2}$. But $\gamma_2(T, d)$ has the order $\sqrt k$. With sizes $2^n$ the same distance is paid at about $k$ levels. With sizes $2^{2^n}$ the weights form a geometric series, and the last level has a fixed part of the sum.
:::

::: solution exr:gnc-lipschitz
Let $(T_n)$ be admissible for $T$. Then $(f(T_n))$ is admissible for $f(T)$, because an image has no more points. Moreover $d'(f(t), f(T_n)) \le L \, d(t, T_n)$. Take the infimum over all sequences. A projection has $L = 1$, so it does not increase $\gamma_2$.
:::

::: solution exr:gnc-cardinality
Let $T_n = \{t_0\}$ for $n = 0$ and for all $n \ge 1$ with $2^{2^n} < N$, and $T_n = T$ for the other $n$. If $N \ge 3$, then each $n$ with a nonzero term has $2^n \le \log_2 N$. With the largest such $n$
$$ \sum_{j \le n} 2^{j/2} \le (2 + \sqrt2) \, 2^{n/2} \le (2 + \sqrt2) \sqrt{\log_2 N} \le 4.2 \sqrt{\log N} . $$
For $N = 2$ the sum is $1 \le 4.2 \sqrt{\log 2}$. Each distance is at most $\Delta(T)$.
:::

::: solution exr:gnc-dudley
Write $N(\varepsilon) = N(T, d, \varepsilon)$. As $I < \infty$, $N(\varepsilon) < \infty$ for each $\varepsilon > 0$. We use often that a sum of numbers $2^{n/2}$ with different $n \ge 0$ is at most $2 + \sqrt2$ times its largest term.

1. If $N(\varepsilon) = 1$, then $T$ lies in a ball of radius $\varepsilon$, and $\Delta(T) \le 2 \varepsilon$. So $N(\varepsilon) \ge 2$ for $\varepsilon < \Delta(T)/2$, and $I \ge \frac12 \Delta(T) \sqrt{\log 2}$.
2. If $\varepsilon < \varepsilon_n$, then $N(\varepsilon) > 2^{2^n}$, so $2^{n/2} < \sqrt{\log N(\varepsilon)/\log 2}$. Therefore
$$ \sum_n 2^{n/2} \varepsilon_n = \int_0^\infty \sum_{n : \, \varepsilon < \varepsilon_n} 2^{n/2} \, d\varepsilon \le \frac{2 + \sqrt2}{\sqrt{\log 2}} \int_0^\infty \sqrt{\log N(\varepsilon)} \, d\varepsilon . $$
3. Let $\eta > 0$. There is a net $S_n$ with at most $2^{2^n}$ points and the radius $\varepsilon_n + \eta 2^{-n}$. Let $T_0 = \{t_0\}$ and $T_n = T_0 \cup S_0 \cup \cdots \cup S_{n-1}$ for $n \ge 1$. Then $\lvert T_1 \rvert \le 3$, and $\lvert T_{n+1} \rvert \le 2^{2^n} + 2^{2^n} \le 2^{2^{n+1}}$. The sum for $t$ is at most
$$ \Delta(T) + \sqrt2 \sum_{n \ge 0} 2^{n/2} ( \varepsilon_n + \eta 2^{-n} ) \le \frac{2 + \sqrt2 (2 + \sqrt2)}{\sqrt{\log 2}} \, I + C \eta \le 8.3 \, I + C \eta . $$
Let $\eta \to 0$.
:::

::: solution exr:gnc-partitions
Let $\Delta = \Delta(T) \le 2S$. If $\Delta = 0$, all sums are $0$.

1. All points of the cell of $t$ have the same nearest point $s \in T_n$, so the diameter is at most twice the largest distance from $s$. If $j(t) = j < n$, then this distance is at most $2^{-j} \Delta$, and $d(t, T_n) > 2^{-j-1} \Delta$. So the diameter is at most $4 d(t, T_n)$. If $j(t) = n$, it is at most $2 \cdot 2^{-n} \Delta$.
2. The partitions become finer with $n$. $\mathcal{B}_k$ has at most $(k + 1) 2^{2^k}$ cells. So $\mathcal{A}_n$ has at most $(n-1)! \, 2^{2^0 + \cdots + 2^{n-2}} \le (n-1)! \, 2^{2^{n-1}}$ parts, and $(n-1)! \le 2^{2^{n-1}}$ by induction. This gives $\lvert \mathcal{A}_n \rvert \le 2^{2^n}$. For $n \ge 2$ the part $A_n(t)$ lies in the cell of $t$ in $\mathcal{B}_{n-2}$. Hence
$$ \sum_n 2^{n/2} \Delta(A_n(t)) \le (1 + \sqrt2) \Delta + 2 \sum_{k \ge 0} 2^{k/2} \big( 4 d(t, T_k) + 2 \cdot 2^{-k} \Delta \big) \le 8 S + 17 \Delta \le 42 S . $$
Take the infimum over the sequences. So $C = 42$.
:::

::: solution exr:gnc-equal
Let $L$ be the set of the levels in the sum and $M$ its largest element. For an admissible sequence $\lvert T_M \rvert < N$, so there is a point $t \notin T_M$. The sets increase, so $d(t, T_n) = a$ for all $n \in L$. This is the lower bound. For the upper bound let $T_n$ be one point for $n \in L$ and $T_n = T$ for the other $n$.

The upper estimate with $\sqrt{\log N}$ is @exr:gnc-cardinality. For the lower one, $2^{2^{M+1}} \ge N$ gives $2^{M/2} \ge \sqrt{\log_2 N / 2} \ge 0.84 \sqrt{\log N}$.
:::

::: solution exr:gnc-union
Let $t_* \in T \cap S$, and let $(T_n)$ and $(S_n)$ be admissible with the suprema $A$ and $B$ of the sums. Let $U_0 = \{t_*\}$ and $U_n = \{t_*\} \cup T_{n-1} \cup S_{n-1}$ for $n \ge 1$. Then $\lvert U_1 \rvert \le 3$ and $\lvert U_n \rvert \le 1 + 2 \cdot 2^{2^{n-1}} \le 2^{2^n}$ for $n \ge 2$. For $t \in T$
$$ \sum_n 2^{n/2} d(t, U_n) \le \Delta(T) + \sqrt2 \sum_{n \ge 0} 2^{n/2} d(t, T_n) \le (2 + \sqrt2) A . $$
The same holds for $t \in S$ with $B$. Without a common point $T$ and $S$ can have one point each at any distance. Then the right side is $0$ and the left side is not.
:::

::: solution exr:gnc-tail
If $\gamma_2(T, d) = 0$, then $\Delta(T) = 0$ and $Y = 0$ almost surely. Otherwise take a sequence with $S \le 1.05 \, \gamma_2(T, d)$. All tails are from @thm:sgv-equivalence.

1. For $m \ge 1$ the variables with $v \in T_m$ fail with a probability of at most
$$ 2 \cdot 2^{2^m} e^{-2^m - u^2} = 2 e^{-u^2} e^{-(1 - \log 2) 2^m} \le 0.55 \cdot 2 e^{-u^2} . $$
For $m = 0$ there is only $v = t_0$, and nothing fails. The links of the levels $n > m$ fail with a probability of at most $2 \sum_{n > m} \exp( - 2^n (3 - \frac32 \log 2) )$. Here $3 - \frac32 \log 2 > 1.96$, $2^n \ge 2 \cdot 2^m$ and $u^2 \le 2^m$. So the sum is at most $2 e^{-u^2} \sum_{n > m} \exp(-1.96 \cdot 2^n + 2^m) \le 0.06 \cdot 2 e^{-u^2}$. The total is at most $2 e^{-u^2}$.
2. If $m \ge 1$, then $2^m < 2 u^2$, so the first threshold is at most $\sqrt3 \, K u \, \Delta(T)$. As in @eq:gnc-chain the links after the level $m$ add at most $\sqrt3 \, K (1 + \sqrt2) S$. Each $X_t$ is almost surely the limit along its chain, and by separability countably many $t$ are enough. So $\lvert X_t - X_{t_0} \rvert \le \sqrt3 \, K (u \Delta(T) + (1 + \sqrt2) S)$ for all these $t$. Double this for two points: $2 \sqrt3 \, (1 + \sqrt2) \cdot 1.05 < 9$.
3. Put $\gamma = \gamma_2(T, d)$, and let $U \ge 0$ be the least number with $Y \le 9K(\gamma + U \Delta(T))$. Then $\mathbb{P}(U > u) \le 2 e^{-u^2}$ and
$$ \mathbb{E} U^2 = \int_0^\infty \mathbb{P}(U^2 > v) \, dv \le \int_0^\infty \min(1, 2e^{-v}) \, dv = 1 + \log 2 . $$
With $\Delta(T) \le 2 \gamma$ the triangle inequality in $L^2$ gives $(\mathbb{E} Y^2)^{1/2} \le 9 K \gamma (1 + 2 \sqrt{1.7}) \le 40 K \gamma$.
:::

::: solution exr:gnc-chevet
1. The difference is $\sum_{i,j} a_{ij} (y_i x_j - y'_i x'_j)$. By @prop:sgv-sum its norm is at most $CK$ times the root of the sum of the squares of the weights. This root is the Euclidean norm of the matrix
$$ y x^{\mathsf T} - y' x'^{\mathsf T} = y (x - x')^{\mathsf T} + (y - y') x'^{\mathsf T} , $$
so it is at most $\lvert y \rvert \lvert x - x' \rvert + \lvert y - y' \rvert \lvert x' \rvert$.
2. For $Y_{x,y} = r(S) \langle g, x \rangle + r(T) \langle h, y \rangle$ we have $\mathbb{E} (Y_{x,y} - Y_{x',y'})^2 = r(S)^2 \lvert x - x' \rvert^2 + r(T)^2 \lvert y - y' \rvert^2$. With $\alpha + \beta \le \sqrt2 (\alpha^2 + \beta^2)^{1/2}$ part 1 gives @eq:gnc-comparison-increments with $CK$. The process $X$ is centred. So @thm:gnc-comparison bounds its supremum by $CK \, \mathbb{E} \sup Y_{x,y} = CK \big( r(S) w(T) + r(T) w(S) \big)$.
:::

::: solution exr:gnc-subset
Let $(T_n)$ be admissible for $T$ with the supremum $A$ of the sums.

1. Each $p \in T$ has a nearest point $\sigma(p)$ in the finite set $S$. The sets $\sigma(T_n)$ are admissible for $S$. For $s \in S$ and the point $p \in T_n$ nearest to $s$
$$ d(s, \sigma(p)) \le d(s, p) + d(p, \sigma(p)) \le 2 d(s, p) = 2 d(s, T_n) . $$
2. Let $T = \{-1, 0, 1\}$ and $S = \{-1, 1\}$. With $T_0 = \{0\}$ and $T_1 = T$ we get $\gamma_2(T) = 1$. But $\gamma_2(S) = 2$ by @exr:gnc-two-points.
3. A nearest point need not exist. For $\eta > 0$ and $p \in T_n$ choose $\sigma_n(p) \in S$ with $d(p, \sigma_n(p)) \le d(p, S) + \eta 2^{-n}$. Let $S_0 = \sigma_0(T_0)$ and $S_n = S_0 \cup \sigma_0(T_0) \cup \cdots \cup \sigma_{n-1}(T_{n-1})$. This is admissible, as in @exr:gnc-dudley. For $n \ge 1$ we have $d(s, S_n) \le 2 d(s, T_{n-1}) + \eta 2^{-n+1}$. So the sum for $s$ is at most $2A + 2 \sqrt2 \, A + C \eta \le 4.9 A + C \eta$.
:::

::: solution exr:gnc-hull
If $\gamma_2(T, d) = 0$, all $X_t$ are $0$ almost surely, and $Y_k = 0$ is enough. By @thm:gnc-majorizing $\gamma_2(T, d) \le CM$. Also $\Delta(T) \le \sqrt{2\pi} \, M$, as in the proof of that theorem.

1. The sequence $(T_n')$ is admissible. By the triangle inequality, as in @eq:gnc-chain, the sum is at most
$$ (1 + \sqrt2) \sum_{n \ge 0} 2^{n/2} d(t, T_n') \le (1 + \sqrt2) \big( \Delta(T) + 2 \sqrt2 \, \gamma_2(T, d) \big) =: \theta \le CM . $$
2. A variable of the level $n \ge 1$ has the $L^2$ norm $\theta 2^{-n/2}$, and it is jointly Gaussian with the process. There are at most $2^{2^n} \cdot 2^{2^{n-1}} \le 2^{2^{n+1}}$ of them. List the variables level by level. A variable of the level $n$ has an index $k \le \sum_{j \le n} 2^{2^{j+1}} \le 2^{2^{n+2}}$, so $1 + \log k \le 2^{n+2}$. Hence its norm is at most $2 \theta / \sqrt{1 + \log k}$. If the list is finite, fill it with zeros.
3. As $X_{t_0} = 0$ and $d(t, T_n') \to 0$, in $L^2$
$$ X_t = \sum_{n \ge 1} ( X_{\pi_n(t)} - X_{\pi_{n-1}(t)} ) = \sum_{n \ge 1} \lambda_n Y^{(n)} , \qquad \lambda_n = \frac{2^{n/2} d(\pi_n(t), \pi_{n-1}(t))}{\theta} , $$
where $Y^{(n)}$ is a variable of the list. By part 1 $\sum_n \lambda_n \le 1$. Each partial sum is a convex combination of $0$ and variables of the list.
:::

::: solution exr:gnc-measure
1. Let $(T_n)$ be admissible with the supremum $S$, and let $\delta_n = d(t, T_n)$. For $\varepsilon > \delta_n$ the ball $B(t, \varepsilon)$ holds a point of $T_n$. So its measure is at least $2^{-n-1} 2^{-2^n} \ge 2^{-2 \cdot 2^n}$. For $\varepsilon > \Delta(T)$ the measure is $1$. The numbers $\delta_n$ decrease to $0$, and
$$ \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t, \varepsilon))}} \, d\varepsilon \le \sqrt{2 \log 2} \, \Big( \Delta(T) + \sum_{n \ge 1} 2^{n/2} (\delta_{n-1} - \delta_n) \Big) \le \sqrt{2 \log 2} \, (2 + \sqrt2) S . $$
2. Let $d(s, t) = \delta > 0$. The balls of radius $\delta/2$ around $s$ and $t$ are disjoint, so one of them has a measure of at most $\frac12$. Hence $J \ge \frac\delta2 \sqrt{\log 2}$. If $\varepsilon < r_n(t)$, then $\mu(B(t, \varepsilon)) < 2^{-2^n}$, so $2^{n/2}$ is less than $( \log \mu(B(t, \varepsilon))^{-1} / \log 2 )^{1/2}$. Sum over $n$ and integrate over $\varepsilon$ as in part 2 of @exr:gnc-dudley.
3. Let $\Delta = \Delta(T) > 0$. The balls $B(t, 2 \cdot 2^{-j} \Delta)$ with $t \in U_{n,j}$ are disjoint. Each has a measure of at least $2^{-2^n}$, because its radius is larger than $r_n(t)$. So $\lvert U_{n,j} \rvert \le 2^{2^n}$, and a maximal set exists. Let $U_n = U_{n,0} \cup \cdots \cup U_{n,n}$.

   For $t \in T$ we have $r_n(t) \le \Delta$. Let $j \le n$ be the largest number with $r_n(t) \le 2^{-j} \Delta$. Since $U_{n,j}$ is maximal, $d(t, U_n) \le 4 \cdot 2^{-j} \Delta$. If $j < n$, this is less than $8 r_n(t)$. In each case $d(t, U_n) \le 8 r_n(t) + 4 \cdot 2^{-n} \Delta$.

   Let $T_0 = T_1 = \{t_0\}$ and $T_n = \{t_0\} \cup U_0 \cup \cdots \cup U_{n-2}$ for $n \ge 2$. As $\lvert U_k \rvert \le (k + 1) 2^{2^k} \le 2^{2^{k+1}}$, we have $\lvert T_n \rvert \le 1 + \sum_{k \le n-1} 2^{2^k} \le 2^{2^n}$. The sum for $t$ is at most
$$ (1 + \sqrt2) \Delta + 2 \sum_{k \ge 0} 2^{k/2} \big( 8 r_k(t) + 4 \cdot 2^{-k} \Delta \big) \le C \Delta + 16 \sum_k 2^{k/2} r_k(t) \le C J . $$
:::

::: solution exr:gnc-ellipsoid
1. For $k \ge 1$ the $2^{k-1}$ numbers $i$ with $2^{k-1} < i \le 2^k$ have $a_i \ge \alpha_k$. So $\sum_{k \ge 1} 2^k \alpha_k^2 \le 2 \sigma^2$, and $\alpha_0^2 = a_1^2 \le \sigma^2$. Let $c_k^2 = \sum_{i \in I_k} x_i^2/a_i^2$. The sum of these numbers is at most $1$, and $a_i \le \alpha_k$ for $i \in I_k$.
2. By @prop:rmn-volume the net in the block $k$ has at most $(1 + 2 \cdot 2^{l-k})^{2^k} \le 2^{(l-k+2) 2^k}$ points. There are $l + 1$ values of $j$ for each $k < l$. So the logarithm to the base $2$ of the number of points is at most
$$ l \log_2(l + 1) + \sum_{k < l} (l - k + 2) 2^k \le 4 \cdot 2^l + 2^l \sum_{i \ge 1} (i + 2) 2^{-i} = 8 \cdot 2^l . $$
3. The rounded number is at most $2 c_k + 2^{-l}$. The error of a sum of blocks is at most the sum of the errors, so
$$ d(x, V_l) \le \sum_{k < l} 2^{-(l-k)} \alpha_k (2 c_k + 2^{-l}) + \sum_{k \ge l} \alpha_k c_k . $$
Multiply by $2^{l/2}$ and sum first over $l$. The terms with $c_k$ give at most $C \sum_k 2^{k/2} \alpha_k c_k$, because the sums over $l$ are geometric. By the inequality of Cauchy and Schwarz this is at most $C \sqrt3 \, \sigma$. The terms with $2^{-l}$ give at most $\sum_k \alpha_k 2^k \sum_{l > k} 2^{-3l/2} \le C \sigma \sum_k 2^{-k/2}$.

   Let $W_n = \{0\}$ for $n \le 3$ and $W_n = \{0\} \cup V_0 \cup \cdots \cup V_{n-4}$ for $n \ge 4$. Then $\lvert W_n \rvert \le 1 + \sum_{l \le n-4} 2^{2^{l+3}} \le 2^{2^n}$. For $x \in \mathcal{E}$ the sum $\sum_n 2^{n/2} d(x, W_n)$ is at most $8 \lvert x \rvert + 4 \sum_l 2^{l/2} d(x, V_l) \le C \sigma$. The points of $W_n$ can lie outside $\mathcal{E}$. The set $\mathcal{E}$ is compact, so nearest points in $\mathcal{E}$ exist. Replace each point by one of them. As in part 1 of @exr:gnc-subset, this costs the factor $2$.
:::

::: solution exr:gnc-escape
Let $W = \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert$. By the remark after @thm:gnc-deviation $W \le 2 w(T) + 1$. Let $C_1$ be the constant in @eq:gnc-deviation-tail, and $r(T) = 1$.

1. If $x \in \ker A \cap T$, then $\lvert R_x \rvert = \sqrt m$. Put $u = \sqrt m/(4 C_1 K^2)$ and suppose that $\sqrt m \ge 4 C_1 K^2 \cdot 2 (w(T) + 1)$. Then $C_1 K^2 (W + u) \le \frac12 \sqrt m < \sqrt m$. So the event lies in the exception, and its probability is at most $2 e^{-u^2} = 2 \exp(-m/(16 C_1^2 K^4))$.
2. In @thm:gcp-escape already $\sqrt m$ a little larger than $w(T)$ is enough. The number of rows is right up to a small error, and the exponent has the constant $\frac12$. Here all constants are unknown, but the entries need not be Gaussian and not even independent in a row.
3. Let $T = \{ (e_1 - e_2)/\sqrt2, (e_1 + e_2)/\sqrt2 \}$. The first point is in the kernel if the first two columns of $A$ are equal, and the second one if they are opposite. Each event has the probability $2^{-m}$, and they are disjoint.
:::

::: solution exr:gnc-bernoulli
For a finite set all suprema are maxima. We may shift $T_2$ by a vector and $T_1$ by its negative.

1. Let $T$ be finite. The variables $\varepsilon_i \lvert g_i \rvert$ are independent standard Gaussian variables if the signs and the $g_i$ are independent. For fixed signs the maximum is a convex function of the numbers $\lvert g_i \rvert$. Jensen's inequality for the mean over them gives
$$ w(T) = \mathbb{E} \max_{t \in T} \sum_i \varepsilon_i \lvert g_i \rvert t_i \ge \mathbb{E} \max_{t \in T} \sum_i \varepsilon_i \, \mathbb{E} \lvert g_i \rvert \, t_i = \sqrt{2/\pi} \; b(T) . $$
For $t = x + y$ with $x \in T_1$ and $y \in T_2$ we have $\sum_i \varepsilon_i t_i \le \sum_i \lvert x_i \rvert + \sum_i \varepsilon_i y_i$. Take the maximum and the mean, and use the first claim for $T_2$.
2. Let $P_k$ keep the first $k$ coordinates, and let $S_k = \{ P_k t^1, \ldots, P_k t^k \}$. By Jensen's inequality for the mean over the signs after $k$, $b(S_k) \le b(\{t^1, \ldots, t^k\}) \le b(T) =: b$. So $P_k t^j = x^{j,k} + y^{j,k}$ for $j \le k$, with $\sum_i \lvert x^{j,k}_i \rvert \le Cb$ and $w(\{ y^{1,k}, \ldots, y^{k,k} \}) \le Cb$. Each coordinate of $x^{j,k}$ is at most $Cb$ in absolute value. By a diagonal argument there is a subsequence of the $k$ along which $x^{j,k}_i \to x^j_i$ for all $i$ and $j$. Then also $y^{j,k}_i \to y^j_i = t^j_i - x^j_i$.

   By Fatou's lemma $\sum_i \lvert x^j_i \rvert \le Cb$. So $x^j \in \ell^2$ and $y^j \in \ell^2$. Again by Fatou's lemma $\lvert y^j - y^l \rvert \le \liminf_k \lvert y^{j,k} - y^{l,k} \rvert$. Fix $m$ and $\delta > 0$. For large $k$ in the subsequence $\lvert y^j - y^l \rvert^2 \le \lvert y^{j,k} - y^{l,k} \rvert^2 + 2 \delta^2$ for all $j, l \le m$. The right side is the second moment of the increments of $\langle g, y^{j,k} \rangle + \delta g'_j$ with new independent variables $g'_j$. @thm:gcp-sudakov-fernique gives
$$ w(\{ y^1, \ldots, y^m \}) \le Cb + \delta \sqrt{2 \log m} . $$
   Let $\delta \to 0$. As $m$ is arbitrary, $T_1 = \{x^1, x^2, \ldots\}$ and $T_2 = \{y^1, y^2, \ldots\}$ satisfy the theorem.
3. $\ell^2$ is separable, so $T$ has a countable dense subset $\{t^1, t^2, \ldots\}$. Take its decomposition. For $t \in T$ choose $t^{j_l} \to t$ such that the $x^{j_l}$ converge in each coordinate, to $x$ say. Then $\sum_i \lvert x_i \rvert \le Cb$, and $y^{j_l} \to y = t - x$ in each coordinate. Let $T_1$ be the set of all these $x$ and $T_2$ the set of all these $y$. A finite subset of $T_2$ is the limit of finite subsets of $\{y^1, y^2, \ldots\}$, whose widths are at most $Cb$. The argument of part 2 gives $w(T_2) \le Cb$.
:::

::: solution exr:gnc-computing
The test `TestRandomSets` of the package does this with a fixed seed. The least ratio is $1.27$ and the largest one is $2.28$. By @eq:gnc-computing the ratio cannot be less than $\frac15$, if the estimate of $w(T)$ is exact. An upper bound for the ratio is not known from the text.
:::

::: solution exr:gnc-lean-sums
The first proof is by induction. The step needs $4 + \sqrt2 \le 4\sqrt2$, which follows from $\sqrt2 \ge \frac43$.

```lean
open Finset

example (m : ℕ) :
    ∑ n ∈ range (m + 1), (√2 : ℝ) ^ n ≤ 4 * √2 ^ m := by
  have h : (4 : ℝ) / 3 ≤ √2 := Real.le_sqrt_of_sq_le (by norm_num)
  induction m with
  | zero => norm_num
  | succ m ih =>
    rw [sum_range_succ, pow_succ]
    have hp : (0 : ℝ) < √2 ^ m := by positivity
    nlinarith [mul_le_mul_of_nonneg_left h hp.le]

example {α : Type*} (T : Finset α) (n : ℕ) (h : #T ≤ 2 ^ 2 ^ n) :
    #(T ×ˢ T) ≤ 2 ^ 2 ^ (n + 1) := by
  rw [card_product, pow_succ 2 n, mul_two, pow_add]
  exact Nat.mul_le_mul h h
```
:::
