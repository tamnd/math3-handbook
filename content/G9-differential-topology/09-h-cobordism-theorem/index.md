---
title: The h-cobordism theorem
---

Somebody gives you a manifold $W$ between two manifolds $V$ and $V'$, as a long list of handles. It looks complicated, but all the handles could be superfluous, as in @fig:hcob-opening. Can you find out by a computation with integers whether $W$ is only a cylinder $V \times [0, 1]$?

::: figure fig:hcob-opening {fig=g9-hcob-opening width=1.0}
Two pictures of the same cobordism. (a) From $V$ up to $V'$ with many handles that run over each other. (b) The cylinder $V \times [0, 1]$. If the dimension is at least $6$ and all fundamental groups are trivial, homology decides whether (a) can be changed into (b).
:::

The h-cobordism theorem of Smale answers this question for simply connected manifolds of dimension at least $6$. The computation is that of the relative homology. The proof removes the handles two at a time. In the middle stands a motion with a long history, the trick of Whitney: it turns an algebraic number of intersection points into a geometric one. A consequence is the Poincaré conjecture for all dimensions except $3$ and $4$.

On a first reading take the statement (@sec:hcob-statement), the two cancellation theorems with their examples, the proof in @sec:hcob-matrix and the consequences in @sec:hcob-spheres. In the proof of @thm:hcob-first-cancellation you can skip Steps 2, 4 and 5, and in @sec:hcob-whitney the proof of @lem:hcob-frame. @sec:hcob-limits is a report without proofs. Chapter 10 needs the theorem and the results on homotopy spheres.

## Goals

After this chapter you can:

- say what an h-cobordism is, and test it with homology for simply connected manifolds;
- state the h-cobordism theorem, and say where each hypothesis enters;
- cancel two handles whose spheres meet in one point;
- find a Whitney disc for two intersection points with opposite signs, and explain why dimension $4$ is too small;
- trade a 1-handle for a 3-handle;
- bring an integral matrix with determinant $\pm 1$ to the identity matrix by slides, by hand and with a program;
- recognize discs and spheres of dimension $6$ and more by their homology;
- name examples that show what fails for other fundamental groups and in dimension $5$.

## Prerequisites

From Chapter 7 you need handle decompositions with their order (@thm:hndl-rearrangement), the matrices of the handle chain complex (@thm:hndl-boundary-operator), the dual decomposition (@prop:hndl-dual, @thm:hndl-duality), slides (@prop:hndl-slide) and the standard pair (@prop:hndl-standard-pair). From Chapter 5 you need the isotopy extension theorem (@thm:tubn-isotopy-extension), the disc theorem (@thm:tubn-disc) and gluing (@prop:tubn-isotopic-gluing). From Chapter 4 you need intersection numbers (@def:oint-intersection-number). From Chapter 2 you need general position for discs (@prop:trnv-discs) and complements of submanifolds (@prop:trnv-complement). From G5 you need the fundamental group with the theorem of van Kampen (@thm:svk-van-kampen), and relative homology with excision (@prop:exc-pair-sequence, @thm:exc-excision). Sections 9.1 and 9.2 use the word cobordism from Chapter 8 (@def:cobd-cobordism).
