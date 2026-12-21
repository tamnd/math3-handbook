---
title: Solutions
---

## Check yourself

::: answer chk:fser-examples
1. $2 \cos \theta = e^{i\theta} + e^{-i\theta}$ and $\sin 2\theta = (e^{2i\theta} - e^{-2i\theta})/(2i)$. So $c_0 = 3$, $c_1 = c_{-1} = 1$, $c_2 = -1/(2i) = i/2$, $c_{-2} = -i/2$, and $c_n = 0$ for $|n| > 2$.
2. Every term $\sin n\pi$ is $0$, so the sum is $0$. The periodic sawtooth jumps from $\pi$ to $-\pi$ at $\theta = \pi$, and the series takes the mean of the two sides. The value $\pi$ belongs to the closed interval $[-\pi, \pi]$, not to the function on the circle.
3. By @eq:fser-orthogonality the mean of $u$ is the coefficient $c_0 e^{0} = c_0$, which does not depend on $t$. In terms of the equation: $\frac{d}{dt} \int u \, d\theta = \int u_{\theta\theta} \, d\theta = u_\theta(\pi, t) - u_\theta(-\pi, t) = 0$ by periodicity.
:::

::: answer chk:fser-circle
1. $\theta^2$ and $|\sin \theta|$ have equal values at $\pm\pi$, so they extend. $e^\theta$ has $e^{-\pi} \ne e^{\pi}$. $\cos(\theta/2)$ has the value $0$ at both ends, so it extends to a continuous function, with a corner at $\pi$.
2. The square wave has $|f| = 1$ almost everywhere, so all three norms are $1$. For $|\theta|$: $\lVert f \rVert_1 = \frac{1}{2\pi} \cdot \pi^2 = \frac{\pi}{2}$, $\lVert f \rVert_2^2 = \frac{1}{2\pi} \cdot \frac{2\pi^3}{3} = \frac{\pi^2}{3}$, so $\lVert f \rVert_2 = \pi/\sqrt3$, and $\lVert f \rVert_\infty = \pi$.
3. $f(\cdot - a)$ and $f$ differ on two arcs of length $a$, near $0$ and near $\pi$, and there $|f(\theta - a) - f(\theta)| = 2$. So $\lVert f(\cdot - a) - f \rVert_1 = \frac{1}{2\pi} \cdot 2a \cdot 2 = 2a/\pi$, which tends to $0$.
:::

::: answer chk:fser-coefficients
1. $\cos \theta = (e_1 + e_{-1})/2$, so by the modulation rule $\hat g(n) = \frac12 \big( \hat f(n - 1) + \hat f(n + 1) \big)$.
2. $\hat f(0) = \frac{1}{2\pi} \int_0^{2\pi} \theta \, d\theta = \pi$. For $n \ne 0$, integration by parts gives $\int_0^{2\pi} \theta e^{-i n \theta} \, d\theta = 2\pi / (-i n)$, so $\hat f(n) = i/n$. The sawtooth of A2 is $(\pi - f)/2$, with the coefficients $0$ and $-i/(2n)$, as in @ex:cip-sawtooth.
3. $\theta^2$ is real, so $\hat f(-n) = \overline{\hat f(n)}$, and even, so $\hat f(-n) = \hat f(n)$ by the reflection rule. Together the coefficients are real, and $\hat f(-n) = \hat f(n)$. They are $2(-1)^n/n^2$ for $n \ne 0$.
:::

::: answer chk:fser-decay
1. $f(\pm\pi) = 0$ and $f'(\theta) = \pi^2 - 3\theta^2$ has $f'(\pm\pi) = -2\pi^2$, so $f$ is $C^1$ on $\mathbb{T}$. $f'$ is continuous on $\mathbb{T}$ and piecewise $C^1$, with $f'' = -6\theta$, $-6$ times the sawtooth. By @prop:fser-decay with $k = 2$, $\hat f(n) = \widehat{f''}(n) / (i n)^2 = -6 (-1)^n i / (n \cdot (-n^2)) = 6 (-1)^n i / n^3$.
2. No. For $f \in C^2(\mathbb{T})$, @prop:fser-decay with $k = 2$ gives $\sum n^4 |\hat f(n)|^2 < \infty$. But $n^4 / (1 + n^2)^2 \to 1$, so this sum diverges for $1/(1 + n^2)$. The bound @eq:fser-decay by itself does not decide it.
3. $|\theta|$ falls from $\pi$ to $0$ and rises to $\pi$, so $V = 2\pi$ and the bound is $2/|n|$. The true coefficients are $2/(\pi n^2)$ in size for odd $n$ and $0$ for even $n \ne 0$. The bound has the wrong order, since the triangle wave has no jump.
:::

