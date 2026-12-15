---
title: The best predictor
---

You must guess a number $Y$ before you see it, and you pay the square of your error. If you know nothing else, the best guess is the constant $c = \mathbb{E}[Y]$: @exr:exp-best-constant showed that $\mathbb{E}[(Y - c)^2] = \operatorname{Var}(Y) + (\mathbb{E}[Y] - c)^2$, which is smallest at $c = \mathbb{E}[Y]$. Now suppose that you see $X$ first and may let your guess depend on it. Your guess is then $h(X)$ for a function $h$ of your choice. Which function makes the mean cost $\mathbb{E}[(Y - h(X))^2]$ smallest?

In each group $\{X = x\}$, the problem is the old one for the conditional law: the best constant is the conditional mean $g(x) = \mathbb{E}[Y \mid X = x]$. So the best function should be $g$, and the best guess $\mathbb{E}[Y \mid X]$. This section proves it, and then shows the same fact as a picture from linear algebra.

## The theorem

::: theorem thm:best-predictor (Conditional expectation is the best predictor)
Let $\mathbb{E}[Y^2] < \infty$, let $X$ be discrete or let $(X, Y)$ have a joint density, and let $g(X) = \mathbb{E}[Y \mid X]$. Then $\mathbb{E}[g(X)^2] < \infty$, and for each function $h$ such that $h(X)$ is a random variable with $\mathbb{E}[h(X)^2] < \infty$,
$$ \mathbb{E}\big[(Y - h(X))^2\big] = \mathbb{E}\big[(Y - g(X))^2\big] + \mathbb{E}\big[(g(X) - h(X))^2\big] . $$
So $g(X)$ makes the mean square error smallest, and a function $h$ does as well only if $h(X) = g(X)$ with the probability 1. The smallest error is $\mathbb{E}[(Y - g(X))^2] = \mathbb{E}[\operatorname{Var}(Y \mid X)]$.
:::

::: proof
The proof of @thm:total-variance showed that $\mathbb{E}[g(X)^2] < \infty$. Let $k(x) = g(x) - h(x)$. Then $\mathbb{E}[k(X)^2] < \infty$, since $(a - b)^2 \le 2a^2 + 2b^2$, and in the same way $\mathbb{E}[(Y - g(X))^2] < \infty$. Write $Y - h(X) = (Y - g(X)) + k(X)$ and expand the square:
$$ \mathbb{E}\big[(Y - h(X))^2\big] = \mathbb{E}\big[(Y - g(X))^2\big] + 2 \, \mathbb{E}\big[(Y - g(X)) \, k(X)\big] + \mathbb{E}\big[k(X)^2\big] . $$
It remains to show that the middle term is 0. By the Cauchy-Schwarz inequality (@thm:cauchy-schwarz-expectation), $\mathbb{E}[|Y - g(X)| \, |k(X)|]$ is finite. So in the discrete case the double series below converges absolutely, and we may sum it first over $y$:
$$ \mathbb{E}\big[(Y - g(X)) \, k(X)\big] = \sum_x k(x) \sum_y (y - g(x)) \, p_{X,Y}(x, y) = \sum_x k(x) \, p_X(x) \big(g(x) - g(x)\big) = 0 , $$
because $\sum_y y \, p_{X,Y}(x, y) = g(x) \, p_X(x)$ and $\sum_y p_{X,Y}(x, y) = p_X(x)$. The case with a density is the same with iterated integrals. The second term $\mathbb{E}[k(X)^2]$ is 0 only if $k(X) = 0$ with the probability 1. Finally, $\mathbb{E}[(Y - g(X))^2] = \mathbb{E}\big[\mathbb{E}[(Y - g(X))^2 \mid X]\big] = \mathbb{E}[\operatorname{Var}(Y \mid X)]$ by the tower rule and @def:conditional-variance.
:::

The middle term of the proof says that the error $Y - \mathbb{E}[Y \mid X]$ is uncorrelated with every function of $X$ with a finite second moment. In the language of statistics, the residual has no pattern left that a function of $X$ could explain.

