---
title: Chains and search trees
---

## The order of a matrix product

The product of a $p \times q$ matrix and a $q \times r$ matrix by the school method takes $pqr$ multiplications of numbers. Matrix multiplication is associative, so a product $A_1 A_2 \cdots A_n$ has the same value for every placement of the brackets, but the cost can differ widely. Let $A_i$ be a $d_{i-1} \times d_i$ matrix. For $d = (10, 100, 5, 50)$, the order $(A_1 A_2) A_3$ costs $10 \cdot 100 \cdot 5 + 10 \cdot 5 \cdot 50 = 7500$, and $A_1 (A_2 A_3)$ costs $100 \cdot 5 \cdot 50 + 10 \cdot 100 \cdot 50 = 75000$, ten times as much.

The problem of the **matrix chain order** asks for a placement of brackets with the least total cost. A placement of brackets is a full binary tree with the leaves $A_1, \dots, A_n$ in order. By D1 there are $C_{n-1}$ such trees, where $C_k$ is the Catalan number (@def:catalan-number, @thm:catalan-formula). Since $C_{n-1}$ grows like $4^n / n^{3/2}$, a search through all trees is hopeless for large $n$. The root of the tree is the last product, $(A_1 \cdots A_k)(A_{k+1} \cdots A_n)$ for some $k$, and the two subtrees are orders for the two parts. This is the same split that gives the recurrence of the Catalan numbers, and here the subproblems are the intervals $i \le j$.

::: proposition prop:dyp-matrix-chain (The recurrence for matrix chains) {lean="none: this library has not stated the cost of a parenthesization of a matrix chain yet"}
Let $m(i, j)$ be the least cost of the product $A_i \cdots A_j$. Then $m(i, i) = 0$, and for $i < j$,
$$
m(i, j) = \min_{i \le k < j} \bigl(m(i, k) + m(k + 1, j) + d_{i-1} d_k d_j\bigr).
$$
The table of all $m(i, j)$ takes $O(n^3)$ steps and $O(n^2)$ space.
:::

::: proof
A product of $A_i \cdots A_j$ with $i < j$ ends with one multiplication of the products $A_i \cdots A_k$ and $A_{k+1} \cdots A_j$, for some $k$. These are a $d_{i-1} \times d_k$ and a $d_k \times d_j$ matrix, so the last step costs $d_{i-1} d_k d_j$. The rest of the cost is that of the two subtrees, at least $m(i, k) + m(k+1, j)$, and both bounds are reached by optimal subtrees. There are $O(n^2)$ pairs $(i, j)$ and each tries $O(n)$ values of $k$. The pairs must be computed in order of increasing $j - i$, since $m(i, j)$ uses only shorter intervals.
:::

::: algorithm alg:dyp-matrix-chain (Matrix chain order)
Input: the sizes $d_0, d_1, \dots, d_n$.

1. set $m(i, i) = 0$ for $i = 1, \dots, n$
2. for $\ell = 2, \dots, n$, for $i = 1, \dots, n - \ell + 1$:
3. $\quad$ set $j = i + \ell - 1$, compute $m(i, j)$ by @prop:dyp-matrix-chain, and let $s(i, j)$ be a $k$ that gives the minimum
4. return $m(1, n)$, and the order: split $A_1 \cdots A_n$ at $s(1, n)$, and split each part in the same way
:::

```go file=examples/D12/dynprog/chain.go region=matrix-chain
for l := 2; l <= n; l++ { // the length of the chain
    for i := 1; i+l-1 <= n; i++ {
        j := i + l - 1
        m[i][j] = -1
        for k := i; k < j; k++ { // split as (A_i ... A_k)(A_k+1 ... A_j)
            q := m[i][k] + m[k+1][j] + d[i-1]*d[k]*d[j]
            if m[i][j] < 0 || q < m[i][j] {
                m[i][j], s[i][j] = q, k
            }
        }
    }
}
```

@fig:dyp-matrix-chain shows the table for six matrices with $d = (20, 5, 40, 10, 30, 5, 15)$. The first row is $0, 4000, 3000, 6500, 4250, 5625$, so the best cost is 5625, for the order $A_1(((A_2 A_3)(A_4 A_5))A_6)$. The product from left to right costs 22500, and the worst order costs 51250.

::: figure fig:dyp-matrix-chain {fig=d12-dyp-matrix-chain width=0.95}
The cost table $m(i, j)$ for six matrices with $d = (20, 5, 40, 10, 30, 5, 15)$, and the tree of the best order. The cells of the subtrees of the best tree are in the accent colour. Each inner node of the tree is one product, labelled with its cost.
:::

