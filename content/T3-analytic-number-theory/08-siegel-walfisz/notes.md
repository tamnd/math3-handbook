---
title: Notes
---

## History

Gauss conjectured that the class numbers grow without a bound [@gauss1801]. E. Landau compared the real zeros of two characters in 1918, and this is the root of the proof with four functions. E. Hecke had derived the conjecture from the generalized Riemann hypothesis [@landau1918b]. H. Heilbronn showed in 1934 that it also follows if the hypothesis is false, so it is true [@heilbronn1934]. C. L. Siegel found the full strength in 1935 [@siegel1935]. In the same year A. Page gave a formula with one possible exception [@page1935].

T. Estermann proved in 1931 that every large number is a prime plus a squarefree number [@estermann1931]. A. Walfisz used Siegel's theorem to sharpen the error in this count [@walfisz1936]. Estermann [@estermann1948] and D. Goldfeld [@goldfeld1974] gave short proofs of Siegel's theorem. T. Tatuzawa found the bound with one exception [@tatuzawa1951].

## Where it goes

Chapter 9 uses @thm:ansg-siegel-walfisz for sums over primes near a fraction with a small denominator. Chapter 11 uses it for small moduli, and the large sieve does the rest up to nearly $\sqrt x$. There the constants are not effective for the same reason as here. A proof that exceptional zeros do not exist would repair all these theorems at once.

## Other books

[@davenport2000, Chapters 20 to 22] is the model for this chapter. [@montgomeryvaughan2007, Section 11.3] proves Siegel's theorem and its consequences in a similar way. [@iwanieckowalski2004, Chapters 5 and 22] has more about exceptional zeros and class numbers.

Mathlib [@mathlib2026] knows that $L(1, \chi) \neq 0$ for $\chi \neq \chi_0$, as `DirichletCharacter.LFunction_apply_one_ne_zero`. We found neither Siegel's theorem nor the theorem of Siegel and Walfisz there. A Lean module for this chapter would be `Math3/T3/Ch08SiegelWalfisz.lean`.
