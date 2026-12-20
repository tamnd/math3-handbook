---
title: Solutions
---

## Check yourself

::: answer chk:bsp-examples
1. $\lVert x \rVert_1 = \sum_{k \ge 1} 2^{-k} = 1$, $\lVert x \rVert_2 = \big( \sum_{k \ge 1} 4^{-k} \big)^{1/2} = 1/\sqrt3$ and $\lVert x \rVert_\infty = \frac12$.
2. $x_k = 1/k$: $\sum k^{-2}$ converges and $\sum k^{-1}$ diverges.
3. $\lVert f \rVert_\infty = f(0) = 1$, and $\lVert f \rVert_1$ is the area of a triangle with base $1/n$ and height $1$, so it is $1/(2n)$. As $n \to \infty$, $f \to 0$ in $\lVert \cdot \rVert_1$ but not in $\lVert \cdot \rVert_\infty$. The two norms give different limits.
:::

::: answer chk:bsp-complete
1. $\lVert u_k \rVert_\infty = 1/k!$ and $\sum 1/k! = e$, so the series converges absolutely. The tail bound of @thm:nsp-absolute-series gives $\lVert e^x - s_n \rVert_\infty \le \sum_{k > n} 1/k! \le 2/(n + 1)!$, since each term is at most half the term before.
2. No. The sequences $(1, \frac12, \dots, \frac1N, 0, \ldots)$ form a Cauchy sequence for $\lVert \cdot \rVert_2$, since $\sum_{k > n} 1/k^2 < 1/n$. Their limit $(1/k)$ in $\ell^2$ is not in $c_{00}$, and it is not in $\ell^1$ either. The completion is $\ell^2$, since $c_{00}$ is dense in the Banach space $\ell^2$: for $x \in \ell^2$ the tails $\sum_{k > n} |x_k|^2$ tend to $0$.
3. For a fixed $K$ the sum over $k \le K$ is finite, so it passes to the limit $L \to \infty$ term by term, with the limits $y_k - s^N_k$. The bound then holds for each $K$, and $K \to \infty$ is an increasing limit. In the other order we would need the convergence in $\ell^p$ that we want to prove.
:::

::: answer chk:bsp-finite-dim
1. $a = 1$ and $b = \sqrt n$. The bound $\lVert x \rVert_2 \le \lVert x \rVert_1$ is an equality for $x = e_1$. The Cauchy-Schwarz inequality gives $\lVert x \rVert_1 \le \sqrt n \, \lVert x \rVert_2$, with equality for $x = (1, \dots, 1)$.
2. $\lVert (1, 1) - t (2, 1) \rVert_1 = |1 - 2t| + |1 - t|$. This is linear between the corners $t = \frac12$ and $t = 1$, with the values $\frac12$ and $1$. So the distance is $\frac12$, at the point $(1, \frac12)$.
3. The proof writes $c_{00}$ as the union of the spans of $e_1, \dots, e_n$. In $\ell^2$ these spans do not cover the space: $(1/k)$ lies in none of them. So the unit vectors are not a Hamel basis of $\ell^2$, and Baire's theorem gives no contradiction.
:::

::: answer chk:bsp-quotient
1. $\inf_t \big( |2 - t| + |t| \big) = 2$, for every $t \in [0, 2]$. So the norm is $2$.
2. With $L = \lim x_n$, $|x_n - L| \le 2 \lVert x \rVert_\infty$, so $\lVert P \rVert \le 2$. For $x = (-1, 1, 1, \ldots)$, $L = 1$ and $P x = (-2, 0, 0, \ldots)$ has norm $2 = 2 \lVert x \rVert_\infty$.
3. If $M$ is not closed, take $x$ in the closure of $M$ but not in $M$. Then $\lVert [x] \rVert = 0$ but $[x] \ne 0$, so the quotient norm is only a seminorm. An example is $c_{00}$ in $c_0$.
:::

