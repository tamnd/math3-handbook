---
title: Toeplitz systems
---

Filtering is a matrix product, $y = Tx$, where the entry of $T$ in the row $j$ and the column $k$ is $h[j - k]$. If we know $y$ and look for $x$, we must solve a system. Such systems appear when we undo a filter and when we predict a signal from its past (Chapter 4). Elimination costs of the order of $N^3$ operations for $N$ unknowns. The matrix has only $2N - 1$ different entries, and we can do better.

::: definition def:fftp-toeplitz (Toeplitz and circulant matrices)
The rows and columns of an $N \times N$ matrix are numbered from $0$ to $N - 1$. A **Toeplitz matrix** has entries $T_{jk} = t[j - k]$ that depend only on $j - k$. A **circulant matrix** has entries $C_{jk} = c[(j - k) \bmod N]$ for a signal $c$ of length $N$, which is its first column.
:::

::: lean def:fftp-toeplitz
:::

A Toeplitz matrix is constant along each diagonal. In a circulant matrix each column is the column before it, moved down by one place around the circle. For $N = 3$:
$$ T = \begin{pmatrix} t[0] & t[-1] & t[-2] \\ t[1] & t[0] & t[-1] \\ t[2] & t[1] & t[0] \end{pmatrix} , \qquad C = \begin{pmatrix} c[0] & c[2] & c[1] \\ c[1] & c[0] & c[2] \\ c[2] & c[1] & c[0] \end{pmatrix} . $$

::: proposition prop:fftp-toeplitz-product (Products with Toeplitz matrices) {lean="none: this library has only part (a) on circulant matrices, not the product with a Toeplitz matrix"}
(a) A circulant matrix with the first column $c$ satisfies $Cx = c \circledast x$. For each $k$ the vector with the entries $e^{2\pi i jk/N}$, $0 \le j < N$, is an eigenvector of $C$, and the eigenvalue is the entry $k$ of the transform of $c$.

(b) Let $T$ be a Toeplitz matrix with the entries $t[j - k]$, and let $L \ge 2N - 1$. Put $c[n] = t[n]$ and $c[L - n] = t[-n]$ in the places $0 \le n < N$ and $1 \le n < N$, and $0$ in the others. Then $T$ is the upper left $N \times N$ block of the circulant matrix of $c$, and $Tx$ consists of the first $N$ entries of $c \circledast (x, 0)$.
:::

The proof is @exr:fftp-toeplitz-product, and (a) is also a case of @prop:fagr-circulant. So the product $Cx$ costs two transforms if the eigenvalues are stored, and so does the solution of $Cz = r$: divide by the eigenvalues instead of multiplying. For $Tx$ we take a power of 2 with $L \ge 2N - 1$. One product costs of the order of $N \log N$ operations, and we never store the matrix.

## A circulant preconditioner

Let $T$ be symmetric and [[positive-definite|positive definite]]. The conjugate gradient method needs one product with $T$ in each step. How many steps does it need? By @cor:cgm-kappa-bound a small [[condition-number|condition number]] is enough. For Toeplitz matrices we can read the eigenvalues from a function.

