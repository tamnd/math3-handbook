---
title: Solutions
---

## Check yourself

::: answer chk:nla-floating
1. $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.2 \cdot 10^{-7}$ and $u = 2^{-24} \approx 6.0 \cdot 10^{-8}$.
2. $\gamma_3 = 3u / (1 - 3u) \approx 3.3 \cdot 10^{-16}$.
3. Here $s = 2^{-52}$ and $\sum \lvert x_i y_i \rvert \approx 2$, so the bound is $\lvert \hat{s} - s \rvert \le 2 \gamma_2 \approx 2^{-51} = 2s$. It allows a relative error of 2, so it promises no correct digit. In this case the computed sum is in fact exact, but cancellation in general destroys relative accuracy.
:::

::: answer chk:nla-stability
1. By @eq:nla-rule the relative error is at most about $10^{8} \cdot 10 \cdot 1.1 \cdot 10^{-16} \approx 10^{-7}$, so about 7 correct digits.
2. Step 1 adds row 1 to rows 2 and 3, and step 2 adds row 2 to row 3. So $U = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 4 \end{bmatrix}$ and $\rho_3 = 4$.
3. $Q(v + e) - Qv = Qe$, and $\lVert Qe \rVert_2^2 = e^{\mathsf T} Q^{\mathsf T} Q e = \lVert e \rVert_2^2$.
:::

::: answer chk:nla-qr-algorithm
1. The six entries $(i, j)$ with $i > j + 1$: $(3, 1)$, $(4, 1)$, $(5, 1)$, $(4, 2)$, $(5, 2)$ and $(5, 3)$.
2. By @eq:nla-qr-step the new matrix is $Q^{\mathsf T} H Q$ with $Q$ orthogonal, a similarity.
3. The entry $(2, 1)$, which shrinks by the factor $9.9 / 10 = 0.99$ per step. The entry $(3, 2)$ shrinks by $1 / 9.9$.
:::

::: answer chk:nla-krylov
1. $A e_1 = e_2$ and $A^2 e_1 = e_3$, so $\mathcal{K}_3(A, e_1) = \operatorname{span}\{e_1, e_2, e_3\}$.
2. $H_k = Q_k^{\mathsf T} A Q_k$ is symmetric. A symmetric matrix with zeros below the subdiagonal has zeros above the superdiagonal too.
3. The factor is $99/101 \approx 0.980$. We need $2 \cdot 0.980^k \le 10^{-10}$, so $k \approx \ln(2 \cdot 10^{10}) / 0.0198 \approx 1200$.
:::

::: answer chk:nla-randomized
1. 30 samples, with probability 1.
2. $QQ^{\mathsf T} A$ has rank at most $\ell$, and by @thm:eckart-young every matrix $B$ of rank at most $\ell$ has $\lVert A - B \rVert_2 \ge \sigma_{\ell + 1}$.
3. The fifth powers: $1$, $0.9^5 \approx 0.590$ and $0.8^5 \approx 0.328$.
:::

## Exercises

::: solution exr:nla-epsilon
1. For `float32`, $\varepsilon_{\mathrm{mach}} = 2^{-23} \approx 1.2 \cdot 10^{-7}$ and $u = 2^{-24} \approx 6.0 \cdot 10^{-8}$, about 7 decimal digits. For `bfloat16`, $\varepsilon_{\mathrm{mach}} = 2^{-7} \approx 7.8 \cdot 10^{-3}$ and $u \approx 3.9 \cdot 10^{-3}$, between 2 and 3 digits.
2. $1 + 2^{-53}$ lies halfway between $1$ and $1 + 2^{-52}$. The tie goes to the number with an even last digit, which is $1$. So $\operatorname{fl}(1 + u) = 1$.
3. No. For every $x$ with $u < x \le \varepsilon_{\mathrm{mach}}$ the number $1 + x$ is nearer to $1 + \varepsilon_{\mathrm{mach}}$ than to $1$, so $\operatorname{fl}(1 + x) > 1$. The set of such $x$ has no least element; its greatest lower bound is $u$.
:::

::: solution exr:nla-hessenberg-3
Take $v = (3, 4) - (-5, 0) = (8, 4)$, or $(2, 1)$ after scaling. Then $P = I - 2 vv^{\mathsf T} / v^{\mathsf T} v = \begin{bmatrix} -3/5 & -4/5 \\ -4/5 & 3/5 \end{bmatrix}$, and $P(3, 4) = (-5, 0)$. Multiplying the rows 2 and 3 of $A$ by $P$ gives the rows $(-5, -3/5, -11/5)$ and $(0, -4/5, 2/5)$. Then the columns 2 and 3 are mixed by $P$:
$$ H = \begin{bmatrix} 1 & -2 & -1 \\ -5 & 53/25 & -21/25 \\ 0 & 4/25 & 22/25 \end{bmatrix} . $$
The entry $(3, 1)$ is 0, so $H$ is upper Hessenberg, and its trace is $1 + 53/25 + 22/25 = 4$, the trace of $A$.
:::

