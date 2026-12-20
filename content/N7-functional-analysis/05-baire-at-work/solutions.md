---
title: Solutions
---

## Check yourself

::: answer chk:omap-examples
1. $|\delta_k f| = |f(1/k)| \le \lVert f \rVert_\infty$, with equality for $f = 1$. So $\lVert \delta_k \rVert = 1$, and the family is bounded at each point and in norm.
2. $T_k f = k \cdot \frac1k \sin k = \sin k$, which is bounded by $1$. It does not converge. If $\sin k \to L$, then $2 \sin 1 \cos k = \sin(k + 1) - \sin(k - 1) \to 0$, so $\cos k \to 0$. Then $\cos(k + 1) = \cos k \cos 1 - \sin k \sin 1 \to -L \sin 1$ must be $0$, so $L = 0$, against $\sin^2 k + \cos^2 k = 1$. So bounded quotients need not converge, and $f$ has no derivative at $0$.
3. Part 2 fails on $C[0, 1]$: for $f = \sqrt{x}$ the numbers $T_k f = \sqrt{k}$ are not bounded. The uniform boundedness principle then gives no contradiction.
:::

::: answer chk:omap-banach-steinhaus
1. $\lVert T_n x \rVert = |x_n| \to 0$, so $T_n \to 0$ strongly. Since $T_n e_n = e_1$, $\lVert T_n \rVert = 1$, and there is no convergence in norm.
2. Yes. Condition 1 of @prop:omap-quadrature holds with the bound $3$. For a polynomial $p$ of degree $d$, $Q_n p = \int_0^1 p$ for all $n \ge d$, so condition 2 holds.
3. No. Its norms $n$ have no bound, so @prop:omap-weakly-bounded shows that it is not weakly bounded. Directly, $y_n = n^{-3/4}$ defines $y \in \ell^2$ with $\langle y, n e_n \rangle = n^{1/4}$.
:::

::: answer chk:omap-open-mapping
1. No. The set $x y = 1$ is closed, and its image $\mathbb{R} \setminus \{0\}$ is not closed.
2. $\lVert x \rVert \le \sum_k \lVert x_k \rVert$, and the sum is less than $\sum_k 2^{1-k} = 2$, since each term is smaller than $2^{1-k}$.
3. $T(B_X)$ is the open ellipse $a^2 + (b/0.5)^2 < 1$. It contains $B(0, 0.5)$ and no larger ball, so $\delta = 0.5$ and $c = 4/\delta = 8$. Each $y$ has the one preimage $T^{-1} y$, and $\lVert T^{-1} \rVert = 2$. So the smallest $c$ is $2$, and the proof loses a factor $4$.
:::

::: answer chk:omap-bounded-inverse
1. $V$ is not onto $L^2[0, 1]$, and its range $R$ is not closed (@prop:bop-volterra-range). So neither part of the theorem applies.
2. $x = e_1 + \dots + e_n$ has $\lVert x \rVert_\infty = 1$ and $\lVert x \rVert_1 = n$. The norm $\lVert \cdot \rVert_1$ is complete on $\ell^1$, so by @prop:omap-equivalent-norms the space $(\ell^1, \lVert \cdot \rVert_\infty)$ is not complete.
3. $D x = 0$ gives $x = 0$. The range contains $c_{00}$, since $D (k y_k) = y$, so it is dense. It is not onto: otherwise $D^{-1} x = (k x_k)$ would be bounded by @thm:omap-bounded-inverse, but $\lVert D^{-1} e_k \rVert = k$.
:::

::: answer chk:omap-closed-graph
1. Let $x_n \in \ker T$ and $x_n \to x$. Then $T x_n = 0 \to 0$, so $x \in \operatorname{dom} T$ and $T x = 0$. The converse fails. Let $f$ be an unbounded functional on $\ell^2$ (@exr:bop-unbounded-functional), and replace it by $f - f(e_1) \langle e_1, \cdot \rangle$, so that $f(e_1) = 0$. Let $T x = x + f(x) e_1$. If $T x = 0$, then $x = c e_1$ and $f(x) = 0$, so $x = 0$. But $T$ is defined on all of $\ell^2$ and not bounded, so it is not closed by @thm:omap-closed-graph.
2. Let $x^{(n)} \to x$ and $M x^{(n)} \to y$ in $\ell^2$. In each coordinate $k x^{(n)}_k \to k x_k$ and $k x^{(n)}_k \to y_k$. So $y = (k x_k) \in \ell^2$, $x$ is in the domain, and $M x = y$. Since $M e_k = k e_k$, $M$ is not bounded.
3. It needs $T y$ for each $y \in H$, to move $T$ across the inner product, and @thm:omap-closed-graph needs the domain to be all of $H$.
:::

