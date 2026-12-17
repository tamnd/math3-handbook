---
title: Notes
---

## History

Sparse elimination began with applications, not with theory. H. M. Markowitz chose the pivots of sparse LU in linear programming in 1957 [@markowitz1957]. S. Parter described the elimination on the graph of a matrix in 1961 [@parter1961]. W. F. Tinney and J. W. Walker used the minimum degree order for power networks in 1967 [@tinneywalker1967]. E. Cuthill and J. McKee gave their order for band matrices in 1969 [@cuthill1969], and A. George observed in his thesis of 1971 that the reverse order often gives a much smaller envelope [@georgeliu1981].

The theory came in the 1970s. A. George introduced nested dissection for the grid in 1973 [@george1973], and A. J. Hoffman, M. S. Martin and D. J. Rose showed in the same year that no order can do better than $k^{3}$ flops [@hoffmanmartinrose1973]. D. J. Rose, R. E. Tarjan and G. S. Lueker proved the fill path theorem and studied the graphs that admit an order without fill [@rose1976]. R. J. Lipton and R. E. Tarjan proved the planar separator theorem in 1979 [@lipton1979], which carried nested dissection to all planar graphs. M. Yannakakis showed in 1981 that finding an order with the least fill is NP-complete [@yannakakis1981].

The elimination tree appeared in the work of R. Schreiber in 1982 [@schreiber1982], and J. W. H. Liu made it the central structure of sparse factorization; his survey of 1990 gives its history and its uses [@liu1990]. I. S. Duff and J. K. Reid introduced the multifrontal method in 1983 [@duffreid1983]. P. R. Amestoy, T. A. Davis and I. S. Duff gave the approximate minimum degree order in 1996 [@amestoy1996], which many sparse solvers use as their default order.

## Where it goes

Chapter 9 turns to classical iterative methods, which need only the product with $A$ of @sec:spm-storage and no factor at all. For the 5-point matrix in three dimensions the factor of @exr:spm-prove-nd-grid grows like $n^{4/3}$, and iterative methods become the better choice. Chapters 10 to 12 build the Krylov methods, and Chapter 13 uses incomplete factorizations, which keep only part of the fill, as preconditioners. The elimination tree and the separators also return there, as the structure of parallel preconditioners and of domain decomposition. D1 gives the graph theory behind @sec:spm-link-d1.

## Other books

George and Liu [@georgeliu1981] is the classical text on orders for positive definite systems, with the envelope methods and nested dissection in full detail. Davis [@davis2006] gives the algorithms of this chapter as short C programs, with the elimination tree, the up-looking factorization and the orders. Golub and Van Loan [@golubvanloan2013] treat sparse and band systems among the other direct methods. Saad [@saad2003] covers the storage formats and the graph view from the side of iterative methods.
