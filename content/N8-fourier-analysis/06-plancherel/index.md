---
title: "Plancherel's theorem"
---

The box $\chi = \mathbf{1}_{[-1/2, 1/2]}$ has the transform $\hat \chi(\xi) = \frac{\sin \pi \xi}{\pi \xi}$. Chapter 5 found that the square of this transform has the integral $1$ over the line. The square of the box has the integral $1$ too (@fig:plch-opening). This chapter proves that a function and its transform always have the same integral of the square, and uses this to give a transform to every square integrable function.

::: figure fig:plch-opening {fig=n8-plch-opening width=0.95}
Left: $\chi^2$, the square of the box, with area $1$. Right: $\big(\frac{\sin \pi \xi}{\pi \xi}\big)^2$ on $[-4, 4]$. The shaded area over $[-4, 4]$ is $0.9747$, and over the whole line it is $1$.
:::

The function $\frac{\sin \pi x}{\pi x}$ is square integrable, but it is not integrable, so the integral of Chapter 5 does not define its transform. Its transform should be the box. Plancherel's theorem makes this precise: the transform extends to a map of $L^2(\mathbb{R}^n)$ onto itself that keeps lengths and angles. The rest of the chapter studies this map: its eigenvectors, the Hilbert transform, and what happens on $L^p$.

## Goals

After this chapter you can:

- prove $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ for Schwartz functions with the multiplication formula;
- extend the transform to a unitary operator of $L^2(\mathbb{R}^n)$, and compute it as a limit of integrals over balls;
- evaluate integrals such as $\int (\sin x / x)^4 \, dx$ from the norm of a function or of its autocorrelation;
- find the eigenvalues of the transform with the Hermite functions, and prove that these form a complete orthonormal system;
- define the Hilbert transform by its multiplier, and write it as a principal value;
- state the Hausdorff-Young inequality, and say why exponents $p > 2$ need Chapter 8.

## Prerequisites

From Chapter 5 you need the transform of an integrable function with its rules and the convolution theorem. You also need the Gaussian $e^{-\pi |x|^2}$, the Schwartz space $\mathcal{S}(\mathbb{R}^n)$, the density of $C_c^\infty(\mathbb{R}^n)$ in $L^p(\mathbb{R}^n)$ for $p < \infty$, the multiplication formula and Fourier inversion. From N6 you need Hölder's inequality (@thm:lsp-holder), the completeness of $L^p$ (@thm:lsp-riesz-fischer), dominated convergence (@thm:mct-dominated), Fubini's theorem (@thm:fub-fubini) and Riesz's subsequence theorem (@prop:lsp-riesz-subsequence). From N7 you need complete orthonormal systems (@def:hilb-complete-system) and Parseval's identity (@thm:hilb-parseval). Section 6.3 uses the extension of uniformly continuous maps from N3 (@thm:cmpl-extension), and Section 6.6 uses the Dirichlet integral (@prop:res-dirichlet-integral) and principal values (@def:res-principal-value) from N5.

As in Chapter 5, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$ for $f \in L^1(\mathbb{R}^n)$. On $L^2(\mathbb{R}^n)$ the inner product is $\langle f, g \rangle = \int \overline{f} g$, conjugate linear in $f$ as in N7, and $\lVert f \rVert_2^2 = \langle f, f \rangle$.
