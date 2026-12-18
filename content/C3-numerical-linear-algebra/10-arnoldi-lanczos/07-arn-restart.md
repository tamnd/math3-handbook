---
title: Restarting and interior eigenvalues
---

The Arnoldi process stores $k$ vectors and spends $2 n k^{2}$ flops on orthogonalization, and full reorthogonalization gives Lanczos the same costs. For $n = 10^{6}$ the storage limits $k$ to a few hundred. When the wanted Ritz values have not converged by then, we must restart. This section shows how to restart without losing what the basis has found, how to reach eigenvalues inside the spectrum, and how the same idea gives singular values.

## Restarting with a polynomial filter

The simplest restart takes a new start vector, for example the Ritz vector of the wanted Ritz value, and runs the process again. With $k$ wanted eigenvalues it is better to keep a basis of $k$ vectors than a single vector. By @thm:arn-minimal, the start vector decides what the Krylov space can find. A good new start vector is $\psi(A) v_1$, where the polynomial $\psi$ is small on the unwanted part of the spectrum and large on the wanted part. Then the components of the start vector along the unwanted eigenvectors become small.

The Ritz values themselves tell where the unwanted part is. Sorensen [@sorensen1992] saw that the shifted QR steps of @thm:nla-qr-step, the steps of the QR algorithm of Chapter 7, apply such a filter to a whole Arnoldi factorization, with no new products with $A$.

::: definition def:arn-implicit-restart (Implicit restart)
Let $A V_m = V_m H_m + f_m e_m^{\mathsf T}$ be an Arnoldi factorization of length $m = k + p$, with $V_m^{\mathsf T} V_m = I$, $V_m^{\mathsf T} f_m = 0$ and $H_m$ unreduced upper Hessenberg. Choose shifts $\mu_1, \dots, \mu_p$. For $j = 1, \dots, p$, factor $H - \mu_j I = Q_j R_j$ and replace $H$ by $Q_j^{\mathsf T} H Q_j$, starting from $H = H_m$. Let $Q = Q_1 \cdots Q_p$ and $H^{+} = Q^{\mathsf T} H_m Q$. The **implicit restart** keeps
$$ V_k^{+} = V_m Q \begin{bmatrix} I_k \\ 0 \end{bmatrix} , \qquad H_k^{+} = \text{the leading } k \times k \text{ block of } H^{+} , \qquad f_k^{+} = h^{+}_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f_m , $$
where $q_{mk}$ is the entry $(m, k)$ of $Q$. Then it runs $p$ more Arnoldi steps from this factorization of length $k$.
:::

The exact shifts are the $p$ unwanted Ritz values, the eigenvalues of $H_m$ farthest from the wanted part of the spectrum. They are the usual choice.

::: theorem thm:arn-implicit-restart (Implicit restart)
In the setting of @def:arn-implicit-restart, let $\psi(t) = (t - \mu_1) \cdots (t - \mu_p)$, and suppose that $\psi(A) v_1 \ne 0$. Then

1. $A V_k^{+} = V_k^{+} H_k^{+} + f_k^{+} e_k^{\mathsf T}$, with $(V_k^{+})^{\mathsf T} V_k^{+} = I$ and $(V_k^{+})^{\mathsf T} f_k^{+} = 0$, so this is an Arnoldi factorization of length $k$;
2. the first column of $V_k^{+}$ is $v_1^{+} = \pm \psi(A) v_1 / \lVert \psi(A) v_1 \rVert$.

So the restarted factorization is the one that $k$ steps of the Arnoldi process from $\psi(A) v_1$ would give.
:::

::: proof
Each $Q_j$ is the orthogonal factor of a QR factorization of an upper Hessenberg matrix, so by @thm:nla-qr-step it is a product of plane rotations in the coordinates $i$ and $i + 1$. So $Q_j$ is upper Hessenberg, and $Q_j^{\mathsf T} H Q_j$ stays upper Hessenberg. A product of $p$ upper Hessenberg matrices has entries $(i, l)$ equal to zero for $i > l + p$. Hence the last row of $Q$ is $e_m^{\mathsf T} Q = (0, \dots, 0, q_{mk}, \dots, q_{mm})$, with $k - 1$ zeros first.

