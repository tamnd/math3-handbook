---
title: Rayleigh-Ritz and Temple
---

Let $A$ be self-adjoint and bounded below, and let $L \subset Q(A)$ have dimension $n$ and an orthonormal basis $\varphi_1, \ldots, \varphi_n$. The compression of $A$ to $L$ is the Hermitian matrix $h = (q(\varphi_i, \varphi_j))_{i, j \le n}$, and its eigenvalues $\nu_1 \le \cdots \le \nu_n$ are the Ritz values of $L$. For $u = \sum_j c_j \varphi_j$, $q(u) = \langle c, h c \rangle$ and $\lVert u \rVert = |c|$.

::: proposition prop:mmax-ritz (The Rayleigh-Ritz bounds)
$\mu_k(A) \le \nu_k$ for $k = 1, \ldots, n$. If $L \subset L'$ with $\dim L' = n'$, then the Ritz values $\nu'_k$ of $L'$ satisfy $\nu'_k \le \nu_k$ for $k \le n$.
:::

The proof is @exr:mmax-ritz, with @thm:man-courant-fischer for $h$. So the Ritz values of an increasing sequence of subspaces $L_1 \subset L_2 \subset \cdots$ decrease. If the union $C$ of the $L_n$ is a form core, they converge to the $\mu_k(A)$. Indeed, a subspace of $C$ of dimension $k$ lies in some $L_n$, so the limit of the $k$-th Ritz values is the infimum in @prop:mmax-core. For $-\frac{d^2}{dx^2} + x^4$ in the span of the Hermite functions $g_0, \ldots, g_{n-1}$ of @ex:sadj-oscillator, $h$ is the matrix of @alg:krel-hermite-matrix with $c_2 = 0$, $c_4 = 1$. @fig:mmax-ritz shows the first four Ritz values.

::: figure fig:mmax-ritz {fig=n12-mmax-ritz width=0.95}
(a) The Ritz values $\nu_1, \ldots, \nu_4$ of $-\frac{d^2}{dx^2} + x^4$ in the span of $g_0, \ldots, g_{n-1}$ against $n = 1, \ldots, 24$. Each one appears at $n = k$ and decreases to the eigenvalue $\mu_k$ (dashed): $1.0604$, $3.7997$, $7.4557$, $11.6447$ (Ritz values with $n = 60$, by `Quartic`). (b) The errors $\nu_k - \mu_k$ on a log scale against $n$.
:::

A Ritz value does not say how close it is. A lower bound needs a number $\nu$ below the rest of the spectrum.

::: theorem thm:mmax-temple (Temple's inequality)
Let $A$ be self-adjoint and bounded below, let $\mu_1 = \inf \sigma(A)$, and let $\nu \le \inf (\sigma(A) \setminus \{ \mu_1 \})$. Let $u \in D(A)$ with $\lVert u \rVert = 1$ and $e = \langle u, A u \rangle < \nu$. Then
$$ e - \frac{\lVert A u \rVert^2 - e^2}{\nu - e} \le \mu_1 \le e . $$ {#eq:mmax-temple}
:::

::: proof
The upper bound is @eq:qfrm-bottom. For $t \in \sigma(A)$ either $t = \mu_1$ or $t \ge \nu$, and in both cases $(t - \mu_1)(t - \nu) \ge 0$. The spectral measure $\mu_u$ is carried by $\sigma(A)$, it is a probability measure, and by @prop:spub-integral $\int t \, d\mu_u = e$ and $\int t^2 \, d\mu_u = \lVert A u \rVert^2$. So
$$ 0 \le \int (t - \mu_1)(t - \nu) \, d\mu_u(t) = \lVert A u \rVert^2 - (\mu_1 + \nu) e + \mu_1 \nu , $$
that is, $\mu_1 (\nu - e) \ge \nu e - \lVert A u \rVert^2$. Divide by $\nu - e > 0$ and write $\nu e - \lVert A u \rVert^2 = e(\nu - e) - (\lVert A u \rVert^2 - e^2)$.
:::

This is **Temple's inequality**. The numerator $\lVert A u \rVert^2 - e^2 = \lVert (A - e) u \rVert^2$ is the square of the residual, so the lower bound is close to $e$ when $u$ is nearly an eigenvector and $\nu$ is well above $e$. The number $\nu$ must be a lower bound for $\mu_2$, from a comparison operator (@cor:mmax-monotone) or a symmetry; @sec:mmax-computing finds one for the quartic oscillator.

::: example ex:mmax-temple-oscillator (Temple's bound for the oscillator)
Let $A = -\frac{d^2}{dx^2} + x^2$, with the eigenvalues $1, 3, 5, \ldots$ (@ex:sadj-oscillator), and let $u$ be the normalized Gaussian $e^{-x^2}$, the case $a = 2$ of $e^{-a x^2/2}$, which is not an eigenvector. With the moments of @ex:mmax-gaussian, $A e^{-ax^2/2} = (a + (1 - a^2) x^2) e^{-ax^2/2}$ gives
$$ e = \frac{a^2 + 1}{2a} = \frac54 , \qquad \lVert A u \rVert^2 - e^2 = \frac{(1 - a^2)^2}{2a^2} = \frac98 . $$
With $\nu = 3$, @eq:mmax-temple gives $\mu_1 \ge \frac54 - \frac{9/8}{7/4} = \frac{17}{28} \approx 0.61$. The Gaussian is even, and the restriction of $A$ to the even functions is self-adjoint with the eigenvalues $1, 5, 9, \ldots$. So @thm:mmax-temple for it, with $\nu = 5$, gives $\mu_1 \ge \frac54 - \frac{9/8}{15/4} = \frac{19}{20}$. So $0.95 \le 1 \le 1.25$.
:::

::: check chk:mmax-ritz
1. Find the Ritz values of $-\frac{d^2}{dx^2} + x^2$ in the span of $e^{-x^2/2}$ and $x^2 e^{-x^2/2}$.
2. For $A = -\frac{d^2}{dx^2} + x^2$ and $u = (g_0 + g_1)/\sqrt2$, what does @eq:mmax-temple give with $\nu = 5$, and what went wrong?
:::
