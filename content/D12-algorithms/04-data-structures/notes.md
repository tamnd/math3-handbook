---
title: Notes
---

## History

W. W. Peterson studied open addressing with linear probing in 1957 [@peterson1957]. G. M. Adelson-Velsky and E. M. Landis published the first balanced search tree in 1962 [@adelson1962]. J. W. J. Williams gave the binary heap in 1964 [@williams1964]. R. Bayer and E. McCreight introduced B-trees in 1972 [@bayer1972]. J. Vuillemin described binomial heaps in 1978 [@vuillemin1978], and in the same year L. J. Guibas and R. Sedgewick described balanced trees by red and black links [@guibas1978]. J. L. Carter and M. N. Wegman introduced universal hashing in 1979 [@carter1979]. D. D. Sleator and R. E. Tarjan gave the splay tree in 1985 [@sleator1985], and M. L. Fredman and R. E. Tarjan gave the Fibonacci heap in 1987 [@fredman1987]. R. Seidel and C. R. Aragon analysed treaps in 1996 [@seidel1996].

## Where it goes

Chapter 5 builds the union-find structure, a dictionary of disjoint sets with an amortized bound. Chapter 6 runs Dijkstra's algorithm with the heaps of this chapter, and Prim's algorithm uses them in the same way. Chapter 8 builds search trees that are optimal for given frequencies of the keys. P1, Chapter 4, treats the expectations and the birthday problem behind hashing.

## Other books

D. E. Knuth [@knuth1998, Sections 6.2 and 6.4] treats search trees, balanced trees, B-trees and hashing in the greatest detail, with the exact analysis of linear probing. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapters 10 to 13 and 18] treat the structures of this chapter at about the same level.
