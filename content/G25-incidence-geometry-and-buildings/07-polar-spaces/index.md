---
title: Polar spaces
---

Take a bundle of straight rods, fix their ends on two horizontal circles, and turn the top circle a little. The rods stay straight, but together they make a curved surface, the surface of some cooling towers. @fig:shlt-rods shows it. Each point of the surface lies on two rods, one of each family. Two rods of one family never meet. Two rods of different families meet in one point or are parallel, and in projective space the parallel ones meet at infinity.

::: figure fig:shlt-rods {fig=g25-shlt-rods width=0.9}
A hyperboloid of one sheet made of straight rods. The rods of one family lean to the left, and the rods of the other family lean to the right. Each point of the surface lies on one rod of each family. The middle circle is the set of the points with $z = 0$.
:::

In projective space the surface becomes a quadric. Its points and lines obey one short rule: a point off a line is collinear with exactly one point of the line, or with all of them. This chapter takes this rule as an axiom, together with two small conditions. The spaces that satisfy the axioms are the polar spaces. The zeros of alternating, Hermitian and quadratic forms give examples in each dimension and over each field.

From the axioms only, we prove that the subspaces in which any two points are collinear are projective spaces, and that the maximal ones all have one dimension. Over a finite field we count the points and the maximal subspaces of the six families of forms. Then we meet the Klein quadric, whose points are the lines of a projective space of dimension $3$. At the end we state, without proof, the theorem of Tits that lists the polar spaces of rank at least $3$.

## Goals

After this chapter you can:

- check the axioms of a polar space, and say why the affine tower fails and its projective completion does not;
- prove that the totally singular subspaces of an alternating, a Hermitian or a quadratic form form a polar space;
- prove from the axioms that each singular subspace is a projective space, and that all maximal singular subspaces have the same dimension;
- count the points and the maximal totally singular subspaces of the six families of forms over $\mathbb{F}_q$;
- split the maximal subspaces of a hyperbolic quadric into two families;
- translate between the lines of $\mathbf{P}^3(F)$ and the points of the Klein quadric;
- say what the theorem of Tits states, and which parts of it this chapter proves.

## Prerequisites

The chapter works in a partial linear space (@def:plax-partial-linear). From Chapter 3 it uses the axioms of a synthetic projective space (@def:vebl-space) and bases and dimensions (@thm:vebl-basis, @eq:vebl-dimension, @prop:vebl-hyperplane). It also uses the space $\mathbf{P}(V)$ over a division ring (@prop:vebl-linear) and the theorem of Desargues in space (@thm:vebl-desargues). From A2 it uses alternating and quadratic forms (@def:form-alternating, @def:form-quadratic-field, @thm:form-symplectic-basis) and the exterior square (@thm:wedge-basis, @thm:wedge-decomposable, @thm:wedge-independence, @prop:wedge-product-rules). From A5 it uses the automorphisms and the multiplicative group of a finite field (@thm:ffld-galois-cyclic, @prop:ffld-generators). Chapter 9 of volume A15 proves Witt's extension theorem. This chapter does not use it: @sec:shlt-maximal proves from the axioms the consequence that we need, and @sec:shlt-counts counts with its own method.
