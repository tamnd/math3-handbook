---
title: Algebraic de Rham cohomology and the Hodge-to-de Rham spectral sequence
---

Walk once around the origin in the complex plane and integrate $\frac{dz}{z}$ on the way. The result is $2\pi i$. Every other power of $z$, positive or negative, gives $0$ (@fig:adrc-loop). The form $\frac{dz}{z}$ is a quotient of polynomials, so algebra can write it down over any field. The loop belongs to topology.

::: figure fig:adrc-loop {fig=g14-adrc-loop width=0.95}
The form $dz/z$ and a loop around the origin. Left: the loop $z = e^{i\theta}$ in the punctured plane. Right: the integral of $z^m\,dz$ from $\theta = 0$ to a point of the loop, for $m = -1$ and for $m = 1$. For $m = -1$ the path in the plane of values does not close, and its end is $2\pi i$. For $m = 1$ it closes.
:::

In this chapter we compute the cohomology of a smooth scheme from its algebraic forms. The sheaves $\Omega^p_X$ and the differential $d$ make up a complex. Its cohomology $H^n_{\mathrm{dR}}(X/k)$ takes all degrees of forms and all degrees of Čech cochains into account at once. It exists for every smooth scheme $X$ over every field $k$. Over $\mathbb{C}$ it is the cohomology of the space of complex points.

We define the groups by the Čech complex of Chapter 2 and compute them for lines without points, for projective spaces and for an elliptic curve. Then we compare them with the groups $H^q(X, \Omega^p_X)$, which we know from Chapters 3 to 5. The comparison is a spectral sequence. It gives an upper bound for the dimensions, and for curves and for surfaces in $\mathbb{P}^3$ it gives the exact numbers.

The last part has the structure that one expects from topology. Every line bundle has a class in degree $2$. A product of schemes has the tensor product of the cohomologies. For smooth projective $X$ that is geometrically connected, the groups in the degrees $i$ and $2n - i$ are dual to each other. We prove this over every field. At the end we state the two comparison theorems of Serre and Grothendieck, without proof, and deduce the projective case of the second one from the first.

## Goals

After this chapter you can:

- compute the de Rham cohomology of affine curves by hand, by the reduction of poles;
- write classes on a projective scheme as Čech cochains of forms, and multiply them;
- find the Hodge numbers of surfaces in $\mathbb{P}^3$ and of products, and draw the Hodge diamond;
- use the Hodge-to-de Rham spectral sequence, and decide in examples if it degenerates;
- compute first Chern classes from the transition functions of a line bundle;
- prove Poincaré duality for smooth projective schemes over any field;
- say what the comparison theorems claim, and compute periods in two examples.

## Prerequisites

From Chapter 1 you need the vanishing of flasque sheaves, the description of line bundles by cocycles (@cor:shfc-picard) and @thm:shfc-compare. From Chapter 2 you need the Čech complex of affine covers and its comparison with sheaf cohomology (@thm:cech-affine, @thm:cech-compare, @cor:cech-bound). You also need refinements and alternating cochains (@lem:cech-carried, @prop:cech-alternating), the cup product (@prop:cech-cup), field extensions (@thm:cech-flat-base-change) and the Künneth formula (@thm:cech-kunneth).

From Chapter 3 you need the cohomology of $\mathbb{P}^n$ and of hypersurfaces (@thm:cpsp-cohomology, @thm:cpsp-bott, @lem:cpsp-sigma, @prop:cpsp-trace, @prop:cpsp-hypersurface, @thm:cpsp-intersection). From Chapter 4 you need finiteness and Serre's vanishing theorem (@thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions). From Chapter 5 you need Serre duality (@thm:sdua-duality, @cor:sdua-smooth, @cor:sdua-connected, @cor:sdua-hodge-symmetry) and the theorem on residues (@prop:sdua-repartitions, @thm:sdua-residues).

From G13 you need the sheaf of differentials (@prop:smo-affine-sheaf, @prop:smo-sheaf-rules, @prop:smo-locally-free, @prop:smo-jacobian, @thm:smo-regular, @thm:smo-euler, @cor:smo-hypersurface), intersections of affine open sets (@prop:vlc-affine-intersection) and constants on proper schemes (@prop:vlc-constants). From G7 you need Bertini's theorem (@thm:tspc-bertini).

From A10 you need the total complex and its signs (@def:chcx-total, @cor:chcx-rows-qis, @thm:chcx-five), the two theorems on double complexes and filtrations (@thm:dbcx-double, @thm:dbcx-convergence, @prop:dbcx-comparison, @prop:dbcx-resolution-each) and the Künneth formula over a field (@thm:exto-kunneth). You also need hyperderived functors (@def:grss-hyperderived, @thm:grss-cartan-eilenberg), flasque sheaves (@thm:drvf-flasque, @thm:grss-cech) and @lem:drvf-acyclic-complex.
