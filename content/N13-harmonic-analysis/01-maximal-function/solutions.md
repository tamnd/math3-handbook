---
title: Solutions
---

## Check yourself

::: answer chk:hmx-opening
1. $Mf(5) = \frac{1}{2 \cdot 5} = \frac{1}{10}$ and $\widetilde{M}f(5) = \frac15$.
2. Exactly for $0 < x < 1$. At $x = 0$ and $x = 1$ we have $f = 1$ and $Mf = \frac12$. Outside $[0, 1]$ we have $f = 0 < Mf$.
3. The substitution $y \mapsto ry$ turns the mean of $|g|$ over $B_s(x)$ into the mean of $|f|$ over $B_{rs}(rx)$, so $Mg(x) = Mf(rx)$. Hence $|\{Mg > \alpha\}| = r^{-n} |\{Mf > \alpha\}|$, and $\lVert g \rVert_1 = r^{-n} \lVert f \rVert_1$. The bound for $g$ is the bound for $f$, with the same constant.
:::

::: answer chk:hmx-dyadic
1. $[\frac14, \frac12)$, $[0, \frac12)$, $[0, 1)$ and $[0, 2)$.
2. $[0, \frac12)$ holds the mass at $0$ and not the mass at $\frac12$, so $M_d^\mu f(0) = 1$. An interval that holds $\frac12$ and $0$ holds both masses, so $M_d^\mu f(\frac12) = \frac{1}{1 + 3} = \frac14$.
3. The inner integral $\int_0^{g_A} \alpha^{p-2} \, d\alpha$ is finite only for $p > 1$. The proof that $\lVert g_A \rVert_p$ is finite uses the same integral.
:::

::: answer chk:hmx-weak-spaces
1. $e^{-x} > \alpha$ means $x < \log \frac1\alpha$. So $d_f(\alpha) = \log \frac1\alpha$ for $0 < \alpha < 1$, and $d_f(\alpha) = 0$ for $\alpha \ge 1$. Both $\int_0^1 \log \frac1\alpha \, d\alpha$ and $\int_0^\infty e^{-x} \, dx$ are $1$.
2. Both are $c \, \mu(E)^{1/p}$, since $d_f(\alpha) = \mu(E)$ for $\alpha < c$ and $d_f(\alpha) = 0$ for $\alpha \ge c$.
3. On $(0, \frac12)$ we have $|\log x| \ge \log 2$, so the function is at most $\frac{1}{x \log 2}$, and it is in weak $L^1$. It is not in $L^1$, since $-\log |\log x|$ is a primitive and goes to $-\infty$ for $x \to 0$.
:::

::: answer chk:hmx-comparison
1. $M_d f$ is $2^{-k}$ on $[2^{k-1}, 2^k)$ for $k \ge 1$. So $\{M_d f > \frac18\} = [0, 4)$, of length $4$. On the line $M_c = M$, and $\{Mf > \frac12\} = (0, 1)$, of length $1$. The proposition allows $2 \cdot 4 = 8$.
2. The end points of generation $4$ are $\frac{j}{16} + \frac{1}{48} = \frac{3j + 1}{48}$. The interval $[\frac{46}{48}, \frac{49}{48})$ holds $[0.99, 1.01]$, and its length $\frac{1}{16} = 0.0625$ is at most $0.12$.
3. For $x < 0$ the best interval ends at $1$, and $M_+ f(x) = \frac{1}{1 - x}$. On $[0, 1)$ the value is $1$, and for $x \ge 1$ it is $0$. So $\{M_+ f > \alpha\} = (1 - \frac1\alpha, 1)$ has the length $\frac1\alpha$, and the integral of $f$ over it is $1 = \alpha \cdot \frac1\alpha$.
:::

::: answer chk:hmx-besicovitch
1. The points of the circle at angles of at most $60°$ from $x_1$ are $x_1$ and its two neighbors. With the mass at $0$ there are four masses.
2. There may be no largest ball: the supremum of $r$ over $A_k$ need not be a value of $r$. The factor $\frac34$ gives $r_k < \frac43 r_i$, and the count uses this bound.
3. The claim is for $\mu$-almost every $x$, and this is $x = 0$. The Lebesgue decomposition has $f(0) = 0$ and $\nu_s = \nu$. The formula says $\frac{2r}{1} \to 0$, and this is true.
:::

