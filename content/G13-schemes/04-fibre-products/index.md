---
title: Morphisms and fibre products
---

Over $\mathbb{R}$ the equation $x^2 + y^2 = 1$ is a circle. Over $\mathbb{F}_5$ it has $4$ solutions, over $\mathbb{F}_7$ it has $8$, and over $\mathbb{F}_{11}$ it has $12$ (@fig:fpr-opening). Over $\mathbb{F}_2$ it has $2$ solutions. There the circle is a line, and this line is thickened. We have one equation with integer coefficients, and many curves. Is there one object behind them?

::: figure fig:fpr-opening {fig=g13-fpr-opening width=0.95}
The solutions of $x^2 + y^2 = 1$ in $\mathbb{R}$, $\mathbb{F}_5$, $\mathbb{F}_7$ and $\mathbb{F}_{11}$. The remainders are drawn from $-(p - 1)/2$ to $(p - 1)/2$. The program finds $4$, $8$ and $12$ solutions in the finite fields.
:::

The object is one scheme $C$ over $\operatorname{Spec}\mathbb{Z}$. Each of the curves arises from $C$ when we change the base from $\mathbb{Z}$ to another ring. The construction that does this is the fibre product. It is a pullback in the category of schemes, and it has many uses. The fibre of a morphism over a point, the intersection of two curves and the product of two varieties are all fibre products.

A morphism is a family of schemes, one for each point of the base. This is the view of Part II of the book. Here we construct fibre products, find their points, and use them to define closed subschemes and their intersections. Then we ask which properties of a scheme remain when the field becomes larger.

## Goals

After this chapter you can:

- construct the fibre product of two schemes, and name its points with their residue fields;
- compute the fibres of a morphism, with their nilpotent functions;
- change the base of a scheme, and tell which properties remain;
- describe the closed subschemes of an affine scheme by ideals, and intersect them;
- put the reduced structure on a closed set, and find the image of a morphism as a scheme;
- decide whether a scheme over a field is geometrically reduced, irreducible or connected;
- compute the fibres of a polynomial over $\mathbb{Z}$ for many primes.

## Prerequisites

You need Chapters 1 to 3 of this book: gluing of schemes, maps to an affine scheme, the points with values in a ring and the criterion for affine schemes. From F6 you need [[pullback-square|pullback squares]] and the Yoneda lemma. From A6 you need the [[tensor-product-algebras|tensor product of algebras]], and from A5 [[perfect-field|perfect fields]] and separable extensions. The lists with labels are in @sec:g13-recall.
