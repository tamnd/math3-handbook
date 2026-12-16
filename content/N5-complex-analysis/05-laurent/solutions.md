---
title: Solutions
---

## Check yourself

::: answer chk:laur-annulus
1. The part $\sum_{n \ge 0} 2^{-n} z^n$ converges for $|z| < 2$, and the part $\sum_{n \ge 1} 2^{-n} z^{-n}$ converges for $|z| > \frac12$. So the series converges on $\frac12 < |z| < 2$, with the sum $\frac{2}{2 - z} + \frac{1}{2z - 1}$.
2. Take $\rho = 2$ in @eq:laur-estimate. Then $M(2) \le 5$, so $|c_n| \le 5 \cdot 2^{-n}$.
3. Convergence at a point with $|z| > 2$ gives $R > 2$ for the nonnegative part, and convergence at points near $0$ gives a small $r$ for the negative part. So the series converges on $r < |z| < R$, which contains $1 < |z| < 2$.
:::

::: answer chk:laur-examples
1. Put $u = z - 1$. For $|u| > 1$, $\frac1z = \frac{1}{u} \cdot \frac{1}{1 + 1/u} = \sum_{n \ge 1} (-1)^{n-1} u^{-n}$. So $f = \frac1u - \frac1z = \sum_{n \ge 2} (-1)^n (z - 1)^{-n}$.
2. $\sin^2 z = z^2 (1 - \frac{z^2}{3} + \frac{2z^4}{45} - \cdots)$, so $\frac{1}{\sin^2 z} = \frac{1}{z^2} + \frac13 + \frac{z^2}{15} + \cdots$.
3. In $z^2 e^{1/z} = \sum_n z^{2 - n}/n!$ the power $z^{-1}$ has $n = 3$. The integral divided by $2\pi i$ is $c_{-1} = \frac16$.
:::

::: answer chk:laur-classification
1. $\frac{1 - \cos z}{z^2} = \frac12 - \frac{z^2}{24} + \cdots$ has a removable singularity with the value $\frac12$. $\frac{\cos z}{z^3}$ has a pole. $z \sin \frac1z = \sum_k (-1)^k z^{-2k}/(2k + 1)!$ has an essential singularity.
2. $\frac{e^z}{z^2} = \frac{1}{z^2} + \frac1z + \frac12 + \cdots$, so the principal part is $\frac{1}{z^2} + \frac1z$.
3. $|z f(z)| \le |z|^{1/2} \to 0$, so the general form of @thm:laur-riemann-removable applies. The extension is continuous at $0$, so $f$ is bounded near $0$.
:::

::: answer chk:laur-poles
1. $z^2 \sin z$ has a zero of order $3$ at $0$, so the first function has a pole of order $3$. In the second, $e^z - 1$ has a simple zero, so @eq:laur-quotient gives a pole of order $3$.
2. With $g(z) = z$ and $h(z) = z^4 - 1$, $c_{-1} = g(i)/h'(i) = i/(4i^3) = -\frac14$.
3. The zeros of $e^z - 1$ are the points $2\pi i k$, and the derivative $e^z = 1$ there is not $0$. So the poles are the points $2\pi i k$, $k \in \mathbb{Z}$, and all are simple.
:::

::: answer chk:laur-essential
1. We need $1/z = 2\pi i k$ with $k \ne 0$, so $z = -i/(2\pi k)$. Then $|z| < 0.01$ exactly when $|k| \ge 16$.
2. By @thm:laur-casorati-weierstrass with $w = 0$, each $D'(a, 1/n)$ contains a point $z_n$ with $|f(z_n)| < 1/n$.
3. The series $\sin \frac1z = \sum_k (-1)^k z^{-2k - 1}/(2k + 1)!$ has infinitely many negative powers. Since $\sin(\frac{\pi}{2} + iy) = \cosh y$, the points $z_n = 1/(\frac{\pi}{2} + 2\pi n + i \ln(2 + \sqrt3))$ satisfy $\sin(1/z_n) = 2$, and $z_n \to 0$.
:::

