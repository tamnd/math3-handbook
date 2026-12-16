---
title: The oscillation theorem
---

The angle of the last section increases from $0$ to infinity as $\lambda$ runs over $\mathbb{R}$. Each level $\beta + (k - 1)\pi$ is crossed exactly once, and each crossing is an eigenvalue. This gives the existence of the eigenvalues, their order, and the number of zeros of each eigenfunction, all at once.

## Eigenvalues and zeros

::: theorem thm:strm-oscillation (Sturm oscillation theorem)
A regular Sturm-Liouville problem has infinitely many eigenvalues. They are real and simple and form a sequence
$$ \lambda_1 < \lambda_2 < \lambda_3 < \cdots , \qquad \lambda_k \to \infty . $$
The eigenvalue $\lambda_k$ is the only solution of $\theta(b, \lambda) = \beta + (k - 1)\pi$, and each eigenfunction for $\lambda_k$ has exactly $k - 1$ zeros in the open interval $(a, b)$.
:::

::: proof
By @eq:strm-eigen-angle, $\lambda$ is an eigenvalue exactly when $\theta(b, \lambda) = \beta + j\pi$ for an integer $j \ge 0$. By @prop:strm-pruefer-monotone the function $\lambda \mapsto \theta(b, \lambda)$ is continuous and strictly increasing, with the limits $0$ and $\infty$. The levels $\beta + (k - 1)\pi$ with $k \ge 1$ are positive, so by the intermediate value theorem each of them is taken at exactly one $\lambda_k$, and $\lambda_1 < \lambda_2 < \cdots$ since the levels increase. The $\lambda_k$ are not bounded, since $\theta(b, \cdot)$ is finite at each $\lambda$. There are no other real eigenvalues, and by @thm:strm-real-orthogonal there are no complex ones. They are simple by @prop:strm-simple.

Let $y$ be the eigenfunction for $\lambda_k$ with the angle $\theta = \theta(\cdot, \lambda_k)$. Its zeros in $(a, b)$ are the points $t$ with $\theta(t) = j\pi$ for an integer $j$. The angle starts at $\alpha < \pi$, it passes each level $j\pi$ at most once and only upward, and it ends at $\theta(b) = \beta + (k - 1)\pi$. Since $0 < \beta \le \pi$, we have $(k - 1)\pi < \theta(b) \le k\pi$. So $\theta$ passes the levels $\pi, 2\pi, \dots, (k - 1)\pi$ inside $(a, b)$ and no others: it does not pass $0$ after $a$, and it reaches $k\pi$ only if $\beta = \pi$, and then at $t = b$. Each eigenfunction for $\lambda_k$ is a multiple of $y$, with the same zeros.
:::

The theorem names the eigenvalues by their eigenfunctions: the first eigenfunction has no zero inside, the second one has one zero, and so on. The first eigenfunction does not change its sign, and it is the shape of the lowest mode. This counting is the content of Sturm's paper of 1836, which found it with the comparison theorem. The proof here, through the angle, is Prüfer's.

