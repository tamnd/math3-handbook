---
title: Perfect matchings by determinants
---

Now we use polynomial identity testing on a problem from graph theory. Let $G$ be a [[bipartite-graph|bipartite graph]] with the left vertices $u_1, \dots, u_n$ and the right vertices $v_1, \dots, v_n$. A [[perfect-matching|perfect matching]] of $G$ is a set of $n$ edges that covers each vertex once. It is the same as a permutation $\sigma$ of $\{1, \dots, n\}$ such that $u_i v_{\sigma(i)}$ is an edge for each $i$. We ask whether $G$ has one.

## The Edmonds matrix

::: definition def:fing-edmonds-matrix (Edmonds matrix) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Take a variable $x_{ij}$ for each edge $u_i v_j$ of $G$. The **Edmonds matrix** $E(G)$ is the $n \times n$ matrix with the entry $x_{ij}$ at $(i, j)$ if $u_i v_j$ is an edge, and $0$ otherwise.
:::

::: proposition prop:fing-edmonds (Edmonds' theorem) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $F$ be a field, and read $\det E(G)$ as a polynomial in $F[x_{ij}]$. Then $\det E(G)$ is not the zero polynomial if and only if $G$ has a perfect matching. Each perfect matching $\sigma$ gives the monomial $x_{1\sigma(1)} \cdots x_{n\sigma(n)}$ with the coefficient $\operatorname{sgn}(\sigma)$.
:::

::: proof
By the formula of Leibniz (@eq:det-formula),
$$ \det E(G) = \sum_{\sigma} \operatorname{sgn}(\sigma) \, E_{1\sigma(1)} E_{2\sigma(2)} \cdots E_{n\sigma(n)} , $$
where $\sigma$ runs over all permutations of $\{1, \dots, n\}$. The product for $\sigma$ is not $0$ exactly when every $u_i v_{\sigma(i)}$ is an edge, that is, when $\sigma$ is a perfect matching. Then the product is the monomial $x_{1\sigma(1)} \cdots x_{n\sigma(n)}$. This monomial determines $\sigma$, since its variable with first index $i$ is $x_{i\sigma(i)}$. So different perfect matchings give different monomials, and no two terms of the sum cancel. Each term has the coefficient $\pm 1$, which is not $0$ in any field. Hence the polynomial is the sum of one monomial with coefficient $\pm 1$ for each perfect matching. It is zero if and only if there is no perfect matching.
:::

The polynomial $\det E(G)$ can have $n!$ terms, so we do not expand it. We test it as in @sec:fing-pit. Let $p$ be a prime. Choose a value for each variable $x_{ij}$, independently and uniformly from $\mathbb{F}_p$, and compute the determinant of the numeric matrix modulo $p$ by Gaussian elimination. This takes $O(n^3)$ operations in $\mathbb{F}_p$. If the result is not $0$, the graph has a perfect matching. If $G$ has a perfect matching, then $\det E(G)$ is a nonzero polynomial of degree $n$. By @thm:gmx-schwartz-zippel the result is $0$ with probability at most $n/p$. So with $p > 2n$ the test is a Monte Carlo algorithm with one-sided error at most $\frac{1}{2}$.

::: example ex:fing-edmonds-k33 (Three by three with one edge missing)
Let $G$ be $K_{3,3}$ without the edge $u_1 v_1$. Its Edmonds matrix and its determinant are
$$ E(G) = \begin{pmatrix} 0 & x_{12} & x_{13} \\ x_{21} & x_{22} & x_{23} \\ x_{31} & x_{32} & x_{33} \end{pmatrix}, $$
$$ \det E(G) = -x_{12}x_{21}x_{33} + x_{12}x_{23}x_{31} + x_{13}x_{21}x_{32} - x_{13}x_{22}x_{31} . $$
The four terms are the four perfect matchings, the permutations with $\sigma(1) \ne 1$. The signs come from $\operatorname{sgn}(213) = -1$, $\operatorname{sgn}(231) = 1$, $\operatorname{sgn}(312) = 1$ and $\operatorname{sgn}(321) = -1$. At the values $x_{12} = 2$, $x_{13} = 3$, $x_{21} = 4$, $x_{22} = 5$, $x_{23} = 6$, $x_{31} = 7$, $x_{32} = 8$, $x_{33} = 9$ the determinant is $-72 + 84 + 96 - 105 = 3$. This is not $0$, so the test proves that $G$ has a perfect matching. @fig:fing-edmonds shows the graph and its matrix.
:::

::: figure fig:fing-edmonds {fig=d15-fing-edmonds width=0.85}
Left: the graph $K_{3,3}$ without the edge $u_1 v_1$, with the left vertices $u_1, u_2, u_3$ on top and the right vertices $v_1, v_2, v_3$ below. Right: its Edmonds matrix, with the variable $x_{ij}$ in the cell $(i, j)$ for each edge and $0$ in the cell $(1, 1)$.
:::

::: pitfall pit:fing-all-ones (All values equal to 1)
With all values $1$, the matrix $E(G)$ becomes the $0$-$1$ matrix of the edges. Its determinant counts the perfect matchings with signs, and the signs can cancel. In @ex:fing-edmonds-k33 it is $-1 + 1 + 1 - 1 = 0$, although $G$ has four perfect matchings. The values must be random, or at least chosen so that no polynomial of this kind vanishes there.
:::

The random test errs in one direction only. Take $n = 3$, join $u_1$ and $u_2$ only to $v_1$, and join $u_3$ to $v_1$, $v_2$ and $v_3$. The two vertices $u_1$ and $u_2$ have one neighbour together, so the graph has no perfect matching. In @eq:det-formula every term needs $\sigma(1) = 1$ and $\sigma(2) = 1$, which no permutation gives. So $\det E(G)$ is the zero polynomial, the determinant is $0$ for all values, and the test always answers correctly that there is no perfect matching.

## The link with the Tutte matrix

D3 Chapter 10 proves the same test for all graphs, with the Tutte matrix $T(G)$ (@def:gmx-tutte-matrix and @thm:gmx-tutte-matrix). Its random version is @cor:gmx-random-matching-test. For a bipartite graph the two matrices agree. Number the vertices $u_1, \dots, u_n, v_1, \dots, v_n$ as $1, \dots, 2n$, and write $x_{ij}$ for the variable of the edge $u_i v_j$. Then
$$ T(G) = \begin{pmatrix} 0 & E(G) \\ -E(G)^{\mathsf T} & 0 \end{pmatrix} . $$
We move the last $n$ columns to the front, one after the other, past the first $n$ columns. This takes $n^2$ swaps of two columns, and it gives a block diagonal matrix. So $\det T(G) = (-1)^{n^2} \det E(G) \cdot \det(-E(G)^{\mathsf T}) = (-1)^{n^2 + n} (\det E(G))^2 = (\det E(G))^2$. The Edmonds matrix is half the size, and its determinant has half the degree. On the $2n$ vertices, @cor:gmx-random-matching-test gives the bound $2n/p$. By the formula, the Tutte test gives $0$ exactly when the Edmonds test gives $0$, so the bound $n/p$ holds for both.

The test decides whether a perfect matching exists. It does not find one. A sequential program finds one with at most $n^2$ such tests: delete the edges one at a time, and keep each deletion if the test still says yes. The next two sections find a matching with all tests at once.

::: check chk:fing-matching-test

1. Write the Edmonds matrix of $K_{2,2}$ and its determinant. For which values of the four variables is the determinant $0$?
2. For $n = 100$ and $p = 1000003$, bound the probability that the random test misses a perfect matching.
3. Which step of the proof of @prop:fing-edmonds fails if two permutations could give the same monomial?
:::
