---
title: The Riesz-Fischer theorem
---

Let $\ell^2(\mathbb{Z})$ be the space of the complex sequences $c = (c_n)_{n \in \mathbb{Z}}$ with $\sum_n |c_n|^2 < \infty$. It is a Hilbert space with $\langle a, c \rangle = \sum_n \overline{a_n} c_n$, the space $L^2$ of the counting measure on $\mathbb{Z}$, which is complete by @thm:lsp-riesz-fischer. By Bessel's inequality the coefficients of $f \in L^2(\mathbb{T})$ form a sequence $\hat f \in \ell^2(\mathbb{Z})$. Is every sequence of $\ell^2(\mathbb{Z})$ obtained in this way?

::: theorem thm:ltwo-riesz-fischer (The Riesz-Fischer theorem for the circle)
Let $c \in \ell^2(\mathbb{Z})$. There is an $f \in L^2(\mathbb{T})$ with $\hat f(n) = c_n$ for every $n$, and it is unique up to equality almost everywhere. The partial sums $\sum_{|n| \le N} c_n e_n$ converge to $f$ in $L^2(\mathbb{T})$. The map $f \mapsto \hat f$ is a unitary isomorphism of $L^2(\mathbb{T})$ onto $\ell^2(\mathbb{Z})$.
:::

::: proof
Let $P_N = \sum_{|n| \le N} c_n e_n$. For $M > N$, orthonormality gives $\lVert P_M - P_N \rVert_2^2 = \sum_{N < |n| \le M} |c_n|^2$, which tends to $0$ as $N \to \infty$, since $\sum |c_n|^2$ converges. So $(P_N)$ is a Cauchy sequence. The space $L^2(\mathbb{T})$ is complete (@thm:lsp-riesz-fischer), so $P_N \to f$ for some $f \in L^2(\mathbb{T})$. For fixed $m$ and $N \ge |m|$, $\langle e_m, P_N \rangle = c_m$, and $|\langle e_m, f - P_N \rangle| \le \lVert f - P_N \rVert_2 \to 0$. So $\hat f(m) = c_m$. Uniqueness is part 3 of @thm:ltwo-parseval-fejer.

The map $f \mapsto \hat f$ is linear. It preserves norms by @thm:ltwo-parseval-fejer and inner products by @prop:ltwo-polarized, and it is onto by the first part. So it is unitary.
:::

This is the **Riesz-Fischer theorem for the circle** [@riesz1907a; @fischer1907]. The name of @thm:lsp-riesz-fischer comes from it: the completeness of $L^2$ is the step that produces $f$. With @thm:hilb-parseval, it says that $L^2(\mathbb{T})$ and $\ell^2(\mathbb{Z})$ are two forms of one Hilbert space. A computation in one space can be done in the other, as @fig:ltwo-isometry shows.

::: figure fig:ltwo-isometry {fig=n8-ltwo-isometry width=0.95}
Left: the square wave $f$ in $L^2(\mathbb{T})$, with energy $\lVert f \rVert_2^2 = 1$. Right: its sequence $|\hat f(n)|$ in $\ell^2(\mathbb{Z})$ for $|n| \le 15$, with $|\hat f(n)| = \frac{2}{\pi |n|}$ for odd $n$. The squares of these numbers add up to $1$. The sum of the numbers themselves diverges.
:::

The square wave shows what the theorem adds to Chapter 1. Its coefficients $\frac{2}{\pi i n}$, for odd $n$, have $\sum |\hat f(n)| = \infty$, so @thm:fser-absolute-convergence does not apply. They are square summable, with $\sum |\hat f(n)|^2 = 1$ by @eq:ltwo-slope. So the series converges to the square wave in $L^2(\mathbb{T})$, with the error $\lVert f - S_N f \rVert_2$ of @fig:ltwo-fejer. The convergence at points needs Chapter 2.

The isometry also sums series. The function $f(\theta) = \theta^2$ on $(-\pi, \pi)$ is continuous on $\mathbb{T}$, piecewise $C^1$, and $f'$ is twice the sawtooth, with the coefficients $2 (-1)^n i / n$ for $n \ne 0$. By @prop:fser-derivative, $\hat f(n) = 2 (-1)^n / n^2$ for $n \ne 0$, and $\hat f(0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^2 \, d\theta = \frac{\pi^2}{3}$.

::: corollary cor:ltwo-zeta-four (The sum of the fourth powers)
$$ \zeta(4) = \sum_{n \ge 1} \frac{1}{n^4} = \frac{\pi^4}{90} \approx 1.0823232 . $$
:::

::: proof
By @eq:ltwo-parseval, $\frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^4 \, d\theta = \frac{\pi^4}{5}$ equals $\frac{\pi^4}{9} + 2 \sum_{n \ge 1} \frac{4}{n^4}$. So $8 \zeta(4) = \frac{\pi^4}{5} - \frac{\pi^4}{9} = \frac{4\pi^4}{45}$.
:::

N7 did this computation in @exr:hilb-basel-four, and Chapter 1 did it with $\frac{\pi^2}{6} - \frac{\pi \theta}{2} + \frac{\theta^2}{4}$ in @exr:fser-odd-fourth. Section 3.7 finds all the values $\zeta(2k)$ at once.

::: check chk:ltwo-riesz-fischer
1. Is there an $f \in L^2(\mathbb{T})$ with $\hat f(n) = 1$ for every $n$?
2. Show that there is an $f \in L^2(\mathbb{T})$ with $\hat f(n) = \frac{1}{|n|}$ for $n \ne 0$ and $\hat f(0) = 0$, and that it is real and even.
3. Why does the proof of @thm:ltwo-riesz-fischer need the completeness of $L^2(\mathbb{T})$?
:::
