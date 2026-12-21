---
title: Plancherel's theorem on the Schwartz space
---

On the Schwartz space everything converges, and the transform is a bijection of $\mathcal{S}(\mathbb{R}^n)$ onto itself by Fourier inversion. The identity of Section 6.1 follows there from the multiplication formula $\int \hat \varphi \, \psi = \int \varphi \, \hat \psi$ of Chapter 5, which holds for all integrable $\varphi$ and $\psi$.

::: theorem thm:plch-schwartz (Plancherel's theorem on $\mathcal{S}(\mathbb{R}^n)$)
Let $f, g \in \mathcal{S}(\mathbb{R}^n)$. Then
$$ \int_{\mathbb{R}^n} \overline{\hat f(\xi)} \, \hat g(\xi) \, d\xi = \int_{\mathbb{R}^n} \overline{f(x)} \, g(x) \, dx , $$ {#eq:plch-schwartz}
that is, $\langle \hat f, \hat g \rangle = \langle f, g \rangle$. In particular $\lVert \hat f \rVert_2 = \lVert f \rVert_2$.
:::

::: proof
Let $\psi = \overline{\hat f}$. It lies in $\mathcal{S}(\mathbb{R}^n)$, since $\hat f$ does by Chapter 5. Taking the conjugate inside the integral,
$$ \hat \psi(x) = \int \overline{\hat f(\xi)} \, e^{-2\pi i x \cdot \xi} \, d\xi = \overline{\int \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi} = \overline{f(x)} , $$
by Fourier inversion on $\mathcal{S}(\mathbb{R}^n)$. Both $g$ and $\psi$ are integrable, so the multiplication formula gives $\int \hat g \, \psi = \int g \, \hat \psi$. This is @eq:plch-schwartz. For $g = f$ it reads $\lVert \hat f \rVert_2^2 = \lVert f \rVert_2^2$.
:::

The inverse transform keeps norms too, since $\check g(x) = \hat g(-x)$ and the reflection $x \mapsto -x$ keeps integrals. The proof used inversion, and the inversion theorem of Chapter 5 rests on the Gaussian. So Plancherel's theorem is, in the end, a property of $e^{-\pi |x|^2}$.

## Two examples

Let $a > 0$ and $f(x) = e^{-\pi a |x|^2}$ on $\mathbb{R}^n$. By Chapter 5, $\hat f(\xi) = a^{-n/2} e^{-\pi |\xi|^2 / a}$. With $\int_{\mathbb{R}^n} e^{-\pi b |x|^2} \, dx = b^{-n/2}$ for $b > 0$,
$$ \lVert f \rVert_2^2 = (2a)^{-n/2} , \qquad \lVert \hat f \rVert_2^2 = a^{-n} \Big( \frac{2}{a} \Big)^{-n/2} = (2a)^{-n/2} . $$
A large $a$ makes $f$ narrow and $\hat f$ wide and low, and the two effects balance. In general $f(\delta x)$ has the transform $\delta^{-n} \hat f(\xi / \delta)$, and the dilation $f \mapsto \delta^{n/2} f(\delta x)$ keeps the norm of $f$ and the norm of $\hat f$.

On the line, let $f(x) = x e^{-\pi x^2}$. By the rule for moments in Chapter 5, $\hat f$ is $\frac{i}{2\pi}$ times the derivative of $e^{-\pi \xi^2}$, so $\hat f(\xi) = -i \xi e^{-\pi \xi^2} = -i f(\xi)$. The two norms agree, as they must, and $f$ is an eigenvector of the transform with eigenvalue $-i$. Section 6.4 finds all such eigenvectors.

The constant in the theorem depends on the convention. If $F(\xi) = \int f(x) e^{-i x \xi} \, dx$ on the line, then $F(\xi) = \hat f(\frac{\xi}{2\pi})$, and the substitution $\xi = 2\pi \eta$ gives
$$ \int_{-\infty}^{\infty} |F(\xi)|^2 \, d\xi = 2\pi \int_{-\infty}^{\infty} |f(x)|^2 \, dx . $$ {#eq:plch-other-convention}
@exr:plch-sinc-cube uses this form for an integral of a power of $\frac{\sin x}{x}$.

## The dense subspace

By Chapter 5, $C_c^\infty(\mathbb{R}^n)$ is dense in $L^2(\mathbb{R}^n)$, and it lies in $\mathcal{S}(\mathbb{R}^n)$. So the Schwartz space is a dense subspace of $L^2(\mathbb{R}^n)$. On it, $f \mapsto \hat f$ is a linear bijection onto the same subspace, and by @thm:plch-schwartz it keeps inner products. A map with these properties on a dense subspace of a Hilbert space extends to the whole space, and Section 6.3 carries this out.

The theorem also holds for $f, g \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$, where both transforms are defined by integrals. That is part 2 of the main theorem of Section 6.3. @exr:plch-gauss-proof proves it directly, with the autocorrelation of Section 6.5 and Gaussians.

::: check chk:plch-schwartz
1. Check @eq:plch-schwartz for $f = g = e^{-\pi x^2}$ on the line.
2. Show that $\lVert \check g \rVert_2 = \lVert g \rVert_2$ for $g \in \mathcal{S}(\mathbb{R}^n)$.
3. For $f(x) = x e^{-\pi x^2}$, compute $\lVert f \rVert_2^2$ from $\int x^2 e^{-b x^2} \, dx = \frac{\sqrt{\pi}}{2 b^{3/2}}$.
:::
