---
title: Solutions
---

## Check yourself

::: answer chk:bv-variation
1. The function decreases from $1$ to $0$ on $[-1, 0]$ and increases from $0$ to $4$ on $[0, 2]$. By @prop:bv-additive, $V_{-1}^{2}(f) = 1 + 4 = 5$.
2. Each partition gives $V(f, P) = 1$, so $V_0^2(f) = 1$. For $g$, a partition that contains $1$ gives $|3 - 0| + |1 - 3| = 5$. Adding the point $1$ does not make $V(g, P)$ smaller, so $V_0^2(g) = 5$.
3. If $f$ is constant, each sum is $0$. If $V_a^b(f) = 0$, the partition $\{a, x, b\}$ gives $|f(x) - f(a)| \le 0$ for each $x$.
:::

::: answer chk:bv-jordan
1. The function falls by $2$ on $[0, \pi]$ and rises by $2$ on $[\pi, 2\pi]$. So $v = 1 - \cos x$ on $[0, \pi]$ and $v = 3 + \cos x$ on $[\pi, 2\pi]$. Then @eq:bv-jordan gives $p = 0$ and $n = 1 - \cos x$ on $[0, \pi]$, and $p = 1 + \cos x$ and $n = 2$ on $[\pi, 2\pi]$.
2. One way is $g = x^2$ and $h = 2x$, both increasing on $[0, 3]$. The Jordan decomposition is another: $p = 0$ on $[0, 1]$ and $p = (x - 1)^2$ on $[1, 3]$, and $n = 2x - x^2$ on $[0, 1]$ and $n = 1$ on $[1, 3]$.
3. The variation function is $v = 0$ on $[0, 1)$ and $v = 1$ on $[1, 2]$. Both $v$ and $f$ jump at $1$, as @prop:bv-variation-continuous says.
:::

::: answer chk:bv-jumps
1. The function jumps by $1$ at $1$, at $2$ and at $3$, where $f(3^+) = f(3) = 6$ and $f(3^-) = 5$. The jump function is $J = \lfloor x \rfloor$, and the continuous part is $x$.
2. The digits of $\frac14$ are $0, 2, 0, 2, \dots$, so part 3 of @prop:bv-cantor-function gives $c(\frac14) = \sum_{k \ge 1} 2^{-2k} = \frac13$.
3. Let $d(x) = 1 - c(1 - x)$. Then $d \in F$. For $x \le \frac13$ we have $1 - x \ge \frac23$, and @eq:bv-cantor-equation gives $d(x) = 1 - \frac12 - \frac12 c(1 - 3x) = \frac12 d(3x)$. The other two cases are the same, so $T d = d$, and $d = c$ since the fixed point is unique.
:::

::: answer chk:bv-stieltjes
1. By @prop:bv-step-integrator the integral is $1 \cdot 1 = 1$.
2. By @prop:bv-smooth-integrator, $\int_0^{\pi/2} \cos^2 x \, dx = \frac{\pi}{4}$.
3. Each sum is $\sum \Delta \alpha_i = \alpha(b) - \alpha(a)$. This holds for each $\alpha$, increasing or not.
:::

::: answer chk:bv-existence
1. @eq:bv-parts gives $\int_0^3 \lfloor x \rfloor \, dx = 3 \cdot 3 - 0 - \int_0^3 x \, d\lfloor x \rfloor = 9 - 6 = 3$, which is $0 + 1 + 2$.
2. By part 1 of @prop:bv-rs-bound, the integral is at most $\lVert \sin(e^x) \rVert_\infty V_0^1(\alpha) \le 1 \cdot 2$.
3. On $[-1, 0]$ the integrator is $-x$, and on $[0, 1]$ it is $x$. So the integral is $\int_{-1}^0 (-x) \, dx + \int_0^1 x \, dx = 1$. By parts, it is $1 \cdot 1 - (-1) \cdot 1 - \int_{-1}^1 |x| \, dx = 2 - 1 = 1$.
:::