::: answer chk:hmx-endpoint
1. Yes. Here $|f| \log^+ |f| = \frac12 |x|^{-1/2} \log \frac{1}{|x|}$ on $[-1, 1]$, and this is integrable.
2. $Mw = 1$. Then @eq:hmx-weighted-weak is the weak bound of N6 with another constant, and @eq:hmx-weighted-strong is the bound in $L^p$.
3. The $Q_j$ are disjoint, so the integrals over them add up to at most the integral over $\mathbb{R}^n$. The set $\{Mf > \alpha\}$ is covered by the cubes $2Q_j$ and not by the $Q_j$. The weight may be $0$ on $Q_j$ and large on the rest of $2Q_j$.
:::

::: answer chk:hmx-strong
1. $M_s 1_{[0, 1]^2}(4, \frac12) = m(4) \, m(\frac12) = \frac14$. A centred square with side $\ell > 6$ meets the unit square in the area $\min(\frac\ell2 - 3, 1)$. The mean is largest for $\ell = 8$, and it is $\frac{1}{64}$.
2. $M_s = \frac25 \cdot \frac13 = \frac{2}{15} = 0.133\ldots$ there. This is above $\frac18$ and not above $\frac14$. So the point is in the first set and not in the second.
3. Each step uses the bound of $M^{(i)}$ on $L^p$, which needs $p > 1$. At $p = 1$ the first step leads out of $L^1$, and the second step has no input.
:::

::: answer chk:hmx-kernels
1. $c_2 = \frac{\Gamma(3/2)}{\pi^{3/2}} = \frac{1}{2\pi}$, so $P_t(x) = \frac{t}{2\pi (t^2 + |x|^2)^{3/2}}$.
2. $k$ is its own radial majorant with the integral $\pi$. So $\sup_t |f * k_t| \le \pi Mf$.
3. $u(x, t) = \frac12 + \frac1\pi \arctan \frac{x}{t}$, so $u(st, t) = \frac12 + \frac1\pi \arctan s$ for each $t$. The limit depends on $s$, so there is no nontangential limit at $0$. This agrees with the theorem, since $0$ is not a Lebesgue point of $f$.
:::

::: answer chk:hmx-computing
1. The means over the pairs are $1$ and $3$, and the mean over the whole is $2$. The result is $2, 2, 3, 6$.
2. $F_0 = 0$, $F_1 = 2$, so $T = 2$ at the start. The slope $3 - 1$ is positive, so the whole step $(0, 1)$ is in the set, and $T$ stays $2$. The left part is $(-2, 0)$. The set $(-2, 1)$ has the length $3$, and $1 \cdot 3 = \int f$.
3. Step 3 has $N - 1$ additions, each with one halving. Step 4 has $2N - 2$ comparisons.
:::

## Solutions

::: solution exr:hmx-two-blocks
*Centred.* The mean over $(\frac74 - r, \frac74 + r)$ is $0$ for $r \le \frac14$. For $\frac14 \le r \le \frac34$ only the right block counts, and the mean $\frac{r - 1/4}{2r}$ grows to $\frac13$. For $\frac34 \le r \le \frac54$ both blocks count, and the mean $\frac{2r - 1}{2r} = 1 - \frac{1}{2r}$ grows to $\frac35$. For $\frac54 \le r \le \frac74$ it is $\frac{r + 1/4}{2r} = \frac12 + \frac{1}{8r}$, and for $r \ge \frac74$ it is $\frac1r$. Both fall. So the largest mean is $\frac35$, at $r = \frac54$.

*Uncentred.* By @eq:hmx-uncentred-line we need the larger of the two one-sided values. To the right, the mean over $(\frac74, \frac74 + h)$ is $1 - \frac{1}{4h}$ for $\frac14 \le h \le \frac54$ and $\frac1h$ after that. So $M_+ f(\frac74) = \frac45$. To the left, the mean over $(\frac74 - h, \frac74)$ is $1 - \frac{3}{4h}$ for $\frac34 \le h \le \frac74$ and $\frac1h$ after that. So $M_- f(\frac74) = \frac47$. The larger one is $\frac45$.
:::

::: solution exr:hmx-root
$|x|^{-1/2} > \alpha$ means $0 < |x| < \alpha^{-2}$, so $d_f(\alpha) = 2 \alpha^{-2}$. Then $\alpha \, d_f(\alpha)^{1/2} = \sqrt2$ for each $\alpha$, and $\lVert f \rVert_{2,\infty} = \sqrt2$. For no finite $p$ is $f$ in $L^p(\mathbb{R})$: the integral of $|x|^{-p/2}$ is infinite near $0$ for $p \ge 2$ and far from $0$ for $p \le 2$. Also $f$ is not bounded.
:::

