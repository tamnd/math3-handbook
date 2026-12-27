---
title: A quadratic transformation and the arithmetic-geometric mean
---

## The transformation

The transformations of Pfaff and Euler hold for all parameters, and their variable is a fractional linear function of $z$. For special parameters there are more. A **quadratic transformation** is an identity between two hypergeometric functions in which the variable of one of them is a rational function of degree 2 in a variable of the other. There are many of them, and each requires a relation between $a$, $b$ and $c$. We prove one, for $c = 2b$.

::: theorem thm:hygf-quadratic (A quadratic transformation) {lean="none: Mathlib has no transformation of the hypergeometric function"}
Let $a, b \in \mathbb{C}$ with $2b \notin \{0, -1, -2, \dots\}$. For $|z| < 1$ the number $\frac{4z}{(1 + z)^2}$ is not in $[1, \infty)$, and
$$ F \Big( a, b; 2b; \frac{4z}{(1 + z)^2} \Big) = (1 + z)^{2a} \, F \big( a, a - b + \tfrac12; b + \tfrac12; z^2 \big) . $$ {#eq:hygf-quadratic}
:::

::: proof
Both sides are holomorphic for $|z| < 1$, and they are 1 at $z = 0$. We show that they satisfy the same differential equation, and that this equation has only one solution of this kind.

*The variable.* Let $x = \frac{4z}{(1 + z)^2}$ and $q = \frac{1 - z}{1 + z}$. Then $1 - x = q^2$. For $|z| < 1$ the real part of $q$ is positive. So $q^2$ is in the slit plane, and $x \notin [1, \infty)$.

*The equation for the right side.* Let $g(z) = F(a, a - b + \frac12; b + \frac12; z^2)$ and $\theta = z \frac{d}{dz}$. For the variable $z^2$ the operator is $\frac12 \theta$. We put this into @eq:hygf-ode-theta and multiply by 4:
$$ \theta (\theta + 2b - 1) \, g = z^2 (\theta + 2a)(\theta + 2a - 2b + 1) \, g . $$ {#eq:hygf-quadratic-ode}
If $g = \sum g_n z^n$ is any solution that is holomorphic at 0, then $n (n + 2b - 1) \, g_n = (n - 2 + 2a)(n - 1 + 2a - 2b) \, g_{n-2}$ for $n \ge 1$, with $g_{-1} = 0$. The factor $n (n + 2b - 1)$ is not 0. So $g_0$ determines all $g_n$, and there is only one solution with $g(0) = 1$.

*The equation for the left side.* Let $f(z) = F(a, b; 2b; x)$. From $\frac{x'}{x} = \frac1z - \frac{2}{1 + z}$ we get $\theta x = q x$, so $x \frac{d}{dx} = \frac1q \theta$. Also $\theta \frac1q = \frac{2z}{1 - z^2} \cdot \frac1q$. We multiply out @eq:hygf-ode-theta with $c = 2b$ and use $1 - x = q^2$ and $\frac xq = \frac{4z}{1 - z^2}$. After a multiplication by $1 - z^2$ the result is
$$ (1 - z^2) \, \theta^2 f + \big( (2b - 1)(1 + z^2) - 4az \big) \, \theta f - 4abz \, \frac{1 - z}{1 + z} \, f = 0 . $$
Now let $f = (1 + z)^{2a} h$. With $r = \frac{2az}{1 + z}$ we have $\theta f = (1 + z)^{2a} (\theta + r) h$ and $\theta r = \frac{2az}{(1 + z)^2}$. In the equation for $h$, the coefficient of $\theta h$ is
$$ 2r (1 - z^2) + (2b - 1)(1 + z^2) - 4az = (2b - 1) - (4a - 2b + 1) z^2 . $$
The coefficient of $h$ is
$$ (1 - z^2)(r^2 + \theta r) + \big( (2b - 1)(1 + z^2) - 4az \big) r - 4abz \, \frac{1 - z}{1 + z} = -2a (2a - 2b + 1) z^2 . $$
To check this, take the factor $\frac{2az}{1 + z}$ out of the left side. What is left is $(1 - z)(1 + 2az) + (2b - 1)(1 + z^2) - 4az - 2b (1 - z) = -(2a - 2b + 1) z (1 + z)$. So $h$ satisfies
$$ (1 - z^2) \, \theta^2 h + \big( (2b - 1) - (4a - 2b + 1) z^2 \big) \, \theta h - 2a (2a - 2b + 1) z^2 h = 0 , $$
and this is @eq:hygf-quadratic-ode. Since $h(0) = f(0) = 1$, we get $h = g$.
:::

## Landen's transformation

For $a = b = \frac12$ all three parameters on the right are again $\frac12, \frac12, 1$. So the transformation connects two values of the same function $K$.

::: corollary cor:hygf-landen (Landen's transformation) {lean="none: Mathlib has the arithmetic-geometric mean as NNReal.agm, but no elliptic integral"}
For $0 \le k < 1$,
$$ K \Big( \frac{2 \sqrt k}{1 + k} \Big) = (1 + k) \, K(k) . $$ {#eq:hygf-landen}
With $k' = \sqrt{1 - k^2}$ and the [[arithmetic-geometric-mean]] $M$ of @def:ell-agm,
$$ K(k) = \frac{\pi}{2 M(1, k')} . $$ {#eq:hygf-k-agm}
:::

::: proof
By @eq:hygf-members, $K(k) = \frac\pi2 F(\frac12, \frac12; 1; k^2)$. So @eq:hygf-landen is @eq:hygf-quadratic with $a = b = \frac12$ and $z = k$.

For $\alpha \ge \beta > 0$ let $I(\alpha, \beta) = \frac1\alpha K \big( \sqrt{1 - \beta^2/\alpha^2} \big)$. We show that $I$ does not change in a step of the arithmetic-geometric mean. Let $\alpha_1 = \frac{\alpha + \beta}{2}$, $\beta_1 = \sqrt{\alpha \beta}$ and $k = \frac{\alpha - \beta}{\alpha + \beta}$. Then
$$ 1 + k = \frac{\alpha}{\alpha_1} , \qquad \frac{2 \sqrt k}{1 + k} = \frac{\sqrt{\alpha^2 - \beta^2}}{\alpha} , \qquad k^2 = 1 - \frac{4 \alpha \beta}{(\alpha + \beta)^2} = 1 - \frac{\beta_1^2}{\alpha_1^2} . $$
So @eq:hygf-landen says $I(\alpha, \beta) = \frac{1 + k}{\alpha} K(k) = \frac{1}{\alpha_1} K(k) = I(\alpha_1, \beta_1)$. We repeat the step. The two sequences have the common limit $M(\alpha, \beta) > 0$, and $K$ is continuous with $K(0) = \frac\pi2$. Therefore $I(\alpha, \beta) = \frac{\pi}{2 M(\alpha, \beta)}$. The corollary is the case $\alpha = 1$, $\beta = k'$.
:::

This is a second proof of @thm:ell-agm-period. N5 used a substitution in the integral, and here the result comes from the differential equation.

::: example ex:hygf-agm-steps (The pendulum at 90 degrees again)
Let $k = k' = \frac{1}{\sqrt2}$. The steps of the arithmetic-geometric mean and the moduli $k_n = \sqrt{1 - b_n^2/a_n^2}$ are as follows.

| $n$ | $a_n$ | $b_n$ | $k_n$ |
| --- | --- | --- | --- |
| 0 | 1.0000000000 | 0.7071067812 | 0.70710678 |
| 1 | 0.8535533906 | 0.8408964153 | 0.17157288 |
| 2 | 0.8472249029 | 0.8472012667 | 0.00746967 |
| 3 | 0.8472130848 | 0.8472130848 | 0.00001395 |

So $M(1, \frac{1}{\sqrt2}) = 0.8472130848$ and $K(\frac{1}{\sqrt2}) = 1.8540746773$. The period in @ex:hygf-period is $\frac{T}{T_0} = \frac{1}{M(1, k')} = 1.1803405990$. Three steps give ten digits, and the series needs about 30 terms.
:::

The transformation replaces $k_n$ by $k_{n+1} = \frac{1 - k_n'}{1 + k_n'}$. For small $k_n$ this is close to $\frac{k_n^2}{4}$. @fig:hygf-landen shows the steps on the graph of $K$.

::: figure fig:hygf-landen {fig=n23-hygf-landen width=1}
Left: the numbers $a_n$ (upper dots) and $b_n$ (lower dots) for $a_0 = 1$, $b_0 = \frac{1}{\sqrt2}$. Right: the points $(k_n, K(k_n))$ on the graph of $K$ for $n = 0, 1, 2$. Each step moves the modulus toward 0, and $K(k_n) = \frac{\pi a_n}{2 M}$ goes down to $\frac\pi2$.
:::

## Theta functions

For $0 < q < 1$ let
$$ \vartheta_2(q) = \sum_{n \in \mathbb{Z}} q^{(n + 1/2)^2} , \qquad \vartheta_3(q) = \sum_{n \in \mathbb{Z}} q^{n^2} , \qquad \vartheta_4(q) = \sum_{n \in \mathbb{Z}} (-1)^n q^{n^2} . $$ {#eq:hygf-theta}
In N8 the function $\vartheta_3(e^{-\pi t})$ has the name $\vartheta(t)$. These series solve the recurrence of the arithmetic-geometric mean exactly.

::: proposition prop:hygf-theta (Theta functions and K) {lean="none: Mathlib does not have these identities"}
Let $0 < q < 1$.

1. $\vartheta_3(q^2)^2 = \frac12 \big( \vartheta_3(q)^2 + \vartheta_4(q)^2 \big)$, $\; \vartheta_4(q^2)^2 = \vartheta_3(q) \, \vartheta_4(q)$, and $\vartheta_3(q)^4 = \vartheta_2(q)^4 + \vartheta_4(q)^4$.
2. $M \big( \vartheta_3(q)^2, \vartheta_4(q)^2 \big) = 1$.
3. With $k = \frac{\vartheta_2(q)^2}{\vartheta_3(q)^2}$ we have $0 < k < 1$, $k' = \frac{\vartheta_4(q)^2}{\vartheta_3(q)^2}$ and $K(k) = \frac\pi2 \vartheta_3(q)^2$.
:::

::: proof
*Part 1.* All double series here converge absolutely, so we can change the order of their terms. The square $\vartheta_3(q)^2$ is the sum of $q^{m^2 + n^2}$ over all $(m, n) \in \mathbb{Z}^2$, and $\vartheta_4(q)^2$ has the additional sign $(-1)^{m + n}$. In $\vartheta_3(q)^2 + \vartheta_4(q)^2$ only the pairs with $m + n$ even remain, with the factor 2. These pairs are $m = u + v$, $n = u - v$ with $(u, v) \in \mathbb{Z}^2$, and $m^2 + n^2 = 2u^2 + 2v^2$. So the sum is $2 \vartheta_3(q^2)^2$. In the difference the pairs with $m + n$ odd remain. They are $m = u + v + 1$, $n = u - v$, with $m^2 + n^2 = 2 (u + \frac12)^2 + 2 (v + \frac12)^2$. So
$$ \vartheta_3(q)^2 - \vartheta_4(q)^2 = 2 \, \vartheta_2(q^2)^2 . $$
The product $\vartheta_3(q) \vartheta_4(q)$ is the sum of $(-1)^n q^{m^2 + n^2}$. The pairs $(m, n)$ and $(n, m)$ with $m + n$ odd cancel. The pairs with $m + n$ even give the sum of $(-1)^{u - v} q^{2u^2 + 2v^2}$, and this is $\vartheta_4(q^2)^2$.

For the last identity we need $\vartheta_2(q)^2 = 2 \, \vartheta_2(q^2) \, \vartheta_3(q^2)$. In the sum of $q^{(m + 1/2)^2 + (n + 1/2)^2}$ let $r = m + n + 1$ and $s = m - n$. Then $r$ and $s$ are any two integers of different parity, and the exponent is $\frac12 (r^2 + s^2)$. The pairs with $r = 2i + 1$ and $s = 2j$ give the exponent $2 (i + \frac12)^2 + 2j^2$ and the sum $\vartheta_2(q^2) \vartheta_3(q^2)$. The pairs with $r$ even and $s$ odd give the same. Now
$$ \vartheta_3(q)^4 - \vartheta_4(q)^4 = \big( 2 \vartheta_3(q^2)^2 \big) \big( 2 \vartheta_2(q^2)^2 \big) = \vartheta_2(q)^4 . $$

*Part 2.* As $q \to 0$, both $\vartheta_3(q)$ and $\vartheta_4(q)$ tend to 1. We have $\vartheta_3 > 0$, so the second identity gives $\vartheta_4(q) \ge 0$. If $\vartheta_4(q) = 0$, then $\vartheta_4(q^2) = 0$, $\vartheta_4(q^4) = 0$ and so on, and this contradicts the limit 1. So $\vartheta_4 > 0$ on $(0, 1)$. Let $a_n = \vartheta_3(q^{2^n})^2$ and $b_n = \vartheta_4(q^{2^n})^2$. Then $a_0 \ge b_0 > 0$, and part 1 says $a_{n+1} = \frac12 (a_n + b_n)$ and $b_{n+1} = \sqrt{a_n b_n}$. The common limit is 1, because $q^{2^n} \to 0$.

*Part 3.* The last identity in part 1 gives $k^2 + \vartheta_4(q)^4/\vartheta_3(q)^4 = 1$, so $0 < k < 1$ and $k' = \vartheta_4(q)^2/\vartheta_3(q)^2$. The arithmetic-geometric mean satisfies $M(\lambda \alpha, \lambda \beta) = \lambda M(\alpha, \beta)$ for $\lambda > 0$. So $M(1, k') = \vartheta_3(q)^{-2}$, and @eq:hygf-k-agm gives $K(k) = \frac\pi2 \vartheta_3(q)^2$.
:::

Which $q$ belongs to a given $k$? Let $q = e^{-\pi t}$ and $\tilde q = e^{-\pi/t}$ with $t > 0$. The transformation laws of N8 (@thm:psum-theta, and @prop:psum-theta-two with $x = \frac12$) say $\vartheta_3(\tilde q) = \sqrt t \, \vartheta_3(q)$ and $\vartheta_4(\tilde q) = \sqrt t \, \vartheta_2(q)$. The second law with $\frac1t$ for $t$ says $\vartheta_2(\tilde q) = \sqrt t \, \vartheta_4(q)$. So the change from $q$ to $\tilde q$ exchanges $k$ and $k'$, and $K(k') = \frac\pi2 \vartheta_3(\tilde q)^2 = t \, K(k)$. Therefore
$$ q = e^{-\pi K(k')/K(k)} . $$ {#eq:hygf-nome}
For $t = 1$ we have $k = k' = \frac{1}{\sqrt2}$. With $K(\frac{1}{\sqrt2}) = \frac{\Gamma(1/4)^2}{4 \sqrt\pi}$ from @exr:gmfn-lemniscate and the reflection formula, part 3 gives $\vartheta_3(e^{-\pi}) = \frac{\pi^{1/4}}{\Gamma(3/4)} = 1.0864348$. This is the formula @eq:psum-theta-one that N8 states without proof.

::: check chk:hygf-quadratic
1. Use @eq:hygf-landen to write $K(0.8)$ as a multiple of $K$ at a smaller modulus.
2. Compare the coefficients of $z$ and of $z^2$ on the two sides of @eq:hygf-quadratic for $a = 1$, $b = 1$.
3. Compute $\vartheta_3(q)$ for $q = e^{-\pi}$ from the terms with $|n| \le 2$. How large is the rest?
:::