::: answer chk:bv-uses
1. $F(x) = 0$ for $x < 1$, $F(x) = k/6$ for $k \le x < k + 1$ with $k = 1, \dots, 5$, and $F(x) = 1$ for $x \ge 6$. By @prop:bv-step-integrator, $\int_0^6 x \, dF = (1 + 2 + \dots + 6)/6 = \frac72$.
2. Here $A(x) = 1$ when $\lfloor x \rfloor$ is odd and $A(x) = 0$ when it is even, and $f'(x) = -1/x^2$. So @eq:bv-abel gives $\sum_{n = 1}^N (-1)^{n+1}/n = A(N)/N + \int_1^N A(x)/x^2 \, dx$, and $0 \le A(N)/N \le 1/N$.
3. The left side is $\frac12$, and the right side is $0 \cdot \xi + 1 \cdot (1 - \xi)$. So $\xi = \frac12$.
:::

::: answer chk:bv-riesz
1. Take $\alpha(0) = 0$, $\alpha(t) = 1 + t$ for $0 < t < 1$ and $\alpha(t) = t - 1$ for $1 \le t \le 2$. The jump $1$ at $0$ gives $f(0)$, the jump $-2$ at $1$ gives $-2 f(1)$, and the slope $1$ gives $\int_0^2 f$. So $\lVert \Lambda \rVert \le V_0^2(\alpha) = 1 + 2 + 2 = 5$. Let $f_k = 1$ except on $[1 - 1/k, 1 + 1/k]$, where it falls linearly to $-1$ at $1$ and rises back. Then $\lVert f_k \rVert_\infty = 1$ and $\Lambda(f_k) \ge 5 - 2/k$. So $\lVert \Lambda \rVert = 5$.
2. For $t > a$ we have $h_{t, n}(a) = 1$. So $\alpha(a) = 0$ and $\alpha(t) = 1$ for $a < t \le b$: one jump of size $1$ at $a$.
3. Linearity is the linearity of the derivative. Let $f_n(x) = \sin(n x)/n$. Then $\lVert f_n \rVert_\infty \le 1/n$ and $f_n'(0) = 1$, so no bound $|f'(0)| \le C \lVert f \rVert_\infty$ holds.
:::

## Exercises

::: solution exr:bv-variations
1. The derivative $\cos x - \sin x$ vanishes at $\frac{\pi}{4}$ and $\frac{5\pi}{4}$. The function rises from $1$ to $\sqrt2$, falls to $-\sqrt2$ and rises to $1$. So $V = (\sqrt2 - 1) + 2\sqrt2 + (1 + \sqrt2) = 4\sqrt2$.
2. On each $[k, k + 1)$ it rises by $1$, and at $1$, $2$ and $3$ it falls by $1$. So $V = 6$.
3. The partition $\{-1, 0, 1\}$ gives $2$, and the function is increasing with $f(1) - f(-1) = 2$. So $V = 2$.
4. Choose $m$ pieces with alternately rational and irrational ends. Then $V(f, P) = m$, so $V = \infty$.
5. Since $f \ge 0$, each term satisfies $|f(x_i) - f(x_{i-1})| \le f(x_i) + f(x_{i-1})$. So $V(f, P) \le f(0) + f(1) + 2 \sum_{0 < i < m} f(x_i) \le 1 + 2 \sum_{n \ge 2} n^{-2}$. Partitions that put an irrational point between $\frac1{n+1}$ and $\frac1n$ for each $n < N$, and $0$ before $\frac1N$, give $V(f, P) = 1 + 2 \sum_{n = 2}^{N} n^{-2}$. So $V = 1 + 2 \sum_{n \ge 2} n^{-2} = \frac{\pi^2}{3} - 1$, by Euler's sum $\sum n^{-2} = \frac{\pi^2}{6}$.
:::

::: solution exr:bv-rs-examples
1. $\int_0^2 x^2 \cdot 3x^2 \, dx = \frac{96}{5}$.
2. The step part has jumps $1$ at $1$, $2$ and $3$, and gives $1 + 2 + 3 = 6$. The smooth part gives $\int_0^3 x \, dx = \frac92$. The integral is $\frac{21}{2}$.
3. Split at $0$ with @prop:bv-rs-additive: $-\int_{-1}^0 e^x \, dx + \int_0^1 e^x \, dx = -(1 - e^{-1}) + (e - 1) = e + e^{-1} - 2$.
4. The integrator is $x$ minus a step function with jumps $1$ at $1$ and at $2$. So the integral is $\int_0^2 x^2 \, dx - (1 + 4) = \frac83 - 5 = -\frac73$.
:::

