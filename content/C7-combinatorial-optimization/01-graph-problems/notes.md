---
title: Notes
---

## History

Questions with finitely many candidates are old. The history of Schrijver [@schrijver2005] quotes a manual of 1832 for travelling salesmen, which describes good tours through Germany and Switzerland. It also quotes an address of the psychologist Robert L. Thorndike of 1949 on the choice of men for jobs. A mathematician had told him that the number of permutations is finite, so that one has only to try them all and choose the best. Thorndike counted more than three and a half million permutations for ten men and ten jobs.

Jack Edmonds asked for more than a finite number of steps. In his paper on matchings of 1965 [@edmonds1965] he claims "the existence of a *good* algorithm for finding a maximum cardinality matching in a graph". He explains that the difference between algebraic and exponential order can matter more in practice than the difference between finite and not finite. Alan Cobham described the class of the functions with polynomial algorithms in a paper of the same year [@cobham1965]. In a second paper of 1965 [@edmonds1965b] Edmonds asks for a good characterization. He pictures a supervisor who wants to verify a result with little work, and he remarks that a good characterization does not necessarily give a good algorithm. His example is the partition of a matroid, a subject of Chapter 8.

The lemma of Farkas is from 1902 [@farkas1902]. Bareiss published his elimination with integers in 1968 [@bareiss1968]. The table over the subsets of the towns is due to Bellman [@bellman1962] and to Held and Karp [@held1962]. Karp put the largest cut and the knapsack problem on his list of 1972 [@karp1972]. Ibarra and Kim gave fast approximation algorithms for the knapsack problem in 1975 [@ibarrakim1975].

## Where it goes

Chapter 2 writes the feasible sets as vectors and uses @prop:gopt-lp-certificate for linear programs. The route and the network come back in Chapter 3, and the pairs in Chapters 5 and 6. The tour is the subject of Chapter 12. The split comes back in Chapter 11, where a relaxation with matrices gives a good ratio. Chapter 10 uses relaxations for covers with costs. The proof that some ratios are out of reach belongs to D14.

## Other books

[@kortevygen2018, Chapter 1] starts with complete search and running times. [@grotschellovaszschrijver1988, Chapter 1] gives the sizes of numbers and the meaning of "strongly polynomial" with more care. [@schrijver2003, Chapters 1 to 5] collects the facts about graphs, complexity and polyhedra that the subject uses.

Mathlib has matchings as `SimpleGraph.Subgraph.IsMatching` and the size of a smallest vertex cover as `SimpleGraph.vertexCoverNum` [@mathlib2026].
