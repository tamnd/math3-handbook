---
title: The elimination tree
---

A program needs the pattern of whole rows and columns of $L$, found fast, and an order of the work. Both come from one tree.

::: definition def:spm-elimination-tree (Elimination tree)
Let $A = LL^{\mathsf T}$. For each column $j$ with a nonzero below the diagonal, the parent of $j$ is

$$\operatorname{parent}(j) = \min \{ i > j : l_{ij} \ne 0 \}.$$

A column with no nonzero below the diagonal is a root. The **elimination tree** of $A$ is the graph on the vertices $1, \dots, n$ with an edge from each $j$ to its parent.
:::

::: lean def:spm-elimination-tree
:::

Since $\operatorname{parent}(j) > j$, the elimination tree is a forest. If $G(A)$ is connected, take a path from $j < n$ to $n$. Its first vertex $i > j$ gives a fill path from $j$ to $i$, so $j$ has a parent, and the tree has the root $n$. The vertices on the way from $j$ up to the root, $j$ included, are the ancestors of $j$.

Example: @fig:spm-etree shows the trees of the $3 \times 3$ grid in two orders. In (b) the parents of $1, \dots, 8$ are $3, 3, 7, 6, 6, 7, 8, 9$.

::: figure fig:spm-etree {fig=c3-spm-etree width=0.95}
The elimination trees of the $3 \times 3$ grid in two orders. (a) In the natural order the tree is the path $1, 2, \dots, 9$, and $L$ has 29 nonzeros. (b) In a nested dissection order the middle column comes last (7, 8, 9 from the top), after the middle points 3 and 6 of the two sides. The tree has 5 levels instead of 9, and $L$ has 26 nonzeros.
:::

## The structure of the rows

::: lemma lem:spm-etree-climb (Climbing the tree) {lean="none: the statement is about the structure of L with no cancellation, the assumption of thm:spm-fill-path, which the text leaves informal"}
Let $i > j$ with $l_{ij} \ne 0$, and let $p = \operatorname{parent}(j)$. Then $p \le i$, and if $p < i$ then $l_{ip} \ne 0$.
:::

::: proof
$p \le i$ by the definition of the parent. Let $p < i$. Both $i$ and $p$ are neighbours of $j$ in $G_{j-1}$, so step $j$ joins them. The steps $j + 1, \dots, p - 1$ remove no edge between $i$ and $p$. So $\{i, p\}$ is an edge of $G_{p-1}$, which means $l_{ip} \ne 0$.
:::

::: corollary cor:spm-etree-ancestor (Nonzeros lie on the way up) {lean="none: it follows from lem:spm-etree-climb, which is also not stated"}
If $l_{ij} \ne 0$ for $i > j$, then $i$ is an ancestor of $j$.
:::

::: proof
Let $p_0 = j$ and $p_{s+1} = \operatorname{parent}(p_s)$. By @lem:spm-etree-climb, while $p_s < i$ we have $l_{i p_s} \ne 0$ and $p_{s+1} \le i$. The numbers $p_s$ increase and stay at most $i$, so they reach $i$.
:::

::: theorem thm:spm-etree-rows (The rows of L are subtrees) {lean="none: the proof uses the fill path theorem and the climbing lemma, thm:spm-fill-path and lem:spm-etree-climb, which are also not stated"}
Let $i$ be a row. The columns $j \le i$ with $l_{ij} \ne 0$ are $i$ and the vertices on the paths in the elimination tree from each $k < i$ with $a_{ik} \ne 0$ up to $i$. They form a subtree with the root $i$.
:::

::: proof
Let $a_{ik} \ne 0$ with $k < i$. Then $l_{ik} \ne 0$, and $i$ is an ancestor of $k$ by @cor:spm-etree-ancestor. By @lem:spm-etree-climb, applied to $k$, its parent, and so on, row $i$ has a nonzero in each column on the path from $k$ up to $i$.

