---
title: Counting by machine
---

## Subspaces

A subspace of $\mathbb{F}_p^n$ is the row space of exactly one matrix in [[reduced-echelon-form|reduced echelon form]] without zero rows. This gives a list of the points of a Grassmannian without repetition.

::: algorithm alg:fop-grassmannian (The points of a Grassmannian)
*Input:* a prime $p$ and $0 \le r \le n$. *Output:* one $r \times n$ matrix for each $W \in \operatorname{Gr}(r, n)(\mathbb{F}_p)$, with the row space $W$.

1. Run through the sets $j_1 < \dots < j_r$ of columns. These are the pivots.
2. Put the unit matrix into the pivot columns. The entry $(i, j)$ is free if $j > j_i$ and $j$ is no pivot. All other entries are $0$.
3. Run through all values of the free entries.
:::

*Why it is correct.* The matrices of steps 1 to 3 are all matrices of rank $r$ in reduced echelon form. Each subspace of dimension $r$ has exactly one of them. The program in `examples/G13/functors/` counts through the free entries like through the digits of a number.

```go file=examples/G13/functors/functors.go region=subspaces
// Subspaces yields one reduced echelon matrix for each subspace of dimension r of F_p^n.
func Subspaces(p, r, n int) iter.Seq[[][]int] {
    return func(yield func([][]int) bool) {
        for _, pivots := range subsets(r, n) {
            m := make([][]int, r)
            var free []*int
            for i, c := range pivots {
                m[i] = make([]int, n)
                m[i][c] = 1
                for j := c + 1; j < n; j++ {
                    if !slices.Contains(pivots, j) {
                        free = append(free, &m[i][j])
                    }
                }
            }
            for more := true; more; more = next(free, p) {
                if !yield(m) {
                    return
                }
            }
        }
    }
}

// next adds 1 to the number with the given digits in base p. It returns false when all digits are 0 again.
func next(digits []*int, p int) bool {
    for _, d := range digits {
        if *d = (*d + 1) % p; *d != 0 {
            return true
        }
    }
    return false
}
```

It finds $35$ planes in $\mathbb{F}_2^4$, $130$ in $\mathbb{F}_3^4$ and $806$ in $\mathbb{F}_5^4$. The six sets of pivots divide $\operatorname{Gr}(2, 4)$ into pieces with $p^4, p^3, p^2, p^2, p, 1$ points, so the number is
$$ (p^2 + 1)(p^2 + p + 1) . $$ {#eq:fop-count-gr24}

What happens over $\mathbb{Z}/p^e$? The schemes are smooth of relative dimension $d = r(n - r)$, and in a chart each point modulo $p$ has $p^{(e - 1)d}$ lifts. So $\operatorname{Gr}(2, 4)$ has $35 \cdot 2^4 = 560$ points with values in $\mathbb{Z}/4$.

## Invertible matrices

::: algorithm alg:fop-units (The points of the general linear group)
*Input:* $n \ge 1$ and $m \ge 2$. *Output:* the number of elements of $\operatorname{GL}_n(\mathbb{Z}/m)$.

1. Run through all $m^{n^2}$ matrices with entries $0, \dots, m - 1$.
2. Compute the determinant, and count the matrix if $\gcd(\det, m) = 1$.
:::

*Why it is correct.* A matrix is invertible exactly when its determinant is a unit. The count can be compared with a formula. A matrix is invertible modulo $m$ if it is invertible modulo each prime $p$ that divides $m$. Over $\mathbb{F}_p$ we choose the columns one after the other, and find $\prod_{i = 0}^{n - 1}(p^n - p^i)$ matrices. The Chinese remainder theorem then gives
$$ |\operatorname{GL}_n(\mathbb{Z}/m)| = m^{n^2}\prod_{p \mid m}\ \prod_{i = 1}^n\bigl(1 - p^{-i}\bigr) . $$ {#eq:fop-count-gl}
For $n = 2$ and $m = 2, 3, 4$ the algorithm and the formula give $6, 48, 96$. The tests compare them for all $m \le 12$, and for $n = 3$ and $m \le 4$.

::: check chk:fop-computing
1. List the seven reduced matrices for $r = 1$, $n = 3$, $p = 2$.
2. How many points does $\operatorname{Gr}(1, 2)$ have over $\mathbb{Z}/9$?
3. Compute $|\operatorname{GL}_2(\mathbb{Z}/8)|$ with @eq:fop-count-gl, and explain the quotient by $|\operatorname{GL}_2(\mathbb{Z}/4)|$.
:::
