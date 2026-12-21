---
title: Exercises
---

::: exercise exr:fser-de-moivre {level=1}
Write $\cos \theta$ and $\sin \theta$ with $e^{\pm i \theta}$, and find the coefficients of $\cos^2 \theta$ and of $\sin^3 \theta$. Deduce that $\sin^3 \theta = \frac14 (3 \sin \theta - \sin 3\theta)$.
:::

::: exercise exr:fser-pulse {level=1}
Let $0 < a < \pi$ and $f = \mathbf{1}_{[-a, a]}$ on $[-\pi, \pi]$.

1. Show that $\hat f(0) = a/\pi$ and $\hat f(n) = \sin(n a)/(\pi n)$ for $n \ne 0$.
2. The square wave is $2 \cdot \mathbf{1}_{[0, \pi]} - 1$ almost everywhere, and $\mathbf{1}_{[0, \pi]}$ is a translate of the pulse with $a = \pi/2$. Use @prop:fser-symmetries to recover the coefficients of the square wave.
:::

::: exercise exr:fser-exponential {level=1}
Let $a \ne 0$ be real and $f(\theta) = e^{a \theta}$ on $(-\pi, \pi)$, extended with the period $2\pi$.

1. Show that $\hat f(n) = (-1)^n \sinh(a\pi) / \big( \pi (a - i n) \big)$.
2. Derive the same formula from @eq:fser-jumps, using $f' = a f$ and the jump of $f$ at $\pi$.
3. Explain from part 2 why $|\hat f(n)|$ is of order $1/|n|$ and not smaller.
:::

::: exercise exr:fser-trig-poly {level=1}
Let $P(\theta) = \sum_{|n| \le N} c_n e^{i n \theta}$.

1. Show that $\hat P(n) = c_n$ for $|n| \le N$ and $\hat P(n) = 0$ for $|n| > N$, and that $S_M P = P$ for $M \ge N$.
2. Show that $P$ is real-valued if and only if $c_{-n} = \overline{c_n}$ for all $n$.
:::

::: exercise exr:fser-lean {level=1 lean=true}
In Lean with Mathlib, the circle of length $T$ is `AddCircle T`, the function $e_n$ is `fourier n`, and `fourierCoeff f n` is the coefficient of @def:fser-fourier-coefficient for the measure of mass $1$. For $T = 2\pi$, prove that the coefficients of `fourier n` are `Pi.single n 1`, the sequence that is $1$ at $n$ and $0$ elsewhere. Then prove that its coefficient at $m \ne n$ is $0$. This is @eq:fser-orthogonality.
:::

::: exercise exr:fser-translate-modulate {level=2}
Let $f \in L^1(\mathbb{T})$.

1. Find the coefficients of $f(\theta + a)$.
2. Show that $f(\theta + \pi) = -f(\theta)$ for almost every $\theta$ if and only if $\hat f(n) = 0$ for every even $n$. Check this on the square wave.
3. Find the coefficients of $f(\theta) \cos k\theta$ and of $f(\theta) \sin k\theta$ for $k \in \mathbb{Z}$.
:::

::: exercise exr:fser-real-even {level=2}
Let $f \in L^1(\mathbb{T})$. Show that $f$ is real almost everywhere if and only if $\hat f(-n) = \overline{\hat f(n)}$ for all $n$. Show that $f$ is even, in the sense that $f(-\theta) = f(\theta)$ for almost every $\theta$, if and only if $\hat f(-n) = \hat f(n)$ for all $n$. Which half of each statement needs @thm:fser-uniqueness?
:::

::: exercise exr:fser-abs-sine {level=2}
1. Show that $|\sin \theta|$ has $\hat f(0) = 2/\pi$, $\hat f(n) = -2/\big( \pi (n^2 - 1) \big)$ for even $n \ne 0$, and $\hat f(n) = 0$ for odd $n$.
2. Show that $|\sin \theta| = \frac{2}{\pi} - \frac{4}{\pi} \sum_{m \ge 1} \frac{\cos 2m\theta}{4m^2 - 1}$ for all $\theta$, with uniform convergence.
3. Deduce that $\sum_{m \ge 1} 1/(4m^2 - 1) = \frac12$, and check this by telescoping.
:::

