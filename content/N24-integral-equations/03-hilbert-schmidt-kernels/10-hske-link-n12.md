---
title: "Link: the spectral theorem and inverse problems"
---

Here are three places where the singular values of this chapter come back. Nothing later depends on them.

## Trace ideals {#sec:hske-link-ideals link=N12}

A kernel in $L^2$ has $\sum s_n^2 < \infty$. N12 puts this condition in a family: for $p \ge 1$ the Schatten class $\mathcal{S}_p$ is the set of the compact operators with $\sum s_n^p < \infty$ (@def:trid-schatten). So $\mathcal{S}_2$ is the set of the Hilbert-Schmidt operators, and $\mathcal{S}_1$ is the trace class. @thm:hske-smooth says to which classes a smooth kernel belongs. If $\frac{\partial^r k}{\partial x^r}$ is in $L^2$, then $s_n \le C n^{-r - 1/2}$, and $\sum s_n^p$ is finite for each $p > \frac{2}{2r + 1}$. For $r \ge 1$ this holds also for some $p < 1$, which N12 does not treat. One derivative in $L^2$ is enough for the trace class. The operator $V$ of integration is in $\mathcal{S}_p$ exactly for $p > 1$ (@ex:trid-volterra).

The step from products to sums in @cor:hske-weyl-sums is a special case of @lem:trid-majorization, with $x_j = \ln |\mu_j|$, $y_j = \ln s_j$ and the convex function $e^{pt}$. With $p = 1$ it shows that the eigenvalues of an operator $T$ of trace class have an absolutely convergent sum. Lidskii's theorem says more: this sum is the trace of $T$ (@thm:trid-lidskii). For a Mercer kernel the trace is $\int k(x, x) \, dx$ (@ex:trid-mercer). We can check this on $e^{xy}$. The six largest eigenvalues have the sum $1.462652$, and $\int_0^1 e^{x^2} \, dx = 1.462652$.

## Systems from integral equations {#sec:hske-link-matrices link=C3}

A quadrature rule turns $K f = g$ into a system $A \mathbf{f} = \mathbf{g}$. C3 treats such systems. Its picture @fig:svdc-picard for a matrix looks like our @fig:hske-picard: the coefficients of the data fall with the singular values until they reach the level of the errors. The discrete Picard condition (@def:svdc-picard) asks for this fall. It has the words "on average" and "above the noise level", since a finite sum always converges. So Picard's criterion has no exact form for one matrix.

The minimum problem in @def:svdc-tikhonov is ours with $\alpha = \lambda^2$, and @thm:svdc-filter is @eq:hske-tikhonov for matrices. @alg:svdc-tikhonov adds a rule for $\lambda$ that does not need $\delta$.

One question has its answer here and not in C3. The matrix $A$ can have an inverse. Why does a finer grid make the result worse? Take a continuous kernel and the midpoint rule, with the weights of @alg:hske-singular. By part 4 of @lem:hske-approximation-numbers the singular values of $A$ tend to those of $K$, and these tend to 0. So the norm of $A^{-1}$ grows without a bound as the grid becomes finer. A better approximation of $K$ is a worse matrix.

## Kernels in data analysis {#sec:hske-link-kernels link=C5}

C5 starts from a positive definite kernel $k$ (@def:krn-kernel) and builds from it a Hilbert space $\mathcal{H}_k$ of functions with $f(x) = \langle f, k(\cdot, x) \rangle$ (@thm:krn-moore-aronszajn). For a continuous kernel on $[a, b]$ we can describe this space with the eigenfunctions. Let $k = \sum \mu_n e_n(x) e_n(y)$ be the series of Mercer (@thm:krn-mercer) with $\mu_n > 0$. Let $\mathcal{H}$ be the set of all functions
$$ f = \sum_n c_n \sqrt{\mu_n} \, e_n , \qquad \sum_n c_n^2 < \infty , \qquad \text{with} \quad \lVert f \rVert_{\mathcal{H}}^2 = \sum_n c_n^2 = \sum_n \frac{\langle e_n, f \rangle^2}{\mu_n} . $$ {#eq:hske-native-space}
The series converges at each $x$, since $\sum \mu_n e_n(x)^2 = k(x, x)$ is finite. For fixed $x$ the function $k(\cdot, x)$ has the coefficients $\sqrt{\mu_n} \, e_n(x)$, so $\langle f, k(\cdot, x) \rangle_{\mathcal{H}} = \sum c_n \sqrt{\mu_n} \, e_n(x) = f(x)$. By the uniqueness in @thm:krn-moore-aronszajn, $\mathcal{H} = \mathcal{H}_k$.

The sum in @eq:hske-native-space looks like the one in Picard's criterion, with $\mu_n$ in the place of $s_n^2$. For $k = \min(x, y)$ we have $\mu_n = s_n(V)^2$, and the eigenfunctions are the $\tilde e_n$ of $V$. So $f \in \mathcal{H}_k$ means that $V h = f$ has a solution $h \in L^2[0, 1]$, and $\lVert f \rVert_{\mathcal{H}} = \lVert h \rVert = \lVert f' \rVert$.

Kernel ridge regression (@prop:krn-ridge) is the method of @sec:hske-tikhonov, with the values $f(x_1), \dots, f(x_n)$ in the place of $K f$ and with the norm of $\mathcal{H}_k$. If the $\mu_n$ fall fast, as for the Gaussian kernel, only few terms of $f$ can follow the data. The others stay small because of the price $\lambda \lVert f \rVert_{\mathcal{H}}^2$.
