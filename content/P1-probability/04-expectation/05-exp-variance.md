---
title: Variance, standard deviation and moments
---

Two games cost nothing to play. In the first, a fair coin decides whether you win or lose 1 euro. In the second, the coin decides whether you win or lose 1000 euros. Both games have the mean gain 0, but few people find them equally attractive. The mean says where the values balance. It says nothing about how far they spread around that point. This section measures the spread.

## The definition

A first idea is the mean distance $\mathbb{E}[|X - \mu|]$ from the mean $\mu$. The absolute value is awkward to compute with. The square is easier, and it leads to the formula of @prop:variance-formula, to Chebyshev's inequality and, in later chapters, to the central limit theorem.

::: definition def:variance (Variance and standard deviation)
Let $X$ be a random variable with $\mathbb{E}[X^2] < \infty$, and let $\mu = \mathbb{E}[X]$. The **variance** of $X$ is
$$ \operatorname{Var}(X) = \mathbb{E}\big[(X - \mu)^2\big] , $$
and the **standard deviation** of $X$ is $\sigma = \sqrt{\operatorname{Var}(X)}$. We write $\sigma_X$ when we need to name the variable.
:::

::: lean def:variance
:::

The definition needs $\mu$, so $X$ must be integrable. This follows from $\mathbb{E}[X^2] < \infty$, since $|x| \le \frac12 (1 + x^2)$ for all $x$. Then $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$ is integrable by linearity. The variance is at least 0, since it is the mean of a square. It has the units of $X$ squared: for a length in metres, the variance is in square metres. The standard deviation has the units of $X$, and it is the typical size of the deviation $X - \mu$.

::: proposition prop:variance-formula (Rules for the variance)
Let $\mathbb{E}[X^2] < \infty$, and let $a, b \in \mathbb{R}$. Then
$$ \operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2 \qquad \text{and} \qquad \operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X) . $$
In particular $\mathbb{E}[X]^2 \le \mathbb{E}[X^2]$, and the standard deviation of $aX + b$ is $|a| \, \sigma_X$.
:::

::: proof
Let $\mu = \mathbb{E}[X]$. By linearity (@thm:linearity-expectation),
$$ \mathbb{E}\big[(X - \mu)^2\big] = \mathbb{E}[X^2] - 2\mu \, \mathbb{E}[X] + \mu^2 = \mathbb{E}[X^2] - \mu^2 . $$
The variable $aX + b$ has the mean $a\mu + b$, so $(aX + b) - (a\mu + b) = a(X - \mu)$, and $\operatorname{Var}(aX + b) = \mathbb{E}[a^2 (X - \mu)^2] = a^2 \operatorname{Var}(X)$. The inequality holds because the variance is at least 0.
:::

::: lean prop:variance-formula
:::

A shift by $b$ moves all values, and it does not change the spread. A scale by $a$ multiplies all distances by $|a|$. So if $\sigma_X > 0$, the standardized variable $Z = (X - \mu)/\sigma_X$ has the mean 0 and the variance 1. A value of $Z$ says how many standard deviations $X$ lies from its mean.

## Examples

::: example ex:exp-variance-examples (Variances)
1. An indicator $\mathbf{1}_A$ with $\mathbb{P}(A) = p$: $\mathbf{1}_A^2 = \mathbf{1}_A$, so $\operatorname{Var}(\mathbf{1}_A) = p - p^2 = p(1 - p)$. A fair coin gives $\frac14$, the largest value.
2. A fair die: $\mathbb{E}[X^2] = \frac{91}{6}$ and $\mathbb{E}[X] = \frac72$, so $\operatorname{Var}(X) = \frac{91}{6} - \frac{49}{4} = \frac{35}{12}$ and $\sigma \approx 1.71$.
3. Uniform on $[a, b]$: first for $[0, 1]$, $\operatorname{Var}(U) = \frac13 - \frac14 = \frac{1}{12}$. Then $X = a + (b - a) U$ is uniform on $[a, b]$, and $\operatorname{Var}(X) = \frac{(b - a)^2}{12}$.
4. Exponential with the rate $\lambda$: $\mathbb{E}[X^2] = \int_0^\infty x^2 \lambda e^{-\lambda x} \, dx = \frac{2}{\lambda^2}$ by two integrations by parts, so $\operatorname{Var}(X) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$. The standard deviation equals the mean $\frac{1}{\lambda}$.
5. The two games of the opening have the variances 1 and $10^6$, and the standard deviations 1 and 1000 euros.
:::

