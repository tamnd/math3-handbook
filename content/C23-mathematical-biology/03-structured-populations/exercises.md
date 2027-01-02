---
title: Exercises
---

::: exercise exr:popm-graph-matrix {level=1}
Take the projection matrix
$$ A = \begin{pmatrix} 0 & 0 & 4 \\ 0.5 & 0.2 & 0 \\ 0 & 0.3 & 0.8 \end{pmatrix} . $$

1. Draw its life cycle graph and list the arrows.
2. Show that $A$ is irreducible and primitive.
3. Put $a_{13} = 0$. Is the new matrix irreducible?
:::

::: exercise exr:popm-leslie-r0 {level=1}
Take the Leslie matrix with $f = (0, 2, 3)$, $s_1 = 0.5$ and $s_2 = 0.4$.

1. Find $\ell$ and $R_0 = \sum_i \ell_i f_i$. On which side of 1 does $\lambda$ lie?
2. Write @eq:popm-euler-lotka as a cubic equation for $\lambda$, find $\lambda$ to four digits, and check the order of @thm:popm-r0.
3. Keep $f_3 = 3$. Which $f_2$ gives $\lambda = 1$?
:::

::: exercise exr:popm-primitive-test {level=1}
Let all $s_i > 0$. Is the Leslie matrix primitive for these fertilities?

1. $f = (0, 1, 0, 2)$.
2. $f = (0, 0, 1, 0, 1)$.
3. $f = (0, 0, 0, 1, 0, 1)$.
4. In part 1, show that $-\lambda$ is also an eigenvalue.
:::

::: exercise exr:popm-single-age {level=2}
Let $L$ be a Leslie matrix with all $s_i > 0$, $f_m > 0$ and $f_i = 0$ for $i < m$, and let $R_0 = \ell_m f_m$.

1. Show that $L^m = R_0 I$.
2. Show that the eigenvalues of $L$ are the numbers $\lambda \zeta$ with $\lambda = R_0^{1/m}$ and $\zeta^m = 1$.
3. Let $m \ge 2$ and $n(0) = e_1$. Show that $\lambda^{-t} n(t)$ has no limit, and that its averages over $t = 0, \dots, T - 1$ tend to $w / m$. Compare with @cor:popm-leslie-vectors.
:::

::: exercise exr:popm-stage-elasticities {level=2}
Let $A \ge 0$ be a $2 \times 2$ matrix with $a_{12} a_{21} > 0$, and let $e_{ij}$ be the elasticities of $\lambda = \rho(A)$.

1. Show that $e_{12} = e_{21}$. Use the second row of $A w = \lambda w$ and the second column of $v^{\mathsf T} A = \lambda v^{\mathsf T}$.
2. Find the four elasticities for the Leslie matrix with $f = (1, 2)$ and $s_1 = 1/2$.
:::

::: exercise exr:popm-constant-rates {level=2}
Let $\ell(a) = e^{-\mu a}$ and $f(a) = \beta$ with $\beta, \mu > 0$. Let $n_0 \ge 0$ be integrable, with $N_0 = \int_0^\infty n_0$.

1. Find $\psi$, its interval $I$, the root $r$ and $\kappa$.
2. Show that $G(t) = \beta N_0 e^{-\mu t}$.
3. Show that $B(t) = \beta N_0 e^{rt}$ solves @eq:popm-lotka-renewal. Why is it the only locally bounded solution, and what is $c^*$?
:::

::: exercise exr:popm-variance-loss {level=2}
Let $\lambda$ be a random variable with values in $[a, b]$, where $a > 0$, and let $m = \mathbb{E} \lambda$.

1. Show that $\operatorname{Var} \lambda / (2 b^2) \le \ln m - \mathbb{E} \ln \lambda \le \operatorname{Var} \lambda / (2 a^2)$.
2. Check these bounds for @ex:popm-good-bad.
:::

::: exercise exr:popm-entropy-discrete {level=3}
Let $A \ge 0$ be irreducible, with $\lambda = \rho(A)$ and Perron vectors $w, v > 0$ with $\sum_i v_i w_i = 1$. Let $n(t + 1) = A n(t)$, $u_i(t) = \lambda^{-t} n_i(t) / w_i$ and $\mathcal{H}(t) = \sum_i v_i w_i H(u_i(t))$, where $H$ is convex on an interval $J$ that holds all $u_i(0)$.

1. Show that $u_i(t + 1) = \sum_j \pi_{ij} u_j(t)$ with $\pi_{ij} = a_{ij} w_j / (\lambda w_i)$. Show that each row of $\pi$ has the sum 1, and that $\sum_i v_i w_i \pi_{ij} = v_j w_j$.
2. Show that all $u_i(t) \in J$ and that $\mathcal{H}(t + 1) \le \mathcal{H}(t)$.
3. For the beetle @eq:popm-beetle and $H(x) = x^2$, show that $\mathcal{H}$ is constant.
:::

::: exercise exr:popm-seed-bad-year {level=3}
In @eq:popm-seed-bank let $\sigma > 0$, and let $Y = y > 0$ with probability $1 - p$ and $Y = 0$ with probability $p \in (0, 1)$.

1. Show that $\Lambda(1) = -\infty$, and compare with part 3 of @prop:popm-seed-bank.
2. Let $(1 - p) y > \sigma$. Show that $\Lambda$ is largest at $g^* = 1 - p - p \sigma / (y - \sigma)$, and that $0 < g^* < 1$.
3. Let $(1 - p) y \le \sigma$. Show that $g = 0$ is best.
4. Find $g^*$ and $\Lambda(g^*)$ for $p = 1/3$, $y = 3$ and $\sigma = 1$. What is the limit of $g^*$ as $\sigma \to 0$?
:::

::: exercise exr:popm-lean {level=2 lean=true}
Prove in Lean, with Mathlib, that the beetle matrix $L$ of @eq:popm-beetle, with entries in $\mathbb{Q}$, satisfies $L^3 = 1$. Explain why this gives $n(t + 3) = n(t)$ for every start.
:::

## Talk about it

- The turtle model of @sec:popm-sensitivity points to the large juveniles and not to the eggs. What else would you want to know before you move the money of a protection program?
- No real population grows by a fixed factor for a hundred years. Over how many years would you trust a Leslie matrix that comes from field data?
- In @ex:popm-good-bad the mean grows while almost every path dies out. Which of the two numbers would you give to the manager of a fish stock, and why?
