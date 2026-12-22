---
title: Varieties as spaces with functions, a bridge to schemes
---

A map of the earth in an atlas is flat, and no page shows the whole globe. The atlas is still complete, because it says which points of two pages are the same place. We can do the same with varieties. Take two copies of the affine line, one with the coordinate $t$ and one with the coordinate $s$, and declare that $t$ and $s = 1/t$ are the same point. The result is the projective line. We did not write down an equation or name a space around it (@fig:vspc-opening).

::: figure fig:vspc-opening {fig=g7-vspc-opening width=0.95}
Two copies of the affine line, glued outside their origins in two ways. With $s = 1/t$ the result is $\mathbb{P}^1$. With $s = t$ the result is a line with two origins $o_1$ and $o_2$.
:::

If we glue by $s = t$, we get a strange object: a line with two origins. No projective space contains it. So gluing needs a rule that tells the good results from the bad ones, and we shall find it.

Why should we leave the surrounding space? Some constructions give no equations. If we remove the singular points of a curve by algebra, or divide a surface by a group of symmetries, the answer is a ring for each affine piece. The pieces must then be put together. In 1946 André Weil defined "abstract varieties" in this way. In this chapter a variety is a space whose points carry functions, and the affine varieties are its pages.

The chapter then uses this freedom three times. It normalizes a variety, it divides a variety by a finite group, and it builds line bundles, whose classes on a curve are the divisor classes of Chapter 8. The last section names what the description still leaves out, and there the theory of schemes begins.

## Goals

After this chapter you can:

- describe a variety by its regular functions, and find an affine variety again from its ring;
- glue affine varieties, and decide whether the result is separated;
- prove that a complete smooth curve is projective;
- compute the normalization of a variety, and use normality;
- find the invariants of a finite group and the quotient of a variety by the group;
- describe line bundles by transition functions, and compute their sections on $\mathbb{P}^n$ and on curves.

## Prerequisites

From this book you need Chapters 1 to 5 and the first half of Chapter 8.

- Chapters 1 and 3: the dictionary of an affine variety, regular functions, morphisms, completeness, rational maps.
- Chapters 4 and 5: dimension, finite morphisms, separating transcendence bases, smooth points.
- Chapter 8: rational maps from smooth curves, the smooth projective model of a field, divisors and the class group.

From A7 you need the [[integral-closure|integral closure]], [[noether-normalization|Noether normalization]] and [[discrete-valuation-ring|discrete valuation rings]]. From A3 you need [[group-action|group actions]] and [[orbit|orbits]], and from G1 the [[quotient-topology|quotient topology]].
