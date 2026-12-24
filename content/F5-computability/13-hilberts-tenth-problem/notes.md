---
title: Notes
---

## History

Hilbert put the problem tenth in his list of 1900 [@hilbert1902b]. Davis gave his normal form in 1953 and conjectured that the c.e. sets are Diophantine [@davis1953]. Robinson studied exponential growth in 1952 [@robinson1952], and Putnam found the trick for positive values [@putnam1960]. Davis, Putnam and Robinson proved in 1961 that c.e. sets are exponential Diophantine [@davisputnamrobinson1961], and Matiyasevich completed the proof in 1970 [@matiyasevich1970]. Davis's exposition of 1973, with Pell sequences in place of Fibonacci numbers, is the proof of this chapter [@davis1973]. Jones, Sato, Wada and Wiens wrote the prime polynomial [@jones1976], Jones the universal equations [@jones1982], and Jones and Matiyasevich the proof by register machines [@jonesmatiyasevich1984].

## Where it goes

Chapter 14 asks how long a computation takes. Over $\mathbb{Q}$ no refereed answer is known as of December 2026 (@sec:mrdp-link-t1), and over rings of integers the problem was settled in 2024.

## Other books

[@matiyasevich1993] is Matiyasevich's own book on the problem, with many refinements. [@mathlib2026] has `Dioph` with `Dioph.ex_dioph`, the Pell sequences `Pell.xn` and `Pell.yn` with `Pell.pell_eq`, their Diophantine definitions `Dioph.xn_dioph` and `Dioph.pell_dioph`, and Matiyasevich's lemma `Pell.matiyasevic`. It proves that exponentiation is Diophantine as `Pell.eq_pow_of_pell` and `Dioph.pow_dioph`. It does not have @thm:mrdp-mrdp.
