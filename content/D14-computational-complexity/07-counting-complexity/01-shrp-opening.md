---
title: One sign makes the difference
---

## A sum over permutations

The determinant of an $n \times n$ matrix is a sum of $n!$ products with signs (@thm:det-formula). Leave out the signs, and a different function appears.

::: definition def:shrp-permanent (Permanent) {lean="Matrix.permanent"}
The [[matrix-permanent|**permanent of a matrix**]] $M = (m_{ij})$ with $n$ rows and $n$ columns is
$$ \operatorname{perm} M = \sum_{\sigma} m_{1 \sigma(1)} \, m_{2 \sigma(2)} \cdots m_{n \sigma(n)} , $$ {#eq:shrp-permanent}
where $\sigma$ runs through all permutations of $\{1, \dots, n\}$. For $n = 0$ the permanent is $1$.
:::

::: example ex:shrp-ones (Ones, with and without the diagonal)
If all entries are $1$, then each permutation gives $1$. So the $5 \times 5$ matrix of ones has the permanent $5! = 120$. Its determinant is $0$, since two rows are equal.

Now put $0$ on the diagonal. A permutation then counts only if $\sigma(i) \neq i$ for all $i$. For $n = 5$ there are $44$ such permutations. For $n = 8$ there are $14\,833$.
:::

Let $G$ be a bipartite graph with the vertices $x_1, \dots, x_n$ on one side and $y_1, \dots, y_n$ on the other. Its matrix has $m_{ij} = 1$ if $x_i y_j$ is an edge, and $m_{ij} = 0$ otherwise. A perfect matching (@def:perfect-matching) selects a partner $y_{\sigma(i)}$ for each $x_i$, and $\sigma$ is a permutation. The product in @eq:shrp-permanent is $1$ if all these pairs are edges, and $0$ otherwise. So the permanent of the matrix is the number of perfect matchings of $G$. In @fig:shrp-matchings the matrix is
$$ M = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix} , \qquad \operatorname{perm} M = 3 , \qquad \det M = 1 . $$ {#eq:shrp-three}
The matchings with $\sigma = 2, 3, 1$ and $\sigma = 3, 1, 2$ have the sign $+1$ in the determinant, and the one with $\sigma = 1, 3, 2$ has the sign $-1$.

## Cycle covers

A square matrix is also a directed graph with weights: the vertices are $1, \dots, n$, and the arc from $i$ to $j$ has the weight $m_{ij}$. Loops are allowed, and an entry $0$ means that there is no arc. If there are several arcs from $i$ to $j$, then $m_{ij}$ is the sum of their weights. A *cycle cover* is a set of arcs such that each vertex is the start of exactly one arc of the set and the end of exactly one. So the arcs form cycles, and each vertex is on exactly one of them. A loop is a cycle with one vertex. The *weight* of a cover is the product of the weights of its arcs.

::: proposition prop:shrp-covers (Permanent and cycle covers) {lean="none: a restatement of the definition for graphs with weights"}
The permanent of a matrix is the sum of the weights of all cycle covers of its directed graph.
:::

::: proof
First let there be at most one arc from $i$ to $j$ for all $i, j$. A cycle cover contains for each $i$ one arc from $i$ to some $\sigma(i)$. Each vertex is the end of exactly one arc, so $\sigma$ is a permutation. Conversely, a permutation gives the arcs from $i$ to $\sigma(i)$. They form a cycle cover if all of them are there, and otherwise the product in @eq:shrp-permanent is $0$. With several arcs from $i$ to $j$ the entry $m_{ij}$ is a sum. Expand the product, and each term belongs to one cover.
:::

@fig:shrp-covers shows the graph of the matrix in @eq:shrp-three. It has a loop at the vertex $1$ and arcs in both directions between each two vertices. There are three cycle covers: the loop with the cycle through $2$ and $3$, and the two cycles through all three vertices.

::: figure fig:shrp-covers {fig=d14-shrp-covers width=1}
The directed graph of the matrix in @eq:shrp-three, and its three cycle covers.
:::

So one number counts matchings and cycle covers. The proof of Valiant's theorem in @sec:shrp-valiant uses the covers.

## How fast can we compute it?

Elimination finds the determinant of a matrix with $100$ rows with fewer than a million multiplications. It uses that a multiple of one row, added to another row, does not change the determinant. This is false for the permanent: subtract the first row of the matrix of ones from the second, and the permanent changes from $n!$ to $0$.

H. J. Ryser found a better formula than @eq:shrp-permanent in 1963 [@ryser1963]:
$$ \operatorname{perm} M = \sum_{S \subseteq \{1, \dots, n\}} (-1)^{n - |S|} \prod_{i=1}^{n} \sum_{j \in S} m_{ij} \qquad (n \geq 1) . $$ {#eq:shrp-ryser}
@exr:shrp-ryser asks for a proof. The program goes through the sets $S$ in an order in which only one column changes at each step.

```go file=examples/D14/counting/permanent.go region=ryser
// Permanent uses Ryser's formula: the sum over the sets S of columns of (-1)^(n-|S|) times the
// product of the row sums over S. The arithmetic is modulo 2^64, so the result is right if it is
// less than 2^63 in absolute value. The matrix has at most 62 rows.
func Permanent(m [][]int64) int64 {
    n := len(m)
    row := make([]int64, n) // row[i] is the sum of m[i][j] over the columns j in S
    var total int64
    if n == 0 {
        return 1
    }
    for k := uint64(1); k < 1<<n; k++ {
        j := bits.TrailingZeros64(k) // S changes in column j, in the order of the Gray code
        sign := int64(1)
        if gray := k ^ k>>1; gray>>j&1 == 0 {
            sign = -1
        }
        product := int64(1)
        for i := range m {
            row[i] += sign * m[i][j]
            product *= row[i]
        }
        if (n-bits.OnesCount64(k^k>>1))%2 == 1 {
            product = -product
        }
        total += product
    }
    return total
}
```

This takes about $2n \cdot 2^n$ additions and multiplications. For $n = 20$ the result comes at once. For $n = 100$ there are $2^{100} \approx 1.27 \cdot 10^{30}$ sets $S$, and a computer that treats $10^{12}$ sets in each second needs $4 \cdot 10^{10}$ years.

## When signs help

Sometimes a determinant can count after all. Take a board with $2$ rows and $n$ columns. A domino covers two adjacent squares. Let $x_i$ be the white square and $y_i$ the black square of column $i$. Then $x_i$ is adjacent to $y_j$ if and only if $|i - j| \leq 1$. So the number of tilings by dominoes is the permanent of the matrix with $m_{ij} = 1$ for $|i - j| \leq 1$ and $0$ elsewhere. Now change each entry above the diagonal from $1$ to $-1$. Expansion along the last row (@prop:cofactor-expansion) gives for the determinant $d_n$ of the new matrix
$$ d_n = d_{n-1} - 1 \cdot (-1) \cdot d_{n-2} = d_{n-1} + d_{n-2} , \qquad d_0 = d_1 = 1 . $$
The number of tilings has the same recurrence, since the last column has one vertical domino or belongs to two horizontal ones. So the determinant counts the tilings. For $n = 10$ both numbers are $89$.

P. W. Kasteleyn chose signs in this way for each $m \times n$ board, and he found a formula for the number of tilings (@thm:gmx-kasteleyn, stated in D3). Such signs do not exist for every graph.

::: example ex:shrp-no-signs (No signs for three rows of ones)
Put signs on the entries of the $3 \times 3$ matrix of ones. We want all six terms of the determinant to be $+1$. The three terms of the even permutations contain each of the nine entries once, so their product is the product of all entries. The same holds for the three odd permutations. But the terms of the even permutations must be $1, 1, 1$ and the products for the odd ones $-1, -1, -1$. The product of all entries cannot be both $1$ and $-1$.
:::

::: check chk:shrp-opening
1. Change the entry $m_{22}$ in @eq:shrp-three from $0$ to $1$. What are the permanent and the determinant now?
2. Which operations on the rows and columns leave the permanent unchanged?
3. A graph on $n$ vertices has a loop at each vertex and an arc from $i$ to $i + 1$ for $i < n$. How many cycle covers does it have? Add an arc from $n$ to $1$ and count again.
:::
