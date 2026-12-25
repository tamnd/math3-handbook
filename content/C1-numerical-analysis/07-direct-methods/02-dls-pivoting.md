---
title: Pivoting
---

In the system of @fig:dls-opening the pivot $10^{-20}$ is not zero, so elimination in exact arithmetic works. In floating point the multiplier $l_{21} = 10^{20}$ is huge, and the entry $1 - 10^{20}$ of $U$ rounds to $-10^{20}$: the entry $1$ of $A$ is lost. The computed factors are the exact factors of $\begin{pmatrix} 10^{-20} & 1 \\ 1 & 0 \end{pmatrix}$, a matrix far from $A$. So the trouble is not the small pivot itself but the large entries it makes.

## Partial pivoting

[[partial-pivoting|Partial pivoting]] exchanges, before step $k$, row $k$ with the row $r \ge k$ that has the largest $\lvert a_{rk}^{(k)} \rvert$. Then every multiplier has $\lvert l_{ik} \rvert \le 1$. The exchanges are collected in a permutation matrix $P$, and the factorization is $PA = LU$. The Go program stores $P$ as a list of row numbers and does the exchanges by exchanging the rows of the array.

```go file=examples/C1/linsys/linsys.go region=lu-partial
for k := 0; k < n; k++ {
    r := k
    if pivot { // the row with the largest |a_ik| in column k
        for i := k + 1; i < n; i++ {
            if math.Abs(a[i][k]) > math.Abs(a[r][k]) {
                r = i
            }
        }
    }
    if a[r][k] == 0 {
        return nil, ErrSingular
    }
    a[k], a[r] = a[r], a[k]
    p[k], p[r] = p[r], p[k]
    for i := k + 1; i < n; i++ {
        l := a[i][k] / a[k][k] // the multiplier l_ik
        a[i][k] = l
        for j := k + 1; j < n; j++ {
            a[i][j] -= l * a[k][j]
        }
    }
}
```

The test of the Go package prints the two solutions of the system above.

```text
no pivoting:      [0 1]
partial pivoting: [1 1]
growth of W_10:   512
```

Example: for $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ partial pivoting exchanges the rows, and $PA = LU$ with $L = \begin{pmatrix} 1 & 0 \\ 1/3 & 1 \end{pmatrix}$ and $U = \begin{pmatrix} 3 & 4 \\ 0 & 2/3 \end{pmatrix}$.

Every invertible matrix has a factorization $PA = LU$ by partial pivoting: at step $k$ the first column of the remaining block cannot be zero, since then $A$ would be singular. The cost is $\frac{1}{2} n^{2}$ comparisons, which is small next to $\frac{2}{3} n^{3}$ flops.

## The growth factor

Small multipliers do not stop the entries from growing. The size of the entries is what enters the error bound of @sec:dls-backward, so we give it a name.

::: definition def:dls-growth-factor (Pivot growth factor)
The **pivot growth factor** of elimination on $A$ is
$$ \rho_n = \frac{\max_{i, j, k} \lvert a_{ij}^{(k)} \rvert}{\max_{i, j} \lvert a_{ij} \rvert} , $$
where $A^{(1)} = A, A^{(2)}, \dots, A^{(n)} = U$ are the matrices of the elimination.
:::

::: lean def:dls-growth-factor
:::

The Go function `Growth` runs the same loops and keeps the largest entry:

```go file=examples/C1/linsys/linsys.go region=growth
for j := k + 1; j < n; j++ {
    a[i][j] -= l * a[k][j]
    big = math.Max(big, math.Abs(a[i][j])) // the largest entry so far
}
```

Example: for the system of @fig:dls-opening without pivoting, $\rho_2 = 10^{20}$. With partial pivoting the matrices are $A$ and $U = \begin{pmatrix} 1 & 1 \\ 0 & 1 - 10^{-20} \end{pmatrix}$, so $\rho_2 = 1$.

::: proposition prop:dls-growth-bound (Growth under partial pivoting)
Elimination with partial pivoting on an invertible $n \times n$ matrix has $\rho_n \le 2^{n - 1}$. The bound is attained by the matrix $W_n$ with $1$ on the diagonal and in the last column, $-1$ below the diagonal and $0$ elsewhere.
:::

::: proof
This is @prop:nla-growth of A2, and the proof is short. A step replaces $a_{ij}$ by $a_{ij} - l_{ik} a_{kj}$ with $\lvert l_{ik} \rvert \le 1$, so the largest entry at most doubles, and there are $n - 1$ steps. For $W_n$ all the candidates for a pivot have size 1, so no rows are exchanged, and step $k$ doubles the last column below row $k$. The last column of $U$ is $(1, 2, 4, \dots, 2^{n - 1})^{\mathsf T}$.
:::

::: lean prop:dls-growth-bound
:::

For $n = 60$ the bound $2^{59} \approx 5.8 \cdot 10^{17}$ times $u$ is larger than 1, so it promises nothing. Yet partial pivoting is the method of every library. @fig:dls-growth shows why: for random matrices the growth is small, and it grows slowly with $n$. Matrices with large growth exist, and some arise in practice, but they are rare [@trefethenbau1997, Lecture 22].

::: figure fig:dls-growth {fig=c1-dls-growth width=0.9}
The growth factor of partial pivoting against $n$, on scales of powers of ten in both axes. The dots are 1,000 random matrices with independent standard normal entries, 100 for each $n = 10, 20, \dots, 100$; the line through their means has slope near $\frac{1}{2}$ on these axes. The accent line is Wilkinson's matrix $W_n$, with $\rho_n = 2^{n - 1}$, which leaves the plot at $n = 34$.
:::

## Complete pivoting

**Complete pivoting** chooses as the pivot of step $k$ the largest entry of the whole remaining block, and exchanges both rows and columns to bring it to position $(k, k)$. The result is $PAQ = LU$ with two permutations. Its growth is much smaller in the worst case: Wilkinson proved [@wilkinson1961]
$$ \rho_n \le n^{1/2} \bigl( 2 \cdot 3^{1/2} \cdot 4^{1/3} \cdots n^{1/(n - 1)} \bigr)^{1/2} , $$
which is about $19$ for $n = 10$ and $3.6 \cdot 10^{3}$ for $n = 100$, and which grows more slowly than any power $2^{cn}$. The search for the pivot costs about $\frac{1}{3} n^{3}$ comparisons, half as many as the flops, and it moves data across the whole matrix. Since partial pivoting is stable for the matrices met in practice, complete pivoting is used only when a guaranteed bound is needed.

::: pitfall pit:dls-scaling
Partial pivoting compares the sizes of entries, so it depends on the scaling of the rows. Multiply the first equation of the system of @fig:dls-opening by $10^{30}$: it becomes $10^{10} x_1 + 10^{30} x_2 = 10^{30}$, partial pivoting now keeps the first row as the pivot row, and the computed $x_1$ is again 0. Scale the rows of a badly scaled system to comparable sizes before relying on the pivot choice.
:::

::: check chk:dls-pivoting
1. Find $P$, $L$ and $U$ for $A = \begin{pmatrix} 2 & 1 \\ 4 & 1 \end{pmatrix}$ with partial pivoting.
2. Compute the growth factor of $W_3$ under partial pivoting.
3. Why does partial pivoting give $\lvert l_{ik} \rvert \le 1$, and why does that not bound $\rho_n$ by 1?
:::
