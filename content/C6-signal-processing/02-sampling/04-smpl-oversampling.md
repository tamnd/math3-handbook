---
title: Oversampling
---

The sampling theorem needs exact samples and all of them. Real samples have small errors, and sometimes one is lost. At the Nyquist rate the first problem is serious and the second one has no repair. A slightly higher rate solves both.

## The weakness of sinc

Let the rate be $1$, and let each sample have an error of size at most $\varepsilon$. At a point $t$ the sampling series changes by at most $\varepsilon \sum_n |\operatorname{sinc}(t - n)|$. How large is this sum? If $t$ is not an integer, then $|\sin \pi(t - n)| = |\sin \pi t|$ for every $n$, so
$$ \sum_{n \in \mathbb{Z}} |\operatorname{sinc}(t - n)| = \frac{|\sin \pi t|}{\pi} \sum_{n \in \mathbb{Z}} \frac{1}{|t - n|} = \infty . $$ {#eq:smpl-sinc-diverges}
At $t = \frac12$ the terms with $|n| \le 10$ give $2.75$, those with $|n| \le 100$ give $4.18$, and those with $|n| \le 1000$ give $5.65$. The sum grows like a logarithm. If each error is $\varepsilon$ with the sign of $\operatorname{sinc}(\frac12 - n)$, then the errors add up without a bound, although each of them is small.

::: definition def:smpl-oversampling (Oversampling)
Let $f$ be band-limited to $[-\frac W2, \frac W2]$. To sample $f$ at a rate $F = \lambda W$ with $\lambda > 1$ is **oversampling** by the factor $\lambda$.
:::

For $\lambda > 1$ there are gaps of width $F - W$ between the copies of the spectrum. The box that cuts out one copy may then have sloping sides, as long as the slopes stay inside the gaps. A smoother box has a kernel that decays faster.

::: proposition prop:smpl-fast-kernel (Fast kernels)
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$, and let $F = \lambda W$ with $\lambda > 1$. Let $\hat g$ be a bounded measurable function that is $1$ for $|\xi| \le \frac W2$ and $0$ for $|\xi| \ge F - \frac W2$, and let $g(t) = \int \hat g(\xi)\, e^{2\pi i t\xi} \, d\xi$.

1. For every real $t$
$$ f(t) = \frac1F \sum_{n \in \mathbb{Z}} f\Big( \frac nF \Big)\, g\Big( t - \frac nF \Big) , $$ {#eq:smpl-kernel-series}
and the sums over $|n| \le N$ converge uniformly in $t$.
2. If $\hat g$ falls from $1$ to $0$ along a straight line on each side, then $g(t) = F \operatorname{sinc}(Ft) \operatorname{sinc}((F - W)t)$. With samples $x[n]$ that satisfy $|x[n] - f(\frac nF)| \le \varepsilon$, the series in part 1 differs from $f(t)$ by at most $\varepsilon \sqrt{\frac{\lambda}{\lambda - 1}}$ at every $t$.
3. If $\hat g$ has derivatives of all orders, then for every $m$ there is a constant $C_m$ with $|g(t)| \le C_m (1 + |t|)^{-m}$.
:::

::: proof
*Part 1.* Let $T_N(\xi) = \frac1F \sum_{|n| \le N} f(\frac nF)\, e^{-2\pi i n\xi/F}$. By @thm:smpl-spectrum, $T_N$ converges in $L^2$ of each bounded interval to $\sum_k \hat f(\xi + kF)$. Multiply by $\hat g$. If $k \ne 0$ and $\hat f(\xi + kF) \ne 0$, then $|\xi + kF| \le \frac W2$ apart from a null set, so $|\xi| \ge F - \frac W2$ and $\hat g(\xi) = 0$. Only $k = 0$ is left, and there $\hat g = 1$ where $\hat f \ne 0$. So $\hat g\, T_N \to \hat f$ in $L^2(\mathbb{R})$. All these functions are $0$ for $|\xi| > F$, so the convergence is also in $L^1(\mathbb{R})$, by the Cauchy-Schwarz inequality. The inverse transform of $\hat g\, T_N$ is $\frac1F \sum_{|n| \le N} f(\frac nF)\, g(t - \frac nF)$. It differs from $f(t)$ by at most $\int |\hat g\, T_N - \hat f| \to 0$, at every $t$.

*Part 2.* Let $c = F - W$. For each $\xi$ take the interval of length $c$ with the centre $\xi$, and the fraction of it that lies in $[-\frac F2, \frac F2]$. This fraction is $1$ for $|\xi| \le \frac{F - c}{2} = \frac W2$, it is $0$ for $|\xi| \ge \frac{F + c}{2} = F - \frac W2$, and it is linear between. So $\hat g$ is the convolution of the boxes $\mathbf{1}_{[-F/2, F/2]}$ and $\frac1c \mathbf{1}_{[-c/2, c/2]}$. Its inverse transform is the product of the two inverse transforms, $F \operatorname{sinc}(Ft)$ and $\operatorname{sinc}(ct)$ (@ex:ftr-four, @thm:ftr-convolution).

Put $u = Ft$ and $a = \frac cF = 1 - \frac1\lambda$. The error is at most $\varepsilon \sum_n |\operatorname{sinc}(u - n) \operatorname{sinc}(a(u - n))|$. By the Cauchy-Schwarz inequality this sum is at most the square root of $\sum_n \operatorname{sinc}(u - n)^2$ times $\sum_n \operatorname{sinc}(a(u - n))^2$. The first sum is $1$ by @eq:psum-sinc-squares. The function $s \mapsto \operatorname{sinc}(a(u - s))$ is band-limited to $[-\frac a2, \frac a2]$, inside $[-\frac12, \frac12]$. So by @eq:psum-sampling-energy the second sum is $\int \operatorname{sinc}(as)^2 \, ds = \frac1a = \frac{\lambda}{\lambda - 1}$.

*Part 3.* Integrate by parts $m$ times. The integral for $g(t)$ becomes $(-2\pi i t)^{-m} \int \hat g^{(m)}(\xi)\, e^{2\pi i t\xi} \, d\xi$ for $t \ne 0$, and its size is at most a constant times $|t|^{-m}$. For $|t| \le 1$ use $|g(t)| \le \int |\hat g|$.
:::

::: figure fig:smpl-kernels {fig=c6-smpl-kernels width=0.95}
(a) The kernel $\operatorname{sinc}(u)$ (dashed) and the fast kernel $\operatorname{sinc}(u) \operatorname{sinc}(\frac u2)$ for $\lambda = 2$ (solid), with $u = Ft$. (b) Their transforms, up to the factor $\frac1F$: a box that ends at $\pm\frac12$, and a trapezoid that is $1$ up to $\pm\frac14$ and $0$ from $\pm\frac34$ on.
:::

At $\lambda = 2$ the error constant is $\sqrt2$, against $\infty$ at the Nyquist rate. @fig:smpl-kernels shows the reason. The waves of the fast kernel fall like $\frac{1}{u^2}$, so far samples have little weight. In a computation this also saves work, because fewer terms of the series count.

## A lost sample

Let the samples $f(\frac nF)$ be known for all $n$ except those in a finite set $E$. At the Nyquist rate they can be anything, because every list with a finite sum of squares belongs to a function in $\mathcal{B}_F$. For $\lambda > 1$ the samples are no longer free.

::: theorem thm:smpl-missing (Lost samples)
Let $f$ be continuous and band-limited to $[-\frac W2, \frac W2]$, let $F = \lambda W$ with $\lambda > 1$, and let $E \subset \mathbb{Z}$ be finite. Then the numbers $f(\frac nF)$ with $n \notin E$ determine all the others. The numbers $v_m = f(\frac mF)$, $m \in E$, are the only solution of the linear system
$$ v_m - \frac1\lambda \sum_{n \in E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) v_n = \frac1\lambda \sum_{n \notin E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) f\Big( \frac nF \Big) \qquad (m \in E) , $$ {#eq:smpl-missing}
and its matrix is symmetric and positive definite.
:::

::: proof
Take $\hat g = \mathbf{1}_{[-W/2, W/2]}$ in @prop:smpl-fast-kernel. Then $g(t) = W \operatorname{sinc}(Wt)$, and @eq:smpl-kernel-series at $t = \frac mF$ reads $f(\frac mF) = \frac1\lambda \sum_n \operatorname{sinc}(\frac{m - n}{\lambda})\, f(\frac nF)$. The series converges absolutely, because both factors have a finite sum of squares. Move the terms with $n \in E$ to the left. This is @eq:smpl-missing.

Let $I - A$ be the matrix of the system. The entry of $A$ at $(m, n)$ is
$$ \frac1\lambda \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) = \frac{1}{2\pi} \int_{-\pi/\lambda}^{\pi/\lambda} e^{i(m - n)\omega} \, d\omega . $$
Let $v$ be a vector with complex entries $v_n$, $n \in E$, and let $V(\omega) = \sum_{n \in E} v_n e^{-in\omega}$. Then
$$ \sum_{m, n \in E} \overline{v_m} A_{mn} v_n = \frac{1}{2\pi} \int_{|\omega| \le \pi/\lambda} |V(\omega)|^2 \, d\omega \quad \text{and} \quad \sum_{n \in E} |v_n|^2 = \frac{1}{2\pi} \int_{|\omega| \le \pi} |V(\omega)|^2 \, d\omega . $$
So the quadratic form of $I - A$ is
$$ \sum_{m, n \in E} \overline{v_m} (I - A)_{mn} v_n = \frac{1}{2\pi} \int_{\pi/\lambda < |\omega| \le \pi} |V(\omega)|^2 \, d\omega \ge 0 . $$ {#eq:smpl-gap-energy}
It is $0$ only if $V$ is $0$ on the whole set $\frac\pi\lambda < |\omega| \le \pi$. But $V(\omega)$ is a power of $z = e^{-i\omega}$ times a polynomial in $z$. If $v \ne 0$, it has finitely many zeros on the circle $|z| = 1$. So the form is positive for $v \ne 0$. The matrix is positive definite, and the system has one solution.
:::

The theorem has a simple picture. A list that differs from $0$ only on $E$ has a spectrum that spreads over all frequencies. So it cannot hide inside the band $|\omega| \le \frac\pi\lambda$, and the gap in the spectrum shows it.

For one lost sample, $E = \{0\}$, the system is a single equation. It says $(1 - \frac1\lambda) f(0) = \frac1\lambda \sum_{n \ne 0} \operatorname{sinc}(\frac n\lambda) f(\frac nF)$, so
$$ f(0) = \frac{1}{\lambda - 1} \sum_{n \ne 0} \operatorname{sinc}\Big( \frac n\lambda \Big) f\Big( \frac nF \Big) . $$ {#eq:smpl-one-lost}

::: example ex:smpl-lost-sample (One lost sample at twice the Nyquist rate)
Let $\lambda = 2$ and $F = 1$, so $f$ is band-limited to $[-\frac14, \frac14]$ and the samples are $f(n)$. For even $n \ne 0$ the factor $\operatorname{sinc}(\frac n2)$ is $0$. So
$$ f(0) = \sum_{n \text{ odd}} \operatorname{sinc}\Big( \frac n2 \Big) f(n) = \frac2\pi \big( f(1) + f(-1) \big) - \frac{2}{3\pi} \big( f(3) + f(-3) \big) + \cdots . $$
Test it on $f(t) = \operatorname{sinc}(\frac t4)^2$, which has the value $f(0) = 1$. The samples are $f(\pm1) = \frac{8}{\pi^2} = 0.8106$ and $f(\pm3) = \frac{8}{9\pi^2} = 0.0901$. The terms with $|n| = 1$ give $1.0320$. With $|n| = 3$ the sum is $0.9938$, with $|n| = 5$ it is $1.0021$, and with $|n| = 7$ it is $0.9991$. The even samples do not enter at all. The sample $f(0)$ comes back from its odd neighbors.
:::

::: pitfall pit:smpl-many-lost
"Can be computed" does not mean "can be computed well". The smallest eigenvalue of $I - A$ tells how much the errors of the other samples can grow. For $\lambda = 2$ and a block of $L$ lost samples in a row it is $0.5$ for $L = 1$, $0.18$ for $L = 2$, $0.0023$ for $L = 5$ and $5.4 \cdot 10^{-7}$ for $L = 10$. For ten samples in a row the formula is correct and useless. At $\lambda = 1.1$ two neighbors already give $0.0012$.
:::

::: check chk:smpl-oversampling
1. Up to which factor can errors of size $\varepsilon$ grow in @prop:smpl-fast-kernel, part 2, for $\lambda = 4$ and for $\lambda = \frac{10}{9}$?
2. In @ex:smpl-lost-sample every odd sample has an error of size at most $\varepsilon$. Can the formula for $f(0)$ have an arbitrarily large error?
3. Why does the proof of @thm:smpl-missing fail for an infinite set $E$?
:::