@fig:exp-variance-spread shows three densities with the mean 0 and the standard deviations $\frac12$, 1 and 2. A small standard deviation puts the mass close to the mean. A large one spreads it out.

::: figure fig:exp-variance-spread {fig=p1-variance-spread width=1}
Three densities with the mean 0. (a) Normal densities with the standard deviations $\frac12$, 1 and 2; the marks show $\pm \sigma$ for each. (b) Uniform densities on $[-\sqrt3 \, \sigma, \sqrt3 \, \sigma]$ for the same values of $\sigma$: the width of a uniform law with the standard deviation $\sigma$ is $2\sqrt3 \, \sigma$.
:::

A non-example: a variable can have a mean and no variance. Let $X$ have the density $2x^{-3}$ on $[1, \infty)$. Then $\mathbb{E}[X] = \int_1^\infty 2x^{-2} \, dx = 2$, but $\mathbb{E}[X^2] = \int_1^\infty 2x^{-1} \, dx = \infty$. So $X$ is integrable, and $\operatorname{Var}(X)$ is not defined. We write $\operatorname{Var}(X) = \infty$ in this case.

## Moments

The mean uses $X$, and the variance uses $X^2$. Higher powers measure other features of the shape: the third tells about the asymmetry, the fourth about the weight of the tails.

::: definition def:moment (Moments)
Let $k \ge 1$ be an integer, and let $X$ be a random variable with $\mathbb{E}[|X|^k] < \infty$. The **moment** of order $k$ of $X$ is $\mathbb{E}[X^k]$, and the central moment of order $k$ is $\mathbb{E}[(X - \mathbb{E}[X])^k]$.
:::

::: lean def:moment
:::

So the mean is the first moment, and the variance is the second central moment. By @thm:lotus, $\mathbb{E}[X^k] = \sum_x x^k p_X(x)$ for a discrete $X$, and $\mathbb{E}[X^k] = \int x^k f_X(x) \, dx$ for $X$ with a density.

::: proposition prop:exp-lower-moments (Lower moments exist)
If $\mathbb{E}[|X|^k] < \infty$ and $1 \le j \le k$, then $\mathbb{E}[|X|^j] < \infty$.
:::

::: proof
For $|x| \le 1$ we have $|x|^j \le 1$, and for $|x| > 1$ we have $|x|^j \le |x|^k$. So $|X|^j \le 1 + |X|^k$, and monotonicity gives $\mathbb{E}[|X|^j] \le 1 + \mathbb{E}[|X|^k] < \infty$.
:::

::: lean prop:exp-lower-moments
:::

::: example ex:exp-moments-worked (A worked example: the moments of the uniform law)
Let $U$ be uniform on $[0, 1]$. Then $\mathbb{E}[U^k] = \int_0^1 x^k \, dx = \frac{1}{k + 1}$. Let $X = 2U - 1$, uniform on $[-1, 1]$. Its odd moments are 0, by symmetry, and its even moments are $\mathbb{E}[X^{2m}] = \int_{-1}^1 \frac{x^{2m}}{2} \, dx = \frac{1}{2m + 1}$. So $\operatorname{Var}(X) = \frac13$, which is $4 \cdot \frac{1}{12}$, as @prop:variance-formula says with $a = 2$. The fourth moment divided by the square of the variance is $\frac{1/5}{1/9} = \frac95$; for normal laws this ratio is 3 (Chapter 6), since their tails are heavier.
:::

::: pitfall pit:exp-variance-scale (Variances add squares)
$\operatorname{Var}(2X) = 4 \operatorname{Var}(X)$, not $2 \operatorname{Var}(X)$. And in general $\operatorname{Var}(X + Y) \ne \operatorname{Var}(X) + \operatorname{Var}(Y)$: for $Y = -X$ the left side is 0. Chapter 7 shows that the variances of independent variables add. Standard deviations never add in this way, even for independent variables.
:::

::: check chk:exp-variance
1. Find the variance and the standard deviation of a variable with the values 0 and 10, each with the probability $\frac12$.
2. A temperature in degrees Celsius has the mean 20 and the standard deviation 5. Find the mean and the standard deviation in degrees Fahrenheit, $F = \frac95 C + 32$.
3. Show that $\operatorname{Var}(X) = \mathbb{E}[X(X - 1)] + \mathbb{E}[X] - \mathbb{E}[X]^2$.
:::
