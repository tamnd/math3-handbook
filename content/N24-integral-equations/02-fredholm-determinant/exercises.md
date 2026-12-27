---
title: Exercises
---

::: exercise exr:fdet-rank-one {level=1}
Let $k(x, y) = xy$ on $[0, 1]$. Compute all numbers $c_n$ of @def:fdet-determinant, and find $D(\lambda)$. For which $\lambda$ does $u = \lambda K u$ have a solution $u \ne 0$?
:::

::: exercise exr:fdet-x-plus-y {level=1}
Solve $u(x) - \lambda \int_0^1 (x + y) \, u(y) \, dy = x$ for each $\lambda$ for which there is a solution.
:::

::: exercise exr:fdet-hadamard-four {level=1}
Let $H$ be the matrix with the rows $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$, $(1, -1, -1, 1)$.

1. Compute $|\det H|$ from $HH^{\mathsf T}$, and compare it with the bound of @thm:fdet-hadamard-inequality.
2. When does Hadamard's inequality hold with equality for a matrix with no zero row?
:::

::: exercise exr:fdet-volterra-transpose {level=1}
Let $k$ be continuous on the triangle $0 \le y \le x \le 1$, and consider the Volterra equation (@def:volt-equation) $u(x) - \int_0^x k(x, y) \, u(y) \, dy = g(x)$ on $[0, 1]$.

1. Write down the transposed equation $v = K^{\mathsf T} v$, and show that $v = 0$ is its only continuous solution.
2. What does @thm:fdet-alternative say about the first equation?
:::

::: exercise exr:fdet-distance {level=2}
Let $k(x, y) = |x - y|$ on $[0, 1]$.

1. Show that a continuous $u$ solves $u = \lambda K u$ exactly when $u'' = 2\lambda u$, $u'(0) + u'(1) = 0$ and $u(0) + u(1) = u'(1)$.
2. Split $u$ into its even and its odd part with respect to the point $\frac12$, and find all characteristic values. Show that exactly one of them is positive.
:::

::: exercise exr:fdet-min-determinant {level=2}
Let $k(x, y) = \min(x, y)$ on $[0, 1]$, and let $K_n$ be the matrix with the entries $\frac1n k(\frac in, \frac jn)$ for $1 \le i, j \le n$. Show as in @ex:fdet-opening that
$$ \det(I - \lambda K_n) = \frac{\cos \big( (n + \frac12) s \big)}{\cos \frac s2} , \qquad \sin \frac s2 = \frac{\sqrt\lambda}{2n} , $$
and deduce $D(\lambda) = \cos \sqrt\lambda$ without the eigenvalues.
:::

::: exercise exr:fdet-square-sum {level=2}
Let $k$ be continuous on $[a, b]^2$, and let $\mu_1, \mu_2, \dots$ be the nonzero eigenvalues of $K$, repeated by their multiplicity. Show that
$$ \sum_j |\mu_j|^2 \le \int_a^b \!\! \int_a^b |k(x, y)|^2 \, dx \, dy . $$
First prove it for matrices. Then use @thm:fdet-limit and @thm:argp-hurwitz.
:::

::: exercise exr:fdet-exponential-coefficients {level=2}
Let $k(x, y) = e^{xy}$ on $[0, 1]$. Write the coefficients of $1$, $\lambda$ and $\lambda^2$ in $D(\lambda)$ as series, and compute them to six digits. How good is the polynomial of degree 2 at $\lambda = \frac12$?
:::

::: exercise exr:fdet-two-intervals {level=2}
Let $k_{11}, k_{12}, k_{21}, k_{22}$ be continuous kernels on $[0, 1]$ with the operators $K_{pq}$. Consider the system
$$ u_1 - \lambda (K_{11} u_1 + K_{12} u_2) = g_1 , \qquad u_2 - \lambda (K_{21} u_1 + K_{22} u_2) = g_2 . $$

1. Write it as one equation $u - \lambda K u = g$ on the set $X = [0, 1] \cup [2, 3]$. Which determinant does it have, and why do the proofs of @thm:fdet-limit and @thm:fdet-zeros hold for it?
2. Let $k_{11} = k_{22} = 0$, and let $l$ be the kernel of $K_{12} K_{21}$. Show that the determinant is $D_l(\lambda^2)$.
3. Find the characteristic values for $k_{11} = k_{22} = 0$, $k_{12}(x, y) = xy$ and $k_{21}(x, y) = 1$.
:::

::: exercise exr:fdet-weak-hs {level=2}
1. Let $k$ be a kernel with a weak singularity on $[0, 1]$ with an exponent $\alpha < \frac12$. Show that $K$ is a Hilbert-Schmidt operator on $L^2[0, 1]$. Compute $\iint |x - y|^{-2\alpha} \, dx \, dy$.
2. Show that the kernel $|x - y|^{-1/2}$ is not in $L^2([0, 1]^2)$.
3. Compute the Hilbert-Schmidt norm for the kernel $\log |x - y|$ on $[0, 1]$.
:::

::: exercise exr:fdet-ab-ba {level=2}
Let $a$ and $b$ be continuous kernels on an interval, and let $l$ and $m$ be the kernels of $AB$ and $BA$. Show that $D_l = D_m$. What follows for the eigenvalues of $AB$ and $BA$?
:::

::: exercise exr:fdet-fourth-powers {level=2}
Compute $\int_0^1 k_2(x, x) \, dx$ for $k(x, y) = \min(x, y) - xy$, and deduce the value of $\sum_n \frac{1}{n^4}$. Check it with the coefficients of $D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda}$.
:::

