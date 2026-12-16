---
title: Solutions
---

## Check yourself

::: answer chk:cif-formula
1. The point $\pi$ lies inside the circle $|\zeta| = 3$, so the first integral is $2\pi i \cos \pi = -2\pi i$. The point $4$ lies outside, so the second integral is $0$.
2. The function $z^2$ has the same values on the unit circle. By @eq:cif-formula, the values inside the circle depend only on the values on it, so $f(z) = z^2$ for $|z| < 1$. So $f(0) = 0$ and $f(1/2) = 1/4$.
3. For $z = e^{it}$, $\cos z = \cos(\cos t) \cosh(\sin t) - i \sin(\cos t) \sinh(\sin t)$. By @prop:cif-mean-value, the mean of $\cos z$ on the unit circle is $\cos 0 = 1$. Take real parts.
:::

::: answer chk:cif-taylor
1. The poles are $1$ and $2$. About $0$ the radius is $1$. About $3i$ it is $|3i - 1| = \sqrt{10}$. About $1.5$ it is $0.5$.
2. By @eq:cif-derivatives with $n = 4$, the integral is $2\pi i \cos^{(4)}(0)/4! = \pi i/12$.
3. A holomorphic function on $D(0, r)$ has derivatives of all orders by @cor:cif-smooth, and on $(-r, r)$ its complex derivatives are the real derivatives along the axis. The function $|x|^3$ has the third derivative $6$ for $x > 0$ and $-6$ for $x < 0$, so it has no third derivative at $0$.
:::

::: answer chk:cif-liouville
1. With $M = 5$ and $r = 2$, @eq:cif-estimates gives $|f'(0)| \le 5/2$, $|f''(0)| \le 2 \cdot 5/4 = 5/2$ and $|f^{(10)}(0)| \le 10! \cdot 5/2^{10} = 17718.75$.
2. By @prop:cif-polynomial-growth, $f$ is a polynomial of degree at most $2$. The estimates also give $|a_2| \le 1$ and $|a_0| \le 3$. Examples: $f(z) = z^2$ and $f(z) = 1 + z^2$.
3. The function $1/f$ is entire, since $f$ has no zero, and $|1/f| \le 1$. By @thm:cif-liouville it is constant, so $f$ is constant.
:::

::: answer chk:cif-morera
1. On a compact set $K \subseteq \mathbb{D}$, $|z| \le \rho < 1$ for some $\rho$, so $|z^n| \le \rho^n \to 0$ uniformly on $K$. The limit on $\mathbb{D}$ is $0$. On $\bar{\mathbb{D}}$ the sequence does not even converge at $z = -1$.
2. On $\bar{\mathbb{D}}$ the terms are at most $1/n^2$, so the series converges uniformly there by @prop:cps-m-test. By @thm:cif-weierstrass the sum is holomorphic on $\mathbb{D}$, and by @cor:cif-series its derivative is $\sum_{n \ge 1} z^{n - 1}/n$.
3. The theorem is about holomorphic functions on an open set of $\mathbb{C}$. The series $\sum 2^{-n} \cos(4^n z)$ diverges at each $z$ with $\operatorname{Im} z \ne 0$, since $|\cos(4^n z)|$ grows like $e^{4^n |\operatorname{Im} z|}/2$. Uniform convergence on $\mathbb{R}$ says nothing about the derivative, and this $f$ has no derivative at any point.
:::

::: answer chk:cif-zeros
1. The orders are $3$, $3$ and $4$, from $z^2 (e^z - 1) = z^3 + \dots$, $\sin z - z = -z^3/6 + \dots$ and $\cos(z^2) - 1 = -z^4/2 + \dots$.
2. No. On the points $1/n$ with $n$ even, $f(1/n) = 1/n$, so $f(z) = z$ by @thm:cif-identity. But then $f(1/3) = 1/3 \ne -1/3$.
3. The functions $f$ and $z^3$ agree on $[0, 1]$, a set with limit points in the region $\mathbb{C}$. So $f(z) = z^3$, and $f(i) = -i$.
:::

