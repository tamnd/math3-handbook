---
title: The matrix-tree theorem
---

Cayley's formula counts the spanning trees of the complete graph. For other graphs, a list of all spanning trees soon becomes too long: the cube graph $Q_3$ has 384 of them. In 1847 Kirchhoff found a count by a determinant [@kirchhoff1847]. He studied currents in networks of wires, and the spanning trees came up in the solution of his equations. The next section states his theorem with the matrices of A1.

## Trees and determinants {#sec:tree-matrix-tree-link link=A1}

This section uses determinants from A1. Let $G$ be a graph with the vertices $1, \dots, n$. Its [[graph-laplacian|Laplacian matrix]] is $L = D - A$, where $A$ is the [[adjacency-matrix]] and $D$ is the diagonal matrix of the degrees. So $L_{vv} = \deg v$, $L_{uv} = -1$ when $u$ and $v$ are adjacent, and $L_{uv} = 0$ otherwise. Each row of $L$ adds up to 0, so $\det L = 0$. The count of trees is in a smaller [[determinant]].

::: theorem thm:tree-matrix-tree (The matrix-tree theorem) {lean="none: the matrix-tree theorem is not in Mathlib; Mathlib has the Laplacian `SimpleGraph.lapMatrix`, but not the Cauchy-Binet formula"}
Let $G$ be a graph with the vertices $1, \dots, n$ and the Laplacian matrix $L$. Let $L_v$ be the matrix that remains when the row and the column of the vertex $v$ are deleted from $L$. Then $\tau(G) = \det L_v$ for each vertex $v$.
:::

So each [[minor]] of $L$ on the diagonal of size $n - 1$ has the same value, and this value is the number of spanning trees. If $G$ is not connected, the value is 0. We do not prove the theorem here. Two short proofs use the Cauchy-Binet formula for $L = B^{\mathsf T} B$, with the incidence matrix $B$ of A1, or induction on the number of edges. The notes of this chapter give sources.

For the complete graph $K_4$ each vertex has degree 3. Delete the row and the column of vertex 4:
$$ \det L_4 = \det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{bmatrix} = 16 = 4^{4-2} , $$
as Cayley's formula says. For $K_4$ with the edge $34$ deleted, take $v = 1$. The vertices 2, 3, 4 have the degrees 3, 2, 2, and
$$ \det L_1 = \det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 2 & 0 \\ -1 & 0 & 2 \end{bmatrix} = 12 - 2 - 2 = 8 , $$
the count of @ex:tree-count-small. For the cycle $C_4$ the reduced matrix has 2 on the diagonal and $-1$ next to it, and its determinant is $4 = \tau(C_4)$.

The determinant of a matrix of size $n - 1$ takes about $n^3$ steps by elimination. So the theorem gives $\tau(G)$ for a graph with a thousand vertices in a short time, whereas the number of spanning trees itself can have thousands of digits.

::: check chk:tree-matrix-tree
1. Write the Laplacian matrix of the path $(1, 2, 3)$ and find $\det L_2$.
2. What is $\det L_v$ for the star $K_{1,3}$, for each $v$?
3. Let $G$ be the graph of two triangles that share a vertex. Use @chk:tree-spanning to predict $\det L_v$.
:::