Multiply the factorization on the right by $Q$. It becomes $A V_m Q = V_m Q H^{+} + f_m e_m^{\mathsf T} Q$. Take its first $k$ columns. Since $H^{+}$ is upper Hessenberg, column $l \le k$ of $V_m Q H^{+}$ is $V_k^{+} H_k^{+} e_l$, plus $h^{+}_{k + 1, k} V_m Q e_{k + 1}$ when $l = k$. By the zeros in $e_m^{\mathsf T} Q$, the first $k$ columns of $f_m e_m^{\mathsf T} Q$ are zero except column $k$, which is $q_{mk} f_m$. Together this is part 1. The columns of $V_m Q$ are orthonormal, and $f_m$ is orthogonal to all of them. So $V_k^{+}$ has orthonormal columns, and $f_k^{+}$ is orthogonal to them.

For part 2, write $W_0 = V_m$, $W_j = W_{j - 1} Q_j$ and $b_j = (Q_1 \cdots Q_j)^{\mathsf T} e_m$, so that $A W_j = W_j H^{(j)} + f_m b_j^{\mathsf T}$, where $H^{(j)}$ is the matrix after $j$ steps. By the bandwidth argument, the first entry of $b_j$ is zero for $j < m - 1$, and $j \le p - 1 < m - 1$ in what follows. Then
$$ (A - \mu_{j + 1} I) W_j = W_j Q_{j + 1} R_{j + 1} + f_m b_j^{\mathsf T} = W_{j + 1} R_{j + 1} + f_m b_j^{\mathsf T} . $$
The first column gives $(A - \mu_{j + 1} I) w_1^{(j)} = \rho_{j + 1} w_1^{(j + 1)}$, where $\rho_{j + 1}$ is the entry $(1, 1)$ of $R_{j + 1}$ and $w_1^{(j)}$ is the first column of $W_j$. By induction, $\psi(A) v_1 = \rho_1 \cdots \rho_p \, v_1^{+}$. Since $\psi(A) v_1 \ne 0$, the product $\rho_1 \cdots \rho_p$ is not zero, and $v_1^{+}$ is a unit vector. This is part 2.
:::

If $\psi(A) v_1 = 0$, the start vector lies in a space spanned by eigenvectors for the shifts, and the Krylov space is invariant. With exact shifts, @exr:arn-restart-exact-shift shows that the eigenvalues of $H_k^{+}$ are the $k$ wanted Ritz values of $H_m$.

For symmetric $A$ the matrix $H_m$ is the tridiagonal $T_m$, and the shifted QR steps keep it tridiagonal. This is the implicitly restarted Lanczos method of @alg:arn-irlm. The program uses full reorthogonalization, which costs little for $m = k + p$ small. The test is $\lVert f_m \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$ for each wanted Ritz pair, by @prop:arn-residual.

::: algorithm alg:arn-irlm (Implicitly restarted Lanczos method)
1. run $m = k + p$ Lanczos steps with full reorthogonalization: $A V_m = V_m T_m + f e_m^{\mathsf T}$
2. repeat
3. | find the eigenpairs $(\theta_i, s_i)$ of $T_m$; if the $k$ largest have $\lVert f \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$, stop
4. | $Q \leftarrow I$; for each of the $p$ smallest Ritz values $\mu$
5. | | factor $T_m - \mu I = Q_j R_j$; $T_m \leftarrow Q_j^{\mathsf T} T_m Q_j$; $Q \leftarrow Q Q_j$
6. | $f \leftarrow t_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f$; $V_k \leftarrow$ the first $k$ columns of $V_m Q$
7. | extend $V_k$, $T_k$ and $f$ by $p$ Lanczos steps to length $m$
:::

```go file=examples/C3/krylov/krylov.go region=irlm
Q := identity(m)
for _, mu := range theta[:p] { // the p unwanted Ritz values as shifts
    for i := 0; i < m; i++ {
        T[i][i] -= mu
    }
    G := givensQR(T) // T - mu I = G R, then T = R G + mu I
    T = mul(transpose(G), mul(T, G))
    for i := 0; i < m; i++ {
        T[i][i] += mu
    }
    Q = mul(Q, G)
}
// V_m Q, of which the first nev columns are kept
W := make([][]float64, nev+1)
for c := 0; c <= nev; c++ {
    W[c] = make([]float64, n)
    for i := 0; i < m; i++ {
        axpy(Q[i][c], V[i], W[c])
    }
}
// the new residual: f+ = V_m Q e_{nev+1} T+_{nev+1,nev} + f Q_{m,nev}
fn := scaled(T[nev][nev-1], W[nev])
axpy(Q[m-1][nev-1], f, fn)
```