::: exercise exr:fdet-gauss-kernel {level=2 compute=true}
Let $k(x, y) = e^{-(x - y)^2}$ on $[0, 1]$. Use @alg:fdet-matrix with the rules of Gauss, for example with the package `examples/N24/fredholm`.

1. Compute $D(1)$ with 2, 4, 6 and 8 nodes. How many digits are right?
2. Find the two smallest zeros of $D$ to eight digits.
3. What is the value $D(1)$ with the sum with the step $\frac1n$ for $n = 8$ and $n = 16$? Why is it so much worse?
:::

::: exercise exr:fdet-lean {level=2 lean=true}
1. Prove in Lean that $\det(1 + AB) = \det(1 + BA)$ for a complex $m \times n$ matrix $A$ and a complex $n \times m$ matrix $B$. Use block matrices as in @lem:fdet-sylvester. Mathlib has the statement as `Matrix.det_one_add_mul_comm`, but do not use it.
2. Let $k(x, y) = \sum_r a_r(x) b_r(y)$. Deduce that the matrix with the entries $\delta_{ij} - \lambda \, k(x_i, x_j) w_j$ has the same determinant as the matrix with the entries $\delta_{rs} - \lambda \sum_i w_i b_r(x_i) a_s(x_i)$.
:::

::: exercise exr:fdet-real-kernel {level=3}
Let $k$ be a real kernel with a weak singularity on $X$.

1. Show that the complex solutions of $u = Ku$ have a basis of real functions. Show that in part 2 of @thm:fdet-alternative it is enough to test $g$ with real functions $v$, also if $g$ is complex.
2. Now let $k$ be continuous on $[0, 1]^2$ and $\lambda = \lambda_1 + i\lambda_2$. Write $u - \lambda K u = g$ as a real system for the real part and the imaginary part of $u$. Show that the determinant of this system, as in @exr:fdet-two-intervals, is $|D(\lambda)|^2$.
:::

::: exercise exr:fdet-step {level=3}
Let $c$ be a complex number, and let $k(x, y) = 1$ for $y < x$, $k(x, x) = c$ and $k(x, y) = 0$ for $y > x$ on $[0, 1]$.

1. Show that the series @eq:fdet-series converges, and that $D(\lambda) = e^{-c\lambda}$.
2. The operator $K$ has no eigenvalue except possibly 0. Explain why this does not contradict @thm:fdet-trace-formula. What is $\sum_n \langle e_n, Ke_n \rangle$ for the basis $e_n(x) = e^{2\pi i n x}$, $n \in \mathbb{Z}$, if one adds the terms $n$ and $-n$ together?
3. Find $\det_2(I - \lambda K)$, and compare it with $D(\lambda) \, e^{\lambda \int k(x, x) \, dx}$.
:::

::: exercise exr:fdet-det2-product {level=3}
Let $A$ and $B$ be Hilbert-Schmidt operators.

1. Show that $\det_2 \big( (I - A)(I - B) \big) = \det_2(I - A) \, \det_2(I - B) \, e^{- \operatorname{tr} AB}$.
2. Let $A$ and $B$ have the kernels $a$ and $b$ in $L^2$ on an interval. Show that $\operatorname{tr} AB = \iint a(x, y) \, b(y, x) \, dx \, dy$.
3. Deduce that $\det_2(I - A) \, \det_2(I + A) = \det(I - A^2)$.
:::

::: exercise exr:fdet-derivative {level=3}
Let $k$ and $h$ be continuous kernels on $[a, b]^2$, and put $k_t = k + th$ for complex $t$. Let $\lambda_0$ be a zero of $D_k$ of order 1. Let $u \ne 0$ and $v \ne 0$ be continuous with $u = \lambda_0 K u$ and $v = \lambda_0 K^{\mathsf T} v$.

1. Show that $\int_a^b uv \, dx \ne 0$.
2. Show that for small $|t|$ the kernel $k_t$ has exactly one characteristic value $\lambda(t)$ near $\lambda_0$, and that $\lambda(t)$ is a holomorphic function of $t$.
3. Show that
$$ \lambda'(0) = - \lambda_0^2 \, \frac{\iint h(x, y) \, u(y) \, v(x) \, dx \, dy}{\int uv \, dx} . $$
4. Check the formula for $k(x, y) = xy$ and $h(x, y) = 1$ on $[0, 1]$.
:::

::: exercise exr:fdet-circle-kernel {level=4 source=rudin1959}
In this exercise you build a continuous function $e$ with period $2\pi$ for which the kernel $e(x - y)$ on $[0, 2\pi]$ has $\sum_j |\mu_j| = \infty$. Let $P_0 = Q_0 = 1$ and
$$ P_{j+1}(z) = P_j(z) + z^{2^j} Q_j(z) , \qquad Q_{j+1}(z) = P_j(z) - z^{2^j} Q_j(z) . $$

1. Show that $P_j$ has degree $2^j - 1$ and all coefficients $\pm 1$, and that $|P_j(z)|^2 + |Q_j(z)|^2 = 2^{j+1}$ for $|z| = 1$.
2. Show that $e(t) = \sum_{j \ge 1} j^{-2} \, 2^{-j/2} \, e^{i 2^j t} P_j(e^{it})$ converges uniformly.
3. Find the Fourier coefficients of $e$ and the eigenvalues of the operator, and show that $\sum_j |\mu_j| = \infty$.
:::

## Talk about it

1. Fredholm's determinant needs the kernel, and $\det_2$ needs only the operator. Which of the two would you choose for a computation, and which one for a proof?
2. The alternative can be proved with compact operators or with $D(\lambda)$. What does each proof give that the other one does not?
3. A zero of $D$ of order 2 can have one solution or two. How would you decide from numbers which case you have, if the kernel is known only with an error?
