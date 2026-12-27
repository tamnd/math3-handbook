---
title: Notes
---

## History

The Hungarian method has its name from two papers of 1931. Kőnig showed that a largest matching of a bipartite graph is as large as a smallest vertex cover [@konig1931], and Egerváry extended this to weights [@egervary1931]. Kuhn made an algorithm from their ideas in 1955 and named it after them [@kuhn1955]. Munkres gave methods for the assignment and the transportation problem in 1957 [@munkres1957]. Much later it turned out that Jacobi had solved the same problem in the nineteenth century, for a question about differential equations. His paper came out in 1865, after his death [@jacobi1865]. Ollivier explains his method and compares it with the Hungarian one [@ollivier2022].

Edmonds published the blossom algorithm in 1965 [@edmonds1965]. In the same year he added the weights and described all matchings by linear inequalities [@edmonds1965a]. For the postman, Kwan asked the question and gave a test: a set of doubled edges is best if on each cycle it has at most half of the length [@kwan1962]. This is the test of @exr:wmat-negative-join. Edmonds and Johnson solved the problem with matchings in a paper of 1973 [@edmondsjohnson1973]. Hadlock used the matchings for cuts of planar graphs in 1975 [@hadlock1975]. Jünger and Pulleyblank described geometric dual solutions for matchings, trees and tours in 1993 [@jungerpulleyblank1993].

The search for faster algorithms goes on. The bounds in @sec:wmat-computing are from refereed papers. A report of the company OpenAI of September 2026 claims a randomized algorithm that finds a largest matching of a simple graph in $(n + m)^{1 + o(1)}$ steps, with a probability of at least $\frac23$ [@openai2026matchtime]. As of December 27, 2026, we found no refereed version, and nothing in this book uses it.

## Where it goes

Chapter 6 turns @thm:wmat-edmonds-weighted around and reads from it the polytope of the perfect matchings, and it finds the same kind of result for $T$-joins. In Chapter 10 circles and moats grow for problems where no fast exact algorithm is known, and the dual solution shows how far the answer is from the best one. In Chapter 12 a cheapest perfect matching on the odd vertices of a tree helps to find a short tour through all cities.

## Other books

[@schrijver2003, Chapter 17] treats the assignment problem, its Chapter 26 the algorithm of Edmonds with weights, and its Chapter 29 $T$-joins and the postman. [@kortevygen2018, Chapter 11] has a version of the weighted algorithm with $O(n^3)$ steps, and [@kortevygen2018, Chapter 12] has $T$-joins. [@cookcunningham1998, Chapter 5] is about matchings too.

Mathlib has perfect matchings as `SimpleGraph.Subgraph.IsPerfectMatching`, and Tutte's theorem as `SimpleGraph.tutte` [@mathlib2026]. We did not find matchings with costs there.
