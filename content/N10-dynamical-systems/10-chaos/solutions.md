---
title: Solutions
---

## Check yourself

::: answer chk:chao-definition
1. No. It is transitive, since every orbit is dense (@thm:orb-irrational-rotation), but it has no periodic points, and it is an isometry, so it has no sensitive dependence.
2. $T \circ T$ has four laps, each mapped onto $[0, 1]$ with the slope $\pm 4$, so it has one fixed point in each: $0$, $\frac25$, $\frac23$ and $\frac45$. The points $\frac25$ and $\frac45$ form a $2$-cycle.
3. The proof needs, for every $x$, a whole periodic orbit far from $x$, since it compares $p$ with $f^{m-k}(q)$ for an unknown $m - k$. Two different points of one orbit do not give this.
:::

::: answer chk:chao-entropy
1. The maximum over $i < n + 1$ includes the maximum over $i < n$. So an $(n, \varepsilon)$-separated set is $(n + 1, \varepsilon)$-separated.
2. $h(f) = 0$, since $d(f(x), f(y)) \le d(x, y)$ gives $d_n = d$ (@exr:chao-rotation-entropy).
3. $\log 3$, and $\log(1 + \sqrt3) = 1.005$, the logarithm of the Perron root of the matrix with rows $(1, 1, 1)$, $(1, 1, 1)$ and $(1, 1, 0)$, whose characteristic polynomial is $-x (x^2 - 2x - 2)$.
:::

::: answer chk:chao-interval-entropy
1. Both maps are monotone, so $\ell(f^n) = 1$ and $h(f) = 0$ for each.
2. $\ell(f^n) \le 3^n$, so $h(f) \le \log 3$.
3. The $3$-cycle attracts almost every orbit, but the entropy counts all orbits. A point of period $3$ forces points of all periods (@thm:logi-sharkovskii), and $3$ is not a power of $2$. The orbits that do not go to the cycle form a Cantor set, and they separate.
:::

::: answer chk:chao-lyapunov
1. $\lambda(p_\mu) = \log |f_\mu'(p_\mu)| = \log |2 - \mu|$, which is $0$ for $\mu = 1$ and $\mu = 3$.
2. $\log 3$ and $-\log 2$, for the vectors $(1, 0)$ and $(0, 1)$.
3. The exponents of interest belong to the attractor. A transient lets the orbit reach it, and it keeps the start from biasing the average.
:::

::: answer chk:chao-attractors
1. $\bigcap_n [-2^{-n}, 2^{-n}] = \{ 0 \}$. For $f(x) = 2x/(1 + x^2)$, $f([-2, 2]) = [-1, 1]$ and $f([-1, 1]) = [-1, 1]$, so the attracting set is $[-1, 1]$. It contains the repelling fixed point $0$ and the attracting fixed points $\pm 1$.
2. See @exr:chao-henon-basics: the inverse is $(x, y) \mapsto (y/b, \, x - 1 + a y^2/b^2)$, and both maps are continuous.
3. If $f(K)$ lies in the interior of $K$, then $f$ maps a neighbourhood of $K$ into $K$, and the points of the neighbourhood approach the attracting set. For the identity $f(K) = K$, and no point outside $K$ approaches $K$.
:::

::: answer chk:chao-shadowing
1. $\lambda u^u_k - e^u_k = \sum_{j \ge 0} \lambda^{-j} e^u_{k+j} - e^u_k = \sum_{j \ge 0} \lambda^{-(j+1)} e^u_{k+1+j} = u^u_{k+1}$, and $\lambda^{-1} u^s_k - e^s_k = -\sum_{j \ge 0} \lambda^{-j} e^s_{k-j} = u^s_{k+1}$.
2. $u^s_k = 0$ and $u^u_k = \delta/(\lambda - 1)$, so $\tilde x_k = \tilde y_k + \frac{\delta}{\lambda - 1} e_u$ and $|u_k| = 0.618\,\delta$.
3. Along $e_u$ the map multiplies by $\lambda > 1$. Run forwards from a fixed $u^u_0$, the errors would be multiplied by $\lambda$ at each step and grow. Run backwards they are divided by $\lambda$, and the series converges.
:::

