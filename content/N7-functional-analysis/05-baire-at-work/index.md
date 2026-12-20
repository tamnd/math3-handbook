---
title: "Baire category at work: uniform boundedness, open mapping and closed graph"
---

Let $T_k f = k \big( f(1/k) - f(0) \big)$, the slope of the secant of $f$ over $[0, 1/k]$. For a polynomial $p$, $T_k p$ tends to $p'(0)$, so the numbers $T_k p$ stay bounded. For $f(x) = \sqrt{x}$ they do not: $T_k f = \sqrt{k}$. @fig:omap-opening shows both. On the polynomials with the sup norm, each $T_k$ is bounded and the family is bounded at each point, but the norms grow. On the complete space $C[0, 1]$ this cannot happen, and a function such as $\sqrt{x}$ must appear.

::: figure fig:omap-opening {fig=n7-omap-opening width=0.95}
Left: $\sqrt{x}$ and its secants over $[0, 1]$, $[0, \frac14]$ and $[0, \frac1{16}]$, of the slopes $1$, $2$ and $4$. Right: the slopes $T_k \sqrt{x} = \sqrt{k}$ grow, while $T_k p = 1 - 1/k$ for $p(x) = x - x^2$ tends to $p'(0) = 1$.
:::

N3 proved the theorem of Baire and the uniform boundedness principle. This chapter applies them to Banach spaces, where they give three theorems on bounded operators. The Banach-Steinhaus theorem decides when operators converge at each point. The open mapping theorem shows that a bounded operator onto a Banach space maps open sets to open sets, so that a bounded bijection has a bounded inverse. The closed graph theorem proves that an operator is bounded from a weaker condition on its graph.

## Goals

After this chapter you can:

- decide by the norms whether a sequence of operators converges at each point, as for quadrature rules and Fourier partial sums;
- prove the open mapping theorem by the theorem of Baire and successive approximation;
- use the bounded inverse theorem to compare complete norms and to show that a map is not onto;
- show that an operator is bounded by the closed graph theorem, and recognize closed operators that are not bounded;
- find a bounded projection onto a complemented subspace;
- solve a nonlinear integral equation by Newton's method, with a derivative that is only known to be a bijection.

## Prerequisites

From N3 you need the theorem of Baire (@thm:baire-category, @cor:baire-category) and the uniform boundedness principle (@thm:baire-uniform-boundedness). You also need Weierstrass's theorem (@thm:sw-weierstrass), and the inverse function theorem and Newton's method in Banach spaces (@thm:bder-inverse-function, @thm:bder-newton). From Chapter 1 you need quotients and complemented subspaces (@def:bsp-quotient-norm, @def:bsp-complemented). From Chapter 2 you need orthogonal projections (@prop:hilb-projection-operator). From Chapter 3 you need the dual space and the Volterra operator (@def:bop-dual, @def:bop-volterra), and from Chapter 4 the bidual (@def:hahn-bidual).

The scalars are real. All operators are linear, and an operator on a normed space is bounded unless the text gives it a domain.
