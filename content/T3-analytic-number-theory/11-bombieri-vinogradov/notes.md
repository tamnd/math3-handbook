---
title: Notes
---

## History

The question whether the hypothesis holds on average is older than the theorem. A. Rényi used a mean over moduli in 1948 to write even numbers as a prime plus a number with few prime factors [@renyi1948]. M. B. Barban went much further with the density of zeros [@barban1966]. In 1965 E. Bombieri proved the theorem of this chapter with his large sieve [@bombieri1965]. In the same year A. I. Vinogradov published it for moduli up to $x^{1/2 - \varepsilon}$, on Barban's way [@vinogradov1965]. P. X. Gallagher gave a shorter proof in 1968 that needs no zeros [@gallagher1968]. R. C. Vaughan replaced the use of $\frac{L'}{L}$ by his identity [@vaughan1980], and this is the proof of the text.

H. Davenport and H. Halberstam proved the mean square theorem in 1966 [@davenporthalberstam1966], and the first author of such a result was Barban [@barban1966]. E. C. Titchmarsh found the constant for $\sum \tau(p - 1)$ under the generalized hypothesis in 1930 [@titchmarsh1930]. Yu. V. Linnik proved the formula without a hypothesis by his dispersion method [@linnik1963]. P. D. T. A. Elliott and H. Halberstam stated their conjecture in a paper that was published in 1970 [@elliotthalberstam1970].

## Where it goes

Chapter 12 collects what is known about the Riemann hypothesis. There the zeros are counted on average, as the errors are here. The planned volume T9 (Sieve Methods) uses the theorem in place of the hypothesis.

## Other books

[@davenport2000, Chapter 28] proves the theorem in this way, and Chapter 29 has the mean square. [@iwanieckowalski2004, Chapter 17] treats sequences more general than the primes. [@bombieri1987] is a full account by the discoverer, with the sieve and the applications.

Mathlib [@mathlib2026] has the primitive character behind a character as `DirichletCharacter.primitiveCharacter`, and the change of the modulus for the function $L(s, \chi)$ as `DirichletCharacter.LFunction_changeLevel`. The last one is the model for @lem:anbv-reduction. We did not find a mean value over moduli there. A Lean module for this chapter would be `Math3/T3/Ch11BombieriVinogradov.lean`. New in it would be @lem:anbv-reduction and @thm:anbv-bombieri-vinogradov.
