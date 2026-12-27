---
title: Restarting and interior eigenvalues
---

The Arnoldi process stores $k$ vectors and spends $2 n k^{2}$ flops on orthogonalization, and full reorthogonalization gives Lanczos the same storage and, with two passes, twice the flops. For $n = 10^{6}$ the storage limits $k$ to a few hundred. When the wanted Ritz values have not converged by then, we must restart. This section shows how to restart without losing what the basis has found, and how to reach eigenvalues inside the spectrum.

## Restarting with a polynomial filter

With $k$ wanted eigenvalues it is better to restart with a basis of $k$ vectors than with a single Ritz vector. By @thm:arn-minimal, the start vector decides what the Krylov space can find. A good new start vector is $\psi(A) v_1$, where the polynomial $\psi$ is small on the unwanted part of the spectrum and large on the wanted part. Then the components of the start vector along the unwanted eigenvectors become small.

The Ritz values themselves tell where the unwanted part is. Sorensen [@sorensen1992] saw that the shifted QR steps of @thm:nla-qr-step, the steps of the QR algorithm of Chapter 7, apply such a filter to a whole Arnoldi factorization, with no new products with $A$.

::: definition def:arn-implicit-restart (Implicit restart) {lean="none: a definition of an algorithm by a sequence of shifted QR steps, and Mathlib has no QR factorization of a matrix"}
Let $A V_m = V_m H_m + f_m e_m^{\mathsf T}$ be an Arnoldi factorization of length $m = k + p$, with $V_m^{\mathsf T} V_m = I$, $V_m^{\mathsf T} f_m = 0$ and $H_m$ unreduced upper Hessenberg. Choose shifts $\mu_1, \dots, \mu_p$. For $j = 1, \dots, p$, factor $H - \mu_j I = Q_j R_j$ and replace $H$ by $Q_j^{\mathsf T} H Q_j$, starting from $H = H_m$. Let $Q = Q_1 \cdots Q_p$ and $H^{+} = Q^{\mathsf T} H_m Q$. The **implicit restart** keeps
$$ V_k^{+} = V_m Q \begin{bmatrix} I_k \\ 0 \end{bmatrix} , \qquad H_k^{+} = \text{the leading } k \times k \text{ block of } H^{+} , \qquad f_k^{+} = h^{+}_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f_m , $$
where $q_{mk}$ is the entry $(m, k)$ of $Q$. Then it runs $p$ more Arnoldi steps from this factorization of length $k$.
:::

The exact shifts are the $p$ unwanted Ritz values, the eigenvalues of $H_m$ farthest from the wanted part of the spectrum. They are the usual choice.

::: theorem thm:arn-implicit-restart (Implicit restart) {lean="none: the statement is about the algorithm of def:arn-implicit-restart, which is also not stated, and it needs the QR factorization, which Mathlib does not have"}
In the setting of @def:arn-implicit-restart, let $\psi(t) = (t - \mu_1) \cdots (t - \mu_p)$. Since $H_m$ is unreduced, $v_1, \dots, A^{m - 1} v_1$ are independent and $\psi(A) v_1 \ne 0$. Then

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

With exact shifts, @exr:arn-restart-exact-shift shows that the eigenvalues of $H_k^{+}$ are the $k$ wanted Ritz values of $H_m$.

For symmetric $A$ the matrix $H_m$ is the tridiagonal $T_m$, and the shifted QR steps keep it tridiagonal. This is the implicitly restarted Lanczos method of @alg:arn-irlm. The Go function `IRLM` uses full reorthogonalization, which costs little for $m = k + p$ small. The test is $\lVert f_m \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$ for each wanted Ritz pair, by @prop:arn-residual.

::: algorithm alg:arn-irlm (Implicitly restarted Lanczos method)
1. run $m = k + p$ Lanczos steps with full reorthogonalization: $A V_m = V_m T_m + f e_m^{\mathsf T}$
2. repeat
3. | find the eigenpairs $(\theta_i, s_i)$ of $T_m$; if the $k$ largest have $\lVert f \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$, stop
4. | $Q \leftarrow I$; for $j = 1, \dots, p$, with $\mu_j$ the $j$-th smallest Ritz value
5. | | factor $T_m - \mu_j I = Q_j R_j$; $T_m \leftarrow Q_j^{\mathsf T} T_m Q_j$; $Q \leftarrow Q Q_j$
6. | $f \leftarrow t_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f$; $V_k \leftarrow$ the first $k$ columns of $V_m Q$
7. | extend $V_k$, $T_k$ and $f$ by $p$ Lanczos steps to length $m$
:::

@fig:arn-restart runs the method on $A = \operatorname{diag}(1, \dots, 100)$ with $k = 5$ and $p = 10$. The cost is $15 + 16 \cdot 10 = 175$ products with $A$ and storage for 16 vectors.

::: figure fig:arn-restart {fig=c3-arn-restart width=0.9}
The implicitly restarted Lanczos method for the five largest eigenvalues of $A = \operatorname{diag}(1, \dots, 100)$ from the vector of ones, with $m = 15$ and $p = 10$. (a) The filter polynomial $\lvert \psi(t) / \psi(100) \rvert$ of the first restart on a log scale. Its roots, marked as dots, are the ten smallest Ritz values of $T_{15}$. The program checks that it is at most $0.013$ on $[1, 80]$. (b) The errors of the five wanted Ritz values after each restart. The method stops after 16 restarts with all five errors below $10^{-12}$, at the cost of 175 products with $A$.
:::

Implicit restarts are the base of ARPACK [@lehoucq1998], the library behind the `eigs` functions of several systems. Stewart's Krylov-Schur method [@stewart2002] does the same filtering with a Schur form of $H_m$ in place of the QR steps. It makes it simpler to keep converged Ritz vectors fixed in the basis.

## Interior eigenvalues by shift-invert

The Krylov methods find the eigenvalues at the ends of the spectrum first, by @thm:arn-kaniel-paige. To find the eigenvalues near a point $\sigma$ inside the spectrum, we run the process on $(A - \sigma I)^{-1}$. Its eigenvalues are $1 / (\lambda_i - \sigma)$, and those of largest modulus belong to the $\lambda_i$ nearest $\sigma$. This is inverse iteration (@prop:evc-inverse-rate) with a Krylov space in place of one vector. We factor $A - \sigma I$ once, with a sparse factorization and an ordering of @sec:spm-nested-dissection, and each step solves a system with the factors. Since $A - \sigma I$ is indefinite when $\sigma$ lies inside the spectrum, the factorization needs pivoting, and Cholesky does not apply.

::: check chk:arn-restart
1. An implicit restart with $m = 15$ and $p = 10$ starts from a factorization of length 15. How many products with $A$ does it take to return to length 15?
2. Why does shift-invert with $\sigma$ inside the spectrum of a symmetric positive definite $A$ need a factorization with pivoting?
3. Why does the QR part of an implicit restart need no products with $A$?
:::
