---
title: Notes
---

## History

Robinson described the correspondence first, in 1938, in a paper on the representations of the symmetric and general linear groups [@vanleeuwen1996, Section 0.1]. He wanted to prove the rule of Littlewood and Richardson for products of Schur functions, but his proof was not complete. Schensted found the algorithm again in 1961, in a different form. His aim was to count the permutations with given lengths of their longest increasing and decreasing subsequences. Some years passed before people saw that the two algorithms are the same. Robinson stated the symmetry theorem of @sec:rskc-symmetry without proof, as van Leeuwen reports [@vanleeuwen1996, Section 3.2]. Schützenberger gave the first proof, for Schensted's algorithm, and Knuth gave another proof later. The first published proof by growth diagrams appears to be that of Fomin [@vanleeuwen1996, Section 3.2].

Knuth extended the correspondence from permutations to matrices with entries in $\mathbb{N}$ [@knuth1970]. He also described the classes of words that have the same insertion tableau [@vanleeuwen1996, Section 0.1]. Greene extended the theorem of Schensted on subsequences, and his theorem reads the whole shape of the tableaux off the word. Gessel found the determinant of @sec:rskc-gessel [@gessel1990, Section 7, Theorem 16]. For $k = 2$ it gives $u_2(n) = C_n$, and Gessel notes that MacMahon found this count. After the work on Ulam's problem that @sec:rskc-random describes, Odlyzko and Rains made Monte Carlo simulations from 1993 on. These indicated that the variance of $l_N$ grows like $N^{1/3}$ [@baikdeiftjohansson1999, Section 1]. Baik, Deift and Johansson proved in 1999 that $(l_N - 2\sqrt{N})/N^{1/6}$ converges in law to the distribution of Tracy and Widom.

## Where it goes

Chapter 7 proves that Knuth equivalent words have the same insertion tableau. So each Knuth class holds exactly one reading word of a tableau. Chapter 7 also builds a product of tableaux from row insertion, and a ring of tableaux in which Pieri's rules hold for the tableaux themselves. Chapter 8 shows that the $s_\lambda$ correspond to the irreducible characters of $S_n$. Then $f^\lambda$ is the degree of a character, and @eq:rskc-sum-squares says that the squares of these degrees add up to $n!$. Chapter 12 uses RSK in the bijection that proves the Littlewood-Richardson rule, the rule that Robinson wanted to prove.

The growth diagrams of @sec:rskc-symmetry use only a few properties of Young's lattice. Fomin and Stanley found, independently of each other, that a large part of the theory holds for other posets with these properties [@vanleeuwen1996, Section 0.2]. Stanley called these posets differential posets. Chapter 9 of A8 states the limit shape of the random diagram of @sec:rskc-random.

## Other books

The survey of van Leeuwen [@vanleeuwen1996] proves the symmetry theorem with chains of partitions, as @sec:rskc-symmetry does. It treats the algorithm of Schützenberger together with that of Robinson and Schensted, and it derives a Robinson-Schensted algorithm for the hyperoctahedral groups. Romik's book [@romik2015] treats longest increasing subsequences of random permutations, with the Plancherel measure, the limit shape and the theorem of Baik, Deift and Johansson.