::: answer chk:bsp-convexity
1. $\lVert (\frac34, \frac14) \rVert_4 = ((81 + 1)/256)^{1/4} = (41/128)^{1/4} \approx 0.752$. In $\ell^1$ the point has the norm $1$, as each point of the segment from $x$ to $y$ has.
2. In $\ell^2$, $\delta = 1 - \sqrt{1 - \frac1{16}} = 1 - \sqrt{15/16} \approx 0.0318$. In $\ell^4$, $\delta = 1 - (1 - (\frac14)^4)^{1/4} = 1 - (255/256)^{1/4} \approx 0.00098$.
3. Step 1 needs $\frac12 (c_m + c_n) \in C$, and step 3 needs $\frac12 (c + c') \in C$.
:::

::: answer chk:bsp-bases
1. $f(0) = 1$ and $f(1) - f(0) = 0$. At level $0$, $a_{0,0} = f(\frac12) - \frac12 (f(0) + f(1)) = -1$. For $j \ge 1$, $f$ is linear on each interval of a hat, so $a_{j,k} = 0$. So $f = 1 - h_{0,0}$.
2. The sequences with all ones among the first $n$ places form a finite set of $2^n$ elements. The set in question is the union of these sets over $n$, so it is countable. The proof of @prop:bsp-ellinfty-nonseparable uses all the sequences of zeros and ones, and these form an uncountable set.
3. Yes. Let $s_n = e_1 + \dots + e_n$. For $x \in c_0$, put $a_n = x_n - x_{n+1}$. The term $k$ of $\sum_{n \le N} a_n s_n$ is $x_k - x_{N+1}$ for $k \le N$ and $0$ for $k > N$. So its distance from $x$ is at most $\sup_{k > N} |x_k|$, which tends to $0$. If $\sum a_n s_n = 0$, then the term $k$ gives $\sum_{n \ge k} a_n = 0$ for each $k$, so each $a_k = 0$.
:::

::: answer chk:bsp-isomorphism
1. $L = 1$, so $T x = (1, 1, \frac12, \frac13, \ldots)$.
2. $(1, 0, 0, \ldots)$ is the midpoint of $(1, 1, 0, \ldots)$ and $(1, -1, 0, \ldots)$, two different points of the unit ball of $c$.
3. Let $T \colon X \to Y$ be an isomorphism with $X$ complete. If $(y_n)$ is a Cauchy sequence in $Y$, then $(T^{-1} y_n)$ is a Cauchy sequence in $X$, since $\lVert T^{-1} y_n - T^{-1} y_m \rVert \le \lVert T^{-1} \rVert \, \lVert y_n - y_m \rVert$. It converges to some $x$, and $y_n \to T x$ because $T$ is continuous. So $Y$ is complete.
:::

## Exercises

::: solution exr:bsp-harmonic
By Euler's sum $\sum 1/k^2 = \pi^2/6$, $\lVert x \rVert_2 = \pi/\sqrt6 \approx 1.283$. The largest term is $x_1$, so $\lVert x \rVert_\infty = 1$. The harmonic series $\sum 1/k$ diverges, so $x \notin \ell^1$. Since $\sum k^{-p}$ converges exactly for $p > 1$, $x \in \ell^p$ for $1 < p \le \infty$.
:::

::: solution exr:bsp-pnorm-limit
With $m = \lVert x \rVert_\infty$, the algorithm returns $\lVert x \rVert_p = m \, s^{1/p}$, and $1 \le s \le n$ gives $m \le \lVert x \rVert_p \le n^{1/p} m$. Since $n^{1/p} \to 1$, $\lVert x \rVert_p \to m$. For $(3, 4)$ the values are $7$, $5$ and $337^{1/4} \approx 4.285$, and they tend to $4$.
:::

::: solution exr:bsp-faber-parabola
$f(0) = 0$ and $f(1) - f(0) = 0$. At level $0$, $a_{0,0} = f(\frac12) = \frac14$. At level $1$, $a_{1,0} = f(\frac14) - \frac12 (f(0) + f(\frac12)) = \frac3{16} - \frac18 = \frac1{16}$, and $a_{1,1} = \frac1{16}$ too. Since $f = x - x^2$, the coefficients are linear in $f$, and $x$ has no hat coefficients, @ex:bsp-faber-square gives $a_{j,k} = 4^{-j-1}$ for all $j$ and $k$.
:::

::: solution exr:bsp-quotient-axis
With the max norm, $\inf_t \max(|1 - t|, 2) = 2$, reached for each $t \in [-1, 3]$. With $\lVert \cdot \rVert_1$, $\inf_t (|1 - t| + 2) = 2$, reached only at $t = 1$. In both cases $\lVert [x] \rVert = |x_2|$, and $[x] \mapsto x_2$ is an isometric isomorphism of $\mathbb{R}^2 / M$ onto $\mathbb{R}$.
:::

::: solution exr:bsp-l1-dense-l2
For $x \in \ell^1$, $\sum |x_k|^2 \le \big( \sup_k |x_k| \big) \sum |x_k| \le \lVert x \rVert_1^2$. So $\ell^1 \subseteq \ell^2$ with $\lVert x \rVert_2 \le \lVert x \rVert_1$. The subspace $c_{00} \subseteq \ell^1$ is dense in $\ell^2$, since the tails of an $x \in \ell^2$ tend to $0$. The sequence $(1/k)$ lies in $\ell^2$ but not in $\ell^1$, so $\ell^1$ is not closed in $\ell^2$.

If the norms were equivalent on $\ell^1$, they would have the same Cauchy sequences and the same limits. Then $\ell^1$ with $\lVert \cdot \rVert_2$ would be complete, so closed in $\ell^2$, which is false. For $x = e_1 + \dots + e_n$, $\lVert x \rVert_1 / \lVert x \rVert_2 = \sqrt n$.
:::

::: solution exr:bsp-c1-norm
1. $N$ is a sum of two seminorms, so it satisfies the triangle inequality and $N(\lambda f) = |\lambda| N(f)$. By the mean value theorem, $|f(x) - f(0)| \le \lVert f' \rVert_\infty$, so $\lVert f \rVert_\infty \le N(f)$. So $N(f) = 0$ gives $f = 0$, and $\lVert f \rVert_{C^1} \le 2 N(f)$. Also $N(f) \le \lVert f \rVert_{C^1}$, since $|f(0)| \le \lVert f \rVert_\infty$.
2. The map $\Phi f = (f(0), f')$ is linear and keeps the norm by the definition of $N$. So it is one to one. For $(a, g)$, the function $f(x) = a + \int_0^x g(t) \, dt$ lies in $C^1[0, 1]$ with $\Phi f = (a, g)$, by the fundamental theorem of calculus. So $\Phi$ is an isometric isomorphism. A Cauchy sequence in $\mathbb{R} \times C[0, 1]$ is a Cauchy sequence in each part, so this space is complete. Then $C^1[0, 1]$ is complete for $N$, and so for the equivalent norm $\lVert \cdot \rVert_{C^1}$.
:::

::: solution exr:bsp-basis-c
Let $x \in c$ with $L = \lim x_n$. The partial sum $L \mathbf{1} + \sum_{n \le N} (x_n - L) e_n$ differs from $x$ by $(0, \dots, 0, x_{N+1} - L, x_{N+2} - L, \ldots)$, whose norm $\sup_{n > N} |x_n - L|$ tends to $0$. So the coefficients are $L$, $x_1 - L$, $x_2 - L$, and so on.

For uniqueness, let $a \mathbf{1} + \sum b_n e_n = 0$, with the series in norm. Then $\sum b_n e_n = -a \mathbf{1}$. The partial sums lie in $c_0$, which is closed, so $-a \mathbf{1} \in c_0$ and $a = 0$. The term $k$ then gives $b_k = 0$.
:::

::: solution exr:bsp-c-c0-norms
1. $T_a$ is linear, and $T_a x \in c_0$ since $x_n - L \to 0$. From $|a L| \le a \lVert x \rVert_\infty$ and $|x_n - L| \le 2 \lVert x \rVert_\infty$ we get $\lVert T_a \rVert \le \max(a, 2)$. The sequence $x = (-1, 1, 1, \ldots)$ has norm $1$ and $L = 1$, and $T_a x = (a, -2, 0, 0, \ldots)$ has norm $\max(a, 2)$. So $\lVert T_a \rVert = \max(a, 2)$. For $y \in c_0$ let $(R y)_n = y_{n+1} + y_1/a$. Then $R y$ converges to $y_1/a$, and $T_a R y = (y_1, y_2, \ldots) = y$. For $x \in c$, $T_a x$ has $y_1 = a L$ and $y_{n+1} = x_n - L$, so $R T_a x = x$. So $T_a$ is a bijection with $T_a^{-1} = R$. Also $\lVert R y \rVert_\infty \le (1 + 1/a) \lVert y \rVert_\infty$, and $y = (1, 1, 0, 0, \ldots)$ gives $(R y)_1 = 1 + 1/a$. So $\lVert T_a^{-1} \rVert = 1 + 1/a$.
2. The product is $\max(a, 2) (1 + 1/a)$. For $a \le 2$ it is $2 + 2/a \ge 3$, with equality at $a = 2$. For $a \ge 2$ it is $a + 1 \ge 3$. By the definition of $d$ as an infimum, $d(c, c_0) \le 3$.
3. For each $x$, $\lVert x \rVert \le \lVert S^{-1} \rVert \, \lVert S x \rVert \le \lVert S^{-1} \rVert \, \lVert S \rVert \, \lVert x \rVert$. If $\lVert S \rVert \, \lVert S^{-1} \rVert = 1$, both are equalities, so $\lVert S x \rVert = \lVert S \rVert \, \lVert x \rVert$. Then $S / \lVert S \rVert$ is an isometric isomorphism of $c$ onto $c_0$, which @prop:bsp-c-c0 excludes.
:::

::: solution exr:bsp-dist-c0
Let $l = \limsup_n |x_n|$. For $y \in c_0$, $|x_n - y_n| \ge |x_n| - |y_n|$ and $y_n \to 0$, so $\lVert x - y \rVert_\infty \ge \limsup_n |x_n| = l$. Conversely, let $\varepsilon > 0$ and take $N$ with $|x_n| \le l + \varepsilon$ for $n > N$. Then $y = (x_1, \dots, x_N, 0, \ldots) \in c_0$ and $\lVert x - y \rVert_\infty \le l + \varepsilon$. So the distance is $l$. By @def:bsp-quotient-norm, this distance is the norm of $[x]$.
:::

::: solution exr:bsp-quotient-open
If $\lVert x \rVert < 1$, then $\lVert \pi x \rVert \le \lVert x \rVert < 1$. Conversely, let $\xi = [x]$ with $\lVert \xi \rVert < 1$. Since $\lVert \xi \rVert$ is an infimum, there is an $m \in M$ with $\lVert x - m \rVert < 1$, and $\pi(x - m) = \xi$. By linearity, $\pi$ maps the open ball $B(x, r)$ onto the open ball about $\pi x$ of radius $r$. So if $U$ is open and $x \in U$, with $B(x, r) \subseteq U$, then $\pi(U)$ contains the ball about $\pi x$ of radius $r$, and $\pi(U)$ is open.
:::

::: solution exr:bsp-completion-proof
1. If $(x_n)$ is a Cauchy sequence, then $|\lVert x_n \rVert - \lVert x_m \rVert| \le \lVert x_n - x_m \rVert$, so $\lim \lVert x_n \rVert$ exists. If $\lVert x_n - x'_n \rVert \to 0$, the limits agree. The sums $(x_n + y_n)$ and multiples $(\lambda x_n)$ of Cauchy sequences are Cauchy sequences, and $\lVert (x_n + y_n) - (x'_n + y'_n) \rVert \le \lVert x_n - x'_n \rVert + \lVert y_n - y'_n \rVert$. So equivalent sequences give equivalent sums, and in the same way equivalent multiples.
2. The rules of a vector space hold term by term, with the class of $(0, 0, \ldots)$ as zero. The triangle inequality and $\lVert \lambda x_n \rVert = |\lambda| \, \lVert x_n \rVert$ pass to the limit. If $\lim \lVert x_n \rVert = 0$, then $(x_n)$ is equivalent to $0$. The metric of this norm is $\lim \lVert x_n - y_n \rVert$, the metric $\widehat{d}$ of @thm:cmpl-completion-exists. So $\widehat{X}$ is complete, and $\iota(X)$ is dense in it. The map $\iota$, which sends $x$ to the class of $(x, x, \ldots)$, is linear and keeps the norm.
3. Let $z = \lim \iota x_n$ and $w = \lim \iota y_n$ in $\widehat{X}$. The map $\varphi$ is an isometry, so it is continuous, and $\varphi \circ \iota = j$ with $j$ linear. So $\varphi(z + w) = \lim \varphi(\iota(x_n + y_n)) = \lim (j x_n + j y_n) = \varphi(z) + \varphi(w)$. In the same way $\varphi(\lambda z) = \lambda \varphi(z)$.
:::

::: solution exr:bsp-quotient-proof
Let $\xi_k \in X/M$ with $\sum \lVert \xi_k \rVert < \infty$. Since $\lVert \xi_k \rVert$ is the infimum of the norms of the members of $\xi_k$, there is an $x_k \in \xi_k$ with $\lVert x_k \rVert < \lVert \xi_k \rVert + 2^{-k}$. Then $\sum \lVert x_k \rVert \le \sum \lVert \xi_k \rVert + 1 < \infty$. Since $X$ is complete, @thm:nsp-absolute-series gives a sum $x = \sum x_k$ in $X$. Now $\pi$ is linear with $\lVert \pi \rVert \le 1$, so
$$ \Big\lVert \sum_{k \le n} \xi_k - \pi x \Big\rVert = \Big\lVert \pi \Big( \sum_{k \le n} x_k - x \Big) \Big\rVert \le \Big\lVert \sum_{k \le n} x_k - x \Big\rVert \to 0 . $$
So each absolutely convergent series in $X/M$ converges, and $X/M$ is complete by @thm:nsp-absolute-series.
:::

::: solution exr:bsp-faber-rates
1. Let $t$ be the midpoint of $[l, r]$, with $t - l = r - t = 2^{-j-1}$. Then $a_{j,k} = \frac12 (f(t) - f(l)) + \frac12 (f(t) - f(r))$, so $|a_{j,k}| \le L 2^{-j-1}$. On a cell $[u, v]$ of width $w = 2^{-n}$,
$$ L_n f(x) - f(x) = \frac{(v - x)(f(u) - f(x)) + (x - u)(f(v) - f(x))}{w} , $$
so $|L_n f(x) - f(x)| \le 2 L (x - u)(v - x)/w \le L w / 2 = L 2^{-n-1}$.
2. Let $g = L_n f - f$ on a cell $[u, v]$, and fix $x \in (u, v)$. The function $\phi(t) = g(t) - c \, (t - u)(v - t)$ with $c = g(x)/((x - u)(v - x))$ vanishes at $u$, $x$ and $v$. By Rolle's theorem twice, $\phi''(\xi) = -f''(\xi) + 2c = 0$ for some $\xi$. So $g(x) = \frac12 f''(\xi)(x - u)(v - x)$, and $|g(x)| \le \lVert f'' \rVert_\infty w^2/8 = \lVert f'' \rVert_\infty 4^{-n}/8$. For $f = x^2$, $f'' = 2$ and the bound is $4^{-n-1}$, the error of @ex:bsp-faber-square.
:::

::: solution exr:bsp-l1-nearest
The distance from $(1, 0)$ to $(t, t)$ is $|1 - t| + |t| \ge |(1 - t) + t| = 1$, with equality exactly when $0 \le t \le 1$. So all the points of the segment from $(0, 0)$ to $(1, 1)$ are nearest. The ball of radius $1$ about $(1, 0)$ is a square, and one of its sides lies on the line. The plane with $\lVert \cdot \rVert_1$ is not strictly convex (@prop:bsp-not-strictly-convex), so the theorem does not apply. With $\lVert \cdot \rVert_2$ the nearest point is the orthogonal projection $(\frac12, \frac12)$, at distance $1/\sqrt2$. With $\lVert \cdot \rVert_\infty$, $\max(|1 - t|, |t|)$ is least only at $t = \frac12$, with the value $\frac12$. So, for this point and line, unique nearest points do not need uniform convexity.
:::

::: solution exr:bsp-banach-1922
1. $F(0) = F(0 + 0) = 2 F(0)$, so $F(0) = 0$ and $F(-x) = -F(x)$. By induction $F(n x) = n F(x)$ for integers $n \ge 0$. For $q \ge 1$, $F(x) = F(q \cdot x/q) = q F(x/q)$. So $F(\frac{p}{q} x) = \frac{p}{q} F(x)$ for all integers $p$ and $q \ge 1$.
2. If $\lVert x \rVert \le 1/n$, then $\lVert n x \rVert \le 1$, and $\lVert F(x) \rVert = \lVert F(n x) \rVert / n \le B/n$. So $F(x_k) \to 0$ when $x_k \to 0$. Then $\lVert F(y) - F(x) \rVert = \lVert F(y - x) \rVert \to 0$ as $y \to x$, so $F$ is continuous.
3. For real $\lambda$ take rationals $r_n \to \lambda$. Then $r_n x \to \lambda x$, and by part 1 and the continuity of $F$, $F(\lambda x) = \lim F(r_n x) = \lim r_n F(x) = \lambda F(x)$. So $F$ is linear. An additive map that is bounded on the unit ball is continuous by part 2, so it is linear, and a continuous linear map is bounded (@thm:nsp-bounded-continuous).
:::

::: solution exr:bsp-clarkson-1936
1. If $X$ is not uniformly convex, there are an $\varepsilon > 0$ and $x_n$, $y_n$ in the unit ball with $\lVert x_n - y_n \rVert \ge \varepsilon$ and $\lVert \frac12 (x_n + y_n) \rVert > 1 - \frac1n$. The unit ball is compact (@cor:nsp-finite-dim), so for a subsequence $x_n \to x$ and $y_n \to y$. Then $\lVert x - y \rVert \ge \varepsilon$ and $1 = \lVert \frac12 (x + y) \rVert \le \frac12 (\lVert x \rVert + \lVert y \rVert) \le 1$. So $\lVert x \rVert = \lVert y \rVert = 1$ with $x \ne y$, against strict convexity.
2. By @exr:bsp-l1-dense-l2, $\lVert x \rVert_2 \le \lVert x \rVert_1$, so $\lVert x \rVert_1 \le N(x) \le 2 \lVert x \rVert_1$. As a sum of two norms, $N$ is a norm. Let $N(x) = N(y) = N(\frac12 (x + y)) = 1$. Each of the two triangle inequalities is then an equality, in particular $\lVert x + y \rVert_2 = \lVert x \rVert_2 + \lVert y \rVert_2$. Squaring gives $\langle x, y \rangle = \lVert x \rVert_2 \lVert y \rVert_2$, so $y = \lambda x$ with $\lambda > 0$ by the Cauchy-Schwarz inequality. Then $N(y) = \lambda N(x)$ gives $\lambda = 1$ and $x = y$.
3. $\lVert x \rVert_1 = \lVert y \rVert_1 = 1$ and $\lVert x \rVert_2 = \lVert y \rVert_2 = n^{-1/2}$. Let $a = 1 + n^{-1/2}$, $u = x/a$ and $v = y/a$, so $N(u) = N(v) = 1$. Then $N(u - v) \ge \lVert u - v \rVert_1 = 2/a \ge 1$. The vector $\frac12 (x + y)$ has $2n$ terms $\frac1{2n}$, so $N(\frac12 (u + v)) = (1 + (2n)^{-1/2})/(1 + n^{-1/2}) \to 1$. So no $\delta > 0$ works for $\varepsilon = 1$.
:::

::: solution exr:bsp-compute
For $x^2$, `Faber` gives $a_0 = 0$, $a_1 = 1$ and $a_{j,k} = -4^{-j-1}$ at every level, as in @ex:bsp-faber-square. For $e^x$ it gives $a_0 = 1$, $a_1 = e - 1 \approx 1.71828$, $a_{0,0} \approx -0.21042$, and $a_{1,0} \approx -0.04034$, $a_{1,1} \approx -0.06650$. At level $j$ the coefficient is close to $-e^t 4^{-j}/8$, with $t$ the midpoint of the hat.

`SupError` on the grid of $2^{22} + 1$ points gave these errors.

| $n$ | $e^x$ | ratio | $x^2$ |
|---|---|---|---|
| 1 | $6.6617 \cdot 10^{-2}$ | | $6.2500 \cdot 10^{-2}$ |
| 2 | $1.8774 \cdot 10^{-2}$ | $3.548$ | $1.5625 \cdot 10^{-2}$ |
| 4 | $1.2866 \cdot 10^{-3}$ | $3.878$ | $9.7656 \cdot 10^{-4}$ |
| 6 | $8.2310 \cdot 10^{-5}$ | $3.969$ | $6.1035 \cdot 10^{-5}$ |
| 8 | $5.1746 \cdot 10^{-6}$ | $3.992$ | $3.8147 \cdot 10^{-6}$ |
| 10 | $3.2389 \cdot 10^{-7}$ | $3.998$ | $2.3842 \cdot 10^{-7}$ |
| 12 | $2.0250 \cdot 10^{-8}$ | $3.9995$ | $1.4901 \cdot 10^{-8}$ |

The ratio is the error at level $n - 1$ divided by the error at level $n$. For $x^2$ it is exactly $4$, with the errors $4^{-n-1}$. For $e^x$ it rises to $4$. Part 2 of @exr:bsp-faber-rates bounds the error by $e \cdot 4^{-n}/8$, and at $n = 12$ the error is this bound to four digits. The largest gap lies in the last cell, where $e^x$ is largest.
:::

::: solution exr:bsp-lean
In Mathlib, `lp E p` is the space of the functions `f` with `f i` in `E i` whose norms have a summable $p$-th power. The instance `lp.completeSpace` makes it complete when each `E i` is complete and $1 \le p$.

```lean
import Mathlib.Analysis.Normed.Lp.lpSpace

open scoped ENNReal

example (p : ℝ≥0∞) [Fact (1 ≤ p)] :
    CompleteSpace (lp (fun _ : ℕ => ℝ) p) :=
  inferInstance
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
