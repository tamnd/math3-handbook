---
title: CG from Lanczos
---

C1 introduced conjugate gradients as a better steepest descent, and A2 proved their optimality by induction. Here we derive the method from the Lanczos process of Chapter 10. The derivation explains where the short recurrences come from, and it gives the Lanczos matrix of a CG run for free.

## The energy norm

::: definition def:cgm-energy-norm (Energy norm)
Let $A$ be symmetric positive definite. The **energy norm** or **A-norm** of a vector $x$ is $\lVert x \rVert_A = (x^{\mathsf T} A x)^{1/2}$. It comes from the inner product $\langle x, y \rangle_A = x^{\mathsf T} A y$.
:::

::: lean def:cgm-energy-norm
:::

The name comes from mechanics. For $f(x) = \tfrac12 x^{\mathsf T} A x - b^{\mathsf T} x$, which is the energy of a discrete elastic system, $2(f(x) - f(x^{*})) = \lVert x - x^{*} \rVert_A^{2}$. So to make $\lVert x - x^{*} \rVert_A$ small is to make the energy small, and we can do it without knowing $x^{*}$.

::: definition def:cgm-conjugate (Conjugate directions)
Two vectors $p$ and $q$ are **A-conjugate** when $p^{\mathsf T} A q = 0$, that is, when they are orthogonal in $\langle \cdot , \cdot \rangle_A$. Nonzero vectors $p_0, \dots, p_{k - 1}$ that are A-conjugate in pairs are **conjugate directions**.
:::

::: lean def:cgm-conjugate
:::

Conjugate directions are linearly independent, as any orthogonal set is. They make minimization in the energy norm a sum of one-dimensional problems.

::: proposition prop:cgm-conjugate-directions (Minimization along conjugate directions) {lean="none: the minimization over x_0 plus the span of the directions needs a projection argument in the A-inner product and the residuals of the recurrence, a long proof that is not done here"}
Let $p_0, \dots, p_{k - 1}$ be conjugate directions, $x_0$ a vector, and
$$ x_{j + 1} = x_j + \alpha_j p_j , \qquad \alpha_j = \frac{p_j^{\mathsf T} r_j}{p_j^{\mathsf T} A p_j} , \qquad r_j = b - A x_j . $$
Then $x_k$ minimizes $\lVert x^{*} - x \rVert_A$ over $x_0 + \operatorname{span} \{ p_0, \dots, p_{k - 1} \}$.
:::

::: proof
The minimizer of $\lVert x^{*} - x_0 - \sum_j c_j p_j \rVert_A$ is the A-orthogonal projection of $e_0 = x^{*} - x_0$, with $c_j = p_j^{\mathsf T} A e_0 / p_j^{\mathsf T} A p_j$, since the $p_j$ are orthogonal in $\langle \cdot , \cdot \rangle_A$. Now $A e_j = r_j$ and $e_j = e_0 - \sum_{i < j} \alpha_i p_i$, so $p_j^{\mathsf T} r_j = p_j^{\mathsf T} A e_j = p_j^{\mathsf T} A e_0$ by conjugacy. So $\alpha_j = c_j$ for each $j$.
:::

The question is how to produce conjugate directions cheaply. Gram-Schmidt in $\langle \cdot , \cdot \rangle_A$ would need all earlier directions. The Lanczos process shows that two vectors are enough.

## Galerkin and Lanczos