Look again at the disc of @ex:ce-disc-regression, where $Y$ is the height above the axis. The best predictor is $\frac12 \sqrt{1 - X^2}$, and its mean square error is $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \mathbb{E}\big[\frac{1 - X^2}{12}\big]$, the variance of a uniform law on $\big[0, \sqrt{1 - X^2}\big]$. For a point uniform in the disc, $\mathbb{E}[X^2] = \frac14$, so the error is $\frac{1}{16} = 0.0625$. The best constant $\mathbb{E}[Y] = \frac{4}{3\pi}$ has the error $\operatorname{Var}(Y) = \frac14 - \frac{16}{9\pi^2} \approx 0.0699$. And the best straight line $a + bX$ is no better than the constant: by symmetry $\operatorname{Cov}(X, Y) = 0$, so the line is flat. Here the dependence of $Y$ on $X$ is real, but no straight line can see it.

## The picture of a projection

::: remark rem:ce-link-a1 (Link to A1: conditional expectation as an orthogonal projection)
Linear algebra gives @thm:best-predictor a picture. Take the random variables $U$ with $\mathbb{E}[U^2] < \infty$ on one probability space, and count two of them as one vector when they are equal with the probability 1. They form a real vector space $V$, and
$$ \langle U, W \rangle = \mathbb{E}[U W] $$
is an inner product on $V$ (@def:inner-product-space); its length is $\lVert U \rVert = \sqrt{\mathbb{E}[U^2]}$, and $\lVert U - W \rVert^2$ is the mean square distance. The variables $h(X)$ with $\mathbb{E}[h(X)^2] < \infty$ form a subspace $W_X$ of $V$. The proof of @thm:best-predictor showed that $Y - g(X)$ is orthogonal to each vector of $W_X$, while $g(X)$ lies in $W_X$. By @def:orthogonal-projection, $\mathbb{E}[Y \mid X]$ is the orthogonal projection of $Y$ on $W_X$. The formula of the theorem is Pythagoras (@prop:orth-pythagoras), and the conclusion is the best approximation theorem of A1 (@thm:best-approximation).
:::

@fig:ce-projection draws this. The space $V$ has infinite dimension, but the picture needs only three: the vector $Y$, the plane $W_X$, and the line of the constants inside the plane. The projection of $Y$ on the line of the constants is $\mathbb{E}[Y]$, because $\langle Y - c, 1 \rangle = \mathbb{E}[Y] - c$ is 0 only for $c = \mathbb{E}[Y]$. The tower rule then says that to project $Y$ on the plane and then on the line gives the same point as to project $Y$ on the line at once. And @thm:total-variance is Pythagoras in the right triangle with the corners $Y$, $\mathbb{E}[Y \mid X]$ and $\mathbb{E}[Y]$:
$$ \lVert Y - \mathbb{E}[Y] \rVert^2 = \lVert Y - \mathbb{E}[Y \mid X] \rVert^2 + \lVert \mathbb{E}[Y \mid X] - \mathbb{E}[Y] \rVert^2 . $$

::: figure fig:ce-projection {fig=p1-projection width=0.8}
The conditional expectation as a projection. The plane holds the functions of $X$, and the line in it holds the constants. The foot of the perpendicular from $Y$ to the plane is $\mathbb{E}[Y \mid X]$; any other function $h(X)$ in the plane is farther from $Y$. The foot of the perpendicular from $\mathbb{E}[Y \mid X]$ to the line is $\mathbb{E}[Y]$, which is also the foot from $Y$.
:::

Smaller subspaces give worse but simpler predictors. The functions $a + bX$ form a plane between the constants and $W_X$, and the projection of $Y$ on it is the best linear predictor. Its slope is $b = \operatorname{Cov}(X, Y)/\operatorname{Var}(X)$ (@exr:ce-prediction), the slope of the least squares line of A1, Chapter 11. When the regression function $g$ is linear, the two predictors agree. The bivariate normal law is the most important case.

## The bivariate normal law

