---
title: Summary
---

- The Cartan matrix of a base has the entries $c_{ij} = \langle\alpha_i, \alpha_j\rangle$ (@def:dynk-cartan-matrix). It determines the root system up to isomorphism (@thm:dynk-cartan-determines), and its principal minors are positive (@prop:dynk-det).
- The Coxeter graph has $c_{ij}c_{ji}$ edges between $i$ and $j$. The Dynkin diagram adds arrows toward the shorter roots, and it contains the same information as the matrix (@def:dynk-diagram). It is connected exactly when the root system is irreducible (@prop:dynk-connected).
- The unit vectors of a base form an admissible set. Its graph has no cycles and at most three edges at a vertex, and chains can be shrunk (@lem:dynk-admissible-rules).
- The connected Dynkin diagrams are $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ and $G_2$ (@thm:dynk-diagrams). The trees with three arms satisfy $1/p + 1/q + 1/r > 1$.
- Each of them belongs to exactly one irreducible root system up to isomorphism (@thm:dynk-root-systems). $F_4$, $E_8$, $E_7$ and $E_6$ have $48$, $240$, $126$ and $72$ roots (@prop:dynk-exceptional-roots).
- An irreducible root system has one highest root, and we reach it from every positive root by adding simple roots (@prop:dynk-highest).
- The Serre relations hold in every semisimple Lie algebra (@prop:dynk-serre-hold). Serre's theorem, stated without proof, says that they define a semisimple algebra with the given root system (@thm:dynk-serre).
- Semisimple algebras with isomorphic root systems are isomorphic (@thm:dynk-isomorphism).
- The simple Lie algebras over $\mathbb{C}$ are the four classical series and five exceptional algebras of the dimensions $14$, $52$, $78$, $133$ and $248$ (@thm:dynk-classification).
- The diagrams A, D and E also classify the quivers with finitely many indecomposable representations (@prop:dynk-gabriel), and folding gives the other types.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C = (c_{ij})$ | the Cartan matrix, with the pairing of $\alpha_i$ and $\alpha_j$ in place $(i, j)$ | @sec:dynk-cartan-matrix |
| $T_{p,q,r}$ | the tree with three arms of $p$, $q$ and $r$ vertices that share one vertex | @sec:dynk-classification-diagrams |
| $E_6$, $E_7$, $E_8$, $F_4$ | the exceptional root systems besides $G_2$, and their diagrams | @sec:dynk-construction |
| $\theta$ | the highest root | @sec:dynk-construction |
| $e_i$, $f_i$, $h_i$ | the generators that belong to the simple root $\alpha_i$ | @sec:dynk-isomorphism |
| $L(C)$ | the Lie algebra with the Serre relations of $C$ | @sec:dynk-isomorphism |
| $\mathfrak{e}_6$, $\mathfrak{e}_7$, $\mathfrak{e}_8$, $\mathfrak{f}_4$, $\mathfrak{g}_2$ | the exceptional Lie algebras | @sec:dynk-classification |
| $N$ | the number of positive roots | @sec:dynk-classification |
| $q(d)$ | the quadratic form of a quiver | @sec:dynk-ade |
