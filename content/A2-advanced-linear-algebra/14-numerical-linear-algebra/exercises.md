---
title: Exercises
---

::: exercise exr:nla-epsilon {level=1}
1. The format `float32` keeps 24 binary digits and `bfloat16` keeps 8. Find $\varepsilon_{\mathrm{mach}}$ and $u$ for each, and the number of correct decimal digits they promise.
2. In `float64`, what is $\operatorname{fl}(1 + u)$? Use the rule of @rem:num-ieee for a tie.
3. Is $\varepsilon_{\mathrm{mach}}$ the least $x > 0$ with $\operatorname{fl}(1 + x) > 1$?
:::

::: exercise exr:nla-hessenberg-3 {level=1}
Let $A = \begin{bmatrix} 1 & 2 & 1 \\ 3 & 1 & 1 \\ 4 & 0 & 2 \end{bmatrix}$. Find the reflection $P$ in the coordinates 2 and 3 that maps $(3, 4)$ to $(-5, 0)$, and compute $H = Q^{\mathsf T} A Q$ for $Q = \operatorname{diag}(1, P)$. Check that $H$ is upper Hessenberg and has the trace of $A$.
:::

::: exercise exr:nla-wilkinson-matrix {level=1}
Run elimination with partial pivoting on $W_4$ of @prop:nla-growth by hand. Write the matrix after each step, and find $U$ and $\rho_4$.
:::

::: exercise exr:nla-krylov-dim {level=1}
Let $A = \operatorname{diag}(1, 2, 3)$ and $b = (1, 1, 0)$. Find $\mathcal{K}_k(A, b)$ for $k = 1, 2, 3$. Explain why the dimension stops at 2, and why conjugate gradients on $Ax = b$ end after two steps.
:::

::: exercise exr:nla-qr-by-hand {level=2}
Let $H = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, with the eigenvalues $3$ and $-1$.

1. Do one QR step with $s = 0$. How did the entry $(2, 1)$ change?
2. Show that the Rayleigh shift $s = h_{22} = 1$ gives $H' = H$, so the step does nothing.
3. Do one step with the shift $s = 3$, an eigenvalue. What are $h'_{21}$ and $h'_{22}$?
:::

::: exercise exr:nla-cg-two-steps {level=2}
Run conjugate gradients by hand on $Ax = b$ with $A = \begin{bmatrix} 4 & 1 \\ 1 & 3 \end{bmatrix}$ and $b = (1, 2)$. Check that $r_1 \perp r_0$, $p_1^{\mathsf T} A p_0 = 0$, and $x_2 = A^{-1} b$.
:::

::: exercise exr:nla-outer-product {level=2}
In `float64` let $\varepsilon = 2^{-52}$ and $x = y = (1, 1 + \varepsilon)$. Compute $\operatorname{fl}(x y^{\mathsf T})$ entry by entry, and show that it has rank 2. Explain why the outer product is computed with a small relative error in each entry but is not backward stable.
:::

::: exercise exr:nla-ritz-bounds {level=2}
Let $A$ be symmetric and $\theta^{(k)}_{\max}$ the largest eigenvalue of $T_k$ from $k$ Lanczos steps in exact arithmetic. Show that $\theta^{(k)}_{\max} \le \theta^{(k + 1)}_{\max} \le \lambda_{\max}(A)$.
:::

::: exercise exr:nla-qr-power {level=2}
Let $H_0 = A$, $H_{k - 1} = Q_k R_k$ and $H_k = R_k Q_k$. Show by induction that $H_k = \bar{Q}_k^{\mathsf T} A \bar{Q}_k$ and $A^k = \bar{Q}_k \bar{R}_k$, where $\bar{Q}_k = Q_1 \cdots Q_k$ and $\bar{R}_k = R_k \cdots R_1$.
:::

::: exercise exr:nla-rsvd-exact {level=2 compute=true}
With `Test` in `examples/A2/rsvd`, build a $300 \times 200$ matrix of rank 5 with the singular values $1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \frac{1}{16}$. Run `RangeFinder` with $\ell = 4, 5, 8$ and print `Error`. Explain the three numbers.
:::

::: exercise exr:nla-tridiagonal {level=3}
Let $A$ be real symmetric. Show that its Hessenberg form is symmetric and tridiagonal, and that a QR step keeps it symmetric and tridiagonal. Conclude that a step costs $O(n)$ operations.
:::

::: exercise exr:nla-shift-exact {level=3}
Let $H$ be an unreduced upper Hessenberg matrix and $s$ an eigenvalue of $H$. Show that in the QR step of @thm:nla-qr-step with this shift, $h'_{n, n - 1} = 0$ and $h'_{nn} = s$.
:::

::: exercise exr:nla-lanczos-from-arnoldi {level=3}
Derive @eq:nla-lanczos from the Arnoldi method for a symmetric $A$, and show that $\alpha_j = q_j^{\mathsf T} A q_j$ and $\beta_j = \lVert A q_j - \alpha_j q_j - \beta_{j - 1} q_{j - 1} \rVert_2$.
:::

::: exercise exr:nla-cg-chebyshev {level=3}
Let $T_k$ be the Chebyshev polynomial with $T_k(\cos t) = \cos kt$. Use $p(\lambda) = T_k\bigl((\lambda_{\max} + \lambda_{\min} - 2\lambda)/(\lambda_{\max} - \lambda_{\min})\bigr) / T_k\bigl((\kappa + 1)/(\kappa - 1)\bigr)$ to prove the second inequality of @eq:nla-cg-bound.
:::

::: exercise exr:nla-francis {level=4 source=francis1962}
A real matrix with a pair of complex eigenvalues needs complex shifts $s$ and $\bar{s}$. Show that two QR steps with these shifts give a real matrix, and that the first column of $(H - sI)(H - \bar{s}I)$ has only three nonzero entries. Then read how Francis performs the double step in real arithmetic by chasing a small bulge down the Hessenberg matrix.
:::

::: exercise exr:nla-wilkinson-analysis {level=4 source=wilkinson1961}
Prove that the computed factors of elimination satisfy $\hat{L} \hat{U} = A + \Delta A$ with $\lvert \Delta A \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert$, using @eq:nla-model and @lem:nla-gamma. Then compare your proof with Wilkinson's analysis, which gave the growth factor its role.
:::

## Talk about it

- Explain to a friend the difference between a forward error and a backward error, with @fig:nla-backward-error and a bathroom scale that is off by 100 grams.
- @fig:nla-growth-factor shows that the worst case of partial pivoting is rare in practice. Discuss whether a library should trust a method whose worst case is so bad.
- Small project: run `Eigenvalues` of `examples/A2/qralg` on matrices of order 10 to 200, count the steps, and plot the steps per eigenvalue.