::: answer chk:laur-infinity
1. $\frac{z^3 + 1}{z - 2}$ has a pole of order $2$ at $\infty$. $\sin z$ has an essential singularity there. $e^{1/z}$ has a removable singularity with the value $1$.
2. Put $g(w) = f(1/w)$. Then $|w^3 g(w)| \le 5$ for $0 < |w| \le 1$, so $w^3 g(w)$ has a removable singularity at $0$, and $g$ has a pole of order at most $3$ or a removable singularity there. By @thm:laur-entire-polynomial, $f$ is a polynomial of degree at most $3$.
3. $\frac{z^3}{z^2 - 1} = z + \frac{z}{z^2 - 1} = z + z^{-1} + z^{-3} + \cdots$ for $|z| > 1$, so the principal part at $\infty$ is $z$.
:::

::: answer chk:laur-partial-fractions
1. $\frac{z^3}{z^2 - 1} = z + \frac{1/2}{z - 1} + \frac{1/2}{z + 1}$.
2. At $2$ the coefficient is $\frac14$. At $0$, $g(z) = 1/(z - 2)$ gives $g(0) = -\frac12$ and $g'(0) = -\frac14$. So $\frac{1}{z^2(z - 2)} = -\frac{1}{2z^2} - \frac{1}{4z} + \frac{1}{4(z - 2)}$.
3. Multiply both sides by $z$ and let $z \to \infty$. The left side tends to $0$ for $n \ge 2$, and the right side tends to $\frac1n \sum_k \omega^k$.
:::

## Exercises

::: solution exr:laur-annuli
1. Write $f = \frac{1}{z - 2} - \frac{1}{z - 1}$. On $|z| < 1$, $f(z) = \sum_{n \ge 0} (1 - 2^{-n-1}) z^n$. On $1 < |z| < 2$, $f(z) = -\sum_{n \ge 1} z^{-n} - \sum_{n \ge 0} 2^{-n-1} z^n$. On $|z| > 2$, $\frac{1}{z - 2} = \sum_{n \ge 1} 2^{n-1} z^{-n}$, so $f(z) = \sum_{n \ge 2} (2^{n-1} - 1) z^{-n}$.
2. $\frac{1}{z^2(1 - z)} = \sum_{n \ge 0} z^{n - 2} = z^{-2} + z^{-1} + 1 + z + \cdots$.
:::

::: solution exr:laur-types
1. $\frac{z^2 - 1}{z - 1} = z + 1$ for $z \ne 1$: removable, with the value $2$. $\frac{\sin z}{z^2} = \frac1z - \frac{z}{6} + \cdots$: a simple pole.
2. $z^2 \sin \frac1z = \sum_k (-1)^k z^{1 - 2k}/(2k + 1)!$ and $\cos \frac1z = \sum_k (-1)^k z^{-2k}/(2k)!$ have infinitely many negative powers: both are essential.
3. By @eq:laur-bernoulli, $\frac{1}{e^z - 1} = \frac1z \cdot \frac{z}{e^z - 1} = \frac1z - \frac12 + \frac{z}{12} - \cdots$. So the singularity is removable, with the value $-\frac12$.
:::

::: solution exr:laur-pole-orders
1. $(z^2 + 1)^2 = (z - i)^2 (z + i)^2$ has a zero of order $2$ at $i$: a pole of order $2$. At $0$, $\sin^2 z$ has a zero of order $2$ and $z$ one of order $1$, so @eq:laur-quotient gives a simple pole.
2. $z(e^z - 1)$ has a zero of order $2$ at $0$: a pole of order $2$. At $\pi$, $\sin^2 z$ has a zero of order $2$ and $z - \pi$ one of order $1$: a simple pole.
:::

