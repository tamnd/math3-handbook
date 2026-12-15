---
title: Normal samples
---

The normal law is the most used law of simulation. The central limit theorem puts it in the error bars, and models of noise, of prices and of measurements use it directly. Its quantile function has no formula, and @sec:sim-rejection gave a sampler with an acceptance rate of 76 percent. George Box and Mervin Muller found an exact method in 1958 that uses two uniform numbers for two normal numbers, with no rejection at all [@box1958]. Chapter 7 met the method as a consequence of polar coordinates (@ex:jd-polar-normal). This section states it as a theorem of simulation, gives a version with no sine and no cosine, and builds the other normal laws from it.

## The Box-Muller transform

::: theorem thm:box-muller (The Box-Muller transform)
Let $U_1$ and $U_2$ be independent and uniform on $(0, 1)$. Let
$$ R = \sqrt{-2 \ln U_1} , \qquad \Theta = 2\pi U_2 , \qquad Z_1 = R \cos\Theta , \qquad Z_2 = R \sin\Theta . $$
Then $Z_1$ and $Z_2$ are independent, and each is standard normal.
:::

::: proof
First the law of $(R, \Theta)$. For $r > 0$,
$$ \mathbb{P}(R > r) = \mathbb{P}\big( -2 \ln U_1 > r^2 \big) = \mathbb{P}\big( U_1 < e^{-r^2/2} \big) = e^{-r^2/2} , $$
so $R$ has the density $r e^{-r^2/2}$ on $(0, \infty)$, the derivative of $1 - e^{-r^2/2}$. The angle $\Theta$ is uniform on $(0, 2\pi)$, with the density $\frac1{2\pi}$. As functions of the independent $U_1$ and $U_2$, $R$ and $\Theta$ are independent (@prop:jd-functions-independent). So $(R, \Theta)$ has the joint density
$$ g(r, \theta) = \frac1{2\pi} \, r e^{-r^2/2} \quad \text{on } E = (0, \infty) \times (0, 2\pi) $$
by @thm:independence-product-density.

The map $S(r, \theta) = (r \cos\theta, r \sin\theta)$ is a bijection from $E$ onto the plane without the half-line $\{(x, 0) : x \ge 0\}$, and $(Z_1, Z_2) = S(R, \Theta)$. Its inverse $T$ takes a point to its polar coordinates. Apply @thm:jd-change-of-variables to $T$, that is, from $(R, \Theta)$ to $(Z_1, Z_2)$. The Jacobian of the inverse map $(x, y) \mapsto (r, \theta)$ is $1/r$, the inverse of the Jacobian $r$ of $S$. So $(Z_1, Z_2)$ has the joint density
$$ g\big(T(x, y)\big) \cdot \frac1r = \frac1{2\pi} \, r e^{-r^2/2} \cdot \frac1r = \frac1{2\pi} e^{-(x^2 + y^2)/2} = \frac{e^{-x^2/2}}{\sqrt{2\pi}} \cdot \frac{e^{-y^2/2}}{\sqrt{2\pi}} , $$
with $r^2 = x^2 + y^2$. The half-line has the probability 0. The density is the product of two standard normal densities, so $Z_1$ and $Z_2$ are independent and standard normal by @thm:independence-product-density.
:::

The proof uses the change of variables of N2, through @thm:jd-change-of-variables. @exr:sim-box-muller-full asks for the whole computation in the other direction, as in @ex:jd-polar-normal.

::: algorithm alg:box-muller (The Box-Muller transform)
Input: a source of uniform numbers. Output: two independent standard normal samples.

1. Draw $U_1$ uniform on $(0, 1]$ and $U_2$ uniform on $[0, 1)$.
2. Set $R = \sqrt{-2 \ln U_1}$ and $\Theta = 2\pi U_2$.
3. Return $R \cos\Theta$ and $R \sin\Theta$.
:::

Step 1 takes $U_1$ in $(0, 1]$, so the logarithm is finite. The Go code makes it as $1 - U$ from a `Float64` in $[0, 1)$.

```go file=examples/P1/sampling/sampling.go region=box-muller
u1 := 1 - rng.Float64() // in (0, 1], so the logarithm is finite
u2 := rng.Float64()
r := math.Sqrt(-2 * math.Log(u1))
theta := 2 * math.Pi * u2
return r * math.Cos(theta), r * math.Sin(theta)
```

The test of the package draws $10^5$ pairs. The two coordinates have the sample variances $0.9979$ and $1.0031$, and their sample correlation is $0.0031$. With $10^5$ pairs, a correlation of size $1/\sqrt{10^5} \approx 0.003$ is what chance gives for independent coordinates, by the central limit theorem. The first coordinates pass the test of @sec:sim-testing against $\Phi$.

@fig:box-muller shows what the map does. A vertical line $u_1 = c$ in the unit square goes to the circle of the radius $\sqrt{-2 \ln c}$, and a horizontal line $u_2 = c$ goes to the ray at the angle $2\pi c$. The points with a small $u_1$, a thin strip at the left edge of the square, go far out. The strip $u_1 < e^{-2} \approx 0.135$ goes to the outside of the circle of the radius 2, and this is the probability $\mathbb{P}(Z_1^2 + Z_2^2 > 4) = e^{-2}$.

