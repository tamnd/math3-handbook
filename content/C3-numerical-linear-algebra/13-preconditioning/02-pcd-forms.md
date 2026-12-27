---
title: Three ways to precondition
---

C1 defined a preconditioner for a symmetric positive definite $A$ and proved that PCG is CG on $\hat{A} = C^{-1} A C^{-\mathsf T}$ for any factorization $M = C C^{\mathsf T}$ (@prop:itm-pcg, recalled). We do not prove that again. We add what Chapter 12 makes visible: the space that PCG searches, the inner product in which its residuals are orthogonal, and the Lanczos matrix hidden in its coefficients. Then we leave symmetry behind and ask what GMRES minimizes when $M$ sits on the left, on the right or on both sides.

## PCG as CG in another inner product

::: proposition prop:pcd-pcg (What PCG minimizes) {lean="none: the statement is about the iterates of the PCG recurrence, and the CG iteration is not modelled in Lean"}
Let $A$ and $M$ be symmetric positive definite, and let $x_k$, $r_k$, $\alpha_k$ and $\beta_k$ come from the PCG recurrence @eq:itm-pcg with $x_0 = 0$.

1. $x_k$ minimizes $\lVert x^{*} - x \rVert_A$ over $x \in \mathcal{K}_k(M^{-1} A, M^{-1} b)$.
2. $r_i^{\mathsf T} M^{-1} r_j = 0$ for $i \ne j$.
3. The numbers $\alpha_0, \dots, \alpha_{k - 1}$ and $\beta_0, \dots, \beta_{k - 2}$ give the Lanczos matrix $J_k$ of $\hat{A}$ by the formulas of @thm:cgm-lanczos-cg, and the eigenvalues of $J_k$ lie in $[\lambda_{\min}(M^{-1} A), \lambda_{\max}(M^{-1} A)]$.
:::

::: proof
Write $M = C C^{\mathsf T}$, $\hat{x}_k = C^{\mathsf T} x_k$ and $\hat{r}_k = C^{-1} r_k$. By @prop:itm-pcg the $\hat{x}_k$ are the CG iterates for $\hat{A} y = \hat{b}$ with $\hat{b} = C^{-1} b$, and $\alpha_k$, $\beta_k$ are their coefficients.

