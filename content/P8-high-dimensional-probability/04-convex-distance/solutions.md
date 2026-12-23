---
title: Solutions
---

## Check yourself

::: answer chk:tcd-opening
1. The point with $n$ ones. Its distance to $A$ is $\sqrt{5{,}000} = 70.7$. The distance to $K$ is $\frac{5{,}000}{\sqrt{10{,}000}} = 50$, by @eq:tcd-hull-distance with $k = 5{,}000$.
2. Let $w \in K$, and let $I$ be the set of the $m$ ones of $x$. Each point of $A$ has at most $\frac n2$ ones, so $\sum_{i \in I} (1 - w_i) \ge m - \frac n2 = k$. By the Cauchy-Schwarz inequality $k \le \sqrt m \, \lvert x - w \rvert$. So $\lvert x - w \rvert \ge k/\sqrt m = \lvert x - z \rvert$.
3. $f(X) \ge 20$ means $d_H(X, A) \ge 400$. With $\sqrt{2n\log2} = 117.7$ the bound is $\exp\big( -\frac{282.3^2}{20{,}000} \big) = 0.019$.
:::

::: answer chk:tcd-distance
1. The patterns are $(1, 0)$, then $(1, 1)$, then both $(1, 0)$ and $(0, 1)$. The distances are $1$, $\sqrt2$ and $\frac1{\sqrt2}$.
2. Yes. By @ex:tcd-one-point it is $\sqrt{d_H(x, y)}$. The root of a metric is a metric, because $\sqrt{a + b} \le \sqrt a + \sqrt b$.
3. Each $y \in A$ differs from $x$ in the first coordinate, and one $y$ differs only there. So $d_H(x, A) = 1$, and the distance is at most $1$. The prices $\alpha = (1, 0, \ldots, 0)$ reach $1$.
:::

::: answer chk:tcd-inequality
1. Twice. The mean over $X'$ for a fixed $\omega$ uses the hypothesis for the law $\mathbb{P}'$, which does not depend on $\omega$. The mean over $X_{n+1}$ is then the mean of $I(X_{n+1})$.
2. $B$ is the set of the points with $d_H(x, y) \ge n$. This is one point, so the true product is $4^{-n}$. The bound is $e^{-n/4}$.
3. For $\lambda = 1$ the bound is $1/p(\omega)$, and the mean of this over $\omega$ can be infinite. For $\lambda = 0$ the bound is $e^{1/4}/q$, and the factor $e^{1/4} > 1$ enters again in each step of the induction.
:::

::: answer chk:tcd-convex
1. Yes. The function $-f$ is convex and $1$-Lipschitz, it has the median $-Mf$, and $\lvert -f + Mf \rvert = \lvert f - Mf \rvert$.
2. The function is not convex on $[0, 1]^n$: it is $0$ at two vertices of $A$ and can be positive at the point in the middle. For the convex hull $K$ of $A$ the function $d(x, K)$ is convex and $1$-Lipschitz, so the theorem applies.
3. For $t > 2\sqrt{\log4} = 2.355$.
:::

::: answer chk:tcd-certificate
1. Let $j$ be an index with $x_j = \max_i x_i$. Put $\alpha_j(x) = 1$ and $\alpha_i(x) = 0$ for the others. If $x_j = y_j$, then $f(y) \ge x_j = f(x)$. If not, the sum is $1$, and $f(x) \le 1 \le f(y) + 1$.
2. The sum is then $d_H(x, y)$, and one change lowers $L$ by at most $1$. Here $\sigma^2 = n$, so the window has the order $\sqrt n$, as for bounded differences.
3. In the last inequality of the display. The number $\sqrt{f(x)} - a/\sqrt{f(x)}$ increases with $f(x)$, so it is least for $f(x) = a + t$.
:::

::: answer chk:tcd-tour
1. The tour along the sides has the length $4$, and it is the shortest: each other tour uses both diagonals and has the length $2 + 2\sqrt2$. The sum of the squares is $4$. So here also the constant of @lem:tcd-squares is attained.
2. In the detours. The walk returns the same way, and it can meet a point $x_j$ with $j \in J$ again.
3. In a cube a typical step has the order $N^{-1/3}$, so the sum of the squares has the order $N^{1/3}$ and grows. The sum of the third powers has the order $1$, but the convex distance does not use it.
:::

