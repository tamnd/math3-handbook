---
title: Summary
---

- A norm on $M_n$ is unitarily invariant when $\lVert UAV \rVert = \lVert A \rVert$ for all unitary $U$ and $V$. By von Neumann, these norms are exactly the functions $\lVert A \rVert_\Phi = \Phi(\sigma(A))$, where $\Phi$ is a symmetric gauge function. The operator norm, the Frobenius norm, the trace norm, the Ky Fan norms and the Schatten norms are examples.
- A symmetric gauge function is monotone in the absolute values, and $\Phi(x) \le \Phi(y)$ when $|x| \prec_w |y|$. If $\Phi(e_1) = 1$, then $\lVert A \rVert \le \lVert A \rVert_\Phi \le \lVert A \rVert_1$.
- Fan's dominance theorem: $\lVert A \rVert \le \lVert B \rVert$ in every unitarily invariant norm if and only if $\lVert A \rVert_{(k)} \le \lVert B \rVert_{(k)}$ for $k = 1, \dots, n$, that is, $\sigma(A) \prec_w \sigma(B)$.
- Von Neumann's trace inequality: $|\operatorname{tr} A^*B| \le \sum_i \sigma_i(A)\sigma_i(B)$. Hence the dual norm of $\lVert \cdot \rVert_\Phi$ is $\lVert \cdot \rVert_{\Phi'}$ with the dual gauge function $\Phi'$, and Hölder's inequality holds for Schatten norms. Also $\lVert XAY \rVert_\Phi \le \lVert X \rVert \lVert A \rVert_\Phi \lVert Y \rVert$.
- Mirsky: $|\sigma(A) - \sigma(B)| \prec_w \sigma(A - B)$. So the truncated singular value decomposition $A_k$ is a best approximation of rank at most $k$ in every unitarily invariant norm. For Hermitian $A$ and $B$, also $\Phi(\lambda(A) - \lambda(B)) \le \lVert A - B \rVert_\Phi$.
- In every unitarily invariant norm, the polar factor $U$ of $A = UP$ is a nearest unitary matrix to $A$. The Hermitian part $(A + A^*)/2$ is a nearest Hermitian matrix.
- The compound matrix $C_k(A)$ of the minors of size $k$ is multiplicative. Its eigenvalues are the products of $k$ eigenvalues of $A$, and its singular values are the products of $k$ singular values. This gives Weyl's majorant theorem $|\lambda(A)| \prec_{\log} \sigma(A)$ and Horn's theorem $\sigma(AB) \prec_{\log} \sigma(A)\sigma(B)$.
- The arithmetic-geometric mean inequality for matrices: $2\sigma_j(A^*B) \le \lambda_j(AA^* + BB^*)$, so $2\lVert A^*B \rVert_\Phi \le \lVert AA^* + BB^* \rVert_\Phi$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi(x)$ | a symmetric gauge function of $x \in \mathbb{R}^n$ | @sec:uinv-gauge |
| $\lVert A \rVert_\Phi$ | the unitarily invariant norm $\Phi(\sigma(A))$ | @sec:uinv-gauge |
| $\lVert A \rVert_{(k)}$ | the Ky Fan norm $\sigma_1(A) + \dots + \sigma_k(A)$ | @sec:uinv-gauge |
| $\lVert A \rVert_p$ | the Schatten norm $(\sum_i \sigma_i(A)^p)^{1/p}$, and $\sigma_1(A)$ for $p = \infty$ | @sec:uinv-gauge |
| $\lvert x \rvert$ | the list $(\lvert x_1 \rvert, \dots, \lvert x_n \rvert)$ | @sec:uinv-gauge |
| $\Phi'$ | the dual gauge function of $\Phi$ | @sec:uinv-duality |
| $A_k$ | the truncated singular value decomposition of rank $k$ of $A$ | @sec:uinv-mirsky |
| $\mathbf{1}$ | the vector whose entries are all $1$ | @sec:uinv-nearest |
| $C_k(A)$ | the compound matrix of the minors of size $k$ of $A$ | @sec:uinv-compound |
| $A[S, T]$ | the submatrix of $A$ with the rows in $S$ and the columns in $T$ | @sec:uinv-compound |
