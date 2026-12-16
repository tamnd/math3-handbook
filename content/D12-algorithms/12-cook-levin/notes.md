---
title: Notes
---

## History

S. A. Cook proved in 1971 that every problem accepted by a nondeterministic machine in polynomial time reduces to the tautologies in disjunctive normal form, the complement of satisfiability [@cook1971]. He also proved that the subgraph problem is as hard. L. A. Levin found the same theorem for search problems independently, and listed several universal problems, among them the cover of a set [@levin1973]. In 1972 R. M. Karp showed 21 problems NP-complete by a tree of reductions from satisfiability [@karp1972]. His tree holds clique, vertex cover, the chromatic number, the Hamiltonian cycle, knapsack and partition.

L. Stockmeyer proved in 1973 that three colours are hard even for planar graphs [@stockmeyer1973]. M. R. Garey, D. S. Johnson and L. Stockmeyer simplified many such reductions in 1976 [@garey1976], and Garey and Johnson collected the known NP-complete problems in their book of 1979 [@garey1979]. C. A. Tovey bounded the occurrences of each variable in 1984 [@tovey1984]. B. Aspvall, M. F. Plass and R. E. Tarjan put 2-SAT in linear time in 1979 [@aspvall1979].

The method of Davis and Putnam [@davis1960] and its backtracking form by Davis, Logemann and Loveland [@davis1962] are the base of modern solvers. S. Kirkpatrick and B. Selman studied the threshold of random formulas in 1994 [@kirkpatrick1994]. U. Schöning gave his random walk for 3-SAT in 1999 [@schoning1999], and G. J. Woeginger surveyed exact algorithms for NP-hard problems in 2003 [@woeginger2003].

## Where it goes

D14 Computational Complexity treats space, the polynomial hierarchy and circuits, and proves more problems complete for their classes. F2 Mathematical Logic studies propositional formulas and the solvers based on DPLL. D15 Randomized Algorithms analyses random walks such as that of Schöning. C7 Combinatorial Optimization gives approximation algorithms for NP-hard problems, and D25 Probabilistically Checkable Proofs shows that some of them cannot be approximated well.

## Other books

J. Kleinberg and É. Tardos [@kleinberg2006, Chapter 8] reduce 3-SAT to independent set, to the directed Hamiltonian cycle, to 3-colouring and to subset sum with gadgets close to those of this chapter, and sort NP-complete problems into families. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 34] prove the hardness of circuit satisfiability first, and reduce from it to satisfiability, 3-SAT, clique, vertex cover, the Hamiltonian cycle, the travelling salesman problem and subset sum.
