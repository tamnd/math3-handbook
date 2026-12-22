---
title: Notes
---

## History

Poincaré proved the theorem in 1890 in his paper on the problem of three bodies [@poincare1890]. Zermelo used it against the mechanical theory of heat in 1896, and Boltzmann answered in the same year [@zermelo1896; @boltzmann1896]. Kac found the mean return time in 1947, for stationary sequences of random variables [@kac1947]. The induced transformation is from Kakutani's paper of 1943 [@kakutani1943]. Halmos and Rokhlin studied the "general" measure-preserving map in 1944 and 1948 [@halmos1944; @rokhlin1948], and the lemma on towers has the name of Rokhlin. Hopf's decomposition has its name from the author of the first book on ergodic theory in the style of today, of 1937 [@hopf1937].

Van der Waerden proved his theorem in 1927 by a double induction on finite colorings [@waerden1927]. The proof by recurrence is due to Furstenberg and Weiss, in a paper of 1978 that also treats several maps that commute [@furstenbergweiss1978].

## Where it goes

The columns over a set come back in Chapter 5 for continued fractions. Chapter 8 uses towers for the entropy, and Chapter 9 for isomorphisms. Chapter 11 proves multiple recurrence with a measure, and with it Szemerédi's theorem.

## Other books

[@petersen1983, Section 2.3] treats recurrence with a measure, and its Section 4.3 van der Waerden's theorem. [@einsiedler2011, Chapter 2] has recurrence and ergodicity in one chapter. [@furstenberg1981, Chapters 1 and 2] is the source for recurrence in compact spaces and its use for colorings. For proofs by counting see [@graham1990].

Mathlib has Poincaré's theorem as `MeasureTheory.Conservative.ae_mem_imp_frequently_image_mem`, for conservative maps, with `MeasureTheory.MeasurePreserving.conservative` for finite measures. @prop:prc-soon is close to `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem_of_measure_univ_lt_mul_measure`, and @thm:prc-vdw follows from `Combinatorics.exists_mono_homothetic_copy` [@mathlib2026].
