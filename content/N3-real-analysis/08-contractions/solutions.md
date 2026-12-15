---
title: Solutions
---

## Check yourself

::: answer chk:cmap-banach
1. Yes, with $L = \tfrac12$, since $|f(x) - f(y)| = \tfrac12 |x - y|$. The fixed point is $2$, and $f^n(0) = 2 - 2^{1-n}$.
2. On $[0, \tfrac13]$ the map has its values in $[0, \tfrac19]$, and $|x^2 - y^2| = (x + y) |x - y| \le \tfrac23 |x - y|$. So it is a contraction with $L = \tfrac23$. On $[0, 1]$ it is not, since it has the two fixed points $0$ and $1$.
3. By @eq:cmap-distance-bound the distance is at most $10^{-3}/(1 - \tfrac12) = 2 \cdot 10^{-3}$.
:::

::: answer chk:cmap-linear
1. Here $T^2 = 0$, so the series is $I + T$, with the rows $(1, a)$ and $(0, 1)$. It converges for each $a$, and $(I - T)(I + T) = I - T^2 = I$.
2. Yes: in each row the diagonal entry $3$ exceeds the sum $2$ of the other entries. The constant is $L = \tfrac23$.
3. The difference is $\sum_{k \ge 2} T^k$, with the norm at most $\sum_{k \ge 2} 2^{-k} = \tfrac12$.
:::

::: answer chk:cmap-integral-equations
1. Here $\lambda = \tfrac12$ and $|k| \le 1$ on $[0, 1]^2$. So $\lVert \lambda K \rVert \le \tfrac12$, and the map $f \mapsto x + \lambda K f$ is a contraction of the Banach space $C[0, 1]$ with the constant $\tfrac12$.
2. The iterates are $f_1 = 1 + t$ and $f_2 = 1 + t + t^2/2$. They are the partial sums of the exponential series, and the solution is $e^t$.
3. By induction $V^n 1 = t^n/n!$, so $\lVert V^n \rVert \ge 1/n!$. The bound @eq:cmap-volterra-bound with $M = 1$ gives $\lVert V^n \rVert \le 1/n!$, so $\lVert V^n \rVert = 1/n!$.
:::

::: answer chk:cmap-picard
1. Since $|\partial f/\partial y| = |t \cos y| \le 2$, the mean value theorem gives $L = 2$. The function $f$ is continuous, so @thm:cmap-picard-lindelof gives exactly one solution on $[0, 2]$.
2. For the max norm it is not a contraction: with $y = 1$ and $z = 0$, $\Phi y - \Phi z = t$, whose norm is $3$. For $\lVert \cdot \rVert_2$ it is a contraction with the constant $\tfrac12$, since $K = 2 = 2L$.
3. For $y = e^t$ on $[0, 1]$, $e^{-t} y(t) = 1$, so $\lVert y \rVert_1 = 1$. For $y = t$ on $[0, 2]$, the maximum of $t e^{-t}$ is at $t = 1$, so $\lVert y \rVert_1 = 1/e$.
:::

::: answer chk:cmap-parameters
1. The map $f(x, \mu) = \tfrac12 \cos x + \mu$ is a contraction in $x$ with $L = \tfrac12$, and $|f(x, \mu) - f(x, \nu)| = |\mu - \nu|$. By @prop:cmap-parameter with $M = 1$, $p$ is Lipschitz with the constant $1/(1 - \tfrac12) = 2$.
2. Here $f = g$, so $\varepsilon = 0$, and $L = 1$ since $|\cos| \le 1$. @thm:cmap-dependence gives $|y(t) - z(t)| \le 10^{-3} e^5 \approx 0.148$.
3. Condition 1 fails, since no $L < 1$ works for all $\mu$: for $\mu = 1$ the map is the identity. The fixed point is $0$ for $\mu < 1$, while each point is fixed for $\mu = 1$.
:::

::: answer chk:cmap-fractals
1. The point $1$ has the distance $1$ from $\{ 0 \}$, so $d_H(\{ 0 \}, [0, 1]) = 1$. In the same way the point $2$ gives $d_H([0, 1], [0, 2]) = 1$.
2. The interval $[0, 1]$, since $[0, \tfrac12] \cup [\tfrac12, 1] = [0, 1]$ and the attractor is unique.
3. The map $\tfrac12 (x + v_i)$ fixes the corner $v_i$. Let $x \in F$. Then $f_i^n(x) \in F$ for each $n$, and $f_i^n(x) \to v_i$ by @thm:cmap-banach. Since $F$ is closed, $v_i \in F$.
:::