Next, suppose $G(A)$ has a path $k = w_0, w_1, \dots, w_r = j$ with $w_s < j$ for $s < r$. We show by induction on $r$ that $j$ is an ancestor of $k$. For $r = 1$, $l_{jk} \ne 0$, and @cor:spm-etree-ancestor applies. For $r \ge 2$, let $m$ be the largest of $w_0, \dots, w_{r-1}$. The part from $m$ to $j$ is a fill path, so $j$ is an ancestor of $m$. If $m \ne k$, the part from $k$ to $m$ is a shorter path of the same kind, so $m$ is an ancestor of $k$.

Now let $l_{ij} \ne 0$ with $j < i$. By @thm:spm-fill-path there is a path $i, v_1, \dots, v_t = j$ with $v_s < j$ for $s < t$. Then $k = v_1$ has $a_{ik} \ne 0$, and $j$ is an ancestor of $k$ by the step above. Also $i$ is an ancestor of $j$. So $j$ is on the path from $k$ up to $i$.
:::

We call this set the row subtree of $i$. To find it, climb the tree from each $k$ with $a_{ik} \ne 0$ until you reach $i$ or a marked vertex. Example: in @fig:spm-etree (b), row 9 of $A$ has nonzeros in the columns 2, 5 and 8. The paths $2, 3, 7, 8, 9$ and $5, 6, 7, 8, 9$ give row 9 of $L$ its 7 nonzeros.

## Finding the tree

Liu's algorithm finds the tree from the pattern of $A$, row by row [@liu1990]. The tree of the first $i - 1$ vertices is part of the tree of $A$. By @thm:spm-etree-rows, the path from a neighbour $k < i$ of $i$ goes up to the root of its tree in this forest, and this root gets the parent $i$. A second array `anc` of shortcuts makes the climbs short.