::: answer chk:tcd-limits
1. By @eq:tcd-boost with $b = 100$ and $\delta = 0.05$, $Mf \ge 100 - 2\sqrt{\log40} = 96.2$.
2. The martingale of bounded differences starts at the mean and ends at $f(X)$. The convex distance compares two sets $\{f \le a\}$ and $\{f \ge a + t\}$, and one of them needs a known probability. The median gives $\frac12$.
3. $n^{1/4} > 2n^{1/6}$ means $n^{1/12} > 2$, so $n > 2^{12} = 4{,}096$.
:::

::: answer chk:tcd-computing
1. Then $0$ is one of the patterns, and it is the shortest vector. Step 2 returns the bounds $0$ and $0$.
2. The least product is $\langle v, e_3 \rangle = 0$, so the bounds are $0$ and $\frac1{\sqrt2} = 0.707$. The true value is $\frac1{\sqrt3} = 0.577$.
3. The lower bound uses $v/\lvert v \rvert$ as the prices, and @eq:tcd-convex-distance allows only prices that are not negative.
:::

## Exercises

::: solution exr:tcd-by-hand
1. The patterns are $(1, 0, 0)$ and $(0, 1, 0)$, so $d_H(x, A) = 1$. The point of the hull nearest to $0$ is $(\frac12, \frac12, 0)$, and $d_T(x, A) = \frac1{\sqrt2} = 0.707$.
2. By @prop:tcd-hull, $\alpha = \frac1{\sqrt2} (1, 1, 0)$. Each point of $A$ costs $\frac1{\sqrt2}$. The third coordinate gets no price, because both points of $A$ agree with $x$ there.
3. Now the patterns are the three unit vectors. The nearest point is $\frac13(1, 1, 1)$, and the distance is $\frac1{\sqrt3} = 0.577$.
:::

::: solution exr:tcd-one-point-set
1. By @ex:tcd-one-point, $d_T(X, A)^2 = d_H(X, y)$ is a sum of $n$ independent bits that are $1$ with the probability $1 - \frac1m$. So the product is
$$ m^{-n} \Big( \frac1m + \Big( 1 - \frac1m \Big) e^{1/4} \Big)^n \le \Big( \frac{e^{1/4}}m \Big)^n < 1 , $$
because $e^{1/4} < 1.29 < 2 \le m$.
2. $d_H(X, y) \ge s$ means $d_T(X, A) \ge \sqrt s$ for $s \ge 0$. The theorem and Markov's inequality give the bound $m^n e^{-s/4}$. For $s \le n$ it is at least $(m e^{-1/4})^n > 1$. So for such a small set $A$ the inequality says nothing about the tail.
:::

::: solution exr:tcd-maximum
1. Yes to both. A maximum of linear functions is convex. If $x_j = \max_i x_i$, then $f(x) - f(y) \le x_j - y_j \le \lvert x - y \rvert$, and the same holds with $x$ and $y$ exchanged.
2. The bound is $4e^{-t^2/4}$. It is below $1$ only for $t > 2.355$. But $f$ has its values in $[0, 1]$, so $\lvert f(X) - Mf \rvert \le 1$. For this function the theorem says nothing.
3. Each $\langle a_j, x \rangle$ is linear, and $\langle a_j, x \rangle - \langle a_j, y \rangle \le \lvert x - y \rvert$. So the maximum is convex and $1$-Lipschitz, as in part 1. The tail $4e^{-t^2/4}$ does not depend on $N$. Only the median depends on $N$. The values of $f$ can be as large as $\sqrt n$, so the bound is useful for large $n$.
:::

::: solution exr:tcd-hamming
1. $d_H(0, A) = 1$. The patterns are the unit vectors $e_1, \ldots, e_n$, and the nearest point of the hull is $\frac1n(1, \ldots, 1)$. So $d_T(0, A) = \frac1{\sqrt n}$. This is the lower bound in @eq:tcd-compare. The upper bound is $1$.
2. If $d_H(x, A) \ge s$, then $d_T(x, A) \ge s/\sqrt n$ by @eq:tcd-compare. So the theorem and Markov's inequality give $e^{-s^2/(4n)}$. In @eq:cms-cube-sets the exponent is near $-\frac{s^2}{2n}$ if $s$ is large against $\sqrt n$. It is better by the factor $2$, but it holds only for fair bits and sets with at least half of the points.
:::