::: answer chk:cmap-beyond
1. The condition holds, since $|f'(x)| = x/\sqrt{x^2 + 1} < 1$. But $f(10) = \sqrt{101} > 10$, so $f$ does not map $[0, 10]$ into itself.
2. Let $f(x) = 4x^3 - 6x^2 + 3x$. Then $f'(x) = 3(2x - 1)^2 \ge 0$, $f(0) = 0$ and $f(1) = 1$, so $f$ maps $[0, 1]$ into itself. Its fixed points are the roots of $2x(2x - 1)(x - 1)$, which are $0$, $\tfrac12$ and $1$.
3. No. A rotation of the circle by an angle that is not a multiple of $2\pi$ has no fixed point.
:::

## Exercises

::: solution exr:cmap-constants
1. A contraction with $L = \tfrac12$, since $|\sin x - \sin y| \le |x - y|$. The fixed point is $p \approx 1.4987$.
2. On $[0, \infty)$, $|f(x) - f(y)| = |x - y|/((1 + x)(1 + y))$, and the ratio tends to $1$ as $x, y \to 0$, so no $L < 1$ works. The map sends $[\tfrac12, 1]$ into $[\tfrac12, \tfrac23]$, and there the ratio is at most $\tfrac49$. The fixed point is $(\sqrt5 - 1)/2 \approx 0.618$.
3. A contraction with $L = \tfrac12$, since $|f(x, y) - f(x', y')| = \max(|y - y'|/2, \, |x - x'|/3)$. The fixed point solves $x = y/2$ and $y = x/3 + 1$, so it is $(\tfrac35, \tfrac65)$.
4. On $[1, \infty)$, $|\sqrt x - \sqrt y| = |x - y|/(\sqrt x + \sqrt y) \le \tfrac12 |x - y|$, and the fixed point is $1$. On $[0, 1]$ the map has the two fixed points $0$ and $1$, so it is not a contraction.
:::

::: solution exr:cmap-cosine
1. The values are $x_1 = 1$, $x_2 = 0.5403$, $x_3 = 0.8576$, $x_4 = 0.6543$ and $x_5 = 0.7935$.
2. Here $d(x_0, x_1) = 1$ and $L = \sin 1 \approx 0.8415$. The bound $L^n/(1 - L) \le 10^{-6}$ needs $n \ge 90.7$, so $n = 91$.
3. The bound $L \, |x_{n-1} - x_n|/(1 - L) \le 10^{-6}$ first holds for $n = 40$, with $x_{40} = 0.7390851$. The a posteriori bound needs fewer than half the steps.
:::

::: solution exr:cmap-neumann-matrix
1. For $k = 1$ this is $T$. If it holds for $k$, then $T^{k+1} = T^k T$ has the upper right entry $a^k b + k a^{k-1} b \, a = (k + 1) a^k b$.
2. The sums are $\sum a^k = 1/(1 - a)$ and $\sum k a^{k-1} b = b/(1 - a)^2$. So the sum has the rows $(1/(1 - a), \, b/(1 - a)^2)$ and $(0, 1/(1 - a))$. The product with $I - T$, which has the rows $(1 - a, -b)$ and $(0, 1 - a)$, is $I$.
3. The norm for the max norm is the largest row sum, $\tfrac12 + 4 > 1$. But $\lVert T^k \rVert = 2^{-k} + 8k \, 2^{-k}$, and this series converges. So the first hypothesis $\sum \lVert T^k \rVert < \infty$ holds, and $(I - T)^{-1}$ has the rows $(2, 16)$ and $(0, 2)$.
:::

::: solution exr:cmap-jacobi-practice
1. The row sums of the other entries, divided by the diagonal entries, are $\tfrac24$, $\tfrac35$ and $\tfrac36$, so $L = \tfrac35$.
2. The steps give $x_1 = (1.5, 1.6, 1.5)$, $x_2 = (0.725, 0.7, 0.7167)$ and $x_3 = (1.1458, 1.1683, 1.1458)$. The a priori bound is $L^3 \cdot 1.6/(1 - L) = 0.864$, the a posteriori bound is $1.5 \cdot 0.4683 = 0.702$, and the true error is $0.168$.
3. The steps give $(1.5, 1.3, 0.8167)$, $(0.9708, 1.0792, 0.9785)$ and $(0.9856, 1.0115, 0.9986)$, with the error $0.0144$.
4. Let the step send $x$ to $u$ and $x'$ to $u'$, and let $e = x - x'$ and $e' = u - u'$. Then $a_{ii} e'_i = -\sum_{j < i} a_{ij} e'_j - \sum_{j > i} a_{ij} e_j$. Assume $|e'_j| \le L \lVert e \rVert$ for $j < i$. Since $L < 1$, each term is at most $|a_{ij}| \, \lVert e \rVert$, so $|e'_i| \le \lVert e \rVert \sum_{j \ne i} |a_{ij}|/|a_{ii}| \le L \lVert e \rVert$. By induction on $i$, $\lVert e' \rVert \le L \lVert e \rVert$.
:::

