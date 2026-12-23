---
title: Compact groups and the Peter-Weyl theorem
---

Turn a ball by $90^\circ$ about an axis that you choose at random. Then turn it again about a new random axis, and again. The marked point of the ball moves over the sphere, and after some turns every trace of its first position is lost (@fig:pewe-opening). How many turns does it take?

::: figure fig:pewe-opening {fig=g12-pewe-opening width=1.0}
A ball after 1, 2 and 4 turns by $90^\circ$ about random axes. The dots are 700 possible positions of the point that was at the north pole. After one turn they are all in the upper half. After four turns they look uniform.
:::

A walk on the circle is easy to study with a Fourier series, because the functions $e^{imt}$ are homomorphisms and an orthonormal basis at once. For a group that is not abelian, matrices take the place of these numbers. This chapter proves that the entries of the unitary matrix representations of a compact group are enough to build every function in $L^2(G)$. The proof finds the representations as eigenspaces of integral operators.

Section 7.2 proves that the entries are orthogonal, and Sections 7.3 and 7.4 contain the operators and the theorem. Section 7.5 deduces that each compact Lie group is a group of matrices. Section 7.6 has the Fourier series, Section 7.7 all unitary representations, and Section 7.8 the functions on spheres and projective spaces. Section 7.9 answers the question about the ball.

## Goals

After this chapter you can:

- use the orthogonality of matrix coefficients and of characters to split a representation;
- explain why a convolution operator is compact, and how its eigenspaces prove the theorem of Peter and Weyl;
- show that a compact Lie group is isomorphic to a closed group of unitary matrices;
- write a function on a compact group as a Fourier series, and compute its norm from the coefficients;
- find the irreducible parts of $L^2(G/H)$ by Frobenius reciprocity;
- bound the distance of a random walk on a compact group from Haar measure.

## Prerequisites

From Chapters 2 and 3: continuous homomorphisms are smooth, and closed subgroups are Lie groups. From Chapter 5: Haar measure and invariant scalar products. From Chapter 6: the irreducible representations of $SU(2)$ and $SO(3)$ and their characters. From N3: the theorem of Stone and Weierstrass. From N6: the spaces $L^p$ and Fubini's theorem. From N7: complete orthonormal systems and the spectral theorem for compact self-adjoint operators.
