---
title: Preconditioning
---

Conjugate gradients need about $\sqrt{\kappa}$ steps, and the model problem has $\kappa \approx 0.4/h^{2}$. If $M \approx A$ and $M^{-1}$ is cheap to apply, then $M^{-1} A x = M^{-1} b$ has the same solution and a matrix close to the identity. The choice $M = A$ needs one step, but that step is a solve with $A$; the choice $M = I$ changes nothing. Good preconditioners lie in between, and in large computations they matter more than the choice of the Krylov method.

## Preconditioned conjugate gradients

::: definition def:itm-preconditioner (Preconditioner)
Let $A$ be symmetric positive definite. A **preconditioner** for $A$ is a symmetric positive definite matrix $M$ such that systems $Mz = r$ are cheap to solve and the eigenvalues of $M^{-1} A$ are clustered, or have a small ratio $\kappa(M^{-1} A) = \lambda_{\max}(M^{-1} A) / \lambda_{\min}(M^{-1} A)$.
:::

::: lean def:itm-preconditioner
:::

Example: for a matrix whose diagonal entries range over several orders of magnitude, the diagonal $M = D$ is a good preconditioner. It is the [Jacobi preconditioner]{.idx}. Non-example: the lower triangle $M = D - L$ of Gauss-Seidel is cheap to invert and close to $A$, but it is not symmetric, so it is not a preconditioner in the sense of the definition. The symmetric version, a forward sweep followed by a backward sweep (SSOR), gives a symmetric positive definite $M$ for $0 < \omega < 2$.

The matrix $M^{-1} A$ is not symmetric, so we cannot apply conjugate gradients to it directly. Factor $M = C C^{\mathsf T}$, for example by Cholesky, and use the symmetric matrix $\hat{A} = C^{-1} A C^{-\mathsf T}$ instead. It is similar to $M^{-1} A = C^{-\mathsf T} \bigl( C^{-1} A C^{-\mathsf T} \bigr) C^{\mathsf T}$, so it has the same eigenvalues. The system $\hat{A} y = C^{-1} b$ has the solution $y = C^{\mathsf T} x^{*}$. The useful fact is that $C$ is never needed.

