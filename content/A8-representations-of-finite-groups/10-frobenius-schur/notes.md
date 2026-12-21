---
title: Notes
---

## History

Frobenius and Schur introduced the indicator in 1906 [@frobeniusschur1906]. They proved that the sum of $\chi(g^2)$ over the group is $|G|$, $0$ or $-|G|$ for an irreducible character, and that the sign decides whether the representation is equivalent to a real one. In the same paper they counted the square roots of an element with the characters, as in @thm:fsi-square-roots. Earlier in the same volume, Schur studied the fields over which a representation can be written [@schur1906]. There he introduced the index $m_F(\chi)$ and proved that it divides $\chi(1)$.

## Where it goes

Chapter 9 constructs the irreducible representations of $S_n$ over $\mathbb{Q}$ (@cor:ytab-rational), and @cor:fsi-symmetric-involutions uses this. Chapter 11 works over fields of positive characteristic.

In Mathlib [@mathlib2026], `QuaternionGroup n` is the generalized quaternion group of order $4n$, with `QuaternionGroup.orderOf_xa` and `QuaternionGroup.xa_sq` for its elements of order $4$, as in @exr:fsi-lean-quaternion. The theorem `Representation.char_dual` says that the dual has the character $g \mapsto \chi(g^{-1})$, the first step of @prop:fsi-self-dual. The Frobenius-Schur indicator and the Schur index are not yet in Mathlib.

## Other books

[@isaacs1976, Chapter 4] proves @thm:fsi-indicator and @thm:fsi-square-roots. [@isaacs1976, Chapter 10] develops the Schur index over any field of characteristic $0$. [@serre1977, Section 13.2] treats the field $\mathbb{R}$ and the three types. [@fultonharris1991, Lecture 3] describes real and quaternionic representations with the invariant forms.
