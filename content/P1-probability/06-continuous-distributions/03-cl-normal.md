---
title: The normal law
---

A surveyor measures one angle ten times and gets ten slightly different numbers. The errors come from many small causes: the hand, the air, the scale, the eye. Most errors are small, large errors are rare, and positive and negative errors are equally likely. In 1809 Carl Friedrich Gauss asked which law of errors makes the mean of the measurements the best estimate [@gauss1809]. His answer was a density proportional to $e^{-x^2 / (2\sigma^2)}$, the bell curve. Chapter 11 gives the reason why this law appears so often: a sum of many small independent errors is close to normal, whatever the laws of the errors are.

## The definition

::: definition def:normal-law (Normal distribution)
Let $\mu \in \mathbb{R}$ and $\sigma > 0$. A random variable $X$ has the **normal distribution** with the parameters $\mu$ and $\sigma^2$ if it has the density
$$ f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp\Big( -\frac{(x - \mu)^2}{2 \sigma^2} \Big) , \qquad x \in \mathbb{R} . $$ {#eq:cl-normal-density}
We write $X \sim \mathcal{N}(\mu, \sigma^2)$. The law $\mathcal{N}(0, 1)$ is the **standard normal distribution**, and its density is
$$ \varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2} . $$
:::

The normal law is also called the Gaussian distribution. The letter $Z$ often stands for a standard normal variable. The calculus course met $\varphi$ as an example of an improper integral (@ex:tech-normal-density). The constant in front of the exponential is the one that makes the integral equal to 1.

::: theorem thm:normal-density-integrates (The normal density integrates to 1)
For all $\mu \in \mathbb{R}$ and $\sigma > 0$, the function $f$ of @eq:cl-normal-density satisfies $\int_{-\infty}^{\infty} f(x) \, dx = 1$.
:::

::: proof
The function $f$ is positive and continuous. Substitute $x = \mu + \sigma \sqrt 2 \, u$ on a bounded interval (@cor:ftc-linear-substitution). Then $(x - \mu)^2 / (2\sigma^2) = u^2$ and $dx = \sigma \sqrt 2 \, du$, so for $a < b$
$$ \int_a^b f(x) \, dx = \frac{\sigma \sqrt 2}{\sigma \sqrt{2\pi}} \int_{a'}^{b'} e^{-u^2} \, du = \frac{1}{\sqrt \pi} \int_{a'}^{b'} e^{-u^2} \, du , $$
with $a' = (a - \mu)/(\sigma\sqrt2)$ and $b' = (b - \mu)/(\sigma\sqrt2)$. As $a \to -\infty$ and $b \to \infty$, also $a' \to -\infty$ and $b' \to \infty$. The right side tends to $\frac{1}{\sqrt\pi} \cdot \sqrt\pi = 1$ by the Gaussian integral @eq:tech-gaussian (@thm:gaussian-integral).
:::

So $f$ is a density, and by @thm:quantile-transform there is a random variable with this density. The shape of $f$ follows from the exponent. The density is symmetric about $\mu$, it has its largest value $1/(\sigma\sqrt{2\pi})$ at $\mu$, and it falls fast on both sides. Its second derivative is $f''(x) = \sigma^{-4} \big( (x - \mu)^2 - \sigma^2 \big) f(x)$, so the curve changes from concave to convex at the two points $\mu \pm \sigma$. @fig:cl-normal-family shows the two parameters at work: $\mu$ moves the bell, and $\sigma$ makes it wider and lower.

::: figure fig:cl-normal-family {fig=p1-normal-family width=1}
Normal densities. (a) $\mathcal{N}(\mu, 1)$ for $\mu = -2$, 0 and 2: the same bell moved along the line. (b) $\mathcal{N}(0, \sigma^2)$ for $\sigma = \frac12$, 1 and 2. The height at the centre is $1/(\sigma\sqrt{2\pi})$, so a small $\sigma$ gives a narrow and tall bell, and a large $\sigma$ a wide and flat one.
:::

Examples of variables that are close to normal:

- the error of a careful measurement;
- the height of an adult woman, chosen at random in a large country;
- the sum of the numbers shown by 100 dice (Chapter 11 explains why);
- the position of a small particle in a liquid after some time, along one axis.

