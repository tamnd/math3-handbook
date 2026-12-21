---
title: Solutions
---

## Check yourself

::: answer chk:ltwo-examples
1. The coefficients are $1$ at $3$, $2$ at $-1$ and $0$ elsewhere, so the energy is $1 + 4 = 5$.
2. Each of $n = 1$ and $n = -1$ has $|\hat f(n)|^2 = \frac{4}{\pi^2}$, and the pair carries twice this.
3. The square wave jumps at $0$ and $\pi$, so it is not continuous, and @prop:fser-derivative does not apply. Its derivative is $0$ almost everywhere, of energy $0$, while $\sum n^2 |\hat f(n)|^2 = \sum_{n \text{ odd}} \frac{4}{\pi^2}$ diverges.
:::

::: answer chk:ltwo-completeness
1. By @eq:ltwo-projection, $\lVert f - S_N f \rVert_2^2 = \sum_{|n| > N} |\hat f(n)|^2$, and the sum loses terms as $N$ grows.
2. The coefficients of $|\theta|$ are real and even in $n$, and those of $\operatorname{sign} \theta$ are $-\frac{2i}{\pi n}$ for odd $n$, odd in $n$. The terms $n$ and $-n$ of $\sum \overline{\hat f(n)} \hat g(n)$ cancel, and the mean is $0$. The integrand is odd, so its integral is $0$.
3. The proof uses $\frac{1}{2\pi} \int |F_N| = 1$, which follows from $F_N \ge 0$. The means of $|D_N|$ are the Lebesgue constants, which tend to infinity.
:::

::: answer chk:ltwo-riesz-fischer
1. No. Parseval's identity would give $\lVert f \rVert_2^2 = \sum_n 1 = \infty$.
2. $\sum_{n \ne 0} \frac{1}{n^2} = \frac{\pi^2}{3}$ is finite, so @thm:ltwo-riesz-fischer gives $f$. The function $f(-\theta)$ has the coefficients $\hat f(-n) = \hat f(n)$, so by uniqueness $f(-\theta) = f(\theta)$ almost everywhere, and $f$ is even. The function $\overline{f(-\theta)}$ has the coefficients $\overline{\hat f(n)} = \hat f(n)$, so $f(\theta) = \overline{f(-\theta)}$ almost everywhere. With evenness this gives $f(\theta) = \overline{f(\theta)}$, so $f$ is real.
3. The partial sums $\sum_{|n| \le N} c_n e_n$ form a Cauchy sequence in $L^2(\mathbb{T})$. Completeness gives a limit, and the limit is the function $f$.
:::

::: answer chk:ltwo-sobolev
1. $\lVert e_n \rVert_{H^s} = (1 + n^2)^{s/2}$. Since $\lVert e_n \rVert_2 = 1$ and $\lVert e_n \rVert_{H^1} = (1 + n^2)^{1/2}$ is unbounded, no constant $C$ works.
2. The triangle wave lies in $H^s$ for $s < \frac32$, so any $s$ with $\frac12 < s < \frac32$ works, for example $s = 1$.
3. $\lVert \cos \rVert_2^2 = \lVert \cos' \rVert_2^2 = \lVert \cos'' \rVert_2^2 = \frac12$, so @eq:ltwo-sobolev-norm gives $\frac12 (1 + 2 + 1) = 2$. By @def:ltwo-sobolev, $(1 + 1)^2 (\frac14 + \frac14) = 2$. So $\lVert \cos \rVert_{H^2} = \sqrt 2$.
:::

::: answer chk:ltwo-absolute
1. $e_1$ has the coefficient $1$ at $1$, and $1 + e_{-1}$ has $1$ at $0$ and at $-1$. The convolution gives $1$ at $n = 1$ and at $n = 0$. Directly, $e_1 (1 + e_{-1}) = e_1 + 1$.
2. @thm:ltwo-bernstein with $\alpha = 1$ gives $\sum |\hat f(n)| < \infty$. The formula gives $\sum |\hat f(n)| = \frac{\pi}{2} + \frac{4}{\pi} \cdot \frac{\pi^2}{8} = \pi$, which is $f(\pi)$, since $\hat f(n) (-1)^n = |\hat f(n)|$ for $n \ne 0$.
3. The square wave jumps, so it is not Hölder of any order. Its coefficients are not summable, since $\sum_{n \text{ odd}} \frac{2}{\pi |n|} = \infty$.
:::

::: answer chk:ltwo-measures
1. $\hat\delta_\pi(n) = e^{-in\pi} = (-1)^n$. It is positive definite by @thm:ltwo-herglotz, or directly, since the form equals $|\sum_j (-1)^j z_j|^2$.
2. The form is $\sum_{j,k} c_{j-k} z_j \overline{z_k} = 3 \cdot 1 + 4 \cdot (1 \cdot (-1)) = -1$: three diagonal terms and four terms with $|j - k| = 1$. So $c$ is not positive definite, and it is not the sequence of coefficients of a positive measure.
3. $\delta_0$, by uniqueness (@prop:ltwo-measure-unique).
:::

