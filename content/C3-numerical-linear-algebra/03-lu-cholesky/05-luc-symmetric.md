---
title: Symmetric matrices
---

A symmetric matrix has half as many independent entries as a general one, and its factorization should cost half as much. For a positive definite matrix this is the Cholesky factorization $A = L L^{\mathsf T}$ of A1 (@thm:cholesky, @alg:cholesky). It costs about $\frac{1}{3} n^{3}$ flops, it needs no pivoting, and C1 proved it backward stable without a growth factor (@thm:dls-cholesky-stable). @thm:luc-schur-spd is the reason: every Schur complement is positive definite, so every pivot is positive. For a symmetric matrix that is not definite, none of this holds.

## The LDLᵀ factorization

Row exchanges without the matching column exchanges destroy the symmetry. A symmetric exchange, of rows $i$ and $j$ together with columns $i$ and $j$, keeps it: $P A P^{\mathsf T}$ is symmetric for every permutation matrix $P$.

::: definition def:luc-ldlt (LDLᵀ factorization)
An **LDLᵀ factorization** of a symmetric matrix $A$ is $P A P^{\mathsf T} = L D L^{\mathsf T}$, where $P$ is a permutation matrix, $L$ is unit lower triangular, and $D$ is symmetric and block diagonal with blocks of order 1 or 2. When $D$ has a block of order 2 in rows $k$ and $k + 1$, the entry $l_{k + 1, k}$ of $L$ is 0.
:::

When all the blocks have order 1 and $P = I$, this is the factorization $A = L D L^{\mathsf T}$ of A1 (@eq:ldlt) with a diagonal $D$.

::: proposition prop:luc-ldlt-exists (LDLᵀ without pivoting)
Let $A$ be symmetric of order $n$, and let its leading blocks $A_k$ of order $k$ be invertible for $k = 1, \dots, n - 1$. Then $A = L D L^{\mathsf T}$ with $L$ unit lower triangular and $D$ diagonal, and $d_k = \det A_k / \det A_{k - 1}$, with $\det A_0 = 1$.
:::

::: proof
By part 1 of @prop:luc-schur-det, $\det A_k$ is the product of the first $k$ pivots of elimination. So the pivots $d_1, \dots, d_{n - 1}$ are nonzero, elimination runs to the end without exchanges, and @thm:lu gives $A = L U$ with $u_{kk} = d_k = \det A_k / \det A_{k - 1}$. Write $U = D M^{\mathsf T}$, where $D$ is the diagonal of $U$ and $M$ is unit lower triangular. Then
$$ L^{-1} A L^{-\mathsf T} = D M^{\mathsf T} L^{-\mathsf T} . $$
The left side is symmetric. The right side is upper triangular, since $M^{\mathsf T} L^{-\mathsf T}$ is unit upper triangular. So both sides are diagonal, and the right side equals $D$. Row $k$ of $M^{\mathsf T} L^{-\mathsf T}$ is therefore $e_k^{\mathsf T}$ when $d_k \ne 0$, which holds for $k < n$, and row $n$ is $e_n^{\mathsf T}$ because the matrix is unit upper triangular. Hence $M^{\mathsf T} L^{-\mathsf T} = I$, so $M = L$ and $A = L D L^{\mathsf T}$.
:::

The factorization costs about $\frac{1}{3} n^{3}$ flops, since the update of each Schur complement needs only its lower triangle. But the hypothesis of @prop:luc-ldlt-exists can fail, and symmetric exchanges cannot always repair it. The matrix
$$ J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
is invertible and symmetric. Both permutations give $P J P^{\mathsf T} = J$, and $J = L D L^{\mathsf T}$ with a diagonal $D$ would need $d_1 = j_{11} = 0$ and then $l_{21} d_1 = j_{21} = 1$. So $J$ has no factorization with a diagonal $D$. A symmetric exchange can only move a diagonal entry to the pivot position, and here every diagonal entry is 0. The block $J$ itself must be the pivot, a block of order 2 in $D$. The same problem appears in a weaker form when every diagonal entry is small next to the entries off the diagonal: the pivots of order 1 are then small, and the growth is large.

## The pivoting of Bunch and Kaufman

