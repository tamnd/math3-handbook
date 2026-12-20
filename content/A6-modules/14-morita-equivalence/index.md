---
title: Morita equivalence
---

A module over $M_2(k)$ is a pair of vectors over $k$ moved by matrices, and a module over $k$ is a vector space. The two categories of modules look the same: submodules, simple modules and projective modules match, and the free modules do not (@fig:mrt-opening). This chapter makes this precise. Rings with the same category of modules are Morita equivalent, and the Morita theorem finds all of them from one module, a progenerator. Morita equivalent rings have the same center and the same ideals, each left Artinian ring has a basic ring in its class, and Brauer equivalence of Chapter 13 is Morita equivalence.

::: figure fig:mrt-opening {fig=a6-mrt-opening width=0.85}
The equivalence between modules over $k$ and modules over $M_2(k)$. A vector space $M$ goes to the column module $M^2$, and a module $N$ goes back to $E_{11}N$. The rows show $k$, $k^2$ and $k^3$ with the dimensions of their images, $2$, $4$ and $6$.
:::

## Goals

After this chapter you can:

- write each module over $M_n(R)$ as $M^n$ for an $R$-module $M$, and match their submodules;
- decide which properties of modules an equivalence keeps, and show that freeness is not one of them;
- find progenerators, full idempotents and the corner rings $eRe$;
- prove the Morita theorem for a progenerator, and list the rings Morita equivalent to a semisimple ring;
- show that the center and the ideals are Morita invariant, and find the basic ring of a left Artinian ring.

## Prerequisites

You need idempotents, bimodules and endomorphism rings from Chapter 1 (@thm:lmod-end-of-r, @thm:lmod-end-free, @def:lmod-bimodule) and the five lemma from Chapter 2 (@thm:exsq-five). You need [[projective-module|projective modules]] from Chapter 3 (@prop:proj-columns), [[tensor-product-modules|tensor products]] and the [[tensor-hom-adjunction|tensor-hom adjunction]] from Chapters 5 and 6 (@thm:tnsm-right-exact, @thm:hadj-adjunction), and results of Chapters 9 to 13. These are @thm:flen-krull-schmidt, @thm:ssm-end-isotypic, @thm:artw-matrix-simple, @def:jrad-principal-indecomposable, and @def:csa-brauer-equivalence. From F6 you need functors and natural isomorphisms (@def:eqv-equivalence).
