---
title: Fundamental solutions
---

Let $L = \sum_{|\alpha| \le m} a_\alpha \partial^\alpha$ be a differential operator with constant coefficients on $\mathbb{R}^n$, and $P(\xi) = \sum_\alpha a_\alpha (2\pi i \xi)^\alpha$. In N7 a fundamental solution of $L$ (@def:lcvx-fundamental) is a distribution $E$ with $LE = \delta$, and $u = E * f$ then solves $Lu = f$ for $f \in C_c^\infty(\mathbb{R}^n)$. For a tempered $E$, @prop:tdis-rules and $\hat \delta = 1$ turn the equation into
$$ P(\xi) \, \hat E = 1 . $$ {#eq:tdis-division}
So we have to divide by a polynomial. If $1/P$ is locally integrable and $(1 + |\xi|^2)^{-m} / P$ is integrable for some $m$, then $1/P$ is a tempered distribution, and $\hat E = 1/P$ is a solution. If $1/P$ is not integrable near a zero of $P$, more work is needed.

## The operator $1 - \Delta$

For $L = 1 - \Delta$ we have $P(\xi) = 1 + 4\pi^2 |\xi|^2 \ge 1$, so the division is safe. Chapter 5 solved $u - u'' = f$ on the line with the kernel $\frac12 e^{-|x|}$ and announced the kernel for $\mathbb{R}^3$.

::: proposition prop:tdis-helmholtz (The kernel of $1 - \Delta$ in space) {lean="none: Mathlib has no kernel of the operator 1 minus the Laplacian"}
1. Let $a > 0$. The function $E_a(x) = \frac{e^{-a|x|}}{4\pi |x|}$ on $\mathbb{R}^3$ is integrable, with $\hat E_a(\xi) = \frac{1}{a^2 + 4\pi^2 |\xi|^2}$. It is the only $E \in \mathcal{S}'(\mathbb{R}^3)$ with $a^2 E - \Delta E = \delta$.
2. Let $f \in \mathcal{S}(\mathbb{R}^3)$. The only $u \in \mathcal{S}'(\mathbb{R}^3)$ with $u - \Delta u = f$ is the function
$$ u(x) = \int_{\mathbb{R}^3} \frac{e^{-|x - y|}}{4\pi |x - y|} \, f(y) \, dy , $$ {#eq:tdis-helmholtz}
and $u \in \mathcal{S}(\mathbb{R}^3)$.
:::

::: proof
Part 1. In polar coordinates $\int E_a = \int_0^\infty r e^{-ar} \, dr = a^{-2}$, the claim for $\xi = 0$. Let $\rho = |\xi| > 0$. With the polar axis along $\xi$, the integral of $e^{-2\pi i x \cdot \xi}$ over the sphere $|x| = r$ is
$$ 2\pi r^2 \int_0^\pi e^{-2\pi i r \rho \cos \theta} \sin \theta \, d\theta = 4\pi r^2 \, \frac{\sin 2\pi r \rho}{2\pi r \rho} . $$
Hence $\hat E_a(\xi) = \frac{1}{2\pi\rho} \int_0^\infty e^{-ar} \sin(2\pi \rho r) \, dr = \frac{1}{2\pi \rho} \cdot \frac{2\pi \rho}{a^2 + 4\pi^2 \rho^2}$. So $(a^2 + 4\pi^2 |\xi|^2) \hat E_a = 1$, which is $a^2 E_a - \Delta E_a = \delta$ after the inverse transform. The function $(a^2 + 4\pi^2|\xi|^2)^{-1}$ is of temperate growth. So any solution $E$ satisfies $\hat E = (a^2 + 4\pi^2|\xi|^2)^{-1}$, and $E = E_a$ by @thm:tdis-isomorphism.

Part 2. In the same way $u - \Delta u = f$ holds exactly when $\hat u = (1 + 4\pi^2 |\xi|^2)^{-1} \hat f$. This function lies in $\mathcal{S}(\mathbb{R}^3)$, so $u$ does too. By the convolution theorem (@thm:ftr-convolution) it is the transform of $E_1 * f$.
:::

At $|x| = 1$ the kernel $E_1$ is $0.0293$. The factor $e^{-|x|}$ makes it decay much faster than $\frac{1}{4\pi|x|}$, which is $0.0796$ there (@fig:tdis-helmholtz).

::: figure fig:tdis-helmholtz {fig=n8-tdis-helmholtz width=0.85}
The kernels $\frac{e^{-r}}{4\pi r}$ of $1 - \Delta$ (solid) and $\frac{1}{4\pi r}$ of $-\Delta$ (dashed) on $\mathbb{R}^3$, as functions of $r = |x|$. Both have the same singularity at $0$. At $r = 1$ their values are $0.0293$ and $0.0796$.
:::

## The Laplacian

Now let $a \to 0$. On $\mathbb{R}^3$ the functions $\frac{1}{4\pi|x|}$ and $\frac{1}{4\pi^2|\xi|^2}$ are locally integrable, since $r^{-1}$ and $r^{-2}$ are integrable near $0$ against $r^2 \, dr$. They bound $E_a$ and $\hat E_a$ from above. By dominated convergence $E_a \to \frac{1}{4\pi|x|}$ and $\hat E_a \to \frac{1}{4\pi^2|\xi|^2}$ in $\mathcal{S}'(\mathbb{R}^3)$. The transform is weak-star continuous (@thm:tdis-isomorphism), so
$$ \widehat{\frac{1}{4\pi |x|}} = \frac{1}{4\pi^2 |\xi|^2} , \qquad -\Delta \, \frac{1}{4\pi|x|} = \delta \quad \text{on } \mathbb{R}^3 . $$ {#eq:tdis-newton}
This is the fundamental solution that N7 finds with Gauss's theorem (@thm:lcvx-fundamental-laplace). N7 writes it for $\Delta$, as $\Delta \big( -\frac{1}{4\pi|x|} \big) = \delta$.

The method has two limits. On $\mathbb{R}^2$ and on $\mathbb{R}$ the function $\frac{1}{4\pi^2|\xi|^2}$ is not integrable near $0$, so it is not a distribution by @eq:tdis-function. Fundamental solutions exist, $-\frac{1}{2\pi} \log |x|$ and $-\frac12 |x|$ for $-\Delta$, but the division does not give them. Also, $4\pi^2|\xi|^2$ vanishes at $0$, so the solution on $\mathbb{R}^3$ is not unique. @exr:tdis-liouville shows that two tempered solutions differ by a polynomial.

## What a tempered distribution is

All our examples come from functions by differentiation. The delta on $\mathbb{R}$ is the second derivative of $\max(x, 0)$, and $\operatorname{pv} \frac1x$ is the second derivative of the continuous function $x \log|x| - x$. This is the general case.

::: theorem thm:tdis-structure (Structure of tempered distributions) {lean="none: Mathlib has no structure theorem for tempered distributions"}
A distribution $T$ on $\mathbb{R}^n$ is tempered if and only if $T = \partial^\alpha g$ for some multi-index $\alpha$ and some continuous function $g$ on $\mathbb{R}^n$ with $|g(x)| \le C(1 + |x|^2)^m$ for some $C$ and $m$.
:::

One direction is @prop:tdis-examples with @prop:tdis-operations. The other is a theorem of Schwartz, proved in [@schwartz1950, Chapter VII]; @exr:tdis-schwartz-structure leads to a proof on the line.

::: check chk:tdis-fundamental
1. Use @prop:tdis-helmholtz to compute $\int_{\mathbb{R}^3} \frac{e^{-|x|}}{4\pi|x|} \, dx$ without integration.
2. Is $\frac{1}{|\xi|^2}$ locally integrable on $\mathbb{R}^4$?
3. Let $a > 0$. Why does @eq:tdis-division for $-u'' - a^2 u = \delta$ on $\mathbb{R}$ not give $\hat u$ as a function?
:::