::: answer chk:cif-maximum
1. $|e^{x + iy}| = e^x$, so the largest value is $e$, attained at each point $1 + iy$ of the right edge.
2. By @cor:cif-maximum-boundary, $|f| \le 1$ on $\bar{\mathbb{D}}$. So $|f|$ has a maximum at the interior point $0$, and $f$ is constant by @thm:cif-maximum-modulus, with the value $f(0) = 1$.
3. Take $f(z) = z$. Its modulus has the minimum $0$ at $0$. The corollary needs $f$ to have no zero, and $f(0) = 0$.
:::

::: answer chk:cif-general
1. No. The point $1$ lies off $U$, and $n(\Gamma', 1) = 1 - 0 = 1$. For $f(z) = 1/(z - 1)$, which is holomorphic on $U$, $\oint_{\Gamma'} f = 2\pi i - 0 \ne 0$.
2. Take $U = \mathbb{C} \setminus \{0\}$ and $\Gamma = C(0, 5) - C(0, 1)$. The only point off $U$ is $0$, and $n(\Gamma, 0) = 1 - 1 = 0$. So $\oint_\Gamma f = 0$, which is the claim.
3. In Step 2, to get $U \cup V = \mathbb{C}$. Without it, $\varphi$ is not defined on the whole plane, and Liouville's theorem does not apply.
:::

::: answer chk:cif-computing
1. The points are $1$ and $-1$, and $f = 1$ at both. So $\tilde a_0 = (1 + 1)/2 = 1$ and $\tilde a_1 = (1 - 1)/2 = 0$. The true $a_0$ is $0$: the coefficient $a_2 = 1$ aliases with $a_0$, as @eq:cif-aliasing says with $j = 1$.
2. Here $a_m = 2^{-m-1}$, so by @eq:cif-aliasing the error in $a_0$ is $\sum_{j \ge 1} 2^{-jN - 1} = 1/(2(2^N - 1))$. It is below $10^{-10}$ when $2^N > 5 \cdot 10^9 + 1$, so from $N = 33$ on.
3. By @eq:cif-rounding, the rounding error relative to $a_{20} = 1/20!$ is about $\varepsilon \, e^{0.1} \, 20!/0.1^{20} \approx 3 \cdot 10^{22}$. The result is all noise.
:::

## Exercises

::: solution exr:cif-integrals
1. The function $\zeta e^\zeta$ is entire, and $1$ lies inside the circle. By @eq:cif-formula the integral is $2\pi i \cdot 1 \cdot e = 2\pi i e$.
2. By @eq:cif-derivatives with $f = \sin$, $z = 0$ and $n = 3$, the integral is $2\pi i \sin'''(0)/3! = -2\pi i/6 = -\pi i/3$.
3. Write $\frac{1}{(\zeta - 1)(\zeta - 2)} = \frac{1}{\zeta - 2} - \frac{1}{\zeta - 1}$. On $|\zeta| = 3$ both points are inside, and the integral is $2\pi i - 2\pi i = 0$. On $|\zeta| = 3/2$ the function $1/(\zeta - 2)$ is holomorphic on a disc that contains the circle, so its integral is $0$, and the integral is $-2\pi i$.
:::

::: solution exr:cif-radii
In each case @thm:cif-analytic gives a radius at least the distance to the nearest point where the function is not holomorphic. The radius is not larger, because the sum of a power series is continuous on its open disc of convergence, but the function tends to $\infty$ at that point.

1. $\cos(x + iy) = \cos x \cosh y - i \sin x \sinh y$. A zero needs $\cos x = 0$, since $\cosh y > 0$. Then $\sin x = \pm 1$, so $\sinh y = 0$ and $y = 0$. So the zeros of $\cos$ are the real points $\pi/2 + k\pi$, and the radius is $\pi/2$.
2. The zeros of $1 + z + z^2$ are $-\frac12 \pm \frac{\sqrt 3}{2} i$, and both have the distance $\sqrt{9/4 + 3/4} = \sqrt 3$ from $1$. The radius is $\sqrt 3$.
3. The poles are $\pm 2i$, with the distances $|1 - i| = \sqrt 2$ and $|1 + 3i| = \sqrt{10}$ from $1 + i$. The radius is $\sqrt 2$.
:::

::: solution exr:cif-estimates-examples
1. By @eq:cif-estimates with $n = 3$, $r = 2$ and $M_r \le 10$: $|f'''(0)| \le 3! \cdot 10/8 = 7.5$.
2. For each $r > 0$, $M_r \le e^r$, so $|f^{(n)}(0)| \le n! \, e^r/r^n$. The function $r - n \ln r$ has its minimum at $r = n$, and this choice gives $n! \, e^n/n^n$.
:::

