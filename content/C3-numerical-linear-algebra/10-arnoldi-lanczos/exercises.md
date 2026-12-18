---
title: Exercises
---

::: exercise exr:arn-ritz-2x2 {level=1}
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $v = e_1$.

1. Run two steps of @alg:arn-lanczos by hand, and find $\alpha_1$, $\beta_1$, $v_2$, $\alpha_2$ and $\beta_2$.
2. Find the Ritz value of one step and its residual by @eq:arn-residual. Which eigenvalues does @prop:arn-residual place within this distance?
3. Find the Ritz values of $T_2$.
:::

::: exercise exr:arn-arnoldi-cost {level=1}
The 5-point matrix of a $1000 \times 1000$ grid has $n = 10^{6}$ and about $5 n$ nonzeros, so a product costs about $10 n$ flops.

1. Find the flops for the products, the flops for Gram-Schmidt and the storage in megabytes of 300 Arnoldi steps.
2. Find the flops and the storage of 300 Lanczos steps with no reorthogonalization, when only the eigenvalues are wanted.
3. How much storage does a restarted method with $m = 30$ need?
:::

::: exercise exr:arn-lanczos-diag3 {level=1}
Let $A = \operatorname{diag}(1, 2, 3)$ and $v = (1, 1, 1)^{\mathsf T}$.

1. Run three Lanczos steps, and find $\alpha_1, \alpha_2, \alpha_3$, $\beta_1, \beta_2$ and the vectors $v_2$, $v_3$.
2. Find the Ritz values of $T_2$ and their residuals. Check that they interlace with the eigenvalues of $T_3$.
:::

::: exercise exr:arn-residual-estimate {level=1}
After $k$ Lanczos steps for a symmetric matrix, $\beta_k = 0.02$, and $T_k$ has the Ritz value $\theta = 4.7$ with a unit eigenvector $s$ whose last entry is $0.05$.

1. Give an interval that contains an eigenvalue of $A$.
2. Why does this estimate need no product with $A$ and no Ritz vector?
:::

::: exercise exr:arn-breakdown {level=2}
Prove @prop:arn-breakdown. Show first that $h_{j + 1, j} = 0$ exactly when $A v_j \in \mathcal{K}_j(A, v)$, and then that this holds exactly when $A^{j} v$ is a combination of $v, A v, \dots, A^{j - 1} v$.
:::

::: exercise exr:arn-field-of-values {level=2}
The numerical range of a complex $n \times n$ matrix $A$ is $W(A) = \{ x^{*} A x : x \in \mathbb{C}^{n}, \lVert x \rVert = 1 \}$.

1. Show that every Ritz value of the Arnoldi process lies in $W(A)$.
2. Let $A = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$ and $v = (1, 1)^{\mathsf T}$. Find the Ritz value and the residual $h_{21}$ of one Arnoldi step.
3. Show that $W(A)$ is the closed disk with center 1 and radius 2, and compare it with the Ritz value and the eigenvalue.
:::

::: exercise exr:arn-ritz-interlace {level=2}
Prove @prop:arn-ritz-interlace with @cor:man-interlacing. Why are the inequalities strict when $\beta_k > 0$?
:::

::: exercise exr:arn-gauss-degree {level=2}
1. Let $\pi_k$ be the characteristic polynomial of $T_k$. Show that the left side of @eq:arn-gauss for $p = \pi_k^{2}$ is $(\beta_1 \cdots \beta_k)^{2}$ and that the right side is 0. So the Gauss rule of $k$ Lanczos steps is not exact for degree $2 k$ unless $\beta_k = 0$.
2. Check this for $A = \operatorname{diag}(1, 2, 3)$, $v_1 = (1, 1, 1)^{\mathsf T} / \sqrt{3}$ and $k = 1$.
:::

::: exercise exr:arn-shift-invert {level=2}
Let $A = \operatorname{diag}(1, \dots, 100)$ and $\sigma = 50.3$.

1. Find the three eigenvalues of $(A - \sigma I)^{-1}$ of largest modulus, and the eigenvalues of $A$ they belong to.
2. Find the ratio of the second largest modulus to the largest. Why does Lanczos on $(A - \sigma I)^{-1}$ find $\lambda = 50$ quickly, while Lanczos on $A$ finds it last?
3. A Ritz value of the shifted and inverted matrix is $\nu = -3.3333$. Which eigenvalue of $A$ does it give?
:::

::: exercise exr:arn-gkl-normal {level=2}
1. From @eq:arn-gkl, derive $A^{\mathsf T} A V_k = V_k B_k^{\mathsf T} B_k + \alpha_k \beta_k v_{k + 1} e_k^{\mathsf T}$.
2. Show that the Lanczos process for $A^{\mathsf T} A$ from $v_1$ gives the diagonal entries $\alpha_j^{2} + \beta_{j - 1}^{2}$ and the entries $\alpha_j \beta_j$ beside the diagonal.
3. Derive a similar relation for $A A^{\mathsf T} U_k$.
:::

::: exercise exr:arn-minimal-unique {level=3}
1. Show that $p_k$ of @thm:arn-minimal is the only monic polynomial $p$ of degree $k$ with $p(A) v_1 \perp \mathcal{K}_k(A, v_1)$.
2. For symmetric $A$, write this condition with the inner product @eq:arn-spectral-measure.
3. Use it to find the Ritz values of one and of two Lanczos steps for $A = \operatorname{diag}(1, 2, 3)$ and $v_1$ with equal entries, without running the process.
:::