::: solution exr:laur-principal-parts
1. $e^z = e \cdot e^{z - 1} = e (1 + (z - 1) + \cdots)$, so the principal part at $1$ is $\frac{e}{(z - 1)^2} + \frac{e}{z - 1}$.
2. $z \sin z = z^2 (1 - \frac{z^2}{6} + \cdots)$, so $\frac{1}{z \sin z} = \frac{1}{z^2} + \frac16 + \cdots$. The principal part is $\frac{1}{z^2}$.
3. $\cot$ has the period $\pi$, so $\cot z = \cot(z - k\pi)$, and @eq:laur-cot gives the principal part $\frac{1}{z - k\pi}$.
:::

::: solution exr:laur-integrals
1. $z^k e^{1/z} = \sum_{n \ge 0} z^{k - n}/n!$, and the power $z^{-1}$ has $n = k + 1$. So the integral is $2\pi i/(k + 1)!$ for $k \ge -1$, and $0$ for $k \le -2$.
2. The circle $C(0, 2)$ lies in $|z| > 1$, where the series of @ex:laur-three-annuli has no power $z^{-1}$. So the first integral is $0$. The circle $C(0, 1)$ lies in $0 < |z| < \pi$, where @eq:laur-cot has $c_{-1} = 1$. So the second integral is $2\pi i$.
:::

::: solution exr:laur-bessel
1. For $z \ne 0$ the series $\sum_j z^j/j!$ and $\sum_k z^{-k}/k!$ converge absolutely, so the products of their terms can be summed in any order. Collect the terms with $j - k = n$: $c_n = \sum_{k \ge \max(0, -n)} \frac{1}{(k + n)! \, k!}$. This is the stated formula for $n \ge 0$. The function does not change when $z$ is replaced by $1/z$, so $c_{-n} = c_n$ by @prop:laur-uniqueness.
2. Take $\rho = 1$ and $\zeta = e^{it}$ in @eq:laur-coefficients: $c_n = \frac{1}{2\pi} \int_0^{2\pi} e^{2 \cos t} e^{-int} \, dt$. The substitution $t \mapsto 2\pi - t$ shows that the part with $\sin nt$ is $0$ and that the integral of the cosine part over $[0, 2\pi]$ is twice the integral over $[0, \pi]$.
3. $c_0 = \sum 1/(k!)^2 = 2.279585$ and $c_1 = \sum 1/(k! (k + 1)!) = 1.590637$.
:::

::: solution exr:laur-bernoulli-numbers
1. With $n = 6$: $1 - \frac72 + \frac{21}{6} - \frac{35}{30} + 7B_6 = 0$, so $B_6 = \frac{1}{42}$. With $n = 8$: $1 - \frac92 + 6 - \frac{126}{30} + \frac{84}{42} + 9B_8 = 0$, so $B_8 = -\frac{1}{30}$.
2. With $c = \cot z$, $2 \cot 2z = (c^2 - 1)/c$, so $\cot z - 2\cot 2z = 1/c = \tan z$. By @eq:laur-cot,
$$ \tan z = \sum_{k \ge 1} \frac{(-4)^k (1 - 4^k) B_{2k}}{(2k)!} z^{2k - 1} = z + \frac{z^3}{3} + \frac{2z^5}{15} + \cdots , $$
for $0 < |z| < \pi/2$, where both series converge. The term with $k = 0$ cancels.
3. The radius is $\pi/2$. The function $\tan z$ is holomorphic on $|z| < \pi/2$, and it is not bounded near $\pm \pi/2$.
:::

::: solution exr:laur-tan-cot
1. The zeros of $\sin z$ are the points $k\pi$ (@prop:cps-trig-zeros), and $\cos k\pi = \pm 1 \ne 0$. So they are simple zeros, $\cot z$ has simple poles there, and @eq:laur-simple-pole gives $c_{-1} = \cos k\pi / \cos k\pi = 1$.
2. The zeros of $\cos z$ are the points $a = \frac{\pi}{2} + k\pi$, where $\sin a = \pm 1$. So $c_{-1} = \sin a / (-\sin a) = -1$.
3. With $h(z) = \sin \pi z$, $h'(n) = \pi \cos \pi n = (-1)^n \pi$. So $\pi \cot \pi z$ has $c_{-1} = \pi \cos \pi n / h'(n) = 1$, and $\pi/\sin \pi z$ has $c_{-1} = \pi/h'(n) = (-1)^n$.
:::