::: solution exr:bv-jumps-example
1. Here $f(1^-) = 1$, $f(1) = 2$ and $f(1^+) = 3$, so the only jump is $\sigma(1) = 2$. The jump function is $J = 0$ on $[0, 1)$, $J(1) = f(1) - f(1^-) = 1$ and $J = 2$ on $(1, 2]$. The continuous part is $f - J = x$.
2. For $y < x$, $f(x) - f(y) = \sum_{k \colon y < r_k \le x} 2^{-k} \ge 0$. Fix a point $z$ and $N$. Only finitely many of $r_1, \dots, r_N$ lie in $[0, 1]$, so for $y < z < x$ close to $z$ the interval $(y, x]$ contains none of them, except $z$ itself if $z = r_k$ with $k \le N$. Then $f(x) - f(y)$ is at most $2^{-N}$, plus $2^{-k}$ if $z = r_k$. Letting $N \to \infty$ shows $\sigma(r_k) = 2^{-k}$ and $\sigma(z) = 0$ for irrational $z$. Since $f(0) = 0$, the jump function is $J(x) = \sum_{r_k \le x} 2^{-k} = f(x)$, and $f - J = 0$. The function is a pure jump function, with a jump at each rational of $(0, 1]$.
:::

::: solution exr:bv-algebra
1. $|f(x) g(x) - f(y) g(y)| \le |f(x)| \, |g(x) - g(y)| + |g(y)| \, |f(x) - f(y)|$. Sum over the pieces of $P$, and take the supremum.
2. $|1/g(x) - 1/g(y)| = |g(y) - g(x)| / |g(x) g(y)| \le |g(x) - g(y)|/m^2$.
3. By @exr:bv-lipschitz-composition, $|f - g|$ has bounded variation, and $BV[a, b]$ is a vector space.
4. Let $f_n = f$ on $[1/n, 1]$ and $f_n = f(1/n)$ on $[0, 1/n]$. Then $f_n$ is constant on $[0, 1/n]$ and has a continuous derivative on $[1/n, 1]$, so $f_n \in BV[0, 1]$. Since $|f(x)| \le x$, we get $\lVert f - f_n \rVert_\infty \le 2/n$.
:::

::: solution exr:bv-lipschitz-composition
1. $|\varphi(f(x_i)) - \varphi(f(x_{i-1}))| \le L |f(x_i) - f(x_{i-1})|$. Sum, and take the supremum. The functions $|y|$ and $y^2$ are Lipschitz on the bounded interval $[-B, B]$ that contains the values of $f$, with constants $1$ and $2B$.
2. For $x > 0$ the rules of N1 give the derivative. At $0$ the quotient $f(h)/h = h \sin(1/h^2)$ tends to $0$. At the points $y_k = ((k + \frac12)\pi)^{-1/2}$ we have $f(y_k) = (-1)^k/((k + \frac12)\pi)$, so as in @ex:bv-xsin the variation is at least $\sum_k 1/((k + \frac12)\pi) = \infty$.
3. We have $g'(x) = 2x \sin^2(1/x) - \sin(2/x)$ for $x \ne 0$ and $g'(0) = 0$, so $|g'| \le 3$, and $g$ is Lipschitz. The square root is increasing. But $(h \circ g)(x) = x |\sin(1/x)|$ takes the value $x_k = 1/((k + \frac12)\pi)$ at $x_k$ and the value $0$ at $1/(k\pi)$, so its variation is at least $\sum_k x_k = \infty$.
:::

::: solution exr:bv-jordan-examples
1. $v(x) = x + 1$. Then $p = \frac12 (x + 1 + |x| - 1) = \max(x, 0)$ and $n = \frac12 (x + 1 - |x| + 1) = 1 + \min(x, 0)$.
2. The function rises from $-2$ to $2$ on $[-2, -1]$, falls to $-2$ on $[-1, 1]$ and rises to $2$ on $[1, 2]$. So $v = f + 2$, $6 - f$ and $10 + f$ on the three intervals. Then $p = f + 2$, $4$, $f + 6$ and $n = 0$, $2 - f$, $4$.
3. Here $v = 0$ on $[-1, 0)$, $v(0) = 1$ and $v = 2$ on $(0, 1]$. So $p = 0$ on $[-1, 0)$ and $p = 1$ on $[0, 1]$, while $n = 0$ on $[-1, 0]$ and $n = 1$ on $(0, 1]$. Both are discontinuous at $0$, from different sides, and $p - n = f$.
:::

