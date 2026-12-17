---
title: Notes
---

## History

Sparse elimination began with applications. H. M. Markowitz chose the pivots of sparse LU in linear programming in 1957 [@markowitz1957]. S. Parter described elimination on the graph of a matrix in 1961 [@parter1961]. W. F. Tinney and J. W. Walker used minimum degree for power networks in 1967 [@tinneywalker1967]. E. Cuthill and J. McKee gave their order in 1969 [@cuthill1969], and A. George observed that the reverse order often gives a smaller envelope [@georgeliu1981].

The theory came in the 1970s. A. George introduced nested dissection in 1973 [@george1973], and A. J. Hoffman, M. S. Martin and D. J. Rose showed in the same year that no order of the grid needs fewer than of the order of $k^{3}$ flops [@hoffmanmartinrose1973]. D. J. Rose, R. E. Tarjan and G. S. Lueker proved the fill path theorem [@rose1976]. R. J. Lipton and R. E. Tarjan proved the planar separator theorem in 1979 [@lipton1979]. M. Yannakakis showed in 1981 that the order with the least fill is NP-complete to find [@yannakakis1981].

The elimination tree appeared in the work of R. Schreiber in 1982 [@schreiber1982], and J. W. H. Liu surveyed its uses in 1990 [@liu1990]. I. S. Duff and J. K. Reid introduced the multifrontal method in 1983 [@duffreid1983]. P. R. Amestoy, T. A. Davis and I. S. Duff gave approximate minimum degree in 1996 [@amestoy1996].

## Where it goes

Chapter 9 turns to classical iterative methods, which need only the product with $A$ and no factor. In three dimensions the factor grows like $n^{4/3}$ (@exr:spm-prove-nd-grid), and iterative methods become the better choice. Chapters 10 to 12 build the Krylov methods, and Chapter 13 uses incomplete factorizations as preconditioners. The tree and the separators return there in parallel preconditioners and domain decomposition.

## Other books

George and Liu [@georgeliu1981] is the classical text on orders for positive definite systems. Davis [@davis2006] gives the algorithms of this chapter as short C programs. Golub and Van Loan [@golubvanloan2013] treat sparse and band systems among the direct methods. Saad [@saad2003] covers the storage formats and the graph view from the side of iterative methods.
