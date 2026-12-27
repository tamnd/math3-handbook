---
title: The line
---

The real line is not a closed curve, but it is simpler: it has no curvature. The upper half-plane is on its left side, if we run through it from $-\infty$ to $\infty$. The new question is what happens at infinity. We take densities in $L^2(\mathbb{R})$ that satisfy a Hölder condition:
$$ \varphi \in L^2(\mathbb{R}) , \qquad |\varphi(x) - \varphi(x')| \le N |x - x'|^\alpha \quad (x, x' \in \mathbb{R}) , $$ {#eq:plem-line-class}
with $0 < \alpha \le 1$ and a number $N$. We write $\varphi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$. Such a function is bounded: if $|\varphi(x)| = b$, then $|\varphi| \ge \frac b2$ on an interval around $x$ whose length depends only on $b$, $N$ and $\alpha$ and increases with $b$, and $\int |\varphi|^2$ is finite. So $\varphi$ also satisfies a Hölder condition with each smaller exponent.

For $z$ off the line and $x \in \mathbb{R}$ let
$$ \Phi(z) = \frac{1}{2\pi i} \int_{-\infty}^\infty \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad (S\varphi)(x) = \frac{1}{\pi i} \operatorname{PV} \int_{-\infty}^\infty \frac{\varphi(\tau)}{\tau - x} \, d\tau = \frac{1}{\pi i} \int_0^\infty \frac{\varphi(x + u) - \varphi(x - u)}{u} \, du . $$ {#eq:plem-line-integrals}
The principal value has the gap $|\tau - x| \le \varepsilon$. All integrals converge absolutely at infinity by the inequality of Cauchy and Schwarz, since $\frac1u$ is square-integrable for $u > 1$. The last integral converges at 0 by @eq:plem-line-class. The function $\Phi$ is holomorphic off the line: over $[-R, R]$ this is @prop:cif-integral-holomorphic, and the rest is small, uniformly on compact sets of points $z$.

::: proposition prop:plem-line (The jump formulas on the line) {lean="none: Mathlib has no Hilbert transform and no boundary values of Cauchy integrals"}
Let $\varphi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$ with $0 < \alpha \le 1$.

1. $\Phi$ has continuous extensions from the upper half-plane and from the lower half-plane to the line. Their values on the line are bounded functions, and
$$ \Phi^+ = \tfrac12 \varphi + \tfrac12 S\varphi , \qquad \Phi^- = -\tfrac12 \varphi + \tfrac12 S\varphi . $$ {#eq:plem-line-jump}
2. $S\varphi = i \, H\varphi$ almost everywhere, where $H$ is the Hilbert transform of @def:plch-hilbert. So $S = iH$ extends to a unitary operator on $L^2(\mathbb{R})$ with $S^2 = I$.
:::

::: proof
*Part 1.* We may suppose that $\alpha < 1$. Let $z = x + iy$ with $y > 0$, and $\tau = x + u$. From
$$ \frac{1}{\tau - z} = \frac{1}{u - iy} = \frac{u}{u^2 + y^2} + \frac{iy}{u^2 + y^2} $$ {#eq:plem-line-kernel}
we get
$$ \Phi(x + iy) = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{y \, \varphi(x + u)}{u^2 + y^2} \, du + \frac{1}{2\pi i} \int_0^\infty \big( \varphi(x + u) - \varphi(x - u) \big) \, \frac{u}{u^2 + y^2} \, du . $$ {#eq:plem-line-parts}
Since $\int_{-\infty}^\infty \frac{y \, du}{u^2 + y^2} = \pi$, the first term differs from $\frac12 \varphi(x)$ by at most
$$ \frac{N}{2\pi} \int_{-\infty}^\infty \frac{y |u|^\alpha}{u^2 + y^2} \, du = \frac{N y^\alpha}{2\pi} \int_{-\infty}^\infty \frac{|v|^\alpha}{1 + v^2} \, dv . $$
The second term differs from $\frac12 (S\varphi)(x)$ only by the factor $\frac{u}{u^2 + y^2}$ in place of $\frac1u$, and $\frac1u - \frac{u}{u^2 + y^2} = \frac{y^2}{u(u^2 + y^2)}$. For $u \le 1$ we use $|\varphi(x + u) - \varphi(x - u)| \le N (2u)^\alpha$, and for $u \ge 1$ the inequality of Cauchy and Schwarz. So the difference is at most
$$ \frac{2^\alpha N}{2\pi} \int_0^1 \frac{u^{\alpha - 1} y^2}{u^2 + y^2} \, du + \frac{y^2}{2\pi} \cdot 2 \lVert \varphi \rVert_2 \le B \, (y^\alpha + y^2) , $$
where $B$ does not depend on $x$. The substitution $u = yv$ gives the first bound. So $\Phi(x + iy) \to \frac12 \varphi(x) + \frac12 (S\varphi)(x)$ as $y \to 0+$, uniformly in $x$. The limit is continuous as a uniform limit of continuous functions, and the extension of $\Phi$ is continuous. The function $S\varphi$ is bounded by the same two inequalities. For $y < 0$ the first term in @eq:plem-line-parts changes its sign, and the second one does not change.

*Part 2.* Let $H_\varepsilon$ be the operator of @prop:plch-principal-value. With $\tau = x - y$
$$ H_\varepsilon \varphi(x) = \frac1\pi \int_{\varepsilon < |y| < 1/\varepsilon} \frac{\varphi(x - y)}{y} \, dy = -\frac1\pi \int_{\varepsilon < |\tau - x| < 1/\varepsilon} \frac{\varphi(\tau)}{\tau - x} \, d\tau \to -\frac1\pi \cdot \pi i \, (S\varphi)(x) = -i \, (S\varphi)(x) $$
for each $x$. By @prop:plch-principal-value $H_\varepsilon f \to Hf$ in $L^2$ for $f \in L^1 \cap L^2$. Its proof shows that $H_\varepsilon$ is the convolution with an integrable function whose Fourier transform is bounded by 2. So $\lVert H_\varepsilon f \rVert_2 \le 2 \lVert f \rVert_2$ for all $f \in L^2(\mathbb{R})$. Since $L^1 \cap L^2$ is dense, $H_\varepsilon f \to Hf$ in $L^2$ for each $f \in L^2(\mathbb{R})$. A subsequence converges almost everywhere, so $H\varphi = -i S\varphi$ almost everywhere. By @thm:plch-hilbert-unitary $H$ is unitary with $H^2 = -I$. So $iH$ is unitary, and $(iH)^2 = I$.
:::

On the Fourier side, $H$ multiplies by $-i \operatorname{sgn} \xi$, and so $S$ multiplies by $\operatorname{sgn} \xi$. This is the same picture as on the circle, where $S$ multiplies the coefficients by 1 for $n \ge 0$ and by $-1$ for $n < 0$.

## The formulas with $i0$

Let $\psi \in L^2(\mathbb{R}) \cap C^\alpha(\mathbb{R})$, for example a continuously differentiable function with compact support. The integral of $\frac{\psi(x)}{x - i\varepsilon}$ is $2\pi i \, \Phi(i\varepsilon)$ for the density $\psi$. So @eq:plem-line-jump at the point 0 says
$$ \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{\psi(x)}{x \mp i\varepsilon} \, dx = \operatorname{PV} \int_{-\infty}^\infty \frac{\psi(x)}{x} \, dx \pm \pi i \, \psi(0) . $$ {#eq:plem-i-zero}
Physicists write this as an equation between the kernels:
$$ \frac{1}{x \mp i0} = \operatorname{PV} \frac1x \pm \pi i \, \delta(x) . $$ {#eq:plem-dirac}
Here $\delta$ is [[dirac-delta-distribution|Dirac's delta]]. The equation means @eq:plem-i-zero for each such function $\psi$, no more. The picture of @eq:plem-line-kernel shows both terms. The real part of $\frac{1}{x - i\varepsilon}$ is odd and looks like $\frac1x$ away from 0. The imaginary part is a peak with the area $\pi$ (@fig:plem-line).

::: figure fig:plem-line {fig=n24-plem-line width=0.95}
The real part $\frac{x}{x^2 + \varepsilon^2}$ (left) and the imaginary part $\frac{\varepsilon}{x^2 + \varepsilon^2}$ (right) of $\frac{1}{x - i\varepsilon}$ for $\varepsilon = 0.4$, $0.2$ and $0.1$.
:::

::: example ex:plem-gauss (Against a Gauss function)
Let $\psi(x) = e^{-x^2}$. Then $\frac{\psi(x)}{x}$ is odd, so its principal value is 0, and $\psi(0) = 1$. So
$$ \lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - i\varepsilon} \, dx = \pi i . $$
For $\varepsilon = 0.1$, $0.01$ and $0.001$ a program gives $2.81630 i$, $3.10646 i$ and $3.13805 i$, and $\pi = 3.14159$. The error is close to $2 \sqrt\pi \, \varepsilon$.
:::

## Real and imaginary part

::: corollary cor:plem-half-plane (Functions in the half-plane) {lean="none: rests on prop:plem-line"}
Let $F$ be continuous and bounded for $\operatorname{Im} z \ge 0$ and holomorphic for $\operatorname{Im} z > 0$, with $F(iy) \to 0$ as $y \to \infty$. Suppose that $f(x) = F(x)$ on the line satisfies @eq:plem-line-class, and write $f = u + iv$ with real $u$ and $v$. Then $Sf = f$, and almost everywhere
$$ Hu = v , \qquad Hv = -u . $$ {#eq:plem-conjugate-pair}
:::

::: proof
Let $\Phi$ be the Cauchy integral of $f$. Let $G = F - \Phi$ in the upper half-plane and $G = -\Phi$ in the lower one. On the line the limits are $f - \Phi^+$ and $-\Phi^-$, and they agree by @eq:plem-line-jump. So $G$ is continuous on the plane, and by @lem:plem-glue it is entire. The function $\Phi$ is bounded for $|\operatorname{Im} z| \ge 1$ by the inequality of Cauchy and Schwarz, and for $0 < |\operatorname{Im} z| < 1$ by the uniform limits of @prop:plem-line. So $G$ is bounded, and it is constant by @thm:cif-liouville. The same inequality gives $\Phi(iy) \to 0$ as $y \to \infty$. So the constant is 0. Hence $\Phi = 0$ in the lower half-plane, $\Phi^- = 0$ and $Sf = f$. By @prop:plem-line $H(u + iv) = -i(u + iv) = v - iu$. Since $H$ maps real functions to real functions, we can compare the real and the imaginary parts.
:::

So the real part of such a function on the line determines the imaginary part. In physics these equations are known as dispersion relations. There $F$ describes how a material answers to a wave of the frequency $x$. The function is holomorphic in a half-plane, because the answer cannot come before the cause.

::: check chk:plem-line
1. What is $\lim_{\varepsilon \to 0+} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - 1 + i\varepsilon} \, dx$ in terms of a principal value?
2. Is there a function $\varphi \ne 0$ in $L^2(\mathbb{R}) \cap C^1(\mathbb{R})$ with real values and $S\varphi = \varphi$?
3. Why do we need @eq:plem-line-class with a condition at infinity, and not only the Hölder condition?
:::