@fig:strm-eigenfunctions shows the theorem for a ring-shaped drum. A membrane between the circles of radius $1$ and $2$, fixed on both, has radial modes $y(r)$ with $(r y')' + \lambda r y = 0$ and $y(1) = y(2) = 0$. In $t = r - 1$ this is the problem
$$ -\big( (1 + t) y' \big)' = \lambda (1 + t) y , \qquad y(0) = y(1) = 0 , $$
with $p = w = 1 + t$ and $q = 0$. The solutions are combinations of $J_0(\sqrt{\lambda} r)$ and $Y_0(\sqrt{\lambda} r)$ from Chapter 6, and no formula for the eigenvalues is known. @alg:strm-pruefer-shoot gives $\lambda_1 = 9.7533$, $\lambda_2 = 39.3560$, $\lambda_3 = 88.7026$ and $\lambda_4 = 157.7894$.

::: figure fig:strm-eigenfunctions {fig=n4-strm-eigenfunctions width=1.0}
The first four eigenfunctions of $-((1 + t) y')' = \lambda (1 + t) y$ on $[0, 1]$ with $y(0) = y(1) = 0$, the radial modes of a ring between the radii $1$ and $2$, for $k = 1$ (solid), $2$ (dashed), $3$ (dotted) and $4$ (dash-dotted). They have the weighted norm $1$, and the $k$-th one has $k - 1$ zeros inside the interval. Their eigenvalues are $9.7533$, $39.3560$, $88.7026$ and $157.7894$.
:::

The eigenvalues are close to those of the string, $(k\pi)^2 = 9.8696, 39.4784, 88.8264, 157.9137$. The differences are $-0.116$, $-0.122$, $-0.124$, $-0.124$, and they tend to $-\frac18$. The reason is the substitution $u = \sqrt{1 + t} \, y$, the same one that gave @eq:frob-bessel-normal. It turns the equation into
$$ -u'' - \frac{1}{4 (1 + t)^2} \, u = \lambda u , \qquad u(0) = u(1) = 0 . $$
This is the string with a small potential $q = -\frac{1}{4 (1 + t)^2}$. For large $k$ the eigenfunction is close to $\sqrt2 \sin k\pi t$, and the eigenvalue shifts by about the mean of the potential, $-\frac14 \int_0^1 \frac{dt}{(1 + t)^2} = -\frac18$.

## Growth of the eigenvalues

How fast do the eigenvalues grow? For the string of length $\ell$, $\lambda_k = (k\pi / \ell)^2$. For a general problem the length must be measured in the right way. With the new variable $s = \int_a^t \sqrt{w / p} \, d\tau$ and a new function $u = (p w)^{1/4} y$, the equation takes the form $-u_{ss} + \tilde q \, u = \lambda u$ on an interval of length
$$ \ell = \int_a^b \sqrt{\frac{w(t)}{p(t)}} \, dt , $$
when $p$ and $w$ are of class $C^2$. This is the Liouville transformation of @exr:strm-liouville. The comparison of the angle with those of the constant coefficient equations $u'' + (\lambda \pm C) u = 0$, where $C$ bounds $|\tilde q|$, then shows that $\sqrt{\lambda_k}$ differs from $k \pi / \ell$ by a bounded amount. So
$$ \lambda_k = \Big( \frac{k \pi}{\ell} \Big)^2 \big( 1 + O(1/k) \big) , \qquad k \to \infty . $$ {#eq:strm-weyl}
This is the one-dimensional case of the law of Weyl, which N9 proves for the Laplacian of a domain. For @ex:strm-euler it gives $\ell = \int_0^1 \frac{dt}{1 + t} = \ln 2$, and the exact eigenvalues are $(k\pi / \ln 2)^2 + \frac14$. For the ring, $\ell = 1$.

@fig:strm-weyl tests the law on a problem with all three coefficients and a condition of the third kind:
$$ -\big( (1 + t) y' \big)' + t \, y = \lambda y , \qquad y(0) = 0 , \quad y'(1) + y(1) = 0 . $$
Here $\ell = \int_0^1 (1 + t)^{-1/2} \, dt = 2 (\sqrt2 - 1) = 0.8284$, and the condition at $t = 1$ is $\cos\beta \, y(1) - 2 \sin\beta \, y'(1) = 0$ with $\cot\beta = -2$. The first eigenvalues are $6.6374$, $35.7098$, $93.2728$, $179.5706$ and $294.6239$. The right panel shows the next term of the law. The deviation $\ell \sqrt{\lambda_k} / \pi - k$ tends to $-\frac12$, not to $0$. For large $\lambda$ the derivative $y'(1)$ is of the size $\sqrt{\lambda}$ times $y$, so the term $y(1)$ in the condition matters less and less. The condition acts like $y'(1) = 0$, and for the string with $y(0) = 0$ and $y'(\ell) = 0$ the eigenvalues are $\big( (k - \frac12) \pi / \ell \big)^2$.

::: figure fig:strm-weyl {fig=n4-strm-weyl width=1.0}
The eigenvalues of $-((1 + t) y')' + t y = \lambda y$ on $[0, 1]$ with $y(0) = 0$ and $y'(1) + y(1) = 0$. Left: $\lambda_k$ for $k = 1, \dots, 12$ (dots) and the term $(k \pi / \ell)^2$ of the law @eq:strm-weyl (dashed), with $\ell = 2(\sqrt2 - 1)$. Right: the deviation $\ell \sqrt{\lambda_k} / \pi - k$, which goes from $-0.32$ at $k = 1$ toward $-\frac12$ (dashed). It is $-0.490$ at $k = 12$.
:::

## Two consequences

The first eigenfunction has no zero in $(a, b)$, and every other eigenfunction has one. This gives a test for the lowest eigenvalue: if $\lambda$ has an eigenfunction without zeros in $(a, b)$, then $\lambda = \lambda_1$. For the problems with $q \ge 0$, $\alpha \in [0, \frac{\pi}{2}]$ and $\beta \in [\frac{\pi}{2}, \pi]$ all eigenvalues are at least $0$, as @exr:strm-lower-bound shows. With the oscillation theorem this tells where the eigenvalues lie on the line.

The zeros of consecutive eigenfunctions interlace: between two consecutive zeros of $y_k$ lies a zero of $y_{k + 1}$. For Dirichlet conditions the ends $a$ and $b$ count as zeros here. This follows from @thm:strm-comparison, since $y_{k+1}$ solves the equation with the larger coefficient $\lambda_{k+1} w - q$. @exr:strm-interlace-modes asks for the details, and @fig:strm-eigenfunctions shows the pattern.

::: check chk:strm-oscillation
1. How many zeros in $(0, 1)$ has the fifth eigenfunction of the ring problem?
2. Compute $\ell$ for $-y'' = \lambda (1 + t)^2 y$ on $[0, 1]$ with $y(0) = y(1) = 0$, and predict $\lambda_{10}$ from @eq:strm-weyl.
3. A regular problem has an eigenfunction with exactly two zeros in $(a, b)$. Which eigenvalue does it belong to?
:::
