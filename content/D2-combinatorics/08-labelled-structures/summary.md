---
title: Summary
---

- A labelled class has objects built on the label sets $[n]$, with finitely many of each size. Its exponential generating function is the sum of $a_n x^n/n!$, and $a_n/n!$ is the sum of $1/s$ over the shapes of size $n$, where $s$ counts the symmetries of a shape.
- The labelled product $\mathcal{A} \star \mathcal{B}$ shares out the labels between two objects in all $\binom{n}{k}$ ways, and its series is $A(x) B(x)$. The sequences, sets and cycles of objects of $\mathcal{A}$ have the series $1/(1 - A)$, $\exp A$ and $\log \frac{1}{1 - A}$.
- The urns, the permutations, the cyclic permutations and the set partitions have the series $\exp x$, $1/(1 - x)$, $\log \frac{1}{1 - x}$ and $\exp(\exp x - 1)$. The ordered set partitions have the series $1/(2 - \exp x)$.
- The exponential formula: if each object is the set of its connected parts, then $G = \exp C$, and $g_n = \sum_k \binom{n-1}{k-1} c_k \, g_{n-k}$. A second variable $u$ for the parts gives $\exp(u C)$.
- The connected labelled graphs have the series $\log \sum_n 2^{\binom{n}{2}} x^n/n!$, and almost all labelled graphs are connected.
- Restrictions on the sizes of the parts give the involutions $\exp(x + x^2/2)$, the derangements $e^{-x}/(1 - x)$ and the set partitions with given block sizes. The Stirling numbers of both kinds have the series $\exp(u (\exp x - 1))$ and $(1 - x)^{-u}$, and Dobiński's formula is $B_n = \frac{1}{e} \sum_m m^n/m!$.
- The rooted labelled trees satisfy $T = x \exp T$, and the mappings of $[n]$ are the sets of cycles of rooted trees, with the series $1/(1 - T)$.
- The alternating permutations have the series $\sec x + \tan x$. The Euler zigzag numbers satisfy $2 E_{n+1} = \sum_k \binom{n}{k} E_k E_{n-k}$, and the boustrophedon computes them with additions only.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{A} \star \mathcal{B}$ | the labelled product of two labelled classes, with the labels shared out in all ways | @sec:lbl-constructions |
| $\operatorname{SET}(\mathcal{A})$ | the class of the finite sets of objects of a labelled class, with the labels shared out | @sec:lbl-constructions |
