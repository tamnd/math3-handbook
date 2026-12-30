---
title: Why a new transform
---

The moment generating function $M_X(t) = \mathbb{E}[e^{tX}]$ of P1 turns sums of independent variables into products, and its limits give limit laws. But it exists only for laws with light tails. For the Cauchy law, $e^{tx} / (1 + x^2) \to \infty$ as $x \to \infty$ for $t > 0$, and as $x \to -\infty$ for $t < 0$, so $M_X(t) = \infty$ for each $t \ne 0$. The lognormal law has $M_X(t) = \infty$ for each $t > 0$, and so has each law whose right tail falls like a power of $x$. The cure is to put $it$ in place of $t$. The function $e^{itx}$ has the modulus $1$, so its mean exists for each law.

## Points on the circle

::: example ex:chf-circle (The mean of points on the circle)
Draw $200$ values $x_1, \ldots, x_{200}$ of the exponential law with the mean $1$, with seed $2$. For a fixed $t$, each value gives the point $e^{itx_j} = \cos t x_j + i \sin t x_j$ of the unit circle in the complex plane. Their mean $\frac{1}{200} \sum_j e^{itx_j}$ is a point of the closed unit disc, since the disc is convex. The Go program gives:

| $t$ | mean of $e^{itx_j}$ | its modulus | $1/(1 - it)$ |
| --- | --- | --- | --- |
| $0.5$ | $0.8041 + 0.4083i$ | $0.9018$ | $0.8 + 0.4i$ |
| $1$ | $0.4858 + 0.5458i$ | $0.7307$ | $0.5 + 0.5i$ |
| $3$ | $0.0245 + 0.2731i$ | $0.2742$ | $0.1 + 0.3i$ |

For a small $t$ the points stay close to $1$, and the mean is close to the circle. For a large $t$ the angles $t x_j$ spread around the circle, the points cancel, and the mean moves toward $0$. The last column is the exact mean $\mathbb{E}[e^{itX}]$, which @prop:chf-table computes. With $200$ values the error is about $1/\sqrt{200} = 0.07$.
:::

@fig:chf-circle draws the points and their mean for three values of $t$.

::: figure fig:chf-circle {fig=p3-chf-circle width=1.0 panels=3}
The points $e^{itx_j}$ for $200$ exponential values $x_j$ on the unit circle, with their mean (large dot) and the exact value $1/(1 - it)$ (ring). (a) $t = 0.5$. (b) $t = 1$. (c) $t = 3$. The values come from the generator of numpy with seed $2$.
:::

## The complex exponential

