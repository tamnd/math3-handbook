---
title: Euclid's postulates
---

Book I of [Euclid's Elements]{.idx} starts with 23 definitions, 5 postulates and 5 common notions [@heath1908]. The definitions describe the objects: a point is "that which has no part", and a line is "breadthless length". These sentences are not used in any proof. The postulates and the common notions are the statements that the proofs use. In the translation of Heath, the postulates ask that it be possible:

1. to draw a straight line from any point to any point;
2. to produce a finite straight line continuously in a straight line;
3. to describe a circle with any centre and distance;
4. that all right angles are equal to one another;
<!-- mhb:allow W003 the fifth postulate is quoted from Heath's translation -->
5. that, if a straight line falling on two straight lines makes the interior angles on the same side less than two right angles, the two straight lines, if produced indefinitely, meet on that side on which are the angles less than the two right angles.

The common notions are general rules about magnitudes. The first says that things which are equal to the same thing are also equal to one another. The last says that the whole is greater than the part.

Euclid then proves 48 propositions in Book I, and each proof cites the postulates, the common notions and the earlier propositions. This form, a short list of first statements and a chain of proofs from them, is the axiomatic method. Its promise is that each theorem follows from the first statements by logic, so that the figure is never needed.

## The gap in the first proof

Proposition I.1 builds an equilateral triangle on a given segment $AB$ (@fig:hax-opening). Postulate 3 gives the circle with centre $A$ through $B$ and the circle with centre $B$ through $A$. Let $C$ be a point where they cross. Then $AC = AB$, since both are radii of the first circle, and $BC = AB$ for the second circle. By the first common notion $AC = BC$, so the triangle $ABC$ has three equal sides.

Nothing in the list says that the circles meet. To see that this is a real gap, and not a matter of taste, we need a world in which all five postulates hold and the circles do not meet.

::: example ex:hax-rational-plane (The rational plane)
Let the points be the pairs $(x, y)$ of rational numbers. Let a line be the set of rational solutions of an equation $ax + by = c$, with rational $a$, $b$, $c$ and $(a, b) \ne (0, 0)$. Let a circle be the set of rational points at a given distance from a rational centre. Lengths and angles are measured as in $\mathbb{R}^2$.

The postulates hold in this world. Two rational points lie on a line with rational coefficients, so Postulate 1 holds, and a line has rational points as far out as we want, so Postulate 2 holds. Postulate 3 holds, since we may take any rational centre and any rational point on the circle. Postulate 4 holds because angles are measured as in $\mathbb{R}^2$. For Postulate 5, two lines with rational coefficients that are not parallel meet at the solution of two linear equations with rational coefficients, and by Cramer's rule this solution is rational.

Now let $A = (0, 0)$ and $B = (1, 0)$. A point $(x, y)$ on both circles satisfies $x^2 + y^2 = 1$ and $(x - 1)^2 + y^2 = 1$. Subtract the equations to get $2x - 1 = 0$, so $x = 1/2$ and $y^2 = 3/4$. No rational $y$ has $y^2 = 3/4$, since $\sqrt{3}$ is irrational. So the circles have no common point, and Proposition I.1 fails.
:::

Euclid's figures hide other gaps. Many proofs say that a point lies "inside" a triangle or "on the same side" of a line, and no postulate gives a meaning to these words. The proof of Proposition I.4, the congruence test SAS, moves one triangle onto another, and no postulate says that a figure can be moved without a change of shape. Hilbert's answer, in the next sections, adds axioms of order for the words "between", "inside" and "side", and takes SAS itself as an axiom.

## Playfair's axiom

Two lines are parallel when they have no common point. The fifth postulate speaks about angles, but most modern books use a form that speaks only about lines. John Playfair put it in his edition of Euclid of 1795 [@playfair1795].

::: definition def:hax-playfair (Playfair's axiom)
**Playfair's axiom** states: for each line $\ell$ and each point $P$ not on $\ell$, there is at most one line through $P$ that is parallel to $\ell$.
:::

::: lean def:hax-playfair
:::

The axiom asks for at most one parallel. Euclid proves in Proposition I.31, without the fifth postulate, that at least one parallel exists. We prove this from Hilbert's axioms in @prop:hax-alternate-angles. So in Euclid's plane there is exactly one parallel through $P$. In @sec:hax-neutral we prove that, when the other axioms hold, Playfair's axiom is equivalent to the statement that the angle sum of each triangle is $180^\circ$. The fifth postulate is equivalent to Playfair's axiom in the same setting [@hartshorne2000, Chapter 2].

::: check chk:hax-euclid
1. In the rational plane of @ex:hax-rational-plane, does the line $y = x$ meet the circle with centre $(0, 0)$ through $(1, 0)$?
2. Write the negation of Playfair's axiom as a statement that starts "There is a line $\ell$".
3. Which common notion does the proof of Proposition I.1 use, and where?
:::