::: solution exr:hmx-dyadic-block
For $x < 0$ no dyadic interval holds $x$ and meets the block, so $M_d f(x) = 0$. On $[0, \frac18)$ the value is $1$. For $2^{k-1} \le x < 2^k$ with $k \ge -2$ the smallest dyadic interval that holds $x$ and meets the block is $[0, 2^k)$, so $M_d f(x) = 2^{-3-k}$. The values are $\frac12$ on $[\frac18, \frac14)$, $\frac14$ on $[\frac14, \frac12)$, and so on.

So $\{M_d f > \frac14\} = [0, \frac14)$, of length $\frac14$. The largest dyadic interval with a mean above $\frac14$ is $[0, \frac14)$, with the mean $\frac12$. It is the only stopping cube, and its mean is as large as @eq:hmx-stopping allows. The weak bound is $4 \lVert f \rVert_1 = \frac12$, twice the length.
:::

::: solution exr:hmx-half-line
The number $0$ is an end point of each generation. So no dyadic interval holds points of both half-lines $(-\infty, 0)$ and $[0, \infty)$. For $x < 0$ each dyadic interval that holds $x$ lies in $(-\infty, 0)$, where $f = 0$. Hence $M_d f(x) = 0$.

In $\mathbb{R}^n$ a dyadic cube is a product of dyadic intervals. If a coordinate of $x$ is negative, then no dyadic cube that holds $x$ meets the set where all coordinates are $\ge 0$. If all coordinates of $x$ are $\ge 0$, then each dyadic cube that holds $x$ lies in this set. So the dyadic grid cuts $\mathbb{R}^n$ into $2^n$ parts that do not see each other.
:::

::: solution exr:hmx-holder
For $r > 0$ and $z \in B_r(0)$ we have $|f(x + z)| \le |f(y + z)| + L |x - y|^\gamma$. Take the mean over $z \in B_r(0)$. The mean of $|f|$ over $B_r(x)$ is at most the mean over $B_r(y)$ plus $L |x - y|^\gamma$, and so it is at most $Mf(y) + L |x - y|^\gamma$. The supremum over $r$ gives $Mf(x) \le Mf(y) + L|x - y|^\gamma$. Since $f$ is bounded, $Mf$ is finite, and we may subtract $Mf(y)$. Exchange $x$ and $y$ for the other sign.
:::

::: solution exr:hmx-kolmogorov
Write $K = \lVert f \rVert_{p,\infty}$. If $\mu(E) = 0$ or $K = 0$, then both sides are $0$. Otherwise let $A = K \mu(E)^{-1/p}$. The measure of $E \cap \{|f| > \alpha\}$ is at most $\mu(E)$ and at most $K^p \alpha^{-p}$. We use @eq:hmx-power for $f$ on the finite measure space $E$, with the first bound below $A$ and the second above $A$:
$$ \begin{aligned} \int_E |f|^q \, d\mu &\le q \int_0^A \alpha^{q-1} \mu(E) \, d\alpha + q \int_A^\infty \alpha^{q-1-p} K^p \, d\alpha \\ &= A^q \mu(E) + \frac{q}{p - q} A^{q-p} K^p = \Big( 1 + \frac{q}{p - q} \Big) K^q \mu(E)^{1 - q/p} . \end{aligned} $$
The second integral is finite because $q < p$. The factor is $\frac{p}{p - q}$.
:::

::: solution exr:hmx-weak-complete
Write $K(f) = \lVert f \rVert_{p,\infty}$.

*The two inequalities.* @prop:hmx-kolmogorov with $q = 1$ says $\int_E |f| \, d\mu \le p' \mu(E)^{1/p'} K(f)$, so $N(f) \le p' K(f)$. For the other one let $\alpha > 0$, and let $E \subseteq \{|f| > \alpha\}$ have a finite measure. If $\mu(E) > 0$, then $\alpha \mu(E) \le \int_E |f| \, d\mu \le N(f) \mu(E)^{1/p'}$, so $\alpha \mu(E)^{1/p} \le N(f)$. As $\mu$ is σ-finite, such sets $E$ grow to $\{|f| > \alpha\}$. Hence $K(f) \le N(f)$. This part of the proof works for each measurable $f$ with $N(f) < \infty$, so such an $f$ is in $L^{p,\infty}$.

*Norm.* For fixed $E$ the number $\int_E |f| \, d\mu$ satisfies the triangle inequality, and a factor $c$ comes out as $|c|$. Both facts carry over to the supremum. If $N(f) = 0$, then $K(f) = 0$, and $f = 0$ almost everywhere.