::: exercise exr:fser-sawtooth-leibniz {level=2}
Chapter 2 proves that the series of the sawtooth converges to $\theta$ at each $\theta \in (-\pi, \pi)$. Assume this.

1. Why does @thm:fser-absolute-convergence not give it?
2. Put $\theta = \pi/2$, and deduce Leibniz's series $1 - \frac13 + \frac15 - \frac17 + \dots = \frac{\pi}{4}$.
:::

::: exercise exr:fser-sine-cubes {level=2}
1. Integrate @eq:fser-cosine-series from $0$ to $x$, and justify the integration term by term, to show that for $0 \le x \le 2\pi$
$$ \sum_{k = 1}^{\infty} \frac{\sin k x}{k^3} = \frac{\pi^2 x}{6} - \frac{\pi x^2}{4} + \frac{x^3}{12} . $$
2. Check the formula at $x = \pi$.
3. Put $x = \pi/2$, and show that $1 - \frac{1}{3^3} + \frac{1}{5^3} - \frac{1}{7^3} + \dots = \frac{\pi^3}{32} \approx 0.9689$.
:::

::: exercise exr:fser-poisson-convolution {level=2}
Let $0 \le r, s < 1$. Show that $P_r * P_s = P_{rs}$ at every point. Deduce that $P_s * (P_r * g) = P_{rs} * g$ for $g \in L^1(\mathbb{T})$.
:::

::: exercise exr:fser-dft-square {level=2 compute=true}
Apply @alg:fser-coefficients to the square wave, with $M$ even and the value $0$ at the jumps.

1. Show that $c_n = 0$ for even $n$ and $c_n = -\frac{2i}{M} \cot \frac{\pi n}{M}$ for odd $n$, while $\hat f(n) = -\frac{2i}{\pi n}$. Sum a geometric series.
2. With $\cot x = \frac1x - \frac{x}{3} + O(x^3)$, show that the error is about $2\pi n / (3 M^2)$.
3. Run the test of the Go package for $M = 1024$ and $|n| \le 50$. Find the largest error and the $n$ where it occurs, and compare with part 2.
:::

::: exercise exr:fser-riemann-lebesgue-translation {level=3}
This exercise gives a second proof of @thm:fser-riemann-lebesgue. Let $f \in L^1(\mathbb{T})$ and $n \ne 0$.

1. Use @prop:fser-symmetries to show that $2 \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \big( f(\theta) - f(\theta - \pi/n) \big) e^{-i n \theta} \, d\theta$.
2. Deduce that $|\hat f(n)| \le \frac12 \lVert f - f(\cdot - \pi/n) \rVert_1$, and finish the proof with @lem:fser-translation.
3. For $f$ with $|f(\theta) - f(\varphi)| \le C |\theta - \varphi|^\alpha$, where $0 < \alpha \le 1$, deduce that $|\hat f(n)| \le \frac{C}{2} (\pi / |n|)^\alpha$.
:::

::: exercise exr:fser-convolution-proof {level=3}
Prove parts 3 and 4 of @thm:fser-convolution.

1. Substitute $\varphi \mapsto \theta - \varphi$ to show $f * g = g * f$.
2. Use Fubini's theorem and part 1 of the theorem to show $(f * g) * k = f * (g * k)$ almost everywhere.
3. Let $g \in L^\infty(\mathbb{T})$. Show that the integral @eq:fser-convolution converges at every $\theta$, that $|(f * g)(\theta) - (f * g)(\theta')| \le \lVert f(\cdot + (\theta - \theta')) - f \rVert_1 \lVert g \rVert_\infty$, and that $\lVert f * g \rVert_\infty \le \lVert f \rVert_1 \lVert g \rVert_\infty$. Deduce with @lem:fser-translation that $f * g$ is continuous.
4. For $g \in L^p(\mathbb{T})$, prove $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$. Follow the proof of @prop:lsp-young-convolution, with Hölder's inequality for the measure $|f(\varphi)| \, d\varphi / 2\pi$.
:::

