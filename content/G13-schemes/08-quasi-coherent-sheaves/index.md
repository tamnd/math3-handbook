---
title: Quasi-coherent sheaves
---

The ideal $(x, y)$ of $k[x, y]$ consists of the polynomials that vanish at the origin. How many generators does it need near a point $P$ of the plane? If $P$ is not the origin, then $x$ or $y$ is invertible near $P$, and one generator is enough. At the origin you need two (@fig:qcoh-opening). So one module gives a family of vector spaces over the plane, and their dimension is not constant.

::: figure fig:qcoh-opening {fig=g13-qcoh-opening width=0.8}
The number of generators that the ideal $(x, y)$ needs near the points of the plane over $\mathbb{F}_7$. The horizontal and the vertical coordinate go from $-3$ to $3$. The number is $1$ at $48$ points and $2$ at the origin.
:::

A module over a ring $A$ becomes in this way an object on the space $\operatorname{Spec} A$. This chapter builds it. The object is a sheaf, its sections over $D(f)$ are the elements of $M_f$, and its fibre at a point is a vector space over the residue field. On a scheme that is not affine we glue such sheaves. The result is a *quasi-coherent sheaf*. These sheaves are to a scheme what modules are to a ring.

Three questions lead through the chapter. Which operations with modules survive the gluing? What does the dimension of the fibres say about the sheaf? And how do you find sections on projective space, where the functions are only the constants?

## Goals

After this chapter you can:

- make a sheaf from a module, and get the module back from the sheaf;
- decide whether a given sheaf of modules is quasi-coherent;
- compute direct images, pullbacks, tensor products and fibres of quasi-coherent sheaves;
- describe closed subschemes by sheaves of ideals, and affine morphisms by sheaves of algebras;
- use the rank of the fibres to prove that a sheaf is locally free;
- find all sections of the sheaves $\mathcal{O}(d)$ on projective space over any ring;
- prove that a coherent sheaf on a closed subscheme of $\mathbb{P}^n$ has enough sections after a twist.

## Prerequisites

You need Chapters 1 to 5 of this book, above all the exact sequence of @thm:aff-exact, quasi-compact and quasi-separated schemes (@sec:schm-qcqs), closed subschemes (@thm:fpr-closed-affine) and affine morphisms (@def:mph-affine). From F6 you need kernels, cokernels and exact sequences of sheaves (Chapter 12). From A7 the text uses localization, the support of a module and Nakayama's lemma (Chapter 2), graded modules (Chapter 9) and locally free modules (Chapter 12). The line bundles $\mathcal{O}(d)$ of G7 (Section 12.8) come back in the last part.
