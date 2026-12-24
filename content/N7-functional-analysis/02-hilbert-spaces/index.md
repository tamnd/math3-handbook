---
title: "Hilbert spaces and orthogonal projection"
---

Which polynomial of degree at most $2$ is closest to $f(x) = |x|$ on $[-1, 1]$? The answer depends on the way we measure the gap. If the gap is the largest value of $|f - p|$, the best quadratic is $x^2 + \frac18$, with the gap $\frac18$. If the gap is the square root of the integral of the square, $\big( \int_{-1}^{1} |f - p|^2 \, dx \big)^{1/2}$, the best quadratic is $\frac{3}{16} + \frac{15}{16} x^2$, with the gap $1/\sqrt{96} \approx 0.102$. The second answer comes from a linear system, because the second gap comes from an inner product. @fig:hilb-opening shows both answers.

::: figure fig:hilb-opening {fig=n7-hilb-opening width=0.95}
Left: the function $f(x) = |x|$ on $[-1, 1]$ (black) with its best quadratic $q(x) = x^2 + \frac18$ in the sup norm and its best quadratic $p(x) = \frac{3}{16} + \frac{15}{16} x^2$ in the norm of $L^2$. Right: the errors $f - q$ and $f - p$. The error $f - q$ takes the values $\pm \frac18$ by turns at five points.
:::

This chapter studies the complete spaces whose norm comes from an inner product: the Hilbert spaces. In them, each point has a nearest point in each closed subspace, and each bounded linear functional is an inner product with a fixed vector. Each vector is the sum of its series in an orthonormal basis. These facts turn questions of approximation and of differential equations into linear algebra.

## Goals

After this chapter you can:

- decide whether a norm comes from an inner product, with the parallelogram law;
- split a vector along a closed subspace and its orthogonal complement, and compute a best approximation with the Gram matrix;
- find the vector of a bounded linear functional, and its norm;
- expand a vector in a complete orthonormal system, and use Parseval's identity to sum series;
- solve a boundary value problem in its weak form by the Lax-Milgram theorem and the Galerkin method.

## Prerequisites

From A1 and A2 you need inner product spaces (@def:inner-product-space, @def:cip-hermitian-inner-product), the Cauchy-Schwarz inequality (@thm:cip-cauchy-schwarz), the Gram-Schmidt process (@alg:gram-schmidt, @alg:cip-gram-schmidt), Bessel's inequality for a finite list (@prop:cip-bessel) and Zorn's lemma (@thm:fld-zorn). From N6 you need the spaces $L^p$ with the Riesz-Fischer theorem (@thm:lsp-riesz-fischer), the density of step functions and of continuous functions (@thm:lsp-dense), and the projection theorem (@thm:lsp-projection). From N6 you also need the Riesz representation of a functional on $L^2$ (@prop:lsp-l2-functional) and absolutely continuous functions (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). From N3 you need the Weierstrass theorem and its trigonometric form (@thm:sw-weierstrass, @cor:sw-trigonometric), separable metric spaces (@def:mtop-separable) and the contraction principle (@thm:cmap-banach). See also N4 and C1 for the formulas of the Legendre polynomials (@thm:frob-legendre-orthogonal, @eq:frob-legendre-norm, @eq:bap-legendre). From Chapter 1 you need $\ell^p$, $c_{00}$ and $C[0, 1]$ (@sec:bsp-examples).

In this chapter the scalar field $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$. An inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$, as in A2: $\langle c x, y \rangle = \overline{c} \langle x, y \rangle$. The space $H_0^1$ of @sec:hilb-examples and the Lax-Milgram theorem of @sec:hilb-lax-milgram use real scalars only.
