---
title: Rigidity
---

A quasi-isometry forgets the product of a group. How much of the group can we still find from its large shape? For some groups the answer is: all of it, up to finite groups. This is called quasi-isometric rigidity. We state some results and prove none of them. In the table, $G$ is a finitely generated group.

| $G$ is quasi-isometric to | Then | Sources |
| --- | --- | --- |
| $\mathbb{Z}^n$ | $G$ has a subgroup of finite index isomorphic to $\mathbb{Z}^n$ | [@gromov1981b]; [@drutukapovich2018, Chapter 16] |
| a free group of finite rank | $G$ has a free subgroup of finite index | [@stallings1968]; [@dunwoody1985]; [@drutukapovich2018, Chapter 20] |
| $\mathbb{H}^2$ or $\pi_1(M_g)$, $g \geq 2$ | $G$ acts geometrically on $\mathbb{H}^2$ | [@tukia1988]; [@gabai1992]; [@cassonjungreis1994] |
| $BS(1, n)$, $n \geq 2$ | $G$ has a finite normal subgroup $N$ such that $G/N$ is commensurable to $BS(1, n)$ | [@farbmosher1999] |
| $SL(2, \mathbb{Z}[i])$ | $G$ has a finite normal subgroup $N$ such that $G/N$ is commensurable to $PSL(2, \mathbb{Z}[i])$ | [@schwartz1995] |

The last row is a case of a theorem of Schwartz. It holds for each lattice with a quotient that is not compact in the isometry group of a symmetric space of rank one other than $\mathbb{H}^2$. For $\mathbb{H}^2$ it is false: $SL(2, \mathbb{Z})$ belongs to the second row, with all free groups of rank at least $2$.

The groups $BS(1, m)$ and $BS(1, n)$ with $m, n \geq 2$ are quasi-isometric only if they are commensurable, and this holds exactly if $m$ and $n$ are powers of one integer [@farbmosher1998]. @fig:qiso-table shows some groups of this book.

::: figure fig:qiso-table {fig=g17-qiso-table width=1.0}
Finitely generated groups in this book. A full line joins commensurable groups. The dashed line joins the two groups of @prop:qiso-wreath, which are quasi-isometric and not commensurable. Groups in different boxes are not quasi-isometric.
:::

::: check chk:qiso-rigidity
1. Let $G$ be quasi-isometric to $\mathbb{Z}$. Which row of the table applies, and what does it give? Must $G$ be isomorphic to $\mathbb{Z}$?
2. Are $BS(1, 4)$ and $BS(1, 8)$ quasi-isometric? Are $BS(1, 2)$ and $BS(1, 3)$?
:::
