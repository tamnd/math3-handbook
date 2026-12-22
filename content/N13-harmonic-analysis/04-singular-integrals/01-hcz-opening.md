---
title: All second derivatives from the Laplacian
---

Let $u \in \mathcal{S}(\mathbb{R}^n)$. By @prop:fpde-laplacian-multiplier the transforms of $\Delta u$ and $\partial_i \partial_j u$ are $-4\pi^2 |\xi|^2 \hat u$ and $-4\pi^2 \xi_i \xi_j \hat u$. So we can pass from one to the other without $u$:
$$ \widehat{\partial_i \partial_j u}(\xi) = \frac{\xi_i \xi_j}{|\xi|^2} \, \widehat{\Delta u}(\xi) \qquad (\xi \ne 0) . $$ {#eq:hcz-second-symbol}
The quotient $\xi_i \xi_j / |\xi|^2$ has absolute value at most $1$. By Plancherel's theorem,
$$ \lVert \partial_i \partial_j u \rVert_2 \le \lVert \Delta u \rVert_2 . $$ {#eq:hcz-second-l2}
Let $T_{ij}$ be the operator on $L^2(\mathbb{R}^n)$ with the [[fourier-multiplier|multiplier]] $\xi_i \xi_j / |\xi|^2$. Then @eq:hcz-question asks if $T_{ij}$ is bounded in the norm of $L^p$. Plancherel's theorem says nothing about this norm, so we look at the kernel.

In the plane, let $f \in \mathcal{S}(\mathbb{R}^2)$. The function $N(x) = \frac{1}{2\pi} \log |x|$ satisfies $\Delta (N * f) = f$ (N9 proves this in its Chapter 4). If we move both derivatives of $\partial_1 \partial_2 (N * f)$ to $N$, we get formally the convolution of $f$ with
$$ \partial_1 \partial_2 N(x) = - \frac1\pi \cdot \frac{x_1 x_2}{|x|^4} . $$ {#eq:hcz-mixed-kernel}
In $\mathbb{R}^n$ the kernel of $T_{ij}$, $i \ne j$, is a multiple of $x_i x_j / |x|^{n+2}$. Section 4.5 proves these formulas. @fig:hcz-kernel shows the kernel without its factor $-\frac1\pi$.

::: figure fig:hcz-kernel {fig=n13-hcz-kernel width=0.72}
The kernel $K(x) = \frac{x_1 x_2}{|x|^4}$ in the plane, positive in the blue quadrants and negative in the red ones. The color changes at the heights $\pm\frac14, \pm1, \pm4, \pm16$. The curves of one height have the same shape, because $K(rx) = r^{-2} K(x)$. On each circle around $0$ the mean of $K$ is $0$.
:::

The size of such a kernel is $|x|^{-n}$, and this is the worst size. By polar coordinates
$$ \int_{r < |x| < R} \frac{dx}{|x|^n} = n \omega_n \log \frac Rr , $$ {#eq:hcz-log}
which has no limit for $r \to 0$ and none for $R \to \infty$. So the kernel is not integrable near $0$, not integrable far from $0$, and Young's inequality gives no bound. The integral $\int K(x - y) f(y) \, dy$ does not even converge absolutely at the points with $f(x) \ne 0$. If there is a bound, it must come from the signs of $K$.

::: example ex:hcz-no-cancellation (A kernel with no signs)
On the line let $K(x) = \frac{1}{|x|}$ and $f = 1_{[0, 1]}$. For $\varepsilon < x < 1 - \varepsilon$ the part of the integral over $|x - y| > \varepsilon$ is
$$ \int_{|x - y| > \varepsilon} \frac{f(y)}{|x - y|} \, dy = \log \frac x\varepsilon + \log \frac{1 - x}{\varepsilon} = \log \frac{x (1 - x)}{\varepsilon^2} . $$
For $\varepsilon \to 0$ this grows to $\infty$ at each point of the block, and so does its norm in each $L^p$. The kernel $\frac1x$ has the same size. There the two logarithms are subtracted, and the limit $\log \frac{x}{1 - x}$ is finite.
:::

The proof of a bound has three steps, and each uses one space.

1. On $L^2$ the Fourier transform decides, as in @eq:hcz-second-l2. For a general kernel we must show that the transform of the kernel is bounded.
2. On $L^1$ no strong bound holds. A weak bound follows from step 1, because each $f \in L^1$ is a sum of a function in $L^2$ and of small parts with integral $0$. For such parts the cancellation comes from the function, and the kernel must only be smooth.
3. For $1 < p < 2$ we interpolate, and for $p > 2$ we use duality.

Section 4.2 makes the parts, Section 4.3 does steps 2 and 3, and Section 4.4 does step 1.

::: check chk:hcz-opening
1. Show that for $i \ne j$ the constant in @eq:hcz-second-l2 can be replaced by $\frac12$.
2. Show with $u(x) = v(x_1) w(x_2)$ that $\lVert \partial_1^2 u \rVert_2 \le C \lVert \Delta u \rVert_2$ fails for each $C < 1$ in the plane.
3. Which powers $|x|^{-a}$ on $\mathbb{R}^n$ satisfy $k(rx) = r^{-n} k(x)$? Which are integrable near $0$, and which far from $0$?
:::