::: answer chk:chao-dimension
1. $1$ and $2$. The points $1, \frac12, \ldots, \frac1k$ are at least $\varepsilon$ apart and need $k$ boxes, and $[0, \frac1k]$ needs about $k$ more. So $N(\varepsilon) \approx 2k$ and $\log N / \log(1/\varepsilon) \to \frac12$.
2. $D_{KY} = 2 + 0.5/2 = 2.25$. For the cat map $\lambda_1 + \lambda_2 = 0$, so $j = 2$ and $D_{KY} = 2$.
3. The images tile $[0, 1]$, so the attractor is $[0, 1]$, of dimension $1 = \log 4 / \log 4$.
:::

## Exercises

::: solution exr:chao-tripling-exponent
1. $E'(x) = 3$ at every point, so each term of @eq:chao-mean-log is $\log 3$.
2. $E$ triples distances less than $\frac16$. The $3^n \cdot 2$ points $j/(2 \cdot 3^n)$ are $(n, \frac16)$-separated, since a distance of at least $1/(2 \cdot 3^n)$ reaches $\frac16$ after at most $n - 1$ triplings. Conversely, for $\varepsilon \le \frac16$, points within $\varepsilon 3^{1-n}$ stay within $\varepsilon$ for $n$ steps, so $r(n, \varepsilon) \le 3^{n-1}/\varepsilon + 1$. So $h(E) = \log 3$.
:::

::: solution exr:chao-rotation-entropy
1. $|f^i(x) - f^i(y)| = 2^{-i} |x - y| \le |x - y|$, so $d_n = d$, and as in @prop:chao-rotation $s(n, \varepsilon) = s(1, \varepsilon) \le 1/\varepsilon + 1$.
2. The same: $d(f^i x, f^i y) \le d(x, y)$ gives $d_n = d$.
:::

::: solution exr:chao-identity
1. Every point is fixed, so the periodic points are dense. The identity is not transitive, since $f^n(U) = U$ misses a disjoint $V$, and $d_n = d$ rules out sensitive dependence.
2. Every point has period $3$, so the periodic points are dense. A small arc $U$ has the images $U$, $U + \frac13$ and $U + \frac23$, which miss most open arcs, so $R_{1/3}$ is not transitive. It is an isometry, so it is not sensitive.
3. It has sensitive dependence with any $\delta$, since $|2^n x - 2^n y| = 2^n |x - y|$. Its only periodic point is $0$, and an orbit never returns to an open set that it has left, so it satisfies neither of the other conditions.
:::

::: solution exr:chao-exponent-periodic
1. $T$ has the fixed points $0$ and $\frac23$, both with $|T'| = 2$ and the exponent $\log 2$. $L$ has $0$ with $L'(0) = 4$, the exponent $\log 4$, and $\frac34$ with $L'(\frac34) = -2$, the exponent $\log 2$.
2. $p_\mu = 0.6875$ and $f_\mu'(p_\mu) = 2 - \mu = -1.2$, so $\lambda = \log 1.2 = 0.182 > 0$, and $p_\mu$ repels.
3. One term of each period of @eq:chao-mean-log is $\log |f_\mu'(\frac12)| = \log 0 = -\infty$.
:::

::: solution exr:chao-doubling-devaney
1. $D^n(x) = 2^n x \bmod 1$ is the map $x \mapsto 2^n x - j$ on the arc, which goes onto $[0, 1]$.
2. Every open set $U$ contains such an arc for $n$ large, so $D^n(U)$ is the whole circle and meets every $V$. The periodic points $k/(2^n - 1)$ are dense by @prop:orb-doubling-periodic, and the circle is infinite, so @thm:chao-banks gives sensitive dependence.
3. $\delta = \frac14$ works: a point $y \ne x$ within $\varepsilon$ has $d(D^n x, D^n y) = 2^n d(x, y)$ as long as this is below $\frac14$, so the distance passes $\frac14$ at some $n$.
:::

::: solution exr:chao-tent-laps
1. $T^n$ is linear with the slope $\pm 2^n$ on each of the $2^n$ intervals $[j 2^{-n}, (j + 1) 2^{-n}]$, and the slopes alternate in sign.
2. $f$ maps $[0, 1]$ into $[0, f(c)] \subseteq [0, c]$, where $f$ increases. So $f^{n-1}$ increases on $[0, f(c)]$, and $f^n = f^{n-1} \circ f$ has the same two laps as $f$. Then $h(f) = 0$ by @thm:chao-misiurewicz-szlenk. For $f_\mu$, $f_\mu(\frac12) = \mu/4 \le \frac12$ means $\mu \le 2$.
3. The table starts as $[0, 1] \mapsto 1$. Since $\frac12$ is inside and $f_4([0, \frac12]) = f_4([\frac12, 1]) = [0, 1]$, step 1 gives the table $[0, 1] \mapsto 2$. Steps 2 and 3 give $[0, 1] \mapsto 4$ and $[0, 1] \mapsto 8$, so $\ell_1, \ell_2, \ell_3 = 2, 4, 8$.
:::

