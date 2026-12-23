---
title: Notes
---

## History

Dehn posed the word problem in 1911, and he solved it for the fundamental groups of closed surfaces with hyperbolic geometry [@dehn1911]. In 1912 he gave a simpler solution that works with the words: the algorithm of this chapter [@dehn1912]. In 1924 Morse studied the geodesics on closed surfaces of genus greater than $1$ [@morse1924], and @thm:hypg-morse has his name. In 1984 Cannon showed that the discrete groups of motions of hyperbolic space with a compact quotient have finitely many cone types, so their growth series are rational [@cannon1984].

Gromov defined hyperbolic groups in 1987 and developed their theory [@gromov1987]. The notes of a seminar in Bern give full proofs [@ghysdelaharpe1990]. Papasoglu proved in 1995 that a Dehn function below $n^2$ is at most linear [@papasoglu1995]. Ollivier describes the theory of random groups [@ollivier2005].

## Where it goes

Chapter 5 counts the ends of a group, a coarser picture of its shape at infinity. Chapter 9 has spaces of nonpositive curvature, where flat planes are allowed. In Chapter 10 a space on which a mapping class group acts is hyperbolic. A25 continues with small cancellation, the boundary and cube complexes. G2 has the isometries of the hyperbolic plane.

## Other books

Bridson and Haefliger treat hyperbolic spaces and groups in [@bridsonhaefliger1999, Chapters III.H and III.$\Gamma$]. Löh gives a first course in [@loh2017, Chapter 7]. Druţu and Kapovich have a long chapter on hyperbolic spaces and groups [@drutukapovich2018].

Mathlib has the ping-pong lemma as `FreeGroup.injective_lift_of_ping_pong`, and for free products as `Monoid.CoprodI.lift_injective_of_ping_pong` [@mathlib2026]. We found no hyperbolic space, Gromov product or Dehn presentation there.