::: answer chk:ltwo-sums
1. $\zeta(6) = (-1)^{4} \frac{2^5 \pi^6}{6!} \cdot \frac{1}{42} = \frac{32 \pi^6}{720 \cdot 42} = \frac{\pi^6}{945}$.
2. For $k = 1$ the series $\sum \frac{1}{|n|}$ diverges, and $g_1$ jumps at $0$. The symmetric partial sums of $g_1$ at $0$ are $0$, since the terms $\pm n$ cancel. This is the mean of $g_1(0+) = B_1(0) = -\frac12$ and $g_1(0-) = B_1(1) = \frac12$, as @thm:fejr-jordan predicts.
3. $B_2(\frac12) = -\frac{1}{12}$, and the right side is $\frac{1}{2\pi^2} \sum_{n \ne 0} \frac{(-1)^n}{n^2} = \frac{1}{\pi^2} \sum_{n \ge 1} \frac{(-1)^n}{n^2}$. So $\sum_{n \ge 1} \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}$.
:::

## Solutions

::: solution exr:ltwo-energy-wave
$\cos \theta = \frac12 (e_1 + e_{-1})$ and $2 \sin 3\theta = -i e_3 + i e_{-3}$. The energy is $\frac14 + \frac14 + 1 + 1 = \frac52$. Directly, $\frac{1}{2\pi} \int \cos^2 = \frac12$, $\frac{1}{2\pi} \int 4 \sin^2 3\theta = 2$, and the cross term $\frac{1}{2\pi} \int 4 \cos \theta \sin 3\theta = 0$ by orthogonality.
:::

::: solution exr:ltwo-abs-sine
$\frac{1}{2\pi} \int \sin^2 = \frac12$. The mean carries $\frac{4}{\pi^2}$, and the pair $n = \pm 2m$ carries $\frac{8}{\pi^2 (4m^2 - 1)^2}$. So $\frac12 = \frac{4}{\pi^2} + \frac{8}{\pi^2} \sum_{m \ge 1} \frac{1}{(4m^2 - 1)^2}$, and the sum is $\frac{\pi^2}{8} (\frac12 - \frac{4}{\pi^2}) = \frac{\pi^2 - 8}{16}$.
:::

::: solution exr:ltwo-sobolev-sine
$\hat{\sin}(\pm 1) = \mp \frac{i}{2}$, so $\lVert \sin \rVert_{H^1}^2 = 2 \cdot 2 \cdot \frac14 = 1$. With @eq:ltwo-sobolev-norm, $\lVert \sin \rVert_2^2 + \lVert \cos \rVert_2^2 = \frac12 + \frac12 = 1$.
:::

::: solution exr:ltwo-lean
The lemma is stated for every $T$ with an instance `Fact (0 < T)`, which the file supplies for $T = 2\pi$. The measure `haarAddCircle` is a probability measure, so the integral is already the mean of $|f|^2$, and no factor $\frac{1}{2\pi}$ appears. On an interval, `tsum_sq_fourierCoeffOn` has the factor $(b - a)^{-1}$.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open scoped Real
open MeasureTheory AddCircle

instance : Fact (0 < 2 * π) := ⟨Real.two_pi_pos⟩

example (f : Lp ℂ 2 (haarAddCircle (T := 2 * π))) :
    ∑' n : ℤ, ‖fourierCoeff f n‖ ^ 2 = ∫ t : AddCircle (2 * π), ‖f t‖ ^ 2 ∂haarAddCircle :=
  tsum_sq_fourierCoeff f

example : IsProbabilityMeasure (haarAddCircle (T := 2 * π)) := inferInstance

example (f : ℝ → ℂ) (hf : MemLp f 2 (volume.restrict (Set.Ioc (-π) π))) :
    ∑' n : ℤ, ‖fourierCoeffOn (by linarith [Real.pi_pos] : -π < π) f n‖ ^ 2
      = (π - -π)⁻¹ • ∫ x in -π..π, ‖f x‖ ^ 2 :=
  tsum_sq_fourierCoeffOn _ hf
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:ltwo-polarized
1. Apply @eq:ltwo-parseval to $i^k f + g$, whose coefficients are $i^k \hat f(n) + \hat g(n)$. For complex numbers $a, b$ the same identity $4 \overline{a} b = \sum_k i^k |i^k a + b|^2$ holds. Summing over $n$ gives $4 \langle f, g \rangle = 4 \sum_n \overline{\hat f(n)} \hat g(n)$.
2. $fg \in L^1$ by the Cauchy-Schwarz inequality. Let $u = \overline{f} e_n$. Then $\hat u(m) = \overline{\hat f(n - m)}$, and $\widehat{fg}(n) = \langle u, g \rangle = \sum_m \hat f(n - m) \hat g(m)$ by part 1. The series converges absolutely by the Cauchy-Schwarz inequality for sequences.
:::