::: solution exr:chao-two-cycle-exponent
1. The exponent of a $2$-cycle is $\frac12 \log |(f^2)'(q_1)|$, and $(f^2)'(q_1) = 5 - (\mu - 1)^2 = 4 + 2\mu - \mu^2$.
2. The multiplier is $1$ at $\mu = 3$ and $-1$ at $\mu = 1 + \sqrt6$, so the exponent is $0$ there. It is $-\infty$ where the multiplier is $0$, at $\mu = 1 + \sqrt5$.
3. In the figure the exponent falls from $0$ at $\mu = 3$ to a downward spike at $3.236$ and rises back to $0$ at $3.449$.
:::

::: solution exr:chao-middle-half
1. $f_1([0, 1]) \cup f_2([0, 1]) = [0, \frac14] \cup [\frac34, 1]$, the first stage, and applying $H$ to the $k$-th stage gives the next. So $H^k([0, 1])$ is the $k$-th stage, and its limit $C_{1/4}$ is the attractor by @thm:cmap-hutchinson.
2. The $k$-th stage is $2^k$ intervals of length $4^{-k}$, separated by gaps of length at least $2 \cdot 4^{-k}$. As in @prop:chao-box-cantor, $2^{k-1} \le N(4^{-k}) \le 2^k$, and $\log 2^k / \log 4^k = \frac12$.
:::

::: solution exr:chao-kaplan-yorke
1. The cat map: $2$. The Hénon map: $1 + 0.4195/1.6235 = 1.258$. The Lorenz system: $2 + 0.908/14.57 = 2.062$.
2. The partial sum $S_j = \lambda_1 + \cdots + \lambda_j$ is at least $0$, and $S_j + \lambda_{j+1} < 0$, so $0 \le S_j / |\lambda_{j+1}| < 1$.
3. $j = 1$, and $D_{KY} = 1 + \lambda_1/|\lambda_2|$ with $0 < \lambda_1 < |\lambda_2|$. Areas shrink at the rate $\lambda_1 + \lambda_2 < 0$, so the attractor has area $0$.
:::

::: solution exr:chao-henon-basics
1. From $X = 1 - a x^2 + y$ and $Y = b x$ we get $x = Y/b$ and $y = X - 1 + a Y^2/b^2$, so the inverse exists and is continuous.
2. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ has the determinant $-b$. The product of the diagonal entries of $R_1, \ldots, R_n$ is $|\det DH^n| = |b|^n$, so the two averages in @eq:chao-qr add up to $\log |b|$ exactly.
3. $x = 1 - a x^2 + bx$ gives $1.4 x^2 + 0.7 x - 1 = 0$, so $x = 0.6314$ or $x = -1.1314$, with $y = 0.3x$: the points $(0.6314, 0.1894)$ and $(-1.1314, -0.3394)$.
:::

::: solution exr:chao-lyapunov-compute
1. From $(0, 0)$ after $1000$ steps the first exponent is $0.4083, 0.4267, 0.4180, 0.4195$ for $n = 10^3, \ldots, 10^6$. It settles slowly, like $n^{-1/2}$, the rate of a random average. The sum differs from $\log 0.3$ only by rounding, below $10^{-13}$, by @exr:chao-henon-basics.
2. With $h = 0.01$ and $T = 1000$: $0.9053, -0.0008, -14.571$. With $h = 0.005$: $0.9019, -0.0012, -14.567$ for $T = 1000$ and $0.9080, -0.0001, -14.5745$ for $T = 4000$. Only the first decimal of $\lambda_1$ and two of $\lambda_3$ are stable. The sum is $-\frac{41}{3} = -13.6667$ to $10^{-5}$ with $h = 0.005$ and to $2 \cdot 10^{-4}$ with $h = 0.01$, much better, since the error of the sum comes only from the Runge-Kutta step.
3. $D_{KY} = 1.258$ for the Hénon map and $2.062$ for the Lorenz system. The box count $1.23$ is lower than $1.258$. Box counts approach their limit slowly, and @eq:chao-kaplan-yorke is a conjecture for this attractor.
:::