::: solution exr:tcd-hull
1. Let $U = \{u_1, \ldots, u_k\}$. The set of the weights $\lambda$ with $\lambda_j \ge 0$ and $\sum \lambda_j = 1$ is closed and bounded in $\mathbb{R}^k$, so it is compact. Its image $V$ under the continuous map $\lambda \mapsto \sum \lambda_j u_j$ is compact. An average of two points of $V$ is again a point of $V$, so $V$ is convex. The continuous function $\lvert \cdot \rvert$ has a minimum on $V$.
2. Let $v = \sum \lambda_j u_j$. The least number is at most each average, so $\min_{u \in U} \langle \alpha, u \rangle \le \sum \lambda_j \langle \alpha, u_j \rangle = \langle \alpha, v \rangle \le \lvert \alpha \rvert \lvert v \rvert = \lvert v \rvert$. The supremum over $\alpha$ gives $d_T(x, A) \le \lvert v \rvert$ for all $v \in V$.
3. By @thm:lsp-projection the point $v$ of the closed convex set $V$ nearest to $0$ satisfies $\langle 0 - v, u - v \rangle \le 0$ for all $u \in V$. So $\langle v, u \rangle \ge \lvert v \rvert^2$. The coordinates of $v$ are not negative, because those of all patterns are not negative. So $\alpha = v/\lvert v \rvert$ is allowed, and $\min_{u \in U} \langle \alpha, u \rangle \ge \lvert v \rvert$. With part 2 this gives $d_T(x, A) = \lvert v \rvert$, and $\alpha$ attains the supremum. For $v = 0$ part 2 gives $d_T(x, A) \le 0$, and $d_T \ge 0$ always. So both sides are $0$.
:::

::: solution exr:tcd-exponent
1. The derivative in $\lambda$ is $-\log r - \frac12(1 - \lambda)$, and the second derivative is $\frac12 > 0$. The derivative is $0$ for $\lambda = 1 + 2\log r$. This is in $[0, 1]$ exactly for $r \ge e^{-1/2}$. For $r < e^{-1/2}$ the derivative is positive on $[0, 1]$, so $\lambda = 0$ is the best choice.
2. For $\lambda = 0$ the left side of @eq:tcd-exponent is $e^{1/4} < 1.285$. The right side is at least $2 - e^{-1/2} > 1.39$.
3. With $\lambda = 1 - 2y$ the logarithm of the left side is $\lambda y + \frac14 (2y)^2 = y - 2y^2 + y^2 = y - y^2$. So the claim is $y - y^2 \le \log(2 - e^{-y})$, which is $h(y) \ge 0$. Put $w = e^{-y} \in (0, 1]$. Then
$$ h'(y) = \frac w{2 - w} - 1 + 2y , \qquad h''(y) = 2 - \frac{2w}{(2 - w)^2} . $$
So $h(0) = 0$ and $h'(0) = 0$. Since $w \le 1 \le (2 - w)^2$, we have $h'' \ge 0$. So $h' \ge 0$ and $h \ge 0$ for $y \ge 0$.
:::

::: solution exr:tcd-mean
1. A Lipschitz function on $[0, 1]^n$ is bounded, so $Y$ is integrable. By @thm:fub-tonelli $\lvert \mathbb{E}Y - Mf \rvert \le \mathbb{E}\lvert Y - Mf \rvert = \int_0^\infty \mathbb{P}(\lvert Y - Mf \rvert \ge t) \, dt$, and the probability is at most $\min(1, 4e^{-t^2/4})$. Let $a = 2\sqrt{\log4}$, so $4e^{-a^2/4} = 1$. The integral up to $a$ is $a$. For the rest
$$ \int_a^\infty 4e^{-t^2/4} \, dt \le \int_a^\infty \frac ta \, 4e^{-t^2/4} \, dt = \frac2a \cdot 4e^{-a^2/4} = \frac2a . $$
The sum is $a + \frac2a = 2.355 + 0.849 < 3.21$.
2. If $e^{-u/2} \ge \frac12$, then $2e^{-u/2} \ge 1$. If $e^{-u/2} < \frac12$, then $4e^{-u} = 4e^{-u/2}e^{-u/2} < 2e^{-u/2}$. With $u = \frac{t^2}4$ we get $\mathbb{P}(\lvert Y - Mf \rvert \ge t) \le 2e^{-t^2/8}$. Part 1 of @lem:cms-median-mean with $K^2 = 8$ gives the bound $2e^{-t^2/96}$ for the distance from the mean.
:::

