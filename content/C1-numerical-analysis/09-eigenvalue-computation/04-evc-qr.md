---
title: The QR algorithm
---

The methods so far find one eigenvalue at a time. To find all of them we iterate on a whole basis at once, and keep the basis orthonormal so that the columns do not all turn towards $v_1$. This idea, organized well, is the QR algorithm of @alg:nla-qr. This section shows why it works and why its shifts make it fast.

## Simultaneous iteration

::: definition def:evc-simultaneous (Simultaneous iteration)
Let $A$ be $n \times n$ and let $\hat Q_0$ be $n \times p$ with orthonormal columns. **Simultaneous iteration** computes, for $k = 1, 2, \dots$,
$$ Z_k = A \hat Q_{k - 1} , \qquad Z_k = \hat Q_k \hat R_k , $$
where $\hat Q_k \hat R_k$ is the QR factorization of $Z_k$ with positive diagonal in $\hat R_k$.
:::

::: lean def:evc-simultaneous
:::

The first column of $\hat Q_k$ runs the power method. The span of the first $i$ columns is $A^k$ applied to the span of the first $i$ columns of $\hat Q_0$, and the QR factorization only picks an orthonormal basis of it. When $\lvert \lambda_i \rvert > \lvert \lambda_{i + 1} \rvert$, this span tends to the invariant subspace of $v_1, \dots, v_i$, at the rate $\lvert \lambda_{i + 1} / \lambda_i \rvert$ [@golubvanloan2013, Section 7.3]. So column $i$ of $\hat Q_k$, which is orthogonal to the first $i - 1$, tends to the direction in that subspace that is orthogonal to $v_1, \dots, v_{i - 1}$.

Example: For a real symmetric $A$ these directions are the eigenvectors $v_1, \dots, v_n$ themselves, and $\hat Q_k^{\mathsf T} A \hat Q_k$ tends to the diagonal matrix of the eigenvalues.

Non-example: If $A$ is a rotation of the plane by $90°$, then $\lvert \lambda_1 \rvert = \lvert \lambda_2 \rvert = 1$, and the first column of $\hat Q_k$ turns by $90°$ at each step without converging.

## The QR algorithm is simultaneous iteration

The unshifted QR algorithm sets $A_0 = A$ and, for $k \ge 1$, factors $A_{k - 1} = Q_k R_k$ and multiplies the factors in the other order:

```go file=examples/C1/eigen/eigen.go region=qr-unshifted
q, r := QR(a)       // A_k = Q_{k+1} R_{k+1}
a = Mul(r, q)       // A_{k+1} = R_{k+1} Q_{k+1} = Q_{k+1}^T A_k Q_{k+1}
Qbar = Mul(Qbar, q) // the product Q_1 ... Q_{k+1}
```

