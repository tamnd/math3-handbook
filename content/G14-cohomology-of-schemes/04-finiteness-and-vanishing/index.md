---
title: "Serre's finiteness and vanishing theorems"
---

Take two lines $L_1$ and $L_2$ in $\mathbb{P}^3$ that do not meet, and let $X$ be their union. The function $f$ with the value $0$ on $L_1$ and the value $1$ on $L_2$ is defined on all of $X$ (@fig:sfin-skew). Is it the restriction of a form on $\mathbb{P}^3$?

::: figure fig:sfin-skew {fig=g14-sfin-skew width=0.6}
Two skew lines and the function $f$ on their union. No constant on $\mathbb{P}^3$ restricts to $f$.
:::

It is not: a form of degree $0$ is a constant. But let $L_1$ be the line $x_0 = x_1 = 0$ and $L_2$ the line $x_2 = x_3 = 0$. Then the product $x_0f$ is $0$ on $L_1$ and $x_0$ on $L_2$, so it is the restriction of $x_0$. And $x_2f$ is $0$ on both lines. After multiplication by any coordinate the obstacle is gone. We shall see that $f$ gives the only gap: in each degree $m \neq 0$ all sections on $X$ are restrictions of forms.

This happens for every closed subscheme $X$ of $\mathbb{P}^n$. In each degree the sections that are no restrictions of forms count only finitely many dimensions, and in all large degrees there are none. For $n \geq 2$ the gap in degree $m$ is a cohomology group $H^1(\mathcal{I}(m))$. The reason is a theorem of Serre about all coherent sheaves $\mathcal{F}$ on projective schemes: the groups $H^i(\mathcal{F})$ are finite, and $H^i(\mathcal{F}(m)) = 0$ for $i > 0$ and all large $m$.

In this chapter we prove this theorem and use it. It turns coherent sheaves into graded modules, it recognizes ample sheaves, and it leads to finiteness for all proper morphisms. Because the groups are finite, we can define the Euler characteristic and the arithmetic genus. At the end we ask how large $m$ must be, and one number answers this for all $i$ together.

## Goals

After this chapter you can:

- prove finiteness and vanishing for coherent sheaves on projective schemes by descending induction on the degree;
- pass between coherent sheaves and graded modules, and decide with $H^1$ if a subscheme is projectively normal;
- test with cohomology if an invertible sheaf is ample, and move the test to components and to finite covers;
- prove a statement for all coherent sheaves by dévissage, and apply it to direct images under proper morphisms;
- compute Euler characteristics and arithmetic genera from exact sequences;
- find the regularity of a sheaf from a table of cohomology, and read from it the degrees of equations.

## Prerequisites

From Chapter 1 you need the comparison of cohomology for modules (@thm:shfc-compare), the vanishing above the dimension (@thm:shfc-vanishing), the cohomology of a sheaf on a closed subset (@eq:shfc-closed) and filtrations of sheaves (@lem:shfc-filtration). You also need higher direct images (@prop:shfc-direct-image, @cor:shfc-leray).

From Chapter 2 you need affine schemes (@thm:cech-affine), covers by few affine sets (@cor:cech-bound, @thm:cech-compare) and direct images (@thm:cech-direct-image, @cor:cech-affine-morphism, @prop:cech-projection). You also need flat base change (@thm:cech-flat-base-change) and products (@thm:cech-kunneth).

From Chapter 3 you need the cohomology of $\mathcal{O}(m)$ (@thm:cpsp-cohomology, @cor:cpsp-numbers), hypersurfaces and complete intersections (@prop:cpsp-hypersurface, @thm:cpsp-intersection) and the Koszul complex on $\mathbb{P}^n$ (@lem:cpsp-koszul). One solution uses the splitting of bundles on $\mathbb{P}^1$ (@thm:cpsp-splitting).

From G13 you need coherent sheaves on projective schemes (@thm:qcoh-serre, @thm:qcoh-gamma-star, @prop:qcoh-extend-coherent), the saturated ideal (@thm:prj-saturation) and Veronese embeddings (@prop:prj-veronese, @prop:prj-maps, @exr:lbd-segre). You also need proper morphisms (@prop:vlc-image, @prop:vlc-graph, @prop:vlc-finite-proper), Chow's lemma (@exr:prj-chow) and ample sheaves (@def:lbd-ample, @lem:lbd-ample-rules, @thm:lbd-ample).

From A10 you need the five lemma (@thm:chcx-five) and the Euler characteristic of a complex (@prop:chcx-euler). From A7 you need integrally closed domains (@prop:intx-normal-local, @prop:intx-ufd-normal), and for one exercise associated primes (@prop:pdec-ass-finite).
