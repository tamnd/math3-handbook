---
title: Exercises
---

::: exercise exr:itm-jacobi-gs-steps {level=1}
Let $A = \begin{pmatrix} 4 & -1 & 0 \\ -1 & 4 & -1 \\ 0 & -1 & 4 \end{pmatrix}$ and $b = (2, 4, 10)^{\mathsf T}$.

1. Check that $x^{*} = (1, 2, 3)^{\mathsf T}$.
2. Do two Jacobi steps and two Gauss-Seidel steps from $x_0 = 0$, and give the error $\lVert x^{*} - x_2 \rVert_\infty$ of each.
3. Find $\rho(G_J)$ and $\rho(G_{GS})$.
:::

::: exercise exr:itm-laplacian-n3 {level=1}
Let $m = 3$, so $h = \frac{1}{4}$.

1. Write $A_1$ and compute its eigenvalues from @prop:itm-laplacian-eigen, to three digits.
2. Check directly that $(\sin\frac{\pi}{4}, \sin\frac{\pi}{2}, \sin\frac{3\pi}{4})^{\mathsf T}$ is an eigenvector.
3. Compute $\kappa_2(A_1)$ and compare it with $\cot^{2}(\pi/8)$ and with the estimate $4/(\pi^{2} h^{2})$.
:::

::: exercise exr:itm-cg-step {level=1}
Let $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ and $b = (1, 1)^{\mathsf T}$.

1. Do two steps of conjugate gradients from $x_0 = 0$ by hand, with fractions. Write $\alpha_0$, $x_1$, $r_1$, $\beta_0$, $p_1$, $\alpha_1$ and $x_2$.
2. Check that $x_2$ solves the system, as @cor:itm-cg-distinct promises.
3. Check that $r_1^{\mathsf T} r_0 = 0$ and $p_1^{\mathsf T} A p_0 = 0$.
:::

::: exercise exr:itm-jacobi-spd-diverges {level=2}
Let $A$ be the $3 \times 3$ matrix with 1 on the diagonal and the number $a$ in every other entry.

1. Find the eigenvalues of $A$, and show that $A$ is positive definite exactly when $-\frac{1}{2} < a < 1$.
2. Find the eigenvalues of $G_J$. Show that Jacobi diverges for some start when $\frac{1}{2} \le a < 1$, although $A$ is positive definite.
3. What does @prop:itm-gauss-seidel-spd say for these matrices?
:::

::: exercise exr:itm-gs-1d {level=2}
Let $A = \operatorname{tridiag}(-1, 2, -1)$ of order 3.

1. Compute $G_{GS} = (D - L)^{-1} U$ explicitly.
2. Find its eigenvalues, and compare them with the squares of the eigenvalues $\cos(k\pi/4)$ of $G_J$.
3. Why does the zero eigenvalue of $G_J$ give no eigenvalue of $G_{GS}$ in the relation of @prop:itm-model-rates, and where do the two zero eigenvalues of $G_{GS}$ come from?
:::

::: exercise exr:itm-sor-two {level=2}
Let $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ and $\omega = 2$.

1. Show that $G_2 = \begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}$.
2. Find its eigenvalues and show that $G_2^{3} = I$.
3. Describe what SOR with $\omega = 2$ does on this system from a start $x_0 \ne x^{*}$, and relate it to @prop:itm-kahan-bound.
:::

::: exercise exr:itm-descent-identity {level=2}
Let $A$ be symmetric positive definite.

1. Show that steepest descent reaches $x^{*}$ in one step if and only if the start error $e_0$ is an eigenvector of $A$.
2. Show that for $A = cI$ with $c > 0$ every start reaches $x^{*}$ in one step, and that for every other $A$ some start does not.
3. Find a start for $A = \operatorname{diag}(1, 4)$ and $b = 0$ for which steepest descent never ends.
:::

::: exercise exr:itm-jacobi-digits {level=2}
Consider the model problem with $h = \frac{1}{100}$, so $n = 99^{2} = 9{,}801$.

1. Use @eq:itm-steps and @prop:itm-model-rates to estimate the steps of Jacobi, Gauss-Seidel and optimal SOR for six digits.
2. Estimate the steps of conjugate gradients from @eq:itm-cg-steps with $\varepsilon = 10^{-6}$.
3. With the costs $6n$, $6n$, $8n$ and $16n$ flops per step, compare the total work of the four methods.
:::

::: exercise exr:itm-cg-monotone {level=2}
1. Use @thm:nla-cg-optimal to show that conjugate gradients never increase the A-norm of the error.
2. Let $A = \operatorname{diag}(1, 100)$ and $b = (1, 0.1)^{\mathsf T}$. Do one step of conjugate gradients from $x_0 = 0$. Compute $\lVert r_1 \rVert_2 / \lVert r_0 \rVert_2$ and $\lVert e_1 \rVert_A / \lVert e_0 \rVert_A$.
3. What does part 2 mean for a stopping test on the residual?
:::

