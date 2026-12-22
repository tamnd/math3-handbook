---
title: The Laplacian on the line
---

Let $A = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$. By @prop:fpde-laplacian-multiplier the transform of $-u''$ is $4\pi^2 \xi^2 \hat u$, and the proof of @prop:sadj-laplacian shows that
$$ A = \mathcal{F}^{-1} M_{4\pi^2 \xi^2} \mathcal{F} , $$ {#eq:spub-laplacian-line}
with $M_{4\pi^2 \xi^2}$ on its maximal domain in $L^2(\mathbb{R})$. So $A$ is self-adjoint, and its spectrum is the essential range $[0, \infty)$ of $4\pi^2 \xi^2$ (@thm:ubd-multiplication-spectrum). It has no eigenvalue, since each level set $\{ 4\pi^2 \xi^2 = \lambda \}$ has at most two points and so has measure $0$. It is not bounded: for $u_a(x) = e^{-\pi a^2 x^2}$ with $a > 0$, $\lVert A u_a \rVert / \lVert u_a \rVert$ grows like $a^2$.

Chapter 3 does not apply to $A$, but @eq:spub-laplacian-line suggests what the spectral theorem should say. For a bounded Borel set $\Omega \subseteq \mathbb{R}$ the multiplication by $\chi_\Omega(4\pi^2 \xi^2)$ is an orthogonal projection, and
$$ E(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(4\pi^2 \xi^2)} \mathcal{F} $$ {#eq:spub-laplacian-projections}
is a projection-valued measure on $\mathbb{R}$ in the sense of @def:spbd-pvm (@fig:spub-opening). Its spectral measures are
$$ \mu_u(\Omega) = \lVert E(\Omega) u \rVert^2 = \int_{\{ 4\pi^2 \xi^2 \in \Omega \}} |\hat u(\xi)|^2 \, d\xi , $$
by Plancherel's theorem (@thm:plch-plancherel). They are finite measures on $[0, \infty)$, and
$$ \int \lambda^2 \, d\mu_u(\lambda) = \int (4\pi^2 \xi^2)^2 |\hat u(\xi)|^2 \, d\xi . $$
This is finite exactly when $\xi^2 \hat u \in L^2$, that is, when $u \in H^2(\mathbb{R}) = D(A)$. So the domain of $A$ is read off from the spectral measures, and an unbounded operator corresponds to a measure $E$ with unbounded support.

Functions of $A$ come for free. For a bounded Borel function $f$ on $[0, \infty)$, the natural definition is the Fourier multiplier
$$ f(A) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F} . $$
With $f(\lambda) = e^{-t\lambda}$ this is the multiplier $e^{-4\pi^2 t \xi^2}$ of the heat equation (@thm:fpde-heat), so $e^{-tA} u$ is the convolution of $u$ with the heat kernel of @def:fpde-heat-kernel. With $f(\lambda) = e^{-it\lambda}$ it is the multiplier $e^{-4\pi^2 i t \xi^2}$ that solves the Schrödinger equation (@thm:fpde-schrodinger). Both families are functions of one self-adjoint operator.

Two questions remain. Does every self-adjoint operator have a projection-valued measure as in @eq:spub-laplacian-projections, when there is no Fourier transform at hand? And how are $f(A)$ and its domain defined for an unbounded $f$, such as $f(\lambda) = \lambda$ itself? @sec:spub-integrals answers the second question for every projection-valued measure, and @sec:spub-theorem answers the first.

::: check chk:spub-opening
1. Find $\lVert A u_a \rVert^2 / \lVert u_a \rVert^2$ for $u_a(x) = e^{-\pi a^2 x^2}$, using $\hat u_a(\xi) = a^{-1} e^{-\pi \xi^2 / a^2}$.
2. Describe the range of $E([0, 4\pi^2])$ by the transforms of its elements. Is $e^{-\pi x^2}$ in this range?
:::
