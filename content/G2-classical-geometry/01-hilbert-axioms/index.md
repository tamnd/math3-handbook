---
title: Axioms from Euclid to Hilbert
---

The first proposition of Euclid's Elements builds an equilateral triangle on a segment $AB$. Draw the circle with centre $A$ through $B$ and the circle with centre $B$ through $A$, and call their crossing point $C$, as in @fig:hax-opening. Then $AC$ and $BC$ are both equal to $AB$. The proof uses a point that no postulate of Euclid provides: nothing in his list says that the two circles meet.

::: figure fig:hax-opening {fig=g2-hax-opening width=0.62}
Euclid's Proposition I.1. The circles with centres $A$ and $B$ through each other cross at $C$, and the triangle $ABC$ is equilateral. In the plane of the points with rational coordinates, with $A = (0, 0)$ and $B = (1, 0)$, the point $C = (1/2, \sqrt{3}/2)$ is missing, so the circles do not meet. The hollow dot marks this point.
:::

This chapter repairs the foundation. It reads Euclid's postulates, finds what they leave out, and replaces them with the axioms of David Hilbert. Hilbert has five groups of axioms. We use four of them here: incidence, order, congruence and parallels. The fifth group, continuity, enters in @sec:hax-cartesian. After each group we ask which statements follow from the axioms so far, and we answer with models. A model is a structure in which the axioms are true. A finite model with seven points shows that the incidence axioms say nothing about parallels. The plane with the taxicab distance shows that the congruence test SAS does not follow from the other axioms.

The middle of the chapter is neutral geometry, the geometry of Hilbert's axioms without the parallel axiom. In it we prove that the angle sum of a triangle is at most $180^\circ$, and that Playfair's form of the parallel axiom holds exactly when the angle sum is $180^\circ$. The disc and the sphere of later chapters give the other cases. The chapter ends with the finite affine planes, which satisfy the incidence axioms and the parallel axiom, and with a program that checks the axioms for a finite list of lines.

## Goals

After this chapter you can:

- tell where Euclid's proofs use facts that his postulates do not state;
- state Hilbert's axioms of incidence, order and congruence, and decide whether a given structure satisfies them;
- prove a statement independent of a set of axioms with two models;
- prove the plane separation and crossbar theorems, and the congruence tests ASA and SSS from SAS;
- prove the Saccheri-Legendre theorem, and prove that Playfair's axiom is equivalent to the angle sum $180^\circ$;
- show that $\mathbb{R}^2$ is a model of Hilbert's axioms, and that SAS fails for the taxicab distance;
- build the affine plane over a finite field, and count the points and lines of a finite affine plane.

## Prerequisites

From the geometry of school you need triangles, angles in degrees and the congruence tests, as in the test @sec:g2-are-you-ready. From A1 you need the dot product and the law of cosines for vectors, for @sec:hax-cartesian. From A3 or A1 you need finite fields: the integers modulo a prime $p$ form a field $\mathbb{F}_p$, as in question 9 of the test. We use a [[field]] with four elements in @sec:hax-finite-models, and we build it there.
