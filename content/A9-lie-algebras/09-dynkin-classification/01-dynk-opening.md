---
title: Nine diagrams
---

We start with the answer and look at it before we prove it.

## The list

The table gives for each diagram of @fig:dynk-opening the number of roots of its root system and the dimension of its simple Lie algebra.

| Type | Condition | Number of roots | Dimension | Algebra |
| --- | --- | --- | --- | --- |
| $A_n$ | $n \geq 1$ | $n(n + 1)$ | $n(n + 2)$ | $\mathfrak{sl}_{n+1}$ |
| $B_n$ | $n \geq 2$ | $2n^2$ | $n(2n + 1)$ | $\mathfrak{so}_{2n+1}$ |
| $C_n$ | $n \geq 3$ | $2n^2$ | $n(2n + 1)$ | $\mathfrak{sp}_{2n}$ |
| $D_n$ | $n \geq 4$ | $2n(n - 1)$ | $n(2n - 1)$ | $\mathfrak{so}_{2n}$ |
| $E_6$ | | $72$ | $78$ | $\mathfrak{e}_6$ |
| $E_7$ | | $126$ | $133$ | $\mathfrak{e}_7$ |
| $E_8$ | | $240$ | $248$ | $\mathfrak{e}_8$ |
| $F_4$ | | $48$ | $52$ | $\mathfrak{f}_4$ |
| $G_2$ | | $12$ | $14$ | $\mathfrak{g}_2$ |

The index is the rank, the number of vertices of the diagram. In every row the dimension is the rank plus the number of roots. This is the root space decomposition: each root gives a line, and the maximal toral subalgebra has the dimension $n$. We found the numbers of the first four rows in Chapter 7. There $G_2$ was the last root system of the plane.

The conditions on $n$ avoid repeats. In Chapter 7 the names $B_1$, $C_1$, $C_2$ and $D_3$ also have a meaning, but $B_1$ and $C_1$ are $A_1$, $C_2$ is $B_2$, and $D_3$ is $A_3$. We return to these cases in Section 9.8.

## How to read a diagram

A diagram has a vertex for each simple root. Two vertices are joined by no line, by one line, or by two or three lines with an arrow. The diagram encodes the integers $c_{ij} = \langle\alpha_i, \alpha_j\rangle$ by the following rule.

- $c_{ii} = 2$.
- If the vertices $i$ and $j$ are not joined, then $c_{ij} = c_{ji} = 0$.
- If they are joined by one line, then $c_{ij} = c_{ji} = -1$.
- If they are joined by $m \geq 2$ lines with an arrow from $i$ to $j$, then $c_{ij} = -m$ and $c_{ji} = -1$.

In the last case $\alpha_i$ is the longer root. For example, the arrow of $G_2$ goes from $2$ to $1$. So $c_{21} = -3$ and $c_{12} = -1$, and $\alpha_1$ is short. These are the two integers of @ex:rsys-g2-coordinates.

::: example ex:dynk-read-f4 (The matrix of $F_4$)
The diagram of $F_4$ is a chain $1, 2, 3, 4$, with two lines and an arrow from $2$ to $3$. By the rule $c_{23} = -2$ and $c_{32} = -1$, and the other neighbors give $-1$. So the integers form the matrix
$$ \begin{pmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & -2 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{pmatrix} . $$
The roots $\alpha_1$ and $\alpha_2$ are long, and $\alpha_3$ and $\alpha_4$ are short.
:::

## The questions

Some graphs are missing from the list. There is no triangle, no vertex with four neighbors, and no diagram with two arrows. A chain can have a branch with arms of the lengths of $E_8$, but the next larger graph of this shape is not there. So there are two questions.

- Why do only these nine types occur?
- Why does each of them occur, first as a root system and then as a Lie algebra?

Sections 9.2 to 9.5 answer the first question. They use only the geometry of vectors with few possible angles. Section 9.6 writes down the root systems. Sections 9.7 and 9.8 go from the root systems to the algebras.

::: check chk:dynk-opening
1. Write down the integers $c_{ij}$ for the diagram of $B_3$. Which simple root is short?
2. Three types of the table have an algebra of dimension $78$. Which ones?
3. Which simple algebras in the table have an odd rank and at most $24$ roots?
:::