::: solution exr:cmap-a-posteriori
1. By the triangle inequality, $d(x_n, x_{n+1}) \le d(x_n, p) + d(p, f(x_n)) \le (1 + L) \, d(x_n, p)$.
2. By induction, $d(x_{n-1}, x_n) \le L^{n-1} d(x_0, x_1)$. Multiply by $L/(1 - L)$.
3. Here $p = 0$ and $d(x_n, p) = L^n$. The a priori bound is $L^n (1 - L)/(1 - L) = L^n$, and the a posteriori bound is $L (L^{n-1} - L^n)/(1 - L) = L^n$. Both are exact. The lower bound of part 1 is $L^n (1 - L)/(1 + L)$, which is smaller.
:::

::: solution exr:cmap-volterra-sine
1. Let $V f(t) = \int_0^t (t - s) f(s) \, ds$. For $f(s) = s^k$, $V f(t) = t^{k+2}/((k + 1)(k + 2))$. So $f_1 = t$, $f_2 = t - t^3/6$ and $f_3 = t - t^3/6 + t^5/120$.
2. The iterates are the partial sums of the series of $\sin t$. Integration by parts gives $\int_0^t (t - s) \sin s \, ds = t - \sin t$, so $f = \sin$ solves the equation. By @thm:cmap-volterra it is the only solution.
3. The derivative of $\int_0^t (t - s) f(s) \, ds$ is $\int_0^t f(s) \, ds$, by @thm:ftc-first. So a solution satisfies $f(0) = 0$, $f'(t) = 1 - \int_0^t f$ and $f'' = -f$. Conversely, if $f'' = -f$ with these initial values, then $f' = 1 - \int_0^t f$, and one more integration, with the integration by parts above, gives the equation.
:::

::: solution exr:cmap-segment-square
1. Each point of $S$ lies in $Q$, and the point $(x, 1)$ has the distance $1$ from $S$, so $d_H(S, Q) = 1$. The corners $(0, 1)$ and $(1, 1)$ have the distance $1$ from $S$, and each point of $S$ lies within $\tfrac12$ of a corner, so $d_H(S, V) = 1$. The centre of $Q$ has the distance $\sqrt2/2$ from $V$, and no point of $Q$ is farther, so $d_H(V, Q) = \sqrt2/2$.
2. The centre has the distance $\tfrac12$ from the boundary, and no point is farther. So the distance is $\tfrac12$.
3. Let $\delta = d_H(A, B)$. Then $d(a, B) \le \delta$ for each $a \in A$, so $A \subseteq B_\delta$, and in the same way $B \subseteq A_\delta$. If $A \subseteq B_\varepsilon$ and $B \subseteq A_\varepsilon$, then each $d(a, B)$ and each $d(b, A)$ is at most $\varepsilon$, so $\delta \le \varepsilon$.
:::

::: solution exr:cmap-no-fixed-point
1. For $x \ge 1$, $f(x) > x \ge 1$. Also $f(x) - f(y) = (x - y)(1 - 1/(xy))$. For $x \ne y$ in $X$, $xy > 1$, so the factor lies in $(0, 1)$.
2. A fixed point would satisfy $1/x = 0$. The ratio $1 - 1/(xy)$ tends to $1$ as $x, y \to \infty$, so $f$ has no contraction constant $L < 1$, as @thm:cmap-banach needs. The space $X$ is complete and not compact, so @prop:cmap-edelstein does not apply either.
3. Here $x_{n+1}^2 = x_n^2 + 2 + 1/x_n^2 \ge x_n^2 + 2$, and $x_0^2 = 1$. By induction $x_n^2 \ge 2n + 1$.
:::

