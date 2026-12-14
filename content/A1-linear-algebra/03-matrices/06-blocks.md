---
title: Block matrices
---

Draw horizontal and vertical lines through a matrix, and you cut it into smaller matrices, its blocks. Many matrices in practice have a structure that shows only in this view: a large zero block, an identity block, or the same block repeated. The rule of this section is that blocks multiply as if they were numbers, provided the cuts fit.

## Multiplication by blocks

Cut the rows of $A$ into groups of sizes $m_1, \dots, m_r$ and its columns into groups of sizes $n_1, \dots, n_s$. This gives a [block matrix]{.idx}
$$ A = \begin{bmatrix} A_{11} & \cdots & A_{1s} \\ \vdots & & \vdots \\ A_{r1} & \cdots & A_{rs} \end{bmatrix}, $$
where $A_{IK}$ is the $m_I \times n_K$ block in row group $I$ and column group $K$. The cuts of the columns of $A$ must match the cuts of the rows of $B$.

::: proposition prop:block-product (Product by blocks)
Let $A$ be cut into blocks $A_{IK}$ and $B$ into blocks $B_{KJ}$, such that the column groups of $A$ have the same sizes as the row groups of $B$. Then $AB$ is the block matrix with the blocks
$$ (AB)_{IJ} = \sum_{K} A_{IK} B_{KJ} . $$
In particular, for two cuts of each kind,
$$ \begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix} \begin{bmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{bmatrix} = \begin{bmatrix} A_{11}B_{11} + A_{12}B_{21} & A_{11}B_{12} + A_{12}B_{22} \\ A_{21}B_{11} + A_{22}B_{21} & A_{21}B_{12} + A_{22}B_{22} \end{bmatrix}. $$
:::

::: proof
Take an entry $(i, j)$ of $AB$, with row $i$ in group $I$ and column $j$ in group $J$. By @eq:product-entry it is $\sum_k a_{ik}b_{kj}$. Split the sum over $k$ by the groups $K$ of the columns of $A$. The part for one group $K$ is the sum over the columns of $A_{IK}$, which is the entry of $A_{IK}B_{KJ}$ at the place of $(i, j)$. Summing over $K$ gives the entry of $\sum_K A_{IK}B_{KJ}$.
:::

::: lean prop:block-product
:::

The four ways of @sec:product are special cases. Cut $B$ into its columns and do not cut $A$: this gives $AB = [\,A\mathbf{b}_1 \cdots A\mathbf{b}_p\,]$. Cut $A$ into its columns and $B$ into its rows: this gives the sum of outer products. @fig:block-structure shows how the cuts must match.

::: figure fig:block-structure {fig=a1-block-structure width=0.95}
A product of two $2 \times 2$ block matrices, with sizes $5 = 2 + 3$ and $4 = 3 + 1$. The blocks $A_{11}$ and $B_{11}$ and the block of the product that they feed are tinted. (a) The cut of the columns of $A$ matches the cut of the rows of $B$. (b) The block $(AB)_{11}$ is $A_{11}B_{11} + A_{12}B_{21}$, a $2 \times 3$ matrix.
:::

## Block triangular systems

A block matrix of the form $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ with square $A$ and $D$ is [block upper triangular]{.idx}. A system with this matrix splits in two, as an upper triangular system does:
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} \begin{bmatrix} \mathbf{x} \\ \mathbf{y} \end{bmatrix} = \begin{bmatrix} \mathbf{f} \\ \mathbf{g} \end{bmatrix} \iff D\mathbf{y} = \mathbf{g} \text{ and } A\mathbf{x} = \mathbf{f} - B\mathbf{y} . $$
Solve the second block row first, for $\mathbf{y}$, then the first block row, for $\mathbf{x}$. This is back substitution with blocks.