For the first claim, @thm:cgm-lanczos-cg and @prop:cgm-conjugate-directions say that $\hat{x}_k$ minimizes $\lVert y^{*} - y \rVert_{\hat{A}}$ over $y \in \mathcal{K}_k(\hat{A}, \hat{b})$. Put $y = C^{\mathsf T} x$. Then $\lVert y^{*} - y \rVert_{\hat{A}} = \lVert x^{*} - x \rVert_A$, as in the proof in C1. Also
$$ C^{-\mathsf T} \hat{A}^{j} \hat{b} = C^{-\mathsf T} ( C^{-1} A C^{-\mathsf T} )^{j} C^{-1} b = ( M^{-1} A )^{j} M^{-1} b , $$ {#eq:pcd-krylov-map}
so $C^{-\mathsf T}$ maps $\mathcal{K}_k(\hat{A}, \hat{b})$ onto $\mathcal{K}_k(M^{-1} A, M^{-1} b)$.

For the second, the residuals of CG are orthogonal (@thm:cgm-lanczos-cg, part 1, says they are multiples of the Lanczos vectors). So $0 = \hat{r}_i^{\mathsf T} \hat{r}_j = r_i^{\mathsf T} C^{-\mathsf T} C^{-1} r_j = r_i^{\mathsf T} M^{-1} r_j$.

For the third, the coefficients are those of CG on $\hat{A}$, so @thm:cgm-lanczos-cg applies to $\hat{A}$ word for word. $J_k = V_k^{\mathsf T} \hat{A} V_k$ for orthonormal $V_k$, so its eigenvalues lie between the extreme eigenvalues of $\hat{A}$. These are the eigenvalues of $M^{-1} A = C^{-\mathsf T} \hat{A} C^{\mathsf T}$.
:::

The third part is useful in practice. PCG never forms $\hat{A}$, yet after a run the tridiagonal $J_k$ costs nothing, and its extreme eigenvalues estimate $\kappa(M^{-1} A)$ from inside. The Go package does this with a Sturm count, and it gives the values of @fig:pcd-kappa-h to a relative error below $2 \times 10^{-3}$.

::: algorithm alg:pcd-pcg (Preconditioned conjugate gradients)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $z_0 \leftarrow M^{-1} r_0$, $p_0 \leftarrow z_0$
2. for $k = 0, 1, 2, \dots$ until $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow r_k^{\mathsf T} z_k / p_k^{\mathsf T} q$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$
5. | $z_{k + 1} \leftarrow M^{-1} r_{k + 1}$, $\ \beta_k \leftarrow r_{k + 1}^{\mathsf T} z_{k + 1} / r_k^{\mathsf T} z_k$
6. | $p_{k + 1} \leftarrow z_{k + 1} + \beta_k p_k$, and keep $\alpha_k$ and $\beta_k$ for $J_k$
:::

```go file=examples/C3/precond/precond.go region=pcg
n := len(b)
x = make([]float64, n)
r := append([]float64(nil), b...)
z := Minv(r)
p := append([]float64(nil), z...)
rz, nb := dot(r, z), norm(b)
res = []float64{1}
for k := 0; k < maxIter && res[k] > tol; k++ {
    q := A(p)
    a := rz / dot(p, q)
    for i := range x {
        x[i] += a * p[i]
        r[i] -= a * q[i]
    }
    res = append(res, norm(r)/nb)
    z = Minv(r) // the preconditioned residual
    rzNew := dot(r, z)
    bk := rzNew / rz
    for i := range p {
        p[i] = z[i] + bk*p[i]
    }
    rz = rzNew
    alpha, beta = append(alpha, a), append(beta, bk)
}
```

## Left, right and split

For a nonsymmetric $A$ there is no $\hat{A}$ to keep symmetric, and $M$ can be placed in three ways.

::: definition def:pcd-split (Left, right and split preconditioning)
Let $A$ and $M = M_1 M_2$ be invertible. **Left preconditioning** applies a Krylov method to $M^{-1} A x = M^{-1} b$. **Right preconditioning** applies it to $A M^{-1} u = b$ and returns $x = M^{-1} u$. **Split preconditioning** applies it to $M_1^{-1} A M_2^{-1} u = M_1^{-1} b$ and returns $x = M_2^{-1} u$.
:::

::: lean def:pcd-split
:::

Left and right are the cases $M_2 = I$ and $M_1 = I$ of the split form. PCG is the split form with $M_1 = C$ and $M_2 = C^{\mathsf T}$. That is the form that keeps a symmetric $A$ symmetric (@exr:pcd-split-symmetric). All three matrices $M^{-1} A$, $A M^{-1}$ and $M_1^{-1} A M_2^{-1}$ are similar, so they share eigenvalues. GMRES on them is still not the same method.

::: proposition prop:pcd-left-right-norms (What GMRES minimizes) {lean="none: the statement compares the iterates of GMRES on the three systems mapped back to x, a change of variables in the Krylov spaces that is not done here"}
Run GMRES from $u_0 = 0$ on each form of @def:pcd-split, and let $x_k$ be the $k$th iterate mapped back to $x$. In all three forms $x_k$ lies in $\mathcal{K}_k(M^{-1} A, M^{-1} b)$. Left preconditioning minimizes $\lVert M^{-1} (b - A x) \rVert_2$ over this space. Right preconditioning minimizes $\lVert b - A x \rVert_2$. Split preconditioning minimizes $\lVert M_1^{-1} (b - A x) \rVert_2$.
:::

::: proof
GMRES on $G u = c$ minimizes $\lVert c - G u \rVert_2$ over $u \in \mathcal{K}_k(G, c)$ (@def:itm-gmres). Take the split form, $G = M_1^{-1} A M_2^{-1}$ and $c = M_1^{-1} b$, with $x = M_2^{-1} u$. Then
$$ c - G u = M_1^{-1} (b - A x) , \qquad M_2^{-1} G^{j} c = ( M^{-1} A )^{j} M^{-1} b , $$
the second because $M_2^{-1} M_1^{-1} = M^{-1}$ and each factor $M_2^{-1} M_1^{-1} A$ regroups. So $M_2^{-1}$ maps $\mathcal{K}_k(G, c)$ onto $\mathcal{K}_k(M^{-1} A, M^{-1} b)$, and the minimized norm is $\lVert M_1^{-1} (b - A x) \rVert_2$. Put $M_1 = M$ for the left form and $M_1 = I$ for the right form.
:::

So the three forms search the same space and differ only in the norm. Right preconditioning is the usual choice for GMRES. Its residual norm is the true one, so the stopping test means what it says. A left preconditioned run can stop with a small $\lVert M^{-1} r \rVert$ while $\lVert r \rVert$ is larger by up to $\lVert M \rVert$. The two norms can differ by a factor up to $\kappa(M)$, which is large when $M$ is close to $A$, so the left preconditioned stopping test can mislead (@exr:pcd-left-right).

## Flexible GMRES

Right preconditioning has a further use. In GMRES with right preconditioning the Arnoldi process runs on $A M^{-1}$, and the iterate is $x_k = M^{-1} V_k y_k$. Saad noticed that one may store $z_j = M^{-1} v_j$ instead and let the preconditioner change with $j$ [@saad1993].

::: definition def:pcd-flexible-gmres (Flexible GMRES) {lean="none: a definition of an algorithm by a change of the Arnoldi process, and Mathlib has no Arnoldi process"}
Let $M_1, M_2, \dots$ be invertible. **Flexible GMRES** computes $z_j = M_j^{-1} v_j$ and orthogonalizes $A z_j$ against $v_1, \dots, v_j$ as in Arnoldi. This gives $A Z_k = V_{k + 1} \tilde{H}_k$ with $Z_k = [z_1, \dots, z_k]$. It takes $x_k = Z_k y_k$, where $y_k$ minimizes $\lVert \beta e_1 - \tilde{H}_k y \rVert_2$ and $\beta = \lVert b \rVert_2$.
:::

Since $b - A Z_k y = V_{k + 1} (\beta e_1 - \tilde{H}_k y)$ with orthonormal $V_{k + 1}$, $x_k$ minimizes the true residual over the span of $z_1, \dots, z_k$. That span is no longer a Krylov space, and the price is the storage of $Z_k$ next to $V_{k + 1}$.

::: algorithm alg:pcd-fgmres (Flexible GMRES)
1. $\gamma_1 \leftarrow \lVert b \rVert$, $v_1 \leftarrow b / \gamma_1$
2. for $j = 1, 2, \dots$
3. | $z_j \leftarrow M_j^{-1} v_j$, $\ w \leftarrow A z_j$
4. | orthogonalize $w$ against $v_1, \dots, v_j$: column $j$ of $\tilde{H}_k$ and $v_{j + 1}$
5. | apply $G_1, \dots, G_{j - 1}$ to column $j$, then choose $G_j$ as in @alg:gmr-gmres
6. | if $\lvert \gamma_{j + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$, leave the loop
7. solve $R_k y = (g_1, \dots, g_k)^{\mathsf T}$, $\ x_k \leftarrow Z_k y$
:::

The point is that $M_j^{-1}$ may be any inner solver. @fig:pcd-flexible uses a convection-diffusion matrix: $h^2$ times the centered difference matrix of $-u_{xx} - u_{yy} + 40 (u_x + u_y)$ on the $31 \times 31$ grid. GMRES with the fixed preconditioner ILU(0) of @sec:pcd-incomplete needs 15 steps. With 5 steps of ILU(0) preconditioned GMRES as the inner solver, flexible GMRES needs 5 outer steps. With 5 steps of plain GMRES inside it needs 19, still well below the 68 steps of GMRES with no preconditioner.

::: figure fig:pcd-flexible {fig=c3-pcd-flexible width=0.85}
GMRES with the fixed preconditioner ILU(0) (15 steps to $10^{-8}$), and flexible GMRES whose preconditioner is 5 inner steps of GMRES with ILU(0) (5 outer steps) or with none (19 outer steps). The matrix is the convection-diffusion matrix of the $31 \times 31$ grid with $w = 40$.
:::

::: check chk:pcd-forms
1. In which inner product are the residuals of PCG orthogonal?
2. Which form of preconditioning makes GMRES minimize the true residual norm?
3. What does flexible GMRES store that GMRES with right preconditioning can recompute?
:::