::: theorem thm:evc-qr-simultaneous (QR and simultaneous iteration)
Let $A$ be invertible, take the QR factorizations with positive diagonals in $R_k$, and let $\bar Q_k = Q_1 Q_2 \cdots Q_k$ and $\bar R_k = R_k \cdots R_2 R_1$. Then
$$ A^{k} = \bar Q_k \bar R_k , \qquad A_k = \bar Q_k^{\mathsf T} A \bar Q_k . $$ {#eq:evc-qr-power}
Hence $\bar Q_k$ equals the matrix $\hat Q_k$ of simultaneous iteration with $p = n$ and $\hat Q_0 = I$.
:::

::: proof
Since $R_k = Q_k^{\mathsf T} A_{k - 1}$, we get $A_k = R_k Q_k = Q_k^{\mathsf T} A_{k - 1} Q_k$, and induction gives $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$. For the powers, the case $k = 1$ is $A = Q_1 R_1$. If $A^{k - 1} = \bar Q_{k - 1} \bar R_{k - 1}$, then
$$ A^{k} = A \bar Q_{k - 1} \bar R_{k - 1} = \bar Q_{k - 1} A_{k - 1} \bar R_{k - 1} = \bar Q_{k - 1} Q_k R_k \bar R_{k - 1} = \bar Q_k \bar R_k , $$
where the second step uses $A \bar Q_{k - 1} = \bar Q_{k - 1} A_{k - 1}$. For the last claim, suppose $\hat Q_{k - 1} = \bar Q_{k - 1}$. Then $Z_k = A \bar Q_{k - 1} = \bar Q_{k - 1} A_{k - 1} = \bar Q_k R_k$, a QR factorization with positive diagonal. Since $Z_k$ is invertible, this factorization is unique, so $\hat Q_k = \bar Q_k$.
:::

::: lean thm:evc-qr-simultaneous
:::

So the entry $(i, j)$ of $A_k$ is $q_i^{\mathsf T} A q_j$ for the columns $q_i$ of $\bar Q_k$. For a symmetric $A$ with $\lvert \lambda_1 \rvert > \dots > \lvert \lambda_n \rvert$, the off-diagonal entries tend to 0 and the subdiagonal entry $(j + 1, j)$ falls by about $\lvert \lambda_{j + 1} / \lambda_j \rvert$ per step [@trefethenbau1997, Lecture 28]. The QR algorithm does this work with no explicit $A^k$, and the orthogonal factors keep it backward stable. A2 reduces $A$ to Hessenberg form first (@thm:nla-hessenberg), since a QR step keeps that form and then costs $O(n^{2})$ flops (@thm:nla-qr-step); a symmetric matrix becomes tridiagonal, and a step costs $O(n)$.

@fig:evc-qr (a) runs 40 unshifted steps on the tridiagonal matrix $B$ of @fig:evc-rqi. The four subdiagonal entries fall by the ratios $0.73$, $0.71$, $0.60$ and $0.14$. Only the last converges in a useful time.

## Deflation and shifts

When the entry $h_{n, n - 1}$ is below the unit roundoff times $\lvert h_{n - 1, n - 1} \rvert + \lvert h_{nn} \rvert$, we set it to 0. The matrix is then block triangular, $h_{nn}$ is an eigenvalue of a matrix within that size of $H$, and the iteration continues on the leading $(n - 1) \times (n - 1)$ block. This step is **deflation**. If some other subdiagonal entry becomes negligible, the problem splits into two smaller ones in the same way.

The last row converges fastest, and a shift makes it faster still. A step with the shift $s$ factors $A_{k - 1} - sI = Q_k R_k$ and sets $A_k = R_k Q_k + sI$. By @thm:evc-qr-simultaneous applied to $A - sI$, the last column of $\bar Q_k$ runs inverse iteration with the shift $s$ (@exr:nla-qr-power), so $h_{n, n - 1}$ falls by the factor $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ of @prop:evc-inverse-rate. With $s = h_{nn}$, which is the Rayleigh quotient of the last column, this is the Rayleigh quotient iteration, and for a symmetric matrix the convergence is cubic. One case defeats it.

::: example ex:evc-qr-stall
Take $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, with the eigenvalues $1$ and $-1$. The Rayleigh shift is $h_{22} = 0$. The QR factorization is $A = A \cdot I$, so $RQ = A$, and the iteration does not move. The vector $e_2$ has the Rayleigh quotient 0, exactly halfway between the two eigenvalues, and inverse iteration from it does not choose.
:::

::: definition def:evc-wilkinson-shift (Wilkinson shift)
Let the trailing $2 \times 2$ block of $H$ be $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. The **Wilkinson shift** is the eigenvalue of this block that is closer to $d$. For a symmetric block ($c = b$) it is
$$ s = d - \frac{\operatorname{sign}(\delta) \, b^{2}}{\lvert \delta \rvert + \sqrt{\delta^{2} + b^{2}}} , \qquad \delta = \frac{a - d}{2} , $$ {#eq:evc-wilkinson-shift}
with $\operatorname{sign}(0) = 1$.
:::

::: lean def:evc-wilkinson-shift
:::

In @ex:evc-qr-stall the block is the whole matrix, and the Wilkinson shift is an exact eigenvalue, so one step deflates. In general the shift is as good as the Rayleigh shift near convergence, since then $b$ is small and $s - d = O(b^{2})$. Far from convergence it uses more of the matrix. Wilkinson proved that for a symmetric tridiagonal matrix the QR algorithm with this shift always converges [@wilkinson1968], and in practice it takes two or three steps per eigenvalue. The shifted loop of `Eig`, with the deflation test, is:

```go file=examples/C1/eigen/eigen.go region=qr-shifted
if cmplx.Abs(h[n-1][n-2]) <= eps*(cmplx.Abs(h[n-1][n-1])+cmplx.Abs(h[n-2][n-2])) {
    eig = append(eig, h[n-1][n-1]) // deflation: h_nn is an eigenvalue
    n, since = n-1, 0
    continue
}
s := Wilkinson(h[n-2][n-2], h[n-2][n-1], h[n-1][n-2], h[n-1][n-1])
if since > 0 && since%10 == 0 { // an exceptional shift breaks a rare cycle
    s = h[n-1][n-1] + complex(0.75*cmplx.Abs(h[n-1][n-2]), 0.5*cmplx.Abs(h[n-1][n-2]))
}
qrStep(h, n, s) // the leading n by n block becomes RQ + sI
steps, since = steps+1, since+1
```

@fig:evc-qr (b) runs it on $B$. Each subdiagonal entry waits until it becomes the last one of the active block, and then falls below $10^{-12}$ in two or three steps. The whole run takes 9 steps for five eigenvalues.

::: figure fig:evc-qr {fig=c1-evc-qr width=0.95}
The subdiagonal entries $\lvert h_{j + 1, j} \rvert$ of the QR iterates for the tridiagonal matrix $B$. (a) Without shifts each falls at the rate $\lambda_{j + 1} / \lambda_j$; the accent line is $j = 4$, with rate $0.14$. (b) With the Wilkinson shift and deflation all five eigenvalues are found in 9 steps.
:::

A real nonsymmetric matrix may have complex eigenvalues, and then the Wilkinson shift is complex. `Eig` works in complex arithmetic. Francis instead combines the two steps with the shifts $s$ and $\bar s$ into one step in real arithmetic, and applies it implicitly to the Hessenberg matrix [@francis1962]. This double shift is the basis of the method in LAPACK (@exr:nla-francis). With it, all the eigenvalues of a dense $n \times n$ matrix cost about $10 n^{3}$ flops, and the eigenvectors about $15 n^{3}$ more [@golubvanloan2013, Section 7.5].

::: pitfall pit:evc-no-hessenberg
Do not run QR steps on a full matrix. Each step then costs $O(n^{3})$ flops, against $O(n^{2})$ on the Hessenberg form, and the reduction to that form costs about as much as one or two of those steps.
:::

::: check chk:evc-qr
1. Show that $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ for an unshifted QR step.
2. The eigenvalues of a symmetric $A$ are $8, 4, 2, 1$. At what rate does each subdiagonal entry fall without shifts?
3. Compute the Wilkinson shift of the block $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
:::
