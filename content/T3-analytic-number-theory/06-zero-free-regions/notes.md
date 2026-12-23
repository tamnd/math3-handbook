---
title: Notes
---

## History

De la Vallée Poussin proved the prime number theorem in 1896 [@vallee1896]. In 1899 he gave the region of @thm:anzr-zeta and with it the error term of Chapter 7 [@vallee1899]. His proof uses the product over all zeros [@davenport2000, Chapter 13]. The way through a bound for $\zeta(s)$ in a disc is Landau's [@titchmarsh1986, Chapter 3].

Landau proved @thm:anzr-landau in 1918 with the product of $\zeta(s)$ and three L-functions [@landau1918b]. Page used the idea in 1935 for all moduli up to $Q$ [@page1935]. In the same year Siegel proved his theorem [@siegel1935], the subject of Chapter 8.

Littlewood gained the factor $\log\log t$ in 1922 [@ford2002b]. Korobov [@korobov1958] and Vinogradov [@vinogradov1958] found the region of the last row in Section 6.8 independently in 1958. The numbers @eq:anzr-kadiri and @eq:anzr-vinogradov-korobov are from Kadiri [@kadiri2005] and Ford [@ford2002b].

## Where it goes

Chapter 7 turns the classical region into the prime number theorem with an error term. Chapter 8 does the same for primes in progressions. Chapter 9 proves the bound that Littlewood's region needs, and Chapter 12 uses this region for primes in short intervals. The volume on the Riemann zeta function goes on from Section 6.8.

## Other books

Davenport has the regions with the product over the zeros [@davenport2000, Chapters 13 and 14]. Montgomery and Vaughan use the local formula, as we do, and give many exercises [@montgomeryvaughan2007, Chapters 6 and 11]. Titchmarsh has the general theorem and the method of Vinogradov [@titchmarsh1986, Chapters 3 and 6]. Iwaniec and Kowalski treat all L-functions together [@iwanieckowalski2004, Chapter 5].

Mathlib has @lem:anzr-borel-caratheodory as `Complex.borelCaratheodory_zero` and `Complex.borelCaratheodory` [@mathlib2026]. That there are no zeros with $\sigma \ge 1$ is `riemannZeta_ne_zero_of_one_le_re`, and `DirichletCharacter.LFunction_ne_zero_of_one_le_re` for characters. A Lean module for this chapter would be `Math3/T3/Ch06ZeroFree.lean`.
