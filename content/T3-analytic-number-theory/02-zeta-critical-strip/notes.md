---
title: Notes
---

## History

Riemann's memoir of 1859 introduced $\zeta(s)$ for complex $s$ [@riemann1859]. It has the functional equation, the function $\xi$, its product over the zeros and the hypothesis on the zeros. It gives little proof for the product. Hadamard proved it in 1893 with his theory of entire functions [@hadamard1893], and it was one of the reasons for that theory. Von Mangoldt gave a proof of Riemann's formula for the number of primes, with the zeros in it, in 1895 [@vonmangoldt1895].

Phragmén and Lindelöf published their extension of the maximum principle in 1908 [@phragmenlindelof1908]. In the same year Lindelöf used it to bound $\zeta$ in the critical strip [@lindelof1908]. Gram computed fifteen zeros in 1903 with the formula of Euler and Maclaurin [@gram1903]. In 1932 Siegel studied Riemann's papers in the library in Göttingen and published what he found [@siegel1932]. Riemann had computed zeros with a formula that was better than all that was known seventy years later. Apéry's theorem on $\zeta(3)$ is from 1978 [@apery1979].

## Where it goes

Chapter 3 needs only a little of this chapter: that $\zeta$ has no zeros on $\sigma = 1$, and its size near this line. Chapter 6 puts @cor:anzf-log-derivative and @cor:anzf-gamma-size together and finds a region without zeros to the left of $\sigma = 1$. Chapter 7 counts the zeros and writes $\psi(x)$ as a sum over them. Chapter 4 repeats Sections 2.2 and 2.4 for the L-functions of characters. Section 10.6 has the mean square on the critical line. Chapter 12 is about the Riemann hypothesis and the Lindelöf hypothesis. T18 is a whole book on the zeta function.

## Other books

Titchmarsh's book is the standard work on this chapter [@titchmarsh1986]: Chapter 2 for the functional equation, Chapters 4 and 5 for approximation and growth, and Chapter 7 for mean values. Davenport's book is shorter and goes straight to the primes [@davenport2000, Chapters 8 to 12]. Edwards follows Riemann's memoir line by line [@edwards1974]. Chapter 2 has the product, and Chapters 6 and 7 are about computing.

Mathlib has a part of this chapter [@mathlib2026]. Poisson's formula with a decay hypothesis is `Real.tsum_eq_tsum_fourier_of_rpow_decay`, and @thm:anzf-phragmen-lindelof is `PhragmenLindelof.vertical_strip`. The trivial zeros are in `riemannZeta_eq_zero_iff_of_re_nonpos`. The set of all zeros is `riemannZetaZeros`, and `isDiscrete_riemannZetaZeros` says that it is discrete. The function $Z(t)$ is `hardyZ`. Stirling's formula for complex $z$, the convexity bound and the product over the zeros still need formal proofs. A Lean module for this chapter would be `Math3/T3/Ch02ZetaStrip.lean`.