::: solution exr:cif-growth
By @eq:cif-estimates, $|a_n| \le (1 + r^{3/2})/r^n$ for each $r > 0$. For $n \ge 2$ the right side tends to $0$ as $r \to \infty$, so $a_n = 0$. By @thm:cif-analytic the Taylor series at $0$ converges to $f$ on $\mathbb{C}$, so $f(z) = a_0 + a_1 z$. Last, $|a_0| = |f(0)| \le 1$.
:::

::: solution exr:cif-uniqueness
1. The function $z^2$ has the property. It is the only one: two such functions agree on the set $\{1/n\}$, which has the limit point $0$ in $\mathbb{D}$, so they agree on $\mathbb{D}$ by @thm:cif-identity.
2. There is none. On the points $1/(2n)$ the function would equal $2z$, so $f(z) = 2z$ by @thm:cif-identity. Then $f(1/(2n - 1)) = 2/(2n - 1)$, and this is not $1/n$.
3. The function $f = 0$ has the property, and it is the only one. Suppose $f \ne 0$. By continuity $f(0) = \lim f(1/n) = 0$. The disc is connected, so by @thm:cif-identity the zero at $0$ has a finite order $k \ge 1$, and $f(z) = z^k g(z)$ with $g$ holomorphic and $g(0) \ne 0$ (@prop:cif-factor). Then $n^k |f(1/n)| = |g(1/n)| \to |g(0)| > 0$. But $n^k |f(1/n)| \le n^k e^{-n} \to 0$, a contradiction.
:::

::: solution exr:cif-max-disc
For $f(z) = z^2 - 1$, the maximum lies on the circle by @cor:cif-maximum-boundary. There $|e^{2it} - 1| = |e^{it} - e^{-it}| = 2 |\sin t|$, with the largest value $2$ at $t = \pm \pi/2$. So the maximum is $2$, at $\pm i$ only, since $f$ is not constant. The minimum is $0$, at the zeros $\pm 1$.

For $f(z) = e^{z^2}$, $|f(x + iy)| = e^{x^2 - y^2}$. On the circle this is $e^{\cos 2t}$. The maximum is $e$, at $\pm 1$. The function has no zero, so by @cor:cif-minimum-modulus the minimum also lies on the circle. It is $e^{-1}$, at $\pm i$.
:::

::: solution exr:cif-series
From $\sin(x + iy) = \sin x \cosh y + i \cos x \sinh y$ we get $|\sin(x + iy)|^2 = \sin^2 x + \sinh^2 y \le \cosh^2 y$, and $\cosh y \le e^{|y|}$. Let $0 < c < \ln 2$ and $|\operatorname{Im} z| \le c$. Then $|2^{-n} \sin(nz)| \le (e^c/2)^n$, and $e^c/2 < 1$. By @prop:cps-m-test the series converges uniformly on the closed strip $|\operatorname{Im} z| \le c$. Each compact set $K \subseteq S$ lies in such a strip, since $|\operatorname{Im} z|$ has a largest value on $K$, and it is less than $\ln 2$. So the series converges locally uniformly on $S$, and $F$ is holomorphic by @thm:cif-weierstrass. By @cor:cif-series, $F'(z) = \sum_{n \ge 1} n 2^{-n} \cos(nz)$.
:::