## Optimal binary search trees

A binary search tree on the keys $1 < 2 < \dots < n$ (@def:dst-bst) finds key $k$ after as many comparisons as the depth of $k$, with the root at depth 1. If key $k$ is searched with the probability $p_k$, then the expected number of comparisons is
$$
\operatorname{cost}(T) = \sum_{k=1}^{n} p_k \operatorname{depth}_T(k).
$$
An **optimal binary search tree** for $p_1, \dots, p_n$ is a binary search tree of least cost. The balanced tree is not always optimal. For three keys with $p = (0.5, 0.1, 0.4)$, the tree with the root 2 costs $0.1 + 2 \cdot 0.9 = 1.9$. The tree with the root 1, then 3, then 2, costs $0.5 + 2 \cdot 0.4 + 3 \cdot 0.1 = 1.6$, and this is the least cost.

The subproblems are again the intervals. Let $e(i, j)$ be the least cost of a tree on the keys $i, \dots, j$ with the weights $p_i, \dots, p_j$, let $e(i, i - 1) = 0$ for the empty tree, and let $w(i, j) = p_i + \dots + p_j$.

::: theorem thm:dyp-optimal-bst (Optimal binary search trees) {lean="none: this library has not stated the expected cost of a search in a binary search tree yet"}
For $1 \le i \le j \le n$,
$$
e(i, j) = w(i, j) + \min_{i \le r \le j} \bigl(e(i, r - 1) + e(r + 1, j)\bigr).
$$
So @alg:dyp-optimal-bst finds an optimal binary search tree in $O(n^3)$ steps.
:::

::: proof
A search tree on $i, \dots, j$ has a root $r$, and by the search order its left subtree holds the keys $i, \dots, r - 1$ and its right subtree the keys $r + 1, \dots, j$. Each key in a subtree has a depth one more in the whole tree than in the subtree. So the cost of the tree is $p_r + \operatorname{cost}(L) + w(i, r-1) + \operatorname{cost}(R) + w(r+1, j)$, which is $w(i, j) + \operatorname{cost}(L) + \operatorname{cost}(R)$. For a fixed root, this is least when $L$ and $R$ are optimal, and each pair of search trees on the two intervals gives a search tree with the root $r$. The minimum over $r$ is then $e(i, j)$. There are $O(n^2)$ intervals, with $O(n)$ roots each.
:::

::: algorithm alg:dyp-optimal-bst (Optimal binary search tree)
Input: the weights $p_1, \dots, p_n \ge 0$.

1. set $e(i, i - 1) = 0$ and $w(i, i - 1) = 0$ for $i = 1, \dots, n + 1$
2. for $\ell = 1, \dots, n$, for $i = 1, \dots, n - \ell + 1$:
3. $\quad$ set $j = i + \ell - 1$ and $w(i, j) = w(i, j - 1) + p_j$
4. $\quad$ compute $e(i, j)$ by @thm:dyp-optimal-bst, and let $\rho(i, j)$ be a root $r$ that gives the minimum
5. return $e(1, n)$, and the tree with the root $\rho(1, n)$ and the subtrees built in the same way
:::

```go file=examples/D12/dynprog/chain.go region=optimal-bst
for l := 1; l <= n; l++ {
    for i := 1; i+l-1 <= n; i++ {
        j := i + l - 1
        w[i][j] = w[i][j-1] + p[j]
        e[i][j] = -1
        for r := i; r <= j; r++ { // the root r: each key goes one level deeper
            q := e[i][r-1] + e[r+1][j] + w[i][j]
            if e[i][j] < 0 || q < e[i][j] {
                e[i][j] = q
            }
        }
    }
}
```

Knuth studied this problem with weights also for the searches that fail, between two keys. The same recurrence holds with these weights added to $w(i, j)$. He proved that the roots can be chosen so that $\rho(i, j - 1) \le \rho(i, j) \le \rho(i + 1, j)$. Then step 4 tries only the roots between these two bounds. Across one value of $\ell$ the ranges add up to $O(n)$, so the whole table takes $O(n^2)$ steps [@knuth1971].

::: check chk:dyp-chains
1. Find the best order and its cost for $d = (5, 10, 3, 12, 5)$.
2. How many orders does a chain of six matrices have?
3. Find an optimal search tree for the weights $p = (0.2, 0.2, 0.6)$.
:::
