---
title: Notes
---

## History

William Osgood proved in 1899 that a bounded function is analytic if it is analytic in each variable. He left open whether the bound is needed [@osgood1899]. Section 4.3 gives the answer.

Henri Poincaré showed in 1907 that two domains in $\mathbb{C}^2$ cannot always be mapped onto each other. He also found the group of the ball [@poincare1907a]. His method assumes that the maps are still regular on the boundary. Karl Reinhardt remarked this in 1921 and did without it. Reinhardt's paper separates the ball and the bidisc [@reinhardt1921].

Henri Cartan's long paper of 1931 proves the uniqueness theorem by iterates and gets from it the theorem on bounded circular domains (@cor:hsev-circular), both in two variables. A footnote says that this proof for circular domains is already in his note of 1930. It adds that Heinrich Behnke published a proof for a part of these domains when Cartan announced the theorem [@cartan1931].

## Where it goes

Chapter 2 studies domains that depend only on the absolute values of the coordinates, and the first theorem that is false for $n = 1$: a hole can disappear. Chapters 5 and 6 solve the $\bar\partial$-equation. Chapter 8 returns to zero sets and to injective maps. Chapter 11 measures domains with the Bergman metric.

The automorphism group of a bounded domain is small: an automorphism is fixed by its value and its derivative at one point. The group of $\mathbb{C}^2$ is far larger, see @exr:hsev-shears. Jean-Pierre Rosay and Walter Rudin study the maps of $\mathbb{C}^n$ into itself [@rosayrudin1988].

## Other books

Lars Hörmander [@hormander1990], R. Michael Range [@range1986] and Steven Krantz [@krantz2001] wrote textbooks on several complex variables.

## Lean

Mathlib has the integral over a torus as `torusIntegral`, the identity theorem for analytic functions, the maximum principle and Liouville's theorem [@mathlib2026]. We did not find Cauchy's formula on a polydisc, Osgood's lemma, or the operator $\bar\partial$ on forms there. The statement in @exr:hsev-lean starts from complex differentiability, and slices replace the missing formula.
