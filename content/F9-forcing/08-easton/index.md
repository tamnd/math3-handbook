---
title: Easton's theorem on the continuum function
---

In Chapter 6 we made $2^{\aleph_0}$ large. In Chapter 7 we kept $2^{\aleph_0} = \aleph_1$ and made $2^{\aleph_1}$ large. But a model has infinitely many cardinals, and we want to control them all. Can $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = \aleph_5$ and $2^{\aleph_2} = \aleph_{\omega + 1}$ be true at the same time? Which plans for the values of $2^\kappa$ are possible?

ZFC proves two laws. The values do not decrease, and the cofinality of $2^\kappa$ is greater than $\kappa$. William Easton proved in his thesis that for regular cardinals $\kappa$ these are the only laws. Each plan that respects both is true in some model. For singular cardinals the answer is different, and ZFC proves much more there.

@fig:east-opening shows the first values in three models.

::: figure fig:east-opening {fig=f9-east-opening width=0.92}
The value of $2^{\aleph_n}$ for $n \le 5$ in three models. Circles and the full line: GCH. Squares and the dashed line: $2^{\aleph_0} = \aleph_3$ and $2^{\aleph_1} = \aleph_5$. Triangles and the dotted line: $2^{\aleph_n} = \aleph_{\omega + 1}$ for each $n \le 5$. The row for $\aleph_{\omega + 1}$ stands above a gap.
:::

Section 8.1 states the two laws and starts a game with four values. Section 8.2 changes the value at one regular cardinal, and finds all other values in the new model. Section 8.3 changes two values in two steps, and the wrong order destroys cardinals. Section 8.4 proves the lemma that makes the order harmless. In Section 8.5 we build one poset for all cardinals of a plan, and in Section 8.6 it proves Easton's theorem. Section 8.7 has a sketch for a plan with a proper class of cardinals. Section 8.8 treats singular cardinals: the singular cardinals hypothesis and Silver's theorem. In Section 8.9 a program computes $\aleph_\alpha^{\aleph_\beta}$ in the models of this chapter.

## Goals

After this chapter you can:

- test a plan for the continuum function against the two laws;
- find all values of $2^\mu$ after forcing with $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ over a model of GCH;
- say which cardinals are lost if you force in the wrong order;
- prove Easton's lemma, and use it to find new subsets in a small part of a product;
- build the Easton product for a given plan, and split it at a regular cardinal;
- compute $2^\kappa$ for a singular $\kappa$ in these models;
- prove Silver's theorem with almost disjoint functions and Fodor's lemma.

## Prerequisites

You need Chapters 4 to 7. From Chapter 5 we use the forcing theorem (@thm:fnam-truth, @thm:fnam-definability), nice names (@def:fnam-nice-name) and the theorem on consistency (@thm:fnam-consistency). From Chapter 7 we use the $\theta$-chain condition (@def:pcar-cc), closed posets (@def:pcar-closed), the theorem on new subsets of one cardinal (@thm:pcar-add-subsets) and the product theorem (@thm:pcar-product). From F3 we use cofinality (@def:cof-cofinality), the corollary of König's theorem (@cor:cof-cof-power), the powers under GCH (@prop:cof-gch-powers), stationary sets (@def:club-stationary) and Fodor's lemma (@thm:club-fodor).
