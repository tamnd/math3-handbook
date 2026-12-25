---
title: The matrix-tree theorem
---

D1 stated without proof that the number of spanning trees of a graph is a minor of its Laplacian matrix (@thm:tree-matrix-tree). The proof needs a formula for the determinant of a product of two rectangular matrices.

## The Cauchy-Binet formula

Let $M$ be a $k \times m$ matrix and $N$ an $m \times k$ matrix. Then $MN$ is square of size $k$. For a set $S \subseteq \{1, \dots, m\}$ with $|S| = k$, let $M_S$ be the square matrix of the columns of $M$ in $S$, and $N^S$ the square matrix of the rows of $N$ in $S$, each in increasing order. The **Cauchy-Binet formula** writes $\det(MN)$ through these minors.

::: theorem thm:gmx-cauchy-binet (The Cauchy-Binet formula) {lean="none: the Cauchy-Binet formula is not in Mathlib; the proof is long"}
Let $M$ be a $k \times m$ matrix and $N$ an $m \times k$ matrix. Then
$$ \det(MN) = \sum_{S} \det(M_S) \det(N^S) , $$ {#eq:gmx-cauchy-binet}
where the sum is over the sets $S \subseteq \{1, \dots, m\}$ of size $k$. If $k > m$, the sum is empty and $\det(MN) = 0$.
:::

::: proof
By the formula over permutations (@thm:det-formula),
$$ \det(MN) = \sum_{\sigma} \operatorname{sgn}\sigma \prod_{i=1}^{k} \sum_{j=1}^{m} M_{ij} N_{j\sigma(i)} = \sum_{f} \Big( \prod_{i=1}^{k} M_{i f(i)} \Big) \sum_{\sigma} \operatorname{sgn}\sigma \prod_{i=1}^{k} N_{f(i)\sigma(i)} , $$
where $f$ runs over all maps from $\{1, \dots, k\}$ to $\{1, \dots, m\}$. The inner sum is the determinant of the matrix with the rows $f(1), \dots, f(k)$ of $N$. If $f$ is not injective, this matrix has two equal rows and its determinant is 0. An injective $f$ with image $S = \{s_1 < \dots < s_k\}$ is $f(i) = s_{\pi(i)}$ for one permutation $\pi$, and the inner sum is $\operatorname{sgn}\pi \det(N^S)$. For a fixed $S$, the sum of $\operatorname{sgn}\pi \prod_i M_{i s_{\pi(i)}}$ over all $\pi$ is $\det(M_S)$. This gives @eq:gmx-cauchy-binet. If $k > m$, no map is injective, and both sides are 0.
:::

For $k = m$ the formula is the product rule $\det(MN) = \det M \det N$ (@thm:det-product).

## Minors of the incidence matrix

In this section and the next, a graph may have multiple edges, but no loops. Then $a_{ij}$ is the number of edges that join $i$ and $j$, and the proof of $L = B^{\mathsf T}B$ in A1 works without change. Fix a direction on each edge, and let $B$ be the incidence matrix. For a vertex $v$, let $B_v$ be $B$ with the column of $v$ deleted. For a set $F$ of $n - 1$ edges, let $B_v[F]$ be the square matrix of the rows of $B_v$ in $F$.

::: proposition prop:gmx-incidence-minors (The minors of the incidence matrix) {lean="none: needs the minors of the incidence matrix and spanning trees; the proof is long"}
Let $F$ be a set of $n - 1$ edges of $G$. If $F$ is the edge set of a spanning tree, then $\det B_v[F] = \pm 1$. Otherwise $\det B_v[F] = 0$.
:::

::: proof
Suppose that $F$ is not a spanning tree. Then the graph $(V, F)$ is not connected, since $n - 1$ edges that connect $n$ vertices form a tree (@thm:tree-characterizations). Let $C$ be a component of $(V, F)$ without $v$. Each edge of $F$ has both ends in $C$ or no end in $C$. So in each row of $B_v[F]$ the entries in the columns of $C$ add up to $1 - 1 = 0$ or to $0$. The sum of the columns of $C$ is the zero vector, and $\det B_v[F] = 0$.

Suppose that $F$ is a spanning tree $T$. We use induction on $n$; for $n = 1$ the matrix is empty and its determinant is 1. For $n \ge 2$ the tree has two leaves, so it has a leaf $u \ne v$. The column of $u$ in $B_v[F]$ has one nonzero entry, $\pm 1$, in the row of the edge $e$ at $u$. Expand along this column (@prop:cofactor-expansion). What remains is the matrix $B_v[F \setminus e]$ of the tree $T - u$, with the column of $u$ deleted. By induction its determinant is $\pm 1$.
:::

## The theorem

We write $\tau(G)$ for the **number of spanning trees** of $G$, as D1 did. Let $L_v$ be the Laplacian $L$ with the row and the column of $v$ deleted. The **matrix-tree theorem** of Kirchhoff [@kirchhoff1847] says that $\det L_v = \tau(G)$.

::: theorem thm:gmx-matrix-tree (The matrix-tree theorem) {lean="none: the matrix-tree theorem is not in Mathlib, and it rests on the Cauchy-Binet formula"}
Let $G$ be a graph, possibly with multiple edges, and let $L$ be its Laplacian matrix.

1. $\tau(G) = \det L_v$ for each vertex $v$.
2. Each cofactor of $L$ is equal to $\tau(G)$.
:::

::: proof
1. The entry $(i, j)$ of $B^{\mathsf T}B$ is the product of the columns $i$ and $j$ of $B$. So deleting the column $v$ from $B$ deletes the row and the column $v$ from $L$, and $L_v = B_v^{\mathsf T}B_v$. Apply @thm:gmx-cauchy-binet with $M = B_v^{\mathsf T}$ and $N = B_v$, with $k = n - 1$ and $m$ the number of edges. Here $M_F = B_v[F]^{\mathsf T}$ and $N^F = B_v[F]$, so
$$ \det L_v = \sum_{F} \det\big(B_v[F]\big)^2 . $$
By @prop:gmx-incidence-minors each term is 1 for a spanning tree and 0 otherwise. This proves D1's @thm:tree-matrix-tree.
2. If $G$ is not connected, then $L$ has rank at most $n - 2$ by @thm:laplacian-components. So every minor of size $n - 1$ is 0, and so is $\tau(G)$. If $G$ is connected, the null space of $L$ is spanned by $\mathbf{1}$. By @prop:adjugate, $L \operatorname{adj}L = (\operatorname{adj}L) L = (\det L)I = 0$. So every column of $\operatorname{adj}L$ lies in the null space of $L$, and so does every row, since $L$ is symmetric. A matrix whose rows and columns are all constant vectors has all its entries equal. The diagonal entries are the numbers $\det L_v = \tau(G)$.
:::

@fig:gmx-cauchy-binet shows the sum of the proof for the graph $K_4$ minus an edge.

::: figure fig:gmx-cauchy-binet {fig=d3-gmx-cauchy-binet width=0.8}
The ten sets of three edges of $K_4$ minus the edge $34$, the terms of the sum in the proof of @thm:gmx-matrix-tree. The eight spanning trees, in color, each add 1. The two sets in grey hold a triangle and miss a vertex; they add 0. So $\tau = 8$.
:::

The eigenvalues of $L$ give the same number.

::: theorem thm:gmx-laplacian-eigenvalues-trees (Trees from the Laplacian spectrum) {lean="none: rests on the matrix-tree theorem"}
Let $G$ have the Laplacian eigenvalues $0 = \mu_1 \le \mu_2 \le \dots \le \mu_n$. Then
$$ \tau(G) = \frac{1}{n}\, \mu_2 \mu_3 \cdots \mu_n . $$
:::

::: proof
By @prop:eig-charpoly-coefficients the coefficient of $x$ in $\det(xI - L)$ is $(-1)^{n-1} s_{n-1}$, where $s_{n-1}$ is the sum of the principal minors of size $n - 1$. These are the $n$ numbers $\det L_v$, so $s_{n-1} = n\,\tau(G)$. On the other hand $\det(xI - L) = x(x - \mu_2) \cdots (x - \mu_n)$, and the coefficient of $x$ is $(-1)^{n-1} \mu_2 \cdots \mu_n$.
:::

::: corollary cor:gmx-cayley-third (Cayley's formula again) {lean="none: rests on the matrix-tree theorem"}
$\tau(K_n) = n^{n-2}$.
:::

::: proof
$K_n$ is $(n-1)$-regular, so $\mu_i = n - 1 - \lambda_i$. By @prop:gmx-spectra-examples this is $0$ once and $n$ with multiplicity $n - 1$. So $\tau(K_n) = n^{n-1}/n$.
:::

D1 proved Cayley's formula by counting (@thm:cayley-formula). Here it comes from linear algebra. The cube $Q_d$ is $d$-regular, so its Laplacian eigenvalues are $2i$ with multiplicity $\binom{d}{i}$. Since $\sum_{i \ge 1} \binom{d}{i} = 2^d - 1$,
$$ \tau(Q_d) = \frac{1}{2^d} \prod_{i=1}^{d} (2i)^{\binom{d}{i}} = 2^{2^d - d - 1} \prod_{i=1}^{d} i^{\binom{d}{i}} . $$
For $d = 3$ this is $2^4 \cdot 2^3 \cdot 3 = 384$, the number in D1.

## Computing the number of trees

Gaussian elimination computes $\det L_v$ in about $n^3$ steps, but over the rationals its fractions grow. The method of E. H. Bareiss stays inside the integers. Step $k$ replaces each entry $m_{ij}$ with $i, j > k$ by $(m_{kk} m_{ij} - m_{ik} m_{kj})/p$, where $p$ is the pivot of step $k - 1$. The division is exact: after step $k$ the entry $m_{ij}$ is the minor of the original matrix with the rows $1, \dots, k, i$ and the columns $1, \dots, k, j$. This is an identity of Sylvester, which we use without proof. So no number is larger than a minor.

::: algorithm alg:gmx-tree-count (The number of spanning trees by fraction-free elimination)
Input: a graph $G$ with $n \ge 2$ vertices.

1. let $M$ be the Laplacian with the last row and column deleted, of size $n - 1$, and let $p = 1$
2. for $k = 1, \dots, n - 2$: if $m_{kk} = 0$, swap row $k$ with a later row that has a nonzero entry in column $k$, or output 0 if there is none; for all $i, j > k$ replace $m_{ij}$ by $(m_{kk} m_{ij} - m_{ik} m_{kj})/p$; let $p = m_{kk}$
3. output $m_{n-1, n-1}$, with its sign changed once for each swap
:::

The function `TreeCount` in `examples/D3/spectral` builds the matrix and calls `Det`, whose loop is this:

```go file=examples/D3/spectral/spectral.go region=bareiss
for k := 0; k < n-1; k++ {
    if m[k][k].Sign() == 0 { // swap in a row below with a nonzero entry in column k
        p := k + 1
        for p < n && m[p][k].Sign() == 0 {
            p++
        }
        if p == n {
            return new(big.Int)
        }
        m[k], m[p] = m[p], m[k]
        sign = -sign
    }
    for i := k + 1; i < n; i++ {
        for j := k + 1; j < n; j++ {
            // m[i][j] = (m[k][k] m[i][j] - m[i][k] m[k][j]) / prev, and prev divides exactly
            m[i][j].Mul(m[i][j], m[k][k])
            m[i][j].Sub(m[i][j], t.Mul(m[i][k], m[k][j]))
            m[i][j].Quo(m[i][j], prev)
        }
    }
    prev = m[k][k]
}
```

It works with `big.Int`, since $\tau(G)$ soon has more digits than a machine word holds. The tests compare it with Cayley's formula, with the formulas for $K_{p,q}$ and $Q_d$, and with a count of the acyclic sets of $n - 1$ edges in random graphs.

::: check chk:gmx-matrix-tree
1. The star $K_{1,3}$ has the Laplacian spectrum $0, 1, 1, 4$. What does @thm:gmx-laplacian-eigenvalues-trees give?
2. Use @thm:gmx-laplacian-eigenvalues-trees to show $\tau(G) = 0$ when $G$ is not connected.
3. Find $\tau(C_5)$ as $\det L_5$.
:::