::: solution exr:nla-wilkinson-matrix
All the candidates for a pivot have size 1, so no rows are exchanged. Step 1 adds row 1 to rows 2, 3 and 4, and the last column becomes $(1, 2, 2, 2)$. Step 2 adds row 2 to rows 3 and 4, and the last column becomes $(1, 2, 4, 4)$. Step 3 adds row 3 to row 4. So
$$ U = \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 8 \end{bmatrix} , $$
$L$ has $-1$ in every place below the diagonal, and $\rho_4 = 8 = 2^3$.
:::

::: solution exr:nla-krylov-dim
$\mathcal{K}_1 = \operatorname{span}\{(1, 1, 0)\}$. Since $Ab = (1, 2, 0)$, $\mathcal{K}_2$ is the plane $z = 0$. Since $A^2 b = (1, 4, 0)$ lies in that plane, $\mathcal{K}_3 = \mathcal{K}_2$. The vector $b$ is a combination of the eigenvectors $e_1$ and $e_2$ only, and their span is invariant under $A$. The solution $x = (1, \frac{1}{2}, 0)$ lies in $\mathcal{K}_2$, and by @thm:nla-cg-optimal $x_2$ minimizes the error over $\mathcal{K}_2$, so $x_2 = x$.
:::

::: solution exr:nla-qr-by-hand
1. $H = QR$ with $Q = \frac{1}{\sqrt{5}} \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$ and $R = \frac{1}{\sqrt{5}} \begin{bmatrix} 5 & 4 \\ 0 & -3 \end{bmatrix}$. Then $H' = RQ = \frac{1}{5} \begin{bmatrix} 13 & -6 \\ -6 & -3 \end{bmatrix}$. The entry $(2, 1)$ went from $2$ to $-1.2$. In the long run each step multiplies it by about $\lvert -1 / 3 \rvert$.
2. $H - I = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix} = QR$ with $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $R = 2I$. Then $RQ + I = H$. The shift $1$ lies halfway between $3$ and $-1$, so the factor $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ is 1.
3. $H - 3I = \begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} = QR$ with $Q = \frac{1}{\sqrt{2}} \begin{bmatrix} -1 & 1 \\ 1 & 1 \end{bmatrix}$ and $R = \begin{bmatrix} 2\sqrt{2} & -2\sqrt{2} \\ 0 & 0 \end{bmatrix}$. Then $RQ = \begin{bmatrix} -4 & 0 \\ 0 & 0 \end{bmatrix}$ and $H' = \begin{bmatrix} -1 & 0 \\ 0 & 3 \end{bmatrix}$. So $h'_{21} = 0$ and $h'_{22} = 3$: one step finds the eigenvalue.
:::

::: solution exr:nla-cg-two-steps
Start with $r_0 = p_0 = (1, 2)$. Then $A p_0 = (6, 7)$, $\alpha_0 = 5/20 = 1/4$, $x_1 = (1/4, 1/2)$ and $r_1 = (-1/2, 1/4)$, with $r_1^{\mathsf T} r_0 = 0$. Next $\beta_0 = (5/16)/5 = 1/16$ and $p_1 = (-7/16, 3/8)$, with $p_1^{\mathsf T} A p_0 = -42/16 + 21/8 = 0$. Then $A p_1 = (-11/8, 11/16)$, $\alpha_1 = (5/16)/(110/128) = 4/11$, and
$$ x_2 = \left( \tfrac{1}{4}, \tfrac{1}{2} \right) + \tfrac{4}{11} \left( -\tfrac{7}{16}, \tfrac{3}{8} \right) = \left( \tfrac{1}{11}, \tfrac{7}{11} \right) . $$
Indeed $A x_2 = (11/11, 22/11) = b$, and $r_2 = 0$.
:::

::: solution exr:nla-outer-product
The products $1 \cdot 1 = 1$ and $1 \cdot (1 + \varepsilon) = 1 + \varepsilon$ are exact. The product $(1 + \varepsilon)^2 = 1 + 2\varepsilon + \varepsilon^2$ rounds to $1 + 2\varepsilon$, since the spacing near 1 is $\varepsilon$ and $\varepsilon^2 < \varepsilon / 2$. So
$$ \operatorname{fl}(x y^{\mathsf T}) = \begin{bmatrix} 1 & 1 + \varepsilon \\ 1 + \varepsilon & 1 + 2\varepsilon \end{bmatrix} , \qquad \det = 1 + 2\varepsilon - (1 + \varepsilon)^2 = -\varepsilon^2 \neq 0 . $$
Each entry has a relative error at most $u$, by @eq:nla-model. But a matrix $\hat{x} \hat{y}^{\mathsf T}$ has rank at most 1, so the computed matrix is not the exact outer product of any two vectors, near $x$ and $y$ or not.
:::