::: solution exr:chao-lean
```lean
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

/-- The map `x ↦ 2x` on the real line. -/
def dbl (x : ℝ) : ℝ := 2 * x

theorem dbl_hasDerivAt (x : ℝ) : HasDerivAt dbl 2 x := by
  show HasDerivAt (fun y : ℝ => 2 * y) 2 x
  simpa using (hasDerivAt_id' x).const_mul (2 : ℝ)

/-- At the fixed point `0`, by the chain rule along the orbit. -/
theorem dbl_iterate_hasDerivAt_zero (n : ℕ) : HasDerivAt dbl^[n] (2 ^ n) 0 :=
  HasDerivAt.iterate (hf := dbl_hasDerivAt 0) (hx := by simp [dbl]) (n := n)

theorem dbl_iterate (n : ℕ) : dbl^[n] = fun x => 2 ^ n * x := by
  induction n with
  | zero => funext x; simp
  | succ n ih =>
    funext x
    rw [Function.iterate_succ_apply', ih]
    simp only [dbl]
    ring

/-- At every point. -/
theorem dbl_iterate_hasDerivAt (n : ℕ) (x : ℝ) : HasDerivAt dbl^[n] (2 ^ n) x := by
  rw [dbl_iterate]
  simpa using (hasDerivAt_id' x).const_mul ((2 : ℝ) ^ n)
```

The file was checked against Mathlib. `HasDerivAt.iterate` needs a fixed point, since it multiplies the same derivative $n$ times; at other points the formula for the iterate does the work.
:::

::: solution exr:chao-banks-finite
1. Every point is periodic, and every set $\{ x \}$ is open. Since $f$ is one cycle, some $f^n$ maps $x$ to any given $y$, so $f$ is transitive. With $\varepsilon$ less than the least distance of two points, the only $y$ within $\varepsilon$ of $x$ is $x$, so there is no sensitive dependence. The proof fails at its first step: $X$ is finite, and there is only one periodic orbit.
2. $|2^n x - 2^n y| = 2^n |x - y|$ grows without bound. The map $\log$ conjugates it to $u \mapsto u + \log 2$ on $\mathbb{R}$, an isometry.
3. Let $h \colon X \to Y$ be a conjugacy from $f$ to $g$, and let $\delta$ work for $f$. The map $h^{-1}$ is uniformly continuous, so there is a $\delta' > 0$ with $d(h^{-1} u, h^{-1} v) < \delta$ when $d(u, v) < \delta'$. For $u \in Y$ and $\varepsilon > 0$, choose $\eta$ with $d(h x, h y) < \varepsilon$ when $d(x, y) < \eta$. Sensitivity of $f$ at $x = h^{-1}(u)$ with $\eta$ gives $y$ and $n$, and then $v = h(y)$ is within $\varepsilon$ of $u$ with $d(g^n u, g^n v) \ge \delta'$.
:::

::: solution exr:chao-entropy-power
1. Fix $m$ and write $n = qm + r$ with $0 \le r < m$. Then $a_n \le q a_m + a_r$ (with $a_0 = 0$), and $\limsup a_n/n \le a_m/m$. Taking the infimum over $m$ gives $\limsup a_n / n \le \inf a_m/m \le \liminf a_n/n$.
2. Write $g = f^k$, with the metrics $d^g_n$ and $d^f_n$. Since $d^g_n \le d^f_{nk}$, an $(n, \varepsilon)$-separated set of $g$ is $(nk, \varepsilon)$-separated for $f$, so $h(g) \le k h(f)$. Conversely, by uniform continuity there is an $\eta$ with $d(f^i x, f^i y) < \varepsilon$ for $i < k$ when $d(x, y) < \eta$. Then an $(n, \eta)$-spanning set of $g$ is $(nk, \varepsilon)$-spanning for $f$. With @eq:chao-r-s, $s_f(nk, 2\varepsilon) \le r_f(nk, \varepsilon) \le r_g(n, \eta) \le s_g(n, \eta)$, so $k h(f, 2\varepsilon) \le h(g, \eta) \le h(g)$.
3. $h(f_\mu^2) = 2 h(f_\mu)$ is a case of part 2, and $h(L^3) = 3 \log 2$.
:::

