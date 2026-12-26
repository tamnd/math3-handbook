---
title: Norms and the condition number
---

How large is a matrix? For a vector the answer is its length. For a matrix there are two natural answers, and the singular values give both.

::: definition def:spectral-norm (Spectral norm)
The **spectral norm** of a real $m \times n$ matrix $A$ is the largest factor by which $A$ stretches a vector,
$$ \lVert A \rVert = \max_{\mathbf{x} \neq \mathbf{0}} \frac{\lVert A\mathbf{x} \rVert}{\lVert \mathbf{x} \rVert} = \max_{\lVert \mathbf{x} \rVert = 1} \lVert A\mathbf{x} \rVert . $$
:::

::: lean def:spectral-norm
:::

::: definition def:frobenius-norm (Frobenius norm)
The **Frobenius norm** of $A$ is the length of $A$ seen as a list of $mn$ numbers,
$$ \lVert A \rVert_F = \Big( \sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij}^2 \Big)^{1/2} = \sqrt{\operatorname{tr}(A^{\mathsf T}A)} . $$
:::

::: lean def:frobenius-norm
:::

The two formulas for $\lVert A \rVert_F$ agree because the diagonal entry $j$ of $A^{\mathsf T}A$ is the squared length of column $j$ of $A$. Both norms have the three properties of a length: $\lVert A \rVert \ge 0$ with equality only for $A = 0$, $\lVert cA \rVert = |c|\,\lVert A \rVert$, and the triangle inequality $\lVert A + B \rVert \le \lVert A \rVert + \lVert B \rVert$. For the Frobenius norm this is the triangle inequality of $\mathbb{R}^{mn}$. For the spectral norm it follows from $\lVert (A + B)\mathbf{x} \rVert \le \lVert A\mathbf{x} \rVert + \lVert B\mathbf{x} \rVert$. The spectral norm also satisfies $\lVert A\mathbf{x} \rVert \le \lVert A \rVert\,\lVert \mathbf{x} \rVert$ and $\lVert AB \rVert \le \lVert A \rVert\,\lVert B \rVert$.

::: theorem thm:norm-sigma (Norms from singular values)
Let $A$ have the singular values $\sigma_1 \ge \dots \ge \sigma_p$. Then
$$ \lVert A \rVert = \sigma_1 \qquad\text{and}\qquad \lVert A \rVert_F = \sqrt{\sigma_1^2 + \sigma_2^2 + \dots + \sigma_p^2} . $$ {#eq:norm-sigma}
Both norms are unchanged when $A$ is multiplied on the left or the right by an orthogonal matrix.
:::

::: proof
By @eq:svd-length-squared, $\lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x}$. On unit vectors $\mathbf{x}$ this is the Rayleigh quotient of the symmetric matrix $A^{\mathsf T}A$, and its maximum is the largest eigenvalue $\lambda_1 = \sigma_1^2$ by @thm:rayleigh. So $\lVert A \rVert = \sigma_1$. The formula for $\lVert A \rVert_F$ is @exr:svd-norm-sigma. Multiplying by orthogonal matrices does not change the singular values, since $(QAR)^{\mathsf T}(QAR) = R^{\mathsf T}A^{\mathsf T}AR$ has the eigenvalues of $A^{\mathsf T}A$ when $Q$ and $R$ are orthogonal.
:::

::: lean thm:norm-sigma
:::

For the running example $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, the spectral norm is $\sigma_1 = 3\sqrt5 \approx 6.71$, the length of the longest semi-axis of the ellipse in @fig:circle-ellipse. The Frobenius norm is $\sqrt{9 + 16 + 25} = \sqrt{50}$, and indeed $\sigma_1^2 + \sigma_2^2 = 45 + 5 = 50$. The spectral norm is always at most the Frobenius norm, and the Frobenius norm is at most $\sqrt{p}$ times the spectral norm.

::: remark rem:frobenius-cheap
The Frobenius norm costs $mn$ multiplications and needs no decomposition. The spectral norm needs the largest singular value. In practice it is often estimated by a few steps of the power method of @sec:power-method on $A^{\mathsf T}A$, which needs only products with $A$ and $A^{\mathsf T}$.
:::

## The condition number

Chapter 2 solved the system $H\mathbf{x} = \mathbf{b}$ with the Hilbert matrix and watched the correct digits disappear as the size grew. Chapter 7 warned that a small determinant does not mean that a matrix is close to singular. The singular values explain both.

