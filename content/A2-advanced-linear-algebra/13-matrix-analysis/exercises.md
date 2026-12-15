---
title: Exercises
---

::: exercise exr:man-norms-compute {level=1}
Let $x = (1, -2, 2)$ and $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

1. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$, and check @eq:man-norm-compare.
2. Find $\lVert A \rVert_1$, $\lVert A \rVert_2$, $\lVert A \rVert_\infty$ and $\lVert A \rVert_F$.
3. Find $\rho(A)$ and compare it with the four norms.
:::

::: exercise exr:man-gershgorin-compute {level=1}
Let $A = \begin{bmatrix} 4 & 2 & 0 \\ 0.1 & 1 & 0.1 \\ 0 & 0.2 & 0.5 \end{bmatrix}$.

1. Draw the row discs and the column discs. How many eigenvalues does each row disc hold?
2. Explain why each disc that holds one eigenvalue holds a real one.
3. Find the discs of $S^{-1} A S$ for $S = \operatorname{diag}(10, 1, 1)$. What do they say about the largest eigenvalue?
:::

::: exercise exr:man-cond-compute {level=1}
Let $A = \begin{bmatrix} 7 & 10 \\ 5 & 7 \end{bmatrix}$.

1. Find $A^{-1}$ and $\kappa_\infty(A)$.
2. Solve $Ax = b$ for $b = (1, 0.7)$ and for $b = (1.01, 0.69)$.
3. Compare the relative change of the solution in the max norm with the bound $\kappa_\infty(A) \lVert e \rVert_\infty / \lVert b \rVert_\infty$.
:::

::: exercise exr:man-interlacing-check {level=1}
Let $A = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$.

1. Find the eigenvalues of $A$, of its leading $2 \times 2$ submatrix and of its leading $1 \times 1$ submatrix.
2. Check the inequalities of @cor:man-interlacing.
3. Delete row 2 and column 2 instead. Check the inequalities again.
:::

::: exercise exr:man-irreducible-check {level=1}
Draw the graphs of these three matrices. Which are irreducible, and which are primitive? For the primitive one find the least $m$ with $A^m > 0$, and bound its Perron root by @cor:man-collatz-wielandt.
$$ \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} $$
:::

::: exercise exr:man-two-state-rate {level=1}
Let $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ with $0 < a, b \le 1$.

1. Find the eigenvalues of $P$ and the steady state $q$.
2. Show that $P^k x - q = (1 - a - b)^k (x - q)$ for every probability vector $x$.
3. For which $a$ and $b$ is $P$ primitive? What happens for $a = b = 1$?
:::

::: exercise exr:man-one-norm {level=2}
Prove that $\lVert A \rVert_1$ is the largest column sum of the $|a_{ij}|$. Then show that $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: exercise exr:man-frobenius {level=2}
Let $A$ be an $m \times n$ matrix of rank $r$.

1. Prove $\lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt{r} \, \lVert A \rVert_2$ from the singular values.
2. Prove $\lVert AB \rVert_F \le \lVert A \rVert_2 \lVert B \rVert_F$.
3. Show that $\lVert \cdot \rVert_F$ is not an operator norm for $n \ge 2$.
:::

::: exercise exr:man-normal-powers {level=2}
Let $A$ be normal.

1. Prove $\lVert A \rVert_2 = \rho(A)$, and then $\lVert A^k \rVert_2 = \rho(A)^k$ for all $k \ge 1$.
2. Find $\lVert A^k \rVert_2$ for $A = \begin{bmatrix} 0.9 & 2 \\ 0 & 0.8 \end{bmatrix}$ for $k = 1$ and $k = 2$, and explain why this $A$ does not obey part 1.
:::

::: exercise exr:man-iteration {level=2}
Let $A = D + R$, with $D$ the diagonal of $A$. The method of Jacobi solves $Ax = b$ by $x_{k+1} = D^{-1}(b - R x_k)$.

1. Show that the method has the form $x_{k+1} = B x_k + c$ of @sec:man-spectral-radius with $B = -D^{-1} R$.
2. If $A$ is strictly diagonally dominant, show that $\lVert B \rVert_\infty < 1$, so that the method converges from every start.
3. Take three steps from $x_0 = 0$ for $A = \begin{bmatrix} 4 & 1 \\ 1 & 3 \end{bmatrix}$ and $b = (5, 4)$.
:::

::: exercise exr:man-diag-dominant {level=2}
Let $A$ be Hermitian and strictly diagonally dominant, with $a_{ii} > 0$ for every $i$. Use @thm:man-gershgorin to prove that $A$ is positive definite. Is the converse true?
:::

::: exercise exr:man-row-sums {level=2}
Let $A \ge 0$ be irreducible.