::: solution exr:tcd-eigenvalue
1. By the spectral theorem (@thm:spectral-real) $\lambda_1 = \max_{\lvert v \rvert = 1} \langle Rv, v \rangle$. For a fixed $v$ this is a linear function of the entries, so the maximum is convex. For two matrices $\langle Rv, v \rangle \le \langle R'v, v \rangle + \lVert R - R' \rVert$. So $\lvert \lambda_1(R) - \lambda_1(R') \rvert \le \lVert R - R' \rVert$. By @thm:norm-sigma its square is at most $\sum_{i,j} (r_{ij} - r'_{ij})^2 \le 2\sum_{i \le j} (r_{ij} - r'_{ij})^2$, because each entry off the diagonal occurs twice.
2. In the rescaled form of @thm:tcd-convex the interval has the length $\ell = 2K$ and $L = \sqrt2$. So $4\ell^2L^2 = 32K^2$.
3. We have $\lambda_1 + \cdots + \lambda_k = \max \sum_{j=1}^k \langle Rv_j, v_j \rangle$, with the maximum over orthonormal $v_1, \ldots, v_k$. Indeed, let $e_1, \ldots, e_n$ be orthonormal eigenvectors and $q_i = \sum_j \langle v_j, e_i \rangle^2$. The sum is $\sum_i q_i \lambda_i$ with $0 \le q_i \le 1$ and $\sum_i q_i = k$, so it is at most $\lambda_1 + \cdots + \lambda_k$. The choice $v_j = e_j$ gives equality. So the function is convex. The coefficient of $r_{ij}$ in the sum is the entry $p_{ij}$ of the matrix $P = \sum_j v_jv_j^{\mathsf T}$, and $\sum_{i,j} p_{ij}^2 = \operatorname{tr}(P^2) = \operatorname{tr}(P) = k$. So by the Cauchy-Schwarz inequality the function is $\sqrt{2k}$-Lipschitz, and the bound is $4e^{-t^2/(32kK^2)}$. The window grows at most like $\sqrt k$.
:::

::: solution exr:tcd-measurable
1. $U(x^{(k)}, A)$ is one of the finitely many subsets of $\{0, 1\}^n$. One of them occurs for infinitely many $k$. Take these $k$.
2. Choose $y^{(k)} \in A$ with $h(x^{(k)}, y^{(k)}) = u$. Since $A$ is compact, we can pass to a subsequence with $y^{(k)} \to y \in A$. If $u_i = 0$, then $x^{(k)}_i = y^{(k)}_i$ for all $k$, so $x_i = y_i$ and $h(x, y)_i = 0$. If $u_i = 1$, there is nothing to show.
3. By @prop:tcd-hull there is a point $v = \sum_j \lambda_ju_j$ in the hull of $U$ with $\lvert v \rvert = d_T(x^{(k)}, A) \le a$, and it is the same for all $k$. For each $u_j$ take the point $y_j$ of part 2. Then $\sum_j \lambda_j h(x, y_j)$ is in $V(x, A)$. Its coordinates are between $0$ and those of $v$, so $d_T(x, A) \le \lvert v \rvert \le a$. So the set $\{ d_T(\cdot, A) \le a \}$ is closed. For $a < 0$ it is empty, so $d_T(\cdot, A)$ is a Borel function.

For the example let $S = [0, 1]$, $A = \{0\}$ and $x^{(k)} = \frac1k$. Then $d_T(x^{(k)}, A) = 1$ for all $k$, and $d_T(0, A) = 0$.
:::

::: solution exr:tcd-squares
1. For $p = P$ or $p = Q$ there is equality. For another $p$ the angle at $p$ in the triangle with the corners $P$, $p$ and $Q$ is at least $90$ degrees, because $D$ is inside the disc with the diameter from $P$ to $Q$. So $\langle P - p, Q - p \rangle \le 0$, and
$$ \lvert P - Q \rvert^2 = \lvert P - p \rvert^2 + \lvert p - Q \rvert^2 - 2 \langle P - p, Q - p \rangle \ge \lvert P - p \rvert^2 + \lvert p - Q \rvert^2 . $$
2. If $D$ has no points, take the step from $P$ to $Q$. If all points of $D$ are at one place $p$, visit them one after the other and use part 1. In all other cases cut $D$ by the altitude from $R$. The two parts are again right triangles with two equal sides. Their hypotenuses, from $P$ to $R$ and from $R$ to $Q$, have the length $h/\sqrt2$. Give the points on the cut to the first part. After finitely many cuts each triangle has a diameter below the least distance of two different points, so all its points are at one place. So we can use the claim for the two parts. The two paths together go from $P$ to $R$ to $Q$, and the sum of the squares is at most $\frac{h^2}2 + \frac{h^2}2 = h^2$.

   Now leave out the stop at $R$. Let $p$ be the stop before $R$ and $q$ the stop after it. They are in $D$, so $\langle p - R, q - R \rangle \ge 0$, because the angle of $D$ at $R$ is $90$ degrees. So $\lvert p - q \rvert^2 \le \lvert p - R \rvert^2 + \lvert R - q \rvert^2$, and the sum does not grow.
3. Cut the square by the diagonal from $P = (0, 0)$ to $Q = (1, 1)$. Both triangles have the hypotenuse $\sqrt2$. Part 2 gives a path from $P$ to $Q$ through the points of the first triangle and a path from $Q$ to $P$ through the other points. Together they are a closed walk with the sum at most $2 + 2 = 4$. Leave out the stops $P$ and $Q$ as in part 2, because the angles of the square are $90$ degrees. For $N \ge 2$ this is a tour of the points. For $N = 1$ the only step has the length $0$.
:::

::: solution exr:tcd-bins
1. Put the items one after the other into the current bin, and open a new bin when an item does not fit. Let $m$ be the number of the bins. Two bins in a row have a total weight above $1$. There are $\lfloor \frac m2 \rfloor$ such pairs without a common bin, so $w \ge \lfloor \frac m2 \rfloor \ge \frac{m - 1}2$, that is, $m \le 2w + 1$.
2. Take a best packing for $y$. It has a place for each item $i$ with $x_i = y_i$. Pack the other items as in part 1. Their total weight is $w = \sum_i x_i \mathbf{1}_{x_i \ne y_i}$, so they need at most $2w + 1$ new bins.
3. The function $B$ is Borel, because $\{ B \le k \}$ is a finite union of closed sets, one for each way to distribute the items. Let $A = \{ B \le a \}$ be nonempty, $B(x) \ge a + 1 + t$ and $y \in A$. By part 2 we have $2\sum_i x_i \mathbf{1}_{x_i \ne y_i} \ge t$. The vector $2x$ has a length of at most $2b\sqrt n$, and it is not $0$. So $d_T(x, A) \ge \frac t{2b\sqrt n}$, and @cor:tcd-borel gives
$$ \mathbb{P}(B(X) \le a) \, \mathbb{P}(B(X) \ge a + 1 + t) \le e^{-t^2/(16b^2n)} . $$
Take $a = M$ and $a = M - 1 - t$, and add the two tails.
4. A change of one item changes $B$ by at most $1$, and for bounded differences the window has the order $\sqrt n$ for each $b$. The window of part 3 has the order $1 + b\sqrt n$. It is better in its order if $b$ is small, that is, if $b \to 0$ for $n \to \infty$.
:::

::: solution exr:tcd-tour-mean
1. Let $s_1, \ldots, s_N$ be the steps of the tour of @lem:tcd-squares. Then $T(x) \le \sum s_i \le \sqrt N \, \big( \sum s_i^2 \big)^{1/2} \le 2\sqrt N$.
2. Fix $X_i = x$. A disc of radius $r$ around $x$ covers at most the area $\pi r^2 \le 1$ of the square. So each other point is outside of it with at least the probability $1 - \pi r^2$, and the $N - 1$ other points are independent. In a tour each point $X_i$ has one step that leaves it. For $N \ge 2$ this step goes to a point with another index, so its length is at least $D_i$. The sum over $i$ is $T(X) \ge \sum_i D_i$.
3. By @thm:fub-tonelli and part 2, with $\sqrt\pi \, r = \sin\varphi$,
$$ \mathbb{E}D_i \ge \int_0^{1/\sqrt\pi} (1 - \pi r^2)^{N-1} \, dr = \frac1{\sqrt\pi} \int_0^{\pi/2} \cos^{2N-1}\varphi \, d\varphi = \frac{J_{2N-1}}{\sqrt\pi} . $$
The numbers $J_k$ decrease in $k$, so $J_{2N-1}^2 \ge J_{2N-1}J_{2N} = \frac\pi{4N}$. This gives $\mathbb{E}D_i \ge \frac1{2\sqrt N}$, and $\mathbb{E} \, T(X) \ge N \cdot \frac1{2\sqrt N} = \frac12 \sqrt N$.

The hint follows from $J_k = \frac{k-1}k J_{k-2}$ (integration by parts): the product $kJ_{k-1}J_k = (k-1)J_{k-2}J_{k-1}$ does not depend on $k$, and it is $J_0J_1 = \frac\pi2$ for $k = 1$.
:::

::: solution exr:tcd-lower-tail
1. The set $A = \{ f \le Mf - t \}$, from which the distance is measured. In @eq:tcd-two-levels the convexity of $f$ is used only for the convexity of $\{ f \le a \}$. The closed sets come from the continuity, and the distance between the sets from the Lipschitz constant. So the theorem holds if all sets $\{ f \le a \}$ are convex.
2. The function $f \le 0$ is $0$ on $A$, and $\mathbb{P}(A) > \frac12$, so $Mf = 0$. By @sec:tcd-opening, $f(X) \le -n^{1/4}$ holds if $X$ has at least $\frac n2 + \sqrt n$ ones, and this probability tends to $0.023$. In the proof of the lower tail we need that $\{ f \le -n^{1/4} \}$ is convex. If it were, then the proof would give the bound $2e^{-\sqrt n/4}$, which tends to $0$. So for large $n$ this set is not convex, and @lem:tcd-convex-set cannot be used.
3. Now $\{ f \ge a \}$ is convex, and we measure the distance from this set. If $f(x) \le a - t$ and $f(y) \ge a$, then $\lvert x - y \rvert \ge t$. So $\mathbb{P}(f \ge a) \, \mathbb{P}(f \le a - t) \le e^{-t^2/4}$. The level $a = Mf$ gives the lower tail, and $a = Mf + t$ gives the upper tail.
:::

::: solution exr:tcd-banach
1. For $\lVert \varphi \rVert \le 1$ we have $\varphi(v_i)^2 \le \lVert v_i \rVert^2$, so $\sigma^2 \le \sum \lVert v_i \rVert^2$. Let $g(x) = \lVert \sum x_iv_i \rVert$. For given $x$ and $y$ there is a functional $\varphi$ with $\lVert \varphi \rVert \le 1$ and $\varphi\big( \sum (x_i - y_i)v_i \big) = \lVert \sum (x_i - y_i)v_i \rVert$ (@thm:hahn-norming). So
$$ g(x) - g(y) \le \Big\lVert \sum (x_i - y_i)v_i \Big\rVert = \sum (x_i - y_i)\varphi(v_i) \le \sigma \lvert x - y \rvert . $$
   For the other direction let $\lVert \varphi \rVert \le 1$ and $w = (\varphi(v_1), \ldots, \varphi(v_n)) \ne 0$. For a small $c > 0$ the point $x = cw$ is in $[-1, 1]^n$, and $g(x) - g(0) \ge \varphi\big( \sum x_iv_i \big) = c \lvert w \rvert^2 = \lvert w \rvert \lvert x \rvert$. So no Lipschitz constant is below $\lvert w \rvert$, and the supremum of $\lvert w \rvert$ is $\sigma$.

   The function $g$ is convex by the triangle inequality. The rescaled form of @thm:tcd-convex with $\ell = 2$ and $L = \sigma$ gives @cor:tcd-banach.
2. In the mean of $Y^4 = \sum \varepsilon_i\varepsilon_j\varepsilon_k\varepsilon_l \, a_ia_ja_ka_l$ only the terms remain in which each index occurs an even number of times. So $\mathbb{E}Y^4 = \sum_i a_i^4 + 3\sum_{i \ne j} a_i^2a_j^2 \le 3s^4$. Hölder's inequality with the exponents $\frac32$ and $3$ gives
$$ s^2 = \mathbb{E} \, \lvert Y \rvert^{2/3} \lvert Y \rvert^{4/3} \le (\mathbb{E}\lvert Y \rvert)^{2/3} (\mathbb{E}Y^4)^{1/3} \le (\mathbb{E}\lvert Y \rvert)^{2/3} \, 3^{1/3} s^{4/3} . $$
   For $s > 0$ divide by $s^{4/3}$ and take the power $\frac32$. For $s = 0$ the claim is trivial.
3. For $\lVert \varphi \rVert \le 1$ take $a_i = \varphi(v_i)$. Then $\lvert Y \rvert = \big\lvert \varphi\big( \sum \varepsilon_iv_i \big) \big\rvert \le N$, so $s \le \sqrt3 \, \mathbb{E}N$. The supremum over $\varphi$ gives $\sigma \le \sqrt3 \, \mathbb{E}N$. The mean is the best constant in the square mean, so
$$ \mathbb{E}N^2 - (\mathbb{E}N)^2 \le \mathbb{E}(N - M)^2 = \int_0^\infty 2t \, \mathbb{P}(\lvert N - M \rvert \ge t) \, dt \le \int_0^\infty 8t \, e^{-t^2/(16\sigma^2)} \, dt = 64\sigma^2 . $$
   So $\mathbb{E}N^2 \le (1 + 192)(\mathbb{E}N)^2$, and $\sqrt{193} < 14$.
:::

::: solution exr:tcd-constant
1. Let $x$ have $j \ge np + bs_n$ ones, and let $m$ be the largest integer with $m \le np - as_n$. For large $n$ we have $m \ge 0$. By @eq:tcd-levels, $d_T(x, A) = \frac{j-m}{\sqrt j} = \sqrt j - \frac m{\sqrt j}$. This increases in $j$ and decreases in $m$. So it is at least the value for $j = np + bs_n$ and $m = np - as_n$, which is $\frac{(a+b)s_n}{\sqrt{np + bs_n}}$.
2. By @thm:clt $\mathbb{P}(A) \to \Phi(-a)$, and at least $np + bs_n$ ones have a probability that tends to $\Phi(-b)$. Moreover $\frac{s_n^2}{np + bs_n} \to 1 - p$. The mean is at least the part of it from the points of part 1. In the limit this part is at least $\Phi(-b) \, e^{\kappa(1-p)(a+b)^2}$.
3. For $a \ge 0$ we have $\Phi(-a) \ge \int_a^{a+1} \frac1{\sqrt{2\pi}} e^{-u^2/2} \, du \ge \frac1{\sqrt{2\pi}} e^{-(a+1)^2/2}$, and the same for $b$. So the logarithm of the lower bound of part 2 is at least
$$ \kappa'(a + b)^2 - \frac{a^2 + b^2}2 - (a + b) - 1 - \log(2\pi) . $$
With $b = \frac{2\kappa'a}{1 - 2\kappa'}$ we have $a + b = \frac a{1 - 2\kappa'}$. The part with the squares is
$$ a^2 \Big( \frac{\kappa' - 2\kappa'^2}{(1 - 2\kappa')^2} - \frac12 \Big) = a^2 \Big( \frac{\kappa'}{1 - 2\kappa'} - \frac12 \Big) = \frac{(4\kappa' - 1) \, a^2}{2(1 - 2\kappa')} . $$
It is positive for $\frac14 < \kappa' < \frac12$ and grows like $a^2$, so the lower bound tends to infinity for $a \to \infty$. Fix a large $a$ and then a large $n$. For them $\mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} > 1$. So no constant above $\frac14$ holds for all products.
:::

::: solution exr:tcd-passage
1. The straight path has $n$ edges, so $T_n \le n$. A path with more than $n/\delta$ edges has a time above $n$. So only paths with at most $n/\delta$ edges matter. These are finitely many paths, and the least time is attained by one of them. All their edges are in a finite box.
2. Take $S$ as the product of the intervals $[\delta, 1]$ over the edges of this box. The function $T_n$ is continuous there, as a minimum of finitely many sums. Let $x, y \in S$. The time of the path $\pi(x)$ for the values $y$ is at most $T_n(x) + \sum_{e \in \pi(x)} \mathbf{1}_{x_e \ne y_e}$, because a time is at most $1$. So $T_n(y) \le T_n(x) + \sum_e \alpha_e(x) \mathbf{1}_{x_e \ne y_e}$, and this is @eq:tcd-weights for $f = -T_n$. Here $\lvert \alpha(x) \rvert^2$ is the number of the edges of $\pi(x)$, so $\sigma^2 = \frac n\delta$. Now use @thm:tcd-weights and add the tails.
3. Let $G$ be the event that a path with the least time has at most $Cn$ edges, and choose such a path $\pi(x)$ for $x \in G$. As in part 2, if $x \in G$ and $T_n(y) - T_n(x) \ge t$ for all $y$ in a set $A$, then $d_T(x, A) \ge \frac t{\sqrt{Cn}}$. First let $A = \{ T_n \ge M \}$ and $B = \{ T_n \le M - t \} \cap G$. Then @cor:tcd-borel gives $\mathbb{P}(B) \le 2e^{-t^2/(4Cn)}$. The rest of $\{ T_n \le M - t \}$ has at most the probability $\eta$. Now let $A = \{ T_n \ge M + t \}$ and $B = \{ T_n \le M \} \cap G$. Here $\mathbb{P}(B) \ge \frac12 - \frac14 = \frac14$, so $\mathbb{P}(A) \le 4e^{-t^2/(4Cn)}$. If $A$ is empty, the bound is trivial.

Harry Kesten proved that the hypothesis of part 3 holds for many laws, also for laws with small times, and he bounded the fluctuations of $T_n$ by a martingale [@kesten1993].
:::

::: solution exr:tcd-random-set
1. Use `Distance` and `Hamming` for all points of `Cube(10)`. For the sets of `TestRandomSets` the results are

| Points in $A$ | $\mathbb{P}(A)$ | product | largest $d_T$ | largest $d_H$ | product for $\frac1{10}$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $0.010$ | $0.014$ | $1.66$ | $5$ | $0.051$ |
| $50$ | $0.049$ | $0.057$ | $1.16$ | $3$ | $0.003$ |
| $100$ | $0.098$ | $0.108$ | $0.95$ | $3$ | $0.384$ |
| $300$ | $0.293$ | $0.305$ | $0.69$ | $2$ | $0.141$ |

2. The products are in the third and in the last column. For bits with the probability $\frac1{10}$ the point $0$ has the probability $0.349$. Only the set with $100$ points contains it.
3. All products are below $1$, as the theorem says. For the uniform law the product is near $\mathbb{P}(A)$ if $A$ is not small, because then each point is near the random set and the mean of $e^{d_T^2/4}$ is near $1$. So none of these sets is nearly sharp. The product is $1$ for $A = S$. By @exr:tcd-constant the constant $\frac14$ is needed only in large products, for sets such as the levels of the cube.
:::

::: solution exr:tcd-lean-patterns
The square of a bit is the bit, so the sum counts the coordinates in which $x$ and $y$ differ. The second statement is the Cauchy-Schwarz inequality.

```lean
theorem pattern_sq {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) :
    ∑ i, (if x i ≠ y i then (1 : ℝ) else 0) ^ 2 = hammingDist x y := by
  simp [hammingDist, Finset.card_filter, ite_pow]

example {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) (α : Fin n → ℝ)
    (h : ∑ i, α i ^ 2 = 1) :
    (∑ i, α i * if x i ≠ y i then (1 : ℝ) else 0) ^ 2 ≤ hammingDist x y := by
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ α
    (fun i => if x i ≠ y i then (1 : ℝ) else 0)
  rw [h, one_mul, pattern_sq] at hc
  exact hc
```
:::
