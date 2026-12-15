---
title: Solutions
---

## Check yourself

::: answer chk:man-norms
1. $\lVert x \rVert_1 = 7$, $\lVert x \rVert_2 = 5$ and $\lVert x \rVert_\infty = 4$.
2. The column sums are $4$ and $6$, so $\lVert A \rVert_1 = 6$. The row sums are $3$ and $7$, so $\lVert A \rVert_\infty = 7$. And $\lVert A \rVert_F = \sqrt{1 + 4 + 9 + 16} = \sqrt{30}$.
3. $\lVert A \rVert = \lVert A^2 \rVert \le \lVert A \rVert^2$, and $\lVert A \rVert > 0$, so $\lVert A \rVert \ge 1$.
:::

::: answer chk:man-spectral-radius
1. The first is triangular with the eigenvalue $1$ twice, so $\rho = 1$. The second has the eigenvalues $\pm 2$, so $\rho = 2$.
2. Yes. The only eigenvalue is $0.5$, so $\rho(A) = 0.5 < 1$ and $A^k \to 0$ by @thm:man-gelfand, although $\lVert A \rVert_\infty = 100.5$.
3. $\rho(A) = 0.5$, so the sum is $(I - A)^{-1} = \frac{1}{0.75} \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix} = \begin{bmatrix} 4/3 & 2/3 \\ 2/3 & 4/3 \end{bmatrix}$.
:::

::: answer chk:man-perturbation
1. $\det A = 0.01$ and $A^{-1} = \begin{bmatrix} 101 & -100 \\ -100 & 100 \end{bmatrix}$. So $\lVert A \rVert_\infty = 2.01$, $\lVert A^{-1} \rVert_\infty = 201$ and $\kappa_\infty(A) = 404.01$.
2. By @eq:man-residual-bound the relative error is at most $10^8 \cdot 10^{-15} = 10^{-7}$, so about seven digits are correct.
3. $r = b - y = (0, 1)$ and $\lVert y \rVert_2 = 1$, so $E = r y^{\mathsf T} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, with $\lVert E \rVert_2 = 1$.
:::

::: answer chk:man-gershgorin
1. The discs have the centres $4$, $0$ and $-4$ and the radii $1$, $2$ and $1$. They meet the real axis in $[3, 5]$, $[-2, 2]$ and $[-5, -3]$, and they are disjoint. So each holds one eigenvalue, and it is real, since the matrix is symmetric.
2. Yes. It is strictly diagonally dominant: $3 > 2$, $4 > 3$ and $2 > 1$.
3. By @prop:man-bauer-fike with $\kappa_2(V) = 1$, each eigenvalue lies within $0.1$ of $1$, $2$ or $3$. The three discs are disjoint, and the argument of @thm:man-gershgorin for $A + tE$ puts one eigenvalue in each.
:::

::: answer chk:man-min-max
1. By @cor:man-interlacing, $5 \ge \mu_1 \ge 2 \ge \mu_2 \ge -1$.
2. $E$ is symmetric, so $\lVert E \rVert_2 = \rho(E) \le \lVert E \rVert_\infty \le 10 \cdot 0.01 = 0.1$. By @cor:man-weyl each eigenvalue moves by at most $0.1$.
3. $a_{ii} = R_A(e_i) \le \lambda_1(A)$ by @thm:man-courant-fischer with $k = 1$.
:::

::: answer chk:man-perron-frobenius
1. The first is irreducible but not primitive. The second is not irreducible: $a_{21} = 0$, so the graph has no path from 1 to 2. The third is primitive, since its square $\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ is positive.
2. The graph has the cycle $1 \to 3 \to 2 \to 1$, so the matrix is irreducible. The row sums are $3$, $4$ and $3$, so $3 \le r \le 4$ by @cor:man-collatz-wielandt.
3. The eigenvalues are $0$ and $3$, so $r = 3$. From $x_1 + x_2 = 3x_1$ we get $x_2 = 2x_1$, and the Perron vector is $(1, 2)/3$.
:::

