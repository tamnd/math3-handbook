---
title: The group law and Weierstrass equations
---

Chapter 1 drew a line through two points of a cubic and found a third (@thm:cubc-rational-third). On $y^2 = x^3 - 2$ the tangent at $P = (3, 5)$ meets the curve again at $(129/100, 383/1000)$ (@prop:cubc-fermat-tangent), and the line through $P$ and this point is the tangent itself. A second step gives more: reflect in the $x$-axis to get $2P$, and the line through $P$ and $2P$ gives a new rational point (@fig:glaw-opening).

::: figure fig:glaw-opening {fig=t4-glaw-opening width=0.95}
The group law on $y^2 = x^3 - 2$. Left: the chord through $P = (3, 5)$ and $Q = 2P$ meets the curve a third time at $P * Q$, and the vertical line through that point gives $P + Q = 3P$, with $x = 164323/29241$. Right: the tangent at $P$ meets the curve at $P * P$, and its reflection is $2P = (129/100, -383/1000)$.
:::

This chapter proves that the rule "third point, then reflect" makes the points of the curve an abelian group, with the point at infinity $O$ as zero. Associativity is the hard part, and it rests on the theorem of Cayley and Bacharach about nine points where two cubics meet.

The group law then gets formulas that a computer can run over any field. For characteristic 2 and 3 the chapter sets up the general Weierstrass equation, with its discriminant $\Delta$ and its j-invariant.

Nagell's algorithm turns Fermat's cubic $x^3 + y^3 = z^3$ into $y^2 = x^3 - 432$. Over $\mathbb{R}$ the group is a circle or two circles, over $\mathbb{C}$ a torus, and over $\mathbb{F}_5$ the curve $y^2 = x^3 + x + 1$ has a cyclic group of nine points.

## Goals

After this chapter you can:

- add and double points, by the picture and by the formulas;
- prove that the points of an elliptic curve form an abelian group;
- state the Cayley-Bacharach theorem and prove it for nine points in general position;
- compute the discriminant and the j-invariant of a Weierstrass equation;
- bring a Weierstrass equation to short form, and decide when two curves are isomorphic;
- bring a cubic with a rational flex to Weierstrass form;
- describe $E(\mathbb{R})$ and $E(\mathbb{C})$, and compute $E(\mathbb{F}_p)$ for a small prime $p$.

## Prerequisites

From Chapter 1 you need the projective plane (@def:cubc-projective-plane), nonsingular cubics (@prop:cubc-weierstrass-smooth), the fact that a line meets a cubic in three points (@thm:cubc-line-cubic), and the chord-and-tangent rule (@def:cubc-chord-tangent). From A3 you need [[abelian-group|abelian groups]], [[cyclic-group|cyclic groups]] and @thm:fab-structure. From A5 you need [[finite-field|finite fields]] (@thm:ffld-existence) and the [[polynomial-discriminant|discriminant of a polynomial]] (@def:cgal-discriminant). From N5 you need the [[elliptic-curve|elliptic curve]] $y^2 = 4x^3 - g_2x - g_3$ over $\mathbb{C}$ (@def:ell-elliptic-curve), its addition theorem (@thm:ell-addition), and the [[complex-torus|complex torus]] $\mathbb{C}/\Lambda$.