::: solution exr:laur-infinity-types
1. $\sin z = \sum (-1)^k z^{2k+1}/(2k + 1)!$ has infinitely many positive powers: essential at $\infty$. For $|z| > 1$, $\frac{z}{z^2 + 1} = z^{-1} - z^{-3} + \cdots$: removable at $\infty$ with the value $0$. $P(1/z)$ has only nonpositive powers: removable with the value $P(0)$.
2. The Laurent series on $A(0; 0, \infty)$ is the series at $0$ and at $\infty$. Removable at $0$ means $c_n = 0$ for $n < 0$, and removable at $\infty$ means $c_n = 0$ for $n > 0$. So $f = c_0$.
3. A pole at $0$ leaves finitely many $n < 0$ with $c_n \ne 0$, and a pole at $\infty$ leaves finitely many $n > 0$.
:::

::: solution exr:laur-laurent-proof
1. Let $|z - a| < \rho < \rho' < R$. The function $\zeta \mapsto f(\zeta)/(\zeta - z)$ is holomorphic on the annulus $A(a; \max(r, |z - a|), R)$, which contains both circles, so @eq:cint-annulus gives equal integrals. For fixed $\rho$, write the integral over $t \in [0, 2\pi]$ with $\zeta = a + \rho e^{it}$. The integrand is continuous in $(t, z)$ and holomorphic in $z \in D(a, \rho)$, so @prop:cif-integral-holomorphic shows that $f_1$ is holomorphic on $D(a, \rho)$. These discs cover $D(a, R)$.
2. The same argument works on $|z - a| > \rho$. Let $M = \max_{C(a, \rho)} |f|$. For $|z - a| \ge 2\rho$, $|\zeta - z| \ge |z - a|/2$, so $|f_2(z)| \le 2\rho M/|z - a| \to 0$.
3. @eq:cif-annulus is $f = f_1 + f_2$. If also $f = g_1 + g_2$, then $f_1 - g_1 = g_2 - f_2$ on the annulus. So the function equal to $f_1 - g_1$ on $D(a, R)$ and to $g_2 - f_2$ on $|z - a| > r$ is well defined and entire. It tends to $0$ at $\infty$, so it is bounded, and by @thm:cif-liouville it is the constant $0$.
4. The geometric series of the proof of @thm:laur-laurent give $f_1(z) = \sum_{n \ge 0} c_n (z - a)^n$ and $f_2(z) = \sum_{n \ge 1} c_{-n} (z - a)^{-n}$.
:::

::: solution exr:laur-riemann-proof
1. $(h(z) - h(a))/(z - a) = (z - a) f(z) \to 0$, so $h'(a) = 0$.
2. The function $h$ is holomorphic on $D'(a, r)$ and complex differentiable at $a$, so it is holomorphic on $D(a, r)$. By @thm:cif-analytic, $h(z) = \sum_n a_n (z - a)^n$ there, with $a_0 = h(a) = 0$ and $a_1 = h'(a) = 0$. So $f(z) = \sum_{n \ge 2} a_n (z - a)^{n - 2}$ for $z \ne a$, and the series is holomorphic on $D(a, r)$.
3. $f(z) = 1/(z - a)$ has $(z - a) f(z) = 1$, but $a$ is a pole.
:::

