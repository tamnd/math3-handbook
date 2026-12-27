---
title: Summary
---

- An integer program asks for a best integer point of a polyhedron (@def:tuni-integer-program). Over a bounded polyhedron it is a linear program over the integer hull (@prop:tuni-integer-hull). Already 0/1 programs are NP-complete (@prop:tuni-binary-np-complete).
- A matrix is totally unimodular if all its square submatrices have the determinant $0$, $1$ or $-1$ (@def:tuni-tu). For an integer matrix this is the case exactly if $\{x \ge 0 : Ax \le b\}$ is integral for all integer $b$ (@thm:tuni-hoffman-kruskal).
- It is also the case exactly if each set of rows has a good coloring with two colors (@thm:tuni-ghouila-houri).
- Network matrices are totally unimodular (@thm:tuni-network). They contain the incidence matrices of digraphs and the interval matrices. Max-flow min-cut and the theorems of Kőnig and Dilworth follow (@cor:tuni-minmax).
- A weighted sum of rows, rounded down, is a valid cut (@def:tuni-chvatal-gomory). One round gives the matching polytope (@prop:tuni-blossom-cut). The tableau shows a violated cut (@prop:tuni-gomory).
- A set of things that is too heavy gives a cover inequality (@prop:tuni-cover-inequality), and lifting makes it a facet (@prop:tuni-lifting).
- Prices for hard conditions give an upper bound. The best one is the maximum over the hull of the easy set, so it is never worse than the linear relaxation (@thm:tuni-geoffrion).
- Branch and cut combines the cuts with a search tree (@alg:tuni-branch-and-cut).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{lp}$ | the value of the linear relaxation of an integer program | @sec:tuni-integer-program |
| $P_I$ | the integer hull of a polyhedron $P$ | @sec:tuni-integer-program |
| $N_B$ | the matrix with a row for each vertex and a column for each arc in $B$ | @sec:tuni-network |
| $P'$ | the first closure of a polyhedron $P$, given by its Chvátal-Gomory cuts | @sec:tuni-chvatal-gomory |
| $K_J$ | the 0/1 points of a knapsack with zeros outside $J$ | @sec:tuni-valid |
| $L(\lambda)$ | the value of the Lagrangian relaxation with the prices $\lambda$ | @sec:tuni-lagrangian |