::: exercise exr:fser-bv-proof {level=3}
Let $f$ have bounded variation $W$ on $[-\pi, \pi]$ and $f(-\pi) = f(\pi)$, so that its periodic extension is a function on the circle with no extra jump.

1. Repeat the proof of @prop:fser-bounded-variation with the cyclic summation by parts $\sum_{k = 1}^{K} f_k (E_k - E_{k-1}) = \sum_{k = 1}^{K} (f_k - f_{k+1}) E_k$, where $f_{K+1} = f_1$. Deduce $|\hat f(n)| \le W / (2\pi |n|)$.
2. Show that equality holds for the square wave with $f(0) = f(\pm\pi) = 0$ at every odd $n$.
3. Let $g$ have bounded variation $V$ on $[-\pi, \pi]$, with no condition at the ends. Change $g(\pi)$ to $g(-\pi)$, and deduce @eq:fser-bv from part 1.
:::

::: exercise exr:fser-odd-fourth {level=3}
1. Let $g$ be the function of @prop:fser-cosine-series. Compute $\lVert g \rVert_2^2$, and use Parseval's identity to show $\sum_{n \ge 1} 1/n^4 = \pi^4/90$. Compare with @exr:hilb-basel-four.
2. Deduce that $\sum_{k \text{ odd}} 1/k^4 = \pi^4/96$.
3. Check part 2 by Parseval's identity for the triangle wave.
:::

::: exercise exr:fser-heat-ring {level=4 source=fourier1822}
Let $f \in L^1(\mathbb{T})$, and for $t > 0$ let $u(\theta, t) = \sum_{n \in \mathbb{Z}} \hat f(n) e^{-n^2 t} e^{i n \theta}$.

1. Show that for each $t_0 > 0$ the series and the series of its derivatives of all orders in $\theta$ and in $t$ converge uniformly on $\mathbb{T} \times [t_0, \infty)$. Deduce that $u$ solves @eq:fser-heat.
2. Show that $|u(\theta, t) - \hat f(0)| \le 2 \lVert f \rVert_1 e^{-t} / (1 - e^{-t})$, so the temperature tends to its mean.
3. Fourier's first series was $\cos y - \frac13 \cos 3y + \frac15 \cos 5y - \dots = \frac{\pi}{4}$ for $|y| < \frac{\pi}{2}$. Show that the left side is $\frac{\pi}{4}$ times the series of the square wave translated by $\frac{\pi}{2}$, and find the function it represents on $[-\pi, \pi]$.
:::

::: exercise exr:fser-riemann-lemma {level=4 source=riemann1867}
Riemann's form of the lemma works with partitions instead of approximation in $L^1$. Let $f$ be Riemann integrable on $[-\pi, \pi]$ and $n \ge 1$.

1. Split $[-\pi, \pi]$ into the $n$ intervals $I_j$ of length $2\pi/n$, and let $m_j$ and $M_j$ be the infimum and the supremum of $f$ on $I_j$. Show that $\int_{I_j} \cos n \theta \, d\theta = 0$, and deduce
$$ \Big| \int_{-\pi}^{\pi} f(\theta) \cos n\theta \, d\theta \Big| \le \sum_{j = 1}^{n} (M_j - m_j) \frac{2\pi}{n} . $$
2. Deduce that $\int f(\theta) \cos n\theta \, d\theta \to 0$, and the same for $\sin n\theta$.
3. Why does this argument fail for $f(\theta) = |\theta|^{-1/2}$, and how does the proof of @thm:fser-riemann-lebesgue cover that case?
:::
