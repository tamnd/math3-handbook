---
title: Notes
---

## History

Joseph Hodges found his example in 1951. Le Cam printed it in 1953 and showed that an estimator can be superefficient only on a set of Lebesgue measure $0$ [@lecam1953; @stigler2007; @vandervaart1997]. Hájek proved the convolution theorem in 1970 [@hajek1970]. At about the same time Inagaki found a similar result under stronger conditions [@inagaki1970]. In the same year Hájek gave a talk on the local asymptotic minimax bound, printed in 1972 [@hajek1972; @beran1995]. Le Cam offered another proof of the convolution theorem, from limits of experiments [@lecam1972]. The lemma of Anderson is from 1955 [@anderson1955]. The inequality for integrals is named after papers of Prékopa [@prekopa1971] and Leindler [@leindler1972].

## Where it goes

P16 treats models in which an unknown function is a parameter. The inequality of Prékopa and Leindler has its place in convex geometry (N20).

## Another book

Van der Vaart [@vandervaart1998] derives both theorems from the representation theorem, and treats semiparametric models.

## Lean

Mathlib has the convolution of two normal laws on the line, `ProbabilityTheory.gaussianReal_conv_gaussianReal` [@mathlib2026]. The lemmas and the main theorems of this chapter are not there.
