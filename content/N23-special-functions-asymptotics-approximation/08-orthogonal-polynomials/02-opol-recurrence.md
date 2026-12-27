---
title: A measure and its recurrence
---

## Orthonormal polynomials

In this chapter $\mu$ is a positive Borel measure on $\mathbb{R}$ with two properties.

1. All moments $s_n = \int x^n \, d\mu(x)$, $n \ge 0$, are finite. This means that $\int |x|^n \, d\mu < \infty$ for all $n$.
2. The support of $\mu$ is an infinite set.

The *support* is the set of the points $x$ such that $\mu((x - \delta, x + \delta)) > 0$ for each $\delta > 0$. It is closed, and its complement has the measure 0, because the complement is a union of countably many intervals with rational end points and measure 0. A measure $w(x) \, dx$ with a weight $w \ge 0$ is the main example. A sum of point masses at infinitely many points is allowed too.

We use the inner product $\langle f, g \rangle = \int \overline{f} \, g \, d\mu$ of $L^2(\mu)$. All polynomials are in this space. No polynomial except 0 has the norm 0. For let $\int |p|^2 \, d\mu = 0$. Then $p = 0$ almost everywhere (@prop:lint-zero-ae). If $p(x) \ne 0$ at a point $x$ of the support, then $p \ne 0$ on a small interval around $x$. This interval has a positive measure, which is a contradiction. So $p$ vanishes on the support, and a polynomial with infinitely many zeros is 0.

