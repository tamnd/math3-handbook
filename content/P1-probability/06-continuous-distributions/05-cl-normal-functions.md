---
title: Laws derived from the normal law
---

A player throws darts at the centre of a board. The horizontal and the vertical errors are independent and standard normal, in some unit. The distance from the centre is $R = \sqrt{X^2 + Y^2}$. What is its law? Squares, sums of squares and quotients of normal variables come up often in statistics and in physics. This section studies the chi-squared, Cauchy and log-normal laws, and names two more.

## The chi-squared law

Let $Z \sim \mathcal{N}(0, 1)$. Its square $Z^2$ is nonnegative, and its density is
$$ f_{Z^2}(y) = \frac{1}{\sqrt{2\pi y}} \, e^{-y/2} , \qquad y > 0 , $$
by the method of @ex:rv-square (@exr:cl-normal-square asks for the proof). Up to a constant, this is $y^{1/2 - 1} e^{-y/2}$, a gamma density with the shape $\frac12$ and the rate $\frac12$. Since $\Gamma(\frac12) = \sqrt\pi$ (@ex:tech-gamma-half), the constants agree too. Sums of such squares give the next family.

::: definition def:cl-chi-squared (Chi-squared distribution)
Let $k \ge 1$ be an integer. The **chi-squared distribution** with $k$ degrees of freedom is $\operatorname{Gamma}(\frac{k}{2}, \frac12)$, the law with the density
$$ f(x) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \, x^{k/2 - 1} e^{-x/2} , \qquad x > 0 , $$
and $f(x) = 0$ for $x \le 0$. We write $\chi^2(k)$.
:::

By @thm:gamma-mean-variance, $\chi^2(k)$ has the mean $\frac{k/2}{1/2} = k$ and the variance $\frac{k/2}{1/4} = 2k$. The law $\chi^2(2)$ is $\operatorname{Gamma}(1, \frac12) = \operatorname{Exp}(\frac12)$. @fig:cl-chi-squared shows the densities for a few values of $k$. Chapter 7 proves that a sum of independent gamma variables with the same rate is gamma, with the shapes added. With @exr:cl-normal-square this gives the following fact, which we use here only in examples.

If $Z_1, \ldots, Z_k$ are independent and standard normal, then $Z_1^2 + \cdots + Z_k^2 \sim \chi^2(k)$.

Panel (b) of @fig:cl-chi-squared checks the fact for $k = 3$ by simulation. Karl Pearson found the chi-squared law in 1900, as the law of his measure of the fit between observed and predicted counts [@pearson1900]. The sum $\sum (\text{observed} - \text{predicted})^2 / \text{predicted}$ of @sec:dl-rare-events is this measure. For many observations it has roughly a chi-squared law, with the number of cells, minus 1, minus the number of fitted parameters, as the degrees of freedom.

::: figure fig:cl-chi-squared {fig=p1-chi-squared width=1}
(a) The chi-squared densities for $k = 1$, 2, 3 and 6 degrees of freedom. The density of $\chi^2(1)$ is unbounded at 0, $\chi^2(2)$ is exponential, and for $k \ge 3$ the peak is at $k - 2$. (b) A histogram of 20000 simulated values of $Z_1^2 + Z_2^2 + Z_3^2$, with independent standard normal $Z_i$, scaled to the area 1. The density of $\chi^2(3)$ lies on it.
:::

::: example ex:cl-dart (A worked example: the dart)
The errors $X$ and $Y$ of a dart are independent and $\mathcal{N}(0, 1)$, in centimetres. Find the probability that the dart lands more than 2 cm from the centre, and the median distance.

The square of the distance is $R^2 = X^2 + Y^2 \sim \chi^2(2) = \operatorname{Exp}(\frac12)$. So $\mathbb{P}(R > 2) = \mathbb{P}(R^2 > 4) = e^{-4/2} = e^{-2} \approx 0.135$. The median $m$ of $R$ satisfies $\mathbb{P}(R^2 > m^2) = e^{-m^2/2} = \frac12$, so $m = \sqrt{2 \ln 2} \approx 1.18$ cm. For a single coordinate, $\mathbb{P}(\lvert X \rvert > 2) \approx 0.046$ only. The distance in the plane is larger, since both errors add to it.
:::

A non-example: if $X \sim \mathcal{N}(1, 1)$, then $X^2$ is not chi-squared. Its mean is $\mathbb{E}[X^2] = 1 + 1 = 2$, while $\chi^2(1)$ has the mean 1. The chi-squared law needs standard normal variables, with the mean 0 and the variance 1.

## The Cauchy law

A lighthouse stands at the distance $\gamma$ from a straight shore, opposite the point $x_0$ of the shore. Its lamp turns, and at a random moment it sends one flash in a direction at the angle $\Theta$ to the perpendicular, uniform in $(-\frac\pi2, \frac\pi2)$. The flash hits the shore at the point $x_0 + \gamma \tan \Theta$. Chapter 4 met the law of $\tan\Theta$ as the standard Cauchy law (@ex:exp-cauchy).

::: definition def:cauchy-law (Cauchy distribution)
Let $x_0 \in \mathbb{R}$ and $\gamma > 0$. A random variable $X$ has the **Cauchy distribution** with the centre $x_0$ and the scale $\gamma$ if it has the density
$$ f(x) = \frac{\gamma}{\pi \big( \gamma^2 + (x - x_0)^2 \big)} , \qquad x \in \mathbb{R} . $$
We write $X \sim \operatorname{Cauchy}(x_0, \gamma)$. The law $\operatorname{Cauchy}(0, 1)$ is the standard Cauchy law.
:::

