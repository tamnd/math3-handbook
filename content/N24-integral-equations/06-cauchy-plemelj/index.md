---
title: The Cauchy integral and the Sokhotski-Plemelj formulas
---

Let $f$ be holomorphic on an open set that contains a closed curve and its inside. Cauchy's formula computes $f$ inside from the values on the curve. What happens if we put any other function $\varphi$ on the curve into the formula? The integral
$$ \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau $$
still gives a holomorphic function, one inside and one outside. But when $z$ crosses the curve, $\Phi(z)$ jumps.

::: figure fig:plem-approach {fig=n24-plem-approach width=0.72}
The Cauchy integral of $\varphi = \operatorname{Re} \tau$ over an ellipse, on a normal to the curve at a point $t$. The point on the normal is $\gamma(1) + i\rho\gamma'(1)$ with $\gamma(s) = 2 \cos s + i \sin s$, so $\rho = 0$ at $t$. The distance to $t$ is $|\rho| \, |\gamma'(1)|$ and not $|\rho|$. The real part jumps by $\varphi(t)$ at the curve, and the imaginary part is continuous. On the curve itself the principal value gives the mean of both limits (circle).
:::

Yulian Sokhotski found the two limits in 1873, and Josip Plemelj proved the formulas under good conditions in 1908. Their difference is $\varphi$. Their sum is a singular integral over the curve that converges only as a principal value. It defines an operator $S$, and this chapter studies it.

We first say what a Hölder function on a curve is, and in which way one must cut the singular integral. Then we prove the formulas for the limits. They answer a natural question: which functions on the curve are the boundary values of a holomorphic function? They also give $S^2 = I$, and from this a formula for the exchange of two principal values. On the circle $S$ becomes a multiplier of Fourier series, and this leads to square-integrable densities. The last two sections treat the line, where $S$ is the Hilbert transform, and arcs, where the ends need care.

## Goals

After this chapter you can:

- compute a principal value on a curve, and say what changes if the gap is not symmetric;
- find the limits of a Cauchy integral on both sides of a curve;
- decide if a function on a curve is the boundary value of a holomorphic function, and split any Hölder function in two such functions;
- exchange two principal values with the right extra term;
- pass between $S$ on the circle, the kernel with the cotangent, and Fourier series;
- use the formulas with $\frac{1}{x \mp i0}$, and find the imaginary part of a boundary value from its real part;
- describe a Cauchy integral near the end of an arc;
- compute a Cauchy integral at a point close to the curve by a program.

## Prerequisites

From N5 you need Cauchy's formula for cycles (@thm:cif-general-formula), Morera's theorem (@thm:cif-morera), Liouville's theorem (@thm:cif-liouville), integrals with a holomorphic parameter (@prop:cif-integral-holomorphic) and removable singularities (@thm:laur-riemann-removable). You also need the index of a curve (@def:cint-index, @thm:cint-index-integer) and principal values on an interval (@def:res-principal-value). From N2 you need the Jordan curve theorem (@thm:jordan-curve).

From N6 you need Fubini's theorem (@thm:fub-fubini) and dominated convergence (@thm:mct-dominated). From N7 you need Schur's test (@prop:bop-schur). From N8 you need Fourier series in $L^2$ (@thm:ltwo-riesz-fischer) and the Hilbert transform (@def:plch-hilbert, @thm:plch-hilbert-unitary, @prop:plch-principal-value).

The chapter does not rest on Chapters 1 to 5. Kernels with a weak singularity (@def:fdet-weak) appear for comparison. Chapter 5 has a real form of the jump formulas, for the double layer potential (@thm:layr-double-jump), and @exr:plem-double-layer connects both.

Functions have complex values. The theorems of N6 for real functions are used for the real and the imaginary part.
