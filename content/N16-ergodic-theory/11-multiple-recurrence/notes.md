---
title: Notes and history
---

## History

Erdős and Turán asked for the size of $r_3(N)$ in 1936 [@erdosturan1936]. Behrend's lower bound is from 1946 [@behrend1946]. Roth proved in 1953 that $r_3(N)/N$ tends to $0$ [@roth1953], and Szemerédi's paper for all lengths is from 1975 [@szemeredi1975]. Furstenberg's proof is from 1977 [@furstenberg1977]. A second paper, with Katznelson and Ornstein, presents the ergodic proof [@furstenbergkatznelsonornstein1982]. Varnavides showed in 1959 that a dense set contains many progressions of three terms, not only one [@varnavides1959] (@exr:fmr-many).

## Where it goes

D8 studies such questions with finite sums and Fourier transforms. There the proof of Roth's theorem gives a bound for $r_3(N)$, which our proof does not. N43 studies commuting maps and nilpotent groups.

## Other books

Einsiedler and Ward give the same proof with more examples [@einsiedler2011, Chapter 7]. Furstenberg's book treats commuting maps [@furstenberg1981, Chapters 6 and 7]. Tao's lectures compare the ergodic proof with other proofs [@tao2009, Chapter 2].

Mathlib has Roth's theorem as `roth_3ap_theorem_nat` and Behrend's bound, with the same constant $4$ as @prop:fmr-behrend, as `Behrend.roth_lower_bound` [@mathlib2026]. We found neither Szemerédi's theorem nor the correspondence principle there.
