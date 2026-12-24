---
title: Notes
---

## History

E. F. Moore searched a maze by breadth-first search in 1959 [@moore1959], and E. W. Dijkstra published his algorithm in the same year [@dijkstra1959]. A. Schrijver traces the method of repeated relaxation to L. R. Ford in 1956, to R. Bellman in 1958 [@bellman1958] and to Moore [@schrijver2005]. A. B. Kahn sorted large networks of tasks by removing sources in 1962 [@kahn1962]. In the same year R. W. Floyd published his short procedure for all pairs [@floyd1962], and S. Warshall proved the theorem on Boolean matrices behind the transitive closure [@warshall1962]. R. E. Tarjan made depth-first search a general tool in 1972 [@tarjan1972], with linear algorithms for strong and biconnected components. Cormen and coauthors credit the two-pass algorithm to S. R. Kosaraju, who did not publish it, and to M. Sharir [@cormen2022; @sharir1981]. D. B. Johnson gave the reweighting for sparse graphs in 1977 [@johnson1977]. B. Aspvall, M. F. Plass and R. E. Tarjan solved 2-satisfiability by strong components in 1979 [@aspvall1979]. R. M. Karp found the giant strong component of a random directed graph in 1990 [@karp1990].

## Where it goes

Chapter 8 reads Bellman-Ford and Floyd-Warshall as dynamic programs, and the paths in an acyclic graph are its first example. Chapter 9 finds augmenting paths in residual networks by breadth-first search on directed graphs. Chapter 11 asks whether a graph has a path through all its vertices, the question that longest paths lead to. Chapter 12 shows that 3-SAT is NP-complete, while 2-SAT has the linear algorithm of this chapter. D3 treats directed graphs, tournaments and their orders in depth.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapters 20, 22 and 23] treat depth-first search, strong components, single-source and all-pairs shortest paths and difference constraints at about the same level. D. E. Knuth [@knuth1968, Section 2.2.3] gives topological sorting with linked lists, by counting the predecessors of each item.