::: answer chk:man-markov
1. The eigenvalues are $1$ and $0.7$, and as in @exr:man-two-state-rate, $P^k x - q = 0.7^k (x - q)$. We need $0.7^k \le 10^{-6}$, so $k \ge 6 / \log_{10}(1/0.7) \approx 38.7$, and $39$ steps are enough.
2. $\gamma = (1 + \cos(\pi/2))/2 = 1/2$. The eigenvalues are $1$, $1/2$, $0$ and $1/2$.
3. Its matrix has the eigenvalue $\cos \pi = -1$. From state 1 the walk is at an odd state after an even number of steps and at an even state after an odd number, so $P^k e_1$ alternates between two vectors.
:::

## Exercises

::: solution exr:man-norms-compute
1. $\lVert x \rVert_1 = 5$, $\lVert x \rVert_2 = 3$ and $\lVert x \rVert_\infty = 2$, and $2 \le 3 \le 5 \le 3 \cdot 2$.
2. The column sums and the row sums are all $3$, so $\lVert A \rVert_1 = \lVert A \rVert_\infty = 3$. $A$ is symmetric with the eigenvalues $3$ and $1$, so $\lVert A \rVert_2 = 3$. And $\lVert A \rVert_F = \sqrt{4 + 1 + 1 + 4} = \sqrt{10} \approx 3.16$.
3. $\rho(A) = 3$. It equals the three operator norms, as @prop:man-rho-norm allows, and it is less than $\lVert A \rVert_F$.
:::

::: solution exr:man-gershgorin-compute
1. The row discs have the centres $4$, $1$ and $0.5$ and the radii $2$, $0.2$ and $0.2$. They are disjoint, so each holds one eigenvalue. The column discs have the radii $0.1$, $2.2$ and $0.1$. The second holds the third, so the column discs give one eigenvalue in the disc of centre $4$ and radius $0.1$, and two in the union of the others.
2. The matrix is real, so its non-real eigenvalues come in pairs $\lambda$ and $\overline{\lambda}$. A disc with a real centre is symmetric about the real axis. If it held a non-real $\lambda$, it would hold $\overline{\lambda}$ too, which is two eigenvalues.
3. The entry $(i, j)$ of $S^{-1} A S$ is $a_{ij} s_j / s_i$. The radii become $2/10 = 0.2$, $0.1 \cdot 10 + 0.1 = 1.1$ and $0.2$. The first disc, of centre $4$ and radius $0.2$, meets no other, since the second ends at $2.1$. So the largest eigenvalue lies in $[3.8, 4.2]$. It is $4.065$.
:::

::: solution exr:man-cond-compute
1. $\det A = -1$ and $A^{-1} = \begin{bmatrix} -7 & 10 \\ 5 & -7 \end{bmatrix}$. Both have the largest row sum $17$, so $\kappa_\infty(A) = 289$.
2. $x = (0, 0.1)$ and $x' = (-0.17, 0.22)$.
3. The change of $x$ is $(-0.17, 0.12)$, of max norm $0.17$, and the relative change is $0.17 / 0.1 = 1.7$. The relative change of $b$ is $0.01$. The ratio $170$ is below $\kappa_\infty(A) = 289$, and the bound $2.89$ holds.
:::

::: solution exr:man-interlacing-check
1. $A$ has the eigenvalues $2 + \sqrt{2} \approx 3.414$, $2$ and $2 - \sqrt{2} \approx 0.586$. The leading $2 \times 2$ submatrix has $3$ and $1$, and the leading $1 \times 1$ submatrix has $2$.
2. $3.414 \ge 3 \ge 2 \ge 1 \ge 0.586$, and $3 \ge 2 \ge 1$.
3. The submatrix is $2I$, with the eigenvalues $2$ and $2$, and $3.414 \ge 2 \ge 2 \ge 2 \ge 0.586$.
:::