::: answer chk:fser-riemann-lebesgue
1. $\hat f(0) = \frac14$, and for $n \ne 0$, $\hat f(n) = \frac{1}{2\pi} \int_0^{\pi/2} e^{-i n \theta} \, d\theta = \frac{1 - e^{-i n \pi/2}}{2\pi i n}$. Its size is at most $1/(\pi |n|)$, which tends to $0$.
2. Yes: $\int_{-\pi}^{\pi} |\theta|^{-1/2} \, d\theta = 4\sqrt\pi$, so $\lVert f \rVert_1 = 2/\sqrt\pi$. The lemma gives $\hat f(n) \to 0$, although $f$ is unbounded and the bound @eq:fser-decay does not apply.
3. No. The lemma gives $\hat f(n) \to 0$ for every $f \in L^1(\mathbb{T})$.
:::

::: answer chk:fser-convolution
1. $e_m * f = \hat f(m) e_m$. The square wave has $\hat f(2) = 0$ and $\hat f(1) = 2/(\pi i)$, so $e_2 * f = 0$ and $e_1 * f = \frac{2}{\pi i} e_1$.
2. $S_M f$ is the trigonometric polynomial with the coefficients $\hat f(n)$ for $|n| \le M$ and $0$ otherwise, by @eq:fser-orthogonality. $S_N$ keeps the coefficients with $|n| \le N$. What remains is $\hat f(n)$ for $|n| \le \min(N, M)$, which is $S_{\min(N, M)} f$.
3. $\widehat{f * f}(n) = \hat f(n)^2$, which is $(2/(\pi i n))^2 = -4/(\pi^2 n^2)$ for odd $n$ and $0$ for even $n$, $n = 0$ included. The triangle wave has $\pi/2$ at $0$ and $-2/(\pi n^2)$ at odd $n$. So $f * f$ and $\frac{2}{\pi} |\theta| - 1$ have the same coefficients. Both are continuous (by part 4 of @thm:fser-convolution for $f * f$), so by @thm:fser-uniqueness $f * f = \frac{2}{\pi} |\theta| - 1$ everywhere. At $\theta = 0$ both sides are $-1$.
:::

::: answer chk:fser-partial-sums
1. At $x = \pi$, $\sum (-1)^k / k^2 = -\pi^2/12$. So $\sum (-1)^{k+1} / k^2 = \pi^2/12$.
2. From the values: $|\hat f(n)| = 2/(\pi |n|)$ for odd $n$, and $\sum_{k \text{ odd}} 1/k$ diverges. From the jump: if the coefficients were summable, @thm:fser-absolute-convergence would make $f$ equal almost everywhere to a continuous function. A function equal to $-1$ on $(-\pi, 0)$ and to $1$ on $(0, \pi)$ is not.
3. $\theta^2$ has $2(-1)^n/n^2$, summable. $|\sin \theta|$ has $-2/(\pi(n^2 - 1))$ at even $n$, summable (@exr:fser-abs-sine). The sawtooth has $(-1)^n i/n$, not summable, and it has a jump.
:::

## Exercises

::: solution exr:fser-de-moivre
$\cos \theta = (e^{i\theta} + e^{-i\theta})/2$ and $\sin \theta = (e^{i\theta} - e^{-i\theta})/(2i)$. Then $\cos^2 \theta = \frac14 e^{2i\theta} + \frac12 + \frac14 e^{-2i\theta}$, with the coefficients $\frac14$ at $\pm 2$ and $\frac12$ at $0$. Cubing,
$$ \sin^3 \theta = \frac{e^{3i\theta} - 3 e^{i\theta} + 3 e^{-i\theta} - e^{-3i\theta}}{(2i)^3} , $$
and $1/(2i)^3 = i/8$. The coefficients are $c_3 = i/8$, $c_1 = -3i/8$, $c_{-1} = 3i/8$ and $c_{-3} = -i/8$. The function $\frac34 \sin \theta - \frac14 \sin 3\theta$ has $\frac34 \cdot \frac{1}{2i} = -\frac{3i}{8}$ at $1$ and $-\frac14 \cdot \frac{1}{2i} = \frac{i}{8}$ at $3$, and the conjugates at $-1$ and $-3$. The two trigonometric polynomials have the same coefficients, so they are equal.
:::

