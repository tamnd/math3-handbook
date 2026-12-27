---
title: CG for least squares
---

Let $A$ be a real $m \times n$ matrix of full column rank, and $x_{\mathrm{LS}}$ the solution of $\min_x \lVert b - A x \rVert$. The normal equations $A^{\mathsf T} A x = A^{\mathsf T} b$ have a symmetric positive definite matrix, so CG applies to them. For a large sparse $A$ we never form $A^{\mathsf T} A$; we multiply by $A$ and by $A^{\mathsf T}$.

## CGNR and CGNE

::: definition def:cgm-cgnr (CGNR) {lean="none: a definition of an algorithm by a change of the pseudocode of alg:cgm-cg"}
**CGNR**, also called **CGLS**, is @alg:cgm-cg applied to $A^{\mathsf T} A x = A^{\mathsf T} b$ from $x_0 = 0$, with each product $A^{\mathsf T} A p$ computed as $A^{\mathsf T} (A p)$ and the residual $r_k = b - A x_k$ updated instead of $A^{\mathsf T} r_k$.
:::

By @eq:cgm-pythagoras, $x_k$ minimizes $\lVert x - x_{\mathrm{LS}} \rVert_{A^{\mathsf T} A} = \lVert A (x - x_{\mathrm{LS}}) \rVert$ over $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$. Since $b - A x_{\mathrm{LS}}$ is orthogonal to the range of $A$,
$$ \lVert b - A x \rVert^{2} = \lVert b - A x_{\mathrm{LS}} \rVert^{2} + \lVert A (x - x_{\mathrm{LS}}) \rVert^{2} , $$ {#eq:cgm-ls-pythagoras}
so CGNR minimizes the residual norm over that space. CGNE applies CG to $A A^{\mathsf T} y = b$ with $x = A^{\mathsf T} y$, for a consistent system with $A$ of full row rank; it minimizes the error $\lVert x - x^{*} \rVert$ instead.

::: algorithm alg:cgm-cgls (CGLS)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $s_0 \leftarrow A^{\mathsf T} b$, $p_0 \leftarrow s_0$
2. for $k = 0, 1, 2, \dots$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow \lVert s_k \rVert^{2} / \lVert q \rVert^{2}$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$, $\ s_{k + 1} \leftarrow A^{\mathsf T} r_{k + 1}$
5. | $\beta_k \leftarrow \lVert s_{k + 1} \rVert^{2} / \lVert s_k \rVert^{2}$, $\ p_{k + 1} \leftarrow s_{k + 1} + \beta_k p_k$
:::

The price is the condition number.

::: proposition prop:cgm-cgnr-rate (The rate of CGNR) {lean="none: it follows from the Chebyshev bound for CG, cor:cgm-kappa-bound, applied to A^T A, which is also not stated"}
Let $\kappa = \kappa(A) = \sigma_{\max}(A)/\sigma_{\min}(A)$. Then CGNR satisfies
$$ \lVert A (x_k - x_{\mathrm{LS}}) \rVert \le 2 \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{k} \lVert A x_{\mathrm{LS}} \rVert . $$
:::

::: proof
The eigenvalues of $A^{\mathsf T} A$ are the squares of the singular values of $A$, so $\kappa(A^{\mathsf T} A) = \kappa^{2}$ and $\sqrt{\kappa(A^{\mathsf T} A)} = \kappa$. Apply @cor:cgm-kappa-bound with $e_0 = x_{\mathrm{LS}}$.
:::

So CGNR has the rate of CG for $\kappa(A)^{2}$, and it needs about $\kappa(A)$ steps where CG on a symmetric positive definite matrix with the same $\kappa$ would need $\sqrt{\kappa}$.

## LSQR

C. C. Paige and M. A. Saunders built a method with the same iterates from the bidiagonalization of Golub and Kahan, in its Lanczos form [@paige1982]. Chapter 5 reduced $A$ to bidiagonal form by reflections (@thm:svdc-golub-kahan). Here the bidiagonal matrix is built column by column from products with $A$ and $A^{\mathsf T}$. Paige and Saunders write $\alpha_j$ and $\beta_j$ for its entries; in this chapter these letters belong to CG, so we write $\mu_j$ and $\nu_j$.

Set $\nu_1 u_1 = b$ and $\mu_1 v_1 = A^{\mathsf T} u_1$, and for $j \ge 1$
$$ \nu_{j + 1} u_{j + 1} = A v_j - \mu_j u_j , \qquad \mu_{j + 1} v_{j + 1} = A^{\mathsf T} u_{j + 1} - \nu_{j + 1} v_j , $$ {#eq:cgm-gkl}
with each $\mu_j, \nu_j > 0$ chosen to make the vector a unit vector. In exact arithmetic the $u_j$ are orthonormal, the $v_j$ are orthonormal, and
$$ A V_k = U_{k + 1} B_k , $$ {#eq:cgm-gkl-relation}
where $B_k$ is the $(k + 1) \times k$ lower bidiagonal matrix with the diagonal $\mu_1, \dots, \mu_k$ and the entries $\nu_2, \dots, \nu_{k + 1}$ below it (@exr:cgm-lsqr-cgls).

::: definition def:cgm-lsqr (LSQR) {lean="none: a definition of an algorithm by the Golub-Kahan bidiagonalization and Givens rotations, and Mathlib has neither"}
**LSQR** takes $x_k = V_k y_k$, where $y_k$ minimizes $\lVert \nu_1 e_1 - B_k y \rVert$. It solves this small problem by Givens rotations, updated at each step, as GMRES does in Chapter 11.
:::

By @eq:cgm-gkl-relation and $b = \nu_1 U_{k + 1} e_1$, $\lVert b - A V_k y \rVert = \lVert \nu_1 e_1 - B_k y \rVert$. So LSQR minimizes the residual over the span of $V_k$.

::: theorem thm:cgm-lsqr-cgls (LSQR and CGLS agree) {lean="none: the statement compares LSQR and CGLS, def:cgm-lsqr and def:cgm-cgnr, which are algorithms in pseudocode and are not modelled in Lean"}
Let $A$ have full column rank, and let neither process stop before step $k$. In exact arithmetic the $k$-th iterates of LSQR and of CGLS are equal: both are the unique minimizer of $\lVert b - A x \rVert$ over $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$.
:::

::: proof
For CGLS this is @eq:cgm-ls-pythagoras. For LSQR, $v_1$ is a multiple of $A^{\mathsf T} b$, and @eq:cgm-gkl gives $A^{\mathsf T} A v_j = \mu_{j + 1} \nu_{j + 1} v_{j + 1} + (\mu_j^{2} + \nu_{j + 1}^{2}) v_j + \mu_j \nu_j v_{j - 1}$, a three-term recurrence. So the $v_j$ are the Lanczos vectors of $A^{\mathsf T} A$ from $A^{\mathsf T} b$, and $V_k$ spans $\mathcal{K}_k(A^{\mathsf T} A, A^{\mathsf T} b)$. LSQR minimizes $\lVert b - A x \rVert$ over the same space. The minimizer is unique, because $x \mapsto A x$ is one-to-one and the squared residual norm is a strictly convex function of $A x$.
:::

The rotations need only a few numbers per step.

::: algorithm alg:cgm-lsqr (LSQR)
1. $\nu_1 u_1 \leftarrow b$, $\ \mu_1 v_1 \leftarrow A^{\mathsf T} u_1$, $\ x \leftarrow 0$, $\ w \leftarrow v_1$, $\ \bar\rho \leftarrow \mu_1$, $\ \bar\varphi \leftarrow \nu_1$
2. for $k = 1, 2, \dots$
3. | find $u_{k + 1}, \nu_{k + 1}, v_{k + 1}, \mu_{k + 1}$ by @eq:cgm-gkl
4. | $\rho \leftarrow (\bar\rho^{2} + \nu_{k + 1}^{2})^{1/2}$, $\ c \leftarrow \bar\rho/\rho$, $\ s \leftarrow \nu_{k + 1}/\rho$
5. | $\varphi \leftarrow c \bar\varphi$, $\ \bar\varphi \leftarrow s \bar\varphi$, $\ \bar\rho \leftarrow -c \mu_{k + 1}$
6. | $x \leftarrow x + (\varphi/\rho) w$, $\ w \leftarrow v_{k + 1} - (s \mu_{k + 1}/\rho) w$
:::

```go file=examples/C3/cg/cg.go region=lsqr
for k := 0; k < maxIter; k++ {
    Av := A(v) // the next pair of Golub-Kahan vectors
    for i := range u {
        u[i] = Av[i] - alpha*u[i]
    }
    beta = norm(u)
    if beta > 0 {
        for i := range u {
            u[i] /= beta
        }
    }
    Atu := At(u)
    for i := range v {
        v[i] = Atu[i] - beta*v[i]
    }
    alpha = norm(v)
    if alpha > 0 {
        for i := range v {
            v[i] /= alpha
        }
    }
    rho := math.Hypot(rhoBar, beta) // the rotation that removes beta
    c, s := rhoBar/rho, beta/rho
    theta := s * alpha
    rhoBar = -c * alpha
    phi := c * phiBar
    phiBar = s * phiBar
    axpy(phi/rho, w, x)
    for i := range w {
        w[i] = v[i] - theta/rho*w[i]
    }
    xs = append(xs, append([]float64(nil), x...))
    if alpha == 0 || beta == 0 {
        break
    }
}
```

In floating point the methods differ. @fig:cgm-lsqr solves a $100 \times 50$ problem with $\kappa(A) = 1000$ by LSQR, by CGLS, and by CG on the formed matrix $A^{\mathsf T} A$. The three agree within 10 percent up to step 60. The error falls below $10^{-6}$ near step 260 for LSQR, 300 for CGLS, and 310 with $A^{\mathsf T} A$ formed. At step 400 the error is about $10^{-13}$ for LSQR, and between $10^{-12}$ and $10^{-10}$ for the other two. Forming $A^{\mathsf T} A$ commits rounding errors that the problem in $A$ does not have, and LSQR, with its orthogonal steps, loses least.

::: figure fig:cgm-lsqr {fig=c3-cgm-lsqr width=0.85}
The relative error $\lVert x_k - x_{\mathrm{LS}} \rVert / \lVert x_{\mathrm{LS}} \rVert$ of LSQR, CGLS (dashed) and CG on the formed $A^{\mathsf T} A$, for a $100 \times 50$ matrix with singular values $10^{-3j/49}$. The curves agree up to step 60 and separate later.
:::

::: check chk:cgm-normal
1. Why does CGNR minimize the residual norm and not only $\lVert A (x - x_{\mathrm{LS}}) \rVert$?
2. How many steps does @prop:cgm-steps give for CGNR with $\kappa(A) = 10$ and $\varepsilon = 10^{-6}$?
3. Why is $B_k^{\mathsf T} B_k$ tridiagonal?
:::
