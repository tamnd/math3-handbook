---
title: Notes
---

## History

The triangle of binomial coefficients is much older than B. Pascal. In India, commentaries on Pingala's rules of verse, among them that of Halayudha in the tenth century, built it to count the long and short syllables of a metre. In Persia, al-Karaji and later Omar Khayyam knew it around 1000 to 1100, and in China Jia Xian used it in the eleventh century to take roots. Yang Hui printed it in 1261, and Zhu Shijie in 1303. In Europe it appears in print from 1527. Pascal's *Treatise on the arithmetical triangle*, written in 1654 and printed in 1665, proved its properties carefully and used it for problems of chance, and the triangle took his name. [@knuth2011, Section 7.2.1.7] tells this history in detail.

The identity @thm:vandermonde carries the name of A.-T. Vandermonde, who published it in 1772, but Zhu Shijie stated it in 1303. The name "hockey stick" is recent and comes from the shape of @fig:pascal-identities.

J. Bertrand posed the ballot problem in 1887 and solved it by a recurrence. In the same year D. Andre gave a direct proof by counting the bad orders of votes. The proof by reflection of Section 5 is often called Andre's reflection method, but [@renault2008] shows that Andre's own argument used a permutation of the votes, not a reflection of paths. W. Feller made the reflection principle a standard tool of probability [@feller1968, Chapter III], where it serves for random walks.

E. Lucas proved the theorem of Section 6 in a long memoir of 1878 [@lucas1878]. E. Kummer had found in 1852 a related rule: the largest power of $p$ that divides $\binom{n}{k}$ is $p^c$, where $c$ is the number of carries when $k$ and $n - k$ are added in base $p$. The pattern of @fig:sierpinski-pascal is the Sierpinski triangle, named after W. Sierpinski, who studied it in 1915 as a curve with strange properties.

The bounds of @prop:central-binomial-bounds and the primes that divide $\binom{2n}{n}$ go back to P. Chebyshev, who proved in 1852 that there is always a prime between $n$ and $2n$. In 1932 P. Erdos found a short proof that uses only the central binomial coefficient and the bound of @exr:bin-primes-product. [@aigner2018, Chapter 2] gives this proof.

## Where it goes

Chapter 5 uses the alternating sums of Section 3 for inclusion and exclusion. Chapter 7 treats the coefficients of $(1 + x)^n$ as a first case of generating functions; it also counts the Catalan numbers of Section 5 in many other ways. Chapter 8 writes powers as sums of binomial coefficients with Stirling numbers, as Section 2 did for $j^2$. Chapter 16 compares the growth of factorials and powers, with estimates like those of Section 4. P1 Probability turns the rows of @fig:binomial-rows into the binomial distribution and proves the de Moivre-Laplace theorem. The reflection principle is a basic tool for random walks in P1, and Lucas's theorem returns in number theory and in the study of finite fields.

## Other books

[@graham1994, Chapter 5] is the standard reference for binomial identities, with many more of them and a method to find them. [@lovasz2003, Chapter 3] covers Pascal's triangle and lattice paths at the pace of this chapter. [@stanley2012, Chapter 1] places the coefficients in enumerative combinatorics. [@feller1968, Chapter III] treats lattice paths, reflection and ballots as a part of probability.
