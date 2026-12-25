---
title: Cauchy's estimates and Liouville's theorem
---

The coefficient formula @eq:cif-coefficients, together with the length estimate of Chapter 3, bounds the derivatives of a holomorphic function at a point by its size on a circle. The bound is strong enough to show that an entire function cannot stay bounded unless it is constant.

## The estimates

::: theorem thm:cif-estimates (Cauchy's estimates)
Let $f$ be holomorphic on an open set that contains $\bar D(a, r)$, and let $M_r$ be the largest value of $|f|$ on $C(a, r)$. Then for each $n \ge 0$,
$$ |f^{(n)}(a)| \le \frac{n! \, M_r}{r^n} , \qquad |a_n| \le \frac{M_r}{r^n} . $$ {#eq:cif-estimates}
:::

::: proof
On the circle, $|f(\zeta)/(\zeta - a)^{n + 1}| \le M_r / r^{n + 1}$, and the circle has the length $2\pi r$. The length estimate @eq:cint-estimate applied to @eq:cif-coefficients gives $|a_n| \le \frac{1}{2\pi} \cdot 2\pi r \cdot M_r / r^{n + 1} = M_r / r^n$. Multiply by $n!$.
:::

::: lean thm:cif-estimates
:::

These bounds are **Cauchy's estimates**. They say that the Taylor coefficients of a function that is bounded by $M$ on a disc of radius $r$ fall at least as fast as $M r^{-n}$. A real function can be small on an interval and still have huge derivatives: $\varepsilon \sin(x/\varepsilon^2)$ is at most $\varepsilon$ in size, but its derivative at $0$ is $1/\varepsilon$. For holomorphic functions this cannot happen.

::: example ex:cif-estimates (Estimates for $e^z$)
For $f = e^z$ and $a = 0$, the maximum of $|e^z| = e^{\operatorname{Re} z}$ on $C(0, r)$ is $e^r$. So @eq:cif-estimates gives $1/n! = |a_n| \le e^r / r^n$ for each $r > 0$. The right side is smallest at $r = n$, where it is $e^n / n^n$. This is a lower bound $n! \ge n^n e^{-n}$, a weak form of Stirling's formula that is correct up to a factor of order $\sqrt n$.
:::

## Liouville's theorem

Apply the estimate for $n = 1$ to a bounded entire function. The bound $M$ is the same on every circle, and the radius can be as large as we like. @fig:cif-liouville shows the bound $M/R$ on three circles.

::: figure fig:cif-liouville {fig=n5-cif-liouville width=1}
(a) Circles of radius $1$, $2$ and $3$ about a point $a$. (b) If $|f| \le M$ on $\mathbb{C}$, the circle of radius $R$ gives $|f'(a)| \le M/R$. The graph shows this bound for $M = 1$, with the values $1$, $1/2$ and $1/3$ marked. It tends to $0$ as $R$ grows, so $f'(a) = 0$.
:::

::: theorem thm:cif-liouville (Liouville's theorem)
A bounded entire function is constant.
:::

::: proof
Let $|f(z)| \le M$ for all $z$. For each $a$ and each $R > 0$, @eq:cif-estimates with $n = 1$ gives $|f'(a)| \le M/R$. Let $R \to \infty$: then $f'(a) = 0$. So $f' = 0$ on $\mathbb{C}$, and $f$ is constant by @thm:hol-zero-derivative.
:::

::: lean thm:cif-liouville
:::

This is **Liouville's theorem**. It fails for real functions: $\sin x$ and $1/(1 + x^2)$ are bounded on $\mathbb{R}$ and have derivatives of all orders. In the complex plane $|\sin(iy)| = \sinh |y|$ is unbounded, and $1/(1 + z^2)$ is not entire. A bounded nonconstant function on $\mathbb{R}$ cannot have a holomorphic extension to all of $\mathbb{C}$.

The same proof with larger $n$ shows that an entire function of polynomial growth is a polynomial.

::: proposition prop:cif-polynomial-growth (Entire functions of polynomial growth)
Let $f$ be entire, and suppose there are constants $A$, $B$ and an integer $N \ge 0$ with $|f(z)| \le A + B |z|^N$ for all $z$. Then $f$ is a polynomial of degree at most $N$.
:::

::: proof
By @thm:cif-analytic, $f(z) = \sum_n a_n z^n$ on all of $\mathbb{C}$. For $n > N$, the estimate on $C(0, R)$ gives $|a_n| \le (A + B R^N)/R^n$, which tends to $0$ as $R \to \infty$. So $a_n = 0$ for $n > N$.
:::

::: lean prop:cif-polynomial-growth
:::

## The fundamental theorem of algebra

S23 states that every polynomial of degree at least $1$ has a complex root, the fundamental theorem of algebra. Liouville's theorem gives a short proof, which we call **Liouville's proof of the fundamental theorem** to tell it apart from the statement.

::: theorem thm:cif-fta (Fundamental theorem of algebra)
Each polynomial $p(z) = c_n z^n + \dots + c_1 z + c_0$ with complex coefficients, $n \ge 1$ and $c_n \neq 0$ has a root in $\mathbb{C}$. So $p(z) = c_n (z - z_1) \cdots (z - z_n)$ for some $z_1, \dots, z_n \in \mathbb{C}$.
:::

::: proof
Suppose that $p$ has no root. Then $f = 1/p$ is entire. For $|z| \ge 1$,
$$ |p(z)| \ge |c_n| |z|^n - \big( |c_{n-1}| + \dots + |c_0| \big) |z|^{n-1} = |z|^{n-1} \big( |c_n| |z| - S \big) , $$
with $S = |c_{n-1}| + \dots + |c_0|$. So $|p(z)| \ge |c_n| |z|^n / 2$ when $|z| \ge R = \max(1, 2S/|c_n|)$, and there $|f(z)| \le 2/|c_n|$. On the compact disc $\bar D(0, R)$ the continuous function $f$ is bounded as well (@thm:mcont-extreme-value). So $f$ is a bounded entire function, and it is constant by @thm:cif-liouville. Then $p$ is constant, which contradicts $n \ge 1$ and $c_n \neq 0$.

For the factorization, let $z_1$ be a root. Division by $z - z_1$ gives $p(z) = (z - z_1) q(z)$ with $q$ of degree $n - 1$ and the same leading coefficient. Induction on $n$ finishes the proof.
:::

::: lean thm:cif-fta
:::

The proof shows the size of $p$ at infinity and nothing about where the roots are. Chapter 7 counts the roots inside a curve with the argument principle and finds them with Rouché's theorem.

::: check chk:cif-liouville
1. Let $f$ be holomorphic on a neighbourhood of $\bar D(0, 2)$ with $|f| \le 5$ on $C(0, 2)$. Bound $|f'(0)|$, $|f''(0)|$ and $|f^{(10)}(0)|$.
2. Let $f$ be entire with $|f(z)| \le 3 + |z|^2$. What can $f$ be? Give two examples.
3. Let $f$ be entire with $|f(z)| \ge 1$ for all $z$. Show that $f$ is constant.
:::
