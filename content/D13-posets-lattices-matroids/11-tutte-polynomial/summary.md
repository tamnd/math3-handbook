---
title: Summary
---

- The spanning trees and the proper colorings of a graph obey the same rule of deletion and contraction, and both counts walk through one tree of small graphs (@sec:ttp-opening).
- The Tutte polynomial $T(M; x, y)$ is a sum over all subsets of $E$, and $R(M; u, v) = T(M; u + 1, v + 1)$ is the rank generating polynomial (@def:ttp-tutte). Duality changes $x$ and $y$, and a direct sum gives a product (@prop:ttp-duality, @prop:ttp-sum).
- If $e$ is neither a loop nor a coloop, then $T(M) = T(M \setminus e) + T(M / e)$. A coloop gives the factor $x$, and a loop gives the factor $y$ (@thm:ttp-recursion).
- $T(1, 1)$, $T(2, 1)$, $T(1, 2)$ and $T(2, 2)$ count the bases, the independent sets, the spanning sets and all subsets (@prop:ttp-counts). The characteristic polynomial and the chromatic polynomial are values of $T$ on the line $y = 0$ (@prop:ttp-characteristic, @eq:ttp-chromatic), and $T(G; 2, 0)$ counts the acyclic orientations (@prop:ttp-acyclic).
- A Tutte-Grothendieck invariant satisfies four rules with the parameters $a$, $b$, $x_0$ and $y_0$ (@def:ttp-invariant). Each such invariant is given by a formula in $T$, and if $a$ and $b$ are units, it is $a^{\lvert E \rvert - r} b^{r} T(x_0 / b, y_0 / a)$ (@thm:ttp-universal). The reliability of a network is an example (@prop:ttp-reliability).
- Fix a linear order on $E$. Each base $B$ has internally and externally active elements (@def:ttp-activity), and $T$ is the sum of $x^{\lvert \operatorname{In}(B) \rvert} y^{\lvert \operatorname{Ex}(B) \rvert}$ over the bases (@thm:ttp-activities). So the coefficients of $T$ are nonnegative integers that count bases (@cor:ttp-coefficients).
- The number of nowhere-zero flows with values in an abelian group of order $k$ is $(-1)^{\lvert E \rvert - r} T(G; 0, 1 - k)$, and it depends only on $k$ (@def:ttp-flow, @lem:ttp-all-flows, @thm:ttp-flows). For a connected plane graph, the colorings of the faces with $k$ colors number $k F(G, k)$ (@cor:ttp-faces). Each bridgeless multigraph has a nowhere-zero flow with values in an abelian group of order $6$ (@thm:ttp-six-flows, stated).
- The weight enumerator of a linear code over $\mathbb{F}_p$ is a value of the Tutte polynomial of its matroid (@thm:ttp-codes). With duality this gives the identity of MacWilliams (@cor:ttp-macwilliams).
- Outside a hyperbola and eight points, the evaluation of $T$ for graphs is #P-hard. The Jones polynomial of knots and the Potts model of physics are related to $T$ (@sec:ttp-frontier).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau(G)$ | the number of spanning trees of a multigraph $G$ | @sec:ttp-opening |
| $P(G, t)$ | the chromatic polynomial of $G$: the number of proper colorings with $t$ colors | @sec:ttp-opening |
| $T(M; x, y)$ | the Tutte polynomial of a matroid $M$; $T(G; x, y)$ is $T(M(G); x, y)$ | @sec:ttp-rank-polynomial |
| $R(M; u, v)$ | the rank generating polynomial $T(M; u + 1, v + 1)$ | @sec:ttp-rank-polynomial |
| $a(G)$ | the number of acyclic orientations of $G$ | @sec:ttp-values |
| $n$, $c$ | the numbers of vertices and of components of $G$ | @sec:ttp-values |
| $a$, $b$, $x_0$, $y_0$ | the four parameters of a Tutte-Grothendieck invariant | @sec:ttp-universal |
| $\operatorname{Rel}(M; p)$ | the reliability: the probability that the working elements span, each with probability $p$ | @sec:ttp-universal |
| $q$ | the probability $1 - p$ that an element fails | @sec:ttp-universal |
| $A_{>e}$, $A_{<e}$ | the elements of $A$ greater than $e$, and less than $e$ | @sec:ttp-activities |
| $C(f, B)$, $C^{*}(e, B)$ | the fundamental circuit of $f \notin B$ and the fundamental cocircuit of $e \in B$ | @sec:ttp-activities |
| $\operatorname{In}(B)$, $\operatorname{Ex}(B)$ | the internally and the externally active elements of a base $B$ | @sec:ttp-activities |
| $t_{ij}$ | the coefficient of $x^i y^j$ in $T(M; x, y)$ | @sec:ttp-activities |
| $\Gamma$, $k$ | a finite abelian group and its order | @sec:ttp-flows |
| $F(G; \Gamma)$ | the number of nowhere-zero $\Gamma$-flows on $G$ | @sec:ttp-flows |
| $F(G, k)$ | the flow polynomial: $F(G; \Gamma)$ for each group $\Gamma$ of order $k$ | @sec:ttp-flows |
| $\operatorname{wt}(c)$ | the weight of a vector: the number of its entries that are not $0$ | @sec:ttp-codes |
| $W_C(z)$ | the weight enumerator of a linear code $C$ | @sec:ttp-codes |
| $C^{\perp}$ | the dual code of $C$ | @sec:ttp-codes |
| $M(C)$ | the matroid $M[N]$ of the columns of a matrix $N$ whose rows form a basis of $C$ | @sec:ttp-codes |