J. R. Bunch and L. Kaufman found a strategy that searches at most two columns at each step, about as cheap as partial pivoting, and bounds the growth [@bunch1977]. It uses the number
$$ \alpha = \frac{1 + \sqrt{17}}{8} \approx 0.6404 . $$ {#eq:luc-alpha}

::: definition def:luc-bunch-kaufman (Bunch-Kaufman pivoting)
At step $k$ of the LDLᵀ factorization of a symmetric matrix, let $\lambda$ be the largest absolute value of the entries below the diagonal in column $k$ of the active block. Let $r$ be the row of such an entry. If $\lambda = 0$, the column is already eliminated, and $a_{kk}$ is a pivot of order 1. Otherwise let $\sigma$ be the largest absolute value of the entries off the diagonal in column $r$. **Bunch-Kaufman pivoting** takes:

1. the pivot $a_{kk}$ of order 1 if $\lvert a_{kk} \rvert \ge \alpha \lambda$;
2. else the pivot $a_{kk}$ of order 1 if $\lvert a_{kk} \rvert \sigma \ge \alpha \lambda^{2}$;
3. else the pivot $a_{rr}$ of order 1, after the symmetric exchange of $k$ and $r$, if $\lvert a_{rr} \rvert \ge \alpha \sigma$;
4. else the pivot $\begin{pmatrix} a_{kk} & a_{rk} \\ a_{rk} & a_{rr} \end{pmatrix}$ of order 2, after the symmetric exchange of $k + 1$ and $r$.
:::

The function `BunchKaufman` makes this choice and then eliminates one or two columns:

```go file=examples/C3/lu/lu.go region=bunch-kaufman
lambda, r := 0.0, k // the largest entry below the diagonal in column k, and its row
for i := k + 1; i < n; i++ {
    if math.Abs(F.At(i, k)) > lambda {
        lambda, r = math.Abs(F.At(i, k)), i
    }
}
s := 1
if lambda > 0 && math.Abs(F.At(k, k)) < Alpha*lambda {
    sigma := 0.0 // the largest entry off the diagonal in column r
    for i := k; i < n; i++ {
        if i != r {
            sigma = math.Max(sigma, math.Abs(F.At(i, r)))
        }
    }
    switch {
    case math.Abs(F.At(k, k))*sigma >= Alpha*lambda*lambda:
        // case 2: a 1 by 1 pivot a_kk
    case math.Abs(F.At(r, r)) >= Alpha*sigma:
        sym(k, r) // case 3: a 1 by 1 pivot a_rr
    default:
        sym(k+1, r) // case 4: a 2 by 2 pivot from rows k and r
        s = 2
    }
}
```

A pivot of order 1 with the entries $a_{ik}$ below it replaces the active block by its Schur complement, $a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj} / a_{kk}$. A pivot $E$ of order 2 with the block $C$ of two columns below it replaces the active block by $A_{22} - C E^{-1} C^{\mathsf T}$, again a Schur complement. The growth factor $\rho_n$ is the ratio of the largest entry of all these blocks to the largest entry of $A$, as in C1.

