---
title: Notes and history
---

## History

Koopman and von Neumann studied systems whose only eigenfunctions are the constants in 1932 and found that correlations then converge outside a thin set of times [@koopmanvonneumann1932]. Halmos treated automorphisms of compact groups in 1943, a class that contains the invertible toral maps [@halmos1943]. In 1944 he proved that a general map is weakly mixing [@halmos1944]. His title says "mixing", and he means weak mixing. Rokhlin proved in 1948 that a general map is not mixing [@rokhlin1948]. So weakly mixing maps that are not mixing had to exist long before Chacon built some from stacks of intervals in 1969 [@chacon1969].

@prop:wmx-renyi is in Rényi's paper of 1958 on mixing sequences of sets [@renyi1958]. The idea of @lem:wmx-van-der-corput comes from van der Corput's work on numbers modulo $1$ [@vandercorput1931]. Furstenberg used averages along several powers in his proof of Szemerédi's theorem in 1977 [@furstenberg1977].

Sinai proved in 1970 that billiards with obstacles are ergodic [@sinai1970], and Bunimovich proved it for the stadium in a paper of 1979 [@bunimovich1979].

## Where it goes

The topological form of mixing is in Section 8.4 of N10, and compact operators are in Chapters 9 and 10 of N7. Chapter 7 studies the systems at the other end, where the eigenfunctions span $L^2$. Chapter 8 computes the entropy of the examples. Chapter 11 joins the two ends in the proof of Szemerédi's theorem and uses @thm:wmx-multiple.

## Other books

Einsiedler and Ward treat mixing and weak mixing in Chapter 2, and Szemerédi's theorem in Chapter 7 [@einsiedler2011]. Walters treats the forms of weak mixing in Chapter 1 [@walters1982]. Petersen has the basic facts in Chapter 2 and more about recurrence in Chapter 4 [@petersen1983]. The averages along several powers are in Chapter 4 of Furstenberg's book [@furstenberg1981].

Mathlib has the ergodic maps $x \mapsto nx$ of the circle as `AddCircle.ergodic_nsmul`, which is @thm:wmx-toral in dimension $1$ for the integers $n > 1$ [@mathlib2026].