::: solution exr:bv-power-sine
1. At the points $x_k = 1/((k + \frac12)\pi)$ we have $|f_a(x_k)| = x_k^a \ge x_k$, with alternating signs. As in @ex:bv-xsin, the variation is at least $\sum_k x_k = \infty$.
2. On $[\varepsilon, 1]$, $f_a'(x) = a x^{a-1} \sin(1/x) - x^{a-2} \cos(1/x)$, so $|f_a'(x)| \le a x^{a-1} + x^{a-2}$. By @eq:bv-variation-integral, $V_\varepsilon^1(f_a) \le \int_0^1 (a x^{a-1} + x^{a-2}) \, dx = 1 + 1/(a - 1)$. A partition with the first interior point $\varepsilon$ gives at most $|f_a(\varepsilon)| + V_\varepsilon^1(f_a) \le 2 + 1/(a - 1)$.
3. At the points $1/(2k\pi)$ the derivative is $-(2k\pi)^{2-a}$, which is unbounded for $a < 2$. A Lipschitz function with constant $L$ has $|f'| \le L$ wherever it is differentiable.
:::

::: solution exr:bv-floor-integral
1. The integrator jumps by $1$ at $1, \dots, n$, and @prop:bv-step-integrator gives $1 + 2 + \dots + n$.
2. @eq:bv-parts gives $\int_0^n \lfloor x \rfloor \, dx = n \cdot n - \frac{n (n + 1)}{2} = \frac{n (n - 1)}{2}$, and directly $\sum_{k = 0}^{n - 1} k$ is the same.
3. With $S = \sum_{k = 1}^{n} k^2$, the step formula gives $S$. By parts, it is $n^3 - \int_0^n \lfloor x \rfloor \, 2x \, dx = n^3 - \sum_{k = 0}^{n - 1} k (2k + 1) = n^3 - 2 (S - n^2) - \frac{n(n - 1)}{2}$. So $3S = n^3 + \frac32 n^2 + \frac12 n$, and $S = n (n + 1)(2n + 1)/6$.
:::

::: solution exr:bv-cantor-integrals
1. By parts, $m_1 = 1 \cdot c(1) - 0 - \int_0^1 c \, dx$. The symmetry gives $\int_0^1 c(x) \, dx = \int_0^1 (1 - c(x)) \, dx$, so $\int_0^1 c = \frac12$ and $m_1 = \frac12$.
2. These are the first and the third case of @eq:bv-cantor-equation for the fixed point $c = Tc$.
3. On $[\frac13, \frac23]$ the integrator is constant. The map $\varphi(u) = u/3$ and part 2 give $\int_0^{1/3} x^2 \, dc = \int_0^1 \frac{u^2}{9} \, d\big( \tfrac12 c(u) \big) = \frac{1}{18} m_2$. The map $\varphi(u) = \frac{2 + u}{3}$ gives $\int_{2/3}^1 x^2 \, dc = \frac{1}{18} \int_0^1 (2 + u)^2 \, dc = \frac{1}{18} (4 + 4 m_1 + m_2)$. Add, and put $m_1 = \frac12$: $\frac{16}{18} m_2 = \frac{6}{18}$, so $m_2 = \frac38$.
:::

::: solution exr:bv-compute
1. The errors are below.

| $n$ | $\theta = 0$ | $\theta = \frac12$ | $\theta = 1$ |
|---|---|---|---|
| $300$ | $-0.0075$ | $-0.0025$ | $0.0025$ |
| $3000$ | $-0.00075$ | $-0.00025$ | $0.00025$ |
| $30000$ | $-0.000075$ | $-0.000025$ | $0.000025$ |

