---
title: Computing with flags
---

## Lists of flags

The package `flags` lists the flags of a type, computes the averages of products, and checks certificates. It uses the rational numbers of `math/big`.

A flag is a graph on the vertices $0, \dots, n - 1$ in which the first $k$ vertices are the roots, in their order. Two such graphs are isomorphic flags if a permutation that fixes the first $k$ vertices sends one to the other. For at most 8 vertices we can try all these permutations. The function `Class` writes the pairs of vertices as bits of a number and returns the least number that occurs. Two flags are isomorphic exactly when they have the same class.

To list the flags of size $\ell$ we start with the type and add one vertex at a time, with any set of neighbors. This reaches every flag, since we can delete the nonroots of a flag one after the other, and the class $\mathcal{G}$ contains all induced subgraphs. With one root there are 6, 20, 90, 544 flags of size 3, 4, 5, 6 in the class of all graphs, and 5, 12, 35, 111 in the class of the triangle-free graphs.

## Averages of products

By @def:flga-average and @eq:flga-product the coefficient of a graph $L$ in $[\![ F_a \cdot F_b ]\!]_\sigma$ is a probability. We choose random roots and two random disjoint sets in $L$, and all these choices come from one random order of the vertices.

::: algorithm alg:flga-products (Averages of products)
*Input:* a type $\sigma$ of size $k$, the list $F_1, \dots, F_N$ of its flags of size $\ell$, and a graph $L$ with $m \ge 2\ell - k$ vertices.

1. Put $P_{ab} = 0$ for all $a, b$.
2. Do step 3 for each order $x_1, \dots, x_m$ of the vertices of $L$. The roots are $x_1, \dots, x_k$. The set $S_1$ contains the next $\ell - k$ vertices, and $S_2$ contains the $\ell - k$ vertices after them.
3. If the map $i \mapsto x_i$ of the roots gives the type $\sigma$, find the flags $F_a$ and $F_b$ that the roots span with $S_1$ and with $S_2$. Add 1 to $P_{ab}$.
4. After all orders divide each $P_{ab}$ by $m!$.

*Output:* the matrix $P$, where $P_{ab} = p([\![ F_a \cdot F_b ]\!]_\sigma; L)$.
:::

*Why this is right.* In a random order the first $k$ vertices are a random injective map, and $S_1, S_2$ are a random pair of disjoint sets of other vertices. So $P_{ab}$ is the probability that the roots span $\sigma$ and the two sets give $F_a$ and $F_b$. By @lem:flga-average and @eq:flga-chain-pairs this is the coefficient of $L$ in $[\![ F_a \cdot F_b ]\!]_\sigma$ when $L$ has $m$ vertices. For $m = 5$ there are only 120 orders.

```go file=examples/D7/flags/flags.go region=pairs
count := make([][]int64, len(list))
for a := range count {
    count[a] = make([]int64, len(list))
}
all := int64(0)
Permute(identity(g.N), 0, func(p []int) {
    all++
    roots, first, second := p[:k:k], p[k:l], p[l:2*l-k]
    if g.Induced(roots) != sigma {
        return
    }
    a := at[s.Class(g.Induced(append(roots, first...)), k)]
    b := at[s.Class(g.Induced(append(roots, second...)), k)]
    count[a][b]++
})
```

## The check of a certificate

To test that a rational matrix is positive semidefinite, we use elimination without any exchange of rows.

```go file=examples/D7/flags/flags.go region=psd
for i := range a {
    if a[i][i].Sign() < 0 {
        return false
    }
    for j := i + 1; j < len(a); j++ {
        if a[i][i].Sign() == 0 {
            if a[i][j].Sign() != 0 {
                return false
            }
            continue
        }
        f := new(big.Rat).Quo(a[i][j], a[i][i])
        for l := i; l < len(a); l++ {
            a[j][l].Sub(a[j][l], new(big.Rat).Mul(f, a[i][l]))
        }
    }
}
return true
```

*Why this is right.* If a diagonal entry $a_{ii}$ is negative, the matrix is not positive semidefinite. If $a_{ii} = 0$ and $a_{ij} \ne 0$ for some $j$, then the vector $t e_i + e_j$ gives $2 t a_{ij} + a_{jj}$, and this is negative for some $t$. If $a_{ii} > 0$, then
$$ x^{\mathsf T} A x = a_{ii} \Bigl( x_i + \sum_{j > i} \frac{a_{ij}}{a_{ii}} x_j \Bigr)^2 + x'^{\mathsf T} A' x' , $$
where $x'$ has the coordinates after $x_i$, and $A'$ is the matrix that one step of the elimination leaves. The first term can be made 0 for each choice of $x'$. So $A$ is positive semidefinite exactly when $A'$ is.

::: algorithm alg:flga-check (Check of a certificate)
*Input:* a class $\mathcal{G}$, a target $T$, a number $m$, and types $\sigma_j$ with rational symmetric matrices $Q_j$ as in @thm:flga-certificate.

1. For each $j$ check that $2\ell_j - k_j \le m$ and that $Q_j$ is positive semidefinite.
2. List all graphs $L$ in $\mathcal{G}$ with $m$ vertices.
3. For each $L$ and each $j$ find the matrix $P$ by @alg:flga-products, and add up $v(L) = p(T; L) + \sum_j \sum_{a,b} (Q_j)_{ab} P_{ab}$.
4. Let $B$ be the largest $v(L)$.

*Output:* the bound $B$ and all values $v(L)$, or a message that a matrix is not positive semidefinite.
:::

*Why this is right.* This is @thm:flga-certificate, with all numbers computed as fractions. The function `Check` of the package does these steps.

::: example ex:flga-program (The certificates of this chapter)
The tests of the package run the check on these certificates. All results are exact.

| Class | Target | $m$ | Squares | Graphs | Bound |
|---|---|---|---|---|---|
| triangle-free | $K_2$ | 3 | $\frac12 (1 - 2e)^2$ | 3 | $\frac12$ |
| all graphs | $D_1 + D_2$ | 3 | $\frac34 (1 - 2e)^2$ | 4 | $\frac34$ |
| $K_4$-free | $K_2$ | 4 | two, in @exr:flga-complete-four | 10 | $\frac23$ |
| triangle-free | $625\, C_5$ | 5 | seven, in @eq:flga-pentagon-identity | 14 | 24 |

For the last row the program also confirms that exactly the graphs $L_4, L_6, L_7, L_{11}$ have a value below 24.
:::

The check does not use the search, so the search may use any rounding and any guess. For $m = 7$ and 3-graphs the lists are far longer, and the check itself needs careful programming. A formal proof assistant can take it over, as the authors of [@jeong2026] say that they did.

::: check chk:flga-computing
1. Why does the program not try all permutations of the vertices in `Class`, but only those that fix the first $k$?
2. What does the elimination answer for the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 5 \end{pmatrix}$, and why?
3. In @alg:flga-products each pair of sets $S_1, S_2$ is met several times. How many times for $m = 5$, $k = 1$, $\ell = 3$?
:::
