---
title: Solutions
---

## Check yourself

::: answer chk:arn-opening
1. Each product costs about $2 \cdot 49{,}600$ flops, so 30 products cost $2{,}976{,}000$ flops, about $3 \cdot 10^{6}$. This is about $4.5 \cdot 10^{5}$ times less than $1.3 \cdot 10^{12}$.
2. By @thm:man-courant-fischer, $\lambda_{\max}$ is the largest value of $x^{\mathsf T} A x / x^{\mathsf T} x$ over $x \ne 0$.
3. The best Rayleigh quotient over $\mathcal{K}_{30}$ is a maximum over a set that contains $x_{29}$.
:::

::: answer chk:arn-arnoldi
1. $A e_1 = e_2$, so $h_{11} = 0$, $w = e_2$, $h_{21} = 1$ and $v_2 = e_2$.
2. $A v_j$ lies in $\mathcal{K}_{j + 1}$, which is spanned by $v_1, \dots, v_{j + 1}$, and $v_i$ is orthogonal to these for $i > j + 1$.
3. The 51 vectors of $V_{51}$ take $51 \cdot 8 \cdot 10^{6}$ bytes, 408 megabytes.
:::

::: answer chk:arn-ritz
1. The residuals are $9 \cdot 10^{-4}$, $10^{-4}$ and $10^{-9}$. Only the third pair has a small residual.
2. Each Ritz value is $y^{\mathsf T} A y$ for a unit vector $y$, and such numbers lie in $[\lambda_{\min}, \lambda_{\max}]$ by @thm:man-courant-fischer.
3. By @thm:arn-minimal, $\lVert p_4(A) v_1 \rVert$ is at most $\lVert p(A) v_1 \rVert$ for the monic polynomial $p$ with roots at the Chebyshev points of $[1, 20]$, which is 751.1.
:::

::: answer chk:arn-lanczos
1. $v_1 = (1, 1)^{\mathsf T} / \sqrt{2}$ gives $\alpha_1 = 2$, $w = (-1, 1)^{\mathsf T} / \sqrt{2}$, $\beta_1 = 1$ and $\alpha_2 = 2$. The Ritz values of $T_2 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ are 1 and 3, the eigenvalues of $A$.
2. For $i \le j - 2$, $v_i^{\mathsf T} A v_j = (A v_i)^{\mathsf T} v_j = 0$, since $A v_i \in \mathcal{K}_{i + 1} \subseteq \mathcal{K}_{j - 1}$ and $v_j \perp \mathcal{K}_{j - 1}$.
3. Degree $2 \cdot 10 - 1 = 19$.
:::

::: answer chk:arn-convergence
1. The smallest eigenvalue of $A$ is the largest of $-A$, with the gap 1 and the spread $98$, so $\gamma = 1/98$ and $\rho = 0.668$, as for $\lambda_1$.
2. $v_1 \in \mathcal{K}_k$, so by @eq:arn-theta-max $\theta_1 \ge v_1^{\mathsf T} A v_1$.
3. In exact arithmetic $\mathcal{K}_k$ stays orthogonal to $u_1$, so $\theta_1$ approaches the largest eigenvalue $\lambda_j$ with $u_j^{\mathsf T} v_1 \ne 0$, which is $\lambda_2$ when $u_2^{\mathsf T} v_1 \ne 0$. In floating point, rounding brings in $u_1$ after some steps.
:::

::: answer chk:arn-finite
1. The component is at most about $\varepsilon_{\mathrm{mach}} \lVert A \rVert / 10^{-10} = 2.2 \cdot 10^{-16} \cdot 8 / 10^{-10} \approx 1.8 \cdot 10^{-5}$.
2. In exact arithmetic $T_k$ has positive $\beta_j$, and an unreduced symmetric tridiagonal matrix has distinct eigenvalues. Also $\mathcal{K}_k$ holds only one direction of each eigenspace, so one eigenvalue cannot be found twice.
3. By @eq:arn-paige, the new vector gains components only along the converged Ritz vectors, and there are few of them.
:::

::: answer chk:arn-restart
1. The restart leaves a factorization of length 5, and $p = 10$ more Lanczos steps return it to length 15, so it takes 10 products.
2. With $\sigma$ inside the spectrum, $A - \sigma I$ has positive and negative eigenvalues, and Cholesky needs a positive definite matrix.
3. $B_k^{\mathsf T} B_k$ is the Lanczos matrix $T_k$ of $A^{\mathsf T} A$ from $v_1$.
:::

## Exercises