::: solution exr:laur-cw-proof
1. By @thm:laur-casorati-weierstrass, each $D'(a, 1/n)$ contains a point $z_n$ with $|f(z_n) - w| < 1/n$.
2. By @thm:laur-entire-polynomial, $\infty$ is an essential singularity of $f$, so $g(u) = f(1/u)$ has one at $0$. Part 1 gives $u_n \to 0$ with $g(u_n) \to w$. Put $z_n = 1/u_n$.
3. If $f^2$ were bounded near $a$, then $f$ would be bounded near $a$, and $a$ would be removable for $f$. If $|f^2| \to \infty$, then $|f| \to \infty$, and $a$ would be a pole of $f$. So $f^2$ is neither bounded near $a$ nor tends to $\infty$, and its singularity is essential.
:::

::: solution exr:laur-rational-proof
1. Near $a_j$, $f = g_j/(z - a_j)^{m_j}$ by @thm:laur-pole-order, so $Qf$ has a removable singularity there and extends to an entire function. At $\infty$, $f$ is bounded or has a pole of some order $m$, so $|f(z)| \le C |z|^m$ for large $|z|$, and $|Q f| \le C' |z|^{m + \deg Q}$. Then $u^{m + \deg Q} (Qf)(1/u)$ is bounded near $0$, so $Qf$ has a pole or a removable singularity at $\infty$. By @thm:laur-entire-polynomial, $Qf$ is a polynomial, and $f = (Qf)/Q$.
2. Write $f = P/Q$ without common zeros, $p = \deg P$, $q = \deg Q$. In $\mathbb{C}$, $f$ has $p$ zeros and $q$ poles, counted with order, by the fundamental theorem of algebra (@thm:cif-fta) and @eq:laur-quotient. With $P^*(u) = u^p P(1/u)$ and $Q^*(u) = u^q Q(1/u)$, polynomials with nonzero values at $0$, $f(1/u) = u^{q - p} P^*(u)/Q^*(u)$. So at $\infty$ there is a zero of order $q - p$ if $q > p$ and a pole of order $p - q$ if $p > q$. In all, there are $\max(p, q)$ zeros and $\max(p, q)$ poles.
3. For $w \in \mathbb{C}$, $f - w$ is rational with the same poles as $f$, so it has $\max(p, q)$ zeros. The value $\infty$ is taken at the poles, $\max(p, q)$ times.
:::

::: solution exr:laur-little-picard
The function $f - a$ has the same finite order as $f$ and no zeros. By the fact from Chapter 11, $f - a = e^{p}$ for a polynomial $p$. Now $e^{p}$ omits the value $b - a \ne 0$, so $p$ omits the value $\operatorname{Log}(b - a)$. A polynomial that is not constant takes every value, by @thm:cif-fta. So $p$ is constant, and so is $f$.
:::

::: solution exr:laur-largest-annulus
1. Let $\rho_+ = 1/\limsup |c_n|^{1/n}$ and $\rho_- = \limsup |c_{-n}|^{1/n}$. The series converges on $A(a; r, R)$, so $\rho_- \le r < R \le \rho_+$. Its sum is holomorphic on $A(a; \rho_-, \rho_+)$ and equals $f$ on $A(a; r, R)$, so $f$ extends to $A(a; \rho_-, \rho_+)$. Conversely, let $F$ extend $f$ to $A(a; r', R')$. The Laurent series of $F$ converges to $f$ on $A(a; r, R)$, so by @prop:laur-uniqueness it has the coefficients $c_n$. It converges on $A(a; r', R')$, so $\rho_- \le r'$ and $\rho_+ \ge R'$. So $\rho_- = r^*$ and $\rho_+ = R^*$.
2. Since $1/\rho_2 > \limsup |c_n|^{1/n}$, $|c_n| \le \rho_2^{-n}$ for all $n$ beyond some $n_0$. The same holds for $c_{-n}$ with $\rho_1^n$. Take $C$ large enough for the finitely many other $n$.
3. $1/\sin z$ is holomorphic on $0 < |z| < \pi$ and not bounded near $0$ and near $\pm\pi$. So $r^* = 0$ and $R^* = \pi$, and $\limsup |c_n|^{1/n} = 1/\pi$.
:::

