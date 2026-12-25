---
title: Proj and projective morphisms
---

The pair $(2/3, 5/7)$ is a point of the affine plane over $\mathbb{Q}$. It is not a point over $\mathbb{Z}$, and no common denominator helps, because a multiple of the pair is another point. In the projective line the pair $(2/3 : 5/7)$ is only a ratio. We may multiply by $21$, and the point is $(14 : 15)$, with integers as coordinates. The same works for each rational point of $\mathbb{P}^n$ (@fig:prj-opening) and for each solution of homogeneous equations.

::: figure fig:prj-opening {fig=g13-prj-opening width=0.95}
The $24$ points of $\mathbb{P}^1(\mathbb{Q})$ with primitive integer vectors that have entries of absolute value at most $4$. Each point is a line through the origin, and we mark one of its two primitive vectors. The small dots are integer vectors that are not marked. They are $0$ and multiples of marked ones.
:::

So homogeneous equations over a ring define schemes that lose no points at any prime. This chapter constructs them. The input is a graded ring $S_\bullet$, for instance $\mathbb{Z}[x, y, z]/(x^2 + y^2 - z^2)$. The output is a scheme $\operatorname{Proj} S_\bullet$. Its points are homogeneous prime ideals, and its functions are locally fractions with a numerator and a denominator of the same degree. A graded ring says all this at once, and we do not glue $n + 1$ pieces by hand each time.

The main result is that the closed subschemes of $\mathbb{P}^n_S$ are proper over $S$. We prove it twice. The first proof is known from Chapter 6: it moves a point and takes its limit. The second one eliminates the coordinates and also gives equations for the image of a closed set. Then we use a graded ring of another kind, the sum of the powers of an ideal. Its Proj is a blow-up, now of any closed subscheme and not only of a point. At the end of the chapter a threefold shows that a proper scheme need not be projective.

## Goals

After this chapter you can:

- find the pieces of $\operatorname{Proj} S_\bullet$ and their rings, also for coordinates with weights;
- decide whether two homogeneous ideals define the same closed subscheme;
- take fibres and base changes of a scheme given by homogeneous equations;
- prove in two ways that projective space is proper, and find equations for the image of a closed set;
- embed products of projective schemes in a projective space;
- compute the pieces of a blow-up, its exceptional divisor and a strict transform;
- state Chow's lemma, and say why Hironaka's threefold is proper and not projective;
- compute a saturation with Gröbner bases.

## Prerequisites

You need Chapters 3 to 6 of this book. The most used results are the pieces of projective space (@def:schm-projective-space), closed subschemes and base change (Chapter 4), finite morphisms (Chapter 5) and the valuative criterion (@thm:vlc-proper). From A7 you need [[graded-ring|graded rings]] and [[homogeneous-ideal|homogeneous ideals]] (@sec:hsam-graded), Rees algebras (@def:acmp-rees-algebra) and elimination (@thm:grob-elimination). Chapters 3 and 9 of G7 treat complete varieties and blow-ups at points. We do not use sheaves of modules or line bundles. They come in Chapters 8 and 9.
