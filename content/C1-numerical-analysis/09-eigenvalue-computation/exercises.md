---
title: Exercises
---

::: exercise exr:evc-power-steps {level=1}
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, with the eigenvalues 3 and 1, and $x_0 = (1, 0)^{\mathsf T}$.

1. Do three steps of the power method, scaling each vector so that its first entry is 1, and give the Rayleigh quotient of each vector.
2. Compute $\tan \angle(x_k, v_1)$ for $k = 0, 1, 2, 3$, where $v_1 = (1, 1)^{\mathsf T}$, and compare the ratios with @thm:evc-power-rate.
3. Compare the errors of the Rayleigh quotients with @eq:evc-rayleigh-error.
:::

::: exercise exr:evc-rayleigh-vector {level=1}
Let $A$ be the $3 \times 3$ tridiagonal matrix with 2 on the diagonal and 1 next to it, and $x = (1, 1, 1)^{\mathsf T}$. The eigenvalues are $2 - \sqrt{2}$, $2$ and $2 + \sqrt{2}$, and $v = (1, \sqrt{2}, 1)^{\mathsf T}$ is an eigenvector for $2 + \sqrt{2}$.

1. Compute $R(x)$ and its error as an estimate of $2 + \sqrt{2}$.
2. Compute $\sin^{2} \angle(x, v)$ and the bound of @thm:evc-rayleigh-symmetric.
3. The bound holds with equality here. Explain why.
:::

::: exercise exr:evc-sturm-3x3 {level=1}
Let $T$ be the matrix of @exr:evc-rayleigh-vector.

1. Compute the pivots $d_1, d_2, d_3$ and the Sturm count at $x = 0, 1.5, 2.5$ and $4$.
2. Deduce an interval of length at most 2 that holds each eigenvalue, and check it against the eigenvalues.
3. Why is $x = 1$ a poor choice for this matrix?
:::

::: exercise exr:evc-companion-cubic {level=1}
Let $p(x) = x^{3} - 2x - 5$, the cubic that Newton solved.

1. Write its companion matrix $C$.
2. Expand $\det(xI - C)$ and check that it is $p$.
3. Newton's method gives the real root $r \approx 2.0946$. Check to four digits that $(1, r, r^{2}) C = r \, (1, r, r^{2})$.
:::

::: exercise exr:evc-condition-triangular {level=2}
Let $A_\varepsilon = \begin{pmatrix} 1 & 1 \\ \varepsilon & 1 + \delta \end{pmatrix}$ with $\delta = 10^{-3}$.

1. For $\varepsilon = 0$ find the right and left eigenvectors of the eigenvalue 1 and its condition number.
2. Find the exact eigenvalues of $A_\varepsilon$, and the first-order change of the eigenvalue 1 from @prop:evc-condition-first-order.
3. Compare the two for $\varepsilon = 10^{-8}$ and $\varepsilon = 10^{-5}$. When does the first-order estimate fail, and why?
:::

::: exercise exr:evc-inverse-exact {level=2}
Let $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, with the eigenvalues 2 and 4, and take the exact shift $\sigma = 2$.

1. Show that elimination on $A - \sigma I$ gives $U = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$.
2. A code replaces the zero pivot by a small $\eta$. Solve $(A - \sigma I) y = (1, 0)^{\mathsf T}$ with these factors, and find the angle between $y$ and the eigenvector $(1, -1)^{\mathsf T}$.
3. Explain with Section 3 why one step is enough, however small $\eta$ is.
:::

::: exercise exr:evc-power-opposite {level=2}
Let $A = \operatorname{diag}(1, -1, \frac{1}{2})$ and $x_0 = (1, 1, 1)^{\mathsf T}$.

1. Find $x_k$ for the power method, and the limits of the even and the odd iterates. Is either an eigenvector?
2. Show that $R(x_k) \to 0$, which is not an eigenvalue.
3. Run the power method on $A + I$ instead. What does it find, and at what rate?
:::

::: exercise exr:evc-jacobi-rotation {level=2}
Let $A$ be the matrix of @exr:evc-rayleigh-vector.