::: solution exr:man-irreducible-check
The first matrix has the edges $2 \to 1$, $3 \to 2$ and $1 \to 3$, a cycle through all vertices, so it is irreducible. Its powers are permutation matrices, so it is not primitive. The second has the extra edge $2 \to 3$, so it has cycles of the lengths 3 and 2. It is primitive, and the least $m$ is $5$. Its row sums are $1$, $1$ and $2$, so $1 \le r \le 2$; in fact $r \approx 1.325$ is the real root of $x^3 = x + 1$. The third is upper triangular, so its graph has no edge from a smaller to a larger index, and it is not irreducible.
:::

::: solution exr:man-two-state-rate
1. The trace is $2 - a - b$, so the eigenvalues are $1$ and $1 - a - b$. The steady state is $q = (b, a)/(a + b)$.
2. The entries of $x - q$ add up to $0$, so $x - q = c(1, -1)$. Also $P(1, -1) = (1 - a - b)(1, -1)$. So $P^k x - q = P^k (x - q) = (1 - a - b)^k (x - q)$.
3. $P$ is primitive unless $a = b = 1$. If $a, b < 1$ then $P > 0$; if one of them is $1$ then $P^2 > 0$. For $a = b = 1$, $P$ is the cyclic shift with the eigenvalue $-1$, and $P^k x$ alternates unless $x = q$.
:::

::: solution exr:man-one-norm
For every $x$, $\lVert Ax \rVert_1 = \sum_i |\sum_j a_{ij} x_j| \le \sum_j |x_j| \sum_i |a_{ij}|$, which is at most the largest column sum times $\lVert x \rVert_1$. If column $j$ has the largest sum, then $x = e_j$ reaches the bound. The column sums of the $|a_{ji}|$, the entries of $A^*$, are the row sums of the $|a_{ij}|$, so $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: solution exr:man-frobenius
1. $\lVert A \rVert_F^2 = \operatorname{tr}(A^* A)$ is the sum of the eigenvalues $\sigma_i^2$ of $A^* A$, with $r$ of them nonzero. So $\sigma_1^2 \le \lVert A \rVert_F^2 \le r \sigma_1^2$, and $\lVert A \rVert_2 = \sigma_1$.
2. Let $b_j$ be the columns of $B$. Then $\lVert AB \rVert_F^2 = \sum_j \lVert A b_j \rVert_2^2 \le \lVert A \rVert_2^2 \sum_j \lVert b_j \rVert_2^2 = \lVert A \rVert_2^2 \lVert B \rVert_F^2$.
3. Every operator norm has $\lVert I \rVert = 1$, but $\lVert I \rVert_F = \sqrt{n}$.
:::

::: solution exr:man-normal-powers
1. By @thm:spec-complex, $A = U \Lambda U^*$ with $U$ unitary. Then $\lVert A \rVert_2 = \lVert \Lambda \rVert_2 = \max |\lambda_i| = \rho(A)$. The power $A^k = U \Lambda^k U^*$ is normal too, so $\lVert A^k \rVert_2 = \rho(A^k) = \rho(A)^k$.
2. $\lVert A \rVert_2 \approx 2.31$ and $A^2 = \begin{bmatrix} 0.81 & 3.4 \\ 0 & 0.64 \end{bmatrix}$ has $\lVert A^2 \rVert_2 \approx 3.55$, while $\rho(A) = 0.9$. The matrix is not normal: the entry $(1, 1)$ of $A A^*$ is $4.81$, and that of $A^* A$ is $0.81$.
:::

::: solution exr:man-iteration
1. $D x_{k+1} = b - R x_k$ gives $x_{k+1} = -D^{-1} R x_k + D^{-1} b$, so $B = -D^{-1} R$ and $c = D^{-1} b$. A fixed point has $Dx + Rx = b$, which is $Ax = b$.
2. Row $i$ of $B$ has the entries $-a_{ij}/a_{ii}$ for $j \ne i$ and $0$ on the diagonal, so its sum of sizes is $R_i / |a_{ii}| < 1$. So $\rho(B) \le \lVert B \rVert_\infty < 1$ by @prop:man-rho-norm.
3. The solution is $(1, 1)$, and $\lVert B \rVert_\infty = 1/3$. The steps give $x_1 = (1.25, 1.333)$, $x_2 = (0.917, 0.917)$ and $x_3 = (1.021, 1.028)$.
:::

