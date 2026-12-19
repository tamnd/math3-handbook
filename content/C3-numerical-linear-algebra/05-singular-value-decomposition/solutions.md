---
title: Solutions
---

## Check yourself

::: answer chk:svdc-opening
1. It is symmetric, and $x^{\mathsf T} A x$ is an integral of $\lvert \sum_j x_j e^{\mathrm i j \omega} \rvert^{2}$ against the Fourier transform of the Gaussian, which is positive. So $A$ is positive definite.
2. 44. Within errors of size $10^{-8}$ the matrix cannot be told apart from one of rank 44.
3. $64 \varepsilon_{\mathrm{mach}} = 128 u$.
:::

::: answer chk:svdc-perturbation
1. The absolute error is at most $10^{-15}$, a relative error of $10^{-5}$, so about 5 digits.
2. $J(A)$ has the eigenvalues $\pm 3 \sqrt 5$ and $\pm \sqrt 5$, by @prop:svdc-jordan-wielandt and @exr:svdc-running.
3. The value moves by at most $\lVert E \rVert_2$. The vector moves by about $\lVert E \rVert_2$ divided by the gap to the nearest other singular value, which may be small.
:::

::: answer chk:svdc-bidiagonal
1. Four from the left and two from the right, as in @fig:svdc-bidiagonal-steps.
2. $B^{\mathsf T} B = \begin{pmatrix} 1 & 3 \\ 3 & 13 \end{pmatrix}$.
3. No. It costs $4 n^{3}$ against $\tfrac83 n^{3}$.
:::

::: answer chk:svdc-golub-reinsch
1. On $d_{lo}$, $f_{lo}$ and the shift, which depends on the last two columns of the block.
2. A test against $\lVert B \rVert_2$ would set to zero entries that are large compared with a small singular value, and would destroy it. The test against the neighbours is safer, but setting $f_i$ to 0 is not a scaling, so @thm:svdc-demmel-kahan does not cover it. Demmel and Kahan use a sharper test for full relative accuracy.
3. Every new entry is a product or quotient of old ones, each with a small relative error, so @thm:svdc-demmel-kahan applies. The shifted step subtracts $\mu$ and may cancel.
:::

::: answer chk:svdc-rank
1. Three. Since $10^{-3} > 10^{-6} + 10^{-7}$ and $10^{-9} < 10^{-6} - 10^{-7}$, @eq:svdc-rank-gap holds and the rank does not change.
2. $10 (1000 + 800 + 1) = 18010$, against $8 \cdot 10^{5}$.
3. $\sigma_6$, by @prop:svdc-truncated-error.
:::

::: answer chk:svdc-regularization
1. They are $u_i^{\mathsf T} b_{\mathrm{ex}} + u_i^{\mathsf T} e$. The first part falls with $\sigma_i$, and the second has the size $\lVert e \rVert / 8$ for every $i$.
2. $9 / 10$.
3. One SVD: it costs $O(n^{3})$ once and then $O(n)$ for each $\lambda$, while each QR costs $O(n^{3})$.
:::

::: answer chk:svdc-tls
1. If $A$ has full column rank, then $\sigma_{n + 1}(C) = 0 < \sigma_n(A)$, and $x_{\mathrm{TLS}}$ is the exact solution of $A x = b$, which is also $x_{\mathrm{LS}}$.
2. The errors in $t$ spread the points horizontally, and least squares, which corrects only $y$, flattens the line. Total least squares corrects both.
3. Then $\sigma_n(A) = 0 \le \sigma_{n + 1}(C)$, and it stops at line 3.
:::