::: theorem thm:luc-bunch-kaufman-growth (Growth of Bunch-Kaufman pivoting)
Let $A$ be symmetric and invertible. Then every pivot that Bunch-Kaufman pivoting chooses is invertible, and
$$ \rho_n \le \Bigl( 1 + \frac{1}{\alpha} \Bigr)^{n - 1} \approx 2.56^{\, n - 1} . $$ {#eq:luc-bk-growth}
:::

::: proof
Let $\mu$ be the largest absolute value in the active block before a step. Since column $r$ contains the entry $a_{kr}$ of size $\lambda$, we have $\lambda \le \sigma \le \mu$. We show that a step with a pivot of order 1 multiplies $\mu$ by at most $1 + 1/\alpha$, and a step with a pivot of order 2 by at most $1 + 2/(1 - \alpha)$.

Case 1: $\lvert a_{ik} / a_{kk} \rvert \le \lambda / (\alpha \lambda) = 1/\alpha$, so $\lvert a_{ij} - (a_{ik} / a_{kk}) a_{kj} \rvert \le \mu + \mu/\alpha$. Case 2: $\lvert a_{ik} a_{kj} / a_{kk} \rvert \le \lambda^{2} / \lvert a_{kk} \rvert \le \sigma/\alpha \le \mu/\alpha$. Case 3: the entries of column $r$ off the diagonal are at most $\sigma$ and the pivot is at least $\alpha \sigma$, so the multipliers have size at most $1/\alpha$, as in case 1. In cases 1 and 3 the pivot is nonzero because $\lambda > 0$. In case 2 it is nonzero by its inequality. If $\lambda = 0$, column $k$ of the active block is 0 off the diagonal, and the active block is invertible by part 2 of @prop:luc-schur-det, so $a_{kk} \ne 0$; the step changes nothing else.

Case 4: here $\lvert a_{kk} \rvert < \alpha \lambda^{2}/\sigma$ and $\lvert a_{rr} \rvert < \alpha \sigma$, so $\lvert a_{kk} a_{rr} \rvert < \alpha^{2} \lambda^{2}$ and
$$ \lvert \det E \rvert = \lvert a_{kk} a_{rr} - a_{rk}^{2} \rvert \ge \lambda^{2} - \lvert a_{kk} a_{rr} \rvert > (1 - \alpha^{2}) \lambda^{2} > 0 . $$
The inverse $E^{-1} = \frac{1}{\det E} \begin{pmatrix} a_{rr} & -a_{rk} \\ -a_{rk} & a_{kk} \end{pmatrix}$ therefore has entries of absolute value at most those of $\frac{1}{(1 - \alpha^{2}) \lambda^{2}} \begin{pmatrix} \alpha \sigma & \lambda \\ \lambda & \alpha \lambda^{2}/\sigma \end{pmatrix}$. A row of $C$ has an entry of size at most $\lambda$ from column $k$ and one of size at most $\sigma$ from column $r$. So each entry of $C E^{-1} C^{\mathsf T}$ is at most
$$ \frac{\lambda^{2} \alpha \sigma + 2 \lambda \sigma \lambda + \sigma^{2} \alpha \lambda^{2}/\sigma}{(1 - \alpha^{2}) \lambda^{2}} = \frac{2 (1 + \alpha) \sigma}{1 - \alpha^{2}} = \frac{2 \sigma}{1 - \alpha} \le \frac{2 \mu}{1 - \alpha} . $$

The number $\alpha$ of @eq:luc-alpha solves $4 \alpha^{2} - \alpha - 1 = 0$, and this equation is equivalent to $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$ (@exr:luc-alpha). So a step of order 2, which eliminates two columns, grows $\mu$ by at most $(1 + 1/\alpha)^{2}$, the same as two steps of order 1. Every step that changes the active block leaves at least one column after it, so at most $n - 1$ columns are eliminated with an update, and @eq:luc-bk-growth follows.
:::

The bound is larger than the $2^{n - 1}$ of partial pivoting, and, as there, the matrices of practice stay far from it. The test `TestBunchKaufman` factors random symmetric matrices $B + B^{\mathsf T}$, with $B$ standard normal. For $n = 5$, 20 and 100 it finds 1, 4 and 25 pivots of order 2, the growth factors 2.18, 2.78 and 11.4, and $\max \lvert P A P^{\mathsf T} - L D L^{\mathsf T} \rvert / \max \lvert a_{ij} \rvert$ equal to $4.6 \cdot 10^{-16}$, $1.1 \cdot 10^{-15}$ and $3.5 \cdot 10^{-14}$. @fig:luc-bunch-kaufman shows where the steps fall among the four cases for another random symmetric matrix of order 100, with 23 pivots of order 2. N. Higham proved that the factorization with this pivoting is normwise backward stable [@higham2002, Chapter 11].

::: figure fig:luc-bunch-kaufman {fig=c3-luc-bunch-kaufman width=0.9}
The steps of Bunch-Kaufman pivoting on a random symmetric matrix of order 100, in the plane of $\lambda/\sigma$ (horizontal) and $\lvert a_{kk} \rvert/\lambda$ (vertical). Above the line at $\alpha$ the step takes case 1. Between that line and the line $\lvert a_{kk} \rvert/\lambda = \alpha \lambda/\sigma$ it takes case 2. Below both lines it takes case 3 (grey circles) or case 4 (accent dots), according to $a_{rr}$. The black dots are the steps of cases 1 and 2.
:::

One weakness remains. The bound concerns the entries of the Schur complements, not the entries of $L$. In case 2 the multipliers $a_{ik}/a_{kk}$ can be as large as $\sigma/(\alpha \lambda)$, which has no bound. C. Ashcraft, R. Grimes and J. Lewis showed that large entries of $L$ can spoil the solution. They proposed a rook search for the pivot of order 2, which bounds the entries of $L$ by $\max(1/\alpha, 1/(1 - \alpha))$ [@ashcraft1998]. LAPACK offers both forms.

::: check chk:luc-symmetric
1. Which case of @def:luc-bunch-kaufman applies to $J$, and what are $L$ and $D$?
2. Compute $\alpha$ of @eq:luc-alpha to four digits and $1 + 1/\alpha$ to three.
3. Why does a symmetric exchange keep a matrix symmetric?
:::
