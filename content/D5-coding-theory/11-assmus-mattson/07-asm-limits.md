---
title: Codes and the existence of designs
---

So far a code gave a design. Conversely a design gives a code, and the weights of this code can show that the design does not exist.

## The plane of order 10

A projective plane of order $m \ge 2$ is a Steiner system $S(2, m + 1, m^2 + m + 1)$. For a prime power $m$ there is one: its points and blocks are the subspaces of $\mathbb{F}_m^3$ of dimension 1 and 2. The divisibility conditions hold for every $m$, since $\lambda_1 = m + 1$ and $b = m^2 + m + 1$. So they allow planes of order 6 and 10. R. H. Bruck and H. J. Ryser excluded the order 6 in 1949 [@bruck1949]. Their argument does not exclude the order 10.

Suppose that there is a plane of order 10. It has 111 points and 111 lines with 11 points each. Let $C$ be the binary code of length 111 that the lines span. Its minimum distance is 11, and its words of weight 11 are the lines (@exr:asm-plane-code). Its dimension is 56, and all its weights leave the remainder 0 or 3 after division by 4. The word $11 \dots 1$ is in $C$, so $A_i = A_{111-i}$ [@lam1991].

These facts leave three unknown numbers. By the MacWilliams identity, $A_{12}$, $A_{15}$ and $A_{16}$ determine all $A_i$. Searches showed that no plane has words of these weights. So all three numbers are 0, and the weights would be those of @fig:asm-plane10, with $A_{19} = 24675$ [@lam1991]. In the last part of the search, C. Lam, L. Thiel and S. Swiercz showed that no plane has a word of weight 19 either.

::: figure fig:asm-plane10 {fig=d5-asm-plane10 width=1}
The number of words of each weight $i \le 55$ that the code of a projective plane of order 10 would have, with a logarithmic scale. No such plane exists, so the code does not exist either. The weight 19 gave the contradiction.
:::

::: proposition prop:asm-lam (Lam, Thiel and Swiercz) {lean="none: a computer search of many hours by Lam, Thiel and Swiercz; there is no proof in Lean"}
There is no Steiner system $S(2, 11, 111)$. So there is no projective plane of order 10.
:::

The proof rests on a long computation [@lam1989]. Lam himself discusses the possible errors of the hardware [@lam1991]. In 2021 a second program handled a main part of the search again, with certificates that other programs can check [@bright2021]. So the divisibility conditions, and also Fisher's inequality, are necessary but not sufficient.

## Existence in general

Is there a nontrivial $t$-design for each $t$, that is, one that does not contain all $k$-subsets? L. Teirlinck proved in 1987 that the answer is yes, with blocks that are all different [@teirlinck1987]. P. Keevash proved in 2014 that for fixed $t$, $k$ and $\lambda$ the divisibility conditions are sufficient for all large $v$ [@keevash2014]. This gives Steiner systems with every $t$. The proof uses random choices and gives no small example.

Such questions belong to volume D19 of this series, which studies designs and finite geometries.

In Lean, Mathlib has the double count of @thm:asm-lambda-s in the form `Finset.sum_comm`, and the rank of a matrix as `Matrix.rank`. It defines sets of points with blocks as `IncidenceSystem`, and projective planes as `Configuration.ProjectivePlane`. In the version of November 2026 we found neither $t$-designs nor Fisher's inequality.

This chapter did not prove the uniqueness of the Witt designs, or find the elements of the Mathieu groups. It did not treat designs with repeated blocks, or designs from codes that are not linear.

## Planes in geometry {#sec:asm-link-g2 link=G2}

The seven lines form the [[fano-plane|Fano plane]] of G2. A [[finite-projective-plane|finite projective plane]] with $m + 1$ points on each line has [[order-of-projective-plane|order]] $m$ there. G2 defines a plane by axioms for points and lines, and our definition as a Steiner system follows from them.

## Blocks in experiments {#sec:asm-link-p2 link=P2}

The word "block" comes from experiments, where a block is a group of similar units, such as the plots of one field. In the [[randomized-block-design|randomized block design]] of P2 each block contains every treatment once. A 2-design with treatments as points is a plan for blocks that are too small for this: each two treatments meet in the same number $\lambda$ of blocks. Fisher proved his inequality for such plans.

::: check chk:asm-limits
1. Which parameters $\lambda_1$ and $b$ would an $S(2, 7, 43)$ have? Does Fisher's inequality exclude it?
2. Two lines of a plane of order 10 share one point. What is the weight of the sum of their words?
3. Does @prop:asm-lam say that every program for the search was correct?
:::
