---
title: Notes
---

## History

The notes of Sontag [@sontag1998, Section 5.10, p. 256] tell the history of pole placement. For one input the proof was found in the late 1950s, and Kalman credits J. Bertram, about 1959. For many inputs over the complex numbers, Langenhop gave the first proof, and Popov found one independently about 1964. Over the real numbers Wonham gave a complete proof in 1967 [@wonham1967]. The reduction to one input, the route of @sec:stbz-pole-placement, appeared in a comment of 1968 [@heymannwonham1968]. Sontag cites it under the name of Heymann, and Crossref lists Heymann and Wonham as its authors. The formula carries the name of Ackermann, whose paper on the design of linear control systems appeared in 1972 [@ackermann1972]. Sontag states it as Exercise 5.1.12 on p. 188.

On p. 344 Sontag writes that observers began with J. E. Bertram and R. W. Bass. By the same page the first systematic treatment was due to Luenberger in the early 1960s. Luenberger's paper on observers for multivariable systems appeared in 1966 [@luenberger1966]. Blondel and Tsitsiklis proved in 1997 that the static problem with bounds on the gain is NP-hard [@blondeltsitsiklis1997].

## Where it goes

Section 5.6 uses @thm:stbz-linearization. Chapter 6 finds a gain from a Riccati equation and needs @thm:stbz-stabilizable. Chapter 7 puts the Kalman filter in the place of the observer and uses @thm:stbz-separation. Chapters 7 and 8 build on the controllers of @thm:stbz-output-feedback.

The proof of @thm:stbz-ackermann uses the theorem of Cayley and Hamilton of A2, Chapter 5, and companion matrices appear in A2, Chapter 7. Sections 4.7 and 4.8 use the linearization and the Lyapunov functions of N4, Chapters 9 and 10. The matrix inequality of @prop:stbz-lmi leads to the semidefinite programs of C4, Chapter 9.

## Other books

Chapters 5 and 7 of the book of Sontag [@sontag1998] treat pole placement, stabilization, observers and dynamic feedback, close to this chapter. The book of Trentelman, Stoorvogel and Hautus [@trentelmanstoorvogelhautus2001] treats stabilization and observers with invariant subspaces.

In Mathlib [@mathlib2026], `Matrix.charpoly` is the characteristic polynomial. `Matrix.aeval_self_charpoly` is the theorem of Cayley and Hamilton, the step $p(A + bK) = 0$ in the proof of @thm:stbz-ackermann. `Matrix.charpoly_transpose` says that $A^{\mathsf T}$ and $A$ have the same characteristic polynomial, which turns observers into gains. `Matrix.PosDef` is the condition $P > 0$ of @prop:stbz-lmi.
