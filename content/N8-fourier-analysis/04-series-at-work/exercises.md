---
title: Exercises
---

::: exercise exr:fwrk-ellipse {level=1}
Let $z(\theta) = 2 \cos\theta + i \sin\theta$, the ellipse with semi-axes $2$ and $1$.

1. Find the coefficients $c_n$ of $z$, and the area $A$ from @eq:fwrk-area.
2. Find $\frac{1}{2\pi} \int_{-\pi}^{\pi} |z'|^2$ from @eq:fwrk-area, and deduce $L \le 2\pi \sqrt{5/2} = 9.93459$ by the Cauchy-Schwarz inequality. Why is this not an equality?
3. The length is $L = 9.68845$. Compute $4\pi A/L^2$, and check @thm:fwrk-isoperimetric.
:::

::: exercise exr:fwrk-third {level=1}
Let $\alpha = \frac13$. Compute the averages $\frac1N \sum_{n=1}^{N} e^{2\pi i k n \alpha}$ for $N = 3, 6, 9, \dots$ and every integer $k$. For which $k$ does condition (3) of @thm:fwrk-weyl-criterion fail? Find an interval of length $\frac15$ that contains no fractional part of $n/3$.
:::

::: exercise exr:fwrk-cos3 {level=1}
Find the solution of the heat equation on the circle that starts as $f(\theta) = \cos 3\theta$. After what time is its largest value below $0.01$? Compare with the start $\cos\theta$.
:::

::: exercise exr:fwrk-digit-seven {level=1}
Find the limit of the proportion of $n \le N$ for which $2^n$ begins with the digit $7$. Find the limit of the proportion for which $2^n$ begins with the two digits $12$.
:::

::: exercise exr:fwrk-deltoid {level=2}
Let $z(\theta) = 2 e^{i\theta} + e^{-2i\theta}$, a curve with three cusps.

1. Find its signed area from @eq:fwrk-area.
2. Show that $|z'(\theta)| = 4 |\sin \frac{3\theta}{2}|$, and find its length $L$.
3. Compute $4\pi A/L^2$. The velocity vanishes at the cusps. Which step of the proof of @thm:fwrk-isoperimetric needs a velocity that does not vanish, and why does the inequality still hold here?
:::

