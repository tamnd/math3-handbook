---
title: Summary
---

- On a matrix with $\kappa = 10^{6}$ the four ways to compute $Q$ lose orthogonality as $u \kappa^{2}$, $u \kappa$, $u$ and $u$: classical Gram-Schmidt, modified Gram-Schmidt, classical Gram-Schmidt run twice and Householder QR (@sec:qrl-opening, @fig:qrl-orthogonality).
- Householder QR chooses the sign of $\alpha$ against $x_1$ to avoid cancellation, stores $v$ with $v_1 = 1$ and $1 \le \beta \le 2$, and costs $2 m n^{2} - \tfrac23 n^{3}$ flops. The compact WY form $I - Y T Y^{\mathsf T}$ applies a block of reflections with matrix products (@eq:qrl-beta, @prop:qrl-householder-cost, @def:qrl-wy, @prop:qrl-wy).
- A Givens rotation makes one entry zero, and @alg:qrl-givens computes $c$ and $s$ without overflow. Rotations factor a Hessenberg matrix in $O(n^{2})$ flops, and $R Q$ is again Hessenberg (@def:qrl-givens, @prop:qrl-givens-safe, @eq:qrl-hessenberg-qr).
- Householder QR is backward stable: $A + \Delta A = Q \hat{R}$ with $Q$ exactly orthogonal and $\lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2$, and the computed $\hat{Q}$ is orthogonal to working accuracy (@thm:qrl-householder-stable).
- Modified Gram-Schmidt on $A$ is Householder QR on the matrix $A$ padded by $n$ rows of zeros, also in floating point. So its $\hat{R}$ is backward stable, and its $\hat{Q}$ loses orthogonality as $u \kappa$ (@thm:qrl-mgs-householder, @thm:qrl-mgs-orthogonality).
- The least squares solution has the condition number $2 \kappa / \cos \theta + \kappa^{2} \tan \theta$, where $\theta$ is the angle between $b$ and the range of $A$. QR solves the problem in a backward stable way, while the normal equations give errors of size $u \kappa^{2}$ even for $\theta = 0$ (@thm:qrl-ls-perturbation, @thm:qrl-ls-backward-stable, @fig:qrl-ls-sensitivity).
- The augmented system $K_\alpha$ is symmetric indefinite with the eigenvalues $\alpha$ and $\alpha/2 \pm \sqrt{\alpha^{2}/4 + \sigma_i^{2}}$. With $\alpha$ near $\sigma_n$ its condition number is of order $\kappa$ (@def:qrl-augmented-system, @prop:qrl-augmented).
- Column pivoting gives $\lvert r_{11} \rvert \ge \lvert r_{22} \rvert \ge \dots$ and reveals the rank of most matrices. On the Kahan matrix it makes no exchange, and $\lvert r_{nn} \rvert$ exceeds $\sigma_n$ by a factor of $2.0 \cdot 10^{6}$ for $n = 50$. Strong rank-revealing QR bounds this factor by a polynomial in $n$ (@def:qrl-column-pivoting, @def:qrl-kahan-matrix, @prop:qrl-kahan, @prop:qrl-strong-rrqr, @fig:qrl-kahan).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha$ | the image $\alpha e_1$ of $x$ under the Householder reflection, $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$ | @sec:qrl-householder |
| $\beta$ | the number $2/(v^{\mathsf T} v)$ stored with the Householder vector $v$ | @sec:qrl-householder |
| $Y$, $T$ | the matrix of Householder vectors and the upper triangular matrix of the compact WY form | @sec:qrl-householder |
| $c$, $s$ | the cosine and sine of a Givens rotation | @sec:qrl-givens |
| $\tilde{\gamma}_k$ | the constant $c k u/(1 - c k u)$ for a small integer constant $c$ | @sec:qrl-stability |
| $\theta$ | the angle between $b$ and the range of $A$ in a least squares problem | @sec:qrl-ls-condition |
| $K_\alpha$ | the augmented matrix with the blocks $\alpha I$, $A$, $A^{\mathsf T}$ and 0 | @sec:qrl-ls-condition |
| $\Pi$ | the permutation of the columns in QR with column pivoting | @sec:qrl-pivoting |
| $K_n(\theta)$ | the Kahan matrix of order $n$ | @sec:qrl-pivoting |
