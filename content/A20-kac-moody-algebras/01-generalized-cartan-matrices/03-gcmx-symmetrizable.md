---
title: Symmetrizable matrices
---

The Cartan matrix of a root system is not symmetric when there are two root lengths, but it is a symmetric matrix with its rows rescaled. This section asks which generalized Cartan matrices have this property, and answers with a test on the cycles of the diagram.

::: definition def:gcmx-symmetrizable (Symmetrizable matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
A generalized Cartan matrix $A$ is **symmetrizable** if $A = DB$ with $D = \operatorname{diag}(d_1, \dots, d_n)$ for positive rational numbers $d_i$, and with $B$ a [[symmetric-matrix|symmetric]] matrix.
:::

The equation $A = DB$ says $a_{ij} = d_i b_{ij}$. So $B = D^{-1} A$ is determined by $D$, and it is symmetric exactly when

$$ a_{ij} d_j = a_{ji} d_i \quad \text{for all } i, j . $$ {#eq:gcmx-sym}

For a root system, @eq:gcmx-entry gives $a_{ij} = d_i b_{ij}$ with $d_i = 2/(\alpha_i, \alpha_i)$ and $b_{ij} = (\alpha_i, \alpha_j)$. So the Cartan matrix of a root system is symmetrizable, and $B$ is the matrix of the inner products of the simple roots.

::: example ex:gcmx-g2 (The matrix $D$ of $G_2$)
Our matrix of type $G_2$ is $A = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, with $\alpha_1$ short. @eq:gcmx-sym for $i = 1$, $j = 2$ reads $-3 d_2 = -d_1$. With $d_1 = 1$ we get $d_2 = \frac{1}{3}$ and

$$ D = \begin{pmatrix} 1 & 0 \\ 0 & \frac{1}{3} \end{pmatrix}, \qquad B = D^{-1} A = \begin{pmatrix} 2 & -3 \\ -3 & 6 \end{pmatrix} . $$

So $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 6$ and $(\alpha_1, \alpha_2) = -3$: the long root has three times the squared length of the short one. The determinant of $B$ is $3 > 0$ and $b_{11} > 0$, so $B$ is [[positive-definite|positive definite]].
:::

The definition asks for positive $d_i$. A diagonal matrix $D$ with nonzero entries of any sign and a symmetric $B$ with $A = DB$ give positive ones. Indeed, for two joined vertices @eq:gcmx-sym gives $d_j / d_i = a_{ji} / a_{ij} > 0$, so $d_i$ has the same sign on each connected part of the diagram. Change the sign of $D$ and of the rows of $B$ on each part where it is negative. Rows and columns of $B$ change together, since $b_{ij} = 0$ for $i$ and $j$ in different parts. In the same way, real $d_i$ give rational ones, by the proof below.

## The cycle test

A *cycle* of the diagram is a list $i_1, i_2, \dots, i_k$ of $k \ge 3$ distinct vertices in which $i_t$ and $i_{t+1}$ are joined for each $t$, and $i_k$ and $i_1$ are joined. @fig:gcmx-cycles shows two cycles of length $3$.

::: proposition prop:gcmx-cycles (Cycle test) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
A generalized Cartan matrix $A$ is symmetrizable exactly when, for each cycle $i_1, \dots, i_k$ of its diagram,

$$ a_{i_1 i_2} a_{i_2 i_3} \cdots a_{i_{k-1} i_k} a_{i_k i_1} = a_{i_2 i_1} a_{i_3 i_2} \cdots a_{i_k i_{k-1}} a_{i_1 i_k} . $$ {#eq:gcmx-cycle}

If $A$ is symmetrizable and indecomposable, then $D$ is unique up to a positive factor.
:::

::: proof
Plan: the products around a cycle cancel the $d_i$; conversely, we build $D$ along a tree and use the cycles for the other edges.

Suppose $A = DB$. Then $a_{ij} = d_i b_{ij}$ and $a_{ji} = d_j b_{ij}$. The left side of @eq:gcmx-cycle is $d_{i_1} \cdots d_{i_k}$ times the product of the $b_{i_t i_{t+1}}$. The right side is the same product of the $d$'s times the same entries of $B$, since $B$ is symmetric. So the two sides agree.

Conversely, suppose that @eq:gcmx-cycle holds for each cycle. We may treat each connected part of the diagram apart, so let the diagram be connected. Choose a spanning tree $T$ of the diagram and a vertex $r$, and put $d_r = 1$. Each other vertex $j$ has a unique neighbour $i$ in $T$ on the path from $j$ to $r$. Put $d_j = d_i a_{ji} / a_{ij}$, going out from $r$ along $T$. Each $d_j$ is a positive rational number, and @eq:gcmx-sym holds for the edges of $T$. It holds when $a_{ij} = 0$, since then $a_{ji} = 0$. So take an edge $\{i, j\}$ of the diagram outside $T$.

Let $j = j_0, j_1, \dots, j_m = i$ be the path from $j$ to $i$ in $T$. It has $m \ge 2$, since $\{i, j\}$ is not in $T$, so $j_0, \dots, j_m$ is a cycle. Along the path, $d_{j_{t+1}} / d_{j_t} = a_{j_{t+1} j_t} / a_{j_t j_{t+1}}$, and so

$$ \frac{d_i}{d_j} = \frac{a_{j_1 j_0} a_{j_2 j_1} \cdots a_{j_m j_{m-1}}}{a_{j_0 j_1} a_{j_1 j_2} \cdots a_{j_{m-1} j_m}} = \frac{a_{j_m j_0}}{a_{j_0 j_m}} = \frac{a_{ij}}{a_{ji}} . $$

The middle step is @eq:gcmx-cycle for this cycle. So $a_{ji} d_i = a_{ij} d_j$, which is @eq:gcmx-sym. So $B = D^{-1} A$ is symmetric.

For the uniqueness, let $d$ and $d'$ both satisfy @eq:gcmx-sym. For joined vertices $i, j$ we get $d_j / d_i = a_{ji} / a_{ij} = d'_j / d'_i$, so $d'_j / d_j = d'_i / d_i$. The diagram is connected, so $d'_i / d_i$ is the same number for all $i$.
:::

A diagram without cycles satisfies the test with nothing to check. So every matrix whose diagram is a tree or a union of trees is symmetrizable, and the proof computes $D$ along the tree. A program that tests the condition does not need to list the cycles. `Symmetrize` in the package `examples/A20/cartan` follows the proof: it sets $d_j$ along a breadth-first search tree and then tests @eq:gcmx-sym for all pairs.

```go file=examples/A20/cartan/cartan.go region=symmetrize
for s := range n {
    if d[s] != nil {
        continue
    }
    d[s] = big.NewRat(1, 1)
    queue := []int{s}
    for len(queue) > 0 {
        i := queue[0]
        queue = queue[1:]
        for j := range n {
            if j != i && a[i][j] != 0 && d[j] == nil {
                d[j] = new(big.Rat).Mul(d[i], big.NewRat(int64(a[j][i]), int64(a[i][j])))
                queue = append(queue, j)
            }
        }
    }
}
for i := range n {
    for j := range n {
        l := new(big.Rat).Mul(big.NewRat(int64(a[i][j]), 1), d[j])
        r := new(big.Rat).Mul(big.NewRat(int64(a[j][i]), 1), d[i])
        if l.Cmp(r) != 0 {
            return nil, false
        }
    }
}
```

::: example ex:gcmx-not-symmetrizable (A cycle that is not symmetrizable)
Let

$$ A = \begin{pmatrix} 2 & -2 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix} . $$

Its diagram is a triangle. The product along $1, 2, 3$ is $a_{12} a_{23} a_{31} = (-2)(-1)(-1) = -2$, and the product in the other direction is $a_{21} a_{32} a_{13} = (-1)(-1)(-1) = -1$. So $A$ is not symmetrizable. Directly: @eq:gcmx-sym gives $d_1 = 2 d_2$ from the edge $\{1, 2\}$, $d_2 = d_3$ from $\{2, 3\}$ and $d_3 = d_1$ from $\{1, 3\}$, and these force $d_1 = 2 d_1$. If we change $a_{13}$ to $-2$ instead, the two products are $-2$ and $-2$, and $D = \operatorname{diag}(2, 1, 1)$ works.
:::

::: figure fig:gcmx-cycles {fig=a20-gcmx-cycles width=0.85}
Two triangles. On the edge from $i$ to $j$ the entry $a_{ij}$ is written next to $i$. (a) The matrix of @ex:gcmx-not-symmetrizable: the products in the two directions are $-2$ and $-1$, so it is not symmetrizable. (b) The products are $-4$ and $-4$, and the numbers $d_i$ at the vertices satisfy @eq:gcmx-sym.
:::

The cycle test shows that symmetrizable matrices are common but not universal. All matrices of size $2$ are symmetrizable, and so are all matrices whose diagram has no cycle. The first failures have size $3$. Among the 4864 indecomposable matrices of size $3$ with entries at least $-4$, our program finds 1108 symmetrizable ones. @thm:gcmx-form shows that each matrix of finite or affine type is symmetrizable, so the failures are all of indefinite type.

::: check chk:gcmx-symmetrizable

1. Find $D$ and $B$ for $A = \begin{pmatrix} 2 & -1 \\ -4 & 2 \end{pmatrix}$ with $d_1 = 1$.
2. Find $D$ for our matrix of type $B_3$ in @sec:gcmx-matrices, with $d_1 = 1$.
3. For which integers $a, b \ge 1$ is the matrix with $a_{12} = -a$, $a_{21} = -1$, $a_{23} = a_{32} = -1$, $a_{31} = -1$, $a_{13} = -b$ symmetrizable?
:::