::: solution exr:cmap-grid-constant
1. Let $c = e^{K t_{j-1}}$ and $u = Kh$. The trapezoidal rule gives $\tfrac{h}{2} c (1 + e^u)$, and the integral is $c (e^u - 1)/K$. The ratio is $\tfrac{u}{2} (e^u + 1)/(e^u - 1) = \tfrac{u}{2} \coth(\tfrac{u}{2})$, and $u/2 = Lh$.
2. Let $\delta = \lVert y - y' \rVert_K$, so $|y_j - y'_j| \le \delta e^{K(t_j - a)}$. By @eq:cmap-lipschitz,
$$ |z_i - z'_i| \le L \delta \sum_{j=1}^{i} \tfrac{h}{2} \big( e^{K(t_{j-1} - a)} + e^{K(t_j - a)} \big) = L \delta \, Lh \coth(Lh) \, \frac{e^{K(t_i - a)} - 1}{K} , $$
by part 1 on each cell. Multiply by $e^{-K(t_i - a)}$ and use $L/K = \tfrac12$.
3. As $x \to 0$, $x \coth x = x \cosh x/\sinh x \to 1$, so $q \to \tfrac12$. The function $x \coth x$ increases on $(0, \infty)$, and $\tfrac12 \coth \tfrac12 \approx 1.082$. So $q \le 0.541$ for $Lh \le \tfrac12$.
:::

::: solution exr:cmap-ode-dependence
1. The set $[a, b] \times P$ is compact, and the map $(t, \mu) \mapsto f(t, y(t), \mu)$ is continuous on it, so it is uniformly continuous. So for $\varepsilon > 0$ there is a $\delta > 0$ with $|f(t, y(t), \mu) - f(t, y(t), \nu)| \le \varepsilon$ for all $t$ when $d(\mu, \nu) < \delta$. Then $\lVert \Phi_\mu y - \Phi_\nu y \rVert_\infty \le (b - a) \varepsilon$.
2. Let $X = C([a, b], \mathbb{R}^n)$ with the norm $\lVert \cdot \rVert_K$ for $K = 2L$. By the proof of @thm:cmap-picard-lindelof, each $\Phi_\mu$ is a contraction with the constant $\tfrac12$. Since $\lVert \cdot \rVert_K \le \lVert \cdot \rVert_\infty$, part 1 gives condition 2 of @prop:cmap-parameter. So $\mu \mapsto y_\mu$ is continuous for $\lVert \cdot \rVert_K$, and by @eq:cmap-weighted-equivalent also for the max norm.
3. The difference $f(t, x, \mu) - f(t, x, \nu) = (\mu - \nu) x$ is not bounded in $x$, so no $\varepsilon$ exists. The solutions are $e^{\mu t}$, and by the mean value theorem in $\mu$, $|e^{\mu t} - e^{\nu t}| \le |\mu - \nu| \, t e^t$.
:::

::: solution exr:cmap-ifs-compute
1. The package `examples/N3/ifs` contains both algorithms, with the Sierpiński triangle and the fern of Barnsley.
2. From the full grid of $2^k \times 2^k$ pixels the iteration stops at $3^k$ pixels: $27$ after $4$ steps for $k = 3$, $729$ after $7$ steps for $k = 6$ and $6561$ after $9$ steps for $k = 8$. From one pixel at a corner, on the grid with $k = 6$, it ends at the same $729$ pixels.
3. With $100000$ points of the chaos game, of which the first $20$ are dropped, the points mark $8521$ pixels. The set iteration from these pixels stops after $17$ steps at $8980$ pixels. The chaos game visits the thin parts of the fern rarely, and the set iteration fills them in.
:::

::: solution exr:cmap-lean
The variables declare a nonempty complete metric space $X$.

