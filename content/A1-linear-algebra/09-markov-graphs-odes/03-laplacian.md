---
title: Graphs and their Laplacians
---

Put a number $x_i$ on each vertex $i$ of a graph: a temperature, a voltage, a guess of a political opinion. How much do the numbers change along the edges? If neighbours carry close numbers, the numbers are smooth on the graph. If the graph falls into two pieces, the numbers can be constant on each piece and still jump from one piece to the other. This section builds a matrix that measures the change along the edges. Its null space counts the pieces of the graph, and its eigenvectors find where a graph is nearly cut in two.

We use the graphs of @sec:walks: vertices $1, \dots, n$, and edges that join two distinct vertices, with at most one edge for each pair. Recall that the [degree]{.idx} $d_i$ of a vertex is its number of edges, and that the adjacency matrix $A$ has $a_{ij} = 1$ when $i$ and $j$ are joined.

## The incidence matrix

Give each edge a direction, from one end to the other, and number the edges $1, \dots, m$. The direction is only a sign convention, like the direction of a current in a wire.

::: definition def:lap-incidence (Incidence matrix)
Let a graph have $n$ vertices and $m$ edges, each with a direction. Its **incidence matrix** is the $m \times n$ matrix $B$ with one row for each edge. Row $k$ has the entry $-1$ in the column of the start of edge $k$, the entry $1$ in the column of its end, and 0 elsewhere.
:::

::: lean def:lap-incidence
:::

For a vector $\mathbf{x}$ of numbers on the vertices, entry $k$ of $B\mathbf{x}$ is $x_j - x_i$ when edge $k$ runs from $i$ to $j$. So $B\mathbf{x}$ lists the differences of $\mathbf{x}$ along the edges. In an electric network these are the voltage drops along the wires.

::: example ex:lap-square (The square with a diagonal)
Take the graph of @ex:graph-walks: the vertices 1 to 4 and the edges $1 \to 2$, $2 \to 3$, $3 \to 4$, $4 \to 1$ and $1 \to 3$, with these directions. Then
$$ B = \begin{bmatrix} -1 & 1 & 0 & 0 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & -1 & 1 \\ 1 & 0 & 0 & -1 \\ -1 & 0 & 1 & 0 \end{bmatrix} , \qquad B^{\mathsf T}B = \begin{bmatrix} 3 & -1 & -1 & -1 \\ -1 & 2 & -1 & 0 \\ -1 & -1 & 3 & -1 \\ -1 & 0 & -1 & 2 \end{bmatrix} . $$
The diagonal of $B^{\mathsf T}B$ holds the degrees 3, 2, 3, 2, and off the diagonal it holds $-1$ for each edge.
:::

## The Laplacian matrix

::: definition def:graph-laplacian (Laplacian matrix)
Let a graph have the adjacency matrix $A$ and the degrees $d_1, \dots, d_n$, and let $D = \operatorname{diag}(d_1, \dots, d_n)$. The **Laplacian matrix** of the graph is $L = D - A$.
:::

::: lean def:graph-laplacian
:::

Each row of $L$ has the degree $d_i$ on the diagonal and $d_i$ entries $-1$, so it adds up to 0: $L\mathbf{1} = \mathbf{0}$. The matrix $L$ is symmetric, since $A$ is. Entry $i$ of $L\mathbf{x}$ is
$$ (L\mathbf{x})_i = d_i x_i - \sum_{j \sim i} x_j = \sum_{j \sim i} (x_i - x_j) , $$
where $j \sim i$ means that $j$ is a neighbour of $i$. It compares $x_i$ with the numbers at the neighbours. The name comes from the Laplace operator of analysis, which compares the value of a function at a point with its mean near the point.

::: proposition prop:lap-incidence ($L = B^{\mathsf T}B$)
For each choice of the directions of the edges, the incidence matrix $B$ and the Laplacian $L$ of a graph satisfy $L = B^{\mathsf T}B$.
:::

::: proof
Entry $(i, j)$ of $B^{\mathsf T}B$ is $\sum_k b_{ki}b_{kj}$, the dot product of the columns $i$ and $j$ of $B$. For $i = j$, each edge at $i$ adds $(\pm 1)^2 = 1$, and the sum is $d_i$. For $i \ne j$, the product $b_{ki}b_{kj}$ is not zero only for an edge $k$ with the ends $i$ and $j$, and then it is $(-1)(1) = -1$. So entry $(i, j)$ is $-1$ if $i$ and $j$ are joined and 0 if not, which is $-a_{ij}$.
:::

