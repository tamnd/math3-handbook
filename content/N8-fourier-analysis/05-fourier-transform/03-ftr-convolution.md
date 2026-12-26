---
title: Convolution, derivatives and decay
---

For $f, g \in L^1(\mathbb{R}^n)$ the convolution $(f * g)(x) = \int_{\mathbb{R}^n} f(x - y) \, g(y) \, dy$ converges absolutely for almost every $x$, and $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ (@def:fub-convolution, @prop:fub-convolution-l1). On the circle, convolution turns into the product of the coefficients (@thm:fser-convolution). On $\mathbb{R}^n$ the proof is the same exchange of integrals, and no factor appears.

::: theorem thm:ftr-convolution (The convolution theorem)
Let $f, g \in L^1(\mathbb{R}^n)$. Then $\widehat{f * g}(\xi) = \hat f(\xi) \, \hat g(\xi)$ for every $\xi \in \mathbb{R}^n$.
:::

::: proof
The function $(x, y) \mapsto f(x - y) g(y) e^{-2\pi i x \cdot \xi}$ is integrable on $\mathbb{R}^n \times \mathbb{R}^n$, since by Tonelli's theorem (@thm:fub-tonelli) the integral of its modulus is $\lVert f \rVert_1 \lVert g \rVert_1$. By @thm:fub-fubini we may integrate in $x$ first. Writing $e^{-2\pi i x \cdot \xi} = e^{-2\pi i (x - y) \cdot \xi} e^{-2\pi i y \cdot \xi}$ and substituting $x = z + y$,
$$ \widehat{f * g}(\xi) = \int_{\mathbb{R}^n} g(y) \, e^{-2\pi i y \cdot \xi} \Big( \int_{\mathbb{R}^n} f(z) \, e^{-2\pi i z \cdot \xi} \, dz \Big) dy = \hat f(\xi) \, \hat g(\xi) . $$
:::

::: lean thm:ftr-convolution
:::

There is no unit for convolution in $L^1(\mathbb{R}^n)$. If $f * u = f$ for all $f$, then $\hat f \hat u = \hat f$, and with $f(x) = e^{-\pi |x|^2}$, whose transform has no zero, this forces $\hat u = 1$. That contradicts @thm:ftr-riemann-lebesgue. Section 5.6 replaces the unit by a family of Gaussians, as Chapter 2 replaced it by good kernels.

Differentiation in $x$ becomes multiplication by $2\pi i \xi_j$, and multiplication by $x_j$ becomes differentiation in $\xi$. We write $\partial_j$ for $\frac{\partial}{\partial x_j}$.

::: proposition prop:ftr-derivative (Derivatives and moments) {lean="none: this library has it only in one variable, not in every dimension"}
Let $f \in L^1(\mathbb{R}^n)$ and $1 \le j \le n$.

1. If $f$ is $C^1$ and $\partial_j f \in L^1(\mathbb{R}^n)$, then $\widehat{\partial_j f}(\xi) = 2\pi i \xi_j \, \hat f(\xi)$.
2. If $x_j f \in L^1(\mathbb{R}^n)$, then $\hat f$ has a continuous partial derivative in $\xi_j$, and $\frac{\partial \hat f}{\partial \xi_j}(\xi) = \widehat{g}(\xi)$ with $g(x) = -2\pi i x_j f(x)$.
:::

