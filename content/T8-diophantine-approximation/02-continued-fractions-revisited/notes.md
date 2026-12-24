---
title: Notes
---

## History

Euler gave the partial quotients of $e$ [@euler1744]. The integrals of @sec:dcfr-e go back to Hermite, and our proof follows Cohn [@cohn2006]. Padé arranged the approximants of a power series in a table [@pade1892]. The theorem on common tails is from Serret's textbook of higher algebra [@panti2018].

Markov found the numbers of @thm:dcfr-markov with quadratic forms [@markov1879; @markov1880]. Hurwitz proved the bound $\sqrt5$ for fractions [@hurwitz1891]. Steinhaus conjectured the theorem on three distances, and Sós, Surányi and Świerczkowski proved it in 1958 [@sos1958; @suranyi1958; @swierczkowski1958].

Zaremba met his conjecture in the computation of integrals [@zaremba1972]. Hall's paper is older [@hall1947]. After the theorem for almost all $q$ [@bourgainkontorovich2014], a preprint of 2026 claims an absolute bound for all prime $q$ [@shkredov2026]. It is not refereed.

## Where it goes

Chapter 3 starts from the exponent of $e$ and proves that $e$ is transcendental. Chapter 10 uses the Padé approximants of $(1 - z)^{1/3}$. Chapter 11 asks how large the set of the numbers with a given exponent is. For almost all numbers N16 has the partial quotients in its Chapter 6.

In Mathlib [@mathlib2026] the convergents are `Real.convergent`. Legendre's criterion is `Real.exists_rat_eq_convergent`, and the theorem of Hurwitz is `Real.infinite_rat_abs_sub_lt_one_div_sqrt_five_mul_den_sq_of_irrational`. The predicate `LiouvilleWith` describes approximation with a given power.

## Other books

[@cassels1957] is a short classic with a proof of Markov's theorem. [@bugeaud2004, Chapter 1] treats exponents and the theorem of Khinchin. [@aigner2013] tells the story of the Markov numbers, with proofs.
