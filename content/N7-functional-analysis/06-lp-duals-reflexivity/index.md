---
title: "Duals of $L^p$ spaces and reflexivity"
---

Let $f(t) = 1 - 2t$ on $[0, 1]$, as a vector of $L^3[0, 1]$. Among the functions $g$ with $\lVert g \rVert_{3/2} \le 1$, which one makes $\int_0^1 f g$ as large as possible? Hölder's inequality bounds the integral by $\lVert f \rVert_3 = 4^{-1/3} \approx 0.630$. The sign $g = \operatorname{sgn} f$ gives $\int |f| = \frac12$, and $g = (\frac52)^{2/3} f$ gives about $0.614$. The function $g = 4^{2/3} (1 - 2t) |1 - 2t|$ reaches the bound. @fig:refl-opening shows it.

::: figure fig:refl-opening {fig=n7-refl-opening width=0.95}
Left: the function $f(t) = 1 - 2t$, the function $g = 4^{2/3} f |f|$ that reaches the bound of Hölder's inequality, and the sign of $f$, dashed. Right: the products $f g$ and $f \operatorname{sgn} f = |f|$. Their integrals are $4^{-1/3} \approx 0.630$ and $\frac12$.
:::

So each $f \ne 0$ in $L^3$ has a functional $h \mapsto \int h g$ of the norm $1$ that attains its norm at $f / \lVert f \rVert_3$. This chapter shows the converse: each bounded functional on $L^p$ with $1 < p < \infty$ is $h \mapsto \int h g$ for one $g \in L^q$. The same holds for $p = 1$ and a $\sigma$-finite measure, but not for $p = \infty$. The spaces $L^p$ with $1 < p < \infty$ are then reflexive: the canonical embedding into the bidual is onto. The second half of the chapter studies reflexive spaces. Uniform convexity implies reflexivity, and in a reflexive space each functional attains its norm.

## Goals

After this chapter you can:

- find the function of $L^q$ that attains the norm of a vector of $L^p$, and compute the norm of a functional on $L^p$;
- prove that the dual of $L^p$ is $L^q$ for $1 < p < \infty$, by the Radon-Nikodym theorem, and that the dual of $L^1$ is $L^\infty$ for a $\sigma$-finite measure;
- show that the dual of $L^\infty[0, 1]$ is larger than $L^1[0, 1]$;
- decide which classical spaces are reflexive, and prove that $\ell^1$, $c_0$, $\ell^\infty$, $L^1[0, 1]$ and $C[0, 1]$ are not;
- prove that a uniformly convex space is reflexive, and compute the modulus of convexity of $\ell^p$ in the plane;
- pass reflexivity to closed subspaces, quotients, duals and isomorphic spaces;
- find functionals that do not attain their norm, and a closed subspace without a nearest point.

## Prerequisites

From N6 you need the spaces $L^p(\mu)$ (@def:lsp-space), Hölder's inequality with its case of equality (@thm:lsp-holder), the dense classes of @thm:lsp-dense, and the Radon-Nikodym theorem (@thm:radn-radon-nikodym). From Chapter 1 you need uniform convexity and Clarkson's theorem (@def:bsp-uniformly-convex, @prop:bsp-clarkson), quotients (@def:bsp-quotient-norm) and isomorphisms (@def:bsp-isomorphism). From Chapter 3 you need the dual space and the duals of $c_0$, $\ell^1$ and $\ell^p$ (@def:bop-dual, @thm:bop-dual-ell1, @thm:bop-dual-ellp). From Chapter 4 you need norming functionals (@thm:hahn-norming), the bidual (@def:hahn-bidual) and Banach limits (@def:hahn-banach-limit).

The scalars are real. A measure $\mu$ lives on a measurable space $(\Omega, \mathcal{A})$, and $p$ and $q$ are conjugate exponents, $\frac1p + \frac1q = 1$, with $q = \infty$ for $p = 1$.
