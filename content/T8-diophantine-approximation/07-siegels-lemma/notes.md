---
title: Notes
---

## History

Thue proved his theorem in 1909 [@thue1909] and used it for the equations that now carry his name. Siegel lowered the exponent in his thesis of 1920, printed in 1921 [@siegel1921a]. In 1929 he stated his lemma in the form that we use, and he showed that a curve of genus at least $1$ has only finitely many integral points [@siegel1929]. Dyson [@dyson1947] and Gelfond [@gelfond1960] reached $\sqrt{2n}$. Roth reached $2$ in 1955 [@roth1955]. Bombieri and Vaaler proved the sharp form of Siegel's lemma in 1983 [@bombierivaaler1983].

## Where it goes

Chapter 8 proves Roth's theorem with polynomials in many variables. Chapter 10 solves Thue equations, and there the explicit polynomials of @sec:dsie-polynomial come back. In Mathlib [@mathlib2026] Siegel's lemma is `Int.Matrix.exists_ne_zero_int_vec_norm_le` and the determinant is `Polynomial.wronskian`; the index and Thue's theorem are not there.

## Other books

Schmidt [@schmidt1980, Chapter V] proves Roth's theorem with the index of this chapter. Bombieri and Gubler [@bombierigubler2006, Chapters 2 and 6] treat Siegel's lemma over number fields and Roth's theorem with heights. Cassels [@cassels1957, Chapter VI] has a short proof of Roth's theorem.
