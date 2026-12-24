---
title: Oversampling
---

Real samples have small errors, and sometimes one is lost. At the Nyquist rate the first problem is serious and the second one has no repair. A slightly higher rate solves both.

## The weakness of sinc

Let the rate be $1$, and let each sample have an error of size at most $\varepsilon$. At a point $t$ the sampling series changes by at most $\varepsilon \sum_n |\operatorname{sinc}(t - n)|$. If $t$ is not an integer, then $|\sin \pi(t - n)| = |\sin \pi t|$ for every $n$. So this sum is $\frac{|\sin \pi t|}{\pi} \sum_n \frac{1}{|t - n|} = \infty$. At $t = \frac12$ the terms with $|n| \le 10$ give $2.75$, and those with $|n| \le 1000$ give $5.65$. If each error is $\varepsilon$ with the sign of $\operatorname{sinc}(\frac12 - n)$, the errors add up without a bound.

::: definition def:smpl-oversampling (Oversampling)
Let $f$ be band-limited to $[-\frac W2, \frac W2]$. To sample $f$ at a rate $F = \lambda W$ with $\lambda > 1$ is **oversampling** by the factor $\lambda$.
:::

::: lean def:smpl-oversampling
:::

For $\lambda > 1$ there are gaps of width $F - W$ between the copies of the spectrum. The box that cuts out one copy may then have sloping sides inside the gaps, and its kernel decays faster.

::: proposition prop:smpl-fast-kernel (Fast kernels) {lean="none: the formula with a fast kernel needs the sampling theorem with oversampling and Fourier inversion for the kernel, which Mathlib does not give in this form"}
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$, and let $F = \lambda W$ with $\lambda > 1$. Let $\hat g$ be a bounded measurable function that is $1$ for $|\xi| \le \frac W2$ and $0$ for $|\xi| \ge F - \frac W2$, and let $g(t) = \int \hat g(\xi)\, e^{2\pi i t\xi} \, d\xi$.

