---
title: Examples
---

## The Laplacian on the whole space

::: proposition prop:spub-laplacian (The Laplacian)
Let $A = -\Delta$ on $H^2(\mathbb{R}^n)$. For every Borel $f$ on $[0, \infty)$,
$$ E_A(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(4\pi^2 |\xi|^2)} \mathcal{F} , \qquad f(A) = \mathcal{F}^{-1} M_{f(4\pi^2 |\xi|^2)} \mathcal{F} , $$ {#eq:spub-laplacian-calculus}
the spectral measure of $u$ is $\mu_u(\Omega) = \int_{\{ 4\pi^2 |\xi|^2 \in \Omega \}} |\hat u(\xi)|^2 \, d\xi$, and the spectrum $[0, \infty)$ is purely absolutely continuous: $\mathcal{H}_{ac} = L^2(\mathbb{R}^n)$.
:::

::: proof
By the proof of @prop:sadj-laplacian, $A = \mathcal{F}^{-1} M_g \mathcal{F}$ with $g(\xi) = 4\pi^2 |\xi|^2$, and @eq:spub-laplacian-calculus follows from @ex:spub-multiplication-pvm and @eq:spub-unitary-invariance. The formula for $\mu_u$ is Plancherel's theorem. Let $N \subseteq [0, \infty)$ be a Lebesgue null set. In polar coordinates (@thm:cvar-polar), the measure of $\{ \xi : 4\pi^2 |\xi|^2 \in N \}$ is a constant times $\int_0^\infty \chi_N(4\pi^2 r^2) r^{n-1} \, dr$, and the substitution $s = 4\pi^2 r^2$, a smooth bijection of $(0, \infty)$, turns this into an integral over the null set $N$. So $E_A(N) = 0$, and every $\mu_u$ is absolutely continuous.
:::

With $f(\lambda) = e^{-t\lambda}$, @eq:spub-laplacian-calculus gives the multiplier $e^{-4\pi^2 t |\xi|^2}$ of @def:fpde-heat-kernel, so $e^{-tA} = e^{t\Delta}$ is the heat semigroup of @thm:fpde-heat. With $f(\lambda) = e^{-it\lambda}$ it gives the Schrödinger group $e^{it\Delta}$ of @thm:fpde-schrodinger. With $f(\lambda) = (\lambda + 1)^{-1}$ it gives the resolvent $(1 - \Delta)^{-1}$, the multiplier $(1 + 4\pi^2 |\xi|^2)^{-1}$.

::: example ex:spub-gaussian (The spectral measure of a Gaussian)
Let $n = 1$ and $u(x) = e^{-\pi x^2}$, so $\hat u(\xi) = e^{-\pi \xi^2}$ by @thm:ftr-gaussian. For $0 \le a < b$, the set $\{ \xi : a < 4\pi^2 \xi^2 < b \}$ consists of two intervals symmetric about $0$, and the substitution $\lambda = 4\pi^2 \xi^2$, $d\xi = d\lambda / (4\pi \sqrt \lambda)$ on $\xi > 0$ gives
$$ \mu_u((a, b)) = 2 \int_{\sqrt a / 2\pi}^{\sqrt b / 2\pi} e^{-2\pi \xi^2} \, d\xi = \int_a^b \frac{e^{-\lambda / 2\pi}}{2\pi \sqrt \lambda} \, d\lambda . $$ {#eq:spub-gaussian-density}
So $\mu_u$ has the density $e^{-\lambda/2\pi} / (2\pi \sqrt\lambda)$ on $(0, \infty)$ (@fig:spub-gaussian). With $\lambda = 2\pi s$ its total mass is $(2\pi)^{-1/2} \int_0^\infty s^{-1/2} e^{-s} \, ds = (2\pi)^{-1/2} \sqrt\pi = 1/\sqrt 2$, which is $\lVert u \rVert^2 = \int e^{-2\pi x^2} \, dx$, as it must be. Its moments are $\int \lambda^k \, d\mu_u = (2\pi)^{k - 1/2} \, \Gamma(k + \frac12)$, all finite, so $u \in D(A^k)$ for every $k$. The density blows up at $0$ like $\lambda^{-1/2}$: in one dimension low energies carry much weight.
:::

::: figure fig:spub-gaussian {fig=n12-spub-gaussian width=0.95}
The spectral measure of $u = e^{-\pi x^2}$ for $-\frac{d^2}{dx^2}$. (a) The density $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$, and a histogram of the same measure computed from the discrete Fourier transform of $u$ on $[-20, 20)$ with $512$ points. (b) The distribution function $\mu_u([0, \lambda])$, which rises to $1/\sqrt 2$.
:::

## The half-line

On $L^2(0, \infty)$ the operator $-\frac{d^2}{dx^2}$ needs a boundary condition at $0$. The odd extension $(J u)(x) = 2^{-1/2} \operatorname{sgn}(x) \, u(|x|)$ is a unitary map of $L^2(0, \infty)$ onto the odd functions in $L^2(\mathbb{R})$. The multiplier $4\pi^2 \xi^2$ is even, so $-\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$ maps odd functions to odd functions, and its part in the odd functions is self-adjoint. Let
$$ A_D = J^{-1} \Big( -\frac{d^2}{dx^2} \Big) J , \qquad D(A_D) = J^{-1} \big( H^2(\mathbb{R}) \cap \{ \text{odd} \} \big) . $$
This is the operator $-u''$ with the Dirichlet condition $u(0) = 0$: an odd function in $H^2(\mathbb{R})$ is continuous and vanishes at $0$. For odd $v = J u$,
$$ \hat v(\xi) = \int_{\mathbb{R}} v(x) e^{-2\pi i x \xi} \, dx = -2^{1/2} i \int_0^\infty u(x) \sin(2\pi x \xi) \, dx . $$
So with $k = 2\pi \xi$ the transform is the sine transform
$$ (S u)(k) = \sqrt{\frac{2}{\pi}} \int_0^\infty u(x) \sin(k x) \, dx , \qquad k > 0 . $$ {#eq:spub-sine-transform}
Plancherel's theorem for $v$ shows that $S$ is unitary on $L^2(0, \infty)$, and @eq:spub-unitary-invariance gives
$$ A_D = S^{-1} M_{k^2} S , \qquad f(A_D) = S^{-1} M_{f(k^2)} S . $$
So $\sigma(A_D) = [0, \infty)$, purely absolutely continuous, and the functions $\sin(k x)$ play the part of eigenfunctions (@fig:spub-halfline). They solve $-u'' = k^2 u$ with $u(0) = 0$ but are not in $L^2(0, \infty)$, so they are not eigenvectors.

::: figure fig:spub-halfline {fig=n12-spub-halfline width=0.95}
The half-line with the Dirichlet condition. (a) The functions $\sin(kx)$ for $k = \frac12, 1, 2$: each vanishes at $0$ and solves $-u'' = k^2 u$, but none is square integrable. (b) $u(x) = x e^{-x^2/2}$ and its sine transform $(S u)(k) = k e^{-k^2/2}$, the same function.
:::

Every $u \in L^2(0, \infty)$ is a superposition of these functions, $u(x) = \sqrt{2/\pi} \int_0^\infty (S u)(k) \sin(k x) \, dk$, and $e^{-tA_D} u$ is the same superposition with the factors $e^{-t k^2}$. For example $u(x) = x e^{-x^2/2}$ has $S u = u$, since its odd extension is a multiple of $x e^{-x^2/2}$, whose transform in the unitary normalization is itself. The Neumann condition $u'(0) = 0$ comes from even functions and the cosine transform (@exr:spub-neumann).

## The oscillator

::: proposition prop:spub-oscillator (The oscillator)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Let $H = -\frac{d^2}{dx^2} + 4\pi^2 x^2$ on $\mathcal{S}(\mathbb{R})$, and let $e_n$ be the normalized Hermite functions of @thm:plch-hermite-basis. Then $H$ is essentially self-adjoint, and its closure $\bar H$ has the eigenvectors $e_n$ with the eigenvalues $\lambda_n = 2\pi(2n + 1)$. Its spectrum is pure point,
$$ \sigma(\bar H) = \{ 2\pi(2n + 1) : n \ge 0 \} , \qquad f(\bar H) u = \sum_{n \ge 0} f(\lambda_n) \langle e_n, u \rangle e_n , $$
with $D(f(\bar H)) = \{ u : \sum |f(\lambda_n)|^2 |\langle e_n, u \rangle|^2 < \infty \}$.
:::

::: proof
$H$ is symmetric on $\mathcal{S}(\mathbb{R})$, by two integrations by parts, and $H e_n = \lambda_n e_n$ by @prop:uncp-oscillator. Let $U u = (\langle e_n, u \rangle)_{n \ge 0}$, a unitary map of $L^2(\mathbb{R})$ onto $\ell^2$ by @thm:plch-hermite-basis, and let $T = U^{-1} M U$, where $M$ multiplies by $\lambda_n$ on its maximal domain in $\ell^2$. $T$ is self-adjoint. For $u \in \mathcal{S}(\mathbb{R})$, $\langle e_n, H u \rangle = \langle H e_n, u \rangle = \lambda_n \langle e_n, u \rangle$, so $U u \in D(M)$ and $U H u = M U u$. Hence $H \subset T$ and $\bar H \subset T$. Conversely, let $u \in D(T)$ and $u_N = \sum_{n < N} \langle e_n, u \rangle e_n \in \mathcal{S}(\mathbb{R})$. Then $u_N \to u$ and $H u_N = \sum_{n < N} \lambda_n \langle e_n, u \rangle e_n \to T u$, so $u \in D(\bar H)$ and $\bar H u = T u$. So $\bar H = T$ is self-adjoint. By @ex:spub-diagonal and @eq:spub-unitary-invariance, $E_{\bar H}(\Omega) u = \sum_{\lambda_n \in \Omega} \langle e_n, u \rangle e_n$, which gives the formula for $f(\bar H)$. The support of this measure is the closed set $\{ \lambda_n \}$, and by @prop:spub-spectrum-support each $\lambda_n$ is an eigenvalue.
:::

The spectral measure of $u$ is $\sum_n |\langle e_n, u \rangle|^2 \delta_{\lambda_n}$. For the Gaussian $u = e^{-\pi x^2} = 2^{-1/4} e_0$ it is the single atom $2^{-1/2} \delta_{2\pi}$, while for $-\frac{d^2}{dx^2}$ the same $u$ has the spread-out measure of @eq:spub-gaussian-density. @fig:spub-oscillator shows the levels. The operator $-\frac{d^2}{dx^2} + x^2$ of @ex:sadj-oscillator is $(2\pi)^{-1}$ times $\bar H$ after the change of scale $x \mapsto x / \sqrt{2\pi}$, with eigenvalues $2n + 1$.

::: figure fig:spub-oscillator {fig=n12-spub-oscillator width=0.8}
The oscillator $-\frac{d^2}{dx^2} + 4\pi^2 x^2$. The potential $4\pi^2 x^2$, the levels $2\pi(2n + 1)$ for $n = 0, \dots, 4$, and on each level the Hermite function $e_n$, with its amplitude enlarged four times. The levels are equally spaced, $4\pi$ apart.
:::

::: check chk:spub-examples
1. Write $e^{-tA_D}$ for the Dirichlet operator on the half-line as an integral operator, using $\sin a \sin b = \frac12 (\cos(a - b) - \cos(a + b))$ and $\int_0^\infty e^{-tk^2} \cos(k y) \, dk = \frac12 \sqrt{\pi / t} \, e^{-y^2/4t}$.
2. Find $e^{-t \bar H} u$ and $\lVert e^{-t \bar H} \rVert$ for the oscillator, and the limit of $e^{2\pi t} e^{-t \bar H} u$ as $t \to \infty$.
:::
