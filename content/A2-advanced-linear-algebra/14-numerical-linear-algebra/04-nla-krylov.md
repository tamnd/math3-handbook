---
title: Krylov methods
---

The matrices of science and engineering are often large and sparse: $n$ is $10^6$, and each row has a few nonzero entries. Then $Av$ costs a few times $n$ operations, while a dense factorization would cost $n^3$ and fill the matrix. Krylov methods use $A$ only through products $Av$, and they look for the answer in the span of the vectors that these products produce.

::: definition def:nla-krylov-subspace (Krylov subspace)
Let $A$ be an $n \times n$ matrix and $b \neq 0$. The **Krylov subspace** of order $k$ is
$$ \mathcal{K}_k(A, b) = \operatorname{span} \{ b, Ab, A^2 b, \dots, A^{k - 1} b \} . $$
:::

::: lean def:nla-krylov-subspace
:::

The vectors $A^j b$ turn toward the dominant eigenvector, as in the power method, so they are a poor basis. The Arnoldi method [@arnoldi1951] builds an orthonormal basis instead, by Gram-Schmidt: $q_1 = b / \lVert b \rVert_2$, and for $j = 1, 2, \dots$ it sets $w = A q_j$, $h_{ij} = q_i^{\mathsf T} w$ for $i \le j$, $w \leftarrow w - \sum_{i \le j} h_{ij} q_i$, $h_{j + 1, j} = \lVert w \rVert_2$ and $q_{j + 1} = w / h_{j + 1, j}$.

