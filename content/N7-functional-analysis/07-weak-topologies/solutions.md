---
title: Solutions
---

## Check yourself

::: answer chk:wtop-examples
1. $\langle e_n, y \rangle = y_n = (-\frac12)^{n-1}$, which tends to $0$.
2. $\int_0^{2\pi} \sin(n x) \, dx = 0$ and $\int_0^{2\pi} \sin(n x)^2 \, dx = \pi$. So $\lVert \sin(n x) \rVert_2 = \sqrt{\pi}$ for each $n$, and the sequence does not tend to $0$ in norm.
3. The limit is $\sum_k (-1)^{k+1}/k = \log 2$.
:::

::: answer chk:wtop-weak
1. For $f \in X^*$, $f(x_n + t y_n) = f(x_n) + t f(y_n) \to f(x) + t f(y) = f(x + t y)$.
2. The vector $100 \, e_3$ has $f_1 = f_2 = 0$ on it, so it lies in $U(0; f_1, f_2; \varepsilon)$ for each $\varepsilon > 0$.
3. No. Its norms $\sqrt{n}$ are not bounded, so @prop:wtop-bounded excludes a weak limit.
:::

::: answer chk:wtop-mazur
1. The half-space is convex and closed in norm, so it is weakly closed. The unit sphere is not weakly closed: its weak closure is the ball, by @prop:wtop-sphere-dense.
2. Yes, since the averages $\frac1n (e_1 + \dots + e_n)$ have the norm $1/\sqrt{n}$. No, since each convex combination of finitely many $e_n$ has the sum of its coordinates equal to $1$.
3. $x_n \rightharpoonup e_1 = x$. Then $\lVert x_n \rVert = \sqrt2$ for $n \ge 2$, so the limit of the norms is $\sqrt2$, and $\lVert x \rVert = 1 < \sqrt2$.
:::

::: answer chk:wtop-weak-star
1. No. The point $x \in c_0$ with $x_n = 1/\sqrt{n}$ gives $f_n(x) = \sqrt{n}$, which does not converge. The sequence is not bounded, since $\lVert f_n \rVert_1 = n$.
2. $\int u \, d\nu_n = n \int_0^{1/n} u$ lies between the smallest and the largest value of $u$ on $[0, \frac1n]$, so it tends to $u(0)$. The weak-star limit is $\delta_0$.
3. The polar is the square $\{ (a, b) : |a| \le 1, |b| \le 1 \}$.
:::

::: answer chk:wtop-alaoglu
1. Each $f \in X^*$ is $f(x) = a x$, with $\lVert f \rVert = |a|$, so $\overline{B}_{X^*}$ is $[-1, 1]$. The set $P$ is the rectangle $[-1, 1] \times [-2, 2]$, and the ball is the segment of the points $(a, 2a)$ with $|a| \le 1$, a diagonal of the rectangle.
2. Yes, by @thm:wtop-alaoglu. It is not compact in norm, since $\lVert e_n - e_m \rVert_1 = 2$ for $n \ne m$ (@cor:nsp-compact-ball).
3. $T$ fixes $0$ and $1$. So $\delta_0$ and $\delta_1$ are invariant probability measures.
:::

::: answer chk:wtop-reflexive
1. Then $J$ is onto $X^{**}$, since both spaces have the same dimension, and $J(\overline{B}_X) = \overline{B}_{X^{**}}$. The theorem says nothing new.
2. No. A weak limit of a subsequence would be $0$, since each coordinate tends to $0$, and by Schur's theorem the subsequence would tend to $0$ in norm. But $\lVert e_n \rVert_1 = 1$. The ball is not weakly compact, by @thm:wtop-reflexive-ball or by @thm:refl-not-reflexive.
3. $\varphi(x) = \lVert x - e_1 \rVert^2 - 1$. Its minimum is $-1$, at the point $e_1$.
:::