::: solution exr:svdc-running
1. $A^{\mathsf T} A = \begin{pmatrix} 25 & 20 \\ 20 & 25 \end{pmatrix}$, with the eigenvalues $45$ and $5$ for $(1, 1)$ and $(1, -1)$. So $\sigma_1 = 3 \sqrt 5$ and $\sigma_2 = \sqrt 5$.
2. $\sigma_1 \sigma_2 = 15 = \lvert \det A \rvert$, and $45 + 5 = 9 + 16 + 25$.
3. If $A + E$ is singular, then $\sigma_2(A + E) = 0$, and the theorem gives $\lVert E \rVert_2 \ge \sqrt 5$. The matrix $E = -\sqrt 5 \, u_2 v_2^{\mathsf T}$ attains it.
:::

::: solution exr:svdc-rank-diag
The rank is 2, and the nearest matrix of rank 2 is $\operatorname{diag}(1, 10^{-3}, 0)$, at distance $10^{-12}$. The conditions $10^{-3} > 10^{-8} + \eta$ and $10^{-12} < 10^{-8} - \eta$ hold for $\eta < 10^{-8} - 10^{-12}$.
:::

::: solution exr:svdc-tik-half
At $\sigma = \lambda$ the factor is $\lambda^{2} / (2 \lambda^{2})$. It is $0.99$ at $\sigma = \sqrt{99} \, \lambda \approx 9.95 \lambda$ and $0.01$ at $\sigma = \lambda / \sqrt{99} \approx 0.1005 \lambda$, close to the decades $10 \lambda$ and $\lambda / 10$ of the figure.
:::

::: solution exr:svdc-jordan-wielandt
$J(A) (u_i, \pm v_i) = (\pm A v_i, A^{\mathsf T} u_i) = (\pm \sigma_i u_i, \sigma_i v_i) = \pm \sigma_i (u_i, \pm v_i)$. For $j > n$, $u_j$ is orthogonal to the range of $A$, so $A^{\mathsf T} u_j = 0$ and $J(A)(u_j, 0) = 0$. The $2n + (m - n) = m + n$ vectors are orthonormal after the scaling by $1/\sqrt 2$ of the first $2n$, so they are a full set of eigenvectors. For the $3 \times 2$ example the eigenvalues are $\pm 2$, $\pm 1$ and $0$.
:::

::: solution exr:svdc-bidiag-cost
$P_k$ has length $m - k + 1$ and acts on the columns $k + 1, \dots, n$, at $4(m - k + 1)(n - k)$ flops. $Q_k$ has length $n - k$ and acts on the rows $k + 1, \dots, m$, at $4(m - k)(n - k)$ flops. To leading order the sum is $8 \sum_{j = 0}^{n - 1} (m - j)(n - j) \approx 8 (\tfrac12 m n^{2} - \tfrac16 n^{3})$, as in the proof of @prop:qrl-householder-cost.
:::

::: solution exr:svdc-distance
If $A + E$ is singular, then $\sigma_n(A + E) = 0$, and @thm:svdc-perturbation gives $\lVert E \rVert_2 \ge \sigma_n$. The matrix $E = -\sigma_n u_n v_n^{\mathsf T}$ has norm $\sigma_n$, and $(A + E) v_n = 0$. Finally $\lVert A^{-1} \rVert_2 = 1/\sigma_n$.
:::

::: solution exr:svdc-stacked
The Gram matrix $A^{\mathsf T} A + \lambda^{2} I = V (\Sigma^{\mathsf T} \Sigma + \lambda^{2} I) V^{\mathsf T}$ has the eigenvalues $\sigma_i^{2} + \lambda^{2}$. So the condition number is $((\sigma_1^{2} + \lambda^{2}) / (\sigma_n^{2} + \lambda^{2}))^{1/2}$. Householder QR of the stacked matrix is backward stable (@thm:qrl-householder-stable). Forming $A^{\mathsf T} A$ squares the condition number, and for small $\lambda$ it adds rounding errors of size $u \sigma_1^{2}$, which may exceed $\lambda^{2}$.
:::