A non-example: the income of a person chosen at random. Incomes are positive, and a few people earn far more than the mean. The density has a long tail to the right and no symmetry. A normal law would give negative incomes with a positive probability, and far too few large incomes. The log-normal law of @sec:cl-normal-functions fits incomes better.

## Mean, variance and affine maps

::: proposition prop:cl-standard-normal-moments (Mean and variance of the standard normal law)
If $Z \sim \mathcal{N}(0, 1)$, then $\mathbb{E}[Z] = 0$ and $\operatorname{Var}(Z) = 1$.
:::

::: proof
First, $\int_0^b z \varphi(z) \, dz = \frac{1}{\sqrt{2\pi}} \big( 1 - e^{-b^2/2} \big) \to \frac{1}{\sqrt{2\pi}}$, since $-\varphi$ has the derivative $z \varphi(z)$. By symmetry $\int_{-\infty}^\infty |z| \varphi(z) \, dz = \frac{2}{\sqrt{2\pi}}$ is finite, so $Z$ has a mean. The function $z \varphi(z)$ is odd, so its integrals over $[-b, b]$ are 0, and $\mathbb{E}[Z] = 0$.

For the second moment, integrate by parts on $[-b, b]$ with the factors $z$ and $z \varphi(z) = (-\varphi)'(z)$:
$$ \int_{-b}^{b} z^2 \varphi(z) \, dz = \big[ -z \varphi(z) \big]_{-b}^{b} + \int_{-b}^{b} \varphi(z) \, dz = -2b \varphi(b) + \int_{-b}^{b} \varphi(z) \, dz . $$
As $b \to \infty$, $b \varphi(b) \to 0$, since $b e^{-b^2/2} \le b e^{-b} \to 0$ for $b \ge 2$ (@prop:exp-dominates-polynomials). The last integral tends to 1 by @thm:normal-density-integrates. So $\mathbb{E}[Z^2] = 1$ by @thm:lotus, and $\operatorname{Var}(Z) = 1 - 0^2 = 1$.
:::

Every normal law is a standard normal law, moved and stretched.

::: theorem thm:normal-affine (Affine maps of normal variables)
Let $X \sim \mathcal{N}(\mu, \sigma^2)$, and let $a \neq 0$ and $b$ be real numbers. Then
$$ aX + b \sim \mathcal{N}(a\mu + b, \, a^2 \sigma^2) . $$
In particular, $Z = (X - \mu)/\sigma \sim \mathcal{N}(0, 1)$, and if $Z \sim \mathcal{N}(0, 1)$, then $\mu + \sigma Z \sim \mathcal{N}(\mu, \sigma^2)$.
:::

::: proof
Apply @thm:density-transform with $I = \mathbb{R}$, where the density $f$ of $X$ is continuous, and $g(x) = ax + b$, with $g'(x) = a \neq 0$. Then $J = \mathbb{R}$, $h(y) = (y - b)/a$ and $\lvert h'(y) \rvert = 1/\lvert a \rvert$. So $Y = aX + b$ has the density
$$ f_Y(y) = \frac{1}{\lvert a \rvert \sigma \sqrt{2\pi}} \exp\Big( -\frac{\big( (y - b)/a - \mu \big)^2}{2\sigma^2} \Big) = \frac{1}{\lvert a \rvert \sigma \sqrt{2\pi}} \exp\Big( -\frac{(y - a\mu - b)^2}{2 a^2 \sigma^2} \Big) , $$
since $\big( (y - b)/a - \mu \big)^2 = (y - b - a\mu)^2 / a^2$. This is @eq:cl-normal-density with the mean $a\mu + b$ and the standard deviation $\lvert a \rvert \sigma$. The two special cases are $a = 1/\sigma$, $b = -\mu/\sigma$ and $a = \sigma$, $b = \mu$.
:::

With $X = \mu + \sigma Z$, linearity and @prop:variance-formula give $\mathbb{E}[X] = \mu$ and $\operatorname{Var}(X) = \sigma^2$. So the parameters of $\mathcal{N}(\mu, \sigma^2)$ are its mean and its variance, and $\sigma$ is its standard deviation. The variable $(X - \mu)/\sigma$ is the standardized form of $X$: it measures the distance from the mean in units of the standard deviation.

## The distribution function

::: definition def:standard-normal-cdf (The standard normal distribution function)
The distribution function of $\mathcal{N}(0, 1)$ is
$$ \Phi(x) = \int_{-\infty}^{x} \varphi(t) \, dt = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} \, dt , \qquad x \in \mathbb{R} . $$
:::