@fig:arn-restart runs the method on $A = \operatorname{diag}(1, \dots, 100)$ from the vector of ones, with $k = 5$ and $p = 10$. The filter of the first restart is at most $0.013$ times $\psi(100)$ on $[1, 80]$. After 16 restarts the five Ritz values agree with $100, 99, \dots, 96$ to $10^{-12}$. The cost is $15 + 16 \cdot 10 = 175$ products with $A$ and storage for 16 vectors.

::: figure fig:arn-restart {fig=c3-arn-restart width=0.9}
The implicitly restarted Lanczos method for the five largest eigenvalues of $A = \operatorname{diag}(1, \dots, 100)$ from the vector of ones, with $m = 15$ and $p = 10$. (a) The filter polynomial $\lvert \psi(t) / \psi(100) \rvert$ of the first restart on a log scale. Its roots, marked as dots, are the ten smallest Ritz values of $T_{15}$. The program checks that it is at most $0.013$ on $[1, 80]$. (b) The errors of the five wanted Ritz values after each restart. The method stops after 16 restarts with all five errors below $10^{-12}$, at the cost of 175 products with $A$.
:::

Implicit restarts are the base of ARPACK [@lehoucq1998], the library behind the `eigs` functions of several systems. Stewart's Krylov-Schur method [@stewart2002] does the same filtering with a Schur form of $H_m$ in place of the QR steps. It makes it simpler to keep converged Ritz vectors fixed in the basis, which is called locking, and to remove unwanted ones.

## Interior eigenvalues by shift-invert

The Krylov methods find the eigenvalues at the ends of the spectrum first, by @thm:arn-kaniel-paige. To find eigenvalues near a point $\sigma$ inside the spectrum, we change the matrix.

