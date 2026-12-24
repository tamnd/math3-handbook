---
title: Notes
---

## History

Kazhdan defined the property in 1967 and used it to show that many lattices are finitely generated and have a finite abelianization [@kazhdan1967]. His paper also contains the idea of the relative property. In 1973 Margulis found with it the first explicit expanders [@margulis1973]. Delorme proved that property (T) gives fixed points on Hilbert spaces [@delorme1977], and Guichardet had proved the converse [@guichardet1972]. Watatani found the connection with trees [@watatani1982].

Carter and Keller proved bounded generation for $SL(n, \mathbb{Z})$ with $n \geq 3$ [@carterkeller1983]. Burger found explicit constants for the pair of $SL(2, \mathbb{Z})$ and the lattice $\mathbb{Z}^2$ [@burger1991], and Shalom joined the two results to a direct proof for $SL(n, \mathbb{Z})$ [@shalom1999]. The criterion with the link graph is in Żuk's paper [@zuk2003].

Ozawa's equation appeared as a preprint in December 2013 [@ozawa2016], and soon Netzer and Thom solved it for $SL(3, \mathbb{Z})$ by computer [@netzerthom2015]. Section 8.8 tells the rest of the story up to 2026.

## Where it goes

G30 uses property (T) for lattices in Lie groups of higher rank, and N51 treats locally compact groups, for which $S$ is a compact set. For unitary representations of compact groups see A8. D1 treats the eigenvalues of graphs. Chapter 9 finds the graph $L(X, R)$ again at the vertex of a complex of triangles, with another condition on it.

## Other books

The standard book is by Bekka, de la Harpe and Valette [@bekka2008]. It treats locally compact groups and has many more examples. Druţu and Kapovich have a chapter with a view to groups as metric spaces [@drutukapovich2018, Chapter 19]. The survey [@hoory2006] shows what expanders are good for.

Mathlib has unitary operators, positive operators and the group ring as `MonoidAlgebra` [@mathlib2026]. We found neither property (T) nor expander families there.
