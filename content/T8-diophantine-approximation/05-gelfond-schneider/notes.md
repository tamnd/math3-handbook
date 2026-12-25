---
title: Notes
---

## History

Hilbert asked the question in 1900 [@hilbert1902b]. Gelfond proved in 1929 that $\alpha^\beta$ is transcendental if $\beta$ is an irrational number in an imaginary quadratic field, and this contains $e^\pi$ [@gelfond1929]. Kuzmin treated real quadratic $\beta$ in 1930, and this contains $2^{\sqrt2}$ [@kuzmin1930]. In 1934 Gelfond [@gelfond1934] and Schneider [@schneider1935] proved the general theorem, independently and with different functions. @sec:dgsc-real follows Schneider's choice of functions, and @sec:dgsc-gelfond follows Gelfond's.

Siegel stated his lemma in 1929 for other functions [@siegel1929]. Laurent replaced the auxiliary function by one determinant [@laurent1994].

## Where it goes

Chapter 6 treats linear forms in more than two logarithms. There a lower bound takes the place of "not zero", as in @exr:dgsc-lower-bound. Chapter 7 proves the sharp form of Siegel's lemma. T22 proves the theorem of Schneider and Lang, which contains the theorem of this chapter.

In Mathlib [@mathlib2026] Siegel's lemma is `Int.Matrix.exists_ne_zero_int_vec_norm_le` in the file `NumberTheory/SiegelsLemma.lean`. A version for number fields is in the file `NumberTheory/NumberField/House.lean`. The Gelfond-Schneider theorem is not in the version that this book uses.

## Other books

Chapter 2 of [@baker1975b] is about linear forms in logarithms and contains the theorem as a case. Niven's book [@niven1956, Chapter 10] has a proof with many details. Waldschmidt's book [@waldschmidt2000] works with interpolation determinants from the start, and it treats the six exponentials theorem.