1. If all row sums of $A$ equal $c$, show that the Perron root is $c$ and find the Perron vector.
2. Use part 1 for $A^{\mathsf T}$ to find $\rho(P)$ for an irreducible stochastic matrix $P$.
3. Find the Perron root of $\begin{bmatrix} 1 & 2 & 1 \\ 3 & 0 & 1 \\ 0 & 2 & 2 \end{bmatrix}$ without the characteristic polynomial.
:::

::: exercise exr:man-steady-exists {level=2}
Let $P$ be an irreducible stochastic matrix.

1. Use @thm:man-perron-frobenius to prove that $P$ has exactly one steady state, and that it is positive.
2. Find the steady state of the plain walk on a cycle of 4 states, and show that $P^k e_1$ does not converge.
:::

::: exercise exr:man-hilbert-digits {level=2 compute=true}
Use `Cond1Estimate` and `Hilbert` of `examples/A2/cond`.

1. Estimate $\kappa_1(H_n)$ for $n = 4$, $8$ and $12$.
2. Solve $H_n y = H_n (1, \dots, 1)$ with `Factor` and `Solve`, and find the largest error $|y_i - 1|$.
3. Compare the error with $\kappa_1(H_n) u$, where $u \approx 1.1 \times 10^{-16}$. How many correct digits does $y$ have?
:::

::: exercise exr:man-weyl-general {level=3}
Let $A$ and $B$ be $n \times n$ Hermitian matrices. Prove that $\lambda_{i + j - 1}(A + B) \le \lambda_i(A) + \lambda_j(B)$ when $i + j - 1 \le n$. Show that @cor:man-weyl is the case $j = 1$.
:::

::: exercise exr:man-jordan-split {level=3}
Let $A = J_n(0) + \varepsilon E$, where $E$ has the entry $1$ at $(n, 1)$ and $0$ elsewhere, as in @prop:jor-perturbation.

1. Find a $V$ with $A = V \Lambda V^{-1}$, and show that $\kappa_2(V)$ grows like $|\varepsilon|^{-(n-1)/n}$ as $\varepsilon \to 0$.
2. Apply @prop:man-bauer-fike to $A$ and the change $-\varepsilon E$, which gives $J_n(0)$. Compare the bound with the true change of the eigenvalues.
:::

::: exercise exr:man-periodic {level=3}
Let $A \ge 0$ be irreducible with Perron root $r$, and let $\lambda = r e^{i\theta}$ be an eigenvalue. Prove that $e^{i\theta} \mu$ is an eigenvalue whenever $\mu$ is, with the same multiplicity. Conclude that the eigenvalues of size $r$ are $r$ times the roots of unity of some order $h$.
:::

::: exercise exr:man-huang {level=4 source=huang2019}
In 2019 H. Huang proved the sensitivity conjecture of computer science with interlacing. Let $A_1 = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $A_n = \begin{bmatrix} A_{n-1} & I \\ I & -A_{n-1} \end{bmatrix}$.

1. Show that $A_n^2 = nI$, and that $A_n$ has the eigenvalues $\sqrt{n}$ and $-\sqrt{n}$, each $2^{n-1}$ times.
2. Show that the nonzero entries of $A_n$, which are $\pm 1$, sit on the edges of the cube graph on $\{0, 1\}^n$.
3. Use @cor:man-interlacing to show that each principal submatrix of order $2^{n-1} + 1$ has $\lambda_1 \ge \sqrt{n}$.
4. Conclude that every set of $2^{n-1} + 1$ vertices of the cube contains a vertex with at least $\sqrt{n}$ neighbours in the set.
:::

::: exercise exr:man-hoffman-wielandt {level=4 source=hoffman1953}
A. Hoffman and H. Wielandt proved that for normal $A$ and $B$ with the eigenvalues $\lambda_i$ and $\mu_i$ there is an order of the $\mu_i$ with
$$ \sum_i |\lambda_i - \mu_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2 . $$
Read their proof, which uses doubly stochastic matrices. Then show that for Hermitian $A$ and $B$ the order of both lists from the largest to the smallest is a good choice, and compare the result with @cor:man-weyl.
:::

## Talk about it

- Explain to a friend why a small residual does not mean a small error, with @fig:man-error-bound and the numbers of @exr:man-cond-compute.
- @thm:man-gelfand says that $\rho(A) < 1$ makes $A^k \to 0$, but @fig:man-gelfand shows growth first. Discuss what each fact tells an engineer who runs an iteration for 20 steps.
- The Perron vector of the link matrix of the web ranks pages in a search engine. Discuss why the engine adds a small positive matrix to the link matrix before it computes the vector.
- Small project: draw the Gershgorin discs of a $3 \times 3$ matrix on paper, then move one entry step by step with `examples/A2/gershgorin` and watch two discs merge into one group.