By the symmetry of $\varphi$, $\Phi(0) = \frac12$ and $\Phi(-x) = 1 - \Phi(x)$. By @thm:normal-affine, every normal probability is a value of $\Phi$: if $X \sim \mathcal{N}(\mu, \sigma^2)$, then
$$ \mathbb{P}(a < X \le b) = \mathbb{P}\Big( \frac{a - \mu}{\sigma} < Z \le \frac{b - \mu}{\sigma} \Big) = \Phi\Big( \frac{b - \mu}{\sigma} \Big) - \Phi\Big( \frac{a - \mu}{\sigma} \Big) . $$ {#eq:cl-normal-standardize}
The function $\Phi$ has no formula in elementary functions. This is a theorem of differential algebra, and we do not prove it. So $\Phi$ comes from a table or a program. Software often gives the error function $\operatorname{erf}(x) = \frac{2}{\sqrt\pi} \int_0^x e^{-t^2} \, dt$. The substitution $t = u/\sqrt2$ gives the link
$$ \Phi(x) = \frac12 \Big( 1 + \operatorname{erf}\Big( \frac{x}{\sqrt 2} \Big) \Big) . $$ {#eq:cl-phi-erf}
Here is a short table. For negative $x$, use $\Phi(-x) = 1 - \Phi(x)$.

| $x$ | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.25 |
|---|---|---|---|---|---|---|
| $\Phi(x)$ | 0.5000 | 0.5987 | 0.6915 | 0.7734 | 0.8413 | 0.8944 |

| $x$ | 1.5 | 1.645 | 1.96 | 2 | 2.5 | 3 |
|---|---|---|---|---|---|---|
| $\Phi(x)$ | 0.9332 | 0.9500 | 0.9750 | 0.9772 | 0.9938 | 0.9987 |

The table gives the rule of 68, 95 and 99.7. For $X \sim \mathcal{N}(\mu, \sigma^2)$ and $k > 0$, @eq:cl-normal-standardize gives $\mathbb{P}(\lvert X - \mu \rvert \le k\sigma) = \Phi(k) - \Phi(-k) = 2\Phi(k) - 1$. For $k = 1$, 2 and 3 this is about 0.683, 0.954 and 0.997 (@fig:cl-normal-68-95). Only 3 values in 1000 fall more than three standard deviations from the mean. Chebyshev's inequality (@thm:chebyshev-inequality) gives only the bound $1 - \frac19 \approx 0.89$ for $k = 3$, because it holds for every law with a variance.

::: figure fig:cl-normal-68-95 {fig=p1-normal-68-95 width=1}
The normal density with the areas within one, two and three standard deviations of the mean shaded. (a) $\mathbb{P}(\lvert X - \mu \rvert \le \sigma) \approx 0.683$. (b) $\mathbb{P}(\lvert X - \mu \rvert \le 2\sigma) \approx 0.954$. (c) $\mathbb{P}(\lvert X - \mu \rvert \le 3\sigma) \approx 0.997$.
:::

## Computing the distribution function

How does a program find $\Phi(x)$? For $x \ge 0$, $\Phi(x) = \frac12 + \int_0^x \varphi(t) \, dt$, and the integral is over a bounded interval with a smooth integrand. Simpson's rule (@def:simpson-rule) computes it. The package `examples/P1/normalcdf` does this. Its function `Simpson` adds the values of $f$ at the nodes with the weights $1, 4, 2, 4, \ldots, 2, 4, 1$, and then multiplies the sum by $h/3$.

```go file=examples/P1/normalcdf/normalcdf.go region=simpson
h := (b - a) / float64(n)
s := f(a) + f(b)
for k := 1; k < n; k++ {
    if k%2 == 1 {
        s += 4 * f(a+float64(k)*h) // the odd nodes
    } else {
        s += 2 * f(a+float64(k)*h) // the even nodes inside
    }
}
```

The function `Phi` integrates the density from 0 to $x$, and uses the symmetry for negative $x$.

```go file=examples/P1/normalcdf/normalcdf.go region=phi
if x < 0 {
    return 1 - Phi(-x, n) // the symmetry Phi(-x) = 1 - Phi(x)
}
return 0.5 + Simpson(Density, 0, x, n)
```

The Go library has the error function, and @eq:cl-phi-erf turns it into a reference value. The table gives the distance between `Phi(x, n)` and the reference value $\Phi(x)$, for $n$ panels on $[0, x]$.

| $n$ | $x = 1$ | $x = 2$ | $x = 3$ |
|---|---|---|---|
| 2 | $1.8 \cdot 10^{-4}$ | $3.6 \cdot 10^{-3}$ | $3.8 \cdot 10^{-2}$ |
| 4 | $1.1 \cdot 10^{-5}$ | $4.9 \cdot 10^{-5}$ | $1.7 \cdot 10^{-4}$ |
| 8 | $6.6 \cdot 10^{-7}$ | $2.5 \cdot 10^{-6}$ | $8.6 \cdot 10^{-6}$ |
| 16 | $4.1 \cdot 10^{-8}$ | $1.5 \cdot 10^{-7}$ | $5.5 \cdot 10^{-7}$ |
| 32 | $2.6 \cdot 10^{-9}$ | $9.2 \cdot 10^{-9}$ | $3.4 \cdot 10^{-8}$ |
| 64 | $1.6 \cdot 10^{-10}$ | $5.7 \cdot 10^{-10}$ | $2.1 \cdot 10^{-9}$ |

From $n = 8$ on, each doubling of $n$ divides the error by about 16. This is the factor $2^4$ that the error bound of Simpson's rule predicts (@thm:simpson-error). The bound needs the largest value $M_4$ of $\lvert \varphi'''' \rvert$. Four differentiations give $\varphi''''(t) = (t^4 - 6t^2 + 3) \varphi(t)$, and a study of this function shows that its largest absolute value is $3\varphi(0) = 3/\sqrt{2\pi} \approx 1.20$, at $t = 0$. So the error on $[0, x]$ is at most $x h^4 \cdot 1.20 / 180$, with $h = x/n$. For $x = 3$ and $n = 64$ this is $9.6 \cdot 10^{-8}$, while the true error is $2.1 \cdot 10^{-9}$. The bound is safe but pessimistic, since $\varphi''''$ is much smaller than $M_4$ on most of $[0, 3]$. @exr:cl-normalcdf-compute asks for more.

::: example ex:cl-heights (A worked example: heights)
The heights of adult women in a country are close to $\mathcal{N}(165, 7^2)$ in centimetres. Find the fraction of women taller than 180 cm, and the height that 90% of women do not exceed.

By @eq:cl-normal-standardize, $\mathbb{P}(X > 180) = 1 - \Phi\big( \frac{180 - 165}{7} \big) = 1 - \Phi(2.14) \approx 1 - 0.984 = 0.016$. So about 1.6% of the women are taller than 180 cm. For the second question we need $x$ with $\Phi\big( \frac{x - 165}{7} \big) = 0.9$. The table of a program gives $\Phi(1.2816) \approx 0.9000$, so $x = 165 + 7 \cdot 1.2816 \approx 174.0$ cm. This is the 90% quantile of the law. A real population is not exactly normal, and the far tails of the model need care: the model gives a tiny but positive probability to a height of $-10$ cm.
:::

::: pitfall pit:cl-variance-or-sd (Variance or standard deviation)
In $\mathcal{N}(\mu, \sigma^2)$ the second parameter is the variance. So $\mathcal{N}(0, 4)$ has the standard deviation 2, not 4, and $\mathbb{P}(X > 2) = 1 - \Phi(1) \approx 0.16$ for it. Some books and programs use $\sigma$ as the second parameter instead. Mathlib writes `gaussianReal μ v` with the variance `v`, which must be a nonnegative real number. Its case `v = 0` is the point mass at `μ`, which has no density.
:::

::: check chk:cl-normal
1. Let $X \sim \mathcal{N}(10, 4)$. Find $\mathbb{P}(X \le 13)$, $\mathbb{P}(8 < X \le 12)$ and $\mathbb{P}(X > 6)$.
2. Let $Z \sim \mathcal{N}(0, 1)$. Find the law of $3 - 2Z$, and find $c$ with $\mathbb{P}(\lvert Z \rvert \le c) = 0.95$.
3. Simpson's rule with $n = 16$ panels has the error $5.5 \cdot 10^{-7}$ at $x = 3$. Predict the error for $n = 128$, and say why.
:::