1. Do the Jacobi rotation in the plane $(1, 2)$ by @eq:jacobi-angle, and write $A' = J^{\mathsf T} A J$.
2. Check that $\operatorname{off}(A')^{2} = \operatorname{off}(A)^{2} - 2 a_{12}^{2}$.
3. Explain why the next rotation, in the plane $(1, 3)$, makes the entry $(1, 2)$ nonzero again.
:::

::: exercise exr:evc-qr-by-hand {level=2}
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.

1. Do one unshifted QR step by hand, with $Q = \frac{1}{\sqrt{5}} \begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$, and give $A_1$.
2. Find the Rayleigh shift and the Wilkinson shift of $A$. What does one QR step with each of them give?
3. Do one step with the shift $s = 1.1$. By what factor does the entry $(2, 1)$ fall, and how does this compare with @prop:evc-inverse-rate?
:::

::: exercise exr:evc-jordan-3 {level=2}
Let $J = J_3(0)$, with ones above the diagonal.

1. Put $\varepsilon$ in the entry $(3, 1)$. Find the characteristic polynomial and the eigenvalues.
2. For $\varepsilon = 10^{-9}$ compare their size with the bound of @prop:evc-jordan-perturbation.
3. Put $\varepsilon$ in the entry $(2, 1)$ instead. How far do the eigenvalues move now?
:::

::: exercise exr:evc-rqi-quadratic {level=3}
Let $A$ be a real $n \times n$ matrix with a simple real eigenvalue $\lambda$, unit right eigenvector $v$ and left eigenvector $w$.

1. Show that $R(v + e) - \lambda = O(\lVert e \rVert)$, and give a $2 \times 2$ example where the error is not $O(\lVert e \rVert^{2})$.
2. Show that the two-sided quotient $(w + f)^{\mathsf T} A (v + e) / (w + f)^{\mathsf T} (v + e)$ has the error $O(\lVert e \rVert \lVert f \rVert)$.
3. Deduce from part 1 and the proof of @thm:evc-rqi-cubic that the Rayleigh quotient iteration converges at least quadratically near $v$, when $A$ is diagonalizable.
:::

::: exercise exr:evc-qr-two {level=3}
Let $A$ be real symmetric $2 \times 2$ with the eigenvalues $\lambda_1 > \lambda_2 > 0$, and run unshifted QR with positive diagonals in each $R_k$.

1. Let $\theta_k$ be the angle between the first column of $\bar Q_k$ and the unit eigenvector $v_1$. Show that the entry $(2, 1)$ of $A_k$ has the size $(\lambda_1 - \lambda_2) \sin \theta_k \cos \theta_k$.
2. Deduce that it falls by the factor $\lambda_2 / \lambda_1$ per step in the limit.
3. Check the formula on @exr:evc-qr-by-hand for $k = 1$ and $2$.
:::

::: exercise exr:evc-sturm-interlacing {level=3}
Let $T$ be symmetric tridiagonal with every $b_i \ne 0$.

1. Show that $q_{i - 1}$ and $q_i$ of @eq:evc-sturm have no common zero.
2. Deduce that the zeros of $q_{i - 1}$ lie strictly between those of $q_i$.
3. Deduce that the eigenvalues of $T$ are distinct.
:::

::: exercise exr:evc-gershgorin-sturm {level=3}
Let $T$ be the matrix of @fig:evc-sturm, with diagonal $(2, -1, 3, 0, 1, 4)$ and off-diagonal 1.

1. Find the Gershgorin intervals and their union.
2. Compute $\nu(0)$ and $\nu(2.1)$ with the pivots, and deduce how many eigenvalues lie in $[0, 2.1]$.
3. At most how many bisection steps from the union give all six eigenvalues to $10^{-12}$? Explain how the first steps can be shared among the eigenvalues.
:::

::: exercise exr:evc-francis {level=4 source=francis1961}
Read Francis's papers on the QR transformation. Describe how he applies two shifts $s$ and $\bar s$ in real arithmetic without forming $H - sI$, and state the result that makes this implicit step equal to the explicit one. Explain why he reduces the matrix to Hessenberg form first, and compare his convergence test with the one in `Eig`.
:::

::: exercise exr:evc-mises {level=4 source=misespollaczek1929}
Read the paper of von Mises and Pollaczek-Geiringer. What problems led them to the power method, what did they assume about the matrix, and what did they prove about its convergence? Compare their statement with @thm:evc-power-rate.
:::

::: exercise exr:evc-roots-compute {level=2 compute=true}
Use `Roots` from the Go package of this chapter.

1. Compute the roots of $x^{20} - 1$ and their distances from the unit circle.
2. Compute the roots of Wilkinson's polynomial @eq:flp-wilkinson from its coefficients in floating point, and give the largest error.
3. Explain the difference between the two results with the condition numbers of the roots from Chapter 1, and say whether `Roots` is to blame.
:::

## Talk about it

- The QR algorithm finds all eigenvalues in $O(n^{3})$ flops and is in every library. When would you still use the power method or inverse iteration?
- A colleague computes the eigenvalues of a $1000 \times 1000$ nonsymmetric matrix and finds a cloud of points instead of the expected circle. Is the program wrong? What would you check?
- Jacobi's method lost to the QR algorithm in the 1960s and came back on parallel machines. What other numerical methods have changed rank with the hardware?
- Small project: write a Go program that finds all eigenvalues of a symmetric tridiagonal matrix by bisection and then the eigenvectors by inverse iteration. Compare its time and accuracy with `Eig` for $n = 100, 200, 400$.
