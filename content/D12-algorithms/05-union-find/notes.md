---
title: Notes
---

## History

B. A. Galler and M. J. Fischer kept the classes of an equivalence relation as trees in 1964, for the names that a compiler must treat as one variable [@galler1964]. J. E. Hopcroft and J. D. Ullman proved the bound $O(m \log^{*} n)$ in 1973 [@hopcroft1973b]. R. E. Tarjan proved the bound with $\alpha$ in 1975 [@tarjan1975], and in 1979 he showed that a wide class of pointer algorithms cannot do better [@tarjan1979]. Tarjan and J. van Leeuwen analysed path halving, path splitting and many other variants in 1984 [@tarjan1984]. M. L. Fredman and M. E. Saks proved the lower bound in the cell probe model in 1989 [@fredman1989]. R. Seidel and M. Sharir gave the top-down analysis in 2005 [@seidel2005].

W. Ackermann published his function in 1928, in a paper on Hilbert's construction of the real numbers [@ackermann1928]. J. B. Kruskal published his algorithm for minimum spanning trees in 1956 [@kruskal1956]. A. V. Aho, J. E. Hopcroft and J. D. Ullman studied least common ancestors in 1976 [@aho1976]. S. R. Broadbent and J. M. Hammersley introduced percolation in 1957 [@broadbent1957], and M. E. J. Newman and R. M. Ziff computed its threshold with union-find in 2000 [@newman2000].

## Where it goes

Chapters 6, 7 and 9 import the package `unionfind`. Chapter 7 uses it for Kruskal's algorithm and for Borůvka's algorithm. F5 treats primitive recursion and proves that Ackermann's function is computable but not primitive recursive.

## Other books

T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 19] treat disjoint-set forests, and their proof of the bound with $\alpha(n)$ is the one of @sec:dsu-alpha. D. E. Knuth [@knuth1997, Section 2.3.3] treats the algorithm of Galler and Fischer for equivalence relations.