::: exercise exr:arn-kaniel-paige-vector {level=3}
In the setting of @thm:arn-kaniel-paige, let $y = p(A) v_1$ with the polynomial $p$ of the proof.

1. Show that $\tan \angle(y, u_1) \le \tan \phi_1 / T_{k - 1}(1 + 2 \gamma)$. So $\mathcal{K}_k(A, v_1)$ contains a vector this close to $u_1$.
2. Evaluate the bound for $A = \operatorname{diag}(1, \dots, 100)$, $v_1$ with equal entries and $k = 30$.
3. Show that $\lambda_1 - y^{\mathsf T} A y / y^{\mathsf T} y \le (\lambda_1 - \lambda_n) \tan^{2} \angle(y, u_1)$, and recover @eq:arn-kaniel-paige.
:::

::: exercise exr:arn-restart-exact-shift {level=3}
In the setting of @def:arn-implicit-restart, let $H_m$ have distinct eigenvalues, and let the shifts $\mu_1, \dots, \mu_p$ be $p$ of them. Work in exact arithmetic, with the QR steps of @thm:nla-qr-step.

1. Show that a QR step with an exact shift $\mu$ gives a matrix whose last row is $\mu e_m^{\mathsf T}$.
2. Deduce that after the $p$ steps, $h^{+}_{k + 1, k} = 0$, so $f_k^{+} = q_{mk} f_m$.
3. Deduce that the eigenvalues of $H_k^{+}$ are the $k$ eigenvalues of $H_m$ that are not shifts.
:::

::: exercise exr:arn-paige-identity {level=3}
Let $T$ be a symmetric tridiagonal $k \times k$ matrix with the diagonal $\alpha_j$ and the entries $\beta_j$ beside it, and let $R$ be strictly upper triangular.

1. Show that $X = T R - R T$ is upper triangular with $x_{jj} = \beta_{j - 1} r_{j - 1, j} - \beta_j r_{j, j + 1}$, where terms with indices outside $1, \dots, k$ are 0.
2. Show that $T R^{\mathsf T} - R^{\mathsf T} T = -X^{\mathsf T}$.
3. Show that $s^{\mathsf T} X s = 0$ for every eigenvector $s$ of $T$.
:::

::: exercise exr:arn-lanczos-paper {level=4 source=lanczos1950}
Lanczos called his method the method of minimized iterations and gave it for matrices that are not symmetric, with two sequences of vectors from $A$ and $A^{\mathsf T}$. Read his paper. Write the two-sided recurrence in the notation of this chapter. Show that it gives a tridiagonal matrix that is not symmetric in general, and explain why it can stop with $w_j^{\mathsf T} \tilde{w}_j = 0$ before an invariant subspace is found. Run your program on a $2 \times 2$ example where this happens.
:::

::: exercise exr:arn-arnoldi-paper {level=4 source=arnoldi1951}
Arnoldi used his process to bring a full matrix to Hessenberg form of order $n$, as a way to compute its characteristic polynomial. Read his paper. Implement the reduction by $n$ Arnoldi steps with one and with two passes of modified Gram-Schmidt, and by Householder reflections. For random $50 \times 50$ matrices and for a matrix with eigenvalues $2^{-j}$, compare $\lVert V^{\mathsf T} V - I \rVert$ and $\lVert A V - V H \rVert$. Which method would you choose for the full reduction, and why?
:::

::: exercise exr:arn-compute-laplacian {level=2 compute=true}
Use the package `examples/C3/krylov` or your own program. Let $A$ be the 5-point matrix of the $30 \times 30$ grid, with 4 on the diagonal, and let the start vector be random.

1. Use @prop:itm-laplacian-eigen to list the ten largest distinct eigenvalues of $A$.
2. Run $k = 80, 100, 120, 150$ Lanczos steps without reorthogonalization and with full reorthogonalization. For each $k$, count the ten eigenvalues that have a Ritz value within $10^{-8}$.
3. At $k = 200$, count the Ritz values within $10^{-8}$ of each of the two largest eigenvalues in both modes. Which copies are ghosts?
:::

::: exercise exr:arn-lean-det {level=2 lean=true}
In Lean with Mathlib, prove that $\det(T - \theta I) = 0$ for $T = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $\theta \in \{1, 3\}$. These are the Ritz values of two Lanczos steps in @exr:arn-ritz-2x2.
:::

## Talk about it

- For twenty years the Lanczos process was thought unreliable because its vectors lose orthogonality. Paige showed that the loss signals convergence. When is a defect of a method also a source of information?
- A ghost and a true double eigenvalue look the same in the Ritz values. How would you decide which one you see, with and without the Lanczos vectors?
- ARPACK keeps $m$ vectors with $m$ about twice the number of wanted eigenvalues. How would you choose $m$ and the number of shifts for a matrix whose products are cheap, and for one whose products are expensive?
- Shift-invert needs a sparse factorization, and the Krylov method then needs few steps. When is it better to use more steps of a method with products only?
- Small project: write a block Lanczos method with block size 2, and use it to find the ten largest eigenvalues of the 5-point matrix for $m = 30$ with their multiplicities.