::: solution exr:cif-zeta-series
Each term $n^{-z} = e^{-z \ln n}$ is entire, with $|n^{-z}| = n^{-\operatorname{Re} z}$. Let $c > 1$. On the half plane $\operatorname{Re} z \ge c$ the terms are at most $n^{-c}$, and $\sum n^{-c}$ converges, so the series converges uniformly there by @prop:cps-m-test. Each compact set in $\operatorname{Re} z > 1$ lies in such a half plane, since $\operatorname{Re} z$ has a smallest value on it. By @thm:cif-weierstrass, $\zeta$ is holomorphic, and by @cor:cif-series its derivative is the sum of the derivatives $-(\ln n) \, n^{-z}$.
:::

::: solution exr:cif-real-part-bounded
1. The function $g = e^f$ is entire, and $|g| = e^{\operatorname{Re} f} \le 1$. By @thm:cif-liouville, $g$ is constant. So $0 = g' = f' e^f$, and since $e^f$ has no zero, $f' = 0$. By @thm:hol-zero-derivative, $f$ is constant.
2. The function $g = 1/(f - w)$ is entire, since $f$ never takes the value $w$, and $|g| \le 1/\delta$, since $|f - w| \ge \delta$. So $g$ is constant, and so is $f = w + 1/g$.
:::

::: solution exr:cif-periodic
The function $f$ is continuous on the compact square $Q = [0, 1] \times [0, 1]$, so $|f| \le M$ on $Q$ for some $M$. The two equations also give $f(z - 1) = f(z)$ and $f(z - i) = f(z)$. For $z = x + iy$, the point $z - \lfloor x \rfloor - i \lfloor y \rfloor$ lies in $Q$, and $f$ has the same value there as at $z$. So $|f| \le M$ on $\mathbb{C}$, and $f$ is constant by @thm:cif-liouville.
:::

::: solution exr:cif-coefficients-compute
The Go program gives these relative errors. They are the same for $a_{10}$ and $a_{20}$ to two digits, except for the first row.

| $r$ | $N = 32$ | $N = 64$ | $N = 128$ |
|---|---|---|---|
| $0.3$ | $9.0 \cdot 10^{-11}$ | $1.2 \cdot 10^{-13}$ and $1.2 \cdot 10^{-10}$ | $8.6 \cdot 10^{-14}$ and $8.9 \cdot 10^{-11}$ |
| $0.5$ | $1.1 \cdot 10^{-3}$ | $1.3 \cdot 10^{-6}$ | $1.7 \cdot 10^{-12}$ |
| $0.6$ | $0.63$ | $0.18$ | $0.023$ |

For $r = 0.3$ and $N \ge 64$, the two numbers are for $a_{10}$ and $a_{20}$.

By @eq:cif-aliasing, $\tilde a_n - a_n = \sum_{j \ge 1} a_{n + jN} r^{jN}$. Binet's formula gives $F_m \approx \varphi^m/\sqrt 5$, so $a_{n + jN}/a_n \approx \varphi^{jN}$, and the relative error is about
$$ \sum_{j \ge 1} (r\varphi)^{jN} = \frac{q^N}{1 - q^N}, \qquad q = r \varphi , $$
which does not depend on $n$. For $r = 0.5$, $q \approx 0.809$ and $q^{64} \approx 1.3 \cdot 10^{-6}$. For $r = 0.6$, $q \approx 0.971$, and the error falls slowly. For $r = 0.3$ and $N \ge 64$, the aliasing error is below $10^{-20}$, and the rounding error @eq:cif-rounding is left: about $\varepsilon \cdot 1.6 \cdot 0.3^{-n}/a_n$, larger for $a_{20}$ than for $a_{10}$.
:::

