---
title: Notes
---

## History

H. Whitney introduced matroids in 1935, in a paper with the title "On the abstract properties of linear dependence" [@whitney1935]. He took the columns of a matrix and the edges of a graph as his examples, as @sec:mtd-opening does, and he gave the laws of independent sets, bases, rank and circuits. J. Oxley's short survey tells this story and more [@oxley2014].

R. Rado proved in 1942 the theorem of @exr:mtd-rado on independent transversals [@rado1942]. In 1957 he proved that the greedy choice gives a base of largest weight in a matroid [@rado1957]. J. B. Kruskal had published his algorithm for spanning trees in 1956 [@kruskal1956], without matroids. J. Edmonds and D. R. Fulkerson proved in 1965 that the partial transversals of a family form a matroid (@thm:mtd-transversal). They also proved that in any graph the sets of vertices that a matching can cover form a matroid (@exr:mtd-matching-matroid) [@edmondsfulkerson1965]. D. Gale proved the element-by-element statement of @exr:mtd-greedy-bottleneck in 1968 [@gale1968]. In 1971 Edmonds proved that the greedy algorithm works for each weight only on matroids, and made matroids a tool of combinatorial optimization [@edmonds1971].

D. Mayhew and G. F. Royle listed all matroids on at most nine elements in 2008 [@mayhewroyle2008]; the numbers at the end of @sec:mtd-small are theirs.

## Where it goes

Chapter 9 studies the flats of a matroid as a lattice. The lattices of flats are exactly the geometric lattices, and the flats of $M(K_n)$ are the partitions of an $n$-set; Chapter 9 also counts the flats by rank. Chapter 10 builds the dual of a matroid and its minors, and it proves that the Fano matroid is representable only over fields of characteristic 2. It also proves Ingleton's inequality, a second proof that no vectors give the Vámos matroid.

Outside this volume, D12, Section 7.5, gives the laws of matroids with the graphic and the uniform matroids, and the theorem of Rado and Edmonds on the greedy algorithm. C7, Chapter 8, uses matroids for optimization: the intersection and the union of two matroids, and the matroid polytope.

## Other books

[@oxley2011, Chapter 1] gives the laws of independent sets, bases, rank and circuits with all the proofs, and [@oxley2011, Section 1.8] the greedy algorithm. [@kortevygen2018, Chapter 13] treats matroids from the side of optimization, with the greedy algorithm and transversal matroids. The survey of Oxley [@oxley2014] is a short introduction with many pictures.

Mathlib has the structure `Matroid`, with bases, circuits, closure, flats and rank [@mathlib2026]. The constructor `IndepMatroid.ofFinset`, which @exr:mtd-lean-uniform uses, builds a matroid from its finite independent sets. At the commit that this volume uses, Mathlib has no greedy theorem and no transversal matroids.
