---
title: Elimination as a factorization
---

A program that models a bridge solves $Ax = b$ with the same matrix $A$ for each load $b$: wind, traffic, the weight of snow. Elimination costs about $\frac{2}{3} n^{3}$ operations, and a solve with known factors costs $2n^{2}$. For $n = 1000$ that is $6.7 \cdot 10^{8}$ against $2 \cdot 10^{6}$. So we keep the work of elimination as the factors $L$ and $U$, and reuse them for each new $b$.

## The factors

Step $k$ of [[gaussian-elimination|Gaussian elimination]] subtracts $l_{ik} = a_{ik}^{(k)} / a_{kk}^{(k)}$ times row $k$ from row $i$, for $i > k$. Here $A^{(k)}$ is the matrix before step $k$, with $A^{(1)} = A$, and $a_{kk}^{(k)}$ is the pivot. @fig:dls-elimination-steps shows the zeros that the steps make. A1 proved (@thm:lu) that if no pivot is zero, then $A = LU$, where $L$ is unit lower triangular with the multipliers $l_{ik}$ below the diagonal and $U = A^{(n)}$ is upper triangular.

::: figure fig:dls-elimination-steps {fig=c1-dls-elimination-steps width=0.95}
Elimination on a $5 \times 5$ matrix. Panels (a) to (d) show the matrix after steps 1 to 4. Filled squares are entries that are not zero, empty squares are the zeros that elimination made, and the accent marks the entries that the step changed. Each step changes only the block below and to the right of the pivot, and panel (d) is $U$.
:::

In matrix form, step $k$ is a rank one update of the lower right block: with $l_k = (l_{k+1,k}, \dots, l_{nk})^{\mathsf T}$ and $u_k^{\mathsf T}$ the part of row $k$ to the right of the pivot, the block becomes $B - l_k u_k^{\mathsf T}$. This is the outer product form of elimination. The same numbers come from the inner product form, which computes row $i$ of $U$ as $u_{ij} = a_{ij} - \sum_{k < i} l_{ik} u_{kj}$ and column $j$ of $L$ in the same way. Both forms do the same operations in the same order for each entry; they differ only in the order of the loops, which matters for the memory of a computer.

With $A = LU$, the system $Ax = b$ becomes two triangular systems: $Ly = b$, then $Ux = y$.

::: definition def:dls-forward-substitution (Forward and back substitution)
Let $L$ be lower triangular with nonzero diagonal. **Forward substitution** solves $Ly = b$ from the top down:
$$ y_i = \Bigl( b_i - \sum_{j < i} l_{ij} y_j \Bigr) \Big/ l_{ii} , \qquad i = 1, \dots, n . $$
[[back-substitution|Back substitution]] solves $Ux = y$ for an upper triangular $U$ in the same way from the bottom up.
:::

::: lean def:dls-forward-substitution
:::

```go file=examples/C1/linsys/linsys.go region=forward-sub
for i := 0; i < n; i++ {
    s := b[i]
    for j := 0; j < i; j++ {
        s -= L[i][j] * b[j]
    }
    if unit {
        b[i] = s
    } else {
        b[i] = s / L[i][i]
    }
}
```

When $L$ has a unit diagonal, as the factor of elimination does, the division is left out. The solve with the factors is then three lines.

```go file=examples/C1/linsys/linsys.go region=solve
x := make([]float64, len(b))
for i := range x {
    x[i] = b[f.P[i]] // x = Pb
}
ForwardSub(f.A, x, true) // Ly = Pb
BackSub(f.A, x)          // Ux = y
return x
```

Example: for $L = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$ and $b = (4, 5)^{\mathsf T}$, forward substitution gives $y_1 = 2$ and $y_2 = (5 - 2)/3 = 1$.

Non-example: the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ is invertible but has no LU factorization, since its first pivot is zero. Row exchanges are needed, and @sec:dls-pivoting adds them.

## The cost

We count flops, the additions, subtractions, multiplications and divisions of floating point numbers.

::: proposition prop:dls-flops (Cost of elimination and of a solve)
LU factorization of an $n \times n$ matrix costs $\frac{2}{3} n^{3} - \frac{1}{2} n^{2} - \frac{1}{6} n$ flops. Back substitution costs $n^{2}$ flops, and forward substitution with a unit diagonal costs $n^{2} - n$.
:::

