---
title: The bivariate normal law
---

In 1886 Francis Galton published a table of the heights of 928 adult children and of their parents [@galton1886]. He drew lines through the cells of the table with equal counts, and they were ellipses with the same centre. Tall parents had tall children on average, but less tall than themselves. The joint law behind such tables is the bivariate normal law. Its marginals are normal, its dependence is fixed by one correlation, and many results about it have a short proof.

## The density

A short computation first. For $-1 < \rho < 1$, completing the square in $y$ gives
$$ x^2 - 2\rho xy + y^2 = (1 - \rho^2) x^2 + (y - \rho x)^2 . $$ {#eq:jd-complete-square}

::: definition def:bivariate-normal (Bivariate normal distribution)
Let $-1 < \rho < 1$. A random vector $(X, Y)$ has the standard **bivariate normal distribution** with the correlation $\rho$ if it has the joint density
$$ f_\rho(x, y) = \frac{1}{2\pi\sqrt{1 - \rho^2}} \exp\Big( -\frac{x^2 - 2\rho xy + y^2}{2(1 - \rho^2)} \Big) . $$
More generally, for $\mu_1, \mu_2 \in \mathbb{R}$ and $\sigma_1, \sigma_2 > 0$, the vector $(\mu_1 + \sigma_1 X, \ \mu_2 + \sigma_2 Y)$ has the bivariate normal distribution with the means $\mu_1, \mu_2$, the standard deviations $\sigma_1, \sigma_2$ and the correlation $\rho$.
:::

For $\rho = 0$ the density is $\varphi(x) \varphi(y)$, with the standard normal density $\varphi(t) = e^{-t^2/2} / \sqrt{2\pi}$: this is the dart of @fig:jd-joint-density-surface. The next proposition justifies the word "correlation" in the definition, and it shows how to build the law from two independent normal variables.

::: proposition prop:jd-bivariate-normal (Properties of the bivariate normal law)
Let $-1 < \rho < 1$ and $s = \sqrt{1 - \rho^2}$.

1. $f_\rho(x, y) = \varphi(x) \cdot \frac1s \varphi\big(\frac{y - \rho x}{s}\big)$, and $f_\rho$ is a joint density.
2. If $(X, Y)$ has the density $f_\rho$, then $X$ and $Y$ are standard normal, and $\operatorname{Cov}(X, Y) = \rho(X, Y) = \rho$.
3. If $Z_1$ and $Z_2$ are independent and standard normal, then $(Z_1, \ \rho Z_1 + s Z_2)$ has the density $f_\rho$.
:::

::: proof
1. Divide @eq:jd-complete-square by $2s^2 = 2(1 - \rho^2)$: the exponent of $f_\rho$ is $-\frac{x^2}{2} - \frac{(y - \rho x)^2}{2s^2}$. The constant $\frac{1}{2\pi s}$ is $\frac{1}{\sqrt{2\pi}} \cdot \frac{1}{s\sqrt{2\pi}}$. This gives the product. For fixed $x$, the substitution $w = (y - \rho x)/s$ gives $\int \frac1s \varphi(\frac{y - \rho x}{s}) \, dy = \int \varphi(w) \, dw = 1$.

3. Let $Y' = \rho Z_1 + s Z_2$. For fixed $z$, $\mathbb{P}(\rho z + s Z_2 \le y) = \int_{-\infty}^{(y - \rho z)/s} \varphi(w) \, dw = \int_{-\infty}^{y} \frac1s \varphi(\frac{v - \rho z}{s}) \, dv$, with $w = (v - \rho z)/s$. Integrate over the values $z \le x$ of $Z_1$, which is independent of $Z_2$ and has the density $\varphi$:
$$ \mathbb{P}(Z_1 \le x, \ Y' \le y) = \int_{-\infty}^{x} \varphi(z) \int_{-\infty}^{y} \frac1s \varphi\Big(\frac{v - \rho z}{s}\Big) dv \, dz = \int_{-\infty}^{x} \int_{-\infty}^{y} f_\rho(z, v) \, dv \, dz , $$
by part 1. So $f_\rho$ is a joint density of $(Z_1, Y')$, and in particular part 1 is complete.

2. By part 1 and @prop:jd-marginal-density, $f_X(x) = \varphi(x) \int \frac1s \varphi(\frac{y - \rho x}{s}) \, dy = \varphi(x)$. The density is symmetric in $x$ and $y$, so $f_Y = \varphi$ too. By part 3 and @thm:jd-joint-cdf-determines, $(X, Y)$ has the law of $(Z_1, \rho Z_1 + s Z_2)$, and covariances depend only on the joint law. So $\operatorname{Cov}(X, Y) = \rho \operatorname{Var}(Z_1) + s \operatorname{Cov}(Z_1, Z_2) = \rho$, by @prop:jd-covariance-rules. Both variances are 1, so the correlation is $\rho$ too.
:::

Part 3 is how a computer makes bivariate normal pairs: two independent normal numbers, then one linear step. The clouds of @fig:jd-correlation-gallery were made in this way. By part 2 and the rules of the covariance, the general law of @def:bivariate-normal has the marginals $\mathcal{N}(\mu_1, \sigma_1^2)$ and $\mathcal{N}(\mu_2, \sigma_2^2)$, and the correlation $\rho$.

## Uncorrelated means independent

For most pairs, $\rho = 0$ does not imply independence (@fig:jd-zero-correlation-dependent). For the bivariate normal law it does.

::: theorem thm:jd-bivariate-normal-independence (Independence in the bivariate normal law)
Let $(X, Y)$ have a bivariate normal distribution with the correlation $\rho$. Then $X$ and $Y$ are independent exactly when $\rho = 0$.
:::

::: proof
If $X$ and $Y$ are independent, they are uncorrelated by @prop:jd-covariance-rules, so $\rho = 0$. Conversely, for $\rho = 0$ the standard density is $\varphi(x) \varphi(y)$, a product, so the standard pair is independent by @thm:independence-product-density. The general pair $(\mu_1 + \sigma_1 X, \mu_2 + \sigma_2 Y)$ is then independent by @prop:jd-functions-independent.
:::

Part 3 of the proposition also shows that each linear combination $aX + bY$ of a standard bivariate normal pair is normal. Indeed $aX + bY$ has the law of $(a + b\rho) Z_1 + b s Z_2$, a sum of two independent normal variables, which is normal by @ex:jd-normal-sum. Its variance is $(a + b\rho)^2 + b^2 s^2 = a^2 + 2ab\rho + b^2$, as @thm:variance-of-sum predicts.

::: example ex:jd-heights (A worked example: heights of parents and children)
Model the height $X$ of a father and the height $Y$ of his adult son, in centimetres, as a bivariate normal pair with the means $\mu_1 = \mu_2 = 175$, the standard deviations $\sigma_1 = \sigma_2 = 7$ and the correlation $\rho = 0.5$. These numbers are only for illustration. What is the probability that the son is taller than the father? The difference $Y - X$ is a linear combination of the pair, so it is normal. Its mean is 0, and its variance is
$$ \operatorname{Var}(Y - X) = 49 + 49 - 2 \cdot 0.5 \cdot 49 = 49 . $$
So $Y - X \sim \mathcal{N}(0, 49)$, and $\mathbb{P}(Y > X) = \frac12$. The probability that the son is more than 7 cm taller is $\mathbb{P}(Y - X > 7) = 1 - \Phi(1) \approx 0.16$. With $\rho = 0.9$ the variance of the difference would be $9.8$, and this probability would fall to $1 - \Phi(7 / \sqrt{9.8}) \approx 1 - \Phi(2.24) \approx 0.013$.
:::

## Level curves

The density $f_\rho$ is constant on the curves $x^2 - 2\rho xy + y^2 = c$. In the coordinates turned by the angle $\pi/4$, $u = (x + y)/\sqrt2$ and $v = (y - x)/\sqrt2$, a short computation gives
$$ x^2 - 2\rho xy + y^2 = (1 - \rho) u^2 + (1 + \rho) v^2 . $$
So the level curves are ellipses with the axes on the diagonals $y = x$ and $y = -x$, with the half-axes $\sqrt{c / (1 - \rho)}$ along $y = x$ and $\sqrt{c / (1 + \rho)}$ along $y = -x$. For $\rho > 0$ the ellipses are long along $y = x$, for $\rho < 0$ along $y = -x$, and for $\rho = 0$ they are circles. These are Galton's ellipses. @fig:jd-bivariate-normal-contours shows three cases.

::: figure fig:jd-bivariate-normal-contours {fig=p1-bivariate-normal-contours width=1}
Level curves of the standard bivariate normal density for $\rho = -0.6$, $\rho = 0$ and $\rho = 0.8$. The curves enclose the probabilities $0.25$, $0.5$, $0.75$ and $0.95$. The dashed line is the line $y = \rho x$, which goes through the points where the ellipses have vertical tangents.
:::

The probability inside the ellipse $x^2 - 2\rho xy + y^2 \le (1 - \rho^2) c$ is $1 - e^{-c/2}$, the same for each $\rho$. @exr:jd-ellipse-probability proves this with polar coordinates. For the probability $0.5$, for example, $c = 2 \log 2 \approx 1.39$.

The dashed line of the figure is Galton's regression line. In the factor $\frac1s \varphi(\frac{y - \rho x}{s})$ of part 1 of @prop:jd-bivariate-normal, the values of $Y$ for a given $x$ are centred at $\rho x$, not at $x$. Chapter 8 makes this precise: given $X = x$, the best prediction of $Y$ is $\rho x$. For $0 < \rho < 1$ this is closer to the mean than $x$, which is the regression to the mean that Galton saw in the heights.

::: pitfall pit:jd-normal-marginals (Normal marginals are not enough)
Two normal variables need not form a bivariate normal pair. Let $X$ be standard normal, $S = \pm 1$ with the probability $\frac12$ each and independent of $X$, and $Y = SX$. Then $Y$ is standard normal, and $\operatorname{Cov}(X, Y) = \mathbb{E}[S] \, \mathbb{E}[X^2] = 0$. But $|Y| = |X|$, so $X$ and $Y$ are dependent, and $X + Y$ is 0 with the probability $\frac12$, so it is not normal. @thm:jd-bivariate-normal-independence needs the joint law to be bivariate normal, not the two marginals.
:::

::: check chk:jd-bivariate-normal
1. Let $(X, Y)$ be standard bivariate normal with $\rho = 0.6$. Find $\operatorname{Var}(X + Y)$ and $\mathbb{P}(X + Y > 2)$ with the table of $\Phi$.
2. For which value of $a$ are $X$ and $Y - aX$ uncorrelated? Are they then independent?
3. Which way do the level ellipses point for $\rho = -0.3$, and what is the ratio of their half-axes?
:::
