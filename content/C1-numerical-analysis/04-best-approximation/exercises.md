---
title: Exercises
---

::: exercise exr:bap-t4-t5 {level=1}
1. Compute $T_4$ and $T_5$ from @eq:bap-chebyshev-rec.
2. Check $T_4(\cos \theta) = \cos 4\theta$ at $\theta = \frac{\pi}{3}$.
3. Write $x^4$ as a combination of $T_0$, $T_2$ and $T_4$.
:::

::: exercise exr:bap-zeros-t3 {level=1}
1. Find the zeros and the extreme points of $T_3$ on $[-1, 1]$ from @eq:bap-chebyshev-zeros.
2. Check that $\frac{1}{4} T_3$ is monic and that its max norm is $\frac{1}{4}$.
3. Compare with the max norm of the monic cubic $x (x^2 - 1)$, whose zeros are equally spaced.
:::

::: exercise exr:bap-ls-line {level=1}
Let $f(x) = e^{x}$ on $[0, 1]$.

1. Solve the normal equations @eq:bap-normal for the best line in the 2-norm. You should find $0.8731 + 1.6903 x$.
2. Find the largest error of this line on $[0, 1]$.
3. The minimax line has the slope $e - 1$. Find it with @thm:bap-equioscillation and compare the two max errors.
:::

::: exercise exr:bap-check-alternation {level=1}
Decide with @thm:bap-equioscillation whether each claim is true.

1. On $[-1, 1]$ the best line for $x^2$ is the constant $\frac{1}{2}$.
2. On $[-1, 1]$ the best polynomial of degree 2 for $x^3$ is $\frac{3}{4} x$.
3. On $[0, 1]$ the best line for $x^2$ is $x$.
:::

::: exercise exr:bap-strict-convex {level=2}
A norm is strictly convex if $\lVert u \rVert = \lVert v \rVert = 1$ and $u \ne v$ imply $\lVert \frac{1}{2}(u + v) \rVert < 1$.

1. Prove that in a strictly convex norm the best approximation from a subspace of finite dimension is unique.
2. Show that the 2-norm is strictly convex.
3. Show that the max norm on $C[0, 1]$ is not strictly convex, with $u = 1$ and $v = x$.
:::

::: exercise exr:bap-nonhaar {level=2}
Let $f(x) = 1 - \lvert x \rvert$ on $[-1, 1]$ and $W = \operatorname{span}\{x\}$.

1. Show that $\lVert f - c x \rVert_\infty = 1$ for every $c$ with $\lvert c \rvert \le 1$, and that it is larger for $\lvert c \rvert > 1$.
2. Conclude that the best uniform approximation from $W$ is not unique.
3. Every nonzero element of $W$ vanishes at $0$. Explain why this spoils the argument for uniqueness in @thm:bap-equioscillation.
:::

::: exercise exr:bap-legendre-rec {level=2}
Use the recurrence of @thm:bap-three-term for $w = 1$ on $[-1, 1]$.

1. Show that all $\alpha_k$ are $0$, by symmetry.
2. Compute $\beta_1 = \frac{1}{3}$ and $\beta_2 = \frac{4}{15}$, and find the monic polynomials $p_2 = x^2 - \frac{1}{3}$ and $p_3 = x^3 - \frac{3}{5} x$.
3. Check that $p_2$ and $p_3$ are multiples of $P_2$ and $P_3$ from @eq:bap-legendre.
:::

::: exercise exr:bap-best-constant {level=2}
1. Find the best constant approximation of $e^{x}$ on $[-1, 1]$ in the 1-norm, the 2-norm and the max norm.
2. Show that in the 1-norm the best constant for $f$ is a median value: the sets where $f > c$ and where $f < c$ have equal length.
3. Order the three constants and explain the order from the shape of $e^{x}$.
:::

::: exercise exr:bap-sqrt-line {level=2}
1. Find the minimax line for $\sqrt{x}$ on $[0, 1]$, and show that it is $x + \frac{1}{8}$ with $E_1 = \frac{1}{8}$.
2. Find the best line for $\sqrt{x}$ on $[0, 1]$ in the 2-norm and its max error.
3. Show that the substitution $x = t^2$ turns part 1 into the best approximation of $t$ by $a + b t^2$ on $[0, 1]$, and check your answer in this form.
:::

::: exercise exr:bap-abs-coeffs {level=2}
1. Show from @eq:bap-cheb-coeff that the Chebyshev coefficients of $\lvert x \rvert$ are $a_0 = \frac{2}{\pi}$, $a_{2m} = \frac{4}{\pi} \cdot \frac{(-1)^{m + 1}}{4m^2 - 1}$ for $m \ge 1$, and $0$ for odd $k$.
2. Bound $\lVert \lvert x \rvert - f_n \rVert_\infty$ by the sum of the omitted coefficients, and show that it is $O(1/n)$.
3. Compare with $E_n(\lvert x \rvert)$ in @fig:bap-equioscillation.
:::