We need the exponential of a complex number. For $z \in \mathbb{C}$ put
$$ e^z = \sum_{k=0}^{\infty} \frac{z^k}{k!} . $$ {#eq:chf-exp-series}
The series converges absolutely, since $\sum_k \lvert z \rvert^k / k! = e^{\lvert z \rvert}$. For real $z$ it is the exponential of N1.

::: lemma lem:chf-complex-exp (The complex exponential)
For complex $z, w$ and real $\theta$:

1. $e^{z + w} = e^z e^w$;
2. $e^{i\theta} = \cos \theta + i \sin \theta$, $\overline{e^{i\theta}} = e^{-i\theta}$ and $\lvert e^{i\theta} \rvert = 1$;
3. $e^{x + iy} = e^x (\cos y + i \sin y)$ for real $x, y$, so $\lvert e^z \rvert = e^{\operatorname{Re} z}$;
4. the function $x \mapsto e^{zx}$ of a real $x$ has the derivative $z e^{zx}$.
:::

::: proof
1. The Cauchy product of the two absolutely convergent series is the series of $\sum_{j + k = n} z^j w^k / (j! \, k!) = (z + w)^n / n!$, by the binomial theorem. The proof of @thm:cauchy-product works without change for complex series, and it gives $e^z e^w = e^{z + w}$.
2. Split the series of $e^{i\theta}$ into the even and the odd terms. Since $i^{2k} = (-1)^k$ and $i^{2k+1} = (-1)^k i$, the even terms give the cosine series of @def:cos and the odd terms give $i$ times the sine series of @def:sin. The conjugate of the series of $e^{i\theta}$ is the series of $e^{-i\theta}$. Then $\lvert e^{i\theta} \rvert^2 = e^{i\theta} \, \overline{e^{i\theta}} = e^{i\theta} e^{-i\theta} = e^0 = 1$ by part 1.
3. This is parts 1 and 2 with $z = x$ and $w = iy$.
4. Write $z = a + ib$. By part 3, $e^{zx} = e^{ax} \cos bx + i e^{ax} \sin bx$. Differentiate the real and the imaginary parts with @thm:sin-cos-derivatives and collect the terms: the derivative is $(a + ib) e^{ax} (\cos bx + i \sin bx) = z e^{zx}$.
:::

::: lean lem:chf-complex-exp
:::

Part 1 with $z = i\alpha$ and $w = i\beta$ says $e^{i(\alpha + \beta)} = e^{i\alpha} e^{i\beta}$. Its real and imaginary parts are the addition formulas of @prop:elem-addition. Multiplication by $e^{i\theta}$ is the rotation of the plane by the angle $\theta$.

## Complex random variables

A complex function is integrable when its real and imaginary parts are, and its integral is taken part by part.

::: definition def:chf-complex-expectation (Complex random variable and its mean)
A **complex random variable** is a map $Z = U + iV$ from a probability space to $\mathbb{C}$ whose real part $U$ and imaginary part $V$ are random variables. It is integrable if $\mathbb{E}\lvert Z \rvert < \infty$, and then its mean is
$$ \mathbb{E}[Z] = \mathbb{E}[U] + i \, \mathbb{E}[V] . $$
:::

::: lean def:chf-complex-expectation
:::

Since $\max(\lvert U \rvert, \lvert V \rvert) \le \lvert Z \rvert \le \lvert U \rvert + \lvert V \rvert$, the variable $Z$ is integrable if and only if $U$ and $V$ are. The mean is linear for complex coefficients: $\mathbb{E}[cZ + W] = c \, \mathbb{E}[Z] + \mathbb{E}[W]$, as one checks by writing out the real and imaginary parts of $cZ$. Also $\mathbb{E}[\overline{Z}] = \overline{\mathbb{E}[Z]}$. If $Z = g(X)$ for a random variable $X$ with the law $\mu$ and a Borel function $g : \mathbb{R} \to \mathbb{C}$, the change of variables formula (@thm:pexp-change-variables), applied to the real and imaginary parts, gives $\mathbb{E}[g(X)] = \int g \, d\mu$.

The triangle inequality for complex numbers passes to means. This is the bound that keeps every characteristic function in the unit disc.

::: lemma lem:chf-modulus (The modulus of a mean)
If $Z$ is an integrable complex random variable, then $\lvert \mathbb{E}[Z] \rvert \le \mathbb{E}\lvert Z \rvert$.
:::

::: proof
If $\mathbb{E}[Z] = 0$ there is nothing to prove. Otherwise let $w = \overline{\mathbb{E}[Z]} / \lvert \mathbb{E}[Z] \rvert$, so that $\lvert w \rvert = 1$ and $w \, \mathbb{E}[Z] = \lvert \mathbb{E}[Z] \rvert$. Then $\mathbb{E}[wZ] = \lvert \mathbb{E}[Z] \rvert$ is real, so it equals its real part:
$$ \lvert \mathbb{E}[Z] \rvert = \mathbb{E}[\operatorname{Re}(wZ)] \le \mathbb{E}\lvert wZ \rvert = \mathbb{E}\lvert Z \rvert . $$
:::

::: lean lem:chf-modulus
:::

In @ex:chf-circle the mean of points of modulus $1$ has the modulus $0.2742$ at $t = 3$. Equality holds in @lem:chf-modulus only when the points have one direction, almost surely, which happens for all $t$ only when $X$ is constant.

::: check chk:chf-why
1. Let $X$ take the values $0$ and $1$ with the probability $\frac12$ each. Compute $\mathbb{E}[e^{itX}]$ at $t = \pi$ and at $t = 2\pi$.
2. Let $U$ be uniform on $[0, 2\pi]$ and $Z = e^{iU}$. Compute $\mathbb{E}[Z]$ and $\mathbb{E}\lvert Z \rvert$.
3. Why does $\mathbb{E}[e^{itX}]$ exist for each random variable $X$ and each real $t$, while $\mathbb{E}[e^{tX}]$ may not?
:::