Run the Lanczos process (@def:arn-lanczos) on $A$ from $v_1 = b / \lVert b \rVert$. In this chapter $T_k$ is the Chebyshev polynomial, so we write $J_k$ for the Lanczos matrix, with the diagonal $\delta_1, \dots, \delta_k$ and the entries $\eta_1, \dots, \eta_{k - 1}$ beside it. The letters $\alpha$ and $\beta$ are kept for the coefficients of CG. The Lanczos relation @eq:arn-lanczos-relation reads
$$ A V_k = V_k J_k + \eta_k v_{k + 1} e_k^{\mathsf T} . $$ {#eq:cgm-lanczos}
$J_k = V_k^{\mathsf T} A V_k$ is positive definite, because $y^{\mathsf T} J_k y = \lVert V_k y \rVert_A^{2}$.

The Galerkin condition asks for $x_k \in \mathcal{K}_k(A, b)$ with $r_k = b - A x_k$ orthogonal to $\mathcal{K}_k(A, b)$. With $x_k = V_k y_k$ this is $V_k^{\mathsf T} (b - A V_k y_k) = 0$, that is,
$$ J_k y_k = \lVert b \rVert e_1 , \qquad r_k = - \eta_k (e_k^{\mathsf T} y_k) \, v_{k + 1} . $$ {#eq:cgm-galerkin}
Here $e_1$ and $e_k$ are unit vectors, not errors. The second formula follows from @eq:cgm-lanczos and $b = \lVert b \rVert V_k e_1$. So each residual is a multiple of a Lanczos vector, and the residuals are orthogonal.

The Galerkin vector is optimal. Let $d \in \mathcal{K}_k$. Then $x^{*} - (x_k + d) = e_k - d$, and $d^{\mathsf T} A e_k = d^{\mathsf T} r_k = 0$, so
$$ \lVert e_k - d \rVert_A^{2} = \lVert e_k \rVert_A^{2} + \lVert d \rVert_A^{2} . $$ {#eq:cgm-pythagoras}
The minimum of $\lVert x^{*} - x \rVert_A$ over $x \in \mathcal{K}_k$ is taken at $d = 0$ and only there. This is @thm:nla-cg-optimal, proved again from the Galerkin condition.

## Short recurrences from $L D L^{\mathsf T}$

Solving $J_k y_k = \lVert b \rVert e_1$ again at each step would need all of $V_k$. The factorization of $J_k$ avoids this.

::: theorem thm:cgm-lanczos-cg (CG from Lanczos) {lean="none: the statement compares the Galerkin vectors of the Lanczos process with the iterates of the algorithm of Hestenes and Stiefel, which is pseudocode, and Mathlib has neither process"}
Let $A$ be symmetric positive definite, $b \ne 0$, and let the Lanczos process from $b / \lVert b \rVert$ run $k$ steps without stopping. Let $x_j$ be the Galerkin vectors of @eq:cgm-galerkin for $j \le k$, and $x_0 = 0$.

1. The $x_j$ and $r_j = b - A x_j$ are those of @alg:cgm-cg, the method of Hestenes and Stiefel, and $r_j = (-1)^j \lVert r_j \rVert v_{j + 1}$.
2. The entries of $J_k$ are $\delta_1 = 1/\alpha_0$, and $\delta_{j + 1} = 1/\alpha_j + \beta_{j - 1}/\alpha_{j - 1}$ and $\eta_j = \sqrt{\beta_{j - 1}}/\alpha_{j - 1}$ for $1 \le j < k$.
:::

::: proof
We prove part 1; part 2 is @exr:cgm-lanczos-cg. Since $J_k$ is positive definite, $J_k = L_k D_k L_k^{\mathsf T}$ with $L_k$ unit lower bidiagonal and $D_k$ diagonal with positive entries. The leading $(k - 1) \times (k - 1)$ block of $J_k$ is $J_{k - 1}$, so $L_{k - 1}$ and $D_{k - 1}$ are the leading blocks of $L_k$ and $D_k$.

Let $P_k = V_k L_k^{-\mathsf T}$ with the columns $\tilde p_1, \dots, \tilde p_k$. Then $P_k^{\mathsf T} A P_k = L_k^{-1} J_k L_k^{-\mathsf T} = D_k$, so the $\tilde p_j$ are conjugate directions. Column $k$ of $V_k = P_k L_k^{\mathsf T}$ gives $\tilde p_k = v_k - l_{k - 1} \tilde p_{k - 1}$, where $l_{k - 1}$ is the entry of $L_k$ below the diagonal in column $k - 1$. So $P_{k - 1}$ is the first part of $P_k$.

Next, $x_k = V_k J_k^{-1} \lVert b \rVert e_1 = P_k z_k$ with $z_k = D_k^{-1} L_k^{-1} \lVert b \rVert e_1$. Since $L_k$ is lower triangular, the first $k - 1$ entries of $z_k$ are $z_{k - 1}$. So $x_k = x_{k - 1} + \zeta_k \tilde p_k$ for the last entry $\zeta_k$ of $z_k$.

By @eq:cgm-galerkin, $v_k$ is a multiple of $r_{k - 1}$, and $\tilde p_k = v_k - l_{k - 1} \tilde p_{k - 1}$. Scale $\tilde p_k$ to $p_{k - 1}$ so that the coefficient of $r_{k - 1}$ is 1. Then $p_{k - 1} = r_{k - 1} + \beta_{k - 2} p_{k - 2}$ for some number $\beta_{k - 2}$, $x_k = x_{k - 1} + \alpha_{k - 1} p_{k - 1}$ for some $\alpha_{k - 1}$, and $r_k = r_{k - 1} - \alpha_{k - 1} A p_{k - 1}$.

The two numbers follow from orthogonality. From $r_k^{\mathsf T} r_{k - 1} = 0$ we get $\alpha_{k - 1} = \lVert r_{k - 1} \rVert^{2} / r_{k - 1}^{\mathsf T} A p_{k - 1}$, and $r_{k - 1}^{\mathsf T} A p_{k - 1} = p_{k - 1}^{\mathsf T} A p_{k - 1}$ by conjugacy. From $p_k^{\mathsf T} A p_{k - 1} = 0$ and $A p_{k - 1} = (r_{k - 1} - r_k)/\alpha_{k - 1}$ we get $\beta_{k - 1} = \lVert r_k \rVert^{2} / \lVert r_{k - 1} \rVert^{2}$. These are the formulas of @alg:cgm-cg. The signs of the residuals are part of @exr:cgm-lanczos-cg.
:::

::: algorithm alg:cgm-cg (Conjugate gradients)
1. $x_0 \leftarrow 0$, $r_0 \leftarrow b$, $p_0 \leftarrow b$
2. for $k = 0, 1, 2, \dots$ until $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$
3. | $q \leftarrow A p_k$, $\ \alpha_k \leftarrow \lVert r_k \rVert^{2} / p_k^{\mathsf T} q$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k q$
5. | $\beta_k \leftarrow \lVert r_{k + 1} \rVert^{2} / \lVert r_k \rVert^{2}$, $\ p_{k + 1} \leftarrow r_{k + 1} + \beta_k p_k$
:::

A step costs one product with $A$, two inner products and three updates, about $10 n$ flops besides the product. It stores four vectors. The Go function `CG` keeps $\alpha_k$ and $\lVert r_k \rVert^{2}$, which @sec:cgm-finite needs.

```go file=examples/C3/cg/cg.go region=cg
for k := 0; k < maxIter && rr[k] > stop; k++ {
    if iterates != nil {
        iterates(k, x)
    }
    q := A(p)
    a := rr[k] / dot(p, q)
    axpy(a, p, x)
    axpy(-a, q, r)
    alpha = append(alpha, a)
    rr = append(rr, dot(r, r))
    beta := rr[k+1] / rr[k]
    for i := range p {
        p[i] = r[i] + beta*p[i]
    }
}
```

Hestenes and Stiefel built each conjugate direction from the new residual [@hestenes1952]. @fig:cgm-conjugate shows the difference that conjugacy makes in the plane.

::: figure fig:cgm-conjugate {fig=c3-cgm-conjugate width=0.85}
The level curves of $f(x) = \tfrac12 x^{\mathsf T} A x$ with $A = R \operatorname{diag}(1, 8) R^{\mathsf T}$, $R$ the rotation by $30$ degrees, so $\kappa = 8$. From the worst start, steepest descent zigzags and shrinks the energy norm by the factor $7/9$ per step, so it needs 28 steps for $10^{-3}$, the zigzag of @fig:itm-zigzag. CG reaches the minimum in two steps along two conjugate directions.
:::

::: check chk:cgm-derivation
1. Why is $J_k$ positive definite, and why does it matter for the Galerkin vector?
2. Show that $p_k^{\mathsf T} r_k = \lVert r_k \rVert^{2}$ in @alg:cgm-cg.
3. In the plane, why does CG end after two steps for every start?
:::