::: answer chk:wtop-krein-milman
1. The triangle has its three vertices as extreme points, and the square its four corners.
2. No. Each point of the open disc is the midpoint of a short segment in the disc, so the disc has no extreme points. The disc is not closed, so it is not compact.
3. The ball is the square with the corners $\pm (1, 0)$ and $\pm (0, 1)$, turned by $45$ degrees. Its corners are $\pm \delta_1$ and $\pm \delta_2$, as @prop:wtop-extreme-ck says.
:::

## Exercises

::: solution exr:wtop-unit-vectors
1. By @thm:bop-dual-ellp each $f \in (\ell^p)^*$ is $f(x) = \sum_k b_k x_k$ with $b \in \ell^q$. So $f(e_n) = b_n \to 0$, since $\sum_k |b_k|^q < \infty$.
2. Each $f \in c_0^*$ is $f(x) = \sum_k a_k x_k$ with $a \in \ell^1$, so $f(e_n) = a_n \to 0$.
3. The functional of $b$ gives $b(e_n) = (-1)^{n+1}$, which does not converge. So $(e_n)$ has no weak limit in $\ell^1$.
:::

::: solution exr:wtop-operators
1. $T x \in U(T x_0; g_1, \dots, g_n; \varepsilon)$ exactly when $|g_i(T x) - g_i(T x_0)| < \varepsilon$ for each $i$. So the preimage is $U(x_0; g_1 \circ T, \dots, g_n \circ T; \varepsilon)$, and $g_i \circ T \in X^*$. The preimages of the basic sets are weakly open, so $T$ is continuous.
2. For $g \in Y^*$, $g(T x_n) = (g \circ T)(x_n) \to (g \circ T)(x) = g(T x)$.
3. $\lVert T^n x \rVert^2 = \sum_{k > n} x_k^2 \to 0$, so $T^n x \to 0$ in norm and weakly. But $T^n e_{n+1} = e_1$ for each $n$, so its limit is $e_1$.
:::

::: solution exr:wtop-dirac-sequence
1. $|u(1/n) - u(0)| \le L/n$. For $u(x) = \sqrt{x}$ the difference is $1/\sqrt{n}$, which is not bounded by a constant times $1/n$. So the speed of $\delta_{1/n}(u) \to \delta_0(u)$ depends on $u$.
2. $\eta_n(u) = \big( u(1/n) - u(0) \big) / (1/n) \to u'(0)$ by the definition of the derivative. For $u(x) = \sqrt{x}$, $\eta_n(u) = \sqrt{n}$, which does not converge. So $(\eta_n)$ has no weak-star limit.
3. Let $N = \{ \frac1n, \frac2n, \dots, 1 \}$. Then $\mu_n$ lives on $N$, and $\lambda(N) = 0$. By @def:radn-total-variation with the partition $\{ N, [0, 1] \setminus N \}$,
$$ |\mu_n - \lambda|([0, 1]) \ge |\mu_n(N) - \lambda(N)| + |\mu_n([0, 1] \setminus N) - \lambda([0, 1] \setminus N)| = 1 + 1 = 2 . $$
The triangle inequality gives $\lVert \mu_n - \lambda \rVert \le 2$. Weak-star convergence holds by @prop:rmk-riemann-sums.
:::

::: solution exr:wtop-plane-balls
The ball of $\lVert \cdot \rVert_1$ is a square with the corners $\pm e_1$, $\pm e_2$. The ball of $\lVert \cdot \rVert_\infty$ is the square with the corners $(\pm 1, \pm 1)$. In both cases the extreme points are the four corners: an inner point or a point inside an edge is the midpoint of a short segment in the square. The ball of $\lVert \cdot \rVert_2$ is the disc, and each point of the circle is extreme. If $u = \frac12 (y + z)$ with $\lVert y \rVert, \lVert z \rVert \le 1$ and $\lVert u \rVert = 1$, the parallelogram law gives $\lVert y - z \rVert^2 = 2 \lVert y \rVert^2 + 2 \lVert z \rVert^2 - 4 \lVert u \rVert^2 \le 0$, so $y = z$. Each square is the convex hull of its corners, and each point of the disc lies on a chord between two points of the circle.
:::