::: algorithm alg:spm-etree (Elimination tree, Liu's algorithm with path compression)
1. for $i = 1, \dots, n$
2. | $\mathrm{parent}(i) \leftarrow 0$, $\mathrm{anc}(i) \leftarrow 0$
3. | for each $k < i$ with $a_{ik} \ne 0$
4. | | $r \leftarrow k$
5. | | while $r \ne 0$ and $r < i$
6. | | | $t \leftarrow \mathrm{anc}(r)$, $\mathrm{anc}(r) \leftarrow i$
7. | | | if $t = 0$ then $\mathrm{parent}(r) \leftarrow i$
8. | | | $r \leftarrow t$
:::

Here 0 means "none". In the program the vertices count from 0, and $-1$ means none.

```go file=examples/C3/sparse/sparse.go region=etree
for i := 0; i < n; i++ {
    parent[i], anc[i] = -1, -1
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        for r := A.Col[p]; r != -1 && r < i; {
            next := anc[r]
            anc[r] = i
            if next == -1 {
                parent[r] = i
            }
            r = next
        }
    }
}
```

The time is $O(\operatorname{nnz}(A) \log n)$, and in practice it is close to $\operatorname{nnz}(A)$ [@liu1990].

## Symbolic factorization

A sparse Cholesky program runs in two phases. The **symbolic factorization** finds the structure of $L$ from the pattern of $A$, and allocates the storage. The numeric factorization then computes the values. For many systems with one pattern, the symbolic phase runs once.

::: proposition prop:spm-symbolic (Columns from the children) {lean="none: the structure of L is the symbolic structure with no cancellation, which the text leaves informal, and the count of operations has no model in Lean"}
For each column $j$, the structure of column $j$ of $L$ below the diagonal is

$$\{ i > j : a_{ij} \ne 0 \} \cup \bigcup_{c :\, \operatorname{parent}(c) = j} \{ i > j : l_{ic} \ne 0 \}.$$

So the structure of $L$ can be found in $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ operations.
:::

::: proof
If $c$ is a child of $j$ and $l_{ic} \ne 0$ with $i > j$, then @lem:spm-etree-climb gives $l_{ij} \ne 0$. Conversely, let $l_{ij} \ne 0$ with $i > j$ and $a_{ij} = 0$. By @thm:spm-etree-rows, $j$ lies on the path from some $k \ne j$ with $a_{ik} \ne 0$ up to $i$. The vertex before $j$ on it is a child $c$ with $l_{ic} \ne 0$. Each list of a child is read once, by its parent.
:::

::: algorithm alg:spm-symbolic (Column counts of the factor)
1. find the elimination tree by @alg:spm-etree
2. for $j = 1, \dots, n$
3. | $S_j \leftarrow \{ i > j : a_{ij} \ne 0 \}$
4. | for each child $c$ of $j$: $S_j \leftarrow S_j \cup (S_c \setminus \{j\})$, and free $S_c$
5. | $c_j \leftarrow \lvert S_j \rvert + 1$
:::

Faster methods find the counts in time close to $\operatorname{nnz}(A)$ [@davis2006, Chapter 4].

## The tree as a schedule

Column $j$ of $L$ needs only the columns $t < j$ with $l_{jt} \ne 0$, which are descendants of $j$. So disjoint subtrees can be computed at the same time, and the height of the tree bounds the number of parallel steps. On the $30 \times 30$ grid the natural order and reverse Cuthill-McKee give a path of 900 levels. Minimum degree gives 109 levels, and nested dissection 82.

## Up-looking Cholesky

Write the leading block of order $k$ as

$$\begin{pmatrix} A_{11} & a_{12} \\ a_{12}^{\mathsf T} & a_{kk} \end{pmatrix} = \begin{pmatrix} L_{11} & 0 \\ \ell_{12}^{\mathsf T} & l_{kk} \end{pmatrix} \begin{pmatrix} L_{11}^{\mathsf T} & \ell_{12} \\ 0 & l_{kk} \end{pmatrix}.$$

Then $L_{11} \ell_{12} = a_{12}$ and $l_{kk} = \sqrt{a_{kk} - \ell_{12}^{\mathsf T} \ell_{12}}$. The pattern of $\ell_{12}$ is the row subtree of $k$, and the program solves only for these unknowns.

::: algorithm alg:spm-sparse-cholesky (Up-looking sparse Cholesky)
1. for $k = 1, \dots, n$
2. | $S \leftarrow$ the vertices on the paths from each $j < k$ with $a_{kj} \ne 0$ up to $k$, without $k$
3. | $x_j \leftarrow a_{kj}$ for $j \in S$
4. | $d \leftarrow a_{kk}$
5. | for $j \in S$ in increasing order
6. | | $l_{kj} \leftarrow x_j / l_{jj}$, $d \leftarrow d - l_{kj}^{2}$
7. | | for each $i$ with $j < i < k$ and $l_{ij} \ne 0$: $x_i \leftarrow x_i - l_{ij} l_{kj}$
8. | $l_{kk} \leftarrow \sqrt{d}$
:::

```go file=examples/C3/sparse/sparse.go region=sparse-cholesky
for k := 0; k < n; k++ {
    // the pattern of row k: climb the tree from each a_ik, i < k
    mark[k] = k
    s := []int{}
    d := 0.0
    for p := A.RowPtr[k]; p < A.RowPtr[k+1]; p++ {
        i := A.Col[p]
        if i > k {
            continue
        }
        if i == k {
            d = A.Val[p]
            continue
        }
        x[i] = A.Val[p]
        for ; mark[i] != k; i = parent[i] {
            mark[i] = k
            s = append(s, i)
        }
    }
    sort.Ints(s) // children come before their parents
    // solve with the rows above for row k of L
    for _, j := range s {
        lkj := x[j] / vals[j][0]
        x[j] = 0
        for q := 1; q < len(cols[j]); q++ {
            x[cols[j][q]] -= vals[j][q] * lkj
        }
        d -= lkj * lkj
        cols[j] = append(cols[j], k)
        vals[j] = append(vals[j], lkj)
    }
    if d <= 0 {
        return nil, ErrNotPositive
    }
    cols[k] = append(cols[k], k)
    vals[k] = append(vals[k], math.Sqrt(d))
}
```

The program stores $L$ by columns, and row $k$ adds one entry at the end of each column $j \in S$.

::: check chk:spm-etree
1. What is the elimination tree of a diagonal matrix?
2. In @fig:spm-etree (b), which entries does row 8 of $L$ have?
3. A tree has height 12 and 1,000 vertices. With unlimited processors, how many steps does the factorization need at least, if each column takes one step?
:::