The point $0$ is a grid point. The jump $\frac12$ at $0$ falls into the piece $[-h, 0]$, whose tag $-(1 - \theta) h$ contributes the error $-\frac12 (1 - \theta) h$. The density part is a Riemann sum of $\frac12 x$ on $[0, 1]$, with the error $\frac12 (\theta - \frac12) h$. The total is $(\theta - \frac34) h$.

2. Midpoint tags give $m_1 = 0.5$ up to rounding for each $n = 3^k$, by the symmetry of $c$. For $m_2$ the midpoint sums are $0.374981$, $0.3749998$ and $0.374999997$. Left tags and right tags miss $m_1$ by $0.0062$, $0.00069$ and $0.000076$, close to $\frac12 h$.
3. The differences are $0.049167$, $0.0049917$ and $0.00049992$. They lie below $1/N$, close to $1/(2N)$.
:::

::: solution exr:bv-lean
The definition of `LocallyBoundedVariationOn f s` is a function of `a`, `b` and the proofs of `a ∈ s` and `b ∈ s`. For `s = Icc a b` the set `s ∩ Icc a b` is `Icc a b`, and `Set.inter_self` removes the intersection.

```lean
import Mathlib

open Set

theorem monotone_bv (f : ℝ → ℝ) {a b : ℝ} (hab : a ≤ b)
    (hf : MonotoneOn f (Icc a b)) : BoundedVariationOn f (Icc a b) := by
  have h := hf.locallyBoundedVariationOn a b ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h

theorem monotone_variation (f : ℝ → ℝ) {a b : ℝ} (hab : a ≤ b)
    (hf : MonotoneOn f (Icc a b)) :
    eVariationOn f (Icc a b) = ENNReal.ofReal (f b - f a) := by
  have h := hf.eVariationOn_eq (a := a) (b := b) ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h

theorem lipschitz_bv (f : ℝ → ℝ) {C : NNReal} {a b : ℝ} (hab : a ≤ b)
    (hf : LipschitzOnWith C f (Icc a b)) : BoundedVariationOn f (Icc a b) := by
  have h := hf.locallyBoundedVariationOn a b ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩
  rwa [inter_self] at h
```
:::

::: solution exr:bv-jordan-minimal
1. Let $x < y$. For each partition of $[x, y]$, $|\Delta f_i| \le \Delta g_i + \Delta h_i$, so $V_x^y(f) \le (g(y) - g(x)) + (h(y) - h(x))$. With $v(y) - v(x) = V_x^y(f)$ (@prop:bv-additive) and @eq:bv-jordan,
$$ \begin{aligned} p(y) - p(x) &= \tfrac12 \big( V_x^y(f) + f(y) - f(x) \big) \\ &\le \tfrac12 \big( (g(y) - g(x)) + (h(y) - h(x)) + (g(y) - g(x)) - (h(y) - h(x)) \big) , \end{aligned} $$
which is $g(y) - g(x)$. So $g - p$ is increasing, and $h - n = g - p - f(a)$ is increasing too.
2. Part 1 with $x = a$ and $y = b$ gives $V_a^b(f) \le (g(b) - g(a)) + (h(b) - h(a))$. The pair $(p, n)$ gives equality, since $p(b) + n(b) = v(b)$ and $p(a) = n(a) = 0$.
:::

::: solution exr:bv-common-discontinuity
1. Let $1$ lie inside a piece $[x_{j-1}, x_j]$, with $x_{j-1} < 1 < x_j$. Then $\Delta \alpha_j = 1$, the other pieces have $\Delta \alpha_i = 0$, and $S = f(t_j)$. The tag $t_j = x_{j-1}$ gives $0$, and $t_j = x_j$ gives $1$. Such partitions exist with each mesh, so the sums have no limit.
2. If $1 = x_j$, the only piece with $\Delta \alpha_i \ne 0$ is $[x_{j-1}, 1]$, where $f = 0$. So each sum is $0$.
3. Let $\delta$ belong to $\varepsilon$ in @def:bv-rs-integral, and let $P_\varepsilon$ have mesh less than $\delta$. Each refinement of $P_\varepsilon$ has a mesh less than $\delta$, so its sums are within $\varepsilon$ of the integral.
:::

