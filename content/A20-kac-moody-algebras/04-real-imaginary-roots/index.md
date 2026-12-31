---
title: Real and imaginary roots and the Weyl group
---

A root system of A9 is finite, and its Weyl group permutes it. A Kac-Moody algebra of infinite dimension has infinitely many roots, and the reflections in the simple roots still permute them. But now some roots are not the image of a simple root. This chapter defines the Weyl group of $\mathfrak{g}(A)$, gives its presentation and its cone of chambers, and splits the roots into real and imaginary ones. Real roots behave like the roots of A9. Imaginary roots come from the lattice points of one cone that have connected support. For affine matrices we find all roots and the Weyl group as an extension of a finite Weyl group by a lattice of translations.

::: figure fig:rirt-opening {fig=a20-rirt-opening width=0.8}
The roots of $(2, -2; -2, 2)$ at the points $(x, y)$, for $x\alpha_0 + y\alpha_1$ of height from $-9$ to $9$. Filled dots are the roots $\pm\alpha_1 + n\delta$ on the lines $y - x = \pm 1$. Hollow dots are the roots $n\delta$ on the diagonal. The arrows show $r_0r_1$, which moves $\alpha_1 + n\delta$ to $\alpha_1 + (n - 2)\delta$.
:::

## Goals

After this chapter you can:

- define the Weyl group of $\mathfrak{g}(A)$ and prove that it permutes the roots and keeps the multiplicities, also in a representation with locally nilpotent $e_i$ and $f_i$;
- prove the exchange condition, the length formula and the presentation of $W$ by the numbers $m_{ij}$;
- describe the Tits cone, and decide from it when $W$ is finite;
- prove the properties of real roots, and describe the imaginary roots by the set $\mathcal{K}$;
- list the real roots of an untwisted affine algebra and of $A_2^{(2)}$;
- write the affine Weyl group as a semidirect product with translations, and use its alcoves;
- compute the roots of the hyperbolic matrix $(2, -3; -3, 2)$.

## Prerequisites

From Chapter 1 you need the three types (@def:gcmx-types, @thm:gcmx-trichotomy), the forms (@thm:gcmx-form) and the marks (@def:gcmx-marks, @prop:gcmx-highest-root). From Chapter 2 you need the algebra $\mathfrak{g}(A)$ (@def:kmal-kac-moody), @lem:kmal-vacuum and local nilpotence (@prop:kmal-locally-nilpotent). From Chapter 3 you need the standard form (@def:ivbf-standard, @eq:ivbf-coroot) and the normalized form of an affine algebra (@prop:ivbf-normalized). From A9 you need the modules of $\mathfrak{sl}_2$ (@thm:sltw-classification), the [[weyl-group|Weyl group]] of a root system and its presentation (@thm:wgrp-presentation). From A3 you need presentations (@def:pres-presentation) and [[semidirect-product|semidirect products]] (@thm:sdp-internal-semidirect).