::: exercise exr:fwrk-wirtinger-neumann {level=2}
Let $f$ be of class $C^1$ on $[0, \pi]$ with $\int_0^\pi f = 0$. Extend $f$ to an even function of period $2\pi$, and show that $\int_0^\pi f^2 \le \int_0^\pi (f')^2$. Find the cases of equality, and compare with @prop:fwrk-wirtinger-interval, where the ends are $0$ instead.
:::

::: exercise exr:fwrk-squares {level=2}
Van der Corput's difference theorem says: if for every integer $h \ge 1$ the sequence $x_{n+h} - x_n$ is uniformly distributed modulo $1$, then so is $x_n$ [@kuipers1974, Chapter 1]. Assume it.

1. Show that $n^2 \alpha$ is uniformly distributed modulo $1$ for irrational $\alpha$. Use @chk:fwrk-weyl.
2. Show by induction on $d \ge 1$ that $p(n)$ is uniformly distributed modulo $1$ when $p$ is a real polynomial of degree $d$ with an irrational leading coefficient. State the base case and the step.
:::

::: exercise exr:fwrk-log {level=2}
Let $x_n = \log n$, the natural logarithm. Let $c(N)$ be the number of $n \le N$ whose fractional part $\log n - \lfloor \log n \rfloor$ lies in $[0, \frac12)$.

1. Show that $c(N)/N \to \frac{1}{1 + \sqrt e} = 0.37754$ along $N = \lfloor e^M \rfloor$, $M = 1, 2, \dots$
2. Show that $c(N)/N \to \frac{\sqrt e}{1 + \sqrt e} = 0.62246$ along $N = \lfloor e^{M + 1/2} \rfloor$. Conclude that $\log n$ is not uniformly distributed modulo $1$.
:::

::: exercise exr:fwrk-energy {level=2}
Let $f \in L^2(\mathbb{T})$ and $u(\cdot, t) = H_t * f$.

1. Show by Parseval's identity that $\lVert u(\cdot, t) - \hat f(0) \rVert_2 \le e^{-t} \lVert f - \hat f(0) \rVert_2$.
2. For $t > 0$ show that $\frac{d}{dt} \lVert u(\cdot, t) \rVert_2^2 = -2 \lVert u_\theta(\cdot, t) \rVert_2^2$, and use @thm:fwrk-wirtinger to give a second proof of part 1.
:::

::: exercise exr:fwrk-block {level=2}
Let $g(\theta) = \sum_{k \ge 0} a^k \cos(b^k \theta)$ with $0 < a < 1$ and an integer $b \ge 2$. Show that $(T_{b^n - 1} - T_{b^{n-1} - 1}) * g = a^n \cos(b^n \theta)$ for $n \ge 1$. Show that $T_N * g$ is a partial sum of the series of $g$ exactly when the interval $(N + 1, 2N + 2)$ contains no power of $b$.
:::

::: exercise exr:fwrk-discrete-wirtinger {level=3}
Let $n \ge 3$, and let $x_0, \dots, x_{n-1}$ be real with $\sum_k x_k = 0$. Put $x_n = x_0$.

1. Prove that $\sum_{k=0}^{n-1} (x_{k+1} - x_k)^2 \ge 4 \sin^2 \frac{\pi}{n} \sum_{k=0}^{n-1} x_k^2$, with the discrete Fourier transform. Find the cases of equality.
2. Take $x_k = f(2\pi k/n)$ for a function $f$ of class $C^1$ with period $2\pi$ and mean $0$. Let $n \to \infty$ and recover @thm:fwrk-wirtinger, assuming that the sums converge to the integrals.
:::

::: exercise exr:fwrk-stability {level=3}
Let $C$, $L$, $A$ and $z$ be as in the proof of @thm:fwrk-isoperimetric.

1. Show that $n^2 - n \ge 2$ for every integer $n \ne 0, 1$, and deduce $\sum_{n \ne 0, 1} |c_n|^2 \le (L^2 - 4\pi A)/(8\pi^2)$.
2. Show that $\sum_{n \ne 0, 1} \frac{1}{n^2 - n} = 2$.
3. Prove that $|z(\theta) - c_0 - c_1 e^{i\theta}| \le \frac{1}{2\pi} \sqrt{2 (L^2 - 4\pi A)}$ for all $\theta$. So a curve with a small deficit is uniformly close to a circle.
:::

::: exercise exr:fwrk-two-dimensions {level=3}
A sequence of points $(x_n, y_n)$ of the plane is uniformly distributed modulo $1$ if for every box $[a, b) \times [c, d) \subset [0, 1)^2$ the proportion of $n \le N$ with the fractional parts in the box tends to $(b - a)(d - c)$.

1. Prove the analogue of @thm:fwrk-weyl-criterion with the averages of $e^{2\pi i (k x_n + l y_n)}$, $(k, l) \ne (0, 0)$. For the density of trigonometric polynomials in two variables, use the products $F_N(2\pi x) F_N(2\pi y)$ as good kernels.
2. Let $1$, $\alpha$ and $\beta$ be linearly independent over $\mathbb{Q}$. Prove that $(n\alpha, n\beta)$ is uniformly distributed modulo $1$.
3. Show that $(n\sqrt2, n(\sqrt2 + 1))$ is not.
:::

::: exercise exr:fwrk-backward {level=3}
The backward heat equation $u_t = -u_{\theta\theta}$ asks for the past temperatures.

1. Show that a solution of the form @eq:fwrk-heat-series would need the coefficients $e^{n^2 t} \hat f(n)$.
2. Let $f_N(\theta) = \frac1N \cos N\theta$. Show that $f_N \to 0$ uniformly, while the backward solutions at $t = 1$ have the largest values $\frac1N e^{N^2}$.
3. Suppose that a solution with $u(\cdot, T) \in L^2(\mathbb{T})$ exists for some $T > 0$. Show that $\hat f(n) = O(e^{-n^2 T})$, so $f$ has derivatives of all orders. Conclude that for $f(\theta) = |\theta|$ on $[-\pi, \pi]$ there is no backward solution.
:::

::: exercise exr:fwrk-weyl-differencing {level=4 source=weyl1916}
Weyl's paper of 1916 bounds a sum of numbers of absolute value $1$ by sums of their products with shifts.

1. Let $|u_n| \le 1$. Prove that $\big| \sum_{n=1}^{N} u_n \big|^2 \le N + 2 \sum_{h=1}^{N-1} \big| \sum_{n=1}^{N - h} u_{n+h} \overline{u_n} \big|$.
2. Let $\alpha$ be irrational, $k \ne 0$ and $u_n = e^{2\pi i k n^2 \alpha}$. Show that the inner sums are geometric, with absolute value at most $\min\big( N, 1/|\sin 2\pi k h \alpha| \big)$.
3. Given $\delta > 0$, use @thm:fwrk-equidistribution to show that the proportion of $h \le N$ with $|\sin 2\pi k h \alpha| < \delta$ tends to a limit that tends to $0$ with $\delta$. Deduce that $n^2 \alpha$ is uniformly distributed modulo $1$, without van der Corput's theorem.
:::

::: exercise exr:fwrk-hurwitz {level=4 source=hurwitz1902}
Hurwitz wrote his proof with real series. Let a curve of length $L$ run with constant speed in the time $2\pi$, with $x = \frac{a_0}{2} + \sum_{n \ge 1} (a_n \cos n\theta + b_n \sin n\theta)$ and $y = \frac{c_0}{2} + \sum_{n \ge 1} (c_n \cos n\theta + d_n \sin n\theta)$.

1. Prove that $L^2 = 2\pi^2 \sum_{n \ge 1} n^2 (a_n^2 + b_n^2 + c_n^2 + d_n^2)$ and $A = \pi \sum_{n \ge 1} n (a_n d_n - b_n c_n)$.
2. Deduce Hurwitz's identity $L^2 - 4\pi A = 2\pi^2 \sum_{n \ge 1} \big( (n a_n - d_n)^2 + (n b_n + c_n)^2 + (n^2 - 1)(c_n^2 + d_n^2) \big)$.
3. Find the case of equality from the identity, and compare with @eq:fwrk-deficit.
:::

::: exercise exr:fwrk-counts-compute {level=2 compute=true}
Use the program of @alg:fwrk-equidistribution with $\alpha = \sqrt2$.

1. Count the fractional parts of $n\sqrt2$, $n \le N$, in $[0, \frac12)$ for $N = 1000$ and $N = 10^6$. Check the counts $501$ and $500002$ with integers, as Section 4.4 explains.
2. Sort the fractional parts $x_{(1)} \le \dots \le x_{(N)}$ and compute $D_N = \max_i \max\big( \frac iN - x_{(i)}, x_{(i)} - \frac{i - 1}{N} \big)$ for $N = 10^2, 10^3, \dots, 10^6$. This is the largest error of the counts over the intervals $[0, t)$. Tabulate $N D_N / \log N$.
:::

::: exercise exr:fwrk-lean {level=2 lean=true}
In Lean with Mathlib, `fourierCoeffOn hab f n` is the coefficient of $f$ on an interval $[a, b]$, and `fourierCoeffOn_of_hasDerivAt` relates the coefficients of $f$ and $f'$. Let $f$ have the derivative $f'$ at every point of $[a, b]$, let $f'$ be integrable, and let $f(b) = f(a)$. For $n \ne 0$, prove that `fourierCoeffOn hab f n = (b - a) / (2 * π * I * n) * fourierCoeffOn hab f' n`. For $b - a = 2\pi$ this is the rule $\widehat{f'}(n) = in \hat f(n)$ of @prop:fser-derivative, used in Sections 4.2 and 4.3.
:::

## Talk about it

- Hurwitz's proof compares two sums term by term, and the comparison is $n^2 \ge n$. Explain to a classmate why this simple inequality carries the whole isoperimetric theorem, and what it hides about the curve.
- Weyl's criterion trades intervals for waves. Discuss why waves are easier to test than intervals, and what is lost when one passes back from waves to intervals.
- The heat equation smooths at once and cannot be run backward. Explain both facts with the factors $e^{-n^2 t}$, and say what they mean for a physical ring.
- Project: draw the Weierstrass function with $a = \frac12$ and $b = 2$, $3$ and $5$, and zoom in at a point of your choice. Measure how the height of the graph over an interval of width $h$ depends on $h$, and relate the exponent to $\log a/\log b$.