Let $(X, Y)$ have the standard bivariate normal law with the correlation $\rho$, $|\rho| < 1$ (@def:bivariate-normal), with the density
$$ f_{X,Y}(x, y) = \frac{1}{2\pi \sqrt{1 - \rho^2}} \exp\Big( - \frac{x^2 - 2\rho x y + y^2}{2(1 - \rho^2)} \Big) . $$
Complete the square in $y$: $x^2 - 2\rho x y + y^2 = (y - \rho x)^2 + (1 - \rho^2) x^2$. So the density splits as
$$ f_{X,Y}(x, y) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \cdot \frac{1}{\sqrt{2\pi (1 - \rho^2)}} \exp\Big( - \frac{(y - \rho x)^2}{2(1 - \rho^2)} \Big) . $$
The second factor is a normal density in $y$ with the mean $\rho x$ and the variance $1 - \rho^2$ (@def:normal-law), so its integral over $y$ is 1. Hence the first factor is $f_X(x)$, and the second one is $f_{Y \mid X}(y \mid x)$. Given $X = x$, the variable $Y$ is normal with the mean $\rho x$ and the variance $1 - \rho^2$, and
$$ \mathbb{E}[Y \mid X] = \rho X , \qquad \operatorname{Var}(Y \mid X) = 1 - \rho^2 . $$
For a general bivariate normal pair with the means $\mu_X, \mu_Y$ and the standard deviations $\sigma_X, \sigma_Y$, apply this to the standardized variables:
$$ \mathbb{E}[Y \mid X = x] = \mu_Y + \rho \, \frac{\sigma_Y}{\sigma_X} (x - \mu_X) , \qquad \operatorname{Var}(Y \mid X = x) = \sigma_Y^2 (1 - \rho^2) . $$
The regression function is a straight line, and the conditional variance does not depend on $x$. @fig:ce-bvn-regression shows both facts.

::: figure fig:ce-bvn-regression {fig=p1-bivariate-normal-regression width=1}
The line of conditional means of a bivariate normal pair with $\rho = 0.6$. 800 points, the line $y = 0.6x$ of the conditional means (colour) and the diagonal $y = x$ (dashed). At $x = 1.5$, the conditional density of $Y$ is drawn sideways: normal with the mean $0.9$ and the standard deviation $0.8$.
:::

The slope $\rho$ is smaller than 1 in absolute value. A father who is 2 standard deviations taller than the mean has, on average, a son who is only $2\rho$ standard deviations taller. Galton saw this in 1886 in the heights of parents and children, and he called it regression towards the mean [@galton1886]. It needs no cause in biology: it holds for any pair with $|\rho| < 1$ and equal spreads, also in the other direction. The tallest sons have fathers who are, on average, less tall than they are.

## A worked example: a noisy measurement

A sensor measures a true value $S$ with an independent error $E$, and shows $X = S + E$. Let $S$ have the mean 20 and the standard deviation 2, let $E$ have the mean 0 and the standard deviation 1, and let both be normal, so $(X, S)$ is a bivariate normal pair. Then $\mu_X = 20$, $\sigma_X^2 = 4 + 1 = 5$, and $\operatorname{Cov}(X, S) = \operatorname{Var}(S) = 4$, so $\rho \, \sigma_S / \sigma_X = \operatorname{Cov}(X, S)/\sigma_X^2 = \frac45$. The best estimate of the true value is
$$ \mathbb{E}[S \mid X = x] = 20 + \frac45 (x - 20) , $$
with the mean square error $\sigma_S^2 (1 - \rho^2) = 4 \big(1 - \frac{16}{20}\big) = \frac45$. If the sensor shows 25, the best estimate is 24, not 25. The estimate trusts the reading in the proportion $\frac{4}{4 + 1}$ of the spread of the true values to the spread of the readings, and it pulls the rest back to the mean 20. Its error $\frac45$ is smaller than the error 1 of the raw reading.

::: pitfall pit:ce-two-lines (Two regression lines)
The line of $\mathbb{E}[Y \mid X = x]$ against $x$ is not the line of $\mathbb{E}[X \mid Y = y]$ against $y$, drawn in the same plane. For the standard bivariate normal law the first is $y = \rho x$, and the second is $x = \rho y$, that is, $y = x/\rho$. They agree only when $|\rho| = 1$. To predict $X$ from $Y$, do not invert the formula that predicts $Y$ from $X$.
:::

::: check chk:ce-best-predictor
1. In the four tosses of Section 1, find the best predictor of $Y$ from $X$ and its mean square error.
2. Let $(X, Y)$ be standard bivariate normal with $\rho = 0.5$. Find the best prediction of $Y$ when $X = 2$ and its mean square error, and the best prediction of $X$ when $Y = 2$.
3. Why can the best linear predictor be worse than the best predictor? Use the disc as the example.
:::
