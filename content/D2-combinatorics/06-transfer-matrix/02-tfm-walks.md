---
title: Walks and the determinant of I - xA
---

By @thm:walks, the entry $(i, j)$ of $A^n$ counts the walks of length $n$ from $i$ to $j$ in a graph with the adjacency matrix $A$. This section puts all the powers into one generating function. It is a matrix whose entries are rational, with the common denominator $\det(I - xA)$, and the closed walks have a generating function of their own.

## The series of the powers

Let $A$ be an $m \times m$ matrix. We do not ask that its entries be 0 or 1, since the next section gives them a meaning as weights. A matrix whose entries are formal power series is the same as a power series whose coefficients are matrices, and we write
$$ \sum_{n \ge 0} A^n x^n $$
for the matrix whose entry $(i, j)$ is the series $\sum_n (A^n)_{ij} x^n$. Sums and products of such matrices follow the usual rules of matrices, with the products of D1 for the entries.

::: theorem thm:tfm-walk-gf (The series of the powers of a matrix)
Let $A$ be an $m \times m$ matrix. Then $I - xA$ has an inverse among the matrices of power series, and
$$ \sum_{n \ge 0} A^n x^n = (I - xA)^{-1} . $$ {#eq:tfm-walk-gf}
:::

::: proof
Let $S = \sum_n A^n x^n$. The coefficient of $x^n$ in $(I - xA) S$ is $A^n - A \cdot A^{n-1} = 0$ for $n \ge 1$, and $I$ for $n = 0$. So $(I - xA) S = I$, and in the same way $S (I - xA) = I$.
:::

::: lean thm:tfm-walk-gf
:::

The proof is the sum of the geometric series of D1 (@thm:geometric-series-formal), with a matrix in place of a number. To find the entries of the inverse we use the adjugate. Its proof in A1 uses only sums and products of the entries, so @prop:adjugate holds for matrices of power series too, as long as the determinant has an inverse. Let $M_{(j,i)}$ be the matrix $M$ without row $j$ and column $i$.

::: proposition prop:tfm-cramer-entries (The entries as quotients of determinants) {lean="none: this library has only the adjugate identity, not the formula for the series of the entries"}
Let $A$ be an $m \times m$ matrix and $Q(x) = \det(I - xA)$. Then
$$ \sum_{n \ge 0} (A^n)_{ij} x^n = \frac{(-1)^{i+j} \det (I - xA)_{(j,i)}}{Q(x)} . $$ {#eq:tfm-cramer-entries}
The denominator has the constant term 1 and degree at most $m$, and the numerator has degree at most $m - 1$. The polynomial $Q$ is $x^m p_A(1/x)$, where $p_A$ is the characteristic polynomial of $A$, and
$$ Q(x) = 1 - (\operatorname{tr} A) x + \dots + (-1)^m (\det A) x^m . $$
:::

::: proof
Each entry of $I - xA$ is a polynomial in $x$, so $Q$ is a polynomial, and at $x = 0$ it is $\det I = 1$. So $Q$ has an inverse among the power series. The entry $(i, j)$ of the adjugate of $I - xA$ is the cofactor of the entry $(j, i)$, which is the numerator of @eq:tfm-cramer-entries, and @prop:adjugate gives the formula. Each entry of $I - xA$ has degree at most 1, so a determinant of size $m$ or $m - 1$ has degree at most $m$ or $m - 1$. Finally $I - xA = x (x^{-1} I - A)$ for $x \ne 0$, so $Q(x) = x^m \det(x^{-1} I - A) = x^m p_A(1/x)$. The coefficients of $Q$ are those of $p_A$ in the reverse order, and @prop:eig-charpoly-coefficients gives them.
:::

So each sequence $(A^n)_{ij}$ has a rational generating function with the denominator $Q$, and by @thm:gf-rational it satisfies the recurrence $a_n = c_1 a_{n-1} + \dots + c_m a_{n-m}$ for $n \ge m$, where $Q(x) = 1 - c_1 x - \dots - c_m x^m$. A quotient of determinants may have a common factor, and then the entry has a shorter recurrence.

For the matrix $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ we get $Q(x) = (1 - x) \cdot 1 - x^2 = 1 - x - x^2$ and
$$ (I - xA)^{-1} = \frac{1}{1 - x - x^2} \begin{bmatrix} 1 & x \\ x & 1 - x \end{bmatrix} . $$
By @eq:gf-fibonacci the entry $(1, 2)$ is $\sum F_n x^n$, so $A^n$ has the entry $F_n$ at $(1, 2)$ and $F_{n+1}$ at $(1, 1)$.

## Closed walks and the trace

A closed walk of length $n$ starts and ends at the same vertex. The number of closed walks that start at $i$ is $(A^n)_{ii}$, and the number of all closed walks with a marked start is the trace $\operatorname{tr}(A^n)$. Its generating function depends only on $Q$.

::: theorem thm:tfm-cycle-trace (Closed walks and the logarithmic derivative) {lean="none: needs the log derivative of `det(I - xA)` over power series, long"}
Let $A$ be an $m \times m$ matrix and $Q(x) = \det(I - xA)$. Then
$$ \sum_{n \ge 1} \operatorname{tr}(A^n) \, x^n = \frac{-x Q'(x)}{Q(x)} . $$ {#eq:tfm-cycle-trace}
:::

::: proof
Row $k$ of $I - xA$ is $\mathbf{e}_k - x \mathbf{a}_k$, where $\mathbf{a}_k$ is row $k$ of $A$. Write $\det(I - xA)$ with @thm:det-formula as a sum of products of $m$ entries, one from each row, and take the derivative of each product by the product rule (@prop:gf-derivative). The derivative of row $k$ is $-\mathbf{a}_k$, so
$$ Q'(x) = \sum_{k=1}^{m} \det B_k , $$
where $B_k$ is $I - xA$ with row $k$ replaced by $-\mathbf{a}_k$. Expand $\det B_k$ along row $k$ (@prop:cofactor-expansion): $\det B_k = -\sum_j a_{kj} C_{kj}$, where $C_{kj}$ is the cofactor of $(k, j)$ in $I - xA$. The cofactor $C_{kj}$ is the entry $(j, k)$ of the adjugate, which is $Q(x)$ times the entry $(j, k)$ of $(I - xA)^{-1}$. So
$$ Q'(x) = -Q(x) \sum_{k, j} a_{kj} \bigl( (I - xA)^{-1} \bigr)_{jk} = -Q(x) \operatorname{tr} \Bigl( A \sum_{n \ge 0} A^n x^n \Bigr) = -Q(x) \sum_{n \ge 0} \operatorname{tr}(A^{n+1}) x^n . $$
Multiply by $-x/Q(x)$.
:::

If the eigenvalues of $A$, with their multiplicities, are $\lambda_1, \dots, \lambda_m$, then $Q(x) = (1 - \lambda_1 x) \cdots (1 - \lambda_m x)$, and @eq:tfm-cycle-trace becomes $\sum_i \lambda_i x/(1 - \lambda_i x)$. So $\operatorname{tr}(A^n) = \lambda_1^n + \dots + \lambda_m^n$. For the matrix of the Fibonacci numbers, $-xQ'/Q = (x + 2x^2)/(1 - x - x^2)$, and the traces $1, 3, 4, 7, 11, \dots$ are the Lucas numbers $\phi^n + \psi^n$.

## Computing det(I - xA)

Compare the coefficients of $x^k$ in $-x Q'(x) = Q(x) \sum_{n \ge 1} \operatorname{tr}(A^n) x^n$. With $Q(x) = \sum_k q_k x^k$ this gives
$$ q_0 = 1 , \qquad q_k = -\frac{1}{k} \sum_{j=0}^{k-1} q_j \operatorname{tr}(A^{k-j}) \quad (1 \le k \le m) , $$ {#eq:tfm-newton}
which are Newton's identities between the coefficients and the traces of the powers. Put $M_k = \sum_{j < k} q_j A^{k-1-j}$, so that $M_1 = I$ and $M_{k+1} = A M_k + q_k I$. Then the sum in @eq:tfm-newton is $\operatorname{tr}(A M_k)$. This is the recurrence of Faddeev and Le Verrier, and it needs about $m$ products of matrices.

::: algorithm alg:tfm-faddeev (The polynomial det(I - xA))
1. input: an $m \times m$ matrix $A$
2. $q_0 \leftarrow 1$, $M \leftarrow I$
3. for $k = 1, 2, \dots, m$:
4. | $M \leftarrow A M$
5. | $q_k \leftarrow -\operatorname{tr}(M)/k$
6. | $M \leftarrow M + q_k I$
7. return $q_0 + q_1 x + \dots + q_m x^m$
:::

The division by $k$ is exact, but the steps in between need fractions in general, so `DetIMinusXA` of `examples/D2/transfer` works with the type `big.Rat`:

```go file=examples/D2/transfer/transfer.go region=faddeev
for k := 1; k <= m; k++ {
    AM := make([][]*big.Rat, m)
    tr := new(big.Rat)
    for i := range m {
        AM[i] = make([]*big.Rat, m)
        for j := range m {
            s := new(big.Rat)
            for l := range m {
                a := new(big.Rat).SetInt64(A[i][l])
                s.Add(s, a.Mul(a, M[l][j]))
            }
            AM[i][j] = s
        }
        tr.Add(tr, AM[i][i])
    }
    c[k] = tr.Neg(tr.Quo(tr, big.NewRat(int64(k), 1)))
    for i := range m {
        AM[i][i].Add(AM[i][i], c[k])
    }
    M = AM
}
```

The function returns the polynomial of `examples/D2/poly`. The function `WalkGF` multiplies it by the first $m$ terms of $\sum_n (A^n)_{ij} x^n$ and cuts the product at the degree $m - 1$, which gives the numerator of @eq:tfm-cramer-entries without a second determinant. The tests check the series $P/Q$ against the powers of $A$ for random matrices of size at most 5.

::: check chk:tfm-walks
1. Find $\det(I - xA)$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, and the recurrence of the entries of $A^n$.
2. Find $\sum_n (A^n)_{11} x^n$ for the same matrix, and its first four coefficients.
3. Use @eq:tfm-newton to find $q_1$ and $q_2$ for a $2 \times 2$ matrix from $\operatorname{tr} A$ and $\operatorname{tr}(A^2)$.
:::