::: solution exr:fser-pulse
1. $\hat f(0) = \frac{1}{2\pi} \cdot 2a = a/\pi$. For $n \ne 0$,
$$ \hat f(n) = \frac{1}{2\pi} \int_{-a}^{a} e^{-i n \theta} \, d\theta = \frac{1}{2\pi} \cdot \frac{e^{-i n a} - e^{i n a}}{-i n} = \frac{\sin n a}{\pi n} . $$
2. $\mathbf{1}_{[0, \pi]}(\theta) = p(\theta - \pi/2)$, where $p$ is the pulse with $a = \pi/2$. By the translation rule its coefficients are $\frac12$ at $0$ and $e^{-i n \pi/2} \sin(n\pi/2)/(\pi n)$ for $n \ne 0$. The square wave $2 \cdot \mathbf{1}_{[0, \pi]} - 1$ has $2 \cdot \frac12 - 1 = 0$ at $0$, and $2 e^{-i n \pi/2} \sin(n\pi/2)/(\pi n)$ for $n \ne 0$. This is $0$ for even $n$. For odd $n = 2m + 1$, $e^{-i n \pi/2} = (-i)^n = (-1)^m (-i)$ and $\sin(n\pi/2) = (-1)^m$, so the product is $-i$. The coefficient is $-2i/(\pi n) = 2/(\pi i n)$, as in @ex:fser-three-waves.
:::

::: solution exr:fser-exponential
1. Since $e^{\pm i n \pi} = (-1)^n$,
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{(a - i n)\theta} \, d\theta = \frac{1}{2\pi} \cdot \frac{(-1)^n (e^{a\pi} - e^{-a\pi})}{a - i n} = \frac{(-1)^n \sinh(a\pi)}{\pi (a - i n)} . $$
2. $f$ is $C^1$ on $[-\pi, \pi]$ with one jump at $t_1 = \pi$, $J = f(-\pi^+) - f(\pi^-) = e^{-a\pi} - e^{a\pi} = -2 \sinh(a\pi)$. Since $f' = a f$, the integral in @eq:fser-jumps is $2\pi a \hat f(n)$. So for $n \ne 0$
$$ 2\pi \hat f(n) = \frac{1}{i n} \big( -2 \sinh(a\pi) (-1)^n + 2\pi a \hat f(n) \big) . $$
Multiply by $i n$ and collect: $2\pi \hat f(n) (i n - a) = -2 (-1)^n \sinh(a\pi)$, which is part 1. For $n = 0$ part 1 is a direct integral.
3. In part 2 the integral term $2\pi a \hat f(n)$ tends to $0$, so $|n \hat f(n)| \to |J|/(2\pi) = \sinh(|a|\pi)/\pi \ne 0$. The jump forces the order $1/|n|$. Part 1 shows it too: $|\hat f(n)| = \sinh(|a|\pi) / (\pi \sqrt{a^2 + n^2})$.
:::

::: solution exr:fser-trig-poly
1. By @eq:fser-orthogonality, $\hat P(n) = \sum_{|m| \le N} c_m \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m \theta} e^{-i n \theta} \, d\theta$, which is $c_n$ if $|n| \le N$ and $0$ otherwise. For $M \ge N$, $S_M P = \sum_{|n| \le M} \hat P(n) e_n = \sum_{|n| \le N} c_n e_n = P$.
2. $\overline{P} = \sum \overline{c_n} e_{-n} = \sum \overline{c_{-n}} e_n$. By part 1 two trigonometric polynomials are equal if and only if their coefficients agree. So $P = \overline{P}$ if and only if $c_n = \overline{c_{-n}}$ for all $n$.
:::

::: solution exr:fser-lean
`fourierCoeff_fourier` states the first claim for every period $T > 0$ that comes with an instance `Fact (0 < T)`. With this import Lean finds no such instance for $T = 2\pi$, so the file supplies it from `Real.two_pi_pos`. The second claim evaluates `Pi.single n 1` at $m \ne n$ by `Pi.single_eq_of_ne`.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open scoped Real