*Completeness.* Let $(f_i)$ be a Cauchy sequence for $N$. Let $X_1 \subseteq X_2 \subseteq \dots$ be sets of finite measure with union $X$. On $X_m$ we have $\int_{X_m} |f_i - f_j| \, d\mu \le \mu(X_m)^{1/p'} N(f_i - f_j)$. So $(f_i)$ is a Cauchy sequence in $L^1(X_m)$, and it converges there (@thm:lsp-riesz-fischer). The limits for different $m$ agree almost everywhere, and they give one function $f$ on $X$. A subsequence converges to $f$ almost everywhere on $X_1$, a subsequence of it on $X_2$, and so on. The diagonal sequence $(f_{i_l})$ converges to $f$ almost everywhere on $X$.

Let $\varepsilon > 0$ and let $i_0$ be such that $N(f_i - f_j) \le \varepsilon$ for $i, j \ge i_0$. For $i \ge i_0$ and each $E$ with $0 < \mu(E) < \infty$, Fatou's lemma gives
$$ \mu(E)^{-1/p'} \int_E |f_i - f| \, d\mu \le \liminf_{l \to \infty} \mu(E)^{-1/p'} \int_E |f_i - f_{i_l}| \, d\mu \le \varepsilon . $$
So $N(f_i - f) \le \varepsilon$. Hence $f_i - f$ is in $L^{p,\infty}$, and so is $f$, and $N(f_i - f) \to 0$.
:::

::: solution exr:hmx-log
*The function $f$.* Let $r > 1 + |x|$ and look at $(x - r, x + r)$. The points $y$ with $|y| < \sqrt r$ have a measure of at most $2\sqrt r$. At the other points $|f(y)| \ge \frac12 \log r$. So the mean is at least $\big( 1 - \frac{1}{\sqrt r} \big) \frac12 \log r$, and this goes to $\infty$ with $r$.

*The function $g$.* We have $\lVert g \rVert_1 = 2 \int_0^1 |\log y| \, dy = 2$. Let $x \ne 0$. For $r \le \frac{|x|}{2}$ all points $y$ of $(x - r, x + r)$ have $|y| \ge \frac{|x|}{2}$, so $|g(y)| \le \log^+ \frac{2}{|x|}$, and the mean is at most this number. For $r > \frac{|x|}{2}$ the mean is at most $\frac{2}{2r} < \frac{2}{|x|}$. So $Mg(x) < \infty$. At $x = 0$ and for $r < 1$ the mean is $\frac1r \int_0^r |\log y| \, dy = 1 + \log \frac1r$, which goes to $\infty$ for $r \to 0$. This agrees with the weak bound: $Mg$ is finite almost everywhere, and for $f \notin L^1$ the bound says nothing.
:::

::: solution exr:hmx-two-shifts
1. Let $I$ be a bounded open interval with $x \in I$. By @lem:hmx-shifted-grids there is an interval $I' \supseteq I$ of $\mathcal{D}$ or of $\mathcal{D}^{1/3}$ with $|I'| \le 6|I|$. So
$$ \frac{1}{|I|} \int_I |f| \, dy \le \frac{6}{|I'|} \int_{I'} |f| \, dy \le 6 \max(M_d f(x), M^{1/3} f(x)) . $$
Take the supremum over $I$.

2. In both grids, an end point $a$ of generation $0$ is an end point of each generation $k \ge 0$. For $\mathcal{D}$ take $a = 0$, and for $\mathcal{D}^{1/3}$ take $a = \frac13$. The interval $(a - \varepsilon, a + \varepsilon)$ holds $a$ inside, so no interval of generation $k \ge 0$ holds all of it. An interval of the grid that holds it has a length of at least $2$. For $\varepsilon \to 0$ the quotient $\frac{2}{2\varepsilon}$ of the lengths is not bounded.
:::

::: solution exr:hmx-dyadic-constant
$M_d f$ is $1$ on $[0, 1)$, it is $2^{-k}$ on $[2^{k-1}, 2^k)$ for $k \ge 1$, and it is $0$ on $(-\infty, 0)$. So
$$ \lVert M_d f \rVert_p^p = 1 + \sum_{k=1}^\infty 2^{k-1} 2^{-kp} = 1 + \frac12 \sum_{k=1}^\infty 2^{-k(p-1)} = 1 + \frac{1}{2(2^{p-1} - 1)} . $$
As $\lVert f \rVert_p = 1$, this number is at most $C^p$. Put $t = p - 1$, so $0 < t \le 1$. The function $2^t - 1$ is convex and equals $t$ at $t = 0$ and $t = 1$, so $2^t - 1 \le t$. Hence $C^p \ge 1 + \frac{1}{2t} = \frac{1 + 2t}{2t}$. We compare this with $(3t)^{-p}$:
$$ (3t)^{1 + t} \cdot \frac{1 + 2t}{2t} = \frac{3^{1+t} (1 + 2t)}{2} \, t^t \ge \frac32 \, t^t \ge \frac32 e^{-1/e} > 1.03 . $$
Here $t^t = e^{t \log t}$, and $t \log t$ has the smallest value $-\frac1e$. So $C^p \ge (3t)^{-p}$, and $C \ge \frac{1}{3(p - 1)}$.
:::

::: solution exr:hmx-rising-sun
We have $x \in E$ exactly if there is $y > x$ with $F(y) > F(x)$. The function $F$ is continuous. So if $y$ works for $x$, it works for all points near $x$, and $E$ is open. Hence $E$ is a countable union of disjoint open intervals, its components. Since $f \in L^1$, we have $F(x) \to -\infty$ for $x \to \infty$ and $F(x) \to \infty$ for $x \to -\infty$. Let $(a, b)$ be a component.

*$b$ is finite.* Suppose that $b = \infty$, and let $x \in (a, \infty)$. As $F \to -\infty$, the function $F$ has a largest value on $[x, \infty)$, at some point $c$. No later point is higher, so $c \notin E$. But $c \ge x > a$, a contradiction.

*$F(x) \le F(b)$ for $a < x < b$.* Let $c$ be the last point of $[x, b]$ at which $F$ is largest on $[x, b]$. Suppose that $c < b$. Then $c \in E$, so there is $y > c$ with $F(y) > F(c)$. This $y$ is not in $[x, b]$, so $y > b$ and $F(y) > F(c) \ge F(b)$. Then $b \in E$, which is false for the end point of a component. So $c = b$.

*$a$ is finite.* Otherwise $F \le F(b)$ on $(-\infty, b)$, against $F(x) \to \infty$ for $x \to -\infty$.

*The equality.* By continuity $F(a) \le F(b)$. Since $a \notin E$ and $b > a$, also $F(b) \le F(a)$. So $F(a) = F(b)$, and this is $\int_a^b |f| \, dy = \alpha (b - a)$. The sum over all components is @eq:hmx-rising-sun. Its right side is at most $\lVert f \rVert_1$, so $E$ has finite measure.
:::

::: solution exr:hmx-line-constant
1. Among the subfamilies with the same union choose one with the fewest intervals. Suppose that a point $x$ lies in three of its intervals. Take the one with the smallest left end point and the one with the largest right end point. Both hold $x$, so their union is an interval, and it holds the third one. We can drop the third interval and keep the union. This contradicts the choice.

2. Let $E = \{\widetilde{M}_\mu f > \alpha\}$. It is the union of the bounded open intervals $I$ with $\int_I |f| \, d\mu > \alpha \mu(I) > 0$, so it is open. Let $K \subseteq E$ be compact. Finitely many of these intervals cover $K$. By part 1 we may assume that no point lies in three of them. So the sum of their indicator functions is at most $2$, and
$$ \mu(K) \le \sum_I \mu(I) \le \frac1\alpha \sum_I \int_I |f| \, d\mu = \frac1\alpha \int |f| \sum_I 1_I \, d\mu \le \frac2\alpha \lVert f \rVert_{L^1(\mu)} . $$
The open set $E$ is the union of a growing sequence of compact sets. Hence the same bound holds for $\mu(E)$. The proof uses the order of the line, and the example of Section 1.5 shows that nothing like it is true in the plane.
:::

::: solution exr:hmx-plane-measure
We put copies of the example of Section 1.5 with more and more points far from each other. For $m \ge 1$ let $c_m = (4m, 0)$, and let $S_m$ be a set of $2^m$ equally spaced points on the circle with center $c_m$ and radius $1$. Let $\mu$ have the mass $4^{-m}$ at $c_m$ and at each point of $S_m$, for all $m$. Then $\mu(\mathbb{R}^2) = \sum_m 4^{-m}(1 + 2^m) < \infty$.

Let $x \in S_m$. As in the example, a disc slightly larger than the closed disc with the diameter from $c_m$ to $x$ holds the masses at $c_m$ and $x$ and no other. The other circles are too far away. So a function $f \ge 0$ satisfies $\widetilde{M}_\mu f \ge \frac12 f(c_m)$ on $S_m \cup \{c_m\}$.

*No constant.* For $f = 1_{\{c_m\}}$ the norm is $4^{-m}$. For $\alpha < \frac12$ the set $\{\widetilde{M}_\mu f > \alpha\}$ has a measure of at least $4^{-m}(1 + 2^m)$. A weak bound gives $C \ge \alpha (1 + 2^m)$, for each $m$.

*One function.* Let $f(c_m) = \frac{4^m}{m^2}$ for each $m$, and $f = 0$ elsewhere. Then $\lVert f \rVert_{L^1(\mu)} = \sum_m \frac{1}{m^2} < \infty$. For $\alpha = \frac{4^m}{4m^2}$ the set $\{\widetilde{M}_\mu f > \alpha\}$ holds $S_m \cup \{c_m\}$. So $\alpha \, \mu\{\widetilde{M}_\mu f > \alpha\} \ge \frac{1 + 2^m}{4m^2}$, and this goes to $\infty$ with $m$.
:::

::: solution exr:hmx-llogl-converse
1. Let $Q_1, Q_2, \dots$ be the stopping cubes of $f$ at the height $\alpha$. Their union is $\{M_d f > \alpha\}$. By @eq:hmx-stopping-outside almost every point with $|f| > \alpha$ lies in one of them. By @eq:hmx-stopping the integral of $|f|$ over $Q_j$ is at most $2^n \alpha |Q_j|$. So
$$ \int_{\{|f| > \alpha\}} |f| \, dx \le \sum_j \int_{Q_j} |f| \, dx \le 2^n \alpha \sum_j |Q_j| = 2^n \alpha \, |\{M_d f > \alpha\}| . $$

2. Let $\alpha \ge 1$ and $x \notin Q$. A dyadic cube that holds $x$ and meets $Q$ is larger than $Q$, so its measure is at least $2^n$. The mean of $|f|$ over it is at most $2^{-n} < \alpha$. Hence $\{M_d f > \alpha\} \subseteq Q$ for $\alpha \ge 1$. By Tonelli's theorem, part 1 and @prop:fub-layer-cake,
$$ \int_Q |f| \log^+ |f| \, dx = \int_1^\infty \frac1\alpha \int_{\{|f| > \alpha\}} |f| \, dx \, d\alpha \le 2^n \int_1^\infty |\{M_d f > \alpha\}| \, d\alpha \le 2^n \int_Q M_d f \, dx . $$
:::

::: solution exr:hmx-melas
*Above.* $Mf \le \widetilde{M}f$, so $C \le 2$ by @eq:hmx-uncentred-line.

*Below.* Let $N \ge 2$ and $0 < \varepsilon < \frac18$. Let $f = \frac{1}{2\varepsilon}$ on the intervals $(j - \varepsilon, j + \varepsilon)$ for $j = 0, \dots, N - 1$, and $f = 0$ elsewhere. Each block has the integral $1$, so $\lVert f \rVert_1 = N$.

Let $x \in [0, N - 1]$, and let $s \le \frac12$ be the distance of $x$ from the nearest integer. The interval with center $x$ and radius $s + \varepsilon$ holds at least one block. The interval with the radius $1 - s + \varepsilon$ holds the two blocks next to $x$. If $x$ is an integer, it holds at least two blocks as well. So
$$ Mf(x) \ge \max\Big( \frac{1}{2(s + \varepsilon)} , \; \frac{1}{1 - s + \varepsilon} \Big) . $$
The first number falls with $s$ and the second grows. They are equal for $s = \frac{1 - \varepsilon}{3}$, with the value $\alpha_\varepsilon = \frac{3}{2(1 + 2\varepsilon)}$. So $Mf \ge \alpha_\varepsilon$ on $[0, N - 1]$. For $0 < s < \frac{1 - \varepsilon}{3}$ the first bound also holds at $x = -s$ and at $x = N - 1 + s$, and it is above $\alpha_\varepsilon$ there. So for each $\alpha < \alpha_\varepsilon$ the set $\{Mf > \alpha\}$ has a length of at least $N - 1 + \frac23 (1 - \varepsilon)$, and
$$ C \ge \frac{\alpha}{N} \Big( N - \frac13 - \frac{2\varepsilon}{3} \Big) . $$
Let $\alpha \to \alpha_\varepsilon$ and then $\varepsilon \to 0$. This gives $C \ge \frac32 \big( 1 - \frac{1}{3N} \big) = \frac32 - \frac{1}{2N}$ for each $N$, so $C \ge \frac32$.

*What we cite.* Melas proved that $C$ is the larger root of $12 C^2 - 22 C + 5 = 0$, which is $\frac{11 + \sqrt{61}}{12}$ [@melas2003]. His proof of the bound from above is long, and we do not give it.
:::

::: solution exr:hmx-dimension
For $p = \infty$ the constant $1$ works. Let $p < \infty$. We may assume that $f \ge 0$ is a Borel function. Fix an integer $m \ge 3$ with $\frac{m}{m-1} < p$. The number $m$ depends on $p$ only. For $n < m$ the bounds of N6 give finitely many constants, and we take the largest. Let $n \ge m$.

*The ball as a mean of planes.* Let $\sigma_k$ be the surface measure of the unit sphere in $\mathbb{R}^k$, and $|\sigma_k|$ its total mass. The orthogonal group $O(n)$ is compact, so it has a Haar measure $d\rho$ of total mass $1$ (@thm:rmk-haar), first a left one. It is also a right one: moving it from the right gives a left Haar measure of mass $1$, and this is the same measure. We embed $\mathbb{R}^m$ in $\mathbb{R}^n$ as the set of the points $(y, 0)$. For $y \in \mathbb{R}^n$ with $|y| = s$ the integral $\int f(x - \rho y) \, d\rho$ depends only on $s$. For, if $|y'| = s$, then $y' = \rho_0 y$ for a $\rho_0 \in O(n)$, and the measure is invariant. Now we integrate also over all points $y$ of the sphere of radius $s$ in $\mathbb{R}^n$ and exchange the two integrals. The measure $\sigma_n$ is invariant under rotations (@thm:cvar-polar). So the number is the mean $A_s f(x)$ of $f$ over the sphere with center $x$ and radius $s$ in $\mathbb{R}^n$. With polar coordinates in $\mathbb{R}^m$ and in $\mathbb{R}^n$
$$ \int_{O(n)} \int_{\{|y| < r\}} f(x - \rho y) \, |y|^{n-m} \, dy \, d\rho = |\sigma_m| \int_0^r A_s f(x) \, s^{n-1} \, ds = \frac{|\sigma_m|}{|\sigma_n|} \int_{B_r(x)} f \, dz . $$
Here $y$ runs through $\mathbb{R}^m$. The weight $|y|^{n-m}$ is what the volume of $\mathbb{R}^n$ has in excess of that of $\mathbb{R}^m$. Divide by the same identity for $f = 1$. So the mean of $f$ over $B_r(x)$ is $\int_{O(n)} T_\rho^r f(x) \, d\rho$, where $T_\rho^r f(x)$ is the mean of $f(x - \rho y)$ over $|y| < r$ in $\mathbb{R}^m$ with the weight $|y|^{n-m}$.

*One plane.* Let $T_\rho f = \sup_{r > 0} T_\rho^r f$. The integrals are continuous in $r$ from the left, so rational $r$ are enough, and $T_\rho f(x)$ is a Borel function of $(\rho, x)$. In polar coordinates of $\mathbb{R}^m$, $T_\rho^r f(x)$ is a mean over $s < r$ of the means of $f(x - \rho y)$ over the spheres $|y| = s$ of $\mathbb{R}^m$. So it is at most the supremum of these means over $s$. Write $x = \rho(v, w)$ with $v \in \mathbb{R}^m$ and $w \in \mathbb{R}^{n-m}$. Then $f(x - \rho y) = (f \circ \rho)(v - y, w)$. For fixed $w$ this supremum is the spherical maximal function on $\mathbb{R}^m$ of $v \mapsto (f \circ \rho)(v, w)$. Let $C$ be the constant of Stein's theorem for $m$ and $p$. Integrate the $p$-th powers over $v$ and then over $w$. Rotations keep Lebesgue measure (@prop:cvar-rotation), so $\lVert T_\rho f \rVert_p \le C \lVert f \rVert_p$ for each $\rho$.

*All planes.* We have $Mf \le \int_{O(n)} T_\rho f \, d\rho$. By Hölder's inequality for the measure $d\rho$ of mass $1$, $(Mf)^p \le \int_{O(n)} (T_\rho f)^p \, d\rho$. Integrate over $x$ and use Tonelli's theorem. This gives $\lVert Mf \rVert_p \le C \lVert f \rVert_p$, and $C$ depends only on $m$ and $p$, so only on $p$.

*What we cite.* The spherical maximal theorem is due to Stein [@stein1976], and Chapter 10 proves it. The idea to rotate a plane of fixed dimension is from [@stein1982].
:::

::: solution exr:hmx-compute
Let $f = 0$ outside $[-R, R]$. For each $x$ the interval with center $x$ and radius $|x| + R$ holds $(-R, R)$, so $Mf(x) \ge \frac{\lVert f \rVert_1}{2(|x| + R)}$. This is above $\alpha$ for $|x| < \frac{\lVert f \rVert_1}{2\alpha} - R$. So $\alpha \, |\{Mf > \alpha\}| \ge \lVert f \rVert_1 - 2R\alpha$ for small $\alpha$, and $\alpha \to 0$ gives $c(f) \ge 1$. In the uncentred case, for $|x| > R$ an interval of length close to $|x| + R$ is enough, and for $|x| \le R$ one of length close to $2R$. So for small $\alpha$ the set has a length of at least $\frac{2 \lVert f \rVert_1}{\alpha} - 2R$, and $\tilde{c}(f) \ge 2$. By @eq:hmx-uncentred-line it is $2$.

The function `WeakCentered` of the package computes $c(f)$ from the values of $Mf$ on a fine grid. For $200$ random tables of $16$ numbers, uniform in $[0, 1]$, the largest value is $1.00$, and for $200$ tables of length $64$ with about one cell in eight not $0$ it is $1.19$. So random tables do not come near to the best constant. The tables with $m$ equal cells do better:

| $m$ | 2 | 5 | 10 | 20 | 40 |
| --- | --- | --- | --- | --- | --- |
| computed $c(f)$ | 1.24 | 1.39 | 1.44 | 1.46 | 1.47 |
| $\frac32 - \frac{1}{2m}$ | 1.25 | 1.40 | 1.45 | 1.475 | 1.4875 |

The second line is the bound for point masses from @exr:hmx-melas. The cells have the width $\frac{1}{100}$ of their distance, and so they stay a little below it. They come near to $\frac32$, and not to the constant $1.5675$ of Melas.
:::

::: solution exr:hmx-lean
Lean writes $2^{-i}$ as a power with an integer exponent. We first treat $i \le j$. Then $j = i + m$ with a natural number $m$, and the end points of generation $i$ are multiples of $2^m$ in the scale of generation $j$. If $k 2^m \le l$ and $l + 1 \le (k + 1) 2^m$, the smaller interval lies in the larger one. Else a common point would give $k 2^m < l + 1$ and $l < (k + 1) 2^m$, and for integers these are the two inequalities that failed.

```lean
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.Field.Power
import Mathlib.Data.Int.Lemmas
import Mathlib.Order.Interval.Set.Basic
import Mathlib.Tactic

/-- The dyadic interval `[k 2^(-i), (k + 1) 2^(-i))` of generation `i`. -/
noncomputable def dy (i k : ℤ) : Set ℝ := Set.Ico (k * (2 : ℝ) ^ (-i)) ((k + 1) * (2 : ℝ) ^ (-i))

theorem dy_nested {i j : ℤ} (hij : i ≤ j) (k l : ℤ) :
    dy j l ⊆ dy i k ∨ Disjoint (dy j l) (dy i k) := by
  obtain ⟨m, rfl⟩ := Int.le.dest hij
  have hp : (0 : ℝ) < 2 ^ (-(i + m) : ℤ) := by positivity
  have h2 : (2 : ℝ) ^ (-i) = 2 ^ m * 2 ^ (-(i + m) : ℤ) := by
    rw [← zpow_natCast, ← zpow_add₀ two_ne_zero]; congr 1; ring
  by_cases h : k * 2 ^ m ≤ l ∧ l + 1 ≤ (k + 1) * 2 ^ m
  · left
    have h1 : (k : ℝ) * 2 ^ m ≤ l := by exact_mod_cast h.1
    have h3 : (l : ℝ) + 1 ≤ (k + 1) * 2 ^ m := by exact_mod_cast h.2
    apply Set.Ico_subset_Ico <;> rw [h2, ← mul_assoc] <;> gcongr
  · right
    rw [Set.disjoint_left]
    rintro x ⟨hx1, hx2⟩ ⟨hy1, hy2⟩
    rw [h2, ← mul_assoc] at hy1 hy2
    have h1 : (k : ℝ) * 2 ^ m < l + 1 := lt_of_mul_lt_mul_right (hy1.trans_lt hx2) hp.le
    have h3 : (l : ℝ) < (k + 1) * 2 ^ m := lt_of_mul_lt_mul_right (hx1.trans_lt hy2) hp.le
    exact h ⟨Int.lt_add_one_iff.mp (by exact_mod_cast h1), by exact_mod_cast h3⟩

theorem dy_nested_or_disjoint (i j k l : ℤ) :
    dy i k ⊆ dy j l ∨ dy j l ⊆ dy i k ∨ Disjoint (dy i k) (dy j l) := by
  rcases le_total i j with h | h
  · exact Or.inr ((dy_nested h k l).imp_right fun d => d.symm)
  · exact (dy_nested h l k).imp_right Or.inr
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