::: answer chk:omap-complemented
1. $(x, y) = (x - y/2, 0) + (y/2, y)$, so $P(x, y) = (x - y/2, 0)$. For $|x|, |y| \le 1$, $|x - y/2| \le \frac32$, with equality at $(1, -1)$. So $\lVert P \rVert = \frac32$.
2. $(I - P)^2 = I - 2P + P^2 = I - P$, and $I - P$ is bounded. $P (I - P) = P - P^2 = 0$, so its range lies in the kernel of $P$. If $P x = 0$, then $x = (I - P) x$ lies in the range.
3. Only through @thm:omap-closed-graph, which needs the graph of $P$ to be a Banach space. The algebra and the closedness of the graph hold in any normed space.
:::

::: answer chk:omap-inverse-function
1. $G(a + h) - G(a) = h + V(3 a^2 h + 3 a h^2 + h^3)$, so $D G(a) h = h + 3 V(a^2 h)$.
2. $A(x) = c x$, so $w(x) = c \int_0^x e^{-2c(x - t)} k(t) \, dt$ and $h(x) = k(x) - 2c \int_0^x e^{-2c(x - t)} k(t) \, dt$.
3. In @thm:omap-bounded-inverse, applied to $D f(a) \colon X \to Y$.
:::

::: solution exr:omap-difference-norm
The bound $\lVert T_k \rVert \le 2k$ holds as in @prop:omap-polynomials. Let $g(0) = -1$, let $g$ be linear on $[0, 1/k]$, and let $g = 1$ on $[1/k, 1]$. Then $\lVert g \rVert_\infty = 1$ and $T_k g = k (1 + 1) = 2k$. So $\lVert T_k \rVert = 2k$ on $C[0, 1]$. On the polynomials, let $\varepsilon > 0$, and choose a polynomial $p$ with $\lVert p - g \rVert_\infty < \varepsilon$ (@thm:sw-weierstrass). Then $\lVert p \rVert_\infty < 1 + \varepsilon$ and $T_k p \ge T_k g - 2k \varepsilon = 2k (1 - \varepsilon)$. So $\lVert T_k \rVert \ge 2k (1 - \varepsilon)/(1 + \varepsilon)$ for each $\varepsilon$, and $\lVert T_k \rVert = 2k$.
:::

::: solution exr:omap-projection-norms
$(x, y) = (x - y, 0) + (y, y)$, so $P(x, y) = (x - y, 0)$, and $\lVert P(x, y) \rVert = |x - y|$ in each norm.

- $\lVert \cdot \rVert_2$: $|x - y| \le \sqrt2 \, \lVert (x, y) \rVert_2$ by the Cauchy-Schwarz inequality, with equality at $(1, -1)/\sqrt2$. So $\lVert P \rVert = \sqrt2$.
- $\lVert \cdot \rVert_\infty$: $|x - y| \le 2$ for $|x|, |y| \le 1$, with equality at $(1, -1)$. So $\lVert P \rVert = 2$.
- $\lVert \cdot \rVert_1$: $|x - y| \le |x| + |y|$, with equality at $(1, 0)$. So $\lVert P \rVert = 1$.

The norm depends on the kernel, not only on the range. For $\lVert \cdot \rVert_2$ the orthogonal projection onto the axis has norm $1$, as @exr:hahn-projection-norm predicts, but its kernel is the second axis.
:::

::: solution exr:omap-c1-norms
$|f(0)| \le \lVert f \rVert_\infty$ gives $\lVert f \rVert_b \le \lVert f \rVert_a$. From $f(x) = f(0) + \int_0^x f'$ we get $\lVert f \rVert_\infty \le |f(0)| + \lVert f' \rVert_\infty = \lVert f \rVert_b$, so $\lVert f \rVert_a \le \lVert f \rVert_b + \lVert f' \rVert_\infty \le 2 \lVert f \rVert_b$. Since both norms are complete, @prop:omap-equivalent-norms gives the equivalence from $\lVert f \rVert_b \le \lVert f \rVert_a$.
:::