::: figure fig:box-muller {fig=p1-box-muller width=1}
The Box-Muller transform. (a) 1000 uniform points in the unit square, with the vertical lines $u_1 = 0.05, 0.3, 0.8$ and the horizontal lines $u_2 = 0.125, 0.375, 0.625, 0.875$. (b) Their images, 1000 pairs of independent standard normal numbers. The vertical lines go to circles of the radii $2.45$, $1.55$ and $0.67$, and the horizontal lines go to the rays along the diagonals.
:::

## The polar method

The sine and the cosine cost time, and George Marsaglia and Thomas Bray found a way to avoid them in 1964 [@marsaglia1964]. A uniform point in the unit disk has a uniform angle, and its squared distance from the centre is uniform. So the point itself gives the cosine, the sine and a uniform number for the radius.

::: example ex:sim-polar-method (A worked example: the polar method)
Draw $V_1$ and $V_2$ uniform on $(-1, 1)$, independent, until $S = V_1^2 + V_2^2$ satisfies $0 < S < 1$. This is rejection from the square into the disk, with the acceptance rate $\frac\pi4$. Then return
$$ Z_1 = V_1 \sqrt{\frac{-2 \ln S}{S}} , \qquad Z_2 = V_2 \sqrt{\frac{-2 \ln S}{S}} . $$
Given acceptance, $(V_1, V_2)$ is uniform in the disk, $S$ is uniform on $(0, 1)$, and the angle of the point is uniform and independent of $S$ (@exr:sim-polar-method). So $V_1 / \sqrt S$ and $V_2 / \sqrt S$ are the cosine and the sine of a uniform angle, and $\sqrt{-2 \ln S}$ is the $R$ of @thm:box-muller with $U_1 = S$. For the point $(V_1, V_2) = (0.6, 0.0)$ the factor is $\sqrt{-2 \ln 0.36 / 0.36} \approx 2.38$, and the pair is $(1.43, 0)$. The method uses $\frac4\pi \approx 1.27$ pairs of uniform numbers and one logarithm and one square root for two normal numbers.
:::

Libraries use faster methods still. The function `NormFloat64` of Go uses the ziggurat method of Marsaglia and Wai Wan Tsang (2000) [@marsaglia2000], a rejection method with an envelope made of many thin rectangles. Most of its samples need one random integer, one multiplication and one comparison. The functions of this chapter are simpler and slower, and their purpose is to show why the methods are correct.

## Other normal laws

The standard normal law gives all other normal laws by affine maps (@thm:normal-affine): $\mu + \sigma Z$ has the law $\mathcal N(\mu, \sigma^2)$. Pairs with a given correlation come in the same way.

::: example ex:sim-bivariate-normal (A worked example: correlated normal pairs)
Let $Z_1$ and $Z_2$ be independent and standard normal, and let $-1 < \rho < 1$. Set
$$ X = Z_1 , \qquad Y = \rho Z_1 + \sqrt{1 - \rho^2} \, Z_2 . $$
Then $\operatorname{Var}(Y) = \rho^2 + (1 - \rho^2) = 1$ by @thm:variance-of-sum, and $\operatorname{Cov}(X, Y) = \rho$ by @prop:jd-covariance-rules. So $(X, Y)$ is the standard bivariate normal pair with the correlation $\rho$ of @def:bivariate-normal. For $\rho = 0.8$ and the Box-Muller pair $(Z_1, Z_2) = (1.0, -0.5)$, the pair is $(1.0, \ 0.8 - 0.6 \cdot 0.5) = (1.0, 0.5)$.
:::

In $n$ dimensions, a vector $Z$ of independent standard normal samples and a matrix $L$ give the vector $LZ$ with the covariances $(L L^{\top})_{ij}$. A1 finds such an $L$ for a given covariance matrix by the Cholesky factorization. The example above is the case $n = 2$.

The chi-squared, Student and Cauchy laws come from normal samples as well. A sum of $k$ squares of independent standard normal samples is $\chi^2(k)$ (@def:cl-chi-squared), and the ratio $Z_1 / Z_2$ of two independent standard normal samples is the standard Cauchy law.

::: pitfall pit:sim-sum-of-twelve (Twelve uniform numbers are not a normal number)
Old programs make a normal sample as $U_1 + \dots + U_{12} - 6$. By the central limit theorem, its law is close to $\mathcal N(0, 1)$: the mean is 0 and the variance is $12 \cdot \frac1{12} = 1$. But the sum lies in $[-6, 6]$, so the tails are wrong. The true probability $\mathbb{P}(|Z| > 6)$ is about $2 \cdot 10^{-9}$, and the sum gives 0. Near $|z| = 4$ the sum gives $\mathbb{P}(|X| > 4) \approx 1.7 \cdot 10^{-5}$, in place of the true $6.3 \cdot 10^{-5}$. A simulation of rare events with this sampler gives wrong answers. The Box-Muller transform is exact and costs less.
:::

::: check chk:sim-normal
1. The uniform numbers are $u_1 = e^{-2}$ and $u_2 = \frac14$. Compute the Box-Muller pair.
2. How do you make a sample of $\mathcal N(5, 4)$ from a standard normal sample $Z$?
3. In the polar method, what fraction of the uniform pairs are rejected?
:::
