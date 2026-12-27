---
title: Singular integral equations on curves
---

A thin flat plate stands in a stream of air at a small angle $\alpha$. How strong is the lift? The answer depends on an unknown function $\gamma$ on the interval $[-1, 1]$, and this function solves an integral equation:
$$ \frac{1}{2\pi} \operatorname{PV} \int_{-1}^1 \frac{\gamma(t)}{x - t} \, dt = \alpha U \qquad (-1 < x < 1) . $$
The integral is a principal value. The right side is a constant, and still the equation has more than one solution.

::: figure fig:siec-two-solutions {fig=n24-siec-two-solutions width=0.72}
Two solutions of the equation of the plate, divided by $\alpha U$: $2\sqrt{\frac{1 - x}{1 + x}}$, which tends to 0 at the rear edge $x = 1$, and $-\frac{2x}{\sqrt{1 - x^2}}$, which is not bounded at either edge.
:::

The equations of Chapters 1, 2 and 5 have compact operators, and Fredholm's alternative says that existence and uniqueness go together. Here both can fail, and each in its own way. The operator with the kernel $\frac{1}{t - x}$ is not compact. For equations of this kind David Hilbert and Henri Poincaré found the first methods, and in 1920 Fritz Noether showed that the number of solutions and the number of conditions can be different [@noether1920f].

The first half of the chapter treats closed curves. There $S^2 = I$ solves the equation $a\varphi + bS\varphi = f$ with constant coefficients at once. If $a$ and $b$ are functions, the same formula gives the solution up to a compact operator, and this is enough to answer when there is a solution. The second half treats the interval, where the ends change the answers. Chebyshev polynomials turn three equations into diagonal ones: the equation of the wing, an equation with a logarithm, and the equation of a crack.

## Goals

After this chapter you can:

- solve $a\varphi + bS\varphi = f$ with constant $a$ and $b$ on a closed curve;
- find a regularizer of a singular integral equation, and say why the equation has only finitely many independent solutions;
- decide with the transposed equation if a solution exists;
- say how smooth the solutions are;
- solve the airfoil equation, and choose the solution by its behavior at the ends;
- compute the lift of a thin wing;
- solve Symm's equation on an interval and on a closed curve, and say for which sizes it fails;
- compute with finite part integrals, and find the opening of a crack;
- solve these equations on an interval by a short program.

## Prerequisites

The chapter rests on Chapter 6. You need the operator $S$ (@def:plem-singular-operator, @prop:plem-principal-value), the kernels with a weak singularity on a curve (@prop:plem-weak-kernel) and Privalov's theorem (@thm:plem-privalov). You also need $S^2 = I$ (@thm:plem-boundary-values), the pairing (@prop:plem-pairing), the Hilbert kernel (@prop:plem-hilbert-kernel), $S$ on $L^2$ (@thm:plem-l2) and the behavior at the ends of an arc (@prop:plem-ends). From Chapter 2 you need the kernels with a weak singularity (@def:fdet-weak, @thm:fdet-weak-compact, @lem:fdet-regularity). Section 7.6 also uses the logarithmic operator and the capacity of Chapter 5 (@thm:layr-single-jump, @thm:layr-equilibrium).

From N7 you need compact operators (@prop:fred-ideal, @thm:fred-riesz), Fredholm operators and their index (@def:fred-operator, @def:fred-index, @thm:fred-index-stable), and projections in a Hilbert space (@prop:hilb-perp-perp). From N8 you need Fourier series in $L^2$ (@thm:ltwo-riesz-fischer) and Fejér's theorem (@thm:fejr-fejer). From N3 you need Chebyshev polynomials (@def:sw-chebyshev-polynomial). From N6 you need dominated convergence (@thm:mct-dominated) and Fubini's theorem (@thm:fub-fubini).

Functions have complex values.
