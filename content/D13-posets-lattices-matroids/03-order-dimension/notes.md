---
title: Notes
---

## History

B. Dushnik and E. W. Miller defined the dimension of a poset in 1941 as the least number of linear extensions whose intersection is the order [@dushnikmiller1941]. W. T. Trotter [@trotter1975] reports that O. Ore defined it in an equivalent way, as the least $k$ such that the poset is isomorphic to a subposet of $\mathbb{R}^k$; this is @prop:odm-embedding. Trotter and J. I. Moore [@trottermoore1977] call the existence of a complementary order a well-known characterization of the posets of dimension at most $2$, with a reference to Dushnik and Miller. This complementary order is the conjugate of @thm:odm-two.

Trotter's paper of 1975 lists the bounds $\dim P \le 1 + \dim (P - x)$, $\dim P \le 2 + \dim (P \setminus C)$ for a chain $C$, $\dim P \le w(P)$ and $\dim P \le \lfloor n/2 \rfloor$. It attributes them to T. Hiraguchi (1955) and to K. P. Bogart [@bogart1973], and it gives the name "Hiraguchi's theorem" to the last one. The same paper proves $\dim P \le \lvert P \setminus A \rvert$ for an antichain $A$ with $\lvert P \setminus A \rvert \ge 2$, and deduces Hiraguchi's theorem from it and the width bound, as @sec:odm-hiraguchi does. A footnote says that Bogart suggested the complement of the largest antichain, and that R. Kimble found the result independently. The proof of @lem:odm-antichain in this chapter, with one list of the antichain and its reverse, is written for this book.

P. C. Fishburn proved @thm:odm-fishburn in 1970 [@fishburn1970]; the book of M. Keller and W. T. Trotter gives it as "Fishburn's theorem" [@kellertrotter2017, Theorem 6.29]. Trotter and Moore showed in 1977 that a poset whose Hasse diagram is a tree in the sense of graphs has dimension at most $3$ [@trottermoore1977]. M. Yannakakis proved in 1982 that the test $\dim P \le 3$ is NP-complete [@yannakakis1982], and W. Schnyder characterized planar graphs by the dimension of their incidence posets in 1989 [@schnyder1989]. D. Kelly and I. Rival state that a finite lattice is planar if and only if its dimension is at most $2$, and they credit this to K. A. Baker, P. C. Fishburn and F. S. Roberts [@kellyrival1975; @bakerfishburnroberts1972].

## Where it goes

Chapter 4 turns to lattices, and Chapter 5 uses the dimension and the width bound of this chapter. Outside this volume, the planned volume D20, Linear Extensions and Order Dimension, goes on from this chapter. It treats the dimension of planar posets and of posets of bounded treewidth, and local and Boolean dimension.

## Other books

Trotter's book [@trotter1992], with the subtitle "Dimension Theory", treats the subject of this chapter at length. The book of Keller and Trotter [@kellertrotter2017, Chapter 6] treats posets, Dilworth's theorem and interval orders at the level of this chapter, and it is free online.

Mathlib has linear extensions in the type `LinearExtension`, order embeddings in `OrderEmbedding` and the product order on functions in `Pi.partialOrder` [@mathlib2026]. It has no order dimension. @exr:odm-lean-intersection proves the first step: the intersection of two linear orders is a partial order.