::: solution exr:arn-ritz-2x2
1. $A v_1 = (2, 1)^{\mathsf T}$ gives $\alpha_1 = 2$, $w = e_2$, $\beta_1 = 1$ and $v_2 = e_2$. Then $A v_2 - \beta_1 v_1 = (0, 2)^{\mathsf T}$, $\alpha_2 = 2$, $w = 0$ and $\beta_2 = 0$.
2. $T_1 = (2)$ has the Ritz value 2 with $s = 1$, so the residual is $\beta_1 \cdot 1 = 1$. Some eigenvalue lies in $[1, 3]$, and both 1 and 3 do.
3. $T_2 = A$, and its eigenvalues are 1 and 3.
:::

::: solution exr:arn-arnoldi-cost
1. Products: $300 \cdot 10^{7} = 3 \cdot 10^{9}$ flops. Gram-Schmidt: $2 n k (k + 1) = 1.806 \cdot 10^{11}$ flops. Storage: 301 vectors of 8 megabytes, 2408 megabytes.
2. Each step costs $10 n + 9 n$ flops, so $300 \cdot 1.9 \cdot 10^{7} = 5.7 \cdot 10^{9}$ flops. The process keeps three vectors, 24 megabytes.
3. The 31 vectors of $V_{31}$ and the residual take about 248 megabytes.
:::

::: solution exr:arn-lanczos-diag3
1. $v_1 = (1, 1, 1)^{\mathsf T} / \sqrt{3}$ gives $\alpha_1 = 2$, $\beta_1 = \sqrt{2/3} = 0.8165$ and $v_2 = (-1, 0, 1)^{\mathsf T} / \sqrt{2}$. Then $\alpha_2 = 2$, $\beta_2 = 1/\sqrt{3} = 0.5774$ and $v_3 = (1, -2, 1)^{\mathsf T} / \sqrt{6}$, and $\alpha_3 = 2$.
2. $T_2 = \begin{pmatrix} 2 & 0.8165 \\ 0.8165 & 2 \end{pmatrix}$ has the Ritz values $2 \pm \sqrt{2/3}$, that is $1.1835$ and $2.8165$. The unit eigenvectors are $(1, \pm 1)^{\mathsf T} / \sqrt{2}$, so both residuals are $0.5774 / \sqrt{2} = 0.4082$. The eigenvalues of $T_3$ are 1, 2 and 3, and $1 < 1.1835 < 2 < 2.8165 < 3$.
:::

::: solution exr:arn-residual-estimate
1. The residual is $0.02 \cdot 0.05 = 0.001$, so some eigenvalue lies in $[4.699, 4.701]$.
2. By @eq:arn-residual the residual is $\beta_k \lvert e_k^{\mathsf T} s \rvert$, which uses only $T_k$ and $\beta_k$.
:::

::: solution exr:arn-breakdown
By construction $h_{j + 1, j} v_{j + 1} = A v_j - \sum_{i \le j} h_{ij} v_i$, the part of $A v_j$ orthogonal to $\mathcal{K}_j$. So $h_{j + 1, j} = 0$ exactly when $A v_j \in \mathcal{K}_j$. Since $A v_i \in \mathcal{K}_{i + 1} \subseteq \mathcal{K}_j$ for $i < j$, this holds exactly when $A \mathcal{K}_j \subseteq \mathcal{K}_j$. The vector $v_j$ is $A^{j - 1} v$ divided by a nonzero number, plus a vector of $\mathcal{K}_{j - 1}$, so $A v_j \in \mathcal{K}_j$ exactly when $A^{j} v \in \mathcal{K}_j$. That is, some monic $p$ of degree $j$ has $p(A) v = 0$. No monic polynomial of lower degree does, since the process ran $j - 1$ steps and $v, \dots, A^{j - 1} v$ are independent. So $j$ is the degree of the minimal polynomial of $v$. Then $A V_j = V_j H_j$, and $H_j s = \theta s$ gives $A (V_j s) = \theta V_j s$ with $V_j s \ne 0$.
:::

::: solution exr:arn-field-of-values
1. A Ritz value is $\theta = s^{*} H_k s$ with $\lVert s \rVert = 1$, and $s^{*} H_k s = y^{*} A y$ for the unit vector $y = V_k s$.
2. $v_1 = (1, 1)^{\mathsf T} / \sqrt{2}$ and $A v_1 = (5, 1)^{\mathsf T} / \sqrt{2}$, so $h_{11} = 3$, $w = (2, -2)^{\mathsf T} / \sqrt{2}$ and $h_{21} = 2$.
3. $x^{*} A x = 1 + 4 \bar{x}_1 x_2$, and $\bar{x}_1 x_2$ takes every value with modulus at most $\lvert x_1 \rvert \lvert x_2 \rvert \le 1/2$. So $W(A)$ is the disk $\lvert z - 1 \rvert \le 2$. The Ritz value 3 lies on its edge, at distance 2 from the double eigenvalue 1.
:::

