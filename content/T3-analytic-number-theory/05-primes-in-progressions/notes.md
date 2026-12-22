---
title: Notes
---

## History

Legendre used the theorem in his work on reciprocity and tried to prove it, but his argument rests on an observation without a proof. Dirichlet found the proof in 1837 [@dirichlet1837]. He introduced the characters and the functions $L(s, \chi)$ for it, with real $s > 1$. For composite moduli his proof of $L(1, \chi) \ne 0$ uses the number of classes of quadratic forms. Ch.-J. de la Vallée Poussin proved in 1896 that the classes have equal shares [@vallee1896]. The second proof in Section 5.4 uses a theorem of E. Landau from 1905 [@landau1905]. A. Selberg gave an elementary proof of the prime number theorem for arithmetic progressions in 1950 [@selberg1950].

Chebyshev noticed the bias in the race modulo 4 in 1853. J. E. Littlewood proved in 1914 that both classes lead infinitely often [@littlewood1914; @granvillemartin2006]. M. Rubinstein and P. Sarnak explained the bias in 1994, under two hypotheses [@rubinsteinsarnak1994]. Yu. V. Linnik bounded the least prime of a class in 1944 [@linnik1944].

## Where it goes

Chapter 6 uses the lower bound of @thm:anpr-lower-bound to keep a real zero away from the point 1. Chapter 7 writes $\psi(x; q, a)$ with the zeros of the functions $L(s, \chi)$. Chapter 8 lets $q$ grow with $x$, and there the real characters of Section 5.4 are the hard case again. The volume A5 proves the theorem of Chebotarev, which contains Dirichlet's theorem.

## Other books

[@davenport2000, Chapters 1, 4, 6 and 7] begins with Dirichlet's own proof for a prime modulus. [@montgomeryvaughan2007, Section 4.3] proves the theorem with the sums over $\frac{\Lambda(n)}{n}$, as we do. [@serre1973, Chapter VI] is short and uses the product of all L-functions with Landau's lemma. [@granvillemartin2006] tells the story of the races with many tables.

Mathlib [@mathlib2026] has the theorem as `Nat.infinite_setOfPred_prime_and_eq_mod`, and the divergence of the sum of $\frac1p$ over a class as `not_summable_residueClass_prime_div`. The facts about L-functions are `DirichletCharacter.LFunction_apply_one_ne_zero` and `DirichletCharacter.LFunction_ne_zero_of_one_le_re`. The asymptotic formula is `Nat.isEquivalent_card_prime_modEq`. We found no lower bound for $L(1, \chi)$ there. A Lean module for this chapter would be `Math3/T3/Ch05Progressions.lean`.
