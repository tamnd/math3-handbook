---
title: The functor of points
---

The equation $x^2 + y^2 = 1$ has solutions in every ring. Over $\mathbb{R}$ they form a circle. Over $\mathbb{F}_{13}$ there are $12$ of them, and over $\mathbb{Z}/8$ there are $16$ (@fig:fop-opening). A formula with sums and products adds two angles on the real circle. The same formula combines two solutions in each other ring. It never asks in which ring we are.

::: figure fig:fop-opening {fig=g13-fop-opening width=0.95}
The solutions of $x^2 + y^2 = 1$ in three rings: the real numbers, the field with $13$ elements, and $\mathbb{Z}/8$. A program found the $12$ and the $16$ points.
:::

So what is "the circle"? Chapter 3 gave one answer: a space with a sheaf of functions, glued from spectra of rings. This chapter gives a second answer. The circle is the rule that sends each ring to its set of solutions. We prove that this rule knows everything about the scheme, and that a morphism of schemes is the same as a family of maps between the sets of solutions.

Then we turn the question around. A rule comes first, and we look for a scheme. Which scheme has the planes in a space of dimension $4$ as its points, or the invertible matrices, or the sets of $n$ points on a line? We need a test that a rule comes from a scheme. The test says: its elements glue, and it is covered by pieces that come from schemes.

## Goals

After this chapter you can:

- describe a scheme and a morphism by points with values in rings;
- decide whether a rule on rings or schemes is a Zariski sheaf, and prove that it comes from a scheme;
- construct projective spaces, Grassmannians and projective bundles from the rule that they represent;
- compute tangent spaces with dual numbers, for equations, for matrix groups and for Grassmannians;
- work with group schemes such as $\operatorname{GL}_n$, the roots of unity and the kernel of the Frobenius map;
- describe families of points on a line by polynomials, and say what a Hilbert scheme is;
- explain why line bundles, and objects with automorphisms, often have no space that classifies them.

## Prerequisites

You need the [[yoneda-lemma|Yoneda lemma]] and [[representable-functor|representable functors]] (F6, Chapter 4). @sec:fop-opening, @sec:fop-yoneda and @sec:fop-zariski use Chapters 1 to 4 of this book. Later sections use proper morphisms (Chapter 6), line bundles and maps to projective space (Chapter 9), smooth morphisms (Chapter 10) and flat families (Chapter 11). The Grassmannian varieties of G7, Chapter 10, are a good preparation for @sec:fop-grassmannian.