::: solution exr:arn-ritz-interlace
$T_k$ is the leading $k \times k$ block of the symmetric $T_{k + 1}$, so @cor:man-interlacing gives the inequalities. Suppose all $\beta_j > 0$ and $\theta$ is an eigenvalue of both. The characteristic polynomials satisfy @eq:arn-pi-recurrence, so $\pi_{k + 1}(\theta) = \pi_k(\theta) = 0$ gives $\pi_{k - 1}(\theta) = 0$. Going down, we reach $\pi_0(\theta) = 0$, but $\pi_0 = 1$. So the inequalities are strict.
:::

::: solution exr:arn-gauss-degree
1. $\pi_k(A) v_1 = \beta_1 \cdots \beta_k \, v_{k + 1}$ by the argument after @eq:arn-pi-recurrence, so the left side is $\lVert \pi_k(A) v_1 \rVert^{2} = (\beta_1 \cdots \beta_k)^{2}$. On the right side $\pi_k(\theta_i) = 0$ for each Ritz value.
2. $\alpha_1 = 2$ and $\pi_1(t) = t - 2$. The left side is $\frac{1}{3}(1 + 0 + 1) = 2/3 = \beta_1^{2}$, and the right side is $\pi_1(2)^{2} = 0$.
:::

::: solution exr:arn-shift-invert
1. $\nu = 1/(50 - 50.3) = -3.3333$, $1/(51 - 50.3) = 1.4286$ and $1/(49 - 50.3) = -0.7692$, for $\lambda = 50$, 51 and 49.
2. The ratio is $1.4286 / 3.3333 = 0.43$. So $\nu = -3.3333$ is well separated at the end of the spectrum of $(A - \sigma I)^{-1}$, and the error falls fast. For $A$ itself, $\lambda = 50$ lies in the middle with neighbours at distance 1, and Lanczos finds the ends first.
3. $\lambda = 50.3 + 1/(-3.3333) = 50.0$.
:::

::: solution exr:arn-gkl-normal
1. Multiply $A^{\mathsf T} U_k = V_k B_k^{\mathsf T} + \beta_k v_{k + 1} e_k^{\mathsf T}$ on the right by $B_k$, and use $A V_k = U_k B_k$ on the left side: $A^{\mathsf T} A V_k = A^{\mathsf T} U_k B_k = V_k B_k^{\mathsf T} B_k + \beta_k v_{k + 1} e_k^{\mathsf T} B_k$, and $e_k^{\mathsf T} B_k = \alpha_k e_k^{\mathsf T}$.
2. $B_k^{\mathsf T} B_k$ is symmetric tridiagonal with the diagonal entries $\alpha_j^{2} + \beta_{j - 1}^{2}$ and the entries $\alpha_j \beta_j$ beside it, and the relation of part 1 is @eq:arn-lanczos-relation for $A^{\mathsf T} A$. By the uniqueness of the Lanczos vectors from $v_1$, these are the Lanczos numbers.
3. $A A^{\mathsf T} U_k = U_k B_k B_k^{\mathsf T} + \beta_k A v_{k + 1} e_k^{\mathsf T}$, and $A v_{k + 1} = \alpha_{k + 1} u_{k + 1} + \beta_k u_k$.
:::

::: solution exr:arn-minimal-unique
1. $p_k(A) v_1 = (h_{21} \cdots h_{k + 1, k}) v_{k + 1}$ is orthogonal to $\mathcal{K}_k$. If $p$ is another monic polynomial of degree $k$ with $p(A) v_1 \perp \mathcal{K}_k$, then $(p - p_k)(A) v_1$ is in $\mathcal{K}_k$ and orthogonal to it, so it is 0. Since $v_1, \dots, A^{k - 1} v_1$ are independent and $p - p_k$ has degree below $k$, $p = p_k$.
2. $\langle p, q \rangle = 0$ for every polynomial $q$ of degree below $k$.
3. The measure puts $1/3$ at 1, 2 and 3. For $k = 1$, $\langle t - \theta, 1 \rangle = 0$ gives $\theta = 2$. For $k = 2$, $p(t) = (t - 2)^{2} - c$ is orthogonal to $t - 2$ by symmetry, and $\langle p, 1 \rangle = 2/3 - c = 0$ gives $c = 2/3$. The Ritz values are $2 \pm \sqrt{2/3}$, as in @exr:arn-lanczos-diag3.
:::

::: solution exr:arn-kaniel-paige-vector
1. $\tan^{2} \angle(y, u_1) = \sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2} / (c_1^{2} p(\lambda_1)^{2}) \le \tan^{2} \phi_1 / T_{k - 1}(1 + 2 \gamma)^{2}$, since $\lvert p(\lambda_i) \rvert \le 1$ for $i \ge 2$.
2. $\tan \phi_1 = \sqrt{99}$ and $T_{29}(1 + 2/98) = 173.44$, so the bound is $0.0574$.
3. This is the computation of the proof of @thm:arn-kaniel-paige. With part 1 it gives the bound $99 \cdot 0.0574^{2} = 0.33$ for the example.
:::