::: exercise exr:bap-remez-exp {level=2 compute=true}
Use the Go function `Remez` of the package `approx` to compute $E_n(e^{x})$ on $[-1, 1]$ for $n = 1, \dots, 10$.

1. Print $E_n \cdot 2^{n} (n + 1)!$ and check that it tends to $1$; you should find about $1.0496$ at $n = 4$ and $1.0278$ at $n = 8$.
2. Explain the limit with the coefficients $a_k = 2 I_k(1)$ of @sec:bap-series and @prop:bap-de-la-vallee-poussin.
3. Compare $E_n$ with the error of the Chebyshev interpolant of the same degree.
:::

::: exercise exr:bap-weak-alternation {level=3}
Let $x_0 < x_1 < \dots < x_n$ and let $q \in \mathcal{P}_{n - 1}$ satisfy $(-1)^{j} q(x_j) \ge 0$ for all $j$.

1. Show that $\sum_j q(x_j)/\ell'(x_j) = 0$, with the node polynomial $\ell$ of @def:itp-node-polynomial.
2. Find the sign of $\ell'(x_j)$ and conclude that $q = 0$.
3. Use this to prove that $2^{1 - n} T_n$ is the only monic polynomial of degree $n$ with max norm $2^{1 - n}$ on $[-1, 1]$.
4. Give a second proof of the uniqueness part of @thm:bap-equioscillation.
:::

::: exercise exr:bap-gauss-nodes {level=3}
Let $p_n$ be the orthogonal polynomial of degree $n$ for a weight $w$ on $[a, b]$, with zeros $x_1, \dots, x_n$ (@prop:bap-zeros-real).

1. Show that there are weights $w_1, \dots, w_n$ with $\sum_j w_j q(x_j) = \int_a^b q \, w \, dx$ for every $q \in \mathcal{P}_{n - 1}$.
2. Divide $q \in \mathcal{P}_{2n - 1}$ by $p_n$ and show that the same formula holds for $q$.
3. Apply the formula to $\ell_j^2$, with the Lagrange basis polynomial $\ell_j$, to show $w_j > 0$.
:::

::: exercise exr:bap-hilbert-cond {level=3}
1. Show that $\lambda_{\max}(H_n) \ge 1$ and that $\lambda_{\min}(H_n) \le c^{\mathsf T} H_n c / c^{\mathsf T} c$ for every $c \ne 0$.
2. Take for $c$ the coefficients of the monic polynomial of degree $n - 1$ with least max norm on $[0, 1]$. Show that this norm is $2 \cdot 4^{1 - n}$.
3. Conclude $\kappa_2(H_n) \ge 16^{n}/64$, and compare with @fig:bap-hilbert.
:::

::: exercise exr:bap-bv-one {level=3}
Let $f$ be continuous on $[-1, 1]$ with Chebyshev coefficients $a_k$, and let $f'$ be of the kind of @prop:bap-bv-decay with coefficients $b_k$ and total variation $V$.

1. Use $T_{k + 1}'/(k + 1) - T_{k - 1}'/(k - 1) = 2T_k$ to show $a_k = (b_{k - 1} - b_{k + 1})/(2k)$ for $k \ge 2$.
2. Deduce $\lvert a_k \rvert \le 2V/(\pi (k^2 - 1))$ from the case $\nu = 0$.
3. Show that the bound is sharp for $\lvert x \rvert$.
:::

::: exercise exr:bap-remez-convergence {level=4 source=remez1934}
Follow Remez's paper. Show that the levelled errors $\lvert E \rvert$ of the Remez algorithm increase and converge to $E_n(f)$, and that for smooth $f$ the convergence is quadratic.
:::

::: exercise exr:bap-cheb-lebesgue {level=4 source=trefethen2019}
Prove that the Lebesgue constant of the $n + 1$ Chebyshev points satisfies $\Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1$, and that the constant $\frac{2}{\pi}$ cannot be made smaller.
:::

## Talk about it

- The 2-norm gives a best approximation by solving a linear system, and the max norm needs an iteration. Why do people still prefer the max norm for library functions such as $e^{x}$ and $\sin x$?
- The Chebyshev interpolant is never more than a few times worse than the best approximation. When is that factor worth the cost of the Remez algorithm?
- The rate of decay of the Chebyshev coefficients tells us how smooth $f$ is. How could a program use this to decide where to stop?
- Small project: write a Go program that takes a function, computes its Chebyshev coefficients for growing $n$, and stops when the last coefficients fall below $10^{-15}$. It then reports the degree, the integral and the largest error on a fine grid.