```lean
open Function

variable {X : Type*} [MetricSpace X] [CompleteSpace X] [Nonempty X]
  {K : NNReal} {f : X → X}

example (hf : ContractingWith K f) : IsFixedPt f (ContractingWith.fixedPoint f hf) :=
  hf.fixedPoint_isFixedPt

example (hf : ContractingWith K f) {x : X} (hx : IsFixedPt f x) :
    x = ContractingWith.fixedPoint f hf :=
  hf.fixedPoint_unique hx

example (hf : ContractingWith K f) (x : X) (n : ℕ) :
    dist (f^[n] x) (ContractingWith.fixedPoint f hf) ≤ dist x (f x) * (K : ℝ) ^ n / (1 - K) :=
  hf.apriori_dist_iterate_fixedPoint_le x n

example [CompleteSpace (Set.Icc (0 : ℝ) 1)] [Nonempty (Set.Icc (0 : ℝ) 1)]
    (g : Set.Icc (0 : ℝ) 1 → Set.Icc (0 : ℝ) 1) (hg : ∀ x, (g x : ℝ) = Real.cos x)
    (hc : ContractingWith K g) :
    ∃! p : Set.Icc (0 : ℝ) 1, Real.cos p = p := by
  refine ⟨ContractingWith.fixedPoint g hc, ?_, fun q hq => ?_⟩
  · rw [← hg]
    exact congrArg Subtype.val hc.fixedPoint_isFixedPt
  · exact hc.fixedPoint_unique (Subtype.ext ((hg q).trans hq))

example {R : Type*} [NormedRing R] [CompleteSpace R] (x : R) (h : ‖x‖ < 1) :
    (1 - x) * ∑' k : ℕ, x ^ k = 1 :=
  mul_neg_geom_series x h
```

The set $[0, 1]$ is closed in $\mathbb{R}$, so the subtype is complete, and it is nonempty. The example takes these two facts as instance arguments, and `isClosed_Icc.completeSpace_coe` proves the first. The constant $K = \sin 1$ comes from the mean value theorem, as in @exr:cmap-cosine.
:::

::: solution exr:cmap-power-contraction
1. Let $g = f^m$ and let $p$ be its fixed point. Then $g(f(p)) = f(g(p)) = f(p)$, so $f(p)$ is a fixed point of $g$, and $f(p) = p$. Each fixed point of $f$ is a fixed point of $g$, so $p$ is the only one.
2. For $r = 0, \dots, m - 1$, the sequence $f^{km + r}(x_0) = g^k(f^r(x_0))$ tends to $p$ as $k \to \infty$. These $m$ sequences together contain all the iterates, so $f^n(x_0) \to p$.
3. By induction on $k$, $|\Phi^k y(t) - \Phi^k z(t)| \le \dfrac{L^k (t - a)^k}{k!} \lVert y - z \rVert_\infty$. The step from $k$ to $k + 1$ inserts this bound into @eq:cmap-picard-difference and integrates. Since $c^m/m! \to 0$, the map $\Phi^m$ is a contraction for some $m$, and parts 1 and 2 give the theorem.
:::

::: solution exr:cmap-attractor-points
1. A composition of $k$ maps with the constants $L_i \le L$ has the constant $L^k$. The map $f_w$ sends $F$ into $F$, and $F$ is complete, so $f_w$ has a fixed point in $F$. It is the fixed point $p_w$ in $X$, by uniqueness.
2. Since $F = H^k(F)$, $F$ is the union of the sets $f_w(F)$ over the words of length $k$. Each $f_w$ multiplies distances by at most $L^k$.
3. All $p_w$ lie in the closed set $F$, so their closure lies in $F$. Let $x \in F$ and $k \ge 1$. By part 2, $x \in f_w(F)$ for a word $w$ of length $k$. Also $p_w = f_w(p_w) \in f_w(F)$, so $d(x, p_w) \le L^k \operatorname{diam} F$. This tends to $0$.
4. For the word $d_1 \cdots d_k$ in the digits $0$ and $1$, $f_w(x) = 0.d_1 \cdots d_k + 2^{-k} x$ in base $2$. So $p_w$ is the number whose binary digits repeat $d_1 \cdots d_k$ for ever. These numbers are dense in the attractor $[0, 1]$.
:::

::: solution exr:cmap-cantor-ifs
1. The map $f_1$ moves the ternary digits one place to the right and puts $0$ in front, and $f_2$ puts $2$ in front. So $f_1(C) \cup f_2(C)$ is the set of the numbers with all digits $0$ or $2$, which is $C$ by @prop:cpt-cantor-digits. Since the attractor is unique, it is $C$.
2. The step @eq:cpt-cantor-step says $C_{n+1} = H(C_n)$, and $C_0 = [0, 1]$. @thm:cmap-hutchinson gives $d_H(C_n, C) \le 3^{-n} d_H([0, 1], C)$, and $d_H([0, 1], C) = \tfrac16$. This gives $\tfrac16 3^{-n}$, better than the bound $\tfrac12 3^{-n}$ of @ex:cmap-hausdorff-cantor.
3. The attractor is the set of the numbers $\sum_k a_k 4^{-k}$ with each $a_k \in \{ 0, 3 \}$, as in part 1. It is the set $D$ of @exr:cpt-box-dimension, since the step of $D_n$ to $D_{n+1}$ is the operator $H$ of this system.
:::