::: solution exr:bv-cantor-holder
1. By induction from @eq:bv-cantor-equation, $c$ increases by $2^{-n}$ on each interval of $C_n$, and by part 2 of @prop:bv-cantor-function it is constant on the gaps. An interval $I$ of length $3^{-n}$ meets at most two intervals of $C_n$, since the gaps between them have length at least $3^{-n}$. So $c$ changes by at most $2 \cdot 2^{-n}$ on $I$.
2. Let $0 < |x - y| \le 1$, and choose $n \ge 0$ with $3^{-n-1} < |x - y| \le 3^{-n}$. Since $3^s = 2$, part 1 gives $|c(x) - c(y)| \le 2 \cdot 2^{-n} = 2 \cdot 2 \cdot (3^{-n-1})^s < 4 |x - y|^s$.
3. The number $3^{-n}$ has the ternary digits $0$ in the first $n$ places and $2$ after them, so $c(3^{-n}) = 2^{-n} = (3^{-n})^s$. A bound $K 3^{-nr}$ with $r > s$ is smaller than $3^{-ns}$ for large $n$.
:::

::: solution exr:bv-helly-convergence
1. For a fixed partition $P$, $V(\alpha, P) = \lim_n V(\alpha_n, P) \le M$.
2. By @prop:bv-rs-additive, $\int_a^b f \, d\beta - S(f, \beta, P, t) = \sum_i \int_{x_{i-1}}^{x_i} (f - f(t_i)) \, d\beta$. On the $i$th piece $|f - f(t_i)| \le \omega(\delta)$, so part 1 of @prop:bv-rs-bound bounds the $i$th term by $\omega(\delta) V_{x_{i-1}}^{x_i}(\beta)$. Sum with @prop:bv-additive.
3. Let $\varepsilon > 0$, and choose $P$ with $\omega(\delta) M < \varepsilon$. By part 2 and part 1, $\int f \, d\alpha_n$ and $\int f \, d\alpha$ are within $\varepsilon$ of $S(f, \alpha_n, P, t)$ and of $S(f, \alpha, P, t)$. The finite sums converge as $n \to \infty$, so $\limsup_n \big| \int f \, d\alpha_n - \int f \, d\alpha \big| \le 2 \varepsilon$.
4. Let $\alpha_n(x) = -n^2 x$ on $[0, \frac1n]$, $\alpha_n(x) = -n^2 (\frac2n - x)$ on $[\frac1n, \frac2n]$ and $\alpha_n = 0$ on $[\frac2n, 1]$. Then $\alpha_n(x) \to 0$ for each $x$. With $f(x) = x$, splitting at $\frac1n$ and $\frac2n$ gives $\int_0^1 x \, d\alpha_n = -n^2 \cdot \frac{1}{2n^2} + n^2 \cdot \frac{3}{2n^2} = 1$. Here $V_0^1(\alpha_n) = 2n$.
:::

::: solution exr:bv-helly
1. The values $g_n(d)$ lie in $[0, M]$, so @prop:asc-diagonal applies to the countable set $D$. Limits of increasing functions are increasing, so $\varphi$ is increasing on $D$.
2. Write $(g_k)$ for the subsequence. Let $x \in (a, b)$ be a point of continuity of $G$, and let $d < x < d'$ with $d, d' \in D$. Then $g_k(d) \le g_k(x) \le g_k(d')$, so $\varphi(d) \le \liminf g_k(x) \le \limsup g_k(x) \le \varphi(d')$. Here $\varphi(d) = G(d)$ and $\varphi(d') \le G(d')$. As $d \uparrow x$ and $d' \downarrow x$ through $D$, both bounds tend to $G(x)$. The ends $a$ and $b$ lie in $D$.
3. The function $G$ is increasing, so it has at most countably many points of discontinuity. At these points the values $g_k(x)$ are bounded, and @prop:asc-diagonal gives a further subsequence that converges there too.
4. By @thm:bv-jordan, $f_n = f_n(a) + p_n - n_n$ with $p_n$ and $n_n$ increasing and $0 \le p_n, n_n \le v_n(b) \le M$. Choose a subsequence along which $f_n(a)$ converges, then one along which $p_n$ converges everywhere, then one along which $n_n$ converges everywhere. Along it $f_n$ converges at each point, and the limit $f$ has $V_a^b(f) \le M$ as in part 1 of @exr:bv-helly-convergence.
:::