1. For every real $t$
$$ f(t) = \frac1F \sum_n f(n/F)\, g(t - n/F) , $$ {#eq:smpl-kernel-series}
and the sums over $|n| \le N$ converge uniformly in $t$.
2. If $\hat g$ falls from $1$ to $0$ along a straight line on each side, then $g(t) = F \operatorname{sinc}(Ft) \operatorname{sinc}((F - W)t)$. With samples $x[n]$ that satisfy $|x[n] - f(\frac nF)| \le \varepsilon$, the series in part 1 differs from $f(t)$ by at most $\varepsilon \sqrt{\frac{\lambda}{\lambda - 1}}$ at every $t$.
3. If $\hat g$ has derivatives of all orders, then for every $m$ there is a constant $C_m$ with $|g(t)| \le C_m (1 + |t|)^{-m}$.
:::

::: proof
*Part 1.* Let $T_N(\xi) = \frac1F \sum_{|n| \le N} f(\frac nF)\, e^{-2\pi i n\xi/F}$. By @thm:smpl-spectrum, $T_N$ converges in $L^2$ of each bounded interval to $\sum_k \hat f(\xi + kF)$. The copies with $k \ne 0$ are $0$ for $|\xi| < F - \frac W2$, up to a null set, and elsewhere $\hat g$ is $0$. Where $\hat f \ne 0$, $\hat g = 1$. So $\hat g\, T_N \to \hat f$ in $L^2(\mathbb{R})$. All these functions are $0$ for $|\xi| > F$, so the convergence is also in $L^1(\mathbb{R})$, by the Cauchy-Schwarz inequality. The inverse transform of $\hat g\, T_N$ is $\frac1F \sum_{|n| \le N} f(\frac nF)\, g(t - \frac nF)$. It differs from $f(t)$ by at most $\int |\hat g\, T_N - \hat f| \to 0$, at every $t$.

*Part 2.* Let $c = F - W$. The convolution of the boxes $\mathbf{1}_{[-F/2, F/2]}$ and $\frac1c \mathbf{1}_{[-c/2, c/2]}$ at $\xi$ is the fraction of the interval of length $c$ around $\xi$ that lies in $[-\frac F2, \frac F2]$. It is $1$ for $|\xi| \le \frac W2$, it is $0$ for $|\xi| \ge F - \frac W2$, and it is linear between. So it is $\hat g$, and $g$ is the product of the two inverse transforms, $F \operatorname{sinc}(Ft)$ and $\operatorname{sinc}(ct)$ (@ex:ftr-four, @thm:ftr-convolution).

Put $u = Ft$ and $a = \frac cF = 1 - \frac1\lambda$. The error is at most $\varepsilon \sum_n |\operatorname{sinc}(u - n) \operatorname{sinc}(a(u - n))|$. By the Cauchy-Schwarz inequality this sum is at most the square root of $\sum_n \operatorname{sinc}(u - n)^2$ times $\sum_n \operatorname{sinc}(a(u - n))^2$. The first sum is $1$ by @eq:psum-sinc-squares. The function $\operatorname{sinc}(a(u - s))$ of $s$ is band-limited to $[-\frac12, \frac12]$. So by @eq:psum-sampling-energy the second sum is $\int \operatorname{sinc}(as)^2 \, ds = \frac1a = \frac{\lambda}{\lambda - 1}$.

*Part 3.* For $t \ne 0$ integrate by parts $m$ times. This shows that $|g(t)|$ is at most a constant times $|t|^{-m}$. For $|t| \le 1$ use $|g(t)| \le \int |\hat g|$.
:::

@fig:smpl-kernels compares the two kernels for $\lambda = 2$.

::: figure fig:smpl-kernels {fig=c6-smpl-kernels width=0.95}
(a) The kernel $\operatorname{sinc}(u)$ (dashed) and the fast kernel $\operatorname{sinc}(u) \operatorname{sinc}(\frac u2)$ (solid), with $u = Ft$. (b) Their transforms, up to the factor $\frac1F$, a box and a trapezoid.
:::

At $\lambda = 2$ the error constant is at most $\sqrt2$, against $\infty$ at the Nyquist rate.

## A lost sample

Let the samples $f(\frac nF)$ be known for all $n$ except those in a finite set $E$. At the Nyquist rate they can be anything. For $\lambda > 1$ they cannot.

::: theorem thm:smpl-missing (Lost samples) {lean="none: the linear system for lost samples needs the oversampled sampling formula and the invertibility of an operator on band-limited functions, which Mathlib does not have"}
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$, let $F = \lambda W$ with $\lambda > 1$, and let $E \subset \mathbb{Z}$ be finite. Then the numbers $f(\frac nF)$ with $n \notin E$ determine all the others. The numbers $v_m = f(\frac mF)$, $m \in E$, are the only solution of the linear system
$$ v_m - \frac1\lambda \sum_{n \in E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) v_n = \frac1\lambda \sum_{n \notin E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) f(n/F) \qquad (m \in E) , $$ {#eq:smpl-missing}
and its matrix is symmetric and positive definite.
:::

::: proof
Take $\hat g = \mathbf{1}_{[-W/2, W/2]}$ in @prop:smpl-fast-kernel. Then @eq:smpl-kernel-series at $t = \frac mF$ reads $f(\frac mF) = \frac1\lambda \sum_n \operatorname{sinc}(\frac{m - n}{\lambda})\, f(\frac nF)$. The series converges absolutely, because both factors have a finite sum of squares. Move the terms with $n \in E$ to the left. This is @eq:smpl-missing.

Let $A$ be the matrix with the entries $\frac1\lambda \operatorname{sinc}(\frac{m - n}{\lambda}) = \frac{1}{2\pi} \int_{-\pi/\lambda}^{\pi/\lambda} e^{i(m - n)\omega} \, d\omega$, so $I - A$ is the matrix of the system. For complex numbers $v_n$, $n \in E$, let $V(\omega) = \sum_{n \in E} v_n e^{-in\omega}$. Then $\sum_{m,n} \overline{v_m} A_{mn} v_n$ is the integral of $\frac{1}{2\pi} |V|^2$ over $|\omega| \le \frac\pi\lambda$, and $\sum_n |v_n|^2$ is the same integral over $|\omega| \le \pi$. So $\sum_{m,n} \overline{v_m} (I - A)_{mn} v_n$ is the integral over the rest, $\frac\pi\lambda < |\omega| \le \pi$, and it is at least $0$. But $V$ is a power of $z = e^{-i\omega}$ times a polynomial in $z$. If $v \ne 0$, it has finitely many zeros on the circle $|z| = 1$, so the integral over the rest is positive. So the matrix is positive definite, and the system has one solution.
:::

For one lost sample, $E = \{0\}$, the system is a single equation, and it gives
$$ f(0) = \frac{1}{\lambda - 1} \sum_{n \ne 0} \operatorname{sinc}\Big( \frac n\lambda \Big) f(n/F) . $$ {#eq:smpl-one-lost}

::: example ex:smpl-lost-sample (One lost sample at twice the Nyquist rate)
Let $\lambda = 2$ and $F = 1$, so $f$ is band-limited to $[-\frac14, \frac14]$. For even $n \ne 0$ the factor $\operatorname{sinc}(\frac n2)$ is $0$. So $f(0) = \frac2\pi ( f(1) + f(-1) ) - \frac{2}{3\pi} ( f(3) + f(-3) ) + \cdots$. Test it on $f(t) = \operatorname{sinc}(\frac t4)^2$ with $f(0) = 1$. The samples are $f(\pm1) = \frac{8}{\pi^2}$ and $f(\pm3) = \frac{8}{9\pi^2}$. The terms with $|n| = 1$ give $1.0320$, those with $|n| \le 3$ give $0.9938$, and those with $|n| \le 5$ give $1.0021$.
:::

::: pitfall pit:smpl-many-lost
The smallest eigenvalue of $I - A$ tells how much the errors of the other samples can grow. For $\lambda = 2$ it is $0.5$ for one lost sample and $5.4 \cdot 10^{-7}$ for ten in a row. For ten the formula is correct and useless.
:::

::: check chk:smpl-oversampling
1. In @ex:smpl-lost-sample every odd sample has an error of size at most $\varepsilon$. Can the formula for $f(0)$ have an arbitrarily large error?
2. Why does the proof of @thm:smpl-missing fail for an infinite set $E$?
:::