::: exercise exr:itm-gs-dominant {level=3}
Let $A$ be strictly diagonally dominant by rows, and $\gamma = \lVert G_J \rVert_\infty < 1$.

1. Let $y = G_{GS} x$ with $\lVert x \rVert_\infty = 1$. Write the equation for $y_i$ in the form of @eq:itm-gauss-seidel with $b = 0$.
2. Show by induction on $i$ that $\lvert y_i \rvert \le \gamma$.
3. Conclude that $\lVert G_{GS} \rVert_\infty \le \lVert G_J \rVert_\infty$ and that Gauss-Seidel converges.
:::

::: exercise exr:itm-sor-2x2 {level=3}
Let $A = \begin{pmatrix} 1 & -a \\ -a & 1 \end{pmatrix}$ with $0 < a < 1$.

1. Show directly that the eigenvalues $\lambda$ of $G_\omega$ satisfy $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} a^{2}$.
2. Find $\omega_{\mathrm{opt}}$ and $\rho(G_{\omega_{\mathrm{opt}}})$ as functions of $a$.
3. For $a = 0.99$, compare $\rho$ for Jacobi, Gauss-Seidel and optimal SOR, and the steps each needs for eight digits.
:::

::: exercise exr:itm-cg-cluster {level=3}
Let $A$ be symmetric positive definite with all eigenvalues in $[a, b]$, except $r$ eigenvalues $\mu_1, \dots, \mu_r > b$.

1. Show that for $k \ge r$ the error of conjugate gradients satisfies
$$ \lVert e_k \rVert_A \le 2 \left( \frac{\sqrt{b/a} - 1}{\sqrt{b/a} + 1} \right)^{k - r} \lVert e_0 \rVert_A . $$
2. Apply this to the clustered matrix of @fig:itm-clusters. How many steps does the bound promise for eight digits?
3. Why does the argument give a much worse bound when an outlier $\mu$ lies below $a$, near 0?
:::

::: exercise exr:itm-laplacian-kronecker {level=3}
The Kronecker product of $B$ ($p \times p$) and $C$ ($q \times q$) is the $pq \times pq$ matrix $B \otimes C$ with the blocks $b_{ij} C$.

1. Show that in the row by row order $A_2 = I \otimes A_1 + A_1 \otimes I$, where $I$ is the identity of order $m$.
2. Show that $(B \otimes C)(v \otimes w) = (Bv) \otimes (Cw)$, and use it to derive part 2 of @prop:itm-laplacian-eigen.
3. Write the three-dimensional discrete Laplacian in the same way, and find its eigenvalues and its condition number.
:::

::: exercise exr:itm-young {level=4 source=young1954}
Read Young's paper on consistently ordered matrices. State his definition of property A and of a consistent order, and prove the relation $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ in this generality. Then complete the proof of @prop:itm-optimal-omega: show that the larger real root decreases in $\omega$ below $\omega_{\mathrm{opt}}$. Check your result against the curve of @fig:itm-sor-omega.
:::

::: exercise exr:itm-hestenes {level=4 source=hestenes1952}
Read the paper of Hestenes and Stiefel. Find where they discuss the method as an iterative one, and what they say about rounding errors and about the behaviour of the residual norm. Compare their recommendations with @pit:itm-cg-rounding and @pit:itm-cg-stopping.
:::

::: exercise exr:itm-counts {level=2 compute=true}
Use the Go package of this chapter to solve the model problem with $b$ the vector of ones to the relative residual $10^{-8}$.

1. For $m = 16, 32$ and $64$, record the steps of Jacobi, Gauss-Seidel, SOR with $\omega_{\mathrm{opt}}$ and conjugate gradients, and compare them with the predictions of @eq:itm-steps and @eq:itm-cg-steps.
2. For $m = 32$ and $64$, run SOR with $\omega_{\mathrm{opt}} - 0.05$ and $\omega_{\mathrm{opt}} + 0.05$. Which error costs more, and why?
3. Fit the steps of each method to $c\,h^{-\alpha}$ and give $\alpha$.
:::

## Talk about it

- A colleague says: "Iterative methods are for people who cannot afford enough memory. With 1 terabyte of memory, I always use Cholesky." For which problems is this right, and for which is it wrong?
- Jacobi is slower than Gauss-Seidel on one processor, but each of its steps can run on all processors at once. How would you compare the two methods on a machine with $10^{4}$ processors?
- Conjugate gradients were published as a direct method in 1952 and ignored for twenty years. What changed to make them a standard method? Is there a lesson for judging new algorithms?
- Small project: write a Go program that solves the model problem with $f = 1$ by conjugate gradients with three preconditioners: none, IC(0), and symmetric Gauss-Seidel (one forward and one backward sweep). Compare the steps and the time for $m = 32, 64, 128, 256$.