::: solution exr:omap-trapezoid
1. The weights are positive with the sum $1$, so condition 1 of @prop:omap-quadrature holds. The rule is the mean of the left and the right Riemann sums with $n$ intervals, so $Q_n p \to \int_0^1 p$ for each polynomial, and condition 2 holds.
2. On an interval $I$ of length $\frac1n$ the $9$-point rule has the weights $\frac1n w_j$, and the sum of their absolute values is $\frac1n \cdot 1.4512$. So $\sum_j |w_{n, j}| \le 1.4512$ for all $n$. For condition 2, let $p$ be a polynomial, let $c \in I$, and let $\omega$ be the modulus of continuity of $p$. The rule integrates the constant $p(c)$ exactly on $I$, so its error on $I$ is at most $(1.4512 + 1) \frac1n \, \omega(\frac1n)$. The sum over the $n$ intervals is at most $2.4512 \, \omega(\frac1n) \to 0$. The same estimate holds for each continuous $f$.
:::

::: solution exr:omap-derivative-closed
Let $x \in [0, 1]$. Then $f_n(x) = f_n(0) + \int_0^x f_n'$, and $\big| \int_0^x f_n' - \int_0^x g \big| \le \lVert f_n' - g \rVert_\infty \to 0$. In the limit, $f(x) = f(0) + \int_0^x g$. Since $g$ is continuous, the fundamental theorem of calculus gives $f \in C^1[0, 1]$ and $f' = g$. So the graph of $D$ is closed.
:::

::: solution exr:omap-weakly-bounded
Each $J x$ is a bounded functional on the dual $X^*$, which is a Banach space by @prop:bop-dual-complete. For each $f \in X^*$, $\sup_{x \in A} |(J x)(f)| = \sup_{x \in A} |f(x)| < \infty$. So @thm:baire-uniform-boundedness on $X^*$ gives $\sup_{x \in A} \lVert J x \rVert < \infty$. By @prop:hahn-bidual-isometry, $\lVert J x \rVert = \lVert x \rVert$, so $A$ is bounded. The proof needs the completeness of $X^*$, which holds since $\mathbb{R}$ is complete. The Baire argument takes place in $X^*$, so $X$ need not be complete. The norming functionals of @thm:hahn-norming enter through the equation $\lVert J x \rVert = \lVert x \rVert$.
:::

::: solution exr:omap-inverse-closed
1. The graph of $T^{-1}$ is $\{ (T x, x) : x \in X \}$, the image of $\Gamma_T$ under the isometry $(x, y) \mapsto (y, x)$ of $X \times Y$ onto $Y \times X$. Since $T$ is bounded, $\Gamma_T$ is closed, and so is the graph of $T^{-1}$.
2. $V$ is bounded and one to one, and $V^{-1} F = F'$ on $R$ by @prop:bop-volterra-range. So $D$ is closed by part 1. For $f_n(x) = \sqrt2 \cos(n \pi x)$, $F_n = V f_n$ has $\lVert F_n \rVert = 1/(n \pi)$ and $\lVert D F_n \rVert = 1$, so $D$ is not bounded.
:::

::: solution exr:omap-c0-multipliers
1. $f_N$ is a bounded functional on $c_0$ with $|f_N(x)| \le \sum_{n \le N} |a_n| \, \lVert x \rVert_\infty$, and equality holds for $x = (\operatorname{sign} a_1, \dots, \operatorname{sign} a_N, 0, \ldots)$. So $\lVert f_N \rVert = \sum_{n \le N} |a_n|$. By hypothesis $f_N(x)$ converges for each $x$, so @thm:omap-banach-steinhaus gives $\sup_N \sum_{n \le N} |a_n| < \infty$, and $a \in \ell^1$.
2. On $\ell^1$, $\lVert f_N \rVert = \max_{n \le N} |a_n|$, with equality at the unit vector $e_n$ of the largest $|a_n|$. The same argument gives $\sup_n |a_n| < \infty$.
:::