instance : Fact (0 < 2 * π) := ⟨Real.two_pi_pos⟩

example (n : ℤ) :
    fourierCoeff (T := 2 * π) (fourier n) = Pi.single n 1 :=
  fourierCoeff_fourier n

example (n m : ℤ) (h : m ≠ n) :
    fourierCoeff (T := 2 * π) (fourier n) m = 0 := by
  rw [fourierCoeff_fourier]
  exact Pi.single_eq_of_ne h 1
```

The code was checked with Lean 4.36.0 and Mathlib.
:::

::: solution exr:fser-translate-modulate
1. $f(\theta + a) = f(\theta - (-a))$, so its coefficients are $e^{i n a} \hat f(n)$.
2. By part 1, $g(\theta) = f(\theta + \pi)$ has $\hat g(n) = (-1)^n \hat f(n)$. If $g = -f$ almost everywhere, then $(-1)^n \hat f(n) = -\hat f(n)$, so $\hat f(n) = 0$ for even $n$. Conversely, if $\hat f(n) = 0$ for even $n$, then $\hat g(n) = -\hat f(n)$ for all $n$, and $g = -f$ almost everywhere by @thm:fser-uniqueness. For the square wave, $\operatorname{sign}(\theta + \pi) = 1 = -\operatorname{sign} \theta$ for $\theta \in (-\pi, 0)$, and the same on $(0, \pi)$. Its even coefficients are $0$.
3. $\cos k\theta = (e_k + e_{-k})/2$ and $\sin k\theta = (e_k - e_{-k})/(2i)$. By the modulation rule, $f \cos k\theta$ has $\frac12 \big( \hat f(n - k) + \hat f(n + k) \big)$ and $f \sin k\theta$ has $\frac{1}{2i} \big( \hat f(n - k) - \hat f(n + k) \big)$.
:::

::: solution exr:fser-real-even
If $f$ is real almost everywhere, then $f = \overline{f}$, and the conjugation rule gives $\hat f(n) = \overline{\hat f(-n)}$. Conversely, if $\hat f(-n) = \overline{\hat f(n)}$ for all $n$, then $\overline{f}$ has the coefficients $\overline{\hat f(-n)} = \hat f(n)$. So $f - \overline{f}$ has all coefficients $0$, and $f = \overline{f}$ almost everywhere by @thm:fser-uniqueness.

If $f$ is even, the reflection rule gives $\hat f(n) = \hat f(-n)$. Conversely, if $\hat f(-n) = \hat f(n)$, then $g(\theta) = f(-\theta)$ has $\hat g(n) = \hat f(-n) = \hat f(n)$, and $g = f$ almost everywhere by @thm:fser-uniqueness. In both statements the "if" half needs uniqueness; the "only if" half is a change of variable.
:::

::: solution exr:fser-abs-sine
1. $f$ is even, so $\hat f(n) = \frac{1}{\pi} \int_0^\pi \sin\theta \cos n\theta \, d\theta$, and $\sin \theta \cos n\theta = \frac12 \big( \sin(1 + n)\theta + \sin(1 - n)\theta \big)$. For $k \ne 0$, $\int_0^\pi \sin k\theta \, d\theta = (1 - (-1)^k)/k$. For even $n$ both $1 \pm n$ are odd, and
$$ \hat f(n) = \frac{1}{\pi} \Big( \frac{1}{1 + n} + \frac{1}{1 - n} \Big) = \frac{2}{\pi (1 - n^2)} = -\frac{2}{\pi (n^2 - 1)} . $$
At $n = 0$ this is $2/\pi$. For odd $n$, both $1 \pm n$ are even, and each integral is $0$; for $n = \pm 1$ one of them is $\int_0^\pi \sin 0 = 0$.
2. $f$ is continuous on $\mathbb{T}$, and $\sum_{n \text{ even}} 2/(\pi |n^2 - 1|) < \infty$. By @thm:fser-absolute-convergence, $S_N f \to f$ uniformly. The terms at $n = \pm 2m$ combine to $2 \hat f(2m) \cos 2m\theta = -\frac{4}{\pi} \frac{\cos 2m\theta}{4m^2 - 1}$.
3. At $\theta = 0$: $0 = \frac{2}{\pi} - \frac{4}{\pi} \sum_{m \ge 1} \frac{1}{4m^2 - 1}$, so the sum is $\frac12$. By telescoping, $\frac{1}{4m^2 - 1} = \frac12 \big( \frac{1}{2m - 1} - \frac{1}{2m + 1} \big)$, and the partial sums $\frac12 \big( 1 - \frac{1}{2M + 1} \big)$ tend to $\frac12$.
:::

::: solution exr:fser-sawtooth-leibniz
1. The coefficients $(-1)^n i/n$ have $\sum 1/|n| = \infty$. In fact no theorem can give uniform convergence: the partial sums are continuous, and the sawtooth on $\mathbb{T}$ has a jump at $\pi$.
2. At $\theta = \pi/2$ the term $\sin(n\pi/2)$ is $0$ for even $n$ and $(-1)^m$ for $n = 2m + 1$, where $(-1)^{n+1} = 1$. So the partial sums of $2 \sum (-1)^{n+1} \sin(n\pi/2)/n$ are twice those of $1 - \frac13 + \frac15 - \dots$, and they tend to $\pi/2$. The series of Leibniz has the sum $\pi/4$.
:::

::: solution exr:fser-sine-cubes
1. The series @eq:fser-cosine-series converges uniformly on $[0, 2\pi]$ by the M-test with $\sum 1/k^2$. By @thm:uniform-limit-integral we may integrate it term by term over $[0, x]$, and $\int_0^x \cos k t \, dt = \sin(k x)/k$. The right side integrates to $\frac{\pi^2 x}{6} - \frac{\pi x^2}{4} + \frac{x^3}{12}$.
2. At $x = \pi$ the left side is $0$, and the right side is $\pi^3 \big( \frac16 - \frac14 + \frac{1}{12} \big) = 0$.
3. At $x = \pi/2$, $\sin(k\pi/2)$ is $0$ for even $k$ and $(-1)^m$ for $k = 2m + 1$. The right side is $\frac{\pi^3}{12} - \frac{\pi^3}{16} + \frac{\pi^3}{96} = \frac{(8 - 6 + 1)\pi^3}{96} = \frac{\pi^3}{32} \approx 0.9689$.
:::

::: solution exr:fser-poisson-convolution
By part 2 of @thm:fser-convolution and @prop:fser-poisson-coefficients, $\widehat{P_r * P_s}(n) = r^{|n|} s^{|n|} = (rs)^{|n|} = \hat P_{rs}(n)$. So $P_r * P_s = P_{rs}$ almost everywhere by @thm:fser-uniqueness. Both sides are continuous: $P_{rs}$ by its closed form, and $P_r * P_s$ by part 4, since $P_s$ is bounded. Two continuous functions that differ at a point differ on an open arc, which has positive measure. So they agree everywhere.

For $g \in L^1(\mathbb{T})$ both $P_s * (P_r * g)$ and $P_{rs} * g$ have the coefficients $s^{|n|} r^{|n|} \hat g(n) = (rs)^{|n|} \hat g(n)$. They are equal almost everywhere by @thm:fser-uniqueness, and everywhere since both are continuous by part 4 (with part 3, which lets the bounded factor stand second).
:::

::: solution exr:fser-dft-square
1. With $\theta_j = 2\pi j/M$, the samples are $0$ at $j = 0$ and $j = M/2$, $1$ for $1 \le j < M/2$, and $-1$ for $M/2 < j < M$. Put $z = e^{-2\pi i n/M}$, so $z^{M/2} = (-1)^n$. Shifting the second range by $M/2$,
$$ c_n = \frac{1}{M} \big( 1 - (-1)^n \big) \sum_{j = 1}^{M/2 - 1} z^j . $$
This is $0$ for even $n$. For odd $n$, $z \ne 1$ and $z^{M/2} = -1$, so the geometric sum is $(z - z^{M/2})/(1 - z) = (1 + z)/(1 - z)$. With $z = e^{-i\alpha}$ and $\alpha = 2\pi n/M$,
$$ \frac{1 + z}{1 - z} = \frac{e^{i\alpha/2} + e^{-i\alpha/2}}{e^{i\alpha/2} - e^{-i\alpha/2}} = -i \cot \frac{\alpha}{2} , $$
so $c_n = -\frac{2i}{M} \cot \frac{\pi n}{M}$. The square wave has $\hat f(n) = 2/(\pi i n) = -2i/(\pi n)$.
2. With $x = \pi n/M$, $\frac{2}{M} \cot x = \frac{2}{\pi n} - \frac{2\pi n}{3 M^2} + O(n^3/M^4)$. So $c_n - \hat f(n) = \frac{2\pi i n}{3 M^2} + O(n^3/M^4)$, of size about $2\pi |n| / (3 M^2)$.
3. The test finds the largest error $9.8 \cdot 10^{-5}$ at $n = \pm 49$, the largest odd $|n| \le 50$. Part 2 gives $2\pi \cdot 49 / (3 \cdot 1024^2) \approx 9.79 \cdot 10^{-5}$. The error grows linearly in $n$, which is the bias of the trapezoid rule at a jump.
:::

::: solution exr:fser-riemann-lebesgue-translation
1. By the translation rule, $g(\theta) = f(\theta - \pi/n)$ has $\hat g(n) = e^{-i n \pi/n} \hat f(n) = -\hat f(n)$. So $\hat f(n) - \hat g(n) = 2 \hat f(n)$, and the left side is the coefficient of $f - g$ at $n$, which is the integral shown.
2. By @eq:fser-coefficient-bound applied to $f - g$, $2 |\hat f(n)| \le \lVert f - f(\cdot - \pi/n) \rVert_1$. As $|n| \to \infty$, $\pi/n \to 0$, and @lem:fser-translation with $p = 1$ makes the right side tend to $0$.
3. $|f(\theta) - f(\theta - \pi/n)| \le C (\pi/|n|)^\alpha$ for every $\theta$. So $\lVert f - f(\cdot - \pi/n) \rVert_1 \le C (\pi/|n|)^\alpha$, and part 2 gives $|\hat f(n)| \le \frac{C}{2} (\pi/|n|)^\alpha$.
:::

::: solution exr:fser-convolution-proof
1. Fix $\theta$ where @eq:fser-convolution converges absolutely, and put $\psi = \theta - \varphi$. The new range $[\theta - \pi, \theta + \pi]$ has length $2\pi$, so by @eq:fser-shift
$$ (f * g)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\psi) \, g(\theta - \psi) \, d\psi = (g * f)(\theta) . $$
2. By Tonelli's theorem and @eq:fser-shift,
$$ \frac{1}{(2\pi)^3} \int \int \int |f(\theta - \varphi - \psi)| \, |g(\psi)| \, |k(\varphi)| \, d\psi \, d\varphi \, d\theta = \lVert f \rVert_1 \lVert g \rVert_1 \lVert k \rVert_1 < \infty . $$
So for almost every $\theta$ the function $(\psi, \varphi) \mapsto f(\theta - \varphi - \psi) g(\psi) k(\varphi)$ is integrable. For such $\theta$, part 1 of the theorem makes $f * g \in L^1(\mathbb{T})$, and
$$ \big( (f * g) * k \big)(\theta) = \frac{1}{(2\pi)^2} \int \int f(\theta - \varphi - \psi) g(\psi) k(\varphi) \, d\psi \, d\varphi . $$
In the inner integral put $\chi = \psi + \varphi$ and use @eq:fser-shift. Then Fubini's theorem exchanges the order:
$$ \frac{1}{(2\pi)^2} \int f(\theta - \chi) \int g(\chi - \varphi) k(\varphi) \, d\varphi \, d\chi = \frac{1}{2\pi} \int f(\theta - \chi) (g * k)(\chi) \, d\chi = \big( f * (g * k) \big)(\theta) . $$
3. For every $\theta$, $|f(\theta - \varphi) g(\varphi)| \le \lVert g \rVert_\infty |f(\theta - \varphi)|$ for almost every $\varphi$, and $\frac{1}{2\pi} \int |f(\theta - \varphi)| \, d\varphi = \lVert f \rVert_1$ by @eq:fser-shift. So the integral converges, and $|(f * g)(\theta)| \le \lVert f \rVert_1 \lVert g \rVert_\infty$. Next,
$$ |(f * g)(\theta) - (f * g)(\theta')| \le \frac{\lVert g \rVert_\infty}{2\pi} \int_{-\pi}^{\pi} |f(\theta - \varphi) - f(\theta' - \varphi)| \, d\varphi . $$
With $u = \theta' - \varphi$ the integrand is $|f(u + (\theta - \theta')) - f(u)|$, so the right side is $\lVert f(\cdot + (\theta - \theta')) - f \rVert_1 \lVert g \rVert_\infty$. As $\theta' \to \theta$ it tends to $0$ by @lem:fser-translation.
4. For $p = 1$ this is part 1 and for $p = \infty$ it is part 3. Let $1 < p < \infty$, and let $\mu$ be the measure $|f(\varphi)| \, d\varphi / 2\pi$, of mass $\lVert f \rVert_1$. By part 3 of the theorem $|(f * g)(\theta)| \le \int |g(\theta - \varphi)| \, d\mu(\varphi)$, and by Hölder's inequality with $1$ and $|g(\theta - \cdot)|$,
$$ |(f * g)(\theta)|^p \le \lVert f \rVert_1^{p - 1} \int |g(\theta - \varphi)|^p \, d\mu(\varphi) . $$
Integrate over $\theta$ with $d\theta/2\pi$ and use Tonelli's theorem and @eq:fser-shift: $\lVert f * g \rVert_p^p \le \lVert f \rVert_1^{p - 1} \lVert g \rVert_p^p \lVert f \rVert_1$.
:::

::: solution exr:fser-bv-proof
1. As in the proof, $R = \sum_{k = 1}^{K} f_k (E_k - E_{k-1})$ with $E_0 = E_K$. Then
$$ R = \sum_{k = 1}^{K} f_k E_k - \sum_{k = 0}^{K - 1} f_{k+1} E_k = \sum_{k = 1}^{K} f_k E_k - \sum_{k = 1}^{K} f_{k+1} E_k , $$
since the term $f_1 E_0$ equals $f_{K+1} E_K$. So $|R| \le \frac{1}{|n|} \sum_{k = 1}^{K} |f_k - f_{k+1}|$. The last term is $|f(\pi) - f(\theta_1)| = |f(-\pi) - f(\theta_1)|$, so the sum runs over the partition $-\pi < \theta_1 < \dots < \theta_K = \pi$ and is at most $W$. The Riemann sum estimate of the proof is unchanged, and $2\pi |\hat f(n)| \le W/|n|$.
2. With $f(0) = f(\pm\pi) = 0$, the variation is $1 + 2 + 1 = 4$: from $0$ to $-1$ at $-\pi$, from $-1$ to $1$ through $0$, and from $1$ to $0$ at $\pi$. So $W/(2\pi |n|) = 2/(\pi |n|)$, which is $|\hat f(n)|$ for odd $n$.
3. Let $\tilde g = g$ on $[-\pi, \pi)$ and $\tilde g(\pi) = g(-\pi)$. It has the same coefficients as $g$. In a variation sum of $\tilde g$ over a partition of $[-\pi, \pi]$, only the last term changes, by at most $|g(\pi) - g(-\pi)| \le V$. So $\tilde g$ has variation $W \le 2V$, and part 1 gives $|\hat g(n)| \le 2V/(2\pi |n|) = V/(\pi |n|)$.
:::

::: solution exr:fser-odd-fourth
1. With $u = x - \pi$, $g = \frac{u^2}{4} - \frac{\pi^2}{12}$ for $|u| \le \pi$. Then
$$ \int_{-\pi}^{\pi} \Big( \frac{u^4}{16} - \frac{\pi^2 u^2}{24} + \frac{\pi^4}{144} \Big) du = 2\pi^5 \Big( \frac{1}{80} - \frac{1}{72} + \frac{1}{144} \Big) = \frac{2\pi^5}{180} , $$
so $\lVert g \rVert_2^2 = \pi^4/180$. The coefficients are $0$ at $0$ and $1/(2n^2)$ otherwise, and @thm:hilb-parseval gives $\pi^4/180 = \sum_{n \ne 0} \frac{1}{4 n^4} = \frac12 \sum_{n \ge 1} \frac{1}{n^4}$. So $\sum 1/n^4 = \pi^4/90$, the value of @exr:hilb-basel-four.
2. The even terms give $\sum 1/(2m)^4 = \frac{1}{16} \cdot \frac{\pi^4}{90}$, so the odd terms give $\frac{15}{16} \cdot \frac{\pi^4}{90} = \frac{\pi^4}{96}$.
3. $\lVert |\theta| \rVert_2^2 = \pi^2/3$ (@chk:fser-circle). The coefficients are $\pi/2$ at $0$ and $-2/(\pi k^2)$ at odd $k$. Parseval gives $\frac{\pi^2}{3} = \frac{\pi^2}{4} + 2 \sum_{k \text{ odd}, k > 0} \frac{4}{\pi^2 k^4}$, so $\sum_{k \text{ odd}} 1/k^4 = \frac{\pi^2}{12} \cdot \frac{\pi^2}{8} = \frac{\pi^4}{96}$.
:::

::: solution exr:fser-heat-ring
1. A derivative of order $j$ in $\theta$ and $l$ in $t$ multiplies the term $n$ by $(i n)^j (-n^2)^l$. For $t \ge t_0$ its size is at most $\lVert f \rVert_1 |n|^{j + 2l} e^{-n^2 t_0}$, by @eq:fser-coefficient-bound. These bounds are summable, since $|n|^{m} e^{-n^2 t_0} \le C_m e^{-|n| t_0}$ for some constant $C_m$. By the M-test all these series converge uniformly, and by @thm:uniform-limit-derivative, applied to real and imaginary parts, they are the derivatives of $u$. Each term solves @eq:fser-heat, so $u$ does.
2. $|u(\theta, t) - \hat f(0)| \le \sum_{n \ne 0} \lVert f \rVert_1 e^{-n^2 t} \le 2 \lVert f \rVert_1 \sum_{n \ge 1} e^{-n t} = 2 \lVert f \rVert_1 \frac{e^{-t}}{1 - e^{-t}}$, since $n^2 \ge n$. This tends to $0$ as $t \to \infty$.
3. By @eq:fser-three-waves, $\operatorname{sign}(y + \frac{\pi}{2}) \sim \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\sin(k y + k\pi/2)}{k}$. For odd $k = 2m + 1$, $\sin(k y + k\pi/2) = (-1)^m \cos k y$. So Fourier's left side is $\frac{\pi}{4}$ times the series of $h(y) = \operatorname{sign}(y + \frac{\pi}{2})$, extended with the period $2\pi$. On $[-\pi, \pi]$, $h = 1$ for $|y| < \frac{\pi}{2}$ and $h = -1$ for $\frac{\pi}{2} < |y| \le \pi$. The series represents $\frac{\pi}{4}$ on $|y| < \frac{\pi}{2}$ and $-\frac{\pi}{4}$ on $\frac{\pi}{2} < |y| \le \pi$, and it is $0$ at $y = \pm\frac{\pi}{2}$.
:::

::: solution exr:fser-riemann-lemma
1. $I_j$ has length $2\pi/n$, a full period of $\cos n\theta$, so $\int_{I_j} \cos n\theta \, d\theta = 0$. Then
$$ \Big| \int_{I_j} f(\theta) \cos n\theta \, d\theta \Big| = \Big| \int_{I_j} \big( f(\theta) - m_j \big) \cos n\theta \, d\theta \Big| \le \int_{I_j} (f - m_j) \le (M_j - m_j) \frac{2\pi}{n} . $$
Sum over $j$.
2. Let $\varepsilon > 0$, $B = \sup |f|$, and by @thm:riemann-criterion let $P$ be a partition with $k$ points and $U(f, P) - L(f, P) < \varepsilon$. The intervals $I_j$ that contain no point of $P$ in their interior lie inside intervals of $P$. On such an $I_j$ the oscillation $M_j - m_j$ is at most that of the interval of $P$ around it. So these $I_j$ contribute at most $\varepsilon$ to the sum of part 1. At most $k$ intervals $I_j$ contain a point of $P$ in their interior, and they contribute at most $k \cdot 2B \cdot 2\pi/n$. So the sum is below $2\varepsilon$ for large $n$. The same argument works for $\sin n\theta$, whose integral over $I_j$ is also $0$.
3. $|\theta|^{-1/2}$ is unbounded near $0$, so $M_j = \infty$ on the interval at $0$, and the bound of part 1 is infinite. The function is not Riemann integrable, only improperly integrable. The proof of @thm:fser-riemann-lebesgue needs only $f \in L^1(\mathbb{T})$: it approximates $f$ in $L^1$ by step functions, and $|\hat f(n) - \hat g(n)| \le \lVert f - g \rVert_1$ controls the rest.
:::