::: proposition prop:nla-arnoldi (The Arnoldi relation) {lean="none: this library has only the last claim on the eigenvalues, not the Arnoldi relation itself"}
If the Arnoldi method runs $k$ steps with $h_{j + 1, j} \neq 0$ for $j < k$, then $q_1, \dots, q_k$ is an orthonormal basis of $\mathcal{K}_k(A, b)$. With $Q_k = [q_1 \cdots q_k]$ and the $k \times k$ upper Hessenberg $H_k = (h_{ij})$,
$$ A Q_k = Q_k H_k + h_{k + 1, k} \, q_{k + 1} e_k^{\mathsf T} , \qquad H_k = Q_k^{\mathsf T} A Q_k . $$ {#eq:nla-arnoldi}
If $h_{k + 1, k} = 0$, then $\mathcal{K}_k(A, b)$ is invariant under $A$, and every eigenvalue of $H_k$ is an eigenvalue of $A$.
:::

::: proof
The vectors are orthonormal by the construction of Gram-Schmidt. If $q_j \in \mathcal{K}_j$, then $A q_j \in \mathcal{K}_{j + 1}$, so by induction $q_{j + 1} \in \mathcal{K}_{j + 1}$, and $k$ orthonormal vectors in $\mathcal{K}_k$ span it. Column $j$ of @eq:nla-arnoldi is the line $h_{j + 1, j} q_{j + 1} = A q_j - \sum_{i \le j} h_{ij} q_i$ of the method. Multiply @eq:nla-arnoldi on the left by $Q_k^{\mathsf T}$ and use $Q_k^{\mathsf T} q_{k + 1} = 0$ to get $H_k = Q_k^{\mathsf T} A Q_k$. If $h_{k + 1, k} = 0$, then $A Q_k = Q_k H_k$, so $\mathcal{K}_k$ is invariant, and $H_k y = \theta y$ gives $A (Q_k y) = \theta Q_k y$.
:::

The eigenvalues of $H_k$ are the Ritz values. They approximate eigenvalues of $A$, first the ones at the edges of the spectrum.

## The Lanczos method

If $A$ is symmetric, then $H_k = Q_k^{\mathsf T} A Q_k$ is symmetric and Hessenberg, so it is tridiagonal. Write $\alpha_j = h_{jj}$ and $\beta_j = h_{j + 1, j}$. Then the sum in the Arnoldi method has only two terms, and
$$ \beta_j q_{j + 1} = A q_j - \alpha_j q_j - \beta_{j - 1} q_{j - 1} . $$ {#eq:nla-lanczos}
This three-term recurrence is the method of C. Lanczos [@lanczos1950] (@exr:nla-lanczos-from-arnoldi). Each step needs one product $Aq_j$ and two earlier vectors. In floating point the $q_j$ lose their orthogonality as the Ritz values converge, and copies of the converged values appear. The code below orthogonalizes each new vector again against all the earlier ones when `reorth` is set, which costs more but keeps the basis orthonormal.

```go file=examples/A2/lanczos/lanczos.go region=lanczos
for j := 0; j < k; j++ {
    w := make([]float64, n)
    for i := range a {
        w[i] = dot(a[i], q)
    }
    size := math.Sqrt(dot(w, w))
    al := dot(w, q)
    for i := range w {
        w[i] -= al*q[i] + b*prev[i]
    }
    if reorth {
        for _, u := range basis {
            d := dot(w, u)
            for i := range w {
                w[i] -= d * u[i]
            }
        }
    }
    alpha = append(alpha, al)
    b = math.Sqrt(dot(w, w))
    if j == k-1 || b <= 1e-12*size { // beta is 0 up to rounding
        break
    }
    beta = append(beta, b)
    prev = q
    q = make([]float64, n)
    for i := range q {
        q[i] = w[i] / b
    }
    basis = append(basis, q)
}
```

The tridiagonal $T_k$ is a leading block of $T_{k + 1}$, so by @cor:man-interlacing its eigenvalues interlace. The largest Ritz value grows with $k$ toward $\lambda_{\max}$ and the smallest falls toward $\lambda_{\min}$ (@exr:nla-ritz-bounds). @fig:nla-ritz-values shows the extreme values settling first.

::: figure fig:nla-ritz-values {fig=a2-nla-ritz-values width=0.95}
The Ritz values of $k$ Lanczos steps, for $k = 1, \dots, 20$, for a diagonal matrix of order 102 with 100 eigenvalues spread evenly over $[0, 2]$ and two more at $2.5$ and $3$ (ticks on the right). The values at $3$ and $2.5$ agree with the eigenvalues to ten digits at $k = 20$, while the values inside $[0, 2]$ still move.
:::

## Conjugate gradients

Let $A$ be symmetric positive definite and $x = A^{-1} b$. The A-norm $\lVert v \rVert_A = (v^{\mathsf T} A v)^{1/2}$ is a norm, since $A$ is positive definite. The **conjugate gradient method** of M. Hestenes and E. Stiefel [@hestenes1952] starts from $x_0 = 0$, $r_0 = p_0 = b$, and for $k = 0, 1, \dots$ while $r_k \neq 0$ computes
$$ \alpha_k = \frac{r_k^{\mathsf T} r_k}{p_k^{\mathsf T} A p_k} , \quad x_{k + 1} = x_k + \alpha_k p_k , \quad r_{k + 1} = r_k - \alpha_k A p_k , \quad \beta_k = \frac{r_{k + 1}^{\mathsf T} r_{k + 1}}{r_k^{\mathsf T} r_k} , \quad p_{k + 1} = r_{k + 1} + \beta_k p_k . $$ {#eq:nla-cg}
In Go the loop needs one product with $A$ and two inner products per step:

```go file=examples/A2/cg/cg.go region=cg
for k := 1; k <= maxSteps && math.Sqrt(rr) > stop; k++ {
    for i := range a {
        ap[i] = dot(a[i], p)
    }
    alpha := rr / dot(p, ap) // the step that minimizes the A-norm of the error along p
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    rrNew := dot(r, r)
    beta := rrNew / rr // makes the next direction A-orthogonal to p
    for i := range p {
        p[i] = r[i] + beta*p[i]
    }
    rr = rrNew
    res = append(res, math.Sqrt(rr))
    if visit != nil {
        visit(k, x)
    }
}
```

::: theorem thm:nla-cg-optimal (Conjugate gradients minimize the error) {lean="none: the proof needs the orthogonality of the residuals of conjugate gradients by an induction on the steps, and it is long"}
If $r_0, \dots, r_{k - 1} \neq 0$, then $x_k$ is the unique vector of $\mathcal{K}_k(A, b)$ that minimizes $\lVert x - y \rVert_A$ over $y \in \mathcal{K}_k(A, b)$. The residuals $r_0, \dots, r_k$ are orthogonal, so $r_k = 0$ for some $k \le n$ and then $x_k = x$.
:::

::: proof
We show by induction on $k$: (a) $\mathcal{K}_k = \operatorname{span}\{p_0, \dots, p_{k - 1}\} = \operatorname{span}\{r_0, \dots, r_{k - 1}\}$ and $x_k \in \mathcal{K}_k$; (b) $r_k^{\mathsf T} r_j = 0$ for $j < k$; (c) $p_k^{\mathsf T} A p_j = 0$ for $j < k$. Part (a) follows from @eq:nla-cg, since $r_k = r_{k - 1} - \alpha_{k - 1} A p_{k - 1}$ and $p_k = r_k + \beta_{k - 1} p_{k - 1}$. Also $p_k^{\mathsf T} r_k = r_k^{\mathsf T} r_k > 0$ by (b), so $p_k \neq 0$ and $\alpha_k$ exists.

For (b), $r_k^{\mathsf T} r_j = r_{k - 1}^{\mathsf T} r_j - \alpha_{k - 1} p_{k - 1}^{\mathsf T} A r_j$. If $j < k - 1$, both terms are 0: the first by induction, the second by (c), since $r_j$ lies in the span of $p_j$ and $p_{j - 1}$. If $j = k - 1$, then $p_{k - 1}^{\mathsf T} A r_{k - 1} = p_{k - 1}^{\mathsf T} A p_{k - 1}$ by (c), and the choice of $\alpha_{k - 1}$ makes the difference 0. For (c), $p_k^{\mathsf T} A p_j = r_k^{\mathsf T} A p_j + \beta_{k - 1} p_{k - 1}^{\mathsf T} A p_j$. If $j < k - 1$, then $A p_j = (r_j - r_{j + 1}) / \alpha_j$ is orthogonal to $r_k$ by (b), and the second term is 0 by induction. If $j = k - 1$, the first term is $-r_k^{\mathsf T} r_k / \alpha_{k - 1}$ and the second is $+r_k^{\mathsf T} r_k / \alpha_{k - 1}$.

Now let $e_k = x - x_k$. Then $A e_k = b - A x_k = r_k$, which is orthogonal to $\mathcal{K}_k$ by (a) and (b). For $y \in \mathcal{K}_k$ the cross term in $\lVert x - y \rVert_A^2 = \lVert e_k + (x_k - y) \rVert_A^2$ is $2 (x_k - y)^{\mathsf T} r_k = 0$. So $\lVert x - y \rVert_A^2 = \lVert e_k \rVert_A^2 + \lVert x_k - y \rVert_A^2$, which is least exactly at $y = x_k$. At most $n$ nonzero vectors of $\mathbb{R}^n$ are orthogonal, so some $r_k$ with $k \le n$ is 0.
:::

The theorem turns the speed of the method into a question about polynomials. A vector $y \in \mathcal{K}_k$ is $q(A) b$ for a polynomial $q$ of degree less than $k$, and then $x - y = p(A) x$ with $p(t) = 1 - t q(t)$. Expand $x$ in orthonormal eigenvectors of $A$ to get $\lVert p(A) x \rVert_A \le \max_i \lvert p(\lambda_i) \rvert \, \lVert x \rVert_A$. Chebyshev polynomials make the maximum small on $[\lambda_{\min}, \lambda_{\max}]$ (@exr:nla-cg-chebyshev), and with $\kappa = \lambda_{\max} / \lambda_{\min}$ this gives
$$ \lVert x - x_k \rVert_A \le \min_{p(0) = 1, \ \deg p \le k} \ \max_i \lvert p(\lambda_i) \rvert \, \lVert x \rVert_A \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^{k} \lVert x \rVert_A . $$ {#eq:nla-cg-bound}

So about $\sqrt{\kappa}$ steps gain each digit, against about $\kappa$ steps for the method of steepest descent. A matrix with only $m$ distinct eigenvalues needs at most $m$ steps, since some $p$ of degree $m$ vanishes at all of them. @fig:nla-cg-convergence compares the bound with the actual error. In practice one solves $M^{-1} A x = M^{-1} b$ with a preconditioner $M$ that makes $\kappa$ small, a topic of C3.

::: figure fig:nla-cg-convergence {fig=a2-nla-cg-convergence width=0.95}
The relative A-norm error of conjugate gradients against the step $k$, for diagonal matrices of order 300 with the eigenvalues spread evenly over $[1, \kappa]$, for $\kappa = 10$ and $\kappa = 1000$. The dashed lines are the bound @eq:nla-cg-bound. For $\kappa = 1000$ the error falls faster than the bound in the later steps, because the bound uses only the ends of the spectrum.
:::

::: check chk:nla-krylov
1. Find $\mathcal{K}_3(A, e_1)$ for the $4 \times 4$ shift matrix $A$ with $A e_j = e_{j + 1}$ and $A e_4 = 0$.
2. Why is the Hessenberg matrix of the Arnoldi method tridiagonal when $A$ is symmetric?
3. About how many conjugate gradient steps gain 10 digits when $\kappa = 10^4$, by @eq:nla-cg-bound?
:::
