---
title: Exercises
---

::: exercise exr:gmr-2x2 {level=1}
Let $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, $b = (0, 1)^{\mathsf T}$ and $x_0 = 0$.

1. Run one step of @alg:arn-arnoldi and find $\tilde{H}_1$.
2. Find $c_1$, $s_1$, $\lVert r_1 \rVert$ by @eq:gmr-sines, and $x_1$. Check $\lVert r_1 \rVert$ directly.
3. Find the residual polynomial $p_1$ and its value at the eigenvalue 1. Why is $\lVert r_1 \rVert$ larger than this value?
:::

::: exercise exr:gmr-rotation-update {level=1}
At step $k$ of @alg:gmr-gmres the new column of $\tilde{H}_k$ has $k + 1$ entries.

1. Count the flops to apply $G_1, \dots, G_{k - 1}$ to it and to form $G_k$.
2. Show that $c_k = 0$ exactly when $\lVert r_k \rVert = \lVert r_{k - 1} \rVert$.
3. For $k = 1$, show that $\lVert r_1 \rVert = \beta \, h_{21} / (h_{11}^2 + h_{21}^2)^{1/2}$.
:::

::: exercise exr:gmr-shift {level=1}
Let $S$ be the cyclic shift of order 4 and $b = e_1$, as in @prop:gmr-stagnation.

1. Run @alg:arn-arnoldi and find $\tilde{H}_k$ for $k = 1, 2, 3$ and $H_4$.
2. Find the rotations of @alg:gmr-gmres and the numbers $\gamma_k$.
3. Find the eigenvalues of $S$ and the residual polynomial of step 4.
:::

::: exercise exr:gmr-disc {level=2}
1. Prove @prop:gmr-disc.
2. Show that every $p \in \mathcal{P}_k^0$ has $\max_{\lvert z - c \rvert = \rho} \lvert p(z) \rvert \ge (\rho / \lvert c \rvert)^k$, so the choice $p(z) = (1 - z / c)^k$ is the best for the whole disc.
:::

::: exercise exr:gmr-fom-singular {level=2}
1. Let $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $b = e_1$. Show that $H_1$ is singular, and find the first two GMRES residuals.
2. In general, let $h_{j + 1, j} \ne 0$ for $j < k$. Show that $H_k$ is singular exactly when $c_k = 0$, and relate this to @eq:gmr-fom.
:::

::: exercise exr:gmr-minres-gmres {level=2}
Let $A$ be symmetric. Show that the Arnoldi process and the Lanczos process give the same $V_{k + 1}$ and $\tilde{H}_k = \tilde{T}_k$. Conclude that MINRES and GMRES give the same iterates, and check that @eq:gmr-minres-d gives $x_k = x_0 + D_k g$.
:::

::: exercise exr:gmr-bicg-bump {level=2}
Let $A = \operatorname{diag}(1, -2)$, $b = (1, 1)^{\mathsf T}$, $x_0 = 0$ and $\tilde{r}_0 = r_0$.

1. Run two steps of @alg:gmr-bicg. Show that $\lVert r_1 \rVert = 3 \lVert r_0 \rVert$ and $r_2 = 0$.
2. Find $\lVert r_1 \rVert$ for GMRES.
3. Show that $x_1$ of BiCG is the FOM iterate.
:::

::: exercise exr:gmr-elman-restart {level=2}
1. One step of GMRES from $x$ with residual $r$ takes $x + \alpha r$. Find the best $\alpha$ and show that $\lVert r_{\mathrm{new}} \rVert^2 = \lVert r \rVert^2 - (r^{\mathsf T} A r)^2 / \lVert A r \rVert^2$.
2. Show that @eq:gmr-elman holds for GMRES($m$) for every $m \ge 1$.
:::

::: exercise exr:gmr-qmr-bound {level=2}
1. Let $V$ have $k + 1$ columns of norm 1. Show that $\lVert V \rVert \le \sqrt{k + 1}$.
2. Prove the bound on the QMR residual in @sec:gmr-bicg.
3. Show that the bound becomes an equality with the factor 1 in place of $\sqrt{k + 1}$ when the columns of $V_{k + 1}$ are orthonormal.
:::

::: exercise exr:gmr-chebyshev-interval {level=2}
Let $A$ be diagonalizable with real eigenvalues in $[a, b]$, $0 < a$, and let $\kappa = b / a$.

1. Show that $\lVert r_k \rVert / \lVert r_0 \rVert \le 2 \kappa(X) \bigl( (\sqrt{\kappa} - 1) / (\sqrt{\kappa} + 1) \bigr)^k$.
2. Apply this to the matrix of @fig:gmr-pseudospectra. When does the bound fall below 1?
:::

