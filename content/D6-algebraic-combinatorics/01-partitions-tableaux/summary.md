---
title: Summary
---

- Young's lattice $\mathbb{Y}$ is the set of all partitions, ordered by containment of diagrams (@def:ptab-young-lattice). All saturated chains from $\mu$ to $\lambda$ have the length $\lvert \lambda \rvert - \lvert \mu \rvert$. Chains from $\emptyset$, standard tableaux and ballot sequences are the same thing (@prop:ptab-chains).
- A skew diagram $\lambda/\mu$ is the set of cells of $\lambda$ outside $\mu$ (@def:ptab-skew-diagram). A skew tableau increases weakly along rows and strictly down columns (@def:ptab-skew-tableau). It is a chain of horizontal strips (@lem:ptab-strips).
- The number $K_{\lambda/\mu, \alpha}$ of skew tableaux of weight $\alpha$ does not depend on the order of the terms of $\alpha$ (@thm:ptab-bender-knuth). The involution exchanges the free entries $i$ and $i + 1$ in each row.
- The operators $U$ and $D$ add and remove a cell, and $DU - UD = 1$ (@prop:ptab-commutation). This gives $\sum_{\lambda \vdash n} (f^\lambda)^2 = n!$ (@cor:ptab-sum-squares) and $1 \cdot 3 \cdots (2n - 1)$ closed walks of length $2n$ (@prop:ptab-closed-walks). It also shows that $\sum_{\lambda \vdash n} f^\lambda$ is the number $t_n$ of $w \in S_n$ with $w^2 = 1$ (@thm:ptab-involutions).
- The reverse plane partitions of shape $\lambda$ have the generating function $\prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}}$ (@thm:ptab-hillman-grassl). The bijection takes away paths, and the number of cells of each path is a hook length.
- The limit $q \to 1$ gives $f^\lambda = n! / \prod h(c)$. The fillings of $\lambda$ with real numbers in $[0, 1]$ have the volume $\prod \frac{1}{h(c)}$ (@thm:ptab-hook-volume).
- The standard tableaux of the staircase $(m, \dots, 1)/(m - 2, \dots, 1)$ are the alternating permutations of $2m - 1$ letters (@prop:ptab-zigzag). The number 272 rules out a product formula for skew shapes. Naruse's formula writes $f^{\lambda/\mu}$ as a sum of products over excited diagrams (@thm:ptab-naruse, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ell(\lambda)$ | the number of nonzero parts of $\lambda$ | @sec:ptab-lattice |
| $\mathbb{Y}$ | Young's lattice, the set of all partitions ordered by containment | @sec:ptab-lattice |
| $h(c)$ | the hook length of the cell $c$ | @sec:ptab-lattice |
| $\lambda/\mu$ | the skew diagram of the cells of $\lambda$ that are not in $\mu$ | @sec:ptab-skew |
| $K_{\lambda/\mu, \alpha}$ | the number of skew tableaux of shape $\lambda/\mu$ and weight $\alpha$ | @sec:ptab-skew |
| $f^{\lambda/\mu}$ | the number of standard tableaux of shape $\lambda/\mu$ | @sec:ptab-skew |
| $U$, $D$ | the maps that add a cell and remove a cell in all possible ways | @sec:ptab-up-down |
| $t_n$ | the number of $w \in S_n$ with $w^2 = 1$ | @sec:ptab-up-down |
| $\lvert \pi \rvert$ | the sum of the entries of a reverse plane partition | @sec:ptab-hillman-grassl |
| $\sigma_m$ | the staircase $(m, \dots, 1)/(m - 2, \dots, 1)$ with $2m - 1$ cells | @sec:ptab-skew-counting |
