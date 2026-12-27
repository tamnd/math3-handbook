---
title: Exercises
---

::: exercise exr:opol-first-three {level=1}
Compute $p_0$, $p_1$ and $p_2$ for the measure $dx$ on $[0, 1]$.
:::

::: exercise exr:opol-two-nodes {level=1}
Find the Gauss rule with two nodes for $dx$ on $[-1, 1]$. Write its error for a function $f$ with four continuous derivatives.
:::

::: exercise exr:opol-symmetric {level=1}
Let $\mu$ be symmetric: $\mu(-S) = \mu(S)$ for all Borel sets $S$. Show that $p_n(-x) = (-1)^n p_n(x)$ and that all $b_n$ are 0. Conversely, let all $b_n$ be 0. Show that $p_n(-x) = (-1)^n p_n(x)$.
:::

::: exercise exr:opol-semicircle {level=1}
Let $d\mu = \frac2\pi \sqrt{1 - x^2} \, dx$ on $[-1, 1]$. Show that $p_n(\cos\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$, and find $a_n$ and $b_n$.
:::

::: exercise exr:opol-least-norm {level=2}
1. Show that among all polynomials of degree $n$ with the first coefficient 1, the polynomial $p_n/\kappa_n$ has the least norm in $L^2(\mu)$, and only this one. What is the norm?
2. What is the least value of $\int_{-1}^1 (x^3 + bx^2 + cx + d)^2 \, dx$?
:::

::: exercise exr:opol-quasi {level=2}
Let $n \ge 1$ and let $c$ be real. Show that $p_{n+1} + c \, p_n$ has $n + 1$ different real zeros, and that at most one of them lies outside the smallest interval that contains the support of $\mu$.
:::

::: exercise exr:opol-determinant {level=2}
Let $D_0 = 1$ and let $D_n$ be the determinant of the matrix $(s_{i+j})_{0 \le i, j \le n-1}$ of moments. Show that $D_n > 0$ and
$$ p_n(x) = \frac{1}{\sqrt{D_n D_{n+1}}} \det \begin{pmatrix} s_0 & s_1 & \cdots & s_n \\ s_1 & s_2 & \cdots & s_{n+1} \\ \vdots & \vdots & & \vdots \\ s_{n-1} & s_n & \cdots & s_{2n-1} \\ 1 & x & \cdots & x^n \end{pmatrix} . $$
Find $\kappa_n$ and $a_n^2$ from the numbers $D_n$.
:::

::: exercise exr:opol-chebyshev-weights {level=2}
Show that for the measure $(1 - x^2)^{-1/2} \, dx$ on $(-1, 1)$ the Gauss rule with $n$ nodes is
$$ \int_{-1}^1 \frac{f(x)}{\sqrt{1 - x^2}} \, dx \approx \frac\pi n \sum_{k=1}^n f \Big( \cos \frac{(2k - 1)\pi}{2n} \Big) . $$
All weights are equal.
:::

::: exercise exr:opol-laguerre-derivative {level=2}
Show that $\frac{d}{dx} L_n^{(\alpha)}(x) = -L_{n-1}^{(\alpha+1)}(x)$ for $n \ge 1$ and $\alpha > -1$.
:::

::: exercise exr:opol-hermite-laguerre {level=2}
Show that $H_{2n}(x) = (-1)^n \, 2^{2n} \, n! \; L_n^{(-1/2)}(x^2)$. Find a formula of the same kind for $H_{2n+1}$.
:::

::: exercise exr:opol-radau {level=2}
We look for a rule for $\int_{-1}^1 f \, dx$ with the node $-1$ and $n$ more nodes that is exact for all polynomials of degree at most $2n$.

1. Show that there is one, that the $n$ nodes are the zeros of $P_n^{(0,1)}$, and that all weights are positive.
2. Find the rule for $n = 1$.
:::

::: exercise exr:opol-lambda-end {level=2}
1. Show that $\lambda_n(1) = \frac{2}{n^2}$ for the Legendre weight.
2. Conclude that $|p(1)|^2 \le \frac{n^2}{2} \int_{-1}^1 |p|^2 \, dx$ for each polynomial $p$ of a degree less than $n$. When does equality hold?
:::

::: exercise exr:opol-quarter {level=2}
Show that the weights $e^{-x^{1/4}}$ and $e^{-x^{1/4}} (1 - \sin x^{1/4})$ on $(0, \infty)$ have the same moments $s_n$ for all $n \ge 0$. Are the polynomials dense in $L^2((0, \infty), e^{-x^{1/4}} dx)$?
:::

::: exercise exr:opol-turan {level=3}
Prove the inequality of Turán: $P_n(x)^2 \ge P_{n-1}(x) \, P_{n+1}(x)$ for $n \ge 1$ and $-1 \le x \le 1$, with equality only at $x = \pm 1$.

Hint: use @eq:opol-gen-legendre to express $P_{n-1}$ and $P_{n+1}$ by $x$, $P_n$ and $P_n'$. Then divide the difference by $1 - x^2$ and study its derivative.
:::

::: exercise exr:opol-bochner {level=3}
Let $\mu$ be a measure as in @sec:opol-recurrence, with the orthonormal polynomials $p_n$. Let $A$, $B$ and $C$ be real functions on $\mathbb{R}$ such that $A$ is not the zero function, and let $D y = A y'' + B y' + C y$. Suppose that for each $n \ge 0$ there is a number $\nu_n$ with $D p_n = \nu_n \, p_n$. Show that after an affine change of $x$ the $p_n$ are, up to constant factors, the Hermite polynomials, the polynomials $L_n^{(\alpha)}$ with some $\alpha > -1$, or the polynomials $P_n^{(\alpha,\beta)}$ with some $\alpha, \beta > -1$.

Hint: show that $A$, $B$ and $C$ are polynomials of degree at most 2, 1 and 0. Then show that $A$ and $B$ determine all quotients $s_n/s_0$.
:::

::: exercise exr:opol-zeros-decrease {level=3}
Let $\beta > -1$ be fixed, and let $x_1(\alpha) < \dots < x_n(\alpha)$ be the zeros of $P_n^{(\alpha,\beta)}$. Show that each $x_k(\alpha)$ is a strictly decreasing function of $\alpha \in (-1, \infty)$.

Hint: the polynomial $P_n^{(\alpha,\beta)}(x)/(x - x_k(\alpha))$ has the degree $n - 1$. Write the orthogonality for $\alpha$ near a fixed number $\alpha_0$, and take the derivative at $\alpha_0$. Then use the Gauss rule.
:::

::: exercise exr:opol-carleman {level=4 source=simon1998}
Let $b_n \in \mathbb{R}$ and $a_n > 0$ with $\sum_{n=1}^\infty \frac{1}{a_n} = \infty$. Show that the measure of @thm:opol-favard is unique. This is a theorem of Carleman.

Hint: let $\mu$ and $\nu$ be two such measures, and let $m_\mu(z) = \int \frac{d\mu(x)}{x - z}$ for $z \notin \mathbb{R}$. If $m_\mu(z) \ne m_\nu(z)$, show that $\sum |p_n(z)|^2 < \infty$. Then use @eq:opol-cd for $z$ and $\overline z$.
:::

::: exercise exr:opol-freud {level=2 compute=true}
Let $d\mu = e^{-x^4} \, dx$ on $\mathbb{R}$.

1. Show that $4 a_n^2 (a_{n-1}^2 + a_n^2 + a_{n+1}^2) = n$ for $n \ge 1$, where $a_0$ means 0.
2. Compute $a_1^2$ from two gamma functions, then $a_2^2, \dots, a_4^2$, and find the nodes and the weights of the Gauss rule with 5 nodes.
3. Continue with the formula of part 1 to $n = 30$ in double precision. What happens?
:::

::: exercise exr:opol-lean {level=2 lean=true}
Let $p_0 = 1$, $p_1 = x - b_0$, and $p_{n+2} = (x - b_{n+1}) \, p_{n+1} - c_{n+1} \, p_n$ with real numbers $b_n$ and $c_n$. Prove in Lean that $p_n$ has the degree $n$ and the first coefficient 1. Use the type `ℝ[X]` and the predicate `Polynomial.Monic`.
:::

## Talk about it

- A Gauss rule with $n$ nodes knows $2n$ moments of the measure, and nothing else. For which questions about a measure is this enough, and for which is it not?
- You get a table of values of a function at equally spaced points. Nobody can measure it again. What can you still use from this chapter?
- The zeros of $p_n$ avoid each other: they are never double, and for the Legendre weight they are almost equally spaced in the angle. Compare them with $n$ points that somebody chooses at random. Which of the two sets is better for an integral, and why?
