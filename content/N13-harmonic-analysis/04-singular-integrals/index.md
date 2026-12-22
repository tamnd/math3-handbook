---
title: "Calderón-Zygmund singular integrals"
---

Take $u(x) = e^{-|x|^2}$ in the plane. Its Laplacian is $\Delta u = (4|x|^2 - 4) \, u$, and one of its other second derivatives is $\partial_1 \partial_2 u = 4 x_1 x_2 \, u$. @fig:hcz-opening shows the three functions. The ratio of the $L^2$ norms of $\partial_1 \partial_2 u$ and $\Delta u$ is $\frac{1}{\sqrt 8} = 0.354$. The largest absolute values are $\frac2e = 0.736$ and $4$. So the mixed derivative is smaller than the Laplacian in both norms.

::: figure fig:hcz-opening {fig=n13-hcz-opening width=0.95}
The function $u = e^{-|x|^2}$ on the square $|x_1|, |x_2| \le 2.5$, its Laplacian, and its derivative $\partial_1 \partial_2 u$. Blue is positive and red is negative. Each picture has its own scale: the largest absolute values are $1$, $4$ and $0.736$.
:::

The Laplacian is the sum of the $n$ pure second derivatives, and in this sum large terms can cancel. Suppose that we know only the size of $\Delta u$ in $L^p$. Is there a constant $C$ with
$$ \lVert \partial_i \partial_j u \rVert_p \le C \, \lVert \Delta u \rVert_p $$ {#eq:hcz-question}
for every $u$, or can $\partial_i \partial_j u$ be much larger than $\Delta u$? For $p = 2$ the Fourier transform gives the constant $1$. For $p = 1$ and $p = \infty$ there is no such constant if $n \ge 2$. The theorem of this chapter says that there is one for each $p$ with $1 < p < \infty$. It holds for all operators whose kernels have the size $|x|^{-n}$, some smoothness, and enough cancellation. This is the milestone of the book.

## Goals

After this chapter you can:

- cut an integrable function at a height into a bounded part and parts with integral $0$ on disjoint cubes;
- prove that an operator with a bound on $L^2$ and a smooth kernel has a weak bound on $L^1$ and bounds on $L^p$ for $1 < p < \infty$;
- decide by three conditions on a kernel if its truncations are bounded on $L^p$, and if they converge;
- compute the symbol of a homogeneous kernel, and bound an odd kernel by the Hilbert transform on lines;
- use the Riesz transforms to bound all second derivatives by the Laplacian;
- control all truncations at once, and prove convergence almost everywhere;
- use the theorem for functions with values in a Hilbert space;
- compute the cut of a table, and singular integrals on a torus.

## Prerequisites

From Chapter 1 you need the stopping cubes of @sec:hmx-dyadic, weak $L^p$ (@def:hmx-weak-lp) and Kolmogorov's inequality (@prop:hmx-kolmogorov). From Chapter 2 you need the theorem of Marcinkiewicz (@thm:hip-marcinkiewicz) and the converse of Hölder's inequality (@lem:hip-converse). From N6 you need polar coordinates (@thm:cvar-polar), Young's inequality (@prop:lsp-young-convolution) and the maximal function (@thm:ldiff-maximal-inequality). From N8 you need Plancherel's theorem (@thm:plch-plancherel), multipliers on $L^2$ (@def:fpde-multiplier) and the Hilbert transform on $L^2$ (@thm:plch-hilbert-unitary). Chapter 3 treats the Hilbert transform on $L^p$, and it is the model for this chapter, but no proof here depends on it.

Functions have complex values, and a function in $L^p$ is represented by a Borel function. If a kernel is real, then its operator maps real functions to real functions, and all bounds hold for them. We write $f_\rho$ for the function $f(\rho x)$. The sphere $S^{n-1}$ has the surface measure $\sigma$, with $\sigma(S^{n-1}) = n \omega_n$. For $n = 1$ it is $\{1, -1\}$, and $\sigma$ counts its points. We write $C_n$ for a constant that depends only on $n$. It can change from one line to the next.
