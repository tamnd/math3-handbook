---
title: Majorization and doubly stochastic matrices
---

Four people share $12$ units of money. In one sharing they get $7$, $3$, $2$ and $0$ units, and in another they get $4$, $4$, $2$ and $2$. The second sharing is more even. One way to say this exactly is to sort each list in decreasing order and add up the largest entries. The largest entry of the second list is smaller, the sum of its two largest entries is smaller, and so on, while the totals agree. @fig:majz-opening draws these partial sums.

::: figure fig:majz-opening {fig=a17-majz-opening width=0.95}
The partial sums $S_k$ of $y = (7, 3, 2, 0)$ and of $x = (4, 4, 2, 2)$ for $k = 0, 1, 2, 3, 4$, joined by segments. Both polygons start at $(0, 0)$ and end at $(4, 12)$, and the polygon of $x$ lies below the polygon of $y$. The dashed line is the polygon of the even list $(3, 3, 3, 3)$, which lies below both.
:::

This relation between lists is majorization. By the work of G. H. Hardy, J. E. Littlewood and G. Pólya, it has three other forms. The more even list comes from the other one by transfers from a richer person to a poorer one. It is $Dy$ for a matrix $D$ with entries $\ge 0$ whose rows and columns all have the sum $1$. And $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ for each convex function $\varphi$. On the way we prove the theorems of P. Hall on representatives and of G. Birkhoff on these matrices. At the end come the functions that respect the order, the weak forms of the order, and Muirhead's inequality for symmetric sums.

## Goals

After this chapter you can:

- decide whether one list is majorized by another, and find the transfers between them;
- write a doubly stochastic matrix as an average of permutation matrices;
- prove the equivalence of the partial sums, the transfers, the averages and the convex functions;
- test a function with the criterion of Schur and Ostrowski;
- work with the weak order and the order of products, which the later chapters use for singular values.

## Prerequisites

From A1 you need [[permutation-matrix|permutation matrices]] (@def:permutation-matrix) and the product of matrices. From N1 you need [[convex-function|convex functions]] (@def:convex-function), the slopes of chords (@lem:mvt-three-chords), the test by derivatives (@prop:convex-second-derivative), and Jensen's inequality for finite sums (@prop:jensen-finite). From N1 you also need the intermediate value theorem (@thm:intermediate-value) and the sign of the derivative (@prop:derivative-sign-monotone). From N3 you need the chain rule for maps between normed spaces (@thm:bder-chain-rule).

This chapter uses no result of Chapters 1 and 2. Sections 3.2, 3.3, 3.5 and 3.7 are the core, and Chapters 4 and 5 use them most, together with Birkhoff's theorem of Section 3.4.
