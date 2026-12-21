---
title: Two integrals
---

Chapter 5 computed the transforms of the box $\chi = \mathbf{1}_{[-1/2, 1/2]}$ and of $e^{-|x|}$. Both give an integral that is hard to find directly, and both integrals have the same source.

The box has $\hat \chi(\xi) = \frac{\sin \pi \xi}{\pi \xi}$. Chapter 5 wrote the triangle $\max(1 - |x|, 0)$ as $\chi * \chi$ and applied Fourier inversion at $x = 0$. The result was
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 d\xi = 1 = \int_{-\infty}^{\infty} \chi(x)^2 \, dx . $$ {#eq:plch-box}

The function $e^{-|x|}$ has the transform $\frac{2}{1 + 4\pi^2 \xi^2}$, and $\int e^{-2|x|} \, dx = 1$. The substitution $t = 2\pi \xi$, then $t = \tan u$, gives
$$ \int_{-\infty}^{\infty} \frac{4 \, d\xi}{(1 + 4\pi^2 \xi^2)^2} = \frac{2}{\pi} \int_{-\infty}^{\infty} \frac{dt}{(1 + t^2)^2} = \frac{2}{\pi} \int_{-\pi/2}^{\pi/2} \cos^2 u \, du = 1 . $$ {#eq:plch-exp}
So $\int \frac{d\xi}{(1 + 4\pi^2 \xi^2)^2} = \frac14$. In both examples $\lVert \hat f \rVert_2 = \lVert f \rVert_2$. For Fourier series this is Parseval's identity of Chapter 3 (@thm:ltwo-parseval-fejer). Section 6.2 proves it on the line for every Schwartz function. The check of Section 6.5 computes both norms numerically, and for $e^{-|x|}$ it returns $0.25000$ for the last integral.

## A function in $L^2$ but not in $L^1$

Let $s(x) = \frac{\sin \pi x}{\pi x}$, with $s(0) = 1$. Since $s(x)^2 \le \min(1, \frac{1}{\pi^2 x^2})$, the function $s$ lies in $L^2(\mathbb{R})$, and $\int s^2 = 1$ by @eq:plch-box. It is not integrable. For $k \ge 1$ and $x \in [k, k+1]$ we have $|s(x)| \ge \frac{|\sin \pi x|}{\pi (k + 1)}$, and $\int_k^{k+1} |\sin \pi x| \, dx = \frac{2}{\pi}$. Hence
$$ \int_0^N |s(x)| \, dx \ge \frac{2}{\pi^2} \sum_{k=1}^{N-1} \frac{1}{k + 1} , $$
and the harmonic series diverges. Numerically, $\int_{-R}^{R} |s| = 2.1057$, $3.0389$ and $3.9721$ for $R = 10$, $100$ and $1000$. Each factor $10$ in $R$ adds about $\frac{4}{\pi^2} \ln 10 = 0.9332$.

So the integral $\int s(x) e^{-2\pi i x \xi} \, dx$ does not converge absolutely for any $\xi$, and the transform of Chapter 5 is not defined for $s$. Still, Chapter 5 inverted the box: the integrals of $s(x) e^{2\pi i x \xi}$ over $[-R, R]$ tend to $\chi(\xi)$ for $|\xi| \ne \frac12$. Since $s$ is even, the same holds for $e^{-2\pi i x \xi}$. The transform of $s$ ought to be $\chi$.

Let $s_R = s \, \mathbf{1}_{[-R, R]}$, which is integrable. The odd part of $s(x) e^{-2\pi i x \xi}$ integrates to $0$, and $\sin \pi x \cos 2\pi x \xi = \frac12 \big( \sin \pi (1 + 2\xi) x + \sin \pi (1 - 2\xi) x \big)$. With $\int_{-R}^{R} \frac{\sin \pi a x}{\pi x} \, dx = \frac{2}{\pi} \operatorname{Si}(\pi a R)$ for real $a$, where $\operatorname{Si}(y) = \int_0^y \frac{\sin t}{t} \, dt$ is odd, we get
$$ \hat s_R(\xi) = \frac{1}{\pi} \Big( \operatorname{Si}\big(\pi R (1 + 2\xi)\big) + \operatorname{Si}\big(\pi R (1 - 2\xi)\big) \Big) . $$ {#eq:plch-truncated}

::: figure fig:plch-truncation {fig=n8-plch-truncation width=0.95}
The transforms $\hat s_R$ of the truncations of $\frac{\sin \pi x}{\pi x}$ to $[-R, R]$, for $R = 2$ and $R = 8$, with the box $\chi$ dashed. Near $\xi = \pm \frac12$ they overshoot; for $R = 8$ the peak is $1.0962$, at $\xi = 0.4375$.
:::

As $R \to \infty$, $\operatorname{Si}(\pi R (1 \pm 2\xi))$ tends to $\pm\frac{\pi}{2}$ or $0$ by the Dirichlet integral, and $\hat s_R \to \chi$ at each $\xi \ne \pm\frac12$. The convergence is not uniform, as @fig:plch-truncation shows: as for Fourier series in Chapter 2, the peak near the jump tends to $\frac12 + \frac{1}{\pi} \operatorname{Si}(\pi) = 1.0895$, not to $1$. The distance in $L^2$ behaves better. Computed from @eq:plch-truncated, $\lVert \hat s_R - \chi \rVert_2 = 0.2237$, $0.1125$ and $0.0563$ for $R = 2$, $8$ and $32$. Section 6.3 shows that this distance equals $\lVert s - s_R \rVert_2$, which tends to $0$.

## The plan of the chapter

Section 6.2 proves $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ for Schwartz functions, with the multiplication formula of Chapter 5. Since Schwartz functions are dense in $L^2(\mathbb{R}^n)$, Section 6.3 extends the transform to all of $L^2(\mathbb{R}^n)$, and finds that $s$ has the transform $\chi$. Section 6.4 finds an orthonormal basis of eigenvectors, the Hermite functions. Section 6.5 treats products and the autocorrelation, and Section 6.6 the Hilbert transform. Section 6.7 asks what is left on $L^p$ for $p \ne 2$.

::: check chk:plch-examples
1. Is $e^{-|x|}$ in $L^1(\mathbb{R})$ and in $L^2(\mathbb{R})$? Is $\frac{1}{1 + |x|}$?
2. From @eq:plch-truncated, find $\hat s_R(0)$ and its limit as $R \to \infty$.
3. Why is $\lVert \hat s_R - \chi \rVert_2$ for $R = 32$ close to half of its value for $R = 8$?
:::