::: solution exr:cif-lean
The lemma `Differentiable.apply_eq_apply_of_bounded` is Liouville's theorem in Mathlib: a differentiable function on $\mathbb{C}$ with a bounded range takes the same value at any two points. The bound on the range comes from `isBounded_iff_forall_norm_le`. The fundamental theorem of algebra is `Complex.exists_root`. The code was checked with Lean and Mathlib.

```lean
import Mathlib

example (f : ℂ → ℂ) (hf : Differentiable ℂ f) (M : ℝ)
    (hM : ∀ z, ‖f z‖ ≤ M) : ∃ c, ∀ z, f z = c :=
  ⟨f 0, fun z => hf.apply_eq_apply_of_bounded
    (isBounded_iff_forall_norm_le.2 ⟨M, by rintro _ ⟨x, rfl⟩; exact hM x⟩) z 0⟩

example (p : Polynomial ℂ) (hp : 0 < p.degree) : ∃ z, p.IsRoot z :=
  Complex.exists_root hp
```
:::

::: solution exr:cif-mean-square
1. On the circle, $f(r e^{it}) = \sum_n a_n r^n e^{int}$, and $\sum_n |a_n| r^n$ converges, since $r$ is less than the radius of convergence. So the double series
$$ |f(r e^{it})|^2 = \sum_{m, n} a_m \bar a_n r^{m + n} e^{i(m - n)t} $$
converges uniformly in $t$, and it can be integrated term by term. The integral of $e^{i(m - n)t}$ over $[0, 2\pi]$ is $2\pi$ for $m = n$ and $0$ otherwise.
2. Each term of the sum is at most the sum, and the mean of $|f|^2$ is at most $\max_{C(0, r)} |f|^2$.
3. Let $M = |f(0)| = |a_0|$. For each $r < R$, part 1 gives $\sum_n |a_n|^2 r^{2n} \le M^2 = |a_0|^2$. So $a_n = 0$ for $n \ge 1$, and $f = a_0$ on $D(0, R)$.
:::

::: solution exr:cif-poisson
Let $f$ be holomorphic on $D(0, R)$ with $R > 1$. Put $\zeta = e^{it}$, so $d\zeta = i \zeta \, dt$ and $\bar \zeta = 1/\zeta$. Cauchy's formula reads
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\zeta}{\zeta - z} \, dt . $$
The function $\zeta \mapsto f(\zeta) \bar z/(1 - \bar z \zeta)$ is holomorphic on the disc $|\zeta| < \min(R, 1/|z|)$, which contains the closed unit disc (for $z = 0$ it is $0$). By @thm:cint-cauchy-disc its integral along the circle is $0$:
$$ 0 = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\bar z \zeta}{1 - \bar z \zeta} \, dt = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\bar z}{\bar \zeta - \bar z} \, dt . $$
Add the two equations. With $|\zeta| = 1$,
$$ \frac{\zeta}{\zeta - z} + \frac{\bar z}{\bar \zeta - \bar z} = \frac{\zeta (\bar \zeta - \bar z) + \bar z (\zeta - z)}{|\zeta - z|^2} = \frac{1 - |z|^2}{|\zeta - z|^2} . $$
:::

::: solution exr:cif-real-on-real
By @thm:cif-analytic, $f(z) = \sum_n a_n z^n$ for all $z$, with $a_n = f^{(n)}(0)/n!$. On the real axis the complex derivative is the limit of real difference quotients, so the derivatives of $f$ are real on the axis, and each $a_n$ is real. The same holds for the coefficients at any real point $c$. So $f(\bar z) = \sum_n a_n \bar z^n = \overline{\sum_n a_n z^n} = \overline{f(z)}$.