::: solution exr:ltwo-dirac-lebesgue
$|\hat\mu(n)|^2 = \iint e^{-in(\theta - \varphi)} \, d\mu(\theta) \, d\mu(\varphi)$ by Fubini's theorem. Summing over $|n| \le N$ gives $D_N(\theta - \varphi)$ under the integral, since $D_N$ is even. The functions $D_N(t)/(2N + 1)$ are bounded by $1$, and tend to $1$ at $t \in 2\pi\mathbb{Z}$ and to $0$ elsewhere, since $|D_N(t)| \le 1/|\sin(t/2)|$. The measure $\mu \times \mu$ is finite, so dominated convergence gives the limit $(\mu \times \mu)(\{\theta = \varphi\})$. By Fubini this is $\int \mu(\{\varphi\}) \, d\mu(\varphi) = \sum_a \mu(\{a\})^2$, a sum over the countably many atoms. If $\hat\mu(n) \to 0$ the means tend to $0$, so there are no atoms.
:::

::: solution exr:ltwo-sawtooth-sobolev
$\hat f(n) = \frac{(-1)^n i}{n}$ for $n \ne 0$ and $\hat f(0) = 0$. So $\lVert f \rVert_{H^s}^2 = 2 \sum_{n \ge 1} (1 + n^2)^s n^{-2}$, whose terms are of the order $n^{2s - 2}$. It converges exactly for $2s - 2 < -1$, that is $s < \frac12$. Directly, $\frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^2 \, d\theta = \frac{\pi^2}{3}$, and by Parseval $\lVert f \rVert_2^2 = 2 \zeta(2) = \frac{\pi^2}{3}$.
:::

::: solution exr:ltwo-poisson-positive
By part 1 of @prop:fejr-poisson-good, $P_r$ has the coefficients $r^{|n|}$, with an absolutely convergent series. The measure $d\mu = P_r(\theta) \, d\theta / 2\pi$ is positive, since $P_r(\theta) = \frac{1 - r^2}{1 - 2r \cos \theta + r^2} > 0$, and $\hat\mu(n) = \hat P_r(n) = r^{|n|}$. By the easy direction of @thm:ltwo-herglotz the sequence is positive definite. Its total mass is $\hat P_r(0) = 1 = c_0$.
:::

::: solution exr:ltwo-wiener-inverse
1. $(1 + q e^{i\theta})(1 + q e^{-i\theta}) = 1 + q^2 + 2q \cos \theta$, and $\frac{1 + q^2}{2q} = 2$ since $q^2 - 4q + 1 = 0$. As $0 < q < 1$, $\frac{1}{1 + q e^{\pm i\theta}} = \sum_{j \ge 0} (-q)^j e^{\pm ij\theta}$. For $n \ge 0$ the coefficient of $e^{in\theta}$ in the product is $2q \sum_{k \ge 0} (-q)^{n+k} (-q)^k = \frac{2q}{1 - q^2} (-q)^n$. Since $\frac{1}{q} = 2 + \sqrt 3$, $\frac{2q}{1 - q^2} = \frac{2}{1/q - q} = \frac{1}{\sqrt 3}$. The case $n < 0$ follows by symmetry.
2. $\sum_n |\widehat{1/f}(n)| = \frac{1}{\sqrt 3} \frac{1 + q}{1 - q} = \frac{1}{\sqrt 3} \cdot \frac{3 - \sqrt 3}{\sqrt 3 - 1} = 1$. At $\theta = \pi$ the terms are $\widehat{1/f}(n) (-1)^n = |\widehat{1/f}(n)|$, and the series converges to $\frac{1}{2 + \cos \pi} = 1$.
:::

::: solution exr:ltwo-algebra
1. By @thm:fser-absolute-convergence, $f$ and $g$ are equal almost everywhere to continuous functions, so they lie in $L^2(\mathbb{T})$. Part 2 of @exr:ltwo-polarized gives $\widehat{fg}(n) = \sum_m \hat f(m) \hat g(n - m)$. Summing the absolute values over $n$ and exchanging the sums of nonnegative terms gives $\sum_n |\widehat{fg}(n)| \le \sum_m |\hat f(m)| \sum_k |\hat g(k)|$.
2. $\sum_n |\hat f(n)| = \sum_k k^{-2} < \infty$. But $\lVert f \rVert_{H^s}^2 = \sum_k (1 + 4^k)^s k^{-4} \ge \sum_k 4^{ks} k^{-4} = \infty$ for $s > 0$.
:::

