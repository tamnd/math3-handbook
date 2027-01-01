---
title: Cutting a cube
---

Cut a square once from left to right and once from bottom to top. The two cuts always meet. This plain fact is the key to the dimension of $\mathbb{R}^n$.

In 1878 Cantor found a bijection between a segment and a square [@cantor1878], and Chapter 1 gives continuous maps of a segment onto a square, after Peano and Hilbert (@sec:pean-hilbert). So a count of points cannot see dimension, and a continuous map in one direction cannot see it either. Brouwer proved in 1911 that $\mathbb{R}^n$ and $\mathbb{R}^m$ are not homeomorphic for $n \ne m$ [@brouwer1911b]. The dimension theories of Chapters 4 and 5 give a second proof, once we know that the three dimensions of $\mathbb{R}^n$ are equal to $n$.

The upper bounds are done. Chapter 4 proves $\dim [0, 1]^n \le n$ (@cor:covd-cube), and Chapter 5 proves $\operatorname{ind} \mathbb{R}^n \le n$ (@ex:indd-cubes). This chapter proves the lower bounds. By @thm:covd-partitions, $\dim X \le n - 1$ means that each $n$ pairs of disjoint closed sets have partitions with empty intersection (@def:indd-partition). So we need $n$ pairs in the cube whose partitions always meet. The pairs of opposite faces do this.

Look at the square $I^2 = [0, 1]^2$ in @fig:eucd-opening. A partition $L_1$ between the left side and the right side splits the rest of the square into an open part $U_1$ at the left and an open part $W_1$ at the right. A partition $L_2$ between the bottom and the top does the same in the other direction. If $L_1$ were a curve from the bottom to the top and $L_2$ a curve from the left to the right, the two curves would cross. But a partition need not be a curve. It can be a thick closed band. It can also be a closed set built from the graph of $\sin (1/t)$ that contains no path from one side to the other. So the proof cannot follow curves.

::: figure fig:eucd-opening {fig=g27-eucd-opening width=0.75}
The square $I^2$ with a partition $L_1$ between the left side and the right side, and a partition $L_2$ between the bottom and the top. The two partitions meet at the marked point.
:::

The proof in Section 6.2 uses Brouwer's fixed point theorem instead. Each partition $L_i$ defines a way to move the points of the cube along the $i$-th axis: towards $B_i$ on the side of $A_i$, towards $A_i$ on the side of $B_i$, by the distance to $L_i$. A fixed point of the motion lies on all the $L_i$.

Once the faces theorem is proved, the rest of the chapter follows from it:

- the equalities $\operatorname{ind} \mathbb{R}^n = \operatorname{Ind} \mathbb{R}^n = \dim \mathbb{R}^n = n$ and Lebesgue's covering theorem;
- the subsets of $\mathbb{R}^n$ of dimension $n$, which are those with interior points;
- the Cantor-manifolds, which no small closed set can cut;
- the Hilbert cube, which is not a countable union of finite-dimensional pieces.

::: check chk:eucd-opening
1. In $I^2$, is the vertical segment $\{ \frac12 \} \times [0, 1]$ a partition between the left side and the right side? Is the segment $\{ \frac12 \} \times [0, \frac12]$ one?
2. Let $L_1 = [\frac13, \frac23] \times [0, 1]$. Show that $L_1$ is a partition between the left side and the right side of $I^2$.
3. Why does the empty set fail to be a partition between the left side and the right side of $I^2$?
:::