::: solution exr:arn-restart-exact-shift
1. $H_m - \mu I$ is singular, and its first $m - 1$ columns are independent since $H_m$ is unreduced. So $r_{mm} = 0$, the last row of $R Q$ is 0, and the last row of $R Q + \mu I$ is $\mu e_m^{\mathsf T}$.
2. After the first step, $H$ has the block form with the leading $(m - 1) \times (m - 1)$ block $H'$ and the last row $\mu_1 e_m^{\mathsf T}$, and the eigenvalues of $H'$ are the other eigenvalues of $H_m$. The next QR step leaves the zero below the diagonal in the last row in place, so its last rotation is the identity, and it acts on $H'$ as a QR step with an exact shift. By induction, after $p$ steps the entries $h^{+}_{j + 1, j}$ for $j = k, \dots, m - 1$ are zero.
3. $H^{+}$ is block upper triangular with $H_k^{+}$ in the leading block and the shifts on the diagonal of the trailing block. Its eigenvalues are those of $H_m$, so those of $H_k^{+}$ are the eigenvalues that are not shifts.
:::

::: solution exr:arn-paige-identity
1. $(T R)_{ij} = \sum_l t_{il} r_{lj}$ needs $\lvert i - l \rvert \le 1$ and $l < j$, so $i \le j$. For $i = j$ only $l = j - 1$ is left, which gives $\beta_{j - 1} r_{j - 1, j}$. In the same way $(R T)_{ij} = \sum_l r_{il} t_{lj}$ needs $l > i$ and $\lvert l - j \rvert \le 1$, so $i \le j$, and for $i = j$ only $l = j + 1$ is left, with $r_{j, j + 1} \beta_j$.
2. $T R^{\mathsf T} - R^{\mathsf T} T = (R T)^{\mathsf T} - (T R)^{\mathsf T} = -X^{\mathsf T}$, since $T$ is symmetric.
3. $s^{\mathsf T} T R s = \theta s^{\mathsf T} R s = s^{\mathsf T} R T s$.
:::

::: solution exr:arn-compute-laplacian
1. The eigenvalues are $4 - 2 \cos(i \pi / 31) - 2 \cos(j \pi / 31)$. The ten largest distinct ones are 7.979477, 7.948799, 7.918120, 7.898017, 7.867338, 7.827654, 7.816557, 7.796976, 7.746194 and 7.738432. Those with $i \ne j$ are double.
2. With the start vector of the package, both modes give the same counts: 2 at $k = 80$, 4 at $k = 100$, 6 at $k = 120$ and 10 at $k = 150$. Up to $k = 150$ the loss of orthogonality does not change the Ritz values that matter.
3. Without reorthogonalization there are 2 copies of 7.979477 and 2 of 7.948799. With full reorthogonalization there is 1 copy of 7.979477 and 2 of 7.948799. The eigenvalue 7.979477 is simple, so its second copy is a ghost. The eigenvalue 7.948799 is double, and rounding errors bring in the second eigenvector of its eigenspace. Without the full run we could not tell the two cases apart. The Go test `TestComputeExercise` checks these numbers.
:::

::: solution exr:arn-lean-det
Expand the determinant of the $2 \times 2$ matrix and check each value:

```lean
example (θ : ℝ) (h : θ = 1 ∨ θ = 3) :
    (!![(2 : ℝ), 1; 1, 2] - θ • (1 : Matrix (Fin 2) (Fin 2) ℝ)).det = 0 := by
  rcases h with rfl | rfl <;>
  · rw [Matrix.det_fin_two]
    simp
    norm_num
```
:::

::: hint exr:arn-minimal-unique
A vector of $\mathcal{K}_k$ that is orthogonal to $\mathcal{K}_k$ is zero.
:::

::: hint exr:arn-kaniel-paige-vector
Write $y$ in the eigenvectors of $A$ and use the bound $\lvert p(\lambda_i) \rvert \le 1$ for $i \ge 2$.
:::

::: hint exr:arn-restart-exact-shift
An unreduced upper Hessenberg matrix minus an eigenvalue has rank $m - 1$.
:::

::: hint exr:arn-paige-identity
Count which products $t_{il} r_{lj}$ can be nonzero.
:::

::: hint exr:arn-lanczos-paper
The first step fails when the new right and left vectors are orthogonal. Choose the left start vector to make this happen.
:::

::: hint exr:arn-arnoldi-paper
For the matrix with eigenvalues $2^{-j}$, the Krylov vectors are close to dependent after a few steps.
:::