::: proposition prop:cl-cauchy-tangent (The lighthouse)
Let $\Theta \sim \operatorname{Unif}(-\frac\pi2, \frac\pi2)$, $x_0 \in \mathbb{R}$ and $\gamma > 0$. Then $x_0 + \gamma \tan\Theta \sim \operatorname{Cauchy}(x_0, \gamma)$. The distribution function of $\operatorname{Cauchy}(x_0, \gamma)$ is
$$ F(x) = \frac12 + \frac1\pi \arctan\Big( \frac{x - x_0}{\gamma} \Big) . $$
:::

::: proof
Apply @thm:density-transform with $I = (-\frac\pi2, \frac\pi2)$, the density $\frac1\pi$ of $\Theta$ on $I$, and $g(\theta) = x_0 + \gamma \tan\theta$. Then $g'(\theta) = \gamma / \cos^2\theta > 0$, $J = \mathbb{R}$, and the inverse is $h(x) = \arctan\big( (x - x_0)/\gamma \big)$, with
$$ h'(x) = \frac{1}{\gamma} \cdot \frac{1}{1 + (x - x_0)^2 / \gamma^2} = \frac{\gamma}{\gamma^2 + (x - x_0)^2} . $$
So the density of $g(\Theta)$ is $\frac1\pi h'(x)$, which is the Cauchy density. Since $h$ is increasing, $\mathbb{P}(g(\Theta) \le x) = \mathbb{P}(\Theta \le h(x)) = \big( h(x) + \frac\pi2 \big) / \pi$, which is the formula for $F$.
:::

The Cauchy density looks like a normal density: it is symmetric, with one peak (@fig:cl-cauchy-normal). Its tails are much heavier. For the standard Cauchy law, $\mathbb{P}(\lvert X \rvert > x) = 1 - \frac2\pi \arctan x$, which behaves like $\frac{2}{\pi x}$ for large $x$. At $x = 3$ this is 0.205, against 0.0027 for the standard normal law. At $x = 6$ it is 0.105, against $2 \cdot 10^{-9}$. These tails are the reason why the Cauchy law has no mean (@ex:exp-cauchy). The median $x_0$ and the quartiles $x_0 \pm \gamma$ exist, and they describe the law instead of a mean and a standard deviation.

::: figure fig:cl-cauchy-normal {fig=p1-cauchy-normal width=1}
The standard Cauchy law and the standard normal law. (a) The densities: the Cauchy peak is lower, $\frac1\pi \approx 0.32$ against $0.40$, and its tails are higher. (b) The tails $\mathbb{P}(\lvert X \rvert > x)$ on a logarithmic scale. The normal tail falls faster than every power of $x$, while the Cauchy tail falls only like $\frac{2}{\pi x}$.
:::

The Cauchy law also arises from normal variables. If $Z_1$ and $Z_2$ are independent and standard normal, then $Z_1 / Z_2$ is standard Cauchy, and Chapter 7 proves this. With the convolutions of Chapter 7 one can show that the mean of $n$ independent standard Cauchy variables is again standard Cauchy. So the average of Cauchy measurements is no better than a single measurement, and the law of large numbers of Chapter 10 fails without a mean.

## The log-normal law, and the t and F laws

Many positive quantities are products of many factors: incomes, the sizes of particles after many breakings, the prices of shares after many days. Their logarithms are sums, so they are often close to normal. If $X \sim \mathcal{N}(\mu, \sigma^2)$, then $Y = e^X$ has the log-normal law. By @thm:density-transform with $g = \exp$ and $h = \ln$, its density is
$$ f_Y(y) = \frac{1}{y \sigma \sqrt{2\pi}} \exp\Big( -\frac{(\ln y - \mu)^2}{2\sigma^2} \Big) , \qquad y > 0 . $$
Its median is $e^\mu$, and its mean is $e^{\mu + \sigma^2/2}$, which is larger (@exr:cl-lognormal). The long tail to the right pulls the mean above the median, as for incomes.

Two more laws are built from normal variables, and a statistics course uses them in tests. Let $Z$ be standard normal and $V \sim \chi^2(k)$, independent of $Z$. The law of $Z / \sqrt{V / k}$ is Student's t law with $k$ degrees of freedom. William Gosset found it in 1908 and published it under the name Student [@student1908]. For $k = 1$ it is the standard Cauchy law, and as $k \to \infty$ it tends to the standard normal law. A quotient $(V_1 / k_1) / (V_2 / k_2)$ of independent chi-squared variables divided by their degrees of freedom has the F law. We do not need their densities in this book.

::: pitfall pit:cl-chi-squared-conditions (When a sum of squares is not chi-squared)
The law $\chi^2(k)$ is the law of a sum of squares of $k$ independent standard normal variables. If the variables have other means or variances, or if they depend on each other, the sum of squares has another law. For example, $(2Z)^2 = 4Z^2$ has the mean 4, not 1. Divide each variable by its standard deviation first. Dependence matters too: $Z^2 + Z^2 = 2Z^2$ has the variance 8, while $\chi^2(2)$ has the variance 4.
:::

::: check chk:cl-normal-functions
1. Let $V \sim \chi^2(4)$. Find $\mathbb{E}[V]$, $\operatorname{Var}(V)$ and $\mathbb{P}(V > 4)$. Use $\Gamma(2) = 1$.
2. Find the quartiles of $\operatorname{Cauchy}(1, 2)$, and the probability $\mathbb{P}(X > 3)$ for it.
3. Let $Y$ be log-normal with $\mu = 0$ and $\sigma = 1$. Find $\mathbb{P}(Y \le 1)$ and $\mathbb{P}(Y > e^2)$.
:::
