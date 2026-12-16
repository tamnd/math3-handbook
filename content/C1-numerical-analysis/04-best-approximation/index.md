---
title: Best approximation and Chebyshev polynomials
---

Chapter 3 fixed the points first and then asked how good the interpolant is. This chapter asks the question the other way round: among all polynomials of degree $n$, which one is nearest to $f$, and how near is it? For the max norm the answer has a clear shape. @fig:bap-opening shows the error of the best polynomial of degree 4 for $e^{x}$ on $[-1, 1]$.

::: figure fig:bap-opening {fig=c1-bap-opening width=0.95}
The error $e^{x} - p^*(x)$ of the best approximation $p^*$ of degree 4 to $e^{x}$ on $[-1, 1]$, in units of $10^{-4}$. It touches the dashed lines $\pm E_4$ with $E_4 = 5.4667 \cdot 10^{-4}$ at six points (dots), with alternating signs, the two ends among them.
:::

The error swings between $+E_4$ and $-E_4$ at six points, two more than the degree. The equioscillation theorem of @sec:bap-minimax says that this pattern characterizes the best approximation, and the Remez algorithm uses it to compute $p^*$. On the way the chapter treats the 2-norm, where the best approximation is an orthogonal projection and orthogonal polynomials replace the badly conditioned monomials. It then treats the Chebyshev polynomials, which solve the simplest problem of this kind exactly. The Chebyshev series then explains how fast $E_n(f)$ falls, and the last section shows that interpolation at Chebyshev points is nearly as good as the best approximation and much cheaper.

The programs are in `examples/C1/approx/`, and each figure is drawn by a program in `figs/C1/` that checks its numbers.

## Goals

After this chapter you can:

- prove that a best approximation from a finite-dimensional subspace exists, and decide when it is unique;
- compute least squares approximations with orthogonal polynomials, and explain why the Hilbert matrix is a bad way to find them;
- use the three-term recurrence for Legendre and Chebyshev polynomials, and prove the minimal property of $T_n$;
- state and prove the equioscillation theorem, and use it to check a candidate for the best approximation;
- run the Remez algorithm and bracket $E_n(f)$ at each step;
- bound the Chebyshev coefficients of $f$ by its smoothness, and estimate how many points a Chebyshev interpolant needs for a given accuracy.

## Prerequisites

From N1 you need the [[uniform-norm|uniform norm]] (@def:uniform-norm), the extreme value theorem (@thm:extreme-value) and the Weierstrass approximation theorem (@thm:weierstrass-approximation). From N2 you need the axioms of a [[norm]] (@def:rn-norm), the equivalence of norms on $\mathbb{R}^{m}$ (@thm:norms-equivalent) and the Heine-Borel theorem (@thm:heine-borel). From A1 you need [[inner-product|inner products]] and the [[orthogonal-projection|orthogonal projection]] (@thm:best-approximation), the [[gram-schmidt|Gram-Schmidt process]] (@thm:gram-schmidt), the [[normal-equations|normal equations]] (@def:normal-equations) and Fourier coefficients (@def:fourier-coefficient). Chapter 3 gives the node polynomial (@def:itp-node-polynomial), Chebyshev points (@def:itp-chebyshev-points) and Lebesgue's inequality (@thm:itp-lebesgue).