::: definition def:opol-orthonormal (Orthonormal polynomials) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
The **orthonormal polynomials of a measure** $\mu$ are the polynomials $p_0, p_1, p_2, \dots$ such that $p_n$ has the degree $n$ with a first coefficient $\kappa_n > 0$, and
$$ \int p_m \, p_n \, d\mu = \begin{cases} 1 & \text{if } m = n , \\ 0 & \text{if } m \ne n . \end{cases} $$ {#eq:opol-orthonormal}
The first coefficient is the coefficient of $x^n$. We put $p_{-1} = 0$.
:::

The next theorem says that they exist and that they are unique. If we know $p_0, \dots, p_{n}$, then they form a basis of the space of the polynomials of degree at most $n$. So @eq:opol-orthonormal says that $p_n$ is orthogonal to all polynomials of a degree less than $n$. We use this all the time.

::: theorem thm:opol-recurrence (The recurrence) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
The measure $\mu$ has exactly one sequence of orthonormal polynomials, and their coefficients are real. With
$$ a_n = \frac{\kappa_{n-1}}{\kappa_n} > 0 \quad (n \ge 1) , \qquad b_n = \int x \, p_n(x)^2 \, d\mu(x) \in \mathbb{R} \quad (n \ge 0) $$ {#eq:opol-ab}
they satisfy, for all $n \ge 0$,
$$ x \, p_n(x) = a_{n+1} \, p_{n+1}(x) + b_n \, p_n(x) + a_n \, p_{n-1}(x) . $$ {#eq:opol-recurrence}
For $n = 0$ the last term is 0, since $p_{-1} = 0$. The number $a_0$ is not defined.
:::

::: proof
*Existence.* We take $p_0 = \mu(\mathbb{R})^{-1/2}$. Let $p_0, \dots, p_{n-1}$ be found, with real coefficients. We subtract from $x^n$ its projection:
$$ \pi_n = x^n - \sum_{j=0}^{n-1} \langle p_j, x^n \rangle \, p_j . $$
The numbers $\langle p_j, x^n \rangle$ are real. The polynomial $\pi_n$ has the first coefficient 1, so its norm is not 0, and it is orthogonal to $p_0, \dots, p_{n-1}$. We put $p_n = \pi_n / \|\pi_n\|$. This is the process of @thm:gram-schmidt.

*Uniqueness.* Let $r_n$ be a second choice for the degree $n$. Both $p_n$ and $r_n$ are orthogonal to all polynomials of a lower degree. For a suitable constant $c > 0$ the difference $r_n - c \, p_n$ has a degree less than $n$. It is orthogonal to itself, so it is 0. Both norms are 1, so $c = 1$.

*The recurrence.* The polynomial $x p_n$ has the degree $n + 1$. So $x p_n = \sum_{j=0}^{n+1} c_j p_j$ with
$$ c_j = \int x \, p_n \, p_j \, d\mu . $$
For $j < n - 1$ the polynomial $x p_j$ has a degree less than $n$, so $c_j = 0$. Next, $c_n = b_n$ by definition. The first coefficients give $\kappa_n = c_{n+1} \kappa_{n+1}$, so $c_{n+1} = a_{n+1}$. This says that $\int x \, p_n \, p_{n+1} \, d\mu = a_{n+1}$ for all $n \ge 0$. With $n - 1$ in place of $n$ it gives $c_{n-1} = a_n$ for $n \ge 1$.
:::

The polynomials $\pi_n = p_n/\kappa_n$ have the first coefficient 1. For them the recurrence has the form
$$ \pi_{n+1}(x) = (x - b_n) \, \pi_n(x) - a_n^2 \, \pi_{n-1}(x) . $$ {#eq:opol-monic}
Here $n \ge 0$, and for $n = 0$ the last term is 0. From @eq:opol-ab we get $\kappa_n$ back: $\kappa_n = \kappa_0/(a_1 a_2 \cdots a_n)$ with $\kappa_0 = \mu(\mathbb{R})^{-1/2}$.

::: example ex:opol-legendre-recurrence (The Legendre weight)
Let $\mu$ be $dx$ on $[-1, 1]$. The Legendre polynomials $P_n$ are orthogonal, and $\int P_n^2 \, dx = \frac{2}{2n+1}$ (@eq:frob-legendre-norm). So $p_n = \sqrt{n + \frac12} \; P_n$. By the formula of Rodrigues (@prop:frob-rodrigues) the first coefficient of $P_n$ is $\frac{(2n)!}{2^n n!^2}$. The quotient $\kappa_{n-1}/\kappa_n$ is
$$ a_n = \sqrt{\frac{2n-1}{2n+1}} \cdot \frac{n}{2n - 1} = \frac{n}{\sqrt{4n^2 - 1}} , \qquad b_n = 0 . $$ {#eq:opol-legendre-ab}
Here $b_n = 0$ because $x \, p_n(x)^2$ is odd. The first numbers are $a_1 = \frac{1}{\sqrt3} = 0.5773502692$ and $a_2 = \frac{2}{\sqrt{15}} = 0.5163977795$, and $a_n \to \frac12$.
:::

::: example ex:opol-chebyshev (The weight of Chebyshev)
Let $d\mu = \frac{dx}{\pi \sqrt{1 - x^2}}$ on $(-1, 1)$, so that $\mu(\mathbb{R}) = 1$. We substitute $x = \cos\theta$ and get $\int f \, d\mu = \frac1\pi \int_0^\pi f(\cos\theta) \, d\theta$. The [[chebyshev-polynomial|Chebyshev polynomials]] have $T_n(\cos\theta) = \cos n\theta$. So $p_0 = 1$ and $p_n = \sqrt2 \, T_n$ for $n \ge 1$. From
$$ \cos\theta \cos n\theta = \tfrac12 \cos((n+1)\theta) + \tfrac12 \cos((n-1)\theta) $$
we read the recurrence: $x p_1 = \frac12 p_2 + \frac{1}{\sqrt2} p_0$, and $x p_n = \frac12 p_{n+1} + \frac12 p_{n-1}$ for $n \ge 2$. So $a_1 = \frac{1}{\sqrt2}$, $a_n = \frac12$ for $n \ge 2$, and all $b_n$ are 0.
:::

## The formula of Christoffel and Darboux

The recurrence is a second order difference equation in $n$, with $x$ as a parameter. Two solutions for different parameters give a sum that telescopes.

::: theorem thm:opol-christoffel-darboux (The formula of Christoffel and Darboux) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
Let $n \ge 0$. For all complex $x \ne y$
$$ \sum_{j=0}^n p_j(x) \, p_j(y) = a_{n+1} \, \frac{p_{n+1}(x) \, p_n(y) - p_n(x) \, p_{n+1}(y)}{x - y} , $$ {#eq:opol-cd}
and for all complex $x$
$$ \sum_{j=0}^n p_j(x)^2 = a_{n+1} \, \big( p_{n+1}'(x) \, p_n(x) - p_n'(x) \, p_{n+1}(x) \big) . $$ {#eq:opol-cd-diagonal}
:::

::: proof
Let $W_0 = 0$ and $W_j = a_j \big( p_j(x) \, p_{j-1}(y) - p_{j-1}(x) \, p_j(y) \big)$ for $j \ge 1$. We multiply @eq:opol-recurrence for $p_j(x)$ by $p_j(y)$. We multiply the same recurrence for $p_j(y)$ by $p_j(x)$, and we subtract. The terms with $b_j$ cancel, and
$$ (x - y) \, p_j(x) \, p_j(y) = W_{j+1} - W_j \qquad (j \ge 0) . $$
The sum over $j = 0, \dots, n$ is $W_{n+1}$. This is @eq:opol-cd. For the second formula we write
$$ p_{n+1}(x) p_n(y) - p_n(x) p_{n+1}(y) = \big( p_{n+1}(x) - p_{n+1}(y) \big) p_n(y) - \big( p_n(x) - p_n(y) \big) p_{n+1}(y) , $$
divide by $x - y$ and let $y \to x$.
:::

This is the **Christoffel-Darboux formula**. The sum has a name and a meaning. For $n \ge 1$ let
$$ K_n(x, y) = \sum_{j=0}^{n-1} p_j(x) \, p_j(y) . $$ {#eq:opol-kernel}
If $p$ is a polynomial of a degree less than $n$, then $p = \sum_{j<n} \langle p_j, p \rangle \, p_j$. So
$$ \int K_n(x, y) \, p(y) \, d\mu(y) = p(x) . $$ {#eq:opol-reproducing}
The function $K_n$ is the kernel of the orthogonal projection of $L^2(\mu)$ onto the polynomials of a degree less than $n$. The formula says that $p_{n-1}$, $p_n$ and $a_n$ determine the whole kernel.

## The Christoffel function

How small can a polynomial be in $L^2(\mu)$ if it has the value 1 at a point $x$? The answer measures how much of $\mu$ is near $x$, seen with the resolution of the degree $n$.

::: proposition prop:opol-christoffel-function (The Christoffel function) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
Let $x \in \mathbb{R}$ and $n \ge 1$. Among the polynomials $p$ with complex coefficients, a degree less than $n$ and $p(x) = 1$, the least value of $\int |p|^2 \, d\mu$ is
$$ \lambda_n(x) = \frac{1}{\sum_{j=0}^{n-1} p_j(x)^2} = \frac{1}{K_n(x, x)} . $$ {#eq:opol-lambda}
Only the polynomial $p(t) = \lambda_n(x) \, K_n(x, t)$ has this value.
:::

::: proof
We have $K_n(x, x) \ge p_0^2 > 0$. Let $\lambda = 1/K_n(x, x)$, and let $p = \sum_{j<n} c_j \, p_j$ with $p(x) = \sum c_j \, p_j(x) = 1$. Then $\int |p|^2 \, d\mu = \sum |c_j|^2$, and
$$ 0 \le \sum_{j=0}^{n-1} |c_j - \lambda \, p_j(x)|^2 = \sum_{j=0}^{n-1} |c_j|^2 - 2\lambda \operatorname{Re} \sum_{j=0}^{n-1} c_j \, p_j(x) + \lambda^2 K_n(x, x) = \sum_{j=0}^{n-1} |c_j|^2 - \lambda . $$
So $\int |p|^2 \, d\mu \ge \lambda$, with equality if and only if $c_j = \lambda \, p_j(x)$ for all $j$. These coefficients give $p(t) = \lambda \, K_n(x, t)$, and this polynomial has $p(x) = 1$.
:::

The function $\lambda_n$ is the **Christoffel function** of $\mu$. It has two simple properties. If $n$ grows, more polynomials are allowed, so $\lambda_{n+1}(x) \le \lambda_n(x)$. And $\int |p|^2 \, d\mu \ge \mu(\{x\}) \, |p(x)|^2$, so $\lambda_n(x) \ge \mu(\{x\})$ for all $n$.

For the Legendre weight @fig:opol-christoffel shows $n \, \lambda_n(x)$. At $x = 0$ the values for $n = 5$, $10$ and $20$ are $2.844$, $3.302$ and $3.221$. They approach $\pi$. For $x$ in $(-1, 1)$ the limit is $\pi \sqrt{1 - x^2}$, and we get it in @sec:opol-asymptotics. At the end $x = 1$ the function is much smaller: $\lambda_n(1) = \frac{2}{n^2}$ (@exr:opol-lambda-end). So a polynomial of degree $n$ can have a peak at the end of the interval with a width of order $\frac{1}{n^2}$, and in the middle only one with a width of order $\frac1n$.

::: figure fig:opol-christoffel {fig=n23-opol-christoffel width=0.8}
The functions $n \, \lambda_n(x)$ for the Legendre weight and $n = 5$, $10$ and $20$, and the half ellipse $\pi \sqrt{1 - x^2}$ (dashed).
:::

::: check chk:opol-recurrence
1. What are $p_0$ and $b_0$ in terms of the moments $s_0$ and $s_1$?
2. Let $s > 0$ and $t \in \mathbb{R}$. We move the mass of $\mu$ with the map $x \mapsto sx + t$. How do $p_n$, $a_n$ and $b_n$ change?
3. What goes wrong in the definition of $p_n$ if the support of $\mu$ has exactly $N$ points?
:::
