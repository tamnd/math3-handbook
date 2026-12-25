---
title: Normal samples
---

The quantile function of the normal law has no formula. George Box and Mervin Muller found an exact method in 1958 that uses two uniform numbers for two normal numbers, with no rejection at all [@box1958].

## The Box-Muller transform

::: theorem thm:box-muller (The Box-Muller transform)
Let $U_1$ and $U_2$ be independent and uniform on $(0, 1)$. Let
$$ R = \sqrt{-2 \ln U_1} , \qquad \Theta = 2\pi U_2 , \qquad Z_1 = R \cos\Theta , \qquad Z_2 = R \sin\Theta . $$
Then $Z_1$ and $Z_2$ are independent, and each is standard normal.
:::

::: lean thm:box-muller
:::

We leave the proof to @exr:sim-box-muller-full. It computes the density of $(Z_1, Z_2)$ as in @ex:jd-polar-normal, and it takes @thm:jd-change-of-variables from Chapter 7, whose proof rests on N2. That theorem says that if $T$ is a smooth bijection between open sets of the plane with a smooth inverse $S$, then $T(X, Y)$ has the density $f(S(u, v)) \, |J_S(u, v)|$. Here $f$ is the density of $(X, Y)$, and $J_S$ is the Jacobian of $S$.

::: algorithm alg:box-muller (The Box-Muller transform)
Input: a source of uniform numbers. Output: two independent standard normal samples.

1. Draw $U_1$ uniform on $(0, 1]$ and $U_2$ uniform on $[0, 1)$.
2. Set $R = \sqrt{-2 \ln U_1}$ and $\Theta = 2\pi U_2$.
3. Return $R \cos\Theta$ and $R \sin\Theta$.
:::

::: lean alg:box-muller
:::

@fig:box-muller shows what the map does. The strip $u_1 < e^{-2} \approx 0.135$ goes to the outside of the circle of the radius 2, and this is the probability $\mathbb{P}(Z_1^2 + Z_2^2 > 4) = e^{-2}$.

::: figure fig:box-muller {fig=p1-box-muller width=1}
The Box-Muller transform. (a) 1000 uniform points in the unit square, with the vertical lines $u_1 = 0.05, 0.3, 0.8$ and the horizontal lines $u_2 = 0.125, 0.375, 0.625, 0.875$. (b) Their images, 1000 pairs of independent standard normal numbers. The vertical lines go to circles of the radii $2.45$, $1.55$ and $0.67$, and the horizontal lines go to the rays along the diagonals.
:::

## The polar method

The sine and the cosine cost time, and George Marsaglia and Thomas Bray found a way to avoid them in 1964 [@marsaglia1964].

::: example ex:sim-polar-method (A worked example: the polar method)
Draw $V_1$ and $V_2$ uniform on $(-1, 1)$, independent, until $S = V_1^2 + V_2^2$ satisfies $0 < S < 1$. This is rejection from the square into the disk, with the acceptance rate $\frac\pi4$. Then return $Z_i = V_i \sqrt{-2 \ln S / S}$ for $i = 1, 2$. Given acceptance, $S$ is uniform on $(0, 1)$, and the angle of $(V_1, V_2)$ is uniform and independent of $S$ (@exr:sim-polar-method). So $V_1 / \sqrt S$ and $V_2 / \sqrt S$ are the cosine and the sine of a uniform angle, and $\sqrt{-2 \ln S}$ is the $R$ of @thm:box-muller with $U_1 = S$.
:::

## Other normal laws

The standard normal law gives all other normal laws by affine maps (@thm:normal-affine): $\mu + \sigma Z$ has the law $\mathcal N(\mu, \sigma^2)$. Pairs with a given correlation come in the same way.

::: example ex:sim-bivariate-normal (A worked example: correlated normal pairs)
Let $Z_1$ and $Z_2$ be independent and standard normal, let $-1 < \rho < 1$, and set $X = Z_1$ and $Y = \rho Z_1 + \sqrt{1 - \rho^2} \, Z_2$. Then $\operatorname{Var}(Y) = \rho^2 + (1 - \rho^2) = 1$ by @thm:variance-of-sum, and $\operatorname{Cov}(X, Y) = \rho$ by @prop:jd-covariance-rules. So $(X, Y)$ is the standard bivariate normal pair with the correlation $\rho$ of @def:bivariate-normal.
:::

::: pitfall pit:sim-sum-of-twelve (Twelve uniform numbers are not a normal number)
Old programs make a normal sample as $U_1 + \dots + U_{12} - 6$. By the central limit theorem, its law is close to $\mathcal N(0, 1)$: the mean is 0 and the variance is $12 \cdot \frac1{12} = 1$. But the sum lies in $[-6, 6]$, so the tails are wrong. The true probability $\mathbb{P}(|Z| > 6)$ is about $2 \cdot 10^{-9}$, and the sum gives 0. A simulation of rare events with this sampler gives wrong answers. The Box-Muller transform is exact and costs less.
:::

::: check chk:sim-normal
1. The uniform numbers are $u_1 = e^{-2}$ and $u_2 = \frac14$. Compute the Box-Muller pair.
2. How do you make a sample of $\mathcal N(5, 4)$ from a standard normal sample $Z$?
3. In the polar method, what fraction of the uniform pairs are rejected?
:::