::: solution exr:wtop-norms
1. Let $y \in \ell^2$. Then $\langle x_n, y \rangle = y_1 + t_n y_n$. If $(t_n)$ is bounded, $t_n y_n \to 0$ and $x_n \rightharpoonup e_1$. If $x_n \rightharpoonup e_1$, the norms $\lVert x_n \rVert = \sqrt{1 + t_n^2}$ are bounded by @prop:wtop-bounded. So $x_n \rightharpoonup e_1$ exactly when $(t_n)$ is bounded. Both $\lVert x_n \rVert \to 1$ and $\lVert x_n - e_1 \rVert = |t_n| \to 0$ hold exactly when $t_n \to 0$, as @eq:wtop-hilbert-norms predicts.
2. Let $f \in c_0^*$ be given by $a \in \ell^1$. Then $f(x_n) = a_1 + a_n \to a_1 = f(e_1)$, so $x_n \rightharpoonup e_1$. For $n \ge 2$, $\lVert x_n \rVert_\infty = 1$. But $\lVert x_n - e_1 \rVert_\infty = \lVert e_n \rVert_\infty = 1$.
:::

::: solution exr:wtop-ball-c
1. Let $\lVert x \rVert_\infty \le 1$. If $|x_N| < 1$ for some $N$, let $\varepsilon = 1 - |x_N|$. Then $x \pm \varepsilon e_N$ lie in $\overline{B}_c$ and have the midpoint $x$, so $x$ is not extreme. If $|x_k| = 1$ for each $k$, then $|x_k - x_m|$ is $0$ or $2$, and $x$ is a Cauchy sequence, so $x_k = x_m$ for all large $k$ and $m$. Conversely let $x_k \in \{ -1, 1 \}$ for each $k$, and let $x = \frac12 (y + z)$ in the ball. Then $|y_k|, |z_k| \le 1$ and $\frac12 (y_k + z_k) = x_k = \pm 1$ give $y_k = z_k = x_k$. So $x$ is extreme.
2. The same argument shows that the extreme points of $\overline{B}_{\ell^\infty}$ are all the sequences with $x_k \in \{ -1, 1 \}$ for each $k$.
3. An isometric isomorphism maps the ball onto the ball, and the extreme points onto the extreme points. The ball of $c$ has extreme points, such as $(1, 1, \ldots)$, and the ball of $c_0$ has none (@prop:wtop-c0-not-dual).
:::