Suppose $A$ is square and invertible, $A\mathbf{x} = \mathbf{b}$, and the right side changes to $\mathbf{b} + \delta\mathbf{b}$. The solution changes by $\delta\mathbf{x} = A^{-1}\delta\mathbf{b}$. By @eq:svd-inverse the spectral norm of $A^{-1}$ is $1/\sigma_n$, so $\lVert \delta\mathbf{x} \rVert \le \lVert \delta\mathbf{b} \rVert/\sigma_n$. And $\lVert \mathbf{b} \rVert = \lVert A\mathbf{x} \rVert \le \sigma_1\lVert \mathbf{x} \rVert$. Dividing the first bound by the second,
$$ \frac{\lVert \delta\mathbf{x} \rVert}{\lVert \mathbf{x} \rVert} \le \frac{\sigma_1}{\sigma_n}\,\frac{\lVert \delta\mathbf{b} \rVert}{\lVert \mathbf{b} \rVert} . $$ {#eq:condition-bound}

::: definition def:condition-number (Condition number)
The **condition number** of an invertible matrix $A$ of order $n$ is
$$ \kappa(A) = \lVert A \rVert\,\lVert A^{-1} \rVert = \frac{\sigma_1}{\sigma_n} . $$
For a singular square matrix we put $\kappa(A) = \infty$.
:::

::: lean def:condition-number
:::

The bound @eq:condition-bound says that a relative error in $\mathbf{b}$ can grow by the factor $\kappa(A)$ in the solution, and no more. The bound is sharp: it is an equality when $\mathbf{b}$ points along $\mathbf{u}_1$ and $\delta\mathbf{b}$ along $\mathbf{u}_n$. Then $\mathbf{x}$ is along the long axis $\mathbf{v}_1$ and $\delta\mathbf{x}$ along the short axis $\mathbf{v}_n$, which $A$ shrinks the most. @fig:condition-ellipse shows the two cases: a matrix with a round image of the circle, and a matrix with a long thin one.

::: figure fig:condition-ellipse {fig=a1-condition-ellipse width=0.85}
The unit circle and its image under two matrices. Left: $\kappa = 3$, the ellipse is fat, and a small move of $\mathbf{b}$ moves $\mathbf{x}$ by a similar amount. Right: $\kappa = 40$, the ellipse is thin, and a small move of $\mathbf{b}$ across the ellipse comes from a move of $\mathbf{x}$ forty times larger, relative to the sizes of $\mathbf{x}$ and $\mathbf{b}$.
:::

Always $\kappa(A) \ge 1$. The value 1 belongs to the multiples of orthogonal matrices, whose circle image is a circle. The matrix $0.1\,I$ of Chapter 7 has $\det = 10^{-100}$ in size 100, but its singular values are all $0.1$ and $\kappa = 1$: it is as good as the identity. The condition number does not change when $A$ is multiplied by a number, because $\sigma_1$ and $\sigma_n$ change by the same factor. The determinant does change, which is why it is a poor measure of closeness to a singular matrix.

The singular values do measure that distance. The nearest singular matrix to $A$ in the spectral norm is at distance $\sigma_n$, by @thm:eckart-young with $k = n - 1$. So $1/\kappa(A) = \sigma_n/\sigma_1$ is the relative distance from $A$ to the singular matrices.

::: example ex:hilbert-condition
The Hilbert matrices $H_n$ with entries $1/(i + j - 1)$ of Chapter 2 have the condition numbers

| $n$ | 3 | 5 | 8 | 10 |
|---|---|---|---|---|
| $\kappa(H_n)$ | $5.2 \times 10^2$ | $4.8 \times 10^5$ | $1.5 \times 10^{10}$ | $1.6 \times 10^{13}$ |

A `float64` stores about 16 decimal digits, and the entries of $H_n$ and $\mathbf{b}$ are rounded when they are stored. By @eq:condition-bound, an error in the sixteenth digit can grow by $\kappa$, so we can expect about $16 - \log_{10}\kappa$ correct digits. For $n = 10$ that is about 3 digits, as @fig:hilbert-digits found. The rule of thumb is: you lose about $\log_{10}\kappa(A)$ digits.
:::

The normal equations of least squares solve with $A^{\mathsf T}A$. Its singular values are the $\sigma_i^2$, so $\kappa(A^{\mathsf T}A) = \kappa(A)^2$, as @sec:conditioning found by experiment, and the number of lost digits doubles. This is the reason, in numbers, why good programs solve least squares problems with the QR factorization of Chapter 10 or with the SVD, and why the method of @sec:decomposition never forms $A^{\mathsf T}A$.

::: check chk:svd-norms
1. Find $\lVert A \rVert$, $\lVert A \rVert_F$ and $\kappa(A)$ for $A = \operatorname{diag}(4, -1, 2)$.
2. A matrix $Q$ is orthogonal. What are $\lVert Q \rVert$ and $\kappa(Q)$?
3. A system has $\kappa(A) = 10^{6}$ and its data are correct to 10 digits. How many digits of the solution can you trust?
:::
