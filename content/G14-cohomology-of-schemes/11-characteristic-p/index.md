---
title: Characteristic p and the degeneration of the spectral sequence
---

Look at the row $1, 5, 10, 10, 5, 1$ of Pascal's triangle (@fig:dgen-pascal). Its inner numbers are divisible by $5$. So $(x + y)^5 = x^5 + y^5$ modulo $5$: the fifth power respects sums. Now divide the inner numbers by $5$. The quotients $1, 2, 2, 1$ leave no trace in arithmetic modulo $5$, but we see them in arithmetic modulo $25$. For each prime number $p$ the row $p$ has both properties.

::: figure fig:dgen-pascal {fig=g14-dgen-pascal width=0.95}
The rows $0$ to $5$ of Pascal's triangle. The four inner numbers of row $5$ are the multiples of $5$ in the frame. The arrows lead to their quotients by $5$.
:::

This chapter uses both facts for schemes. By the first one the $p$th power of functions is a morphism $F$ from a scheme $X$ over a field of characteristic $p$ to a second scheme $X'$. Cartier's theorem says that the cohomology sheaves of the complex of forms on $X$ are the sheaves of forms on $X'$. The quotients of the second fact are the coefficients of a polynomial $P$. It gives the addition in a ring $W_2(k)$ of numbers modulo $p^2$, and with it a division by $p$.

The main theorem is due to Deligne and Illusie. If $X$ is smooth of dimension less than $p$ over a perfect field, and has a version modulo $p^2$, then the complex of forms is a direct sum of its cohomology sheaves. For proper $X$ it follows that the Hodge-to-de Rham spectral sequence degenerates. A smooth proper scheme in characteristic $0$ has reductions with the same Hodge numbers, so its spectral sequence degenerates too. The same method proves the vanishing theorem of Kodaira, Akizuki and Nakano.

## Goals

After this chapter you can:

- compute the maps $C^{-1}$ and $C$ of Cartier's theorem on the line and on affine space;
- find the Hasse coefficient of a cubic curve, and with it the number of points modulo $p$;
- calculate with Witt vectors of length two, and lift schemes and Frobenius morphisms modulo $p^2$;
- prove the theorem of Deligne and Illusie in dimension less than $p$;
- transfer a statement from characteristic $p$ to characteristic $0$ by a model over a ring of finite type over $\mathbb{Z}$;
- use the vanishing theorem of Kodaira, Akizuki and Nakano, and prove it;
- say which hypothesis fails in the known counterexamples in characteristic $p$.

## Prerequisites

From Chapter 10 you need the de Rham complex and its total Čech complex (@lem:adrc-differential, @prop:adrc-cech), the product of cochains with its signs (@eq:adrc-total, @eq:adrc-product, @eq:adrc-leibniz), and the spectral sequence (@thm:adrc-spectral, @prop:adrc-curves, @ex:adrc-surfaces).

From Chapter 1 you need @thm:shfc-vanishing. From Chapter 2 you need the comparison with Čech cohomology (@thm:cech-affine, @thm:cech-compare), the Čech complex of sheaves (@lem:cech-resolution), affine schemes with nilpotent functions (@cor:cech-reduced), and the projection formula (@prop:cech-projection). You also need field extensions (@thm:cech-flat-base-change), the Künneth formula (@thm:cech-kunneth) and @ex:cech-double-cover. From Chapters 3 to 5 you need Bott's formula (@thm:cpsp-bott), finiteness (@thm:sfin-proper), ample sheaves (@thm:sfin-ample, @prop:sfin-ample-finite) and Serre duality (@cor:sdua-smooth).

From Chapter 8 you need the replacement of a flat complex (@lem:cohb-perfect), and in one exercise @lem:cohb-affine-deformation. Examples and exercises use results on curves and surfaces of Chapters 6 and 7 (@prop:rrcv-ample, @cor:rrcv-vanishing, @ex:rrsf-points, @thm:rrsf-weil-bound).

From G13 you need smooth and étale morphisms (@def:smo-smooth, @prop:smo-unramified, @prop:smo-permanence, @prop:smo-sheaf-rules, @thm:smo-regular). The most important tool is the lifting of homomorphisms (@lem:smo-lifts, @thm:smo-lifting, @thm:smo-etale-local). You also need flat morphisms (@thm:flm-smooth, @cor:flm-smooth-locus, @thm:flm-generic-freeness), morphisms of finite type (@cor:mph-generic-image, @prop:mph-closed-points, @prop:mph-spreading, @exr:mph-ax, @exr:fpr-surjective), separated schemes (@prop:vlc-cover), Chow's lemma (@exr:prj-chow) and ample sheaves (@lem:lbd-ample-rules, @thm:lbd-ample).

From A5 you need perfect fields (@def:sepn-perfect). From A7 you need flat modules (@prop:flt-dedekind, @thm:flt-local-free) and regular local rings (@thm:rlr-domain). From A10 you need the Künneth formula over a field (@thm:exto-kunneth), double complexes (@thm:dbcx-double, @prop:dbcx-resolution-each) and the derived category (@prop:dcat-roofs).
