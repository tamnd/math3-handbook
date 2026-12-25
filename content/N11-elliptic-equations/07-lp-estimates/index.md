---
title: "Calderón-Zygmund estimates and Lᵖ theory"
---

How much of $D^2 u$ is visible in $\Delta u$? The Laplacian adds up $n$ of the second derivatives, and it says nothing about the mixed ones. Still, for test functions the integral of $|D^2 u|^2$ is equal to the integral of $(\Delta u)^2$. The sum knows all its parts, in the mean square sense.

This chapter asks the same question for the $p$-th power. The answer is yes for $1 < p < \infty$ and no at both ends. This is a theorem of Calderón and Zygmund from 1952, and it opened a new field. The proof needs a new tool: a way to cut a function into a bounded part and a part that is large on few cubes.

::: figure fig:ecz-opening {fig=n11-ecz-opening width=0.95}
The function $u = xy \log r$ on the square $|x|, |y| \le 1$. (a) $\Delta u = \frac{4xy}{r^2}$, which has values between $-2$ and $2$. (b) $\partial_{12} u$, which goes to $-\infty$ at $0$. The level lines are at the same values in both pictures.
:::

With the inequality for the Laplacian, the method of frozen coefficients from Chapter 6 gives estimates for operators with continuous coefficients. They hold for right sides in $L^p$, which need not be bounded. They also give solutions with two weak derivatives in $L^p$ whose equation holds almost everywhere.

The last part goes further down. If the coefficients are only bounded and measurable, second derivatives are out of reach. But the gradient of a weak solution is a little better than its definition says: it is in $L^p$ for some $p > 2$. The gain is small, and it is one of the most useful facts of the theory.

## Goals

After this chapter you can:

- cut a function at a height $t$ by stopping cubes, and use the two parts;
- prove the bound of $D^2 u$ by $\Delta u$ in $L^p$, and show that it fails for $p = 1$ and $p = \infty$;
- state the estimates in $W^{2,p}$ for operators with continuous coefficients, and say what the constants depend on;
- solve $-\Delta u = f$ in $W^{2,p}(U)$ for $f \in L^p(U)$;
- use a reverse Hölder inequality to raise an exponent;
- compute second derivatives with the fast Fourier transform.

## Prerequisites

From Chapter 1: the spaces $W^{k,p}(U)$ (@def:esb-sobolev-space), density (@prop:esb-local-approximation) and traces (@thm:esb-trace-kernel). From Chapter 2: compactness (@thm:esm-rellich-kondrachov), interpolation of the gradient (@lem:esm-interpolation) and the Sobolev-Poincaré inequality (@cor:esm-sobolev-poincare). From Chapter 4: Caccioppoli's inequality (@prop:edq-caccioppoli) and the smooth Dirichlet problem (@cor:edq-classical). From Chapter 6: frozen coefficients and @lem:esc-absorb. From N6: the [[weak-type-inequality|weak bound]] for the maximal function (@thm:ldiff-maximal-inequality), Vitali's lemma (@thm:ldiff-vitali-lemma) and the layer-cake formula (@prop:fub-layer-cake). From N7: the dual of $L^p$ (@thm:refl-lp-dual). From N8: Plancherel's theorem (@thm:plch-plancherel). From N9: the Newtonian potential (@thm:pgn-newtonian).

In this chapter $n \ge 2$. For $n = 1$ there is one second derivative, and nothing to prove. But the lemmas on cubes also hold for $n = 1$, where the cubes are intervals, and some examples use them on the line. We write $\lVert f \rVert_p$ for the norm in $L^p(\mathbb{R}^n)$, $p' = \frac{p}{p-1}$ for the conjugate exponent, and $\lVert D^2 u \rVert_p$ for the norm of $|D^2 u| = \big( \sum_{i,j} (\partial_{ij} u)^2 \big)^{1/2}$. The letter $C$ stands for constants that can change from line to line.
