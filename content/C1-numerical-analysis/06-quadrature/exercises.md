---
title: Exercises
---

::: exercise exr:qdr-central-sin {level=1}
Compute the central difference $\frac{\sin(1 + h) - \sin(1 - h)}{2h}$ for $h = 0.1$, $0.01$ and $0.001$, and its error against $\cos 1$. Check that the errors are close to $-\frac{h^{2}}{6} \cos 1$, as @prop:qdr-central-error predicts.
:::

::: exercise exr:qdr-midpoint-degree {level=1}
The midpoint rule on $[a, b]$ is $(b - a) f(\frac{a + b}{2})$.

1. Find its degree of exactness.
2. Show that it is the Gauss-Legendre rule with one node, after the change of variable to $[-1, 1]$.
:::

::: exercise exr:qdr-two-point-gauss {level=1}
The Gauss-Legendre rule with two nodes is $f(-1/\sqrt{3}) + f(1/\sqrt{3})$.

1. Check by direct computation that it is exact for $1, x, x^{2}, x^{3}$.
2. Apply it to $x^{4}$ and compare with $\int_{-1}^{1} x^{4} = \frac{2}{5}$.
3. Apply it to $e^{x}$ and find the error.
:::

::: exercise exr:qdr-second-difference-step {level=2}
The second difference $\frac{f(x + h) - 2f(x) + f(x - h)}{h^{2}}$ approximates $f''(x)$.

1. With the assumptions of @prop:qdr-best-step and $\lvert f^{(4)} \rvert \le M_4$, show that the computed value has an error of at most $\frac{M_4 h^{2}}{12} + \frac{4 \varepsilon M_0}{h^{2}}$.
2. Find the best step and the smallest bound. Show that the bound is of the order $\sqrt{\varepsilon}$.
3. Evaluate both for $e^{x}$ at $1$ in double precision.
:::

::: exercise exr:qdr-open-two {level=2}
Divide $[a, b]$ into three equal parts of width $h$, and use the two inner points $a + h$ and $a + 2h$ as nodes.

1. Find the interpolatory rule. Show that it is $\frac{3h}{2} \bigl( f(a + h) + f(a + 2h) \bigr)$.
2. Find its degree of exactness.
3. Find its Peano kernel of the order 1 on $[0, 3]$, show that it keeps one sign, and deduce $E(f) = \frac{3h^{3}}{4} f''(\xi)$.
:::

::: exercise exr:qdr-midpoint-kernel {level=2}
Find the Peano kernel of the order 1 of the midpoint rule on $[0, 1]$. Show that it is $\frac{t^{2}}{2}$ for $t \le \frac{1}{2}$ and $\frac{(1 - t)^{2}}{2}$ for $t \ge \frac{1}{2}$, that $\int_0^1 K = \frac{1}{24}$, and deduce $E(f) = \frac{1}{24} f''(\xi)$.
:::

::: exercise exr:qdr-simpson-kernel {level=2}
1. For Simpson's rule on $[-1, 1]$, show that the kernel of the order 3 is $K(t) = -\frac{(1 - t)^{3}(1 + 3t)}{72}$ for $0 \le t \le 1$.
2. Show that $K$ is even, and that $\int_{-1}^{1} K = -\frac{1}{90}$.
:::

::: exercise exr:qdr-bernoulli-small {level=2}
1. Use @eq:qdr-bernoulli-recurrence to compute $B_1, B_2, B_3, B_4$.
2. Find $B_4(x)$ from $B_4(x) = \sum_j \binom{4}{j} B_j x^{4 - j}$, and check that $\int_0^1 B_4 = 0$.
3. Continue the recurrence to find $B_6$.
:::

::: exercise exr:qdr-three-point-gauss {level=2}
1. Find the zeros of $P_3(x) = \frac{1}{2}(5x^{3} - 3x)$.
2. Find the weights from the moment equations for $1$ and $x^{2}$, using symmetry.
3. Apply the rule to $\int_{-1}^{1} e^{x} \, dx$ and find the error.
:::

::: exercise exr:qdr-gauss-weights {level=2}
@prop:qdr-gauss-weights-positive gives $w_j = \int \omega \ell_j^{2}$, and the definition of an interpolatory rule gives $w_j = \int \omega \ell_j$.

1. Check both formulas for Gauss-Legendre with $n = 2$.
2. For Simpson's rule on $[-1, 1]$, compute $\int_{-1}^{1} \ell_0$ and $\int_{-1}^{1} \ell_0^{2}$, where $\ell_0$ belongs to the node $-1$. Why do they differ?
:::

::: exercise exr:qdr-adaptive-hand {level=2}
Run @alg:qdr-adaptive-simpson by hand, or with a calculator, on $\int_0^1 \sqrt{x} \, dx = \frac{2}{3}$ with $\mathit{tol} = 10^{-3}$, for two levels.

