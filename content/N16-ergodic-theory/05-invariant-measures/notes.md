---
title: Notes and history
---

## History

Krylov and Bogolyubov proved in 1937 that a continuous map of a compact metric space has an invariant measure [@krylov1937]. Oxtoby wrote a survey of this theory in 1952 [@oxtoby1952].

Weyl proved @thm:uqe-weyl-polynomial in 1916 by estimates of exponential sums [@weyl1916]. Furstenberg found @thm:uqe-furstenberg in 1961, in a paper that also has a minimal map of the torus with several invariant measures [@furstenberg1961]. The proof of Weyl's theorem by skew products is in his book [@furstenberg1981].

The Thue-Morse sequence is implicit in a paper of Prouhet from 1851. Thue introduced it in 1906 in a study of words without repetition, and Morse found it again in 1921 in the geometry of surfaces. Allouche and Shallit tell this story [@allouche1999]. Morse and Hedlund made the shift on sequences a subject of its own [@morse1938]. Michel studied the unique ergodicity of primitive substitutions [@michel1976].

## Where it goes

Chapter 7 finds the spectrum of odometers and of the Thue-Morse system. Chapter 8 compares the invariant measures of one map by their entropy. Chapter 10 writes each of them as an average of ergodic ones. The rate in Weyl's theorem belongs to T19.

## Other books

Einsiedler and Ward treat the subject in Chapter 4 [@einsiedler2011], Walters in Chapter 6 [@walters1982] and Furstenberg in Chapter 3 [@furstenberg1981]. Queffélec's Chapter 5 is about the systems of substitutions [@queffelec2010]. Kuipers and Niederreiter treat equidistribution [@kuipers1974].

Mathlib has the existence of an invariant measure as `exists_measurePreserving_probabilityMeasure`. The statement of @thm:uqe-extreme on extreme points is `Ergodic.iff_mem_extremePoints`. For a rotation of a compact group `ergodic_mul_left_iff_denseRange_zpow` says that it is ergodic exactly if the powers of the element are dense [@mathlib2026].
