---
title: Notes
---

## History

The first proof of Ohsawa and Takegoshi used Kähler geometry. Siu and Berndtsson simplified it, and Chen found a short proof from Hörmander's theorem [@blocki2014a].

Suita proved a strict inequality in @eq:otex-suita for annuli [@suita1972]. Ohsawa saw the relation to the extension theorem and proved $c_D^2 \le 750 \, \pi K_D$. Later proofs gave the factors 2 and 1.954, and Błocki reached 1 in 2013 [@blocki2013]. A second proof of his goes through sublevel sets of Green's function [@blocki2014], and @exr:otex-sublevel is close to it.

Siu's first proof of his theorem was long. The proof by approximation is due to Demailly [@blocki2014a].

## Where it goes

Nadel proved a vanishing theorem for the cohomology with values in multiplier ideal sheaves. G15 needs such theorems for projective manifolds. For $n \ge 2$ the analog of Green's function solves an equation of Monge and Ampère, a subject of N50.

## Link: Riemann surfaces

G6 constructs Green's function on a Riemann surface with Perron's method, and it uses the opposite sign. Suita's question also makes sense there, and the theorem of Guan and Zhou on equality is about such surfaces [@guanzhou2015].

## Other books

Demailly's book [@demailly2012] has chapters on Lelong numbers and on estimates in $L^2$. The survey of Błocki [@blocki2014a] proves the extension theorem with some constant and explains the way to the best one.

## Lean

Mathlib has `ConvexOn.map_integral_le`, Jensen's inequality [@mathlib2026]. We did not find plurisubharmonic functions or the operator $\bar\partial$ on forms there, so only the identity of @lem:otex-ode has a proof in Lean.
