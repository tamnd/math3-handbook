---
title: Notes
---

## History

Ford and Fulkerson proved the theorem on the largest flow and the smallest cut in 1956 [@ford1956]. They treated flows with their uses and with costs in their book of 1962 [@ford1962]. Gomory and Hu found the tree of cuts in 1961 [@gomoryhu1961], and Hu treated two goods in 1963 [@hu1963]. Edmonds and Karp gave polynomial bounds for paths of augmentation in 1972 [@edmonds1972]. The method of push and relabel is due to Goldberg and Tarjan [@goldberg1988], and so is the choice of cycles with the smallest mean [@goldbergtarjan1989]. The contraction at random comes from Karger [@karger1993]. The order of largest adjacency is used by Stoer and Wagner [@stoerwagner1997].

## Where it goes

The assignment problem returns in Chapter 5 and is solved there with matchings. Chapter 6 needs smallest cuts with an odd number of vertices on a side, and finds them in a Gomory-Hu tree. The inequalities of @lem:fcut-cut-submodular are the model of submodular functions in Chapter 9. In Chapter 12 a program finds the missing inequalities of the travelling salesman problem by a global minimum cut.

What about a cut that is small compared with the size of its parts? Such *sparsest cuts*, and graphs that have none, the expanders, are a subject of the volumes on pseudorandomness and on spectral graph theory.

## Other books

[@schrijver2003, Chapters 10 to 12 and 15] treats flows, costs, and the smallest cuts for all pairs, with long historical notes. [@kortevygen2018, Chapters 8 and 9] is shorter. [@ahuja1993] has many models from practice.

Mathlib has graphs and digraphs [@mathlib2026]. We did not find flows, cuts with capacities or the theorems of this chapter there.
