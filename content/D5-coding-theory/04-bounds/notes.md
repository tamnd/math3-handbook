---
title: Notes
---

## History

R. C. Singleton studied the codes with the largest possible distance in 1964 [@singleton1964], and the bound has his name. It is older: Y. Komamiya had it in 1953 and D. D. Joshi in 1958. E. N. Gilbert's paper of 1952 [@gilbert1952] has two bounds for binary codes in one theorem. The upper one he credits to R. W. Hamming. The lower one he proves by picking words one after the other. R. R. Varshamov's paper on linear codes appeared in 1957 [@varshamov1957]. M. Plotkin's bound was in a report of the University of Pennsylvania in 1951, and he published it in 1960 [@plotkin1960].

P. Elias found the bound of @prop:cbd-elias about 1960 and did not publish it, and L. A. Bassalygo published it in 1965. R. J. McEliece, E. R. Rodemich, H. Rumsey and L. R. Welch proved @eq:cbd-mrrw in 1977, together with a second bound that is better for $\delta < 0.273$ [@mceliece1977]. For almost fifty years these were the best upper bounds known for long binary codes. In August 2026 they were improved by a small amount, for every $\delta$ between 0 and $1/2$ [@barg2026].

B. Segre asked in 1955 how long an MDS code can be, in the language of arcs in projective spaces. S. Ball proved the conjecture for prime fields in 2012 [@ball2012]. Preprints of 2026 announce proofs for all even $q$ and for all powers of primes $p \ge 5$. We have not checked them.

J. Justesen's codes are from 1972 [@justesen1972], and the codes of Tsfasman, Vlăduţ and Zink from 1982 [@tsfasman1982]. T. Jiang and A. Vardy improved the Gilbert-Varshamov bound for binary codes by a factor proportional to $\log_2 V_2(n, d - 1)$, for $d \le 0.499 n$ [@jiang2004]. This does not change the curve $1 - h(\delta)$.

## Where it goes

Chapter 7 constructs Reed-Solomon codes, which are MDS, and Section 7.6 constructs Justesen's codes. Chapter 9 finds codes with equality in the Plotkin bound. Chapter 10 has the linear programming bound, and Chapter 13 proves the Elias-Bassalygo bound.

## Other books

[@macwilliams1977, Chapter 17] is about bounds, and an appendix has tables of the best codes known. [@roth2006, Chapter 4] treats the bounds of Singleton, Hamming and Gilbert-Varshamov together with Shannon's theorem. [@vanlint1999, Chapter 5] starts with the Gilbert bound and then treats the upper bounds. [@huffmanpless2003, Chapter 2] is a long chapter on bounds, with the asymptotic ones at the end.