::: solution exr:chao-doubling-shadowing
1. Choose lifts as in @thm:chao-shadowing and let $e_k = 0$ for $k \ge N$. Then $2u_k - e_k = \sum_{j \ge 1} 2^{-j} e_{k+j} = u_{k+1}$, so $\tilde x_k = \tilde y_k + u_k$ satisfies $\tilde x_{k+1} = 2 \tilde x_k$, and $|u_k| \le \delta \sum_{j \ge 0} 2^{-(j+1)} = \delta$.
2. For a finite pseudo-orbit the shadow of part 1 has $|u_k| \le (1 - 2^{k-N}) \delta$, since $e_j = 0$ for $j \ge N$. A point within $2^{-N} \delta$ of $x_0$ moves at most $2^{k-N} \delta$ further from $y_k$ by the step $k \le N$. So it also $\delta$-shadows the pseudo-orbit, and the shadowing point is not unique. For $k \ge 0$, two shadowing points stay within $2\delta < \frac14$ of each other for ever, and $D$ doubles such distances, so they agree.
3. Doubling a binary floating point number and dropping the integer part is exact. So the program computes the true orbit of the stored number, a dyadic rational, which reaches $0$ after as many steps as it has binary digits. This orbit shadows itself, and it is not typical.
:::

::: solution exr:chao-entropy-factor
1. For $x \le \frac12$, $T(T x) = T(2x) = T(D x)$. For $x \ge \frac12$, $T(T x) = T(2 - 2x) = T(2x - 1) = T(D x)$, since $T(1 - y) = T(y)$. The map $T$ is continuous on the circle, as $T(0) = T(1)$, and onto.
2. $h(T) \le h(D) = \log 2$ by @thm:chao-entropy-conjugacy and @ex:chao-doubling-entropy.
3. $\pi(s) = \sum_i s_i 2^{-i-1}$ is continuous, onto, and $\pi \circ \sigma = D \circ \pi$, by @eq:orb-doubling-binary. It is not a conjugacy, since $\pi(0111\ldots) = \pi(1000\ldots)$.
:::

::: solution exr:chao-akm
1. A cover of $X$ by sets of $\mathcal{U}_m$ and one by sets of $\mathcal{U}_n$, pulled back by $f^m$, intersect to a cover by sets of $\mathcal{U}_{m+n}$, so $N(\mathcal{U}_{m+n}) \le N(\mathcal{U}_m) N(\mathcal{U}_n)$. Part 1 of @exr:chao-entropy-power applies to $\log N(\mathcal{U}_n)$.
2. Let $\mathcal{U}$ be a cover by open sets of diameter less than $\varepsilon$. Two points of an $(n, \varepsilon)$-separated set never lie in one set of $\mathcal{U}_n$, so $s(n, \varepsilon) \le N(\mathcal{U}_n)$. Conversely, let $\varepsilon$ be a Lebesgue number of $\mathcal{U}$. Each $d_n$-ball of radius $\frac\varepsilon3$ about a point of an $(n, \frac\varepsilon3)$-spanning set lies in a set of $\mathcal{U}_n$, so $N(\mathcal{U}_n) \le r(n, \frac\varepsilon3)$. Taking limits gives $h(f) = h_{AKM}(f)$.
3. A conjugacy $h$ maps the finite open covers of $X$ to those of $Y$, and $h(\mathcal{U}_n) = (h \mathcal{U})_n$.
:::

::: solution exr:chao-lorenz-paper
1. Let $x_0, \ldots, x_{p-1}$ be a cycle. By the chain rule with one-sided derivatives at the corners, $|(g^p)'| > 1$ on each side of $x_0$, so nearby points move away, and the cycle repels. Every cycle of the Lorenz map then repels, which suggests that the solutions on the attractor are not periodic, as Lorenz argued.
2. From $(1, 1, 1)$ the coordinate $x$ of the Euler solution differs from that of the Runge-Kutta solution by more than $1$ already at $t = 0.23$, in the fast first swing. The method of Heun, of order two like Lorenz's, stays within $1$ up to $t = 10.5$. Each step makes an error, and the errors grow like perturbations of the start, at the rate $\lambda_1$.
3. A computed solution is a pseudo-orbit of the time-$0.01$ map with small errors. If shadowing held, it would be close to a true solution, and the shape of the attractor would be right. The Lorenz attractor contains the equilibrium at the origin and is not a hyperbolic set, so @thm:chao-shadowing and Bowen's lemma do not apply directly.
:::