::: solution exr:cmap-edelstein-iterates
1. If $x_n \ne p$, then $d(x_{n+1}, p) = d(f(x_n), f(p)) < d(x_n, p)$. If $x_n = p$, all later terms are $0$.
2. The space is compact, so a subsequence $x_{n_k}$ converges to some $q$. Then $d(q, p) = \lim d(x_{n_k}, p) = r$. The map $f$ is continuous, so $x_{n_k + 1} \to f(q)$, and $d(f(q), p) = \lim d(x_{n_k + 1}, p) = r$.
3. If $r > 0$, then $q \ne p$, and $d(f(q), p) = d(f(q), f(p)) < d(q, p) = r$. This contradicts part 2, so $r = 0$.
4. By the mean value theorem, $(\sin x - \sin y)/(x - y) = \cos \xi$ for a $\xi$ between $x$ and $y$. As $x, y \to 0$ this ratio tends to $1$.
:::

::: solution exr:cmap-bielecki
1. Let $|f| \le R$. The function $k$ is uniformly continuous on the compact set $\Delta \times [-R, R]$. For $t < t'$,
$$ Ff(t') - Ff(t) = g(t') - g(t) + \int_a^t \big( k(t', s, f(s)) - k(t, s, f(s)) \big) ds + \int_t^{t'} k(t', s, f(s)) \, ds , $$
and each term is small when $t' - t$ is small.
2. Let $\delta = \lVert f - h \rVert_K$. Then
$$ |Ff(t) - Fh(t)| \le L \int_a^t |f(s) - h(s)| \, ds \le L \delta \int_a^t e^{K(s - a)} \, ds \le \frac{L}{K} \delta e^{K(t - a)} . $$
So $\lVert Ff - Fh \rVert_K \le \tfrac12 \delta$. The space $C[a, b]$ with $\lVert \cdot \rVert_K$ is complete, and @thm:cmap-banach gives exactly one solution.
3. Here $k(t, s, u) = e^{s - t} \arctan u$ and $g(t) = t$. Since $|\arctan u - \arctan v| \le |u - v|$ and $e^{s - t} \le 1$ on $\Delta$, part 2 applies with $L = 1$.
4. Take $g = y_0$ and $k(t, s, u) = f(s, u)$, which does not depend on $t$. Then the equation is @eq:cmap-ivp-integral.
:::

::: solution exr:cmap-self-similar
1. The function $\varphi(s) = \sum r_i^s$ is continuous and strictly decreasing on $[0, \infty)$, with $\varphi(0) = m \ge 1$ and $\varphi(s) \to 0$. So it takes the value $1$ at exactly one point.
2. For the Cantor set, $2 \cdot 3^{-s} = 1$ gives $s = \log 2/\log 3 \approx 0.631$. For the Sierpiński triangle, $3 \cdot 2^{-s} = 1$ gives $s = \log 3/\log 2 \approx 1.585$. For the curve of Koch, $s = \log 4/\log 3 \approx 1.262$. For the ratios $\tfrac12$ and $\tfrac14$, let $u = 2^{-s}$. Then $u + u^2 = 1$, so $u = (\sqrt5 - 1)/2$ and $s = \log((1 + \sqrt5)/2)/\log 2 \approx 0.694$.
3. The $3^k$ triangles $f_w(T)$ for the words of length $k$ cover $F$, where $T$ is the triangle with the three corners. Each lies in a square of side $2^{-k}$, so $N(2^{-k}) \le 3^k$. The $3^k$ points $f_w(0)$ lie in $F$ and are distinct points of the grid of the multiples of $2^{-k}$. A square of side $2^{-k}$ contains at most $4$ points of this grid, so $N(2^{-k}) \ge 3^k/4$. Then $\log N(2^{-k})/\log 2^k \to \log 3/\log 2$, and the argument of @exr:cpt-box-dimension extends this to all $s \to 0$.
4. Here $3 \cdot 2^{-s} = 1$, so $s = \log 3/\log 2 > 1$. The attractor is $[0, 1]$, since $H([0, 1]) = [0, \tfrac12] \cup [\tfrac14, \tfrac34] \cup [\tfrac12, 1] = [0, 1]$, and its box-counting dimension is $1$. The images overlap, so the copies count some points more than once. Hutchinson proved that the two dimensions agree when an open set $U$ has disjoint images $f_i(U)$ inside $U$ [@hutchinson1981].
:::