::: solution exr:laur-compute
1. The program gives $c_0 = 2.2795853$, $c_{\pm 1} = 1.5906369$, $c_{\pm 2} = 0.6889484$ and $c_{\pm 3} = 0.2127400$, which agree with @exr:laur-bessel to all printed digits. By @eq:laur-aliasing the error is near $c_{32} < 10^{-35}$, below the rounding error.
2. The values are $-1.7558$, $-1.2274$ and $-1.0356$, while $c_0 = -1$. On $|z| < 1$, $c_n = -1$ for $n \ge 0$ and $c_{-n} = 0$ for $n \ge 2$. So @eq:laur-aliasing gives $\tilde c_0 = -1 - \sum_{l \ge 1} 0.9^{lN} = -1 - 0.9^N/(1 - 0.9^N)$, which is the computed value. The circle lies close to the pole at $1$, so the error falls slowly with $N$.
:::

::: solution exr:laur-lean
The proof bounds $\|\sin z\|$ by $2\|z\|$ on the disc, from `Complex.sin_bound`, and then divides by $\|z\|$.

```lean
import Mathlib

open Metric Set

example : DifferentiableOn ℂ
    (Function.update (fun z : ℂ => Complex.sin z / z) 0
      ((nhdsWithin (0 : ℂ) {0}ᶜ).limUnder (fun z : ℂ => Complex.sin z / z)))
    (ball (0 : ℂ) 1) := by
  apply Complex.differentiableOn_update_limUnder_of_bddAbove (ball_mem_nhds 0 one_pos)
  · intro z hz
    have hz0 : z ≠ 0 := fun h => hz.2 (by simp [h])
    exact ((Complex.differentiable_sin z).div differentiableAt_id hz0).differentiableWithinAt
  · refine ⟨2, ?_⟩
    rintro _ ⟨z, ⟨hz1, hz0⟩, rfl⟩
    have h1 : ‖z‖ ≤ 1 := le_of_lt (by simpa using hz1)
    have hz0' : z ≠ 0 := fun h => hz0 (by simp [h])
    have hpos : 0 < ‖z‖ := norm_pos_iff.mpr hz0'
    have hb := Complex.sin_bound h1
    have h3 : ‖z - z ^ 3 / 6‖ ≤ ‖z‖ + ‖z‖ ^ 3 / 6 := by
      calc ‖z - z ^ 3 / 6‖ ≤ ‖z‖ + ‖z ^ 3 / 6‖ := norm_sub_le _ _
        _ = ‖z‖ + ‖z‖ ^ 3 / 6 := by simp [norm_pow]
    have h5 : ‖z‖ ^ 5 ≤ ‖z‖ := by
      simpa using pow_le_pow_of_le_one (norm_nonneg z) h1 (by norm_num : 1 ≤ 5)
    have h3' : ‖z‖ ^ 3 ≤ ‖z‖ := by
      simpa using pow_le_pow_of_le_one (norm_nonneg z) h1 (by norm_num : 1 ≤ 3)
    have hs : ‖Complex.sin z‖ ≤ 2 * ‖z‖ := by
      calc ‖Complex.sin z‖ = ‖(Complex.sin z - (z - z ^ 3 / 6)) + (z - z ^ 3 / 6)‖ := by
            rw [sub_add_cancel]
        _ ≤ ‖Complex.sin z - (z - z ^ 3 / 6)‖ + ‖z - z ^ 3 / 6‖ := norm_add_le _ _
        _ ≤ ‖z‖ ^ 5 / 100 + (‖z‖ + ‖z‖ ^ 3 / 6) := add_le_add hb h3
        _ ≤ 2 * ‖z‖ := by linarith
    show ‖Complex.sin z / z‖ ≤ 2
    rw [norm_div, div_le_iff₀ hpos]
    exact hs
```
:::