1. Compute $S_1$ and $S_2$ on $[0, 1]$ and decide whether to split.
2. Do the same on $[0, \frac{1}{2}]$ and on $[\frac{1}{2}, 1]$ with the tolerance $5 \cdot 10^{-4}$, and form the result.
3. Compare the true error with the tolerance, and explain the difference with @eq:qdr-adaptive-estimate.
:::

::: exercise exr:qdr-midpoint-euler-maclaurin {level=3}
Let $M_n(f) = h \sum_{k = 0}^{n - 1} f(a + (k + \frac{1}{2})h)$ be the composite midpoint rule with $h = (b - a)/n$.

1. Show that $M_n = 2T_{2n} - T_n$.
2. Use @thm:qdr-euler-maclaurin to show that
$$ M_n(f) - \int_a^b f = \sum_{k = 1}^{m} \frac{(2^{1 - 2k} - 1) B_{2k}}{(2k)!} \, h^{2k} \bigl( f^{(2k - 1)}(b) - f^{(2k - 1)}(a) \bigr) + R , $$
with $\lvert R \rvert \le 3 C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$.
3. Deduce that the leading errors of the midpoint and trapezoidal rules have opposite signs, and that the first is half the second.
:::

::: exercise exr:qdr-no-degree-2n {level=3}
1. Show that no rule $\sum_{j = 1}^{n} w_j f(x_j)$ with $n$ nodes is exact for all polynomials of degree $2n$ on $[a, b]$ with a positive weight $\omega$.
2. Show that if a rule with $n$ nodes is exact for degree $2n - 1$, then the node polynomial $\prod_j (x - x_j)$ is orthogonal to every polynomial of degree less than $n$, so the rule is the Gauss rule.
:::

::: exercise exr:qdr-golub-welsch-weights {level=3}
Prove the formula for the weights in @prop:qdr-golub-welsch.

1. Apply the Gauss rule to $\pi_k \pi_l$ with $k, l < n$, and show that the matrix $P$ with the entries $P_{kj} = \sqrt{w_j} \, \pi_k(x_j)$ satisfies $P P^{T} = I$.
2. Deduce $P^{T} P = I$, and so $w_j \sum_{k = 0}^{n - 1} \pi_k(x_j)^{2} = 1$.
3. Conclude $w_j = (\int \omega) (v^{(j)}_1)^{2}$ for the unit eigenvector $v^{(j)} = \pi(x_j)/\lVert \pi(x_j) \rVert$.
:::

::: exercise exr:qdr-complex-step-error {level=3}
Let $f$ be analytic in the disk $\lvert z - x \rvert < r$, with $\lvert f \rvert \le M$ there, and real on the real axis.

1. Show that $\operatorname{Im} f(x + ih)/h = f'(x) - \frac{h^{2}}{6} f'''(x) + \frac{h^{4}}{120} f^{(5)}(x) - \dots$ for $0 < h < r$.
2. Use the Cauchy estimates $\lvert f^{(k)}(x) \rvert \le M k!/r^{k}$ to show that the error is at most $\frac{M h^{2}}{r^{3}(1 - h^{2}/r^{2})}$.
:::

::: exercise exr:qdr-gauss-vs-cc-source {level=4 source=trefethen2008}
Read Trefethen's paper on Gauss and Clenshaw-Curtis quadrature. Explain with aliasing why Clenshaw-Curtis is nearly as accurate as Gauss for functions analytic in a Bernstein ellipse, and state his bounds for both rules in terms of $\rho$.
:::

::: exercise exr:qdr-jacobi-source {level=4 source=golub1969}
Read Golub and Welsch. Write the Jacobi matrices for the Laguerre weight $e^{-x}$ on $[0, \infty)$ and the Hermite weight $e^{-x^{2}}$ on the real line, and compute their Gauss rules for $n = 10$. Explain why only the first entries of the eigenvectors are needed.
:::

::: exercise exr:qdr-compute-gauss-cc {level=2 compute=true}
Run the Go example of the package `quad`, which prints the errors of Gauss-Legendre with $n$ nodes and of Clenshaw-Curtis with $n + 1$ points for $\int_{-1}^{1} \frac{dx}{1 + 16x^{2}} = \frac{1}{2} \arctan 4$.

1. Extend the table to $n = 64$ and $128$.
2. The poles of $f$ are at $\pm i/4$. Find the parameter $\rho$ of the Bernstein ellipse through them, and compare the decay of both errors with $\rho^{-2n}$ and $\rho^{-n}$.
:::

## Talk about it

- A friend says: "Simpson's rule is exact for cubics, and Gauss with two nodes is also exact for cubics, so they are equally good." What would you answer?
- Why does an adaptive program that is right on every test integral still give no guarantee? What evidence would make you trust its answer?
- Finite differences lose half the digits, and the complex step loses none. Why is the complex step not used everywhere?
- Small project: write an adaptive Gauss-Kronrod program with the pair of 7 and 15 nodes and a global list of intervals, taking the nodes and weights from a published table. Compare it with adaptive Simpson on the five integrals of the Go test and on the spike of @fig:qdr-spike-miss.