::: solution exr:svdc-tsvd-min
With $y = V^{\mathsf T} x$ and $c = U^{\mathsf T} b$, $\lVert A_k x - b \rVert^{2} = \sum_{i \le k} (\sigma_i y_i - c_i)^{2} + \sum_{i > k} c_i^{2}$. The minimizers have $y_i = c_i / \sigma_i$ for $i \le k$ and any $y_i$ for $i > k$. So $x = x_k + w$ with $w$ in the span of $v_{k + 1}, \dots, v_n$, and $\lVert x \rVert^{2} = \lVert x_k \rVert^{2} + \lVert w \rVert^{2}$.
:::

::: solution exr:svdc-chan
QR costs $2 m n^{2} - \tfrac23 n^{3}$, and @alg:svdc-bidiagonalize on $R$ costs $4 n^{3} - \tfrac43 n^{3} = \tfrac83 n^{3}$, a total of $2 m n^{2} + 2 n^{3}$. It is smaller than $4 m n^{2} - \tfrac43 n^{3}$ when $2 m n^{2} > \tfrac{10}{3} n^{3}$, that is, $m > \tfrac53 n$. As $m / n \to \infty$ the ratio of the costs tends to $\tfrac12$.
:::

::: solution exr:svdc-perturbation
@lem:weyl-singular with $X = A$, $Y = E$ and $j = 1$ gives $\sigma_i(A + E) \le \sigma_i(A) + \lVert E \rVert_2$. With $X = A + E$ and $Y = -E$ it gives $\sigma_i(A) \le \sigma_i(A + E) + \lVert E \rVert_2$. For eigenvalues, $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $E = \begin{pmatrix} 0 & 0 \\ \epsilon & 0 \end{pmatrix}$ give the eigenvalues $\pm \sqrt{\epsilon}$, which move by more than $\lVert E \rVert_2 = \epsilon$ when $\epsilon < 1$.
:::

::: solution exr:svdc-filter
With the full SVD, $A^{\mathsf T} A + \lambda^{2} I = V (\Sigma^{\mathsf T} \Sigma + \lambda^{2} I) V^{\mathsf T}$ and $A^{\mathsf T} b = V \Sigma^{\mathsf T} c$. So $V^{\mathsf T} x_\lambda$ has the entries $\sigma_i c_i / (\sigma_i^{2} + \lambda^{2}) = \varphi_i c_i / \sigma_i$. As $\lambda \to 0$, $\varphi_i \to 1$ for $\sigma_i > 0$, and the terms with $\sigma_i = 0$ are 0. The limit is $\sum_{\sigma_i > 0} (c_i / \sigma_i) v_i = A^{+} b$, which is $x_{\mathrm{LS}}$ for full column rank.
:::

::: solution exr:svdc-tls
The top block of $C^{\mathsf T} C v = \sigma^{2} v$ reads $A^{\mathsf T} A w + A^{\mathsf T} b \, v_{n + 1} = \sigma^{2} w$ with $w = (v_1, \dots, v_n)$. Divide by $-v_{n + 1}$ to get $A^{\mathsf T} A x - A^{\mathsf T} b = \sigma^{2} x$. In the SVD of $A$, the coefficients of $x_{\mathrm{TLS}}$ are $\sigma_i c_i / (\sigma_i^{2} - \sigma^{2})$, and those of $x_{\mathrm{LS}}$ are $c_i / \sigma_i$. Since $\sigma_i > \sigma \ge 0$, each of the first is at least the second in size.
:::

::: solution exr:svdc-implicit-shift
The off-diagonal entries of $T$ are $d_i f_i \ne 0$, so $T - \mu I$ is unreduced and nonsingular. In its QR factorization $R$ is nonsingular, and $Q = (T - \mu I) R^{-1}$ is upper Hessenberg with $q_{k + 1, k} \ne 0$. Then $Q^{\mathsf T} T Q = R Q + \mu I$ is upper Hessenberg with a nonzero subdiagonal, and it is symmetric, so it is unreduced tridiagonal. The matrix $\bar B^{\mathsf T} \bar B = \bar V^{\mathsf T} T \bar V$ is tridiagonal with $\bar V e_1 = \pm Q e_1$. By the recurrence @eq:arn-lanczos, each column of $Q$ follows from the previous two, up to sign, since the off-diagonal entries are nonzero. The columns of $\bar V$ obey the same recurrence. Induction gives $\bar V = Q D$, and then @eq:svdc-implicit.
:::