::: solution exr:omap-hamel-graph
If the graph were closed, @thm:omap-closed-graph would make $f$ bounded. The graph is the kernel of $\varphi(x, t) = f(x) - t$, a linear functional on $X \times \mathbb{R}$, which is not bounded since $f(x) = \varphi(x, 0)$. The closure of the kernel $K$ is a subspace that contains $K$. Since $K$ has codimension $1$, the closure is $K$ or all of $X \times \mathbb{R}$. If it were $K$, then $K$ would be closed. Choose $z$ with $\varphi(z) = 1$ and let $d > 0$ be the distance from $z$ to $K$. Each $w$ with $\varphi(w) \ne 0$ has $z - w/\varphi(w) \in K$, so $\lVert w \rVert / |\varphi(w)| \ge d$, and $\varphi$ would be bounded. So the graph is dense.
:::

::: solution exr:omap-bilinear-c00
For a fixed $y \in c_{00}$ with $y_k = 0$ for $k > N$, $|b(x, y)| \le \big( \sum_{k \le N} k |y_k| \big) \lVert x \rVert_\infty$, and in the same way for a fixed $x$. So $b$ is bounded in each variable. But $u_k = e_k / \sqrt{k}$ has $\lVert u_k \rVert_\infty \to 0$ and $b(u_k, u_k) = 1$, so $b$ is not continuous at $(0, 0)$. The space $c_{00}$ is not complete, so @prop:omap-bilinear does not apply.
:::

::: solution exr:omap-partial-sums
1. $\lVert E_n x - x \rVert^2 = \sum_{k > n} x_k^2 \to 0$. Also $\lVert (I - E_n) x \rVert \le \lVert x \rVert$, and $(I - E_n) e_{n+1} = e_{n+1}$, so $\lVert I - E_n \rVert = 1$.
2. In $c_0$, $\lVert E_n x - x \rVert_\infty = \sup_{k > n} |x_k| \to 0$, so yes. In $\ell^\infty$, $x = (1, 1, \ldots)$ has $\lVert E_n x - x \rVert_\infty = 1$ for all $n$, so no.
:::

::: solution exr:omap-l1-incomplete
If $\lVert \cdot \rVert_1$ were complete, then $\lVert f \rVert_1 \le \lVert f \rVert_\infty$ and @prop:omap-equivalent-norms would make the norms equivalent. The functions $x^n$ have $\lVert x^n \rVert_\infty = 1$ and $\lVert x^n \rVert_1 = 1/(n + 1)$, so they are not. For an explicit sequence, let $f_n = 0$ on $[0, \frac12 - \frac1n]$, $f_n = 1$ on $[\frac12, 1]$, and $f_n$ linear between, for $n \ge 3$. Then $\lVert f_n - f_m \rVert_1 \le 1/\min(m, n)$, so the sequence is a Cauchy sequence. Its limit in $L^1[0, 1]$ is the indicator function of $[\frac12, 1]$. A continuous limit $f$ would equal this function almost everywhere, so $f = 0$ on $[0, \frac12)$ and $f = 1$ on $(\frac12, 1]$, which is impossible.
:::

::: solution exr:omap-lebesgue-compute
1. $D_1(t) = 1 + 2 \cos t$ has the zero $\frac{2\pi}{3}$ in $[0, \pi]$. So $\pi L_1 = \big[ t + 2 \sin t \big]_0^{2\pi/3} - \big[ t + 2 \sin t \big]_{2\pi/3}^{\pi} = \frac{\pi}{3} + 2\sqrt3$, and $L_1 = \frac13 + \frac{2 \sqrt3}{\pi} = 1.435991$. The program gives the same value.
2. $L_{10} = 2.223357$, $L_{100} = 3.138780$ and $L_{1000} = 4.070164$. The differences $L_n - \frac{4}{\pi^2} \log n$ are $1.2902$, $1.2724$ and $1.2706$. They decrease like $1/n$ to a limit near $1.2703$.
3. For $n = 1000$ the program gives $4.070187$ with $m = 16$, $4.070165$ with $m = 32$ and $4.070164$ with $m = 64$. So $m = 32$ gives six correct digits. The error falls by a factor near $16$ when $m$ doubles, as for Simpson's rule.
:::