::: proposition prop:itm-pcg (Preconditioned conjugate gradients) {lean="none: the proof is long: an induction on the steps that compares the two runs of the method"}
Let $A$ and $M$ be symmetric positive definite. Start from $x_0 = 0$, $r_0 = b$, $z_0 = M^{-1} r_0$, $p_0 = z_0$, and compute for $k = 0, 1, \dots$
$$ \begin{gathered} \alpha_k = \frac{r_k^{\mathsf T} z_k}{p_k^{\mathsf T} A p_k} , \quad x_{k + 1} = x_k + \alpha_k p_k , \quad r_{k + 1} = r_k - \alpha_k A p_k , \\[4pt] z_{k + 1} = M^{-1} r_{k + 1} , \quad \beta_k = \frac{r_{k + 1}^{\mathsf T} z_{k + 1}}{r_k^{\mathsf T} z_k} , \quad p_{k + 1} = z_{k + 1} + \beta_k p_k . \end{gathered} $$ {#eq:itm-pcg}
For every factorization $M = C C^{\mathsf T}$, the vectors $C^{\mathsf T} x_k$ are the conjugate gradient iterates for $\hat{A} y = C^{-1} b$. So, with $\hat{\kappa} = \kappa(M^{-1} A)$,
$$ \lVert x^{*} - x_k \rVert_A \le 2 \left( \frac{\sqrt{\hat{\kappa}} - 1}{\sqrt{\hat{\kappa}} + 1} \right)^{k} \lVert x^{*} \rVert_A . $$
:::

::: proof
Put $\hat{x}_k = C^{\mathsf T} x_k$, $\hat{r}_k = C^{-1} r_k$ and $\hat{p}_k = C^{\mathsf T} p_k$. Then $z_k = M^{-1} r_k = C^{-\mathsf T} \hat{r}_k$, so
$$ \hat{r}_k^{\mathsf T} \hat{r}_k = r_k^{\mathsf T} C^{-\mathsf T} C^{-1} r_k = r_k^{\mathsf T} z_k , \qquad \hat{p}_k^{\mathsf T} \hat{A} \hat{p}_k = p_k^{\mathsf T} C C^{-1} A C^{-\mathsf T} C^{\mathsf T} p_k = p_k^{\mathsf T} A p_k . $$
So $\alpha_k$ and $\beta_k$ are the numbers of @eq:nla-cg for $\hat{A}$. Multiply the updates of @eq:itm-pcg by $C^{\mathsf T}$ or $C^{-1}$: $\hat{x}_{k + 1} = \hat{x}_k + \alpha_k \hat{p}_k$, $\hat{r}_{k + 1} = \hat{r}_k - \alpha_k \hat{A} \hat{p}_k$, and $\hat{p}_{k + 1} = C^{\mathsf T} z_{k + 1} + \beta_k \hat{p}_k = \hat{r}_{k + 1} + \beta_k \hat{p}_k$. At the start, $\hat{x}_0 = 0$ and $\hat{p}_0 = C^{\mathsf T} C^{-\mathsf T} C^{-1} b = \hat{r}_0 = C^{-1} b$. So the hatted vectors follow @eq:nla-cg for $\hat{A} y = C^{-1} b$. The error is $y - \hat{x}_k = C^{\mathsf T}(x^{*} - x_k)$, and $\lVert C^{\mathsf T} v \rVert_{\hat{A}}^{2} = v^{\mathsf T} C \, C^{-1} A C^{-\mathsf T} C^{\mathsf T} v = \lVert v \rVert_A^{2}$. Now apply @thm:itm-cg-chebyshev to $\hat{A}$, whose condition number is $\hat{\kappa}$.
:::

The Go code differs from conjugate gradients in two lines: the solve with $M$, and $r^{\mathsf T} z$ in place of $r^{\mathsf T} r$. The preconditioner is passed as an operator that maps $r$ to $z = M^{-1} r$:

```go file=examples/C1/iterative/iterative.go region=pcg
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(p, ap)
    alpha := rz / dot(p, ap)
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    Minv(r, z) // the preconditioned residual z = M^{-1} r
    rzNew := dot(r, z)
    beta := rzNew / rz
    for i := range p {
        p[i] = z[i] + beta*p[i]
    }
    rz = rzNew
    res = append(res, norm(r)/nb)
}
```

The cost of a step is the cost of a conjugate gradient step plus one solve with $M$. Everything else in the chapter carries over: @cor:itm-cg-distinct and the cluster argument now concern the eigenvalues of $M^{-1} A$.

::: pitfall pit:itm-jacobi-constant
The Jacobi preconditioner does nothing for the model problem. Its diagonal is $(4/h^{2}) I$, a multiple of the identity, and conjugate gradients give the same iterates for $A$ and for $cA$. The Go code confirms that both take 28 steps for $m = 16$. Diagonal scaling helps only when the diagonal varies, for example when the coefficients of the differential equation jump between materials.
:::

## Incomplete Cholesky

Cholesky gives $A = L L^{\mathsf T}$ exactly, but the factor fills the band (Chapter 7). [Incomplete Cholesky]{.idx} keeps only the entries of $L$ in a fixed pattern and drops the rest. The simplest choice, called IC(0), uses the pattern of the lower triangle of $A$ itself: $L$ has nonzero entries only where $A$ has, and $L L^{\mathsf T}$ agrees with $A$ on that pattern. Then $M = L L^{\mathsf T}$ costs no more storage than $A$, and a solve with $M$ is a forward and a back substitution with about $5n$ flops each.

For the model problem, scaled by $h^{2}$, the factor has the diagonal $d_k$ and the entries $-1/d_{k - 1}$ and $-1/d_{k - m}$ for the left and lower neighbours. Entry $(k, k)$ of $L L^{\mathsf T}$ must be 4, which gives the recurrence
$$ d_k^{2} = 4 - \frac{1}{d_{k - 1}^{2}} - \frac{1}{d_{k - m}^{2}} , $$
where a term is left out when the neighbour lies on the boundary. The values start at $d = 2$ and decrease towards $\sqrt{2 + \sqrt{2}} \approx 1.848$, the positive root of $d^{2} = 4 - 2/d^{2}$, so all pivots stay positive. Meijerink and van der Vorst showed in 1977 that IC(0) exists, with positive $d_k^{2}$, for every M-matrix, a class that includes the discrete Laplacians [@meijerink1977]. For general symmetric positive definite matrices, a pivot can become negative and the method can break down.

@fig:itm-preconditioning shows the steps of conjugate gradients with and without IC(0) on the model problem. The counts are 17, 29, 52 and 100 against 28, 59, 119 and 239 for $m = 16, 32, 64, 128$. Both grow like $h^{-1}$: IC(0) does not change the order of $\kappa(M^{-1} A)$, which is still about $h^{-2}$, but it reduces the constant.

::: figure fig:itm-preconditioning {fig=c1-itm-preconditioning width=0.75}
Conjugate gradient steps to reduce the residual by $10^{8}$ on the model problem against $h$, on log scales, without a preconditioner (black) and with IC(0) (accent). Both lines have slope about $-1$. The preconditioner saves a factor between 1.6 and 2.4 in steps.
:::

An IC(0) step costs about $26n$ flops against $16n$, so the saving in work is about $1.5$ for $m = 128$. Better preconditioners keep more fill or change the diagonal, as modified incomplete Cholesky does, which makes $\hat{\kappa}$ of order $h^{-1}$ [@saad2003]. [Multigrid]{.idx} preconditioners make it independent of $h$.

@fig:itm-work puts the chapter together. It shows the work $W$, in flops, to reduce the residual by $10^{8}$ on the model problem against $n = m^{2}$. Jacobi, Gauss-Seidel and band Cholesky grow like $n^{2}$. Optimal SOR, conjugate gradients and IC(0) grow like $n^{3/2}$. For $n = 16{,}384$ the fast iterative methods are about four times cheaper than Cholesky, and the gap grows with $n$.

::: figure fig:itm-work {fig=c1-itm-work width=0.85}
The work $W$ in flops to reduce the residual of the model problem by $10^{8}$, against $n = m^{2}$ for $m = 16, 32, 64, 128$, on log scales. The steps of SOR, conjugate gradients and IC(0) are measured; those of Jacobi and Gauss-Seidel are predicted from the spectral radius. A step costs $6n$ (Jacobi, Gauss-Seidel), $8n$ (SOR), $16n$ (conjugate gradients) or $26n$ flops (IC(0)). Band Cholesky costs about $n m^{2} + 4nm$ flops.
:::

## Systems that are not symmetric

Conjugate gradients need a symmetric positive definite matrix, and so does the proof of @prop:itm-pcg. Convection terms in a differential equation make the matrix nonsymmetric. For such systems the most used method is GMRES.

::: definition def:itm-gmres (GMRES)
Let $A$ be invertible. The generalized minimal residual method, **GMRES**, takes as $x_k$ the vector of the Krylov subspace $\mathcal{K}_k(A, b)$ with the smallest residual $\lVert b - A x_k \rVert_2$.
:::

::: lean def:itm-gmres
:::

GMRES builds an orthonormal basis of $\mathcal{K}_k(A, b)$ by the Arnoldi process of Volume A2 (@prop:nla-arnoldi), and then solves a small least squares problem [@saad1986]. Like conjugate gradients, it ends in at most $n$ steps in exact arithmetic, and its residual is $\min \lVert p(A) b \rVert_2$ over $p \in \mathcal{P}_k$. Unlike conjugate gradients, it has no short recurrence: step $k$ needs all $k$ basis vectors, so the work and storage grow with $k$. In practice one restarts it after a fixed number of steps, and the restarted method can stall.

Example: for a normal matrix $A$, the GMRES residual satisfies $\lVert r_k \rVert_2 \le \min_{p \in \mathcal{P}_k} \max_i \lvert p(\lambda_i) \rvert \, \lVert b \rVert_2$. Non-example: for a matrix far from normal this bound fails in general, and the eigenvalues do not decide the speed of GMRES [@greenbaum1997].

::: check chk:itm-preconditioning
1. Why does $M = A$ make preconditioned conjugate gradients end in one step, and why is it useless?
2. What is $\hat{\kappa}$ for the Jacobi preconditioner applied to $\operatorname{diag}(1, 10, 100, 1000)$?
3. How much storage does GMRES need after 50 steps for $n = 10^{6}$?
:::