::: solution exr:wtop-not-norm
1. Integration by parts gives
$$ \nu_n(u) = \frac{u(0) - u(1)}{2 \pi n} + \frac{1}{2 \pi n} \int_0^1 u'(x) \cos(2 \pi n x) \, dx , $$
so $|\nu_n(u)| \le (2 \lVert u \rVert_\infty + \lVert u' \rVert_\infty) / (2 \pi n) \to 0$.
2. By @prop:radn-density-parts, $|\nu_n|$ has the density $|\sin(2 \pi n x)|$. The substitution $y = n x$ and the period $1$ give $\int_0^1 |\sin(2 \pi n x)| \, dx = \int_0^1 |\sin(2 \pi y)| \, dy = 2 \int_0^{1/2} \sin(2 \pi y) \, dy = \frac{2}{\pi}$.
3. Let $u \in C[0, 1]$ and $\varepsilon > 0$. By @thm:sw-weierstrass there is a polynomial $p$ with $\lVert u - p \rVert_\infty < \varepsilon$. Then $|\nu_n(u)| \le \lVert \nu_n \rVert \, \varepsilon + |\nu_n(p)| < \varepsilon + |\nu_n(p)|$, and $\nu_n(p) \to 0$ by part 1. So $\nu_n \to 0$ weak-star. A limit in norm would also be a weak-star limit, so it would be $0$. But $\lVert \nu_n \rVert = 2/\pi$.
:::

::: solution exr:wtop-sphere-l2
1. $\lVert x + t e_n \rVert^2 = \lVert x \rVert^2 + 2 t x_n + t^2$, so $t_n = -x_n + \sqrt{x_n^2 + 1 - \lVert x \rVert^2}$ is a positive root. Since $x_n \to 0$, $t_n \to \sqrt{1 - \lVert x \rVert^2}$, and $(t_n)$ is bounded. For $y \in \ell^2$, $\langle t_n e_n, y \rangle = t_n y_n \to 0$. So $x + t_n e_n \rightharpoonup x$.
2. By Schur's theorem, $x_n \to x$ in norm, so $\lVert x \rVert = \lim_n \lVert x_n \rVert = 1$.
3. In $\ell^1$ the weak limits of sequences in $S$ lie in $S$, but the weak closure of $S$ is the whole ball. So the weak closure of a set can be larger than the set of the weak limits of its sequences. Nets are needed to describe it.
:::

::: solution exr:wtop-direct-nearest
1. $\lVert (1, t) \rVert_\infty = \max(1, |t|) \ge 1$, with equality exactly when $|t| \le 1$. So each point $(1, t)$ with $|t| \le 1$ is nearest to $0$.
2. Let $f(x) = \sum_k 2^{-k} x_k$, a bounded functional on $c_0$. Then $A = \{ f = 1 \}$ is closed and convex. If $x \in A$, then $1 = f(x) \le \sum_k 2^{-k} |x_k| \le \lVert x \rVert_\infty$. Equality needs $x_k = 1$ for each $k$, which is not a point of $c_0$. So no point of $A$ has norm $1$. The points $x = (1 - 2^{-N})^{-1} (e_1 + \dots + e_N)$ lie in $A$, and their norms tend to $1$. So the distance is $1$.
3. Let $g(x) = \sum_k (1 - 2^{-k}) x_k$ on $\ell^1$. If $g(x) = 1$, then $1 \le \sum_k (1 - 2^{-k}) |x_k| < \lVert x \rVert_1$, since $x \ne 0$. The points $e_k / (1 - 2^{-k})$ lie in $A$, with norms tending to $1$. So the distance is $1$ and is not attained. Neither $c_0$ nor $\ell^1$ is reflexive, and @prop:wtop-direct-method does not apply.
:::

::: solution exr:wtop-mazur
1. Let $C_n = \overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$. It is convex and closed in norm, so it is weakly closed by part 1. If $x \notin C_n$, the complement of $C_n$ is a weak neighbourhood of $x$, so it contains $x_m$ for all large $m$, which is false. So $x \in C_n$, and there is a $y_n \in \operatorname{conv} \{ x_n, x_{n+1}, \ldots \}$ with $\lVert y_n - x \rVert < \frac1n$.
2. Let $|u_n| \le M$. By @thm:rmk-dual each $f \in C[0, 1]^*$ is $f(u) = \int u \, d\nu$ for a signed Radon measure $\nu = \nu^+ - \nu^-$. The constant $M$ is integrable for the finite measures $\nu^\pm$, so dominated convergence gives $\int u_n \, d\nu^\pm \to 0$. So $f(u_n) \to 0$.
3. The tents $u_n$ are $0$ outside $[\frac{1}{n+1}, \frac1n]$, and these intervals meet only at their ends, where the tents are $0$. So $y_n = \frac1n (u_n + u_{n+1} + \dots + u_{2n-1})$ has $\lVert y_n \rVert_\infty = \frac1n \to 0$. By part 2, $u_n \rightharpoonup 0$, and $y_n$ is a convex combination of $u_n, u_{n+1}, \ldots$.
:::

::: solution exr:wtop-polar-compact
1. Let $f \in U^\circ$. If $\lVert x \rVert < r$, then $x \in U$ and $|f(x)| \le 1$. So $\lVert f \rVert \le 1/r$. As in Section 7.4, $U^\circ$ is weak-star closed. It is a weak-star closed subset of $\frac1r \overline{B}_{X^*}$, which is weak-star compact by @thm:wtop-alaoglu, so it is weak-star compact.
2. For each $x$, the map $f \mapsto f(x)$ is weak-star continuous on the compact set $C$, so $\sup_{f \in C} |f(x)| < \infty$. By @thm:baire-uniform-boundedness, $\sup_{f \in C} \lVert f \rVert < \infty$.
3. Let $M$ be the span of $F$. It has finite dimension, so it is closed (@cor:nsp-finite-dim), and $M \ne X$. Take $x \notin M$. By @cor:hahn-closed-convex there is an $f \in X^*$ with $\sup_M f < f(x)$. Since $M$ is a subspace, $f = 0$ on $M$. So $t f \in F^\circ$ for each $t \in \mathbb{R}$. The weak-star continuous map $g \mapsto g(x)$ takes the values $t f(x)$ on $F^\circ$, and they are not bounded. So $F^\circ$ is not weak-star compact.
4. $X^*$ is a Banach space (@prop:bop-dual-complete). By @thm:wtop-reflexive-ball applied to $X^*$, its ball is weakly compact exactly when $X^*$ is reflexive. By @thm:refl-dual-reflexive, this holds exactly when $X$ is reflexive.
:::

::: solution exr:wtop-sequential
1. Each term of the series is at most $2^{-k} \cdot 2$, so $d$ is finite. It is symmetric and satisfies the triangle inequality, term by term. If $d(f, g) = 0$, then $f = g$ on the dense set of the $x_k$ in $\overline{B}_X$, so $f = g$ on $\overline{B}_X$ by continuity, and on $X$ by linearity.
2. Fix $g$. Each finite sum $\sum_{k \le N} 2^{-k} |f(x_k) - g(x_k)|$ is weak-star continuous in $f$, and the rest of the series is at most $2^{1-N}$. So $f \mapsto d(f, g)$ is a uniform limit of weak-star continuous functions, and it is weak-star continuous. So each ball of $d$ is weak-star open, and the identity map is continuous. Its domain is compact by @thm:wtop-alaoglu, and its range is a metric space, which is Hausdorff. By @thm:tcpt-homeomorphism it is a homeomorphism.
3. A bounded sequence lies in some $r \overline{B}_{X^*}$, which is the image of $\overline{B}_{X^*}$ under the weak-star homeomorphism $f \mapsto r f$. So it lies in a compact metric space, and @prop:cpt-rm-sequential gives a convergent subsequence.
:::

::: solution exr:wtop-minkowski
1. The case $n = 1$ is a segment, the hull of its two ends. Let $n \ge 2$ and $p \in A$. If $p$ is on the boundary of $A$, take $q_j \notin A$ with $q_j \to p$. By @thm:hahn-separation-strict there are linear $\ell_j$ of norm $1$ with $\ell_j(q_j) > \max_A \ell_j$. A subsequence of $(\ell_j)$ tends to some $\ell$ of norm $1$, and $\ell(p) \ge \max_A \ell$. The face $A_\ell$ is compact and convex and lies in the hyperplane $\{ \ell = \ell(p) \}$, which is a copy of $\mathbb{R}^{n-1}$. By induction $p \in \operatorname{conv}(\operatorname{ext} A_\ell)$, and $\operatorname{ext} A_\ell \subseteq \operatorname{ext} A$, as in step 3 of the proof of @thm:wtop-krein-milman. If $p$ is an inner point, a line through $p$ meets $A$ in a segment whose two ends $a$, $b$ are boundary points, and $p \in \operatorname{conv} \{ a, b \}$. Each of $a$ and $b$ is a convex combination of extreme points.
2. The points $(0, 0, \pm 1)$ and the points of the circle other than $0$ are extreme. For a point $c$ of the circle, the functional $\ell(x, y, z) = (c_1 - 1) x + c_2 y$ has its maximum on $A$ only at $c$, when $c \ne 0$. But $0$ is the midpoint of $(0, 0, 1)$ and $(0, 0, -1)$, so it is not extreme, and it is a limit of points of the circle.
:::

::: solution exr:wtop-not-metrizable
1. Let $T x = (f_1(x), \dots, f_n(x))$. The kernel of $T$ lies in the kernel of $f$, so $f = g \circ T$ for a linear $g$ on $T(X) \subseteq \mathbb{R}^n$. Extend $g$ linearly to $\mathbb{R}^n$, so $g(y) = \sum_i c_i y_i$, and $f = \sum_i c_i f_i$.
2. Let $f \in X^*$. The set $\{ |f| < 1 \}$ is a weak neighbourhood of $0$, so it contains a ball of radius $\frac1m$ about $0$, and the basic set $U_m = U(0; f_{m, 1}, \dots, f_{m, k_m}; \varepsilon_m)$ in it. If $f_{m, i}(x) = 0$ for each $i$, then $t x \in U_m$ for each $t \in \mathbb{R}$, so $|t f(x)| < 1$ for each $t$, and $f(x) = 0$. By part 1, $f$ is a linear combination of the $f_{m, i}$.
3. So $X^*$ is the union of the spans $F_m$ of $f_{m, 1}, \dots, f_{m, k_m}$. Each $F_m$ is closed (@cor:nsp-finite-dim), and $X^*$ is complete (@prop:bop-dual-complete). By @thm:baire-category some $F_m$ contains a ball, and a subspace that contains a ball is the whole space. So $X^*$ has finite dimension $d$. If $g_1, \dots, g_d$ is a basis, the map $x \mapsto (g_1(x), \dots, g_d(x))$ is one to one by @cor:hahn-separates-points, so $X$ has dimension at most $d$. This contradicts the hypothesis.
:::

::: solution exr:wtop-alaoglu-1940
1. By @prop:fil-image-ultrafilter, the image of $\mathcal{U}$ is an ultrafilter on the compact interval $I_x = [-\lVert x \rVert, \lVert x \rVert]$. By @thm:fil-compact-ultrafilters it converges, and its limit is unique since $I_x$ is Hausdorff.
2. Each of the sets $\{ g : |g(z) - f(z)| < \varepsilon \}$ for $z = x, y, x + y$ is in $\mathcal{U}$, by part 1. Their intersection is in $\mathcal{U}$, so it contains some $g$. Since $g$ is linear, $|f(x + y) - f(x) - f(y)| < 3 \varepsilon$. So $f$ is additive, and in the same way $f(t x) = t f(x)$. Also $|f(x)| \le \lVert x \rVert$, since $f(x) \in I_x$.
3. A basic set $V(f; x_1, \dots, x_n; \varepsilon)$ is the intersection of $n$ sets of $\mathcal{U}$, so it is in $\mathcal{U}$. So $\mathcal{U}$ converges to $f$. Each ultrafilter on $\overline{B}_{X^*}$ converges, and $\overline{B}_{X^*}$ is compact by @thm:fil-compact-ultrafilters. The proof uses ultrafilters in place of Tychonoff's theorem. Both rest on the axiom of choice.
:::

::: solution exr:wtop-de-branges-1959
1. As in the proof of @thm:wtop-de-branges, $|\mu|(K) = 1$, and for each $h \in \mathcal{A}$ with $\lVert h \rVert_\infty \le 1$ the measure $|\mu|$ is $0$ on $\{ h \ne c_h \}$. The set $F$ of that proof has $|\mu|(K \setminus F) = 0$, and each $h \in \mathcal{A}$ is constant on $F$, since a multiple of $h$ has norm at most $1$. So no $h \in \mathcal{A}$ separates two points of $F$, and $u$ is constant on $F$, with a value $c$. Then $\int u \, d\mu = c \, \mu(F) = c \int 1 \, d\mu = 0$, since $1 \in \mathcal{A}$.
2. The map $\nu \mapsto \int u \, d\nu$ is linear and weak-star continuous on $C(K)^*$. It is $0$ on $\operatorname{ext} S$ by part 1, so it is $0$ on $\operatorname{conv}(\operatorname{ext} S)$ and on its weak-star closure, which is $S$ by @thm:wtop-krein-milman.
3. If $u \notin \overline{\mathcal{A}}$, the proof of @thm:wtop-de-branges gives a point $\nu \in S$ with $\int u \, d\nu \ne 0$, against part 2. So $\overline{\mathcal{A}}$ is the set of all $u \in C(K)$ that are constant on each set $\{ s : h(s) = h(t) \text{ for each } h \in \mathcal{A} \}$. A uniform limit of such functions is again such a function, so this set is exactly the closure. If $\mathcal{A}$ separates points, these sets are single points, and $\overline{\mathcal{A}} = C(K)$.
:::

::: solution exr:wtop-empirical-compute
1. The program gives these values, with the bounds of @eq:wtop-geometric in brackets.

| $n$ | $c_1$ | $c_2$ | $c_3$ | $c_4$ | $c_5$ |
| --- | --- | --- | --- | --- | --- |
| $10^2$ | $0.01006$ $(0.01037)$ | $0.00923$ $(0.01948)$ | $0.01066$ $(0.01448)$ | $0.00944$ $(0.01135)$ | $0.01477$ $(0.04516)$ |
| $10^3$ | $0.00052$ $(0.00104)$ | $0.00058$ $(0.00195)$ | $0.00041$ $(0.00145)$ | $0.00041$ $(0.00114)$ | $0.00095$ $(0.00452)$ |
| $10^4$ | $0.00003$ $(0.00010)$ | $-0.00003$ $(0.00019)$ | $0.00012$ $(0.00014)$ | $0.00011$ $(0.00011)$ | $-0.00013$ $(0.00045)$ |

Each value is within its bound, and the bounds fall like $1/n$.
2. Glue the ends of $[0, 1]$ to a circle. By @prop:wtop-sequential, each subsequence of the empirical measures has a further subsequence that tends weak-star to a probability measure $\mu$. Its integrals of $\cos(2 \pi k x)$ and $\sin(2 \pi k x)$ are $0$ for $k \ge 1$, as for Lebesgue measure $\lambda$. The trigonometric polynomials form an algebra that contains the constants and separates the points of the circle, so they are dense in the continuous functions on the circle by @thm:sw-stone-weierstrass. So $\mu = \lambda$. Each subsequence has a further subsequence that tends to $\lambda$, so the whole sequence tends to $\lambda$ in the metric of @prop:wtop-sequential.
3. The orbit is $0, \frac25, \frac45, \frac15, \frac35$, with the period $5$. The program gives $c_1 = c_2 = c_3 = c_4 = 0.00000$ and $c_5 = 1.00000$. The empirical measures tend to $\frac15 (\delta_0 + \delta_{1/5} + \delta_{2/5} + \delta_{3/5} + \delta_{4/5})$.
:::

::: solution exr:wtop-lean
```lean
import Mathlib.Analysis.Normed.Module.WeakDual

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example : IsCompact (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : StrongDual ℝ E) 1) :=
  WeakDual.isCompact_closedBall (𝕜 := ℝ) 0 1
```

`WeakDual ℝ E` is the dual with the weak-star topology, and `WeakDual.toStrongDual` is the identity map to the dual with the norm. So the set is the closed unit ball of the dual, seen in the weak-star topology. Mathlib proves the theorem by Tychonoff's theorem, as in Section 7.5.
:::