::: solution exr:man-diag-dominant
The eigenvalues are real by @thm:cip-self-adjoint-real. By @thm:man-gershgorin each lies in a disc $|z - a_{ii}| \le R_i$ with $R_i < a_{ii}$, so each is positive, and $A$ is positive definite. The converse is false: $\begin{bmatrix} 2 & 2 \\ 2 & 3 \end{bmatrix}$ has the eigenvalues $(5 \pm \sqrt{17})/2 > 0$, but its first row is not dominant.
:::

::: solution exr:man-row-sums
1. $A \mathbf{1} = c \mathbf{1}$ with $\mathbf{1} > 0$, so by part 3 of @thm:man-perron-frobenius, $\mathbf{1}$ is a multiple of the Perron vector and $c = r$. The Perron vector is $\mathbf{1}/n$.
2. The row sums of $P^{\mathsf T}$ are the column sums of $P$, all $1$, and $P^{\mathsf T}$ is irreducible. So $\rho(P) = \rho(P^{\mathsf T}) = 1$.
3. The graph has the edges $2 \to 1$, $1 \to 2$, $3 \to 2$ and $2 \to 3$, so the matrix is irreducible. All row sums are $4$, so $r = 4$.
:::

::: solution exr:man-steady-exists
1. By @exr:man-row-sums, $\rho(P) = 1$, and @thm:man-perron-frobenius gives an eigenvector $x > 0$ for $1$. Scale it to the sum $1$ to get a steady state $q > 0$. Every steady state is an eigenvector $y \ge 0$ for $1$, so it is a multiple of $x$ by part 3, and the sum $1$ fixes the multiple.
2. $q = (1, 1, 1, 1)/4$. Then $P e_1 = (e_2 + e_4)/2$ and $P^2 e_1 = (e_1 + e_3)/2$, and from there the two vectors alternate.
:::

::: solution exr:man-hilbert-digits
On a test machine the estimates were $2.84 \times 10^4$, $3.39 \times 10^{10}$ and $3.9 \times 10^{16}$. The largest errors were $5 \times 10^{-13}$, $7 \times 10^{-7}$ and $2.5 \times 10^{-2}$, against $\kappa_1 u \approx 3 \times 10^{-12}$, $4 \times 10^{-6}$ and $4$. So $y$ has about 12, 6 and 1 correct digits. For $n = 12$ the bound promises nothing, and the result is still a little better than the bound, as in @fig:man-error-bound. The last digits can differ on another machine.
:::

::: hint exr:man-weyl-general
Take the span of the eigenvectors of $A$ for $\lambda_i, \dots, \lambda_n$, the span of those of $B$ for $\lambda_j, \dots, \lambda_n$, and the span of those of $A + B$ for $\lambda_1, \dots, \lambda_{i+j-1}$. Count dimensions to find a vector $x \ne 0$ in all three, and compare the Rayleigh quotients at $x$.
:::

::: hint exr:man-jordan-split
The vector $(1, \lambda, \dots, \lambda^{n-1})$ is an eigenvector for each $n$-th root $\lambda$ of $\varepsilon$. So $V = DF$ with $D = \operatorname{diag}(1, \delta, \dots, \delta^{n-1})$, $\delta = |\varepsilon|^{1/n}$, and $F$ with orthogonal columns of equal length. In part 2 the bound is $\kappa_2(V) |\varepsilon|$.
:::

::: hint exr:man-periodic
Let $Aw = \lambda w$. Step 5 of the proof of @thm:man-perron-frobenius gives $|w| = x > 0$ after scaling, so $w = Dx$ with $D$ diagonal and $|d_{ii}| = 1$. Let $C = e^{-i\theta} D^{-1} A D$. Then $Cx = rx$ and $|c_{ij}| = a_{ij}$; show that $C = A$. The numbers $e^{i\theta}$ then form a finite group under multiplication.
:::