::: proof
At step $k$ there are $m = n - k$ rows below the pivot. Each needs one division for its multiplier and one multiplication and one subtraction for each of the $m$ entries to the right. So step $k$ costs $2m^{2} + m$, and
$$ \sum_{m = 1}^{n - 1} (2m^{2} + m) = \frac{(n - 1) n (2n - 1)}{3} + \frac{n(n - 1)}{2} = \frac{2}{3} n^{3} - \frac{1}{2} n^{2} - \frac{1}{6} n . $$
Row $i$ of back substitution costs $n - i$ multiplications, $n - i$ subtractions and one division, and $\sum_{i = 1}^{n} (2(n - i) + 1) = n^{2}$. With a unit diagonal the divisions go, which leaves $n^{2} - n$.
:::

::: lean prop:dls-flops
:::

@fig:dls-flops shows the time of the Go program against $n$. The slope of the line through the points is close to 3, as the count predicts. The speed is between $5 \cdot 10^{8}$ and $10^{9}$ flops per second, and it is lower for large $n$, when the matrix no longer fits in the fast memory of the processor. Library programs reorder the loops into blocks and reach far higher speeds on the same machine, with the same rounding errors.

::: figure fig:dls-flops {fig=c1-dls-flops width=0.85}
The time of the Go function `Factor` with partial pivoting against $n$, on scales of powers of ten in both axes. The matrices are random, with $n$ from 50 to 1600, and each time is the best of three runs on one machine. The dashed line has slope 3, the growth of $\frac{2}{3} n^{3}$.
:::

## Rounding in a triangular solve

Each line of forward substitution is an inner product followed by a division, so the rounding errors of Chapter 1 apply.

::: theorem thm:dls-triangular-backward (Backward error of a triangular solve) {lean="none: the proof is long: an induction on the rows in the standard model of this library"}
Let $L$ be lower triangular of order $n$ with $nu < 1$, and let $\hat{y}$ be computed by forward substitution in floating point. Then
$$ (L + \Delta L) \hat{y} = b , \qquad \lvert \Delta l_{ij} \rvert \le \gamma_n \lvert l_{ij} \rvert \ \text{for all } i, j . $$ {#eq:dls-triangular-backward}
The same holds for back substitution with an upper triangular matrix.
:::

::: proof
Fix the row $i$. The program sets $s_0 = b_i$ and $s_j = \operatorname{fl}(s_{j - 1} - \hat{p}_j)$ for $j < i$, where $\hat{p}_j = \operatorname{fl}(l_{ij} \hat{y}_j) = l_{ij} \hat{y}_j (1 + \epsilon_j)$. By the second form of the standard model, $s_j (1 + \eta_j) = s_{j - 1} - \hat{p}_j$ with $\lvert \eta_j \rvert \le u$. Multiplying out,
$$ s_{i - 1} \prod_{k = 1}^{i - 1} (1 + \eta_k) = b_i - \sum_{j < i} l_{ij} \hat{y}_j (1 + \epsilon_j) \prod_{k < j} (1 + \eta_k) . $$
The last step gives $\hat{y}_i = (s_{i - 1} / l_{ii}) / (1 + \eta_i')$, so $s_{i - 1} = l_{ii} \hat{y}_i (1 + \eta_i')$. Hence
$$ b_i = \sum_{j < i} l_{ij} \hat{y}_j (1 + \epsilon_j) \prod_{k < j} (1 + \eta_k) + l_{ii} \hat{y}_i (1 + \eta_i') \prod_{k = 1}^{i - 1} (1 + \eta_k) . $$
Each coefficient of $l_{ij} \hat{y}_j$ is a product of at most $i \le n$ factors $1 + \delta$ with $\lvert \delta \rvert \le u$, so by @lem:nla-gamma it is $1 + \theta_{ij}$ with $\lvert \theta_{ij} \rvert \le \gamma_n$. Put $\Delta l_{ij} = \theta_{ij} l_{ij}$. Back substitution is the same computation with the rows in the opposite order.
:::

So a triangular solve is backward stable, and the perturbation is in the relative sense of each entry: zeros of $L$ stay zero. The forward error can still be large, of the size of $\kappa(L) \gamma_n$, if $L$ is ill conditioned.

::: pitfall pit:dls-inverse
Do not compute $A^{-1}$ to solve $Ax = b$. The inverse costs $2n^{3}$ flops, three times the factorization (@exr:dls-inverse-cost), and $x = A^{-1} b$ is in general less accurate: its residual $b - A\hat{x}$ can be $\kappa(A)$ times larger than that of a solve with the factors [@higham2002, Chapter 14]. To apply $A^{-1}$ to many vectors, keep the factors.
:::

::: check chk:dls-lu
1. Solve $\begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} y = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ by forward substitution.
2. How many flops does the factorization of a $100 \times 100$ matrix take, to two digits?
3. A program factors $A$ once and solves for 50 right sides with $n = 300$. Which part of the work is larger?
:::