::: solution exr:omap-lean
```lean
import Mathlib.Analysis.Normed.Operator.Banach

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]

example (T : E →L[ℝ] F) (h : Function.Surjective T) : IsOpenMap T :=
  T.isOpenMap h

example (T : E →L[ℝ] F) (hinj : Function.Injective T) (hsurj : Function.Surjective T) :
    ∃ S : F →L[ℝ] E, ∀ y, T (S y) = y :=
  ⟨(ContinuousLinearEquiv.ofBijective T (LinearMap.ker_eq_bot.mpr hinj)
      (LinearMap.range_eq_top.mpr hsurj)).symm.toContinuousLinearMap,
    fun y => ContinuousLinearEquiv.ofBijective_apply_symm_apply T _ _ y⟩
```

`ContinuousLinearMap.isOpenMap` is the open mapping theorem, and `ContinuousLinearEquiv.ofBijective` turns a bounded bijection into an isomorphism with a bounded inverse.
:::

::: solution exr:omap-open-from-inverse
1. $\tilde T$ is well defined, since $T$ is $0$ on $M$, and it is linear. It is onto since $T$ is onto, and one to one since its kernel is $\pi(M) = \{0\}$. It is bounded: $\lVert T x \rVert = \lVert T(x - m) \rVert \le \lVert T \rVert \lVert x - m \rVert$ for all $m \in M$, so $\lVert \tilde T [x] \rVert \le \lVert T \rVert \lVert [x] \rVert$. By @thm:bsp-quotient-banach, $X/M$ is a Banach space.
2. $\lVert [x] \rVert \le \lVert x \rVert$, so $\pi$ maps $B_X$ into the open unit ball of $X/M$. If $\lVert [x] \rVert < 1$, some $m \in M$ has $\lVert x - m \rVert < 1$, and $\pi(x - m) = [x]$. So $\pi(B_X)$ is the open unit ball. If $U$ is open and $x + \varepsilon B_X \subseteq U$, then $\pi(U)$ contains the ball about $[x]$ of radius $\varepsilon$. So $\pi$ is open.
3. By part 1 of @thm:omap-bounded-inverse, $\tilde T^{-1}$ is bounded. So $\tilde T$ maps open sets to open sets, and $T(U) = \tilde T(\pi(U))$ is open for each open $U$.
:::

::: solution exr:omap-hellinger-ubp
$|f_x(y)| = |\langle x, T y \rangle| \le \lVert x \rVert \lVert T y \rVert \le \lVert T y \rVert$. Each $f_x$ is a bounded functional, with $\lVert f_x \rVert = \lVert T x \rVert$ by the Cauchy-Schwarz inequality and the choice $y = T x$. The family $(f_x)_{\lVert x \rVert \le 1}$ is bounded at each point $y$ of the Banach space $H$, so @thm:baire-uniform-boundedness gives $\sup_{\lVert x \rVert \le 1} \lVert T x \rVert < \infty$.
:::

::: solution exr:omap-fourier-injective
1. $G$ is the integral of an integrable function, so it is absolutely continuous with $G' = f$ almost everywhere (@thm:ldiff-lebesgue-differentiation). $G(-\pi) = 0$ and $G(\pi) = \int f = \pi a_0(f) = 0$. For $k \ge 1$, integration by parts gives
$$ a_k(G) = \frac{1}{\pi} \Big[ G(t) \frac{\sin k t}{k} \Big]_{-\pi}^{\pi} - \frac{1}{k \pi} \int_{-\pi}^{\pi} f(t) \sin k t \, dt = -\frac{b_k(f)}{k} = 0 , $$
and in the same way $b_k(G) = a_k(f)/k = 0$, since the boundary terms vanish with $G(\pm \pi) = 0$.
2. For $n \ge 1$, $\int (G - c) e^{i n x} \, dx = \pi \big( a_n(G) + i b_n(G) \big) = 0$, and the case $n \le -1$ is the complex conjugate. Also $\int (G - c) = \pi a_0 - 2 \pi c = 0$. By @thm:hilb-trig-complete, $G - c = 0$ in $L^2$, and since $G$ is continuous, $G = c$ everywhere. Then $c = G(-\pi) = 0$.
3. $f = G' = 0$ almost everywhere.
:::

