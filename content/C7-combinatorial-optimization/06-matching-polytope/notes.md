---
title: Notes
---

## History

Birkhoff published the theorem on doubly stochastic matrices in 1946 [@birkhoff1946]. Von Neumann came to it in a paper of 1953 on a game that is equivalent to the assignment problem [@vonneumann1953]. In 1965 Edmonds described the matchings of all graphs by linear inequalities, with his algorithm as the proof [@edmonds1965a]. Edmonds and Johnson treated $T$-joins and the postman in 1973 [@edmondsjohnson1973].

Pulleyblank and Edmonds found out in 1974 which inequalities are facets [@pulleyblankedmonds1974]. Cunningham and Marsh proved in 1978 that the dual program has whole optimal solutions [@cunninghammarsh1978]. Padberg and Rao found the smallest odd cut in 1982 [@padbergrao1982]. The general theorem on separation is from 1981 [@grotschellovaszschrijver1981].

Yannakakis connected extended formulations with nonnegative factorizations in 1991, and showed that no *symmetric* linear program of polynomial size describes the matchings or the tours [@yannakakis1991]. Fiorini and his coauthors removed the word "symmetric" for the tours [@fiorini2015], and Rothvoss for the matchings [@rothvoss2017]. The isolation lemma is from the paper of Mulmuley, Vazirani and Vazirani of 1987 [@mulmuley1987].

A semidefinite program asks for a symmetric matrix without negative eigenvalues, and it is more general than a linear program. Can the perfect matching polytope be the shadow of a small semidefinite program? A preprint of the company OpenAI of October 5, 2026 claims that this is impossible [@openai2026matchpsd]. It says that, for some $c' > 0$ and each large enough even $n$, each exact description of $\operatorname{PM}(K_n)$ of this kind has at least the size $2^{c'n}$. As of December 27, 2026, we found no refereed version, and nothing in this book uses the claim.

## Where it goes

In Chapter 7 all blossom inequalities come from the inequalities of the vertices by one round of rounding. Chapter 12 uses the perfect matching polytope and the $T$-join polyhedron to bound the length of a tour.

## Other books

[@schrijver2003] treats the bipartite case in Chapter 18, the matching polytopes in Chapter 25 and the algorithm in Chapter 26, edge covers in Chapter 27, and $T$-joins in Chapter 29. [@kortevygen2018] has the polytopes in Chapter 11 and the $T$-joins with the theorem of Padberg and Rao in Chapter 12. The book of Lovász and Plummer has matchings and linear programs in Chapter 7, determinants in Chapter 8, and algorithms in Chapter 9 [@lovaszplummer1986].

Mathlib has the theorem of Birkhoff as `doublyStochastic_eq_convexHull_permMatrix` and the corners as `extremePoints_doublyStochastic` [@mathlib2026]. It does not have the matching polytope of a general graph, as far as we found.