::: exercise exr:gmr-any-curve-2x2 {level=2}
Follow the proof of @thm:gmr-any-curve with $n = 2$, $W = I$, $f_0 = f_1 = 1$ and the eigenvalues 1 and 2. Find $g$, $b$ and $A$, and check that GMRES makes no progress at step 1.
:::

::: exercise exr:gmr-pseudo-disc {level=3}
Let $\Gamma$ be the circle $\lvert z - 2 \rvert = \rho$.

1. Show that @eq:gmr-pseudo with $p(z) = (1 - z / 2)^k$ gives $\lVert r_k \rVert / \lVert r_0 \rVert \le (\rho / \varepsilon) (\rho / 2)^k$.
2. For the matrix of @fig:gmr-pseudospectra take $\varepsilon = 10^{-2}$ and $\rho = 1.93$. Find the bound at $k = 30$ and the first $k$ where it falls below 1.
3. GMRES gives $r_{40} = 0$ for this matrix. Why does the bound not show this?
:::

::: exercise exr:gmr-two-sided {level=3}
Let the Lanczos biorthogonalization run $k$ steps without breakdown, and let $W_k$ have the columns $w_j$.

1. Show that $\Delta_k = W_k^{\mathsf T} V_k$ is diagonal and nonsingular, and that $T_k = \Delta_k^{-1} W_k^{\mathsf T} A V_k$ is tridiagonal.
2. Show that $A^{\mathsf T} W_k = W_{k + 1} \tilde{S}_k$ with $S_k = \Delta_k^{-1} T_k^{\mathsf T} \Delta_k$.
3. Show that for $n = 2$ a breakdown $w_2^{\mathsf T} v_2 = 0$ forces $v_2 = 0$ or $w_2 = 0$.
:::

::: exercise exr:gmr-bicgstab-poly {level=3}
Let $\varphi_k$ and $\pi_k$ be the BiCG polynomials with $r_k = \varphi_k(A) r_0$ and $p_k = \pi_k(A) r_0$ in @alg:gmr-bicg.

1. Show that $\varphi_{k + 1}(z) = \varphi_k(z) - \alpha_k z \pi_k(z)$ and $\pi_{k + 1} = \varphi_{k + 1} + \beta_k \pi_k$.
2. Show by induction that @alg:gmr-bicgstab gives $r_k = \psi_k(A) \varphi_k(A) r_0$ and $p_k = \psi_k(A) \pi_k(A) r_0$.
:::

::: exercise exr:gmr-faber-manteuffel {level=4 source=faber1984}
1. Let $A^{\dagger} = q(A)$ with $\deg q \le s$. Show that the Arnoldi process in $\langle \cdot , \cdot \rangle$ has $h_{ij} = 0$ for $i < j - s$, so the basis satisfies a recurrence with $s + 2$ terms.
2. Prove the other direction of @thm:gmr-faber-manteuffel, following [@liesen2013].
:::

::: exercise exr:gmr-mgs-stable {level=4 source=paige2006}
Prove @thm:gmr-mgs-stable. Follow [@paige2006]: first show that modified Gram-Schmidt on $[r_0, A V_k]$ in floating point is a backward stable Householder QR of this matrix with a zero block on top. Then bound the loss of orthogonality of $V_{k + 1}$ by the condition number of a scaled $[r_0, A V_k]$, and show that it becomes large only after the backward error has reached the level of rounding.
:::

::: exercise exr:gmr-compute {level=2 compute=true}
Use the package `examples/C3/gmres` or your own program. Let $A$ be the convection-diffusion matrix of `ConvDiff` on the $30 \times 30$ grid, with every entry of $b$ equal to $1/30$.

1. For $w = 0, 10, 50, 200$, count the products that full GMRES, GMRES(20) and GMRES(10) need to reduce the residual by $10^{-6}$.
2. Show that the symmetric part of $A$ does not depend on $w$, and find $\mu$ and Elman's rate for each $w$.
3. For which $w$ is $w h / 2 > 1$? What changes in the results?
:::

::: exercise exr:gmr-lean {level=2 lean=true}
In Lean with Mathlib, prove that $\lVert (1 - z / 2)^k \rVert \le (1/2)^k$ for every complex $z$ with $\lVert z - 2 \rVert \le 1$ and every $k \in \mathbb{N}$. This is the step of @prop:gmr-disc with $c = 2$ and $\rho = 1$.
:::

::: lean exr:gmr-lean
:::

## Talk about it

- The eigenvalues decide the speed of conjugate gradients, but not of GMRES. Which information about a nonnormal matrix would you compute first, and what does it cost?
- GMRES is optimal but its cost grows with $k$, and BiCGSTAB is cheap but has no minimum. When would you pay for optimality?
