---
title: "Restriction of the Fourier transform and the Stein-Tomas theorem"
---

How much of the Fourier transform of $f \in L^p(\mathbb{R}^n)$ can one see on a sphere?

For $p = 1$ the transform is continuous, and it has a value at each point (@fig:hrs-opening). For $p = 2$ it can be any function in $L^2$, and such a function has no values on a set of measure $0$. Between the two the answer depends on the shape of the surface. For some $p > 1$ the transform has values at almost every point of the sphere, because the sphere is curved. For a plane this fails.

::: figure fig:hrs-opening {fig=n13-hrs-opening width=0.95}
Left: the function $f(x) = \sum_{j=1}^3 e^{-\pi |x - x_j|^2}$ in the plane. It has three bumps. Right: $e^{\pi} |\hat f|$ on the unit circle against the angle $\theta$. It is the modulus of the sum of three waves $e^{-2\pi i x_j \cdot \xi}$, and its largest possible value is $3$.
:::

The question has many forms. In the dual form we add plane waves with frequencies on a surface and ask how large the sum is. For a paraboloid these sums are the solutions of Schrödinger's equation. For a circle and integer frequencies they are trigonometric polynomials.

## Goals

After this chapter you can:

- state the restriction problem in three equivalent forms with the operators $R$, $E$ and $E R$;
- find the exponents that a constant function and a small cap allow;
- prove the Stein-Tomas theorem with its end point;
- prove the space-time bound for Schrödinger's equation, and compute both sides for a Gaussian;
- prove the full theorem for curves in the plane;
- derive bounds for Bochner-Riesz means from restriction;
- bound the $L^4$ norm of polynomials with frequencies on a circle by counting sums;
- compute extensions by sums, and $L^4$ norms exactly.

## Prerequisites

You need the interpolation theorems and the Hardy-Littlewood-Sobolev inequality of Chapter 2 (@thm:hip-riesz-thorin, @cor:hip-hausdorff-young, @thm:hip-hls), and the decay of the transform of a surface measure in Chapter 10 (@thm:hos-surface-decay, @eq:hos-sphere). Section 11.5 uses the solution of Schrödinger's equation (@thm:fpde-schrodinger, @prop:fpde-dispersion).

As before, $p'$ is the dual exponent of $p$, and $\check\mu(x) = \hat\mu(-x)$ is the inverse transform. The letters $R$ and $E$ are the restriction and the extension operator, not Riesz transforms. The star in $TT^*$ is the adjoint. The constant $C$ can change from line to line, and it does not depend on the functions.