::: solution exr:ltwo-bernoulli-parseval
$\lVert g_k \rVert_2^2 = \int_0^1 B_k^2$, and $\sum_{n \ne 0} \frac{(k!)^2}{(2\pi n)^{2k}} = \frac{2 (k!)^2 \zeta(2k)}{(2\pi)^{2k}}$. For $k = 1$, $\int_0^1 (x - \frac12)^2 \, dx = \frac{1}{12}$ and $\frac{2 \zeta(2)}{4\pi^2} = \frac{1}{12}$. For $k = 2$, write $B_2^2 = (x^2 - x)^2 + \frac13 (x^2 - x) + \frac{1}{36}$. Since $\int_0^1 (x^2 - x)^2 \, dx = \frac{1}{30}$ and $\int_0^1 (x^2 - x) \, dx = -\frac16$, the integral is $\frac{1}{30} - \frac{1}{18} + \frac{1}{36} = \frac{1}{180}$. The formula gives $\frac{8 \zeta(4)}{16 \pi^4} = \frac{1}{180}$.
:::

::: solution exr:ltwo-basel-compute
The test of the package gives $N (\frac{\pi^2}{6} - s_N) = 0.95166$, $0.99502$, $0.9995$ and $0.9999995$ for $N = 10, 100, 1000, 10^6$, close to $1 - \frac{1}{2N}$. For the bounds, $\frac{1}{n^2}$ lies between $\frac{1}{n(n+1)} = \frac1n - \frac{1}{n+1}$ and $\frac{1}{n(n-1)} = \frac{1}{n-1} - \frac1n$, and the sums over $n > N$ telescope to $\frac{1}{N+1}$ and $\frac{1}{N}$. A float64 sum near $1.64$ carries an error of about $10^{-16}$ per addition. Adding the large terms first rounds each small term against a sum near $1.64$, and $10^6$ such roundings can reach $10^{-10}$, a relative error of $10^{-4}$ in a tail of size $10^{-6}$. Adding the small terms first keeps them from being lost against a large running sum.
:::

::: hint exr:ltwo-abel-proof
$A_r f = P_r * f$, and @cor:fejr-dirichlet-problem gives $A_r f \to f$ in $L^2$. For $r < 1$ the coefficients $r^{|n|} \hat f(n)$ are summable, so the energy of $A_r f$ is computed term by term from the uniformly convergent series. The sums $\sum r^{2|n|} |\hat f(n)|^2$ increase to $\sum |\hat f(n)|^2$.
:::

::: hint exr:ltwo-sobolev-holder
With $A^2 = \lVert f \rVert_{H^s}^2$, the low part is at most $h A (\sum_{|n| \le 1/h} n^2 (1 + n^2)^{-s})^{1/2}$, of order $h \cdot h^{s - 3/2}$ since $2 - 2s > -1$. The high part is at most $2A (\sum_{|n| > 1/h} n^{-2s})^{1/2}$, of order $h^{s - 1/2}$.
:::

::: hint exr:ltwo-zygmund
The block bound becomes $\sum_{n \in B_j} |\hat f(n)|^2 \le C' h^{1 + \alpha}$ with $h = \pi/2^{j+2}$. The Cauchy-Schwarz step then gives a block sum of order $2^{j/2} \cdot 2^{-j(1+\alpha)/2} = 2^{-j\alpha/2}$, a geometric series.
:::

::: hint exr:ltwo-herglotz-abel
For $n = j - k \ge 0$, the pairs with $j - k = n$ contribute $\sum_{k \ge 0} r^{n + 2k} = \frac{r^n}{1 - r^2}$. Positivity comes from the form with $z_j = r^j e^{ij\theta}$, $j \le N$, as $N \to \infty$. Then $\frac{1}{2\pi} \int f q_r$ defines positive functionals with $\Lambda_r e_{-n} = r^{|n|} c_n$, and the rest of the proof is unchanged.
:::

::: hint exr:ltwo-bernstein-modulus
The block bound of the proof becomes $\sum_{n \in B_j} |\hat f(n)|^2 \le \frac12 \omega_f(\pi / 2^{j+1})^2$, and $\omega_f(\pi \delta) \le 4 \omega_f(\delta)$.
:::

::: hint exr:ltwo-herglotz-harmonic
For part 2, expand $\frac{e^{i\theta} + z}{e^{i\theta} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-in\theta}$ and integrate against $\mu$ term by term. For part 3, a positive harmonic function on the disc is the real part of a holomorphic function, and the real part of the kernel is the Poisson kernel.
:::
