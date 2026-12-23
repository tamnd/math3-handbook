---
title: The theorem of Graham and Pollak
---

## Cutting a complete graph into bipartite pieces

Take all edges at vertex 1 of $K_n$. They form a [[complete-bipartite-graph|complete bipartite graph]] with the sides $\{1\}$ and $\{2, \dots, n\}$. Remove them, and take all edges at vertex 2 that are left. After $n - 1$ steps no edge is left. So the edges of $K_n$ split into $n - 1$ stars. The sides may also be larger. The first piece can use half of the vertices on each side, and then it has about half of all edges. Can we finish with fewer than $n - 1$ pieces?

Here a *biclique* of $K_n$ is given by two disjoint nonempty sets $X$ and $Y$ of vertices, and it has all $\lvert X \rvert \lvert Y \rvert$ edges between them. A *decomposition* of $K_n$ into bicliques is a list $(X_1, Y_1), \dots, (X_m, Y_m)$ such that each edge of $K_n$ is in exactly one of them. @fig:ldim-graham-pollak shows two decompositions of $K_5$.

::: figure fig:ldim-graham-pollak {fig=d7-ldim-graham-pollak width=1}
Two decompositions of $K_5$ into four bicliques. Each picture shows one biclique in color, and the four pictures of a row together have every edge once. Top: four stars with $4, 3, 2, 1$ edges. Bottom: $K_{2,3}$ between $\{1, 2\}$ and $\{3, 4, 5\}$, the edge $12$, the star from 3 to $\{4, 5\}$, and the edge $45$. The second one starts with a larger piece, but it does not save a piece.
:::

So a complete graph has different decompositions. A set $V$ with $n \ge 2$ vertices can be cut into two parts by one biclique, and then each part can be cut again. This always gives $n - 1$ pieces, because each cut raises the number of parts by one, from 1 to $n$. There are other decompositions too, that do not come from cuts.

::: example ex:ldim-k4 (Three stars, not from cuts)
Take the vertices $1, 2, 3, 4$ and three stars with two edges each: from 1 to $\{2, 3\}$, from 2 to $\{3, 4\}$, and from 4 to $\{1, 3\}$. They have the edges $12, 13$, then $23, 24$, then $14, 34$. Each of the six edges of $K_4$ occurs once. No star contains all edges between two parts of $\{1, 2, 3, 4\}$, so this decomposition does not start with a cut. It also has $3 = n - 1$ pieces.
:::

::: theorem thm:ldim-graham-pollak (Graham-Pollak)
Let $n \ge 2$. A decomposition of $K_n$ into bicliques has at least $n - 1$ members, and a decomposition with exactly $n - 1$ members exists.
:::

This is the **Graham-Pollak theorem** [@grahampollak1971]. The following proof is due to Tverberg [@tverberg1982]. It writes the graph as a quadratic polynomial.

::: proof
The stars above give $n - 1$ members. For the lower bound, let $(X_1, Y_1), \dots, (X_m, Y_m)$ be a decomposition of $K_n$ with the vertices $1, \dots, n$. Give each vertex $i$ a real number $x_i$. Each pair $i < j$ is in exactly one biclique, so

$$ \sum_{i < j} x_i x_j = \sum_{k=1}^{m} \Bigl( \sum_{i \in X_k} x_i \Bigr) \Bigl( \sum_{j \in Y_k} x_j \Bigr) \quad \text{for all } x \in \mathbb{R}^n . $$ {#eq:ldim-tverberg}

Suppose that $m \le n - 2$. Look at the linear equations

$$ \sum_{i \in X_k} x_i = 0 \quad (k = 1, \dots, m), \qquad x_1 + \dots + x_n = 0 . $$

These are $m + 1 \le n - 1$ equations with $n$ unknowns, and the right sides are 0. By @cor:more-unknowns there is a real solution $x \ne 0$. For this $x$ the right side of @eq:ldim-tverberg is 0. So

$$ 0 = \Bigl( \sum_i x_i \Bigr)^2 = \sum_i x_i^2 + 2 \sum_{i < j} x_i x_j = \sum_i x_i^2 . $$

A sum of squares of real numbers is 0 only if all of them are 0. This contradicts $x \ne 0$. So $m \ge n - 1$.
:::

The proof counts equations, so one equation for each biclique is enough. It uses only the side $X_k$. The last step needs an ordered field: over $\mathbb{F}_2$ a nonzero vector can have $\sum x_i^2 = 0$.

::: pitfall pit:ldim-odd-cover (Exactly once is needed)
Suppose that each edge must be in an odd number of bicliques, not in exactly one. Then @eq:ldim-tverberg holds only modulo 2, and the bound $n - 1$ fails. The eight vertices of $K_8$ can be covered in this way by 4 bicliques, as @exr:ldim-odd-cover shows. If each edge must be in at least one biclique, then $\lceil \log_2 n \rceil$ of them are enough. Write the vertices as words of 0 and 1, and let the biclique $k$ join the words that differ at place $k$.
:::

The statement has only whole numbers in it, but the short proofs known to us all use linear algebra. Graham and Pollak came to the question from telephone networks. They wanted to give each vertex of a graph an address, such that the distance of two vertices can be read from the two addresses. For $K_n$ such addresses with $m$ letters are the same thing as $m$ bicliques.

The matrix form of the proof is useful too. Let $A$ be the matrix with a 1 for each pair $i \ne j$ and 0 on the diagonal, so $A = J - I$. Each biclique $k$ gives a matrix $B_k$ with a 1 at $(i, j)$ if $i \in X_k$ and $j \in Y_k$. It has rank 1. We have $A = \sum_k (B_k + B_k^{\mathsf T})$, a sum of $2m$ matrices of rank 1. This gives only $2m \ge \operatorname{rank} A = n$, so $m \ge n/2$. The missing factor 2 comes from the squares. In terms of eigenvalues, $A$ has the eigenvalue $-1$ with multiplicity $n - 1$, and each matrix $B_k + B_k^{\mathsf T}$ has only one negative eigenvalue. The eigenvalue form is the one that extends to other graphs.

::: check chk:ldim-graham-pollak
1. In the proof, why do we add the equation $x_1 + \dots + x_n = 0$?
2. A decomposition of $K_{10}$ starts with a biclique with 5 vertices on each side. How many pieces must it have in total, at least?
3. Give a nonzero vector $x \in \mathbb{F}_2^3$ with $\sum_i x_i = 0$ and $\sum_i x_i^2 = 0$.
:::