::: solution exr:svdc-lcurve
$\varphi_i' = d\varphi_i / d\lambda = -2 \lambda \sigma_i^{2} / (\sigma_i^{2} + \lambda^{2})^{2} < 0$ for $\sigma_i > 0$. In @eq:svdc-lnorms the terms of $\rho^{2}$ grow and those of $\eta^{2}$ fall, strictly if some $c_i \ne 0$ with $\sigma_i > 0$. Next, $d(\eta^{2}) / d\lambda = \sum 2 \varphi_i \varphi_i' c_i^{2} / \sigma_i^{2}$ and $d(\rho^{2}) / d\lambda = -\sum 2 (1 - \varphi_i) \varphi_i' c_i^{2}$. Since $\varphi_i / \sigma_i^{2} = 1/(\sigma_i^{2} + \lambda^{2}) = (1 - \varphi_i) / \lambda^{2}$, the ratio is $-1/\lambda^{2}$.
:::

::: solution exr:svdc-demmel-kahan
By the min-max characterization, $\sigma_i(X Y) \le \lVert X \rVert_2 \sigma_i(Y)$ and $\sigma_i(Y X) \le \lVert X \rVert_2 \sigma_i(Y)$, which gives the first claim. To scale $d_k$ by $\alpha$, take $D_1$ with $\alpha$ in the rows $k, \dots, n$ and $D_2$ with $1/\alpha$ in the columns $k + 1, \dots, n$, and ones elsewhere. To scale $f_k$, take $D_2$ with $\alpha$ in the columns $k + 1, \dots, n$ and $D_1$ with $1/\alpha$ in the rows $k + 1, \dots, n$. Each scaling moves every $\sigma_i$ by at most $\max(\lvert \alpha \rvert, 1/\lvert \alpha \rvert)$ either way. Apply the $2n - 1$ scalings in turn and multiply the factors.
:::

::: solution exr:svdc-history
Stewart [@stewart1993] reports that Beltrami treated real square matrices with distinct singular values, from the eigenvectors of $A^{\mathsf T} A$ and $A A^{\mathsf T}$. Jordan, independently, treated the general case by maximizing $x^{\mathsf T} A y$ over unit vectors and deflating. Schmidt proved the approximation theorem in 1907 for integral operators. Eckart and Young found it again for matrices in 1936 [@eckart1936], and their names stuck.
:::

::: solution exr:svdc-deblur
With noise $10^{-2}$ the coefficients reach the noise level earlier than with $10^{-4}$, so fewer terms are usable and the errors are larger. The jump stays blurred, since it needs the later singular vectors. In two dimensions $B = A X A$ for symmetric $A$, and $\hat X = V F V^{\mathsf T}$ with $f_{ij} = \varphi_{ij} (u_i^{\mathsf T} B u_j) / (\sigma_i \sigma_j)$.
:::

::: solution exr:svdc-lean
`Matrix.mul_fin_two` turns the product into the matrix of the four entries $3 \cdot 3 + 4 \cdot 4$ and so on, and `norm_num` evaluates them. `Matrix.det_fin_two_of` gives $25 \cdot 25 - 20 \cdot 20 = 225$.

```lean
import Mathlib

theorem svdc_gram :
    !![(3 : ℝ), 4; 0, 5] * !![(3 : ℝ), 0; 4, 5] = !![25, 20; 20, 25] ∧
      (!![(25 : ℝ), 20; 20, 25]).det = 225 := by
  constructor
  · rw [Matrix.mul_fin_two]
    norm_num
  · rw [Matrix.det_fin_two_of]
    norm_num
```
:::