::: proposition prop:arn-shift-invert (Shift-invert)
Let $A$ have the eigenpairs $(\lambda_i, u_i)$, and let $\sigma$ be no eigenvalue of $A$. Then $(A - \sigma I)^{-1}$ has the eigenpairs $(\nu_i, u_i)$ with
$$ \nu_i = \frac{1}{\lambda_i - \sigma} , \qquad \lambda_i = \sigma + \frac{1}{\nu_i} . $$ {#eq:arn-shift-invert}
The eigenvalues $\lambda_i$ nearest $\sigma$ give the $\nu_i$ of largest modulus.
:::

::: proof
From $A u_i = \lambda_i u_i$ we get $(A - \sigma I) u_i = (\lambda_i - \sigma) u_i$, and $\lambda_i - \sigma \ne 0$. Multiply by $(A - \sigma I)^{-1}$ and divide by $\lambda_i - \sigma$. The last claim holds since $\lvert \nu_i \rvert = 1 / \lvert \lambda_i - \sigma \rvert$ decreases with the distance from $\sigma$.
:::

The Arnoldi or Lanczos process on $(A - \sigma I)^{-1}$ finds the $\nu_i$ at the ends of its spectrum, and @eq:arn-shift-invert turns them back into eigenvalues of $A$. Its convergence depends on the gaps between the $\nu_i$, which are wide near $\sigma$. This is inverse iteration (@prop:evc-inverse-rate) with a Krylov space in place of one vector. Each step solves a system with $A - \sigma I$. We factor $A - \sigma I$ once, with a sparse factorization and an ordering of @sec:spm-nested-dissection, and use the factors at each step. Since $A - \sigma I$ is indefinite when $\sigma$ lies inside the spectrum, the factorization needs pivoting, and Cholesky does not apply. @exr:arn-shift-invert works an example.

## Singular values: Golub-Kahan-Lanczos

For a rectangular $m \times n$ matrix $A$, the singular values are the square roots of the eigenvalues of $A^{\mathsf T} A$. Lanczos on $A^{\mathsf T} A$ squares the condition number, and it does not give the left singular vectors. Golub and Kahan [@golub1965] found a recurrence that works with $A$ and $A^{\mathsf T}$.

::: definition def:arn-golub-kahan-lanczos (Golub-Kahan-Lanczos bidiagonalization)
Let $A$ be an $m \times n$ matrix and $v_1 \in \mathbb{R}^{n}$ a unit vector. Set $\beta_0 u_0 = 0$, and for $j = 1, 2, \dots$
$$ \alpha_j u_j = A v_j - \beta_{j - 1} u_{j - 1} , \qquad \beta_j v_{j + 1} = A^{\mathsf T} u_j - \alpha_j v_j , $$
with $\alpha_j, \beta_j \ge 0$ chosen so that $\lVert u_j \rVert = \lVert v_{j + 1} \rVert = 1$. This is **Golub-Kahan-Lanczos bidiagonalization**. After $k$ steps let $B_k$ be the $k \times k$ upper bidiagonal matrix with the diagonal $\alpha_1, \dots, \alpha_k$ and the superdiagonal $\beta_1, \dots, \beta_{k - 1}$. Then
$$ A V_k = U_k B_k , \qquad A^{\mathsf T} U_k = V_k B_k^{\mathsf T} + \beta_k v_{k + 1} e_k^{\mathsf T} . $$ {#eq:arn-gkl}
:::

The two relations are the two recurrences, written column by column. Multiply the second by $A$ on the left and use the first. This gives $A^{\mathsf T} A V_k = V_k B_k^{\mathsf T} B_k + \alpha_k \beta_k v_{k + 1} e_k^{\mathsf T}$. So the $v_j$ are the Lanczos vectors of $A^{\mathsf T} A$ from $v_1$, with $T_k = B_k^{\mathsf T} B_k$ (@exr:arn-gkl-normal). The singular values of $B_k$ are the square roots of the Ritz values, and they approximate the largest singular values of $A$ first. The $u_j$ give the left singular vectors. Each step costs one product with $A$ and one with $A^{\mathsf T}$.

::: algorithm alg:arn-gkl (Golub-Kahan-Lanczos bidiagonalization)
1. $v_1 \leftarrow v / \lVert v \rVert$
2. for $j = 1, 2, \dots, k$
3. | $u \leftarrow A v_j - \beta_{j - 1} u_{j - 1}$ (no subtraction for $j = 1$); orthogonalize $u$ against $u_1, \dots, u_{j - 1}$
4. | $\alpha_j \leftarrow \lVert u \rVert$, $\ u_j \leftarrow u / \alpha_j$
5. | $w \leftarrow A^{\mathsf T} u_j - \alpha_j v_j$; orthogonalize $w$ against $v_1, \dots, v_j$
6. | $\beta_j \leftarrow \lVert w \rVert$; if $\beta_j = 0$, stop
7. | $v_{j + 1} \leftarrow w / \beta_j$
:::

```go file=examples/C3/krylov/krylov.go region=gkl
for j := 0; j < k; j++ {
    u := A(V[j])
    if j > 0 {
        axpy(-beta[j-1], U[j-1], u)
    }
    for _, q := range U { // reorthogonalize against the earlier u
        axpy(-dot(q, u), q, u)
    }
    alpha = append(alpha, norm(u))
    U = append(U, scaled(1/alpha[j], u))
    w := At(U[j])
    axpy(-alpha[j], V[j], w)
    for _, q := range V { // and against the earlier v
        axpy(-dot(q, w), q, w)
    }
    beta = append(beta, norm(w))
    if beta[j] == 0 {
        return alpha, beta, U, V
    }
    V = append(V, scaled(1/beta[j], w))
}
```

The program reorthogonalizes both sequences, since they lose orthogonality as Lanczos vectors do. The test `TestGKL` takes a $30 \times 20$ matrix with the singular values $1, \dots, 20$. After 12 steps the largest singular value of $B_{12}$ agrees with 20 to $10^{-6}$, and after 20 steps all twenty singular values agree to $10^{-10}$. The same recurrence, started from $u_1 = b / \lVert b \rVert$, is the base of LSQR for least squares problems in Chapter 12.

::: check chk:arn-restart
1. An implicit restart with $m = 15$ and $p = 10$ starts from a factorization of length 15. How many products with $A$ does it take to return to length 15?
2. Why does shift-invert with $\sigma$ inside the spectrum of a symmetric positive definite $A$ need a factorization with pivoting?
3. What is the relation between $B_k$ of Golub-Kahan-Lanczos and the Lanczos matrix of $A^{\mathsf T} A$?
:::
