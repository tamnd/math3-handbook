---
title: The symmetries of the hexagon
---

We begin with the three root systems of the plane whose simple roots are not orthogonal, and multiply their reflections.

## Three mirrors

Let $A_2$ consist of the vectors $\varepsilon_i - \varepsilon_j$ in the plane $v_1 + v_2 + v_3 = 0$. The base is $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2 - \varepsilon_3$. For $\alpha = \varepsilon_i - \varepsilon_j$ we have $(\alpha, \alpha) = 2$, so
$$ s_\alpha(v) = v - (v_i - v_j)(\varepsilon_i - \varepsilon_j) . $$ {#eq:wgrp-swap}
This exchanges the coordinates $v_i$ and $v_j$. So the three reflections are the three transpositions of the coordinates, and their products are permutations of the coordinates. Each of the $3! = 6$ permutations is a product of transpositions. So the reflections of $A_2$ generate a group of order $6$, and it is the symmetric group $S_3$.

We let a permutation $w$ act by $w\varepsilon_i = \varepsilon_{w(i)}$. The table lists the six maps with $s_1 = s_{\alpha_1}$ and $s_2 = s_{\alpha_2}$.

| Product | Permutation | Map of the plane |
| --- | --- | --- |
| $e$ | $e$ | identity |
| $s_1$ | $(1\ 2)$ | reflection |
| $s_2$ | $(2\ 3)$ | reflection |
| $s_1s_2$ | $(1\ 2\ 3)$ | rotation by $120^\circ$ |
| $s_2s_1$ | $(1\ 3\ 2)$ | rotation by $240^\circ$ |
| $s_1s_2s_1 = s_2s_1s_2$ | $(1\ 3)$ | reflection |

Two reflections are enough: the third one is $s_1s_2s_1$. The six maps permute the corners of the hexagon in @fig:wgrp-opening. But they are not all symmetries of the hexagon, which has $12$. The rotation by $60^\circ$ is not in the group, and $-1$ is not either.

## The square and $G_2$

The reflections of $B_2$ map the square with the corners $\pm\varepsilon_1 \pm \varepsilon_2$ to itself. The symmetry group of a square is the dihedral group of @def:grp-dihedral with $8$ elements, four rotations and four reflections (@thm:grp-dihedral-elements). The mirrors of $B_2$ are the four lines through $0$ with the directions $0^\circ$, $45^\circ$, $90^\circ$ and $135^\circ$, so all four reflections of the square belong to roots. The product of two reflections in lines with the angle $45^\circ$ is a rotation by $90^\circ$. So the reflections of $B_2$ generate the whole group of order $8$.

In $G_2$ the mirrors are six lines at multiples of $30^\circ$. The six short roots are the corners of a regular hexagon, and all six reflections of this hexagon belong to roots. The product of two neighboring reflections is a rotation by $60^\circ$. So we get the dihedral group of order $12$, the full symmetry group of the hexagon.

For $A_2$ the group is the symmetry group of a regular triangle, with its corners on the mirrors. The next table compares the three cases.

| Root system | Mirrors | Angle between neighboring mirrors | Order of the group | Chambers |
| --- | --- | --- | --- | --- |
| $A_2$ | $3$ | $60^\circ$ | $6$ | $6$ |
| $B_2$ | $4$ | $45^\circ$ | $8$ | $8$ |
| $G_2$ | $6$ | $30^\circ$ | $12$ | $12$ |

The last two columns agree. Three questions follow.

- What is the group of the reflections in a root system of any rank, and how large is it?
- Why does it have as many elements as there are chambers?
- In each picture two reflections generate the group. How many do we need in general, and which relations hold between them?

::: check chk:wgrp-opening
1. Compute $s_1s_2$ and $s_2s_1$ as permutations with the rule that the right factor acts first. Compare with the table.
2. Which of the three groups contains $-1$?
3. Name the six symmetries of the hexagon that are not in the group of $A_2$.
:::