A second proof uses @thm:cif-identity: the function $g(z) = \overline{f(\bar z)}$ is entire, since its difference quotient at $z$ is the conjugate of that of $f$ at $\bar z$. It agrees with $f$ on $\mathbb{R}$, so $g = f$.
:::

::: solution exr:cif-polynomial-bound
Let $p(z) = c_0 + c_1 z + \dots + c_n z^n$. Then $q(z) = z^n p(1/z) = c_0 z^n + \dots + c_n$ is a polynomial. For $|z| = 1$, $|q(z)| = |p(1/z)| \le M$, since $|1/z| = 1$. By @cor:cif-maximum-boundary, $|q(w)| \le M$ for $|w| \le 1$. For $|z| \ge 1$ put $w = 1/z$. Then $|p(z)| = |q(w)|/|w|^n \le M |z|^n$.
:::

::: solution exr:cif-general-derivatives
Let $F(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta$ for $z \notin \Gamma^*$. Fix $z_0 \in U \setminus \Gamma^*$, and let $d > 0$ be so small that $D(z_0, d) \subseteq U$ and $d \le \operatorname{dist}(z_0, \Gamma^*)$. For $|z - z_0| \le d/2$ and $\zeta \in \Gamma^*$,
$$ \frac{1}{\zeta - z} = \sum_{k = 0}^{\infty} \frac{(z - z_0)^k}{(\zeta - z_0)^{k + 1}} , $$
and the terms are at most $2^{-k}/d$, so the series converges uniformly on $\Gamma^*$. By @prop:cint-uniform-limit it can be integrated term by term:
$$ F(z) = \sum_{k = 0}^{\infty} c_k (z - z_0)^k, \qquad c_k = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{(\zeta - z_0)^{k + 1}} \, d\zeta . $$
So $F^{(k)}(z_0) = k! \, c_k$ by @prop:cps-coefficients. On the other hand, @thm:cif-general-formula gives $F(z) = n(\Gamma, z) f(z)$ on $D(z_0, d)$, and the index is constant on this disc. So $F^{(k)}(z_0) = n(\Gamma, z_0) f^{(k)}(z_0)$.
:::

::: solution exr:cif-dixon-lemma
1. Let $K \subseteq U$ be compact. The set $\Gamma^* \times K$ is compact and lies in $U \times U$, and $g$ is continuous there by @lem:cif-difference-quotient. By @thm:mcont-heine-cantor it is uniformly continuous. Let $h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta$. For $z, z_0$ in a closed disc $K \subseteq U$, @thm:cint-estimate gives
$$ |h(z) - h(z_0)| \le \frac{L(\Gamma)}{2\pi} \max_{\zeta \in \Gamma^*} |g(\zeta, z) - g(\zeta, z_0)| , $$
which tends to $0$ as $z \to z_0$. So $h$ is continuous.
2. Let $T \subseteq U$ be a closed triangle. Parametrize the sides of $\partial T$ and the smooth pieces of $\Gamma$ on compact intervals. The integrand of the double integral is continuous on each product of two such intervals. By @thm:fubini-box,
$$ \oint_{\partial T} h(z) \, dz = \frac{1}{2\pi i} \oint_\Gamma \Big( \oint_{\partial T} g(\zeta, z) \, dz \Big) d\zeta . $$
For each $\zeta$, the function $z \mapsto g(\zeta, z)$ is continuous on $U$ and holomorphic off $\zeta$, so the inner integral is $0$ by @thm:cint-goursat. By @thm:cif-morera, $h$ is holomorphic.
3. For the converse, let $a \notin U$. The function $1/(z - a)$ is holomorphic on $U$, and its integral along $\Gamma$ is $2\pi i \, n(\Gamma, a)$. So if $\oint_\Gamma f = 0$ for all $f$ holomorphic on $U$, then $n(\Gamma, a) = 0$.
:::