::: lean prop:lap-incidence
:::

::: proposition prop:laplacian-form (The quadratic form of the Laplacian)
For each vector $\mathbf{x} \in \mathbb{R}^n$,
$$ \mathbf{x}^{\mathsf T}L\mathbf{x} = \sum_{\text{edges } \{i, j\}} (x_i - x_j)^2 . $$
:::

::: proof
By @prop:lap-incidence, $\mathbf{x}^{\mathsf T}L\mathbf{x} = \mathbf{x}^{\mathsf T}B^{\mathsf T}B\mathbf{x} = (B\mathbf{x}) \cdot (B\mathbf{x})$. The entries of $B\mathbf{x}$ are the differences $x_j - x_i$ along the edges, and the dot product adds their squares.
:::

::: lean prop:laplacian-form
:::

So $\mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$ for each $\mathbf{x}$, and $L$ is positive semidefinite, a property that Chapter 12 studies. Its eigenvalues are real by @thm:symmetric-real-eigenvalues, and they are at least 0: if $L\mathbf{x} = \lambda\mathbf{x}$ with a real $\mathbf{x} \ne \mathbf{0}$, then $\lambda\,\mathbf{x} \cdot \mathbf{x} = \mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$. We list them as $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$; the first is 0 because $L\mathbf{1} = \mathbf{0}$. The form is small when $\mathbf{x}$ changes little along the edges, and it is 0 for a constant $\mathbf{x}$.

::: example ex:lap-square-eigen (The eigenvalues of the square)
For the Laplacian $L$ of @ex:lap-square, one checks that
$$ L\mathbf{1} = \mathbf{0}, \quad L\begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix} = 2\begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix}, \quad L\begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix} = 4\begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix}, \quad L\begin{bmatrix} 1 \\ -1 \\ 1 \\ -1 \end{bmatrix} = 4\begin{bmatrix} 1 \\ -1 \\ 1 \\ -1 \end{bmatrix} . $$
The eigenvalues are 0, 2, 4 and 4, with the sum $10 = \operatorname{tr} L$, which is twice the number of edges. The vector $(0, 1, 0, -1)$ for the smallest nonzero eigenvalue is 0 on the two vertices of degree 3 and has opposite signs on the other two. @fig:graph-laplacian shows the graph and its matrix.
:::

::: figure fig:graph-laplacian {fig=a1-graph-laplacian width=0.75}
(a) The graph of @ex:lap-square, with the directions of its edges. (b) Its Laplacian $L = D - A$: the degrees on the diagonal (tinted), and $-1$ for each edge, twice, in the places $(i, j)$ and $(j, i)$. Each row adds up to 0.
:::

Here is the algorithm that builds $L$. It reads the list of edges once, and each edge changes four entries.

::: algorithm alg:laplacian (The Laplacian from the edges)
1. start with the $n \times n$ zero matrix $L$
2. for each edge $\{i, j\}$: add 1 to $l_{ii}$ and to $l_{jj}$, and subtract 1 from $l_{ij}$ and from $l_{ji}$
3. return $L$
:::

```go file=examples/A1/graph/laplacian.go region=laplacian
l := zero(n, n)
for _, e := range edges {
    l[e.I][e.I]++ // each edge adds 1 to the degree of its two ends
    l[e.J][e.J]++
    l[e.I][e.J]-- // and -1 in the two places of the adjacency matrix
    l[e.J][e.I]--
}
return l
```

## Connected components

A graph is [connected]{.idx} if there is a walk from each vertex to each other vertex. In general, call two vertices connected when a walk joins them. The vertices then fall into classes, the [connected components]{.idx}: two vertices are in the same component exactly when a walk joins them. Each edge has both ends in one component. For a component $C$, the [indicator vector]{.idx} $\mathbf{1}_C$ has the entry 1 at each vertex of $C$ and 0 elsewhere.

::: theorem thm:laplacian-components (Components and the null space)
The null space of the Laplacian $L$ of a graph has the indicator vectors of the connected components as a basis. So $\dim N(L)$ is the number of connected components, and the graph is connected exactly when $\lambda_2 > 0$.
:::