::: solution exr:bv-riesz
1. The choice $f = 1$ gives $\gamma(b) - \gamma(a) = 0$. Let $t \in [a, b)$ and $t + 1/n \le b$, and write $h = h_{t, n}$. The integral $\int h \, d\gamma$ exists by @thm:bv-rs-exists, so $\int \gamma \, dh$ exists by @thm:bv-parts, and we may compute it along partitions that contain $t$ and $t + 1/n$. Pieces outside $[t, t + 1/n]$ contribute $0$, since $h$ is constant there. Inside, $\Delta h_i = -n \Delta x_i$, so the sum is $-n$ times a Riemann sum of $\gamma$. The function $\gamma$ is the difference of two increasing functions, so it is Riemann integrable (@thm:monotone-integrable), and $\int_a^b \gamma \, dh = -n \int_t^{t + 1/n} \gamma \, dx$. With $h(a) = 1$ and $h(b) = 0$, @eq:bv-parts gives
$$ 0 = \int_a^b h \, d\gamma = -\gamma(a) + n \int_t^{t + 1/n} \gamma \, dx . $$
As $n \to \infty$ the mean of $\gamma$ over $[t, t + 1/n]$ tends to $\gamma(t^+)$. So $\gamma(t^+) = \gamma(a)$.
2. Let $\gamma = \alpha - \beta$. Then $\gamma(a) = 0$ and $\gamma$ is continuous from the right on $(a, b)$, so part 1 gives $\gamma(t) = \gamma(t^+) = 0$ for $a < t < b$, and $\gamma(b) = \gamma(a) = 0$.
3. Let $a < t < b$. The bound $|h_{s, n} - h_{t, n}| \le n |s - t|$ gives $\Lambda(h_{s, n}) \le \Lambda(h_{t, n}) + n |s - t| \Lambda(1)$. Since $\alpha(s) \le \Lambda(h_{s, n})$, letting $s \downarrow t$ gives $\alpha(t^+) \le \Lambda(h_{t, n})$ for each $n$, so $\alpha(t^+) \le \alpha(t)$. The function is increasing, so $\alpha(t^+) = \alpha(t)$.
4. In the proof of @thm:bv-riesz both $\alpha^+$ and $\alpha^-$ are normalized by part 3, so $\alpha = \alpha^+ - \alpha^-$ is normalized, with $V_a^b(\alpha) = \lVert \Lambda \rVert$. By part 2 it is the only normalized integrator.
:::

::: solution exr:bv-young
1. On a piece $[x, y]$ with midpoint $u$, the sum $S_{n+1}$ has the terms $f(x)(g(u) - g(x)) + f(u)(g(y) - g(u))$, and $S_n$ has the term $f(x)(g(y) - g(x))$. The difference is $(f(u) - f(x))(g(y) - g(u))$.
2. Each of the $2^n$ terms is at most $K 2^{-(n+1)\beta} \cdot K 2^{-(n+1)\eta} \le K^2 2^{-n(\beta + \eta)}$. So $|S_{n+1} - S_n| \le K^2 2^{-n(\beta + \eta - 1)}$. This is a geometric bound with ratio less than $1$, so $(S_n)$ is a Cauchy sequence.
3. From $f(x_{i-1}) \Delta f_i = \frac12 \big( f(x_i)^2 - f(x_{i-1})^2 \big) - \frac12 (\Delta f_i)^2$ we get
$$ S_n = \tfrac12 \big( f(1)^2 - f(0)^2 \big) - \tfrac12 \sum_i (\Delta f_i)^2 , $$
and $\sum_i (\Delta f_i)^2 \le 2^n K^2 2^{-2n\beta} \to 0$ for $\beta > \frac12$.
4. By @exr:fs-takagi-modulus with $m = n$, each $|\Delta T_i| \le (n + 1) 2^{-n}$. So $\sum_i (\Delta T_i)^2 \le (n + 1)^2 2^{-n} \to 0$, and the identity of part 3 gives $S_n \to \frac12 (T(1)^2 - T(0)^2) = 0$, since $T(0) = T(1) = 0$.
:::
