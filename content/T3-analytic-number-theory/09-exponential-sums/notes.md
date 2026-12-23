---
title: Notes
---

## History

H. Weyl proved in 1916 his criterion and his inequality for polynomials [@weyl1916], and in 1921 he used the method for $\zeta(s)$ [@weyl1921]. J. E. Littlewood announced his region without zeros in 1922 [@littlewood1922]. J. G. van der Corput found his two processes in the same years [@vandercorput1921; @vandercorput1922]. R. Kusmin proved the inequality for a slow phase [@kusmin1927], and E. Landau gave it the best form [@landau1928]. The exponent $\frac13$ is older: G. Voronoi proved it for divisors in 1903 [@voronoi1903], and W. Sierpiński for the circle in 1906 [@sierpinski1906].

I. M. Vinogradov bounded the sum over primes in 1937 [@vinogradov1937]. R. C. Vaughan found the short proof forty years later [@vaughan1977]. H. D. Kloosterman introduced his sums for a problem on quadratic forms in four variables [@kloosterman1927], and A. Weil proved the best bound with algebraic geometry [@weil1948].

## Where it goes

Chapter 10 averages over many $\alpha$. Chapter 11 puts Vaughan's identity and the large sieve together. Chapter 12 discusses what is known near the middle line. T19 begins with Sections 9.3, 9.6 and 9.7.

## Other books

[@titchmarsh1986, Chapters 4 to 6] has the derivative tests and their use for $\zeta(s)$. [@davenport2000, Chapters 24 and 25] and [@vaughan1980] are the models for sums over primes. [@iwanieckowalski2004, Chapters 8, 11 and 13] goes much further.

We found neither Vaughan's identity nor van der Corput's inequality in Mathlib [@mathlib2026]. A Lean module for this chapter would be `Math3/T3/Ch09ExponentialSums.lean`. It could begin with @lem:anex-geometric, @lem:anex-van-der-corput and @thm:anex-vaughan.
