---
title: From series to integrals
---

Let $f$ be integrable on $\mathbb{R}$ and $L > 0$. On $[-\frac{L}{2}, \frac{L}{2}]$ the series of period $L$ of $f$ has the coefficients
$$ c_n = \frac{1}{L} \int_{-L/2}^{L/2} f(x) \, e^{-2\pi i n x / L} \, dx , \qquad n \in \mathbb{Z} . $$
For $L = 2\pi$ these are the coefficients $\hat f(n)$ of @def:fser-fourier-coefficient. Write $F_L(\xi) = \int_{-L/2}^{L/2} f(x) e^{-2\pi i x \xi} \, dx$ for real $\xi$. Then $L c_n = F_L(\frac{n}{L})$, and formally, for $|x| < \frac{L}{2}$, the series reads
$$ f(x) = \sum_{n \in \mathbb{Z}} F_L\Big(\frac{n}{L}\Big) \, e^{2\pi i (n/L) x} \, \frac{1}{L} . $$ {#eq:ftr-riemann-sum}

The right side is a Riemann sum with the step $\frac{1}{L}$. As $L \to \infty$, $F_L$ tends to the integral of $f(x) e^{-2\pi i x \xi}$ over the whole line, and the sum suggests the integral of that function times $e^{2\pi i x \xi}$ over all $\xi$. For $f(x) = e^{-|x|}$ both are explicit. The computation of part 2 of @ex:ftr-four, on $[0, \frac{L}{2}]$ in place of $[0, \infty)$, gives
$$ L c_n = \big( 1 - (-1)^n e^{-L/2} \big) \, \frac{2}{1 + 4\pi^2 \xi^2} , \qquad \xi = \frac{n}{L} , $$
which is the curve of @fig:ftr-opening up to the factor $1 - (-1)^n e^{-L/2}$. Fourier reached the integral by a similar passage between sums and integrals. Section 5.6 turns the limit of @eq:ftr-riemann-sum into a theorem.

::: definition def:ftr-fourier-transform (Fourier transform)
Let $f \in L^1(\mathbb{R}^n)$. The **Fourier transform** of $f$ is the function on $\mathbb{R}^n$
$$ \hat f(\xi) = \int_{\mathbb{R}^n} f(x) \, e^{-2\pi i x \cdot \xi} \, dx , \qquad \xi \in \mathbb{R}^n , $$ {#eq:ftr-transform}
where $x \cdot \xi = x_1 \xi_1 + \dots + x_n \xi_n$.
:::

::: lean def:ftr-fourier-transform
:::

The integral converges absolutely for every $\xi$, since $|e^{-2\pi i x \cdot \xi}| = 1$. The variable $\xi$ is the frequency, and $\hat f(\xi)$ measures how much of the wave $e^{2\pi i x \cdot \xi}$ the function $f$ holds. Functions equal almost everywhere have the same transform. We write $\mathbf{1}_A$ for the indicator of a set $A$.

::: example ex:ftr-four (Four transforms)
1. Let $f = \mathbf{1}_{[-1/2, 1/2]}$. Then $\hat f(0) = 1$, and for $\xi \ne 0$
$$ \hat f(\xi) = \int_{-1/2}^{1/2} e^{-2\pi i x \xi} \, dx = \frac{e^{\pi i \xi} - e^{-\pi i \xi}}{2\pi i \xi} = \frac{\sin \pi \xi}{\pi \xi} . $$
2. Let $f(x) = e^{-|x|}$. The two halves of the line give conjugate integrals, so
$$ \hat f(\xi) = 2 \operatorname{Re} \int_0^\infty e^{-(1 + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{1 + 2\pi i \xi} = \frac{2}{1 + 4\pi^2 \xi^2} . $$
3. Let $f(x) = e^{-\pi x^2}$. Then $\hat f(\xi) = e^{-\pi \xi^2}$, so $f$ is its own transform. Section 5.4 proves this.
4. Let $f(x) = \frac{1}{\pi (1 + x^2)}$, the Cauchy density. By @ex:res-cauchy-fourier with $a = -2\pi \xi$,
$$ \hat f(\xi) = \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{e^{-2\pi i x \xi}}{1 + x^2} \, dx = e^{-2\pi |\xi|} . $$
:::

@fig:ftr-pairs draws the four pairs. Each transform at $0$ is the integral of the function: $1$, $2$, $1$ and $1$. The transforms of parts 2 and 4 are the functions of parts 4 and 2 up to scaling, a first sign of the symmetry that Section 5.6 proves.

::: figure fig:ftr-pairs {fig=n8-ftr-pairs width=0.95}
Four functions $f$ (solid) and their transforms $\hat f$ (dashed), on $[-3, 3]$. (a) The indicator of $[-\frac12, \frac12]$ and $\frac{\sin \pi \xi}{\pi \xi}$. (b) $e^{-|x|}$ and $\frac{2}{1 + 4\pi^2 \xi^2}$. (c) $e^{-\pi x^2}$, its own transform, so the two curves coincide. (d) The Cauchy density $\frac{1}{\pi (1 + x^2)}$ and $e^{-2\pi |\xi|}$.
:::

The jump of the indicator shows in the slow decay of its transform, like $\frac{1}{|\xi|}$. The corner of $e^{-|x|}$ gives the decay $\frac{1}{\xi^2}$, and the smooth Gaussian gives a transform that decays faster than any power. On the circle this is the rule of Section 1.4, and Section 5.3 proves it on $\mathbb{R}^n$.

The constant $2\pi$ in the exponent is a choice. N5 computed integrals of the form $\int f(x) e^{-i \xi x} \, dx$, which is $\hat f(\frac{\xi}{2\pi})$ in the notation of @eq:ftr-transform. For example, @prop:res-gaussian-fourier gives $\int e^{-x^2} e^{-i \xi x} \, dx = \sqrt{\pi} \, e^{-\xi^2/4}$. With $g(x) = e^{-x^2}$ this says $\hat g(\eta) = \sqrt{\pi} \, e^{-\pi^2 \eta^2}$, where $\eta = \frac{\xi}{2\pi}$. Probability uses $\int e^{itx} f(x) \, dx = \hat f(-\frac{t}{2\pi})$, and Section 5.8 relates the two. The choice of @eq:ftr-transform is the one of Stein and Shakarchi and of Mathlib. It puts no constant in front of the inversion formula and makes $e^{-\pi x^2}$ its own transform.

The notes of N5 Chapter 6 said that its Fourier integrals return in N8, where the transform is studied in general. Parts 3 and 4 of @ex:ftr-four are two of them, and Section 5.7 uses the Dirichlet integral to invert the box.

::: check chk:ftr-examples
1. Compute the transform of $\mathbf{1}_{[0, 1]}$ and check its value at $0$.
2. Use @prop:res-gaussian-fourier to write the transform of $e^{-x^2}$ in the notation of @eq:ftr-transform, and check its value at $0$ against @thm:gaussian-integral.
3. With $L = 4$ the factor $1 - (-1)^n e^{-L/2}$ is $0.8647$ for even $n$. What is it for odd $n$, and why do the points of @fig:ftr-opening lie alternately below and above the curve?
:::