::: proof
Let $L\mathbf{x} = \mathbf{0}$. Then $\mathbf{x}^{\mathsf T}L\mathbf{x} = 0$, and by @prop:laplacian-form each square $(x_i - x_j)^2$ over an edge is 0. So $x_i = x_j$ for each edge $\{i, j\}$, and along a walk the entry of $\mathbf{x}$ does not change. So $\mathbf{x}$ is constant on each component, with the value $c_C$ on the component $C$, and $\mathbf{x} = \sum_C c_C\mathbf{1}_C$. The indicator vectors span $N(L)$.

Each indicator vector is in $N(L)$: each edge has both ends in $C$ or none in $C$, so $B\mathbf{1}_C = \mathbf{0}$ and $L\mathbf{1}_C = B^{\mathsf T}B\mathbf{1}_C = \mathbf{0}$. The indicator vectors of distinct components have their 1s in distinct places, so they are independent. They are a basis, and $\dim N(L)$ is their number. The symmetric matrix $L$ is diagonalizable by @thm:spectral-real, so the algebraic multiplicity of its eigenvalue 0 is $\dim N(L)$, and $\lambda_2 > 0$ exactly when $\dim N(L) = 1$.
:::

::: lean thm:laplacian-components
:::

::: example ex:lap-two-pieces (A graph in two pieces)
Take six vertices, with a triangle on the vertices 1, 2, 3 and the path $4, 5, 6$. Its Laplacian is block diagonal, with the Laplacian of the triangle and that of the path as blocks. Its null space is spanned by $(1, 1, 1, 0, 0, 0)$ and $(0, 0, 0, 1, 1, 1)$, and has dimension 2. @fig:components-nullspace shows the graph and the two vectors.
:::

::: figure fig:components-nullspace {fig=a1-components-nullspace width=0.85}
A graph with two connected components, and its Laplacian. The indicator vector of each component (the values on the vertices, in the accent colour on the component where they are 1) satisfies $L\mathbf{x} = \mathbf{0}$. The two vectors are a basis of $N(L)$.
:::

The theorem turns a question about walks into a rank computation: the number of components is $n - \operatorname{rank} L$. A search along the edges finds the components faster, but the eigenvalues of $L$ say more. If $\lambda_2$ is positive but small, the graph is connected, but some vector $\mathbf{x}$ orthogonal to $\mathbf{1}$ changes little along the edges. Miroslav Fiedler called $\lambda_2$ the [algebraic connectivity]{.idx} of the graph [@fiedler1973]. An eigenvector for $\lambda_2$ is a [Fiedler vector]{.idx}. Its signs split the vertices into two groups with few edges between them, as in @fig:fiedler-split. This [spectral partitioning]{.idx} cuts large meshes into parts for parallel computers and splits networks into communities.

::: figure fig:fiedler-split {fig=a1-fiedler-split width=0.8}
A graph of ten vertices in two dense groups joined by two edges. The algebraic connectivity is $\lambda_2 = 0.444$. The entries of the Fiedler vector run from $0.45$ to $-0.45$, and the area of each disc shows the size of its entry. The positive entries (solid) and the negative entries (hollow) split the graph along the two joining edges.
:::

::: pitfall pit:lap-adjacency (Not every graph matrix counts components)
The null space of the adjacency matrix $A$ says nothing about the components. For the graph of a single edge, $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is invertible, although the graph has one component. The matrix $D + A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ is singular, but its null space is spanned by $(1, -1)$, not by $\mathbf{1}$. The minus sign in $L = D - A$ makes the rows add up to 0.
:::

::: pitfall pit:lap-directions (The directions do not matter for $L$)
The incidence matrix $B$ depends on the directions chosen for the edges: reversing an edge changes the sign of its row. The Laplacian $L = B^{\mathsf T}B$ does not depend on them, because the row and its negative give the same products.
:::

::: check chk:lap-laplacian
1. Write the Laplacian of the path $1 - 2 - 3$, and find its eigenvalues.
2. A graph has 10 vertices and its Laplacian has rank 7. How many connected components does it have?
3. Show that $\operatorname{tr} L$ is twice the number of edges.
:::
