---
title: The transform of an integrable function
---

The coefficients of an integrable function on the circle are bounded by the mean of its absolute value and tend to $0$ (@thm:fser-riemann-lebesgue). The same holds on $\mathbb{R}^n$, with uniform continuity in place of a sequence. We write $\lVert f \rVert_1 = \int_{\mathbb{R}^n} |f|$.

::: theorem thm:ftr-riemann-lebesgue (The Riemann-Lebesgue lemma)
Let $f \in L^1(\mathbb{R}^n)$. Then $|\hat f(\xi)| \le \lVert f \rVert_1$ for every $\xi$, the function $\hat f$ is uniformly continuous on $\mathbb{R}^n$, and $\hat f(\xi) \to 0$ as $|\xi| \to \infty$.
:::

::: proof
The bound holds because the integrand of @eq:ftr-transform has the modulus $|f|$. The transform is linear, so it gives $\sup_\xi |\hat f(\xi) - \hat g(\xi)| \le \lVert f - g \rVert_1$ for $f, g \in L^1(\mathbb{R}^n)$.

For $\xi, h \in \mathbb{R}^n$,
$$ |\hat f(\xi + h) - \hat f(\xi)| \le \int_{\mathbb{R}^n} |f(x)| \, \big| e^{-2\pi i x \cdot h} - 1 \big| \, dx . $$
The right side does not depend on $\xi$. It tends to $0$ as $h \to 0$ by dominated convergence (@thm:mct-dominated), with the bound $2 |f|$. So $\hat f$ is uniformly continuous.

Let $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ be a box. The integral of the product $\prod_j \mathbf{1}_{[a_j, b_j]}(x_j) e^{-2\pi i x_j \xi_j}$ splits by @thm:fub-fubini, so
$$ \widehat{\mathbf{1}_Q}(\xi) = \prod_{j=1}^{n} \int_{a_j}^{b_j} e^{-2\pi i x_j \xi_j} \, dx_j , \qquad \Big| \int_{a_j}^{b_j} e^{-2\pi i x_j \xi_j} \, dx_j \Big| \le \min\Big( b_j - a_j, \frac{1}{\pi |\xi_j|} \Big) . $$
Some coordinate has $|\xi_j| \ge |\xi| / \sqrt{n}$, so $|\widehat{\mathbf{1}_Q}(\xi)| \le \frac{\sqrt n}{\pi |\xi|} \prod_{k \ne j} (b_k - a_k)$, which tends to $0$. By linearity $\hat s(\xi) \to 0$ for every step function $s$. Let $\varepsilon > 0$. The step functions are dense in $L^1(\mathbb{R}^n)$ (@thm:lsp-dense), so there is $s$ with $\lVert f - s \rVert_1 < \varepsilon$. Then $|\hat f(\xi)| \le \varepsilon + |\hat s(\xi)|$, and $\limsup_{|\xi| \to \infty} |\hat f(\xi)| \le \varepsilon$.
:::

::: lean thm:ftr-riemann-lebesgue
:::

So $\hat f$ lies in the space $C_0(\mathbb{R}^n)$ of continuous functions that tend to $0$ at infinity. The lemma gives no rate. The transform $\frac{\sin \pi \xi}{\pi \xi}$ of part 1 of @ex:ftr-four tends to $0$ like $\frac{1}{\pi |\xi|}$, and @fig:ftr-riemann-lebesgue shows how slowly. It is not integrable (@prop:lint-sinc), so $\hat f$ need not lie in $L^1$ when $f$ does. @exr:ftr-slow-decay builds integrable functions whose transforms decay more slowly than any given power of $|\xi|$.

::: figure fig:ftr-riemann-lebesgue {fig=n8-ftr-riemann-lebesgue width=0.85}
The transform $\frac{\sin \pi \xi}{\pi \xi}$ of the indicator of $[-\frac12, \frac12]$ on $[0, 10]$, with the envelope $\pm \frac{1}{\pi \xi}$ (dashed). The zeros are the nonzero integers. At $\xi = 9.5$ the transform still has the size $\frac{1}{9.5 \pi} \approx 0.0335$.
:::

The next rules say how the transform reacts to the motions of $\mathbb{R}^n$. For an invertible matrix $A$ we write $A^{-\mathsf T}$ for the transpose of $A^{-1}$.