::: solution exr:omap-quotient-isometric
1. The proof showed that the closure of $T(B_{\ell^1})$ contains $B_X$. Multiply by $t$, since $T$ is linear.
2. By part 1 there is $b_1$ with $\lVert b_1 \rVert_1 < 1$ and $\lVert y - T b_1 \rVert < \eta$. Then there is $b_2$ with $\lVert b_2 \rVert_1 < \eta$ and $\lVert y - T b_1 - T b_2 \rVert < \eta/2$, and by induction $b_k$ with $\lVert b_k \rVert_1 < \eta \, 2^{2-k}$ for $k \ge 2$ and the error less than $\eta \, 2^{1-k}$. The sum $b = \sum_k b_k$ converges in $\ell^1$, $T b = y$, and $\lVert b \rVert_1 < 1 + 2 \eta$.
3. Let $y = T a \ne 0$ and $s > \lVert y \rVert$. Part 2 for $y/s$ gives $b$ with $T(s b) = y$ and $\lVert s b \rVert_1 < s (1 + 2\eta)$. Then $s b - a \in M$, so $\lVert [a] \rVert \le \lVert s b \rVert_1$. With $s \to \lVert y \rVert$ and $\eta \to 0$, $\lVert [a] \rVert \le \lVert T a \rVert$. The proof gave $\lVert T a \rVert \le \lVert [a] \rVert$, so $\lVert \tilde T [a] \rVert = \lVert [a] \rVert$.
:::

::: solution exr:omap-condensation-1927
1. For each $m$, part 2 of @thm:baire-uniform-boundedness shows that the set $R_m$ of the $x$ with $\sup_n \lVert T_{m, n} x \rVert = \infty$ is residual. The complement of $\bigcap_m R_m$ is the union of the complements of the $R_m$, a countable union of meagre sets, so it is meagre. So $\bigcap_m R_m$ is residual, and it is dense by @cor:baire-category.
2. Let $r_1, r_2, \ldots$ list the rational multiples of $\pi$ in $[-\pi, \pi]$, and let $T_{m, n} f = S_n f(r_m)$ on $X = C_{2\pi}$. The translation $f \mapsto f(\cdot + r_m)$, taken with period $2\pi$, is an isometry of $C_{2\pi}$, and $S_n f(r_m)$ is the value at $0$ of the partial sum of the translate. So $\lVert T_{m, n} \rVert = L_n$ by @prop:baire-lebesgue-constants, and $\sup_n L_n = \infty$. Part 1 gives a residual set, in particular a nonempty one, of functions whose partial sums are unbounded at each $r_m$.
:::

::: solution exr:omap-polya-1933
1. $\ell_j$ has degree $n - 1$, so $\ell_j^2$ has degree $2n - 2 < 2n$, and the rule is exact for it. Since $\ell_j(x_i) = 1$ for $i = j$ and $0$ otherwise, $\int_0^1 \ell_j^2 = \sum_i w_i \ell_j(x_i)^2 = w_j$. The function $\ell_j^2$ is continuous, at least $0$ and not $0$, so $w_j > 0$. The rule is exact for $1$, so $\sum_j |w_j| = \sum_j w_j = 1$, and condition 1 of @prop:omap-quadrature holds. A polynomial of degree $d$ is integrated exactly once $2n > d$, so condition 2 holds, and the Gauss rules converge.
2. Let $|f| \le C$. By the definition of the Riemann integral there are step functions $s \le f \le S$ with $\int_0^1 (S - s) < \varepsilon/2$. Near each of the finitely many jumps of $s$, replace $s$ on an interval of length $\eta$ by a linear piece that goes down to $-C$ and back. This gives a continuous $g \le s$ with $\int (s - g) < \varepsilon/4$ for small $\eta$. In the same way there is a continuous $h \ge S$ with $\int (h - S) < \varepsilon/4$. The weights are positive, so $Q_n g \le Q_n f \le Q_n h$. As $n \to \infty$, $Q_n g \to \int g > \int f - \varepsilon$ and $Q_n h \to \int h < \int f + \varepsilon$. So all the limit points of $Q_n f$ lie within $\varepsilon$ of $\int_0^1 f$, for each $\varepsilon > 0$.
:::