Let $t$ be a real signal with $t[-k] = t[k]$ and $\sum_k \lvert t[k] \rvert < \infty$, that is, an even element of the [[wiener-algebra|Wiener algebra]] of N7. Its transform $\hat t(\omega) = \sum_k t[k]\, e^{-ik\omega}$ is real and continuous. Let $m$ and $M$ be its minimum and maximum, and let $T_N$ be the $N \times N$ Toeplitz matrix with the entries $t[j - k]$. For a vector $x \in \mathbb{C}^N$, taken as a cut signal,
$$ x^* T_N\, x = \sum_{j,k} \overline{x[j]}\, t[j - k]\, x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat t(\omega)\, \lvert \hat x(\omega) \rvert^2 \, d\omega . $$ {#eq:fftp-toeplitz-form}
To see this, insert the series of $\hat t$, which converges uniformly, and use that $\frac{1}{2\pi} \int e^{-i\ell\omega} \, d\omega$ is 1 for $\ell = 0$ and 0 for other integers. For $\hat t = 1$ the formula says that the mean of $\lvert \hat x \rvert^2$ is $\lVert x \rVert^2$. So the integral lies between $m \lVert x \rVert^2$ and $M \lVert x \rVert^2$. So all eigenvalues of $T_N$ lie in $[m, M]$ by @thm:man-courant-fischer. If $\hat t > 0$, then every $T_N$ is positive definite with a condition number of at most $\frac Mm$.

This can be large. In 1986 Strang proposed as a [[preconditioner]] the circulant matrix that has the same middle diagonals as $T_N$. It has the first column
$$ c_N[n] = \begin{cases} t[n] & \text{if } 0 \le n \le \frac N2 , \\ t[N - n] & \text{if } \frac N2 < n < N . \end{cases} $$ {#eq:fftp-strang}
A **circulant preconditioner** is a circulant matrix $C$ near $T$ that is used in @alg:pcd-pcg. Each step then costs two transforms of the length $L \ge 2N - 1$ for $T$, two of the length $N$ for $C$, and some sums. The next theorem says how near Strang's matrix is.

::: theorem thm:fftp-circulant-preconditioner (Strang's preconditioner) {lean="none: Mathlib has no clustering of the eigenvalues of a product of a Toeplitz matrix and the inverse of a circulant one, nor the Wielandt or Weyl bounds in this form"}
Let $t$ be real with $t[-k] = t[k]$, $\sum_k \lvert t[k] \rvert < \infty$ and $\hat t(\omega) > 0$ for all $\omega$. Let $m$ and $M$ be the minimum and the maximum of $\hat t$. Let $0 < \varepsilon \le \frac12$, and choose $K$ so large that
$$ \sum_{\lvert k \rvert > K} \lvert t[k] \rvert \le \varepsilon m . $$ {#eq:fftp-tail}
Then for every $N > 2K$:

(a) The circulant matrix $C_N$ with the first column @eq:fftp-strang is symmetric and positive definite, with eigenvalues in $[\frac m2, 2M]$.

(b) All eigenvalues of $C_N^{-1} T_N$ lie in $[\frac{m}{2M}, \frac{2M}{m}]$, and at most $2K$ of them lie outside of $[1 - \varepsilon, 1 + \varepsilon]$.

The number $K$ depends on $t$ and $\varepsilon$ but not on $N$.
:::

::: proof
Such a $K$ exists because $m > 0$ and the series converges.

(a) By definition $c_N[N - n] = c_N[n]$ for $1 \le n < N$, so $C_N$ is symmetric. By @prop:fftp-toeplitz-product its eigenvalues are $\lambda_j = \sum_n c_N[n]\, e^{-2\pi i jn/N}$. Replace $n > \frac N2$ by $n - N$. Then $\lambda_j$ becomes the sum of $t[k]\, e^{-2\pi i jk/N}$ over the integers $k$ with $-\frac N2 < k \le \frac N2$. The terms that are missing from $\hat t(\frac{2\pi j}{N})$ have $\lvert k \rvert \ge \frac N2 > K$. So $\lvert \lambda_j - \hat t(\frac{2\pi j}{N}) \rvert \le \varepsilon m \le \frac m2$, and $\frac m2 \le \lambda_j \le M + \frac m2 \le 2M$.

(b) Let $d = \lvert j - k \rvert$. The entries of $T_N$ and $C_N$ agree if $d \le \frac N2$. For $d > \frac N2$ the difference $T_N - C_N$ has the entry $t[d] - t[N - d]$. Since $N > 2K$, we have $N - K > \frac N2$. Split $T_N - C_N = E + F$, where $F$ has the entries with $d \ge N - K$ and $E$ has those with $\frac N2 < d < N - K$.

*$F$ has a small rank.* An entry with $d \ge N - K$ lies in one of the first $K$ rows or in one of the last $K$ rows. So the rank of $F$ is at most $2K$.

*$E$ is small.* In a row $j$ the entries with $d > \frac N2$ are all to the left of the diagonal or all to the right, because $j > \frac N2$ and $N - 1 - j > \frac N2$ cannot both hold. So the sizes of the entries of $E$ in one row add up to at most
$$ \sum_{N/2 < d < N - K} \big( \lvert t[d] \rvert + \lvert t[N - d] \rvert \big) \le \sum_{k > K} \lvert t[k] \rvert \le \frac{\varepsilon m}{2} , $$
since the numbers $d$ and $N - d$ are different integers greater than $K$. An eigenvalue of a symmetric matrix is at most the largest row sum of sizes: look at the row where the eigenvector has its largest entry. So $\lVert E \rVert_2 \le \frac{\varepsilon m}{2}$.

*Counting.* Let $R = C_N^{-1/2}$, the positive root of the inverse, with $\lVert R \rVert_2 \le (\frac m2)^{-1/2}$. The matrix $C_N^{-1} T_N = R (R T_N R) R^{-1}$ has the eigenvalues of the symmetric matrix $S = R T_N R = I + E' + F'$, where $E' = RER$ and $F' = RFR$. Then $\lVert E' \rVert_2 \le \frac2m \cdot \frac{\varepsilon m}{2} = \varepsilon$, and $F'$ has at most the rank $2K$.

Let $V$ be the span of the eigenvectors of $S$ whose eigenvalues satisfy $\lvert \lambda - 1 \rvert > \varepsilon$. For $v \in V$ with $v \ne 0$ we have $\lVert (S - I) v \rVert > \varepsilon \lVert v \rVert$. For $v$ with $F'v = 0$ we have $\lVert (S - I) v \rVert = \lVert E'v \rVert \le \varepsilon \lVert v \rVert$. So $V$ meets the kernel of $F'$ only in $0$, and $\dim V \le \operatorname{rank} F' \le 2K$.

Finally, the eigenvalues of $S$ are values of $\frac{x^* T_N x}{x^* C_N x}$. The numerator lies in $[m, M]$ and the denominator in $[\frac m2, 2M]$ for $\lVert x \rVert = 1$.
:::

Now the argument of @prop:cgm-cluster bounds the steps. Let $\lambda'_1, \dots, \lambda'_r$ with $r \le 2K$ be the eigenvalues outside of $[1 - \varepsilon, 1 + \varepsilon]$, and take the polynomial
$$ q(\lambda) = (1 - \lambda)^s \prod_{i=1}^{r} \Big( 1 - \frac{\lambda}{\lambda'_i} \Big) , \qquad q(0) = 1 . $$
It is $0$ at the outer eigenvalues. At the others $\lvert 1 - \lambda \rvert \le \varepsilon$ and $\lvert 1 - \lambda/\lambda'_i \rvert \le \frac{4M}{m}$ by (b). So by @eq:cgm-minmax and @prop:pcd-pcg the error after $2K + s$ steps is at most
$$ \Big( \frac{4M}{m} \Big)^{2K} \varepsilon^s $$ {#eq:fftp-steps}
times the first error, in the norm $\lVert e \rVert_{T_N}$. For a fixed accuracy the count of steps does not depend on $N$. The whole solution then costs of the order of $N \log N$ operations.

::: example ex:fftp-toeplitz-system (The entries $0.9^{\lvert j-k \rvert}$)
Let $t[k] = \rho^{\lvert k \rvert}$ with $\rho = 0.9$. Two geometric series give $\hat t(\omega) = \frac{1 - \rho^2}{1 - 2\rho \cos \omega + \rho^2}$, with the minimum $m = \frac{1 - \rho}{1 + \rho} = \frac{1}{19}$ and the maximum $M = 19$. So the condition number is below $361$ for every $N$. For $N = 1024$ it is $360.7$.

With Strang's matrix and $\varepsilon = 0.01$ exactly 2 eigenvalues are outside of $[0.99, 1.01]$, for $N = 256$ and for $N = 1024$. They are close to $\frac{10}{19} = 0.5263$ and to $10$. The proof is generous here: @eq:fftp-tail needs $K = 100$, and so the theorem allows 200.

We solve $T_N x = b$ with $b = (1, \dots, 1)$ until the residual is $10^{-10}$ of $b$. The solution is $\frac{10}{19}$ at both ends and $\frac{1}{19}$ between them.

| $N$ | 64 | 256 | 1024 |
| --- | --- | --- | --- |
| steps without a preconditioner | 40 | 92 | 144 |
| steps with Strang's matrix | 3 | 3 | 2 |

The first row can change a little with the rounding of your machine. For a right side of random numbers and $N = 1024$ the counts are about $201$ and $3$. @fig:fftp-eigenvalues shows the eigenvalues before and after.
:::

::: figure fig:fftp-eigenvalues {fig=c6-fftp-eigenvalues width=1}
Eigenvalues for $t[k] = 0.9^{\lvert k \rvert}$, each one a mark on a logarithmic axis. For each $N$ the upper row (hollow circles) belongs to $T_N$ and the lower row (filled dots) to $C_N^{-1} T_N$. Two filled dots stand apart from 1 (dotted line), at $0.526$ and at $10$, and their places do not change with $N$.
:::

The theorem needs $\hat t > 0$ on the whole circle. If $\hat t$ has a zero, the condition numbers of $T_N$ grow with $N$, and $C_N$ can be singular. The decay of $t$ matters too: @eq:fftp-strang drops the corners of $T_N$, and they must be small.

::: remark rem:fftp-other-preconditioners (Another choice)
T. F. Chan proposed the circulant matrix that is nearest to $T_N$ in the Frobenius norm [@chan1988]. It has the first column $\frac{(N - n)\, t[n] + n\, t[n - N]}{N}$, and it is positive definite whenever $T_N$ is.
:::

::: check chk:fftp-toeplitz
1. Is every circulant matrix a Toeplitz matrix? Is the product of two circulant matrices circulant?
2. Let $t[0] = 2$, $t[\pm 1] = -1$ and all other $t[k] = 0$. Find $\hat t$. Which hypothesis of @thm:fftp-circulant-preconditioner fails, and what is $C_N \cdot (1, \dots, 1)$ for $N \ge 3$?
3. Let $t$ be as in the theorem, with $t[k] = 0$ for $\lvert k \rvert > K$. How many eigenvalues of $C_N^{-1} T_N$ can differ from 1, for $N > 2K$?
:::
