---
title: Change of variables in $\mathbb{R}^n$
---

Take the map $\varphi(x, y) = (x^2 - y^2, 2xy)$, which squares the complex number $x + iy$. It bends the grid of the square $Q = [0.5, 1.5] \times [0, 1]$ into curved cells, drawn in @fig:cvar-opening. Each small cell goes to a region that is almost a parallelogram. The derivative $D\varphi$ gives this parallelogram, and its area is $|\det D\varphi|$ times the area of the cell. Add up these areas, and the area of $\varphi(Q)$ is $\int_Q |\det D\varphi| \, dm = \int_Q 4(x^2 + y^2) \, dm = \frac{17}{3}$.

::: figure fig:cvar-opening {fig=n6-cvar-opening width=0.95}
Left: the square $Q$ with a $5 \times 5$ grid, and the small square $S = [1.1, 1.3] \times [0.6, 0.8]$ shaded. Right: the images of the grid lines under $\varphi$, and $\varphi(S)$ shaded. The dashed parallelogram is the image of $S$ under the derivative at the centre of $S$. Its area $0.309$ is close to the area $0.310$ of $\varphi(S)$.
:::

N2 proved this rule for continuous functions on Jordan measurable sets (@thm:change-of-variables). This chapter proves it for every integrable function, with the measure of Chapter 3 and the differentiation theorem of Chapter 10. We start with linear maps and the factor $|\det T|$ (@sec:cvar-linear). Then we compare a small cube with its image under a $C^1$ map, and show that such maps carry null sets to null sets (@sec:cvar-cubes). The change of variables theorem follows by differentiating the measure $E \mapsto m(\varphi(E))$ (@sec:cvar-theorem). Polar coordinates give the measure on the sphere (@sec:cvar-polar). With it we find the area of the sphere and see where a Gaussian vector in high dimension lies (@sec:cvar-gaussian). Last, we find the density of a transformed random vector (@sec:cvar-link-p1).

## Goals

After this chapter you can:

- prove $m(T(E)) = |\det T| \, m(E)$ for a linear map $T$ and a measurable set $E$;
- bound the measure of the image of a small cube, and prove that Lipschitz maps carry null sets to null sets;
- prove the change of variables formula for a $C^1$ diffeomorphism and every integrable function;
- integrate in polar coordinates in $\mathbb{R}^n$, and decide when $|x|^{-a}$ is integrable;
- compute $\int e^{-|x|^2} \, dm$ and the area of the unit sphere in each dimension;
- find the density of $\varphi(X)$ for a random vector $X$ with a density.

## Prerequisites

From N2 you need the derivative, $C^1$ maps, the mean value inequality, diffeomorphisms, the Jacobian determinant and the inverse function theorem (@def:class-c1-rn, @thm:mean-value-inequality, @def:diffeomorphism, @def:jacobian-determinant, @thm:inverse-function). From A1 you need elementary matrices and the product rule for determinants (@thm:invertible-elementary, @thm:det-product). From Chapter 2 you need dyadic boxes and the uniqueness of measures (@prop:salg-dyadic, @prop:salg-sigma-finite-uniqueness). From Chapters 4, 5 and 6 you need image measures, integrals for image measures and translations, and the monotone convergence theorem (@def:mfn-image, @prop:lint-translation, @thm:mct-monotone). From Chapters 3 and 7 you need Lebesgue measure on $\mathbb{R}^n$ and Tonelli's theorem (@thm:omeas-translation-unique, @prop:omeas-dilation, @thm:fub-tonelli). From Chapters 9 and 10 you need the Radon-Nikodym theorem and averages over sets that shrink nicely (@thm:radn-radon-nikodym, @prop:ldiff-nicely).