::: proof
Part 1. Take $j = 1$, and write $x = (t, x')$ with $t \in \mathbb{R}$. By @thm:fub-fubini, for almost every $x'$ both $f(\cdot, x')$ and $\partial_1 f(\cdot, x')$ are integrable on $\mathbb{R}$. For such $x'$, $f(t, x') = f(0, x') + \int_0^t \partial_1 f(s, x') \, ds$ has limits as $t \to \pm \infty$, and these limits are $0$ because $f(\cdot, x')$ is integrable. Integration by parts on $[-R, R]$, with $R \to \infty$, gives
$$ \int_{\mathbb{R}} \partial_1 f(t, x') \, e^{-2\pi i t \xi_1} \, dt = 2\pi i \xi_1 \int_{\mathbb{R}} f(t, x') \, e^{-2\pi i t \xi_1} \, dt . $$
Multiply by $e^{-2\pi i x' \cdot \xi'}$ and integrate over $x'$.

Part 2. The derivative of $f(x) e^{-2\pi i x \cdot \xi}$ in $\xi_j$ is $-2\pi i x_j f(x) e^{-2\pi i x \cdot \xi}$, of modulus $2\pi |x_j f(x)|$, an integrable bound that does not depend on $\xi$. By @thm:mct-parameter-derivative we may differentiate under the integral sign. The derivative is $\hat g$, which is continuous by @thm:ftr-riemann-lebesgue.
:::

Repeating the two parts gives the rules for multi-indices. For $\alpha = (\alpha_1, \dots, \alpha_n)$ write $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$, $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$ and $|\alpha| = \alpha_1 + \dots + \alpha_n$. If $f$ is $C^k$ and $\partial^\alpha f \in L^1$ for $|\alpha| \le k$, then
$$ \widehat{\partial^\alpha f}(\xi) = (2\pi i \xi)^\alpha \hat f(\xi) , \qquad |\xi^\alpha| \, |\hat f(\xi)| \le (2\pi)^{-|\alpha|} \lVert \partial^\alpha f \rVert_1 . $$ {#eq:ftr-decay}
Summing over $\alpha = 0$ and the $\alpha$ with $|\alpha| = k$ gives $|\hat f(\xi)| \le C (1 + |\xi|)^{-k}$. Applied to $\partial^\alpha f$, @thm:ftr-riemann-lebesgue sharpens this to $|\xi|^k \hat f(\xi) \to 0$. If $x^\alpha f \in L^1$ for $|\alpha| \le k$, then $\hat f$ is $C^k$. This is the dictionary of Section 1.4 (@prop:fser-decay): smoothness of $f$ gives decay of $\hat f$, and decay of $f$ gives smoothness of $\hat f$.

The pairs of Section 5.1 show both sides. The function $e^{-|x|}$ is not differentiable at $0$, but it is the integral of the integrable function $-\operatorname{sign}(x) e^{-|x|}$. Part 1 holds for such functions by the same integration by parts, so $|\xi \hat f(\xi)|$ is bounded. Its transform decays like $\xi^{-2}$, one power more than the bound. The reason is that the derivative jumps by $-2$ at $0$, and a jump costs the factor $\frac{1}{\xi}$, as for the indicator. @fig:ftr-smoothness compares it on a logarithmic scale with the Gaussian. The Gaussian has all derivatives integrable, and its transform decays faster than any power. In the other direction, $e^{-|x|}$ decays fast, so its transform is smooth. The transform $\frac{\sin \pi \xi}{\pi \xi}$ of the indicator is even analytic, because the indicator has compact support.

::: figure fig:ftr-smoothness {fig=n8-ftr-smoothness width=0.95}
(a) $e^{-|x|}$, with a corner at $0$, and $e^{-\pi x^2}$, smooth. (b) Their transforms $\frac{2}{1 + 4\pi^2 \xi^2}$ (solid) and $e^{-\pi \xi^2}$ (dashed) on $[0, 3]$, on a logarithmic scale. At $\xi = 3$ the first is $0.0056$, of the order $\xi^{-2}$, and the second is $5.3 \cdot 10^{-13}$, below the frame.
:::

With @thm:ftr-convolution the rules turn constant coefficient differential equations into algebra. For example, $u - u'' = f$ on $\mathbb{R}$ becomes $(1 + 4\pi^2 \xi^2) \hat u = \hat f$, so $\hat u = \frac12 \cdot \frac{2}{1 + 4\pi^2 \xi^2} \hat f$. By part 2 of @ex:ftr-four this is the transform of $\frac12 e^{-|x|} * f$. Once Section 5.6 shows that the transform is one to one, $u = \frac12 e^{-|x|} * f$ is, for $f$ continuous and integrable, the only $C^2$ solution with $u$, $u'$ and $u''$ integrable. Chapter 8 finds the same kernel in $\mathbb{R}^3$, as $\frac{e^{-|x|}}{4\pi |x|}$.

::: check chk:ftr-convolution
1. Compute $\mathbf{1}_{[-1/2, 1/2]} * \mathbf{1}_{[-1/2, 1/2]}$, and find its transform by @thm:ftr-convolution.
2. Use part 2 of @prop:ftr-derivative to compute $\int x^2 e^{-|x|} \, dx$ from the second derivative of $\frac{2}{1 + 4\pi^2 \xi^2}$ at $0$.
3. Why does @eq:ftr-decay not apply to $\mathbf{1}_{[-1/2, 1/2]}$ with $k = 1$?
:::
