---
title: Methods with two Krylov spaces
---

By @thm:gmr-faber-manteuffel, a method for a general matrix with a short recurrence cannot minimize a norm of the error. The methods of this section give up the minimum. They use a second Krylov space, built with $A^{\mathsf T}$, to keep three-term recurrences.

## The Lanczos biorthogonalization

Let $v_1$ and $w_1$ satisfy $w_1^{\mathsf T} v_1 \ne 0$. The **Lanczos biorthogonalization** builds $v_j \in \mathcal{K}_j(A, v_1)$ and $w_j \in \mathcal{K}_j(A^{\mathsf T}, w_1)$ with $w_i^{\mathsf T} v_j = 0$ for $i \ne j$. Each new $v_{j + 1}$ is $A v_j$ minus multiples of $v_j$ and $v_{j - 1}$, and each $w_{j + 1}$ is $A^{\mathsf T} w_j$ minus multiples of $w_j$ and $w_{j - 1}$. The older terms vanish: for $i < j - 1$, $w_i^{\mathsf T} A v_j = (A^{\mathsf T} w_i)^{\mathsf T} v_j = 0$, since $A^{\mathsf T} w_i$ is a combination of $w_1, \dots, w_{i + 1}$. As in the Arnoldi relation (@thm:arn-arnoldi-relation),
$$ A V_k = V_{k + 1} \tilde{T}_k , $$ {#eq:gmr-two-sided}
with $\tilde{T}_k$ tridiagonal, now nonsymmetric. The columns of $V_k$ are not orthogonal. The process breaks down when $w_{j + 1}^{\mathsf T} v_{j + 1} = 0$ while neither vector is 0. Look-ahead versions step over most such breakdowns [@freund1991].

## BiCG

::: definition def:gmr-bicg (BiCG)
Let $\tilde{r}_0$ satisfy $\tilde{r}_0^{\mathsf T} r_0 \ne 0$. The **biconjugate gradient method**, BiCG, takes $x_k \in x_0 + \mathcal{K}_k(A, r_0)$ with $r_k \perp \mathcal{K}_k(A^{\mathsf T}, \tilde{r}_0)$.
:::

::: lean def:gmr-bicg
:::

For symmetric positive definite $A$ and $\tilde{r}_0 = r_0$ this is conjugate gradients. In general it takes $x_k = x_0 + V_k y$ with $T_k y = \beta e_1$, the analogue of FOM. The coupled recurrences of conjugate gradients carry over [@fletcher1976].

::: algorithm alg:gmr-bicg (BiCG)
1. $r_0 \leftarrow b - A x_0$; choose $\tilde{r}_0$, often $\tilde{r}_0 = r_0$; $\ p_0 \leftarrow r_0$, $\tilde{p}_0 \leftarrow \tilde{r}_0$
2. for $k = 0, 1, \dots$
3. | $\alpha_k \leftarrow \tilde{r}_k^{\mathsf T} r_k / \tilde{p}_k^{\mathsf T} A p_k$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k A p_k$, $\ \tilde{r}_{k + 1} \leftarrow \tilde{r}_k - \alpha_k A^{\mathsf T} \tilde{p}_k$
5. | $\beta_k \leftarrow \tilde{r}_{k + 1}^{\mathsf T} r_{k + 1} / \tilde{r}_k^{\mathsf T} r_k$
6. | $p_{k + 1} \leftarrow r_{k + 1} + \beta_k p_k$, $\ \tilde{p}_{k + 1} \leftarrow \tilde{r}_{k + 1} + \beta_k \tilde{p}_k$
:::

A step costs one product with $A$, one with $A^{\mathsf T}$, and about $14 n$ operations. BiCG can fail in two ways: $\tilde{r}_k^{\mathsf T} r_k = 0$, a breakdown of the biorthogonalization, or $\tilde{p}_k^{\mathsf T} A p_k = 0$, where $T_{k + 1}$ is singular and the Galerkin iterate $x_{k + 1}$ does not exist. Near such a point the residual can grow by large factors.

## QMR, CGS and BiCGSTAB

QMR, the **quasi-minimal residual method** of Freund and Nachtigal, treats @eq:gmr-two-sided as GMRES treats the Arnoldi relation [@freund1991]. It takes $x_k = x_0 + V_k y_k$, where $y_k$ minimizes the quasi-residual $\lVert \beta e_1 - \tilde{T}_k y \rVert$. The rotations and the update are those of MINRES, so the recurrence is short. With $v_j$ of norm 1, $\lVert V_{k + 1} \rVert \le \sqrt{k + 1}$, so
$$ \lVert r_k \rVert \le \sqrt{k + 1} \, \min_y \lVert \beta e_1 - \tilde{T}_k y \rVert . $$
The quasi-residual does not increase, and the true residual is smooth in practice.

::: algorithm alg:gmr-qmr (QMR without look-ahead)
1. $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$, $w_1 \leftarrow v_1$, $d_0 = d_{-1} \leftarrow 0$
2. for $k = 1, 2, \dots$
3. | if $w_k^{\mathsf T} v_k = 0$, stop: breakdown
4. | one step of the biorthogonalization: column $k$ of $\tilde{T}_k$, and $v_{k + 1}$, $w_{k + 1}$ of norm 1
5. | lines 4 to 6 of @alg:gmr-minres, with column $k$ of $\tilde{T}_k$ in place of $(\beta_{k - 1}, \alpha_k, \beta_k)$
:::

A step costs one product with $A$ and one with $A^{\mathsf T}$. The Go function `QMR` follows these lines and returns the quasi-residuals $\lvert \gamma_{k + 1} \rvert$.

BiCG needs $A^{\mathsf T}$, which may be unavailable. Its residual is $\varphi_k(A) r_0$ for a polynomial $\varphi_k \in \mathcal{P}_k^0$, and its coefficients use only inner products $\tilde{r}_0^{\mathsf T} q(A) r_0$, where $q$ is a product of two BiCG polynomials. Sonneveld's CGS computes $\varphi_k(A)^2 r_0$ directly, with two products with $A$ per step [@sonneveld1989]. It often converges twice as fast as BiCG, but it squares the bumps too. Van der Vorst's **BiCGSTAB** takes $r_k = \psi_k(A) \varphi_k(A) r_0$ instead, where $\psi_k(z) = (1 - \omega_1 z) \cdots (1 - \omega_k z)$ and each $\omega_j$ minimizes the residual of its step [@vandervorst1992].

::: algorithm alg:gmr-bicgstab (BiCGSTAB)
1. $r_0 \leftarrow b - A x_0$, $\hat{r} \leftarrow r_0$, $p_0 \leftarrow r_0$
2. for $k = 0, 1, \dots$
3. | $v \leftarrow A p_k$, $\ \alpha \leftarrow \hat{r}^{\mathsf T} r_k / \hat{r}^{\mathsf T} v$, $\ s \leftarrow r_k - \alpha v$
4. | $t \leftarrow A s$, $\ \omega \leftarrow t^{\mathsf T} s / t^{\mathsf T} t$
5. | $x_{k + 1} \leftarrow x_k + \alpha p_k + \omega s$, $\ r_{k + 1} \leftarrow s - \omega t$
6. | $\beta \leftarrow (\hat{r}^{\mathsf T} r_{k + 1} / \hat{r}^{\mathsf T} r_k)(\alpha / \omega)$, $\ p_{k + 1} \leftarrow r_{k + 1} + \beta (p_k - \omega v)$
:::

@fig:gmr-bicg compares the four methods on one problem. To reduce the residual by $10^{-6}$, GMRES needs 46 products and BiCGSTAB 76. QMR and BiCG need between 100 and 110 each; the exact count depends on the rounding of the machine. The BiCG residual rises above $300 \lVert b \rVert$ before it falls, and QMR follows the same trend with far smaller jumps. GMRES uses the fewest products, but its storage and work grow with $k$.

::: figure fig:gmr-bicg {fig=c3-gmr-bicg width=0.85}
BiCG, QMR, BiCGSTAB and full GMRES on the convection-diffusion matrix of the $20 \times 20$ grid with $w = 20$, against the number of products with $A$ or $A^{\mathsf T}$. For QMR the curve is the true residual.
:::

## How to choose

- Symmetric positive definite: conjugate gradients.
- Symmetric indefinite: MINRES.
- Nonsymmetric, with fast convergence or enough storage: GMRES, the safest choice.
- Nonsymmetric, slow, little storage: GMRES($m$), BiCGSTAB or QMR. No one of them wins on all problems; Nachtigal, Reddy and Trefethen showed this for GMRES, CGN and CGS [@nachtigal1992].

The preconditioner matters more than the choice among these methods (C1, @sec:itm-preconditioning).

## GMRES in floating point

With modified Gram-Schmidt the Arnoldi vectors lose their orthogonality, as the Lanczos vectors do (@sec:arn-finite). For GMRES this does no harm. Let $\varepsilon_{\mathrm{mach}}$ be the machine epsilon.

::: theorem thm:gmr-mgs-stable (Paige, Rozložník and Strakoš) {lean="none: a statement about rounding errors in floating point with an unspecified polynomial pi(n), and the book has no model of floating point in Lean"}
Let $A$ be nonsingular with $\varepsilon_{\mathrm{mach}} \, \kappa(A) \, n^{c}$ small enough for a modest constant $c$. GMRES with modified Gram-Schmidt in floating point computes, at some step $k \le n$, an $x_k$ with normwise backward error
$$ \frac{\lVert b - A x_k \rVert}{\lVert b \rVert + \lVert A \rVert \lVert x_k \rVert} \le \pi(n) \, \varepsilon_{\mathrm{mach}} , $$
where $\pi(n)$ is a polynomial of low degree in $n$.
:::

So MGS-GMRES is backward stable [@paige2006]. The orthogonality is lost only when the backward error has reached the level of rounding. Up to that point the true residual follows $\lvert \gamma_{k + 1} \rvert$. After it, $\lvert \gamma_{k + 1} \rvert$ keeps falling, but the true residual stays at the level of $\varepsilon_{\mathrm{mach}} \lVert A \rVert \lVert x \rVert$.

::: check chk:gmr-bicg
1. Why do the terms with $w_i$, $i < j - 1$, drop out of the biorthogonalization?
2. Name the two breakdowns of BiCG.
3. Why does BiCGSTAB need no product with $A^{\mathsf T}$?
:::
