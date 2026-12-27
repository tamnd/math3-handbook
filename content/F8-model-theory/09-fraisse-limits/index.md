---
title: Fraïssé limits and the random graph
---

Take the natural numbers $0, 1, 2, \dots$ as vertices. For each pair of them, throw a coin, and draw an edge if it shows heads. A friend does the same with her own coin. @fig:frai-opening shows the first ten vertices of two such graphs.

::: figure fig:frai-opening {fig=f8-frai-opening width=0.9}
The first ten vertices of two graphs made with coins. In each graph the two filled vertices form the set $U$, and the two vertices with a ring form the set $V$. The square vertex is joined to both vertices of $U$ and to none of $V$. The picture leaves out the infinitely many other vertices and their edges.
:::

The two pictures are different, and they stay different on each finite part. But the two infinite graphs are isomorphic, for all practical purposes with certainty. The reason is one property. For two disjoint finite sets $U$ and $V$ of vertices, some vertex is joined to each vertex of $U$ and to no vertex of $V$. A coin graph has this property, and two countable graphs with it are isomorphic by a back and forth. So there is one such graph, the random graph.

This chapter puts the random graph in a general frame. Each countable structure has its finite pieces, its *age*. The theorem of Fraïssé says which classes of finite pieces come from a structure in which each isomorphism between pieces extends to an automorphism, and that this structure is unique. The rationals, the random graph, the countable atomless Boolean algebra and the vector space of countable dimension over a finite field all come out of this theorem. In a finite relational language the structure has a theory with explicit axioms and elimination of quantifiers. For graphs this theory answers a question about finite graphs: each first-order sentence is true in almost all of them or in almost none.

Section 9.1 builds the random graph twice, from coins and from binary digits. Section 9.2 defines the age and says which classes are ages. Section 9.3 proves the theorem of Fraïssé, and Section 9.4 gives examples and one class without amalgamation. Section 9.5 finds the theory of a limit. Section 9.6 treats the random graph in detail, and Section 9.7 proves the zero-one law for finite graphs. Section 9.8 looks at the automorphisms, and Section 9.9 computes witnesses and small graphs with the extension property.

## Goals

After this chapter you can:

- find the age of a structure, and test a class for the hereditary, joint embedding and amalgamation properties;
- build the limit of a class with the three properties, and prove that it is unique;
- recognize the rationals, the random graph, the Henson graphs and the atomless Boolean algebra as limits;
- write the axioms of the theory of a limit in a finite relational language, and prove that it eliminates quantifiers;
- prove that each first-order sentence about graphs is true in almost all finite graphs or in almost none;
- extend a partial isomorphism between finite pieces to an automorphism, and compute witnesses of extension axioms.

## Prerequisites

From F2 you need [[first-order-substructure|substructures]] (@def:fol-substructure), the [[back-and-forth|back and forth]] for dense orders (@lem:dfn-extension, @thm:dfn-cantor), [[compactness-theorem|compactness]] (@cor:lsk-compactness-consequence) and the downward Löwenheim-Skolem theorem (@thm:lsk-downward). From Chapter 1 you need embeddings and chains (@thm:mstr-elementary-chain), and from Chapter 3 pseudofinite structures (@def:ulpr-pseudofinite). Section 9.5 uses the test for [[quantifier-elimination|quantifier elimination]] of Chapter 4 (@thm:qelm-test). Section 9.4 uses finite Boolean algebras from F2 (@thm:bool-finite-representation). Homogeneous models of Chapter 7 and the theorem of Ryll-Nardzewski of Chapter 8 appear in remarks, and no proof needs them.