::: proposition prop:ftr-rules (Translation, modulation and linear maps)
Let $f \in L^1(\mathbb{R}^n)$, let $h, \eta \in \mathbb{R}^n$, and let $A$ be an invertible real $n \times n$ matrix.

1. If $g(x) = f(x - h)$, then $\hat g(\xi) = e^{-2\pi i h \cdot \xi} \hat f(\xi)$.
2. If $g(x) = e^{2\pi i x \cdot \eta} f(x)$, then $\hat g(\xi) = \hat f(\xi - \eta)$.
3. If $g(x) = f(A x)$, then $\hat g(\xi) = |\det A|^{-1} \hat f(A^{-\mathsf T} \xi)$. In particular, for $\delta > 0$ the function $f(\delta x)$ has the transform $\delta^{-n} \hat f(\xi / \delta)$, and $f(-x)$ has the transform $\hat f(-\xi)$.
4. The function $\overline{f}$ has the transform $\overline{\hat f(-\xi)}$. So if $f$ is real and even, then $\hat f$ is real and even.
:::

::: proof
Part 1: substitute $x = y + h$, by translation invariance (@prop:lint-translation). Then $e^{-2\pi i (y + h) \cdot \xi} = e^{-2\pi i h \cdot \xi} e^{-2\pi i y \cdot \xi}$. Part 2: $e^{2\pi i x \cdot \eta} e^{-2\pi i x \cdot \xi} = e^{-2\pi i x \cdot (\xi - \eta)}$. Part 3: substitute $y = Ax$. By @thm:cvar-change-of-variables, $dy = |\det A| \, dx$, and $x \cdot \xi = A^{-1} y \cdot \xi = y \cdot A^{-\mathsf T} \xi$. The dilation is $A = \delta I$, and the reflection is $A = -I$. Part 4: conjugate @eq:ftr-transform. If $f$ is real and even, parts 3 and 4 give $\hat f(\xi) = \hat f(-\xi) = \overline{\hat f(\xi)}$.
:::

::: lean prop:ftr-rules
:::

Translation turns into a phase and modulation into translation. Dilation trades width in $x$ for width in $\xi$. @fig:ftr-dilation shows this for the Gaussian of part 3 of @ex:ftr-four. The function $e^{-\pi x^2 / \delta^2}$ has the transform $\delta \, e^{-\pi \delta^2 \xi^2}$, so a narrow function has a wide transform. Chapter 11 makes this trade precise as the uncertainty principle.

::: figure fig:ftr-dilation {fig=n8-ftr-dilation width=0.95}
(a) The Gaussians $e^{-\pi x^2 / \delta^2}$ for $\delta = \frac12$ (solid) and $\delta = 2$ (dashed). (b) Their transforms $\delta \, e^{-\pi \delta^2 \xi^2}$. The narrow function has the low, wide transform of height $\frac12$, and the wide function has the tall, narrow transform of height $2$. Each transform has the integral $1$, the value of the function at $0$.
:::

A function $f$ on $\mathbb{R}^n$ is radial when $f(x)$ depends only on $|x|$ (@def:cvar-radial). Rotations do not change it, and part 3 passes this to the transform.

::: proposition prop:ftr-radial (Radial functions)
Let $f \in L^1(\mathbb{R}^n)$ be radial. Then $\hat f$ is radial.
:::

::: proof
Let $A$ be an orthogonal matrix. Then $|\det A| = 1$, $A^{-\mathsf T} = A$ and $f(Ax) = f(x)$, so part 3 of @prop:ftr-rules gives $\hat f(A \xi) = \hat f(\xi)$. Any two points with $|\xi| = |\xi'|$ satisfy $\xi' = A\xi$ for some orthogonal $A$, so $\hat f(\xi') = \hat f(\xi)$.
:::

::: lean prop:ftr-radial
:::

::: check chk:ftr-l1
1. Use part 1 of @prop:ftr-rules to find the transform of $\mathbf{1}_{[0, 1]}$ from part 1 of @ex:ftr-four.
2. Find the transform of $e^{-|x|} \cos(2\pi x)$ with part 2 of @prop:ftr-rules.
3. Let $f \in L^1(\mathbb{R}^2)$ with $f(x_1, x_2) = f(x_2, x_1)$. What symmetry does $\hat f$ have?
:::
