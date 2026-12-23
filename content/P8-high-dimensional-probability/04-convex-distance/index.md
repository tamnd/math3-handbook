---
title: Talagrand's convex distance inequality
---

A matrix with $200$ rows and $200$ columns has $40{,}000$ entries. Choose each entry as $1$ or $-1$ by a toss of a fair coin. The operator norm of the matrix can be as large as $200$. In $1{,}000$ runs it was always between $26.9$ and $28.8$. @fig:tcd-norms shows these values, and those for three smaller sizes.

::: figure fig:tcd-norms {fig=p8-tcd-norms width=1.0 panels=4}
The operator norms of random $n \times n$ matrices of signs for $n = 25$, $50$, $100$ and $200$, with $1{,}000$ matrices for each $n$. Each panel has the same width, $4$ units. The medians (vertical lines) are $9.19$, $13.43$, $19.39$ and $27.79$, and the standard deviations are $0.34$, $0.35$, $0.34$ and $0.31$.
:::

Changing one entry changes the norm by at most $2$. The bounded differences inequality uses only this fact, and it allows fluctuations of the order $200$. So it says nothing here. The norm is also a Lipschitz function of the entries for the Euclidean distance, and it is convex. Convexity is the property that we have not used yet.

This chapter measures the distance from a point to a set of a product space in a way that sees convexity. The distance has one inequality, which holds for all products and all sets. It gives windows of constant width for the norm of a random matrix and for the length of the shortest tour through $N$ random points.

## Goals

After this chapter you can:

- compute the convex distance from a point to a finite set, by hand for small sets and by an algorithm for larger ones;
- prove Talagrand's inequality by induction on the number of coordinates;
- prove that a convex Lipschitz function of independent bounded variables stays near its median, in every dimension;
- find weights that certify the value of a function, and turn them into a bound for its tails;
- apply this to norms of random matrices, increasing subsequences and shortest tours;
- say what the method does not give.

## Prerequisites

From Chapter 3 you need the median in the role of the mean (@lem:cms-median-mean), the cube with the Hamming distance (@prop:cms-cube) and, for a comparison, Lipschitz functions on Gauss space (@thm:cms-gauss). From P1 you need the median (@sec:rv-quantiles), the bounds of Markov and of the union (@thm:markov-inequality, @thm:union-bound), Hoeffding's inequality (@thm:hoeffding) and the central limit theorem (@thm:clt). From A1 you need the operator norm as the largest singular value (@thm:norm-sigma) and the spectral theorem (@thm:spectral-real). From P3 you need bounded differences (@exr:mart-mcdiarmid). From N6 you need Hölder's inequality (@thm:lsp-holder), Tonelli's theorem (@thm:fub-tonelli), regularity of measures (@thm:rmk-regular) and the nearest point of a closed convex set (@thm:lsp-projection). From N3 you need compact sets in $\mathbb{R}^n$ (@thm:cpt-heine-borel, @thm:cpt-sequential-equivalence), and from N7 a functional that attains the norm of a vector (@thm:hahn-norming).

In this chapter $S_1, \ldots, S_n$ are nonempty closed subsets of $\mathbb{R}^d$, and $S = S_1 \times \cdots \times S_n$. The random point $X = (X_1, \ldots, X_n)$ has independent coordinates, and $X_i$ has its values in $S_i$. We write $\mathbb{P}(A)$ for $\mathbb{P}(X \in A)$. As in Chapter 3, $\lvert x - y \rvert$ is the Euclidean distance, $d_H(x, y)$ is the number of coordinates in which $x$ and $y$ differ, and $Mf$ is a [[median|median]] of $f(X)$. The number $\mathbf{1}_{x_i \ne y_i}$ is $1$ if $x_i \ne y_i$ and $0$ otherwise.

The programs are in `examples/P8/convexdist/`.
