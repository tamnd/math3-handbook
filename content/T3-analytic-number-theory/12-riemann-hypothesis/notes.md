---
title: Notes
---

## History

Riemann stated the hypothesis in 1859 in one sentence of his paper on the primes [@riemann1859]. In 1912 Littlewood proved the equivalence with a bound for $M(x)$ [@littlewood1912]. Two results of 1914 concern the zeros themselves. Hardy proved that infinitely many of them lie on the line [@hardy1914], and Bohr and Landau proved that almost all of them lie close to it [@bohrlandau1914]. Hardy's own proof uses the theta function (@exr:anrh-hardy-theta). Our comparison of two integrals is a later method [@titchmarsh1986, Chapter 10].

Backlund found the connection of Lindelöf's question with zeros [@backlund1919]. Carlson saved the first power of $T$ in 1921 [@carlson1921], and Hoheisel applied such a bound to primes in 1930 [@hoheisel1930]. Turing published his test for missing zeros in 1953 [@turing1953]. For half a century the exponent $\frac{12}{5}$ of Huxley [@huxley1972] was the best one for primes in short intervals. Guth and Maynard improved it in a paper of 2026 [@guthmaynard2026].

## Where it goes

This is the last chapter of the volume. The planned volume T9 (Sieve Methods) uses means over moduli where one would like to have the generalized hypothesis. The planned volume T18 (The Riemann Zeta Function) continues with the zeros on the line, moments and large values (@sec:anrh-t18-link).

## Other books

[@titchmarsh1986] is the standard book. Chapters 9, 10, 13 and 14 belong to the topics here. [@edwards1974, Chapters 6 to 9] explains the computations and the size of $S(T)$. [@iwanieckowalski2004, Chapter 10] proves sharper density theorems, and Chapter 24 treats zeros on the line. [@montgomery1971] has large values of Dirichlet polynomials.

Mathlib [@mathlib2026] has the statement `RiemannHypothesis`, but no proof of it or against it. The set of all zeros is `riemannZetaZeros`. The function `hardyZ` is $Z(t)$, with the theorem `hardyZ_eq_zero_iff`. We did not find Hardy's theorem, Littlewood's lemma or a density estimate there. A Lean module for this chapter would be `Math3/T3/Ch12RiemannHypothesis.lean`. New in it would be @thm:anrh-mobius, @thm:anrh-hardy and @lem:anrh-littlewood.