The same idea finds the inverse. If $A$ and $D$ are invertible, then
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1}BD^{-1} \\ 0 & D^{-1} \end{bmatrix}, $$ {#eq:block-triangular-inverse}
which you check by @prop:block-product in @exr:block-triangular-inverse. For a block diagonal matrix, with $B = 0$, the inverse is block diagonal with the blocks $A^{-1}$ and $D^{-1}$.

::: example ex:block-inverse (A block triangular inverse)
Let $M = \begin{bmatrix} I & B \\ 0 & I \end{bmatrix}$ with identity blocks of size $k$ and any $k \times k$ block $B$. By @eq:block-triangular-inverse, $M^{-1} = \begin{bmatrix} I & -B \\ 0 & I \end{bmatrix}$. This is a block form of $E_{12}(c)^{-1} = E_{12}(-c)$ in @eq:elementary-inverses.
:::

## Blocks and speed

A computer does not see a matrix as a table. It sees a long row of numbers in memory, and it reads the memory in short pieces through a small and fast store, the [cache]{.idx}. A read from the cache costs about one hundredth of a read from main memory. The product of @alg:matrix-product reads all of $B$ for each row of $A$. When $B$ is larger than the cache, each row of $A$ fetches $B$ again from main memory.

@prop:block-product gives a cure. Cut each matrix into square tiles of size $t$, small enough that three tiles fit in the cache together. Then multiply tile by tile: each tile product $A_{IK}B_{KJ}$ works only on data in the cache. The operations are the same $2n^3$, in a different order. The Go listing is the tiled product.

```go file=examples/A1/mat/mul.go region=blocked
// MulBlocked returns ab, computed tile by tile. A tile is a t by t
// block; three tiles, one of each matrix, fit in the cache together.
func MulBlocked(a, b Matrix, t int) (Matrix, error) {
    m, n, p := len(a), len(b), cols(b)
    if cols(a) != n || t < 1 {
        return nil, ErrShape
    }
    c := Zero(m, p)
    for i0 := 0; i0 < m; i0 += t {
        for k0 := 0; k0 < n; k0 += t {
            for j0 := 0; j0 < p; j0 += t {
                // C[I, J] += A[I, K] B[K, J] for the tiles I, K, J.
                for i := i0; i < min(i0+t, m); i++ {
                    ci := c[i]
                    for k := k0; k < min(k0+t, n); k++ {
                        aik := a[i][k]
                        bk := b[k]
                        for j := j0; j < min(j0+t, p); j++ {
                            ci[j] += aik * bk[j]
                        }
                    }
                }
            }
        }
    }
    return c, nil
}
```

@fig:blocked-speed compares the measured speed of the loops.

::: figure fig:blocked-speed {fig=a1-blocked-speed width=0.8}
Measured speed of three loops for the product of two $n \times n$ matrices, in billions of operations per second, against $n$. The loop by entries reads $B$ by columns. It is the slowest, and at $n = 1024$ it runs at about one fifth of the speed of the others. The loop by rows of @alg:matrix-product is faster, by up to four times. The tiled loop with $t = 64$ is the fastest from $n = 256$ on. Each point is the best of three runs of the Go benchmarks of the book on a shared server with 8 cores.
:::

The library routines for the matrix product, such as the BLAS, go further. They use tiles at several sizes, one for each level of the cache, and instructions that act on several numbers at once. Golub and Van Loan describe these methods [@golubvanloan2013, secs. 1.3 and 1.5].

::: pitfall pit:block-order
Blocks do not commute. In $(AB)_{IJ} = \sum_K A_{IK}B_{KJ}$ the block of $A$ stays on the left. The formula $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1}$ of @eq:inverse-two has no block form with the order of the factors left free.
:::

::: check chk:blocks
1. Cut $\begin{bmatrix} 1 & 2 & 0 \\ 3 & 4 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ into a block diagonal matrix, and use the blocks to find its inverse.
2. If $A$ is $5 \times 4$, $B$ is $4 \times 6$, and the columns of $A$ are cut as $4 = 1 + 3$, how must the rows of $B$ be cut?
3. Compute $\begin{bmatrix} I & B \\ 0 & I \end{bmatrix}^2$ by blocks.
:::