::: solution exr:nla-ritz-bounds
In exact arithmetic $T_k = Q_k^{\mathsf T} A Q_k$ is the leading $k \times k$ block of $T_{k + 1}$. By @cor:man-interlacing the eigenvalues of $T_k$ interlace those of $T_{k + 1}$, so $\theta^{(k)}_{\max} \le \theta^{(k + 1)}_{\max}$. For the second inequality, $\theta^{(k)}_{\max}$ is the largest value of $y^{\mathsf T} T_k y / y^{\mathsf T} y$ by @thm:rayleigh. With $x = Q_k y$ we have $x^{\mathsf T} x = y^{\mathsf T} y$ and $x^{\mathsf T} A x = y^{\mathsf T} T_k y$. So $\theta^{(k)}_{\max}$ is a value of the Rayleigh quotient of $A$, which is at most $\lambda_{\max}(A)$.
:::

::: solution exr:nla-qr-power
For $k = 1$: $A = Q_1 R_1$, and $H_1 = R_1 Q_1 = Q_1^{\mathsf T} A Q_1$. Assume both claims for $k - 1$. Then $H_k = R_k Q_k = Q_k^{\mathsf T} H_{k - 1} Q_k = Q_k^{\mathsf T} \bar{Q}_{k - 1}^{\mathsf T} A \bar{Q}_{k - 1} Q_k = \bar{Q}_k^{\mathsf T} A \bar{Q}_k$. For the powers, $A \bar{Q}_{k - 1} = \bar{Q}_{k - 1} H_{k - 1} = \bar{Q}_{k - 1} Q_k R_k$. So
$$ A^k = A \bar{Q}_{k - 1} \bar{R}_{k - 1} = \bar{Q}_{k - 1} Q_k R_k \bar{R}_{k - 1} = \bar{Q}_k \bar{R}_k . $$
:::

::: solution exr:nla-rsvd-exact
One run printed $0.158$ for $\ell = 4$, $2.0 \cdot 10^{-15}$ for $\ell = 5$ and $1.5 \cdot 10^{-15}$ for $\ell = 8$. For $\ell = 4$ the matrix $QQ^{\mathsf T} A$ has rank at most 4, so by @thm:eckart-young the error is at least $\sigma_5 = 1/16$. Four random samples do not find the best subspace of dimension 4, so the error is larger. For $\ell = 5$, @prop:nla-range-exact says that the samples span the range of $A$, and the error is rounding. For $\ell = 8$ the extra samples add nothing to the range, and the error stays at the level of rounding.
:::

::: hint exr:nla-tridiagonal
If $A$ is symmetric, so is $Q^{\mathsf T} A Q$, and a symmetric Hessenberg matrix is tridiagonal. For the QR step use @eq:nla-qr-step and @thm:nla-qr-step together. Store only the diagonal and the subdiagonal, and count the entries that each rotation changes.
:::

::: hint exr:nla-shift-exact
The first $n - 1$ columns of $H - sI$ are independent, because the subdiagonal entries are nonzero. So the rotations give an $R$ whose first $n - 1$ diagonal entries are nonzero, and $\det R = 0$ forces $r_{nn} = 0$. Then the last row of $R$, and of $RQ$, is 0.
:::

::: hint exr:nla-lanczos-from-arnoldi
In the Arnoldi method $h_{ij} = q_i^{\mathsf T} A q_j$. Since $H_k$ is symmetric and tridiagonal, $h_{ij} = 0$ for $i < j - 1$, and $h_{j - 1, j} = h_{j, j - 1} = \beta_{j - 1}$.
:::

::: hint exr:nla-cg-chebyshev
The map $\lambda \mapsto (\lambda_{\max} + \lambda_{\min} - 2\lambda)/(\lambda_{\max} - \lambda_{\min})$ sends $[\lambda_{\min}, \lambda_{\max}]$ onto $[-1, 1]$, where $\lvert T_k \rvert \le 1$, and sends 0 to $z = (\kappa + 1)/(\kappa - 1)$. For $z > 1$, $T_k(z) = \frac{1}{2}\bigl((z + \sqrt{z^2 - 1})^k + (z - \sqrt{z^2 - 1})^k\bigr)$, and $z + \sqrt{z^2 - 1} = (\sqrt{\kappa} + 1)/(\sqrt{\kappa} - 1)$.
:::
