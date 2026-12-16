---
title: The chi-squared law
---

P1 defined the chi-squared law $\chi^2(k)$ as the gamma law $\operatorname{Gamma}(\frac{k}{2}, \frac12)$ (@def:cl-chi-squared), and used the fact that it is the law of a sum of $k$ squared standard normal variables only in examples. This section proves that fact, and a stronger one: the squared length of the projection of a standard normal vector onto a subspace of dimension $r$ has the law $\chi^2(r)$. It ends with the computation of the distribution function and of the tables.

## Sums of squares

Let $V \sim \chi^2(k)$. Its density is
$$ f_k(x) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \, x^{k/2 - 1} e^{-x/2} , \qquad x > 0 . $$ {#eq:sdist-chi-squared-density}

::: proposition prop:sdist-chi-squared-mgf (The mgf of the chi-squared law)
Let $V \sim \chi^2(k)$. Then $M_V(t) = (1 - 2t)^{-k/2}$ for $t < \frac12$, and $\mathbb{E}[V] = k$, $\operatorname{Var}(V) = 2k$.
:::

::: proof
For $t < \frac12$, put $c = \frac12 - t > 0$. The gamma integral $\int_0^\infty x^{a - 1} e^{-cx} \, dx = \Gamma(a) \, c^{-a}$ with $a = \frac{k}{2}$ gives
$$ M_V(t) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \int_0^\infty x^{k/2 - 1} e^{-(1/2 - t)x} \, dx = \frac{(1/2 - t)^{-k/2}}{2^{k/2}} = (1 - 2t)^{-k/2} . $$
The derivatives at 0 are $M_V'(0) = k$ and $M_V''(0) = k(k + 2)$. So $\mathbb{E}[V] = k$ and $\operatorname{Var}(V) = k(k + 2) - k^2 = 2k$. This agrees with the mean $\frac{a}{\lambda}$ and the variance $\frac{a}{\lambda^2}$ of the gamma law (@thm:gamma-mean-variance) for $a = \frac{k}{2}$ and $\lambda = \frac12$.
:::

::: proposition prop:sdist-chi-squared-additive (Sums of chi-squared variables)
1. If $U \sim \chi^2(k)$ and $V \sim \chi^2(m)$ are independent, then $U + V \sim \chi^2(k + m)$.
2. If $Z_1, \ldots, Z_k$ are independent and standard normal, then $Z_1^2 + \cdots + Z_k^2 \sim \chi^2(k)$.
:::

::: proof
For part 1, the mgf of a sum of independent variables is the product of their mgfs (@thm:mgf-sum-independent), so $M_{U+V}(t) = (1 - 2t)^{-k/2}(1 - 2t)^{-m/2} = (1 - 2t)^{-(k+m)/2}$ for $t < \frac12$. This is the mgf of $\chi^2(k + m)$, and the uniqueness theorem (@thm:mgf-uniqueness) gives the law.

For part 2 with $k = 1$, let $Z$ be standard normal, with the density $\varphi$ and the distribution function $\Phi$. For $x > 0$,
$$ \mathbb{P}(Z^2 \le x) = \mathbb{P}(-\sqrt x \le Z \le \sqrt x) = 2\Phi(\sqrt x) - 1 . $$
The derivative is $2\varphi(\sqrt x) \cdot \frac{1}{2\sqrt x} = \frac{1}{\sqrt{2\pi}} x^{-1/2} e^{-x/2}$. Since $\Gamma(\frac12) = \sqrt\pi$, this is $f_1(x)$ of @eq:sdist-chi-squared-density, so $Z^2 \sim \chi^2(1)$. The squares $Z_1^2, \ldots, Z_k^2$ are independent, as functions of independent variables (@prop:jd-functions-independent), and part 1 with induction on $k$ gives the general case.
:::

So $\chi^2(k)$ is the law of the squared length $\lVert \mathbf{Z} \rVert^2$ of a standard normal vector in $\mathbb{R}^k$. The number $k$ is the degrees of freedom: the number of independent squares in the sum. @fig:sdist-chi-squared shows the densities. For $k = 1$ the density is infinite at 0, for $k = 2$ it is the exponential density $\frac12 e^{-x/2}$, and for $k \ge 3$ it rises from 0 to a peak at $x = k - 2$. By the central limit theorem, $\frac{V - k}{\sqrt{2k}}$ is close to $\mathcal{N}(0, 1)$ for a large $k$, since $V$ is a sum of $k$ i.i.d. terms with the mean 1 and the variance 2.

::: figure fig:sdist-chi-squared {fig=p2-sdist-chi-squared width=1}
The densities of $\chi^2(k)$ for $k = 1, 2, 3, 5, 10$. The density of $\chi^2(1)$ tends to infinity at 0 and the density of $\chi^2(2)$ is $\frac12 e^{-x/2}$. For $k \ge 3$ the peak is at $x = k - 2$, marked by a dot. The mean is $k$ and the standard deviation is $\sqrt{2k}$, so the law moves right and widens as $k$ grows.
:::

The mean $k$ and the standard deviation $\sqrt{2k}$ say something about high dimensions. A standard normal vector in $\mathbb{R}^k$ has the squared length $k \pm \sqrt{2k}$, so its length is close to $\sqrt k$, with a relative spread that tends to 0. In $\mathbb{R}^{100}$, almost all the probability lies in a thin shell around the sphere of the radius 10, far from the origin where the density is largest.

::: example ex:sdist-darts (How far from the centre?)
Kenji throws darts at a target. The point where a dart lands is $(X, Y)$ with $X$ and $Y$ independent and $\mathcal{N}(0, \sigma^2)$, where $\sigma = 3$ cm. The squared distance from the centre is $R^2 = X^2 + Y^2$, and $\frac{R^2}{\sigma^2} = (\frac{X}{\sigma})^2 + (\frac{Y}{\sigma})^2 \sim \chi^2(2)$. This is the exponential law with the mean 2, so
$$ \mathbb{P}(R > r) = \mathbb{P}\Big(\chi^2(2) > \frac{r^2}{\sigma^2}\Big) = e^{-r^2 / (2\sigma^2)} . $$
A dart lands farther than $2\sigma = 6$ cm from the centre with the probability $e^{-2} \approx 0.135$. The circle that holds 95 percent of the darts has the radius $r$ with $e^{-r^2/18} = 0.05$, so $r = 3\sqrt{2 \ln 20} \approx 7.34$ cm. One coordinate by itself stays within $1.96\sigma = 5.88$ cm with the probability 0.95. The circle must be larger, because both coordinates must stay inside it at the same time.
:::

## Projections of normal vectors

::: theorem thm:sdist-projection-chi-squared (The squared length of a projected normal vector)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$, and let $P$ be the projection matrix onto a subspace $L$ of dimension $r$, with $1 \le r < n$. Then

1. $\lVert P\mathbf{Z} \rVert^2 = \mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(r)$ and $\lVert (I - P)\mathbf{Z} \rVert^2 \sim \chi^2(n - r)$;
2. $P\mathbf{Z}$ and $(I - P)\mathbf{Z}$ are independent, and so are their squared lengths;
3. $r = \operatorname{rank} P = \operatorname{tr} P$.
:::

::: proof
Take an orthonormal basis $\mathbf{u}_1, \ldots, \mathbf{u}_r$ of $L$ and extend it to an orthonormal basis $\mathbf{u}_1, \ldots, \mathbf{u}_n$ of $\mathbb{R}^n$ (@cor:orth-basis-exists). Let $W_i = \mathbf{u}_i^{\mathsf T}\mathbf{Z}$. By @eq:sdist-coordinates, $W_1, \ldots, W_n$ are independent and standard normal. The projection keeps the coordinates along $L$ and drops the others:
$$ P\mathbf{Z} = \sum_{i=1}^r W_i \mathbf{u}_i , \qquad (I - P)\mathbf{Z} = \sum_{i=r+1}^n W_i \mathbf{u}_i . $$
The $\mathbf{u}_i$ are orthonormal, so $\lVert P\mathbf{Z} \rVert^2 = W_1^2 + \cdots + W_r^2$, which is $\chi^2(r)$ by @prop:sdist-chi-squared-additive. In the same way $\lVert (I - P)\mathbf{Z} \rVert^2 = W_{r+1}^2 + \cdots + W_n^2 \sim \chi^2(n - r)$. Since $P$ is symmetric and $P^2 = P$, also $\lVert P\mathbf{Z} \rVert^2 = \mathbf{Z}^{\mathsf T}P^{\mathsf T}P\mathbf{Z} = \mathbf{Z}^{\mathsf T}P\mathbf{Z}$. This proves part 1.

The vector $P\mathbf{Z}$ is a function of $(W_1, \ldots, W_r)$ and $(I - P)\mathbf{Z}$ is a function of $(W_{r+1}, \ldots, W_n)$. These two groups of independent variables have no common member, so the two functions are independent (@prop:jd-functions-independent). This is part 2.

For part 3, the rank of $P$ is the dimension $r$ of its image $L$ (@def:rank). In the basis $\mathbf{u}_1, \ldots, \mathbf{u}_n$, $P$ is diagonal with $r$ entries 1 and $n - r$ entries 0, and similar matrices have the same trace (@prop:similar-trace). So $\operatorname{tr} P = r$.
:::

Part 3 gives a fast way to count the degrees of freedom: compute a trace. It also gives the mean at once, since $\mathbb{E}[\mathbf{Z}^{\mathsf T}P\mathbf{Z}] = \sum_{i,j} P_{ij} \, \mathbb{E}[Z_iZ_j] = \sum_i P_{ii} = \operatorname{tr} P$. The degrees of freedom of a sum of squares are the dimension of the subspace where the vector lives, not the number of squares that we write. Chapter 12 applies the theorem to the projections of the linear model.

## Computing the distribution function

We write $\chi^2_{k,\alpha}$ for the upper point of $\chi^2(k)$: the number with $\mathbb{P}(V > \chi^2_{k,\alpha}) = \alpha$. In the same way $z_\alpha$ is the upper point of $\mathcal{N}(0, 1)$, with $1 - \Phi(z_\alpha) = \alpha$. Since $\chi^2(1)$ is the law of $Z^2$, $\chi^2_{1,\alpha} = z_{\alpha/2}^2$: for example $\chi^2_{1,0.05} = 1.95996^2 = 3.84146$. For $k = 2$ the law is exponential, and $\chi^2_{2,\alpha} = -2\ln\alpha$. For other $k$ we need a program, and the program needs the distribution function.

The substitution $t = \frac{u}{2}$ in the integral of the density gives
$$ \mathbb{P}(V \le x) = \frac{1}{\Gamma(k/2)} \int_0^{x/2} t^{k/2 - 1} e^{-t} \, dt = P\Big(\frac{k}{2}, \frac{x}{2}\Big) , $$
where $P$ is the regularized incomplete gamma function
$$ P(a, x) = \frac{1}{\Gamma(a)} \int_0^x t^{a - 1} e^{-t} \, dt , \qquad Q(a, x) = 1 - P(a, x) , \qquad a > 0 , \ x \ge 0 . $$ {#eq:sdist-incomplete-gamma}
An integration by parts gives $\int_0^x t^{a-1}e^{-t} \, dt = \frac{x^a e^{-x}}{a} + \frac1a \int_0^x t^a e^{-t} \, dt$. Repeat it on the last integral, again and again, and divide by $\Gamma(a)$:
$$ P(a, x) = \frac{x^a e^{-x}}{\Gamma(a + 1)} \sum_{n=0}^\infty \frac{x^n}{(a + 1)(a + 2) \cdots (a + n)} . $$ {#eq:sdist-gamma-series}
The ratio of two terms is $\frac{x}{a + n}$, so the series converges for every $x$. For $x < a + 1$ the terms decrease from the start, and 20 to 40 terms give the full precision of a float64. For a large $x$ the series needs about $x$ terms, and $P$ is close to 1, so $Q = 1 - P$ loses its relative precision. There, Legendre's continued fraction [@olver2026, §8.9] gives $Q$ directly:
$$ Q(a, x) = \frac{x^a e^{-x}}{\Gamma(a)} \cdot \cfrac{1}{x + 1 - a - \cfrac{1 \cdot (1 - a)}{x + 3 - a - \cfrac{2 \cdot (2 - a)}{x + 5 - a - \cdots}}} . $$ {#eq:sdist-gamma-fraction}
It converges fast for $x > a + 1$. We compute it from the top down with the modified method of Lentz [@press2007, §5.2]. The method keeps the ratios $C_n$ and $D_n$ of consecutive numerators and denominators of the convergents, so it needs no large numbers, and it stops when the convergent no longer changes.

::: algorithm alg:sdist-incomplete-gamma (The regularized incomplete gamma function)
Input: $a > 0$ and $x \ge 0$. Output: $P(a, x)$ and $Q(a, x)$, each with a small relative error.

1. If $x = 0$, return $P = 0$ and $Q = 1$. Compute the front factor $w = \exp(a\ln x - x - \ln\Gamma(a))$.
2. If $x < a + 1$: set $\tau = \frac1a$ and $s = \tau$.
3. | For $n = 1, 2, \ldots$: set $\tau = \tau \cdot \frac{x}{a + n}$ and $s = s + \tau$. Stop when $|\tau| < \varepsilon |s|$.
4. | Return $P = sw$ and $Q = 1 - P$.
5. Otherwise: set $b = x + 1 - a$, $C = 10^{300}$, $D = \frac1b$ and $h = D$.
6. | For $n = 1, 2, \ldots$: set $a_n = -n(n - a)$, $b = b + 2$, $D = \frac{1}{a_nD + b}$, $C = b + \frac{a_n}{C}$ and $h = hCD$. Stop when $|CD - 1| < \varepsilon$.
7. | Return $Q = hw$ and $P = 1 - Q$.
:::

In step 6 a denominator $a_nD + b$ or a value of $C$ that is 0 is replaced by $10^{-300}$; this keeps the method going when a convergent is undefined. The tolerance is $\varepsilon = 10^{-15}$. The two loops in Go:

```go file=examples/P2/dist/incgamma.go region=incgamma-series
term := 1 / a // the term n = 0, divided by a for Gamma(a + 1) = a Gamma(a)
sum := term
for n := 1; n < maxIter; n++ {
    term *= x / (a + float64(n))
    sum += term
    if math.Abs(term) < eps*math.Abs(sum) {
        break
    }
}
return sum * gammaFront(a, x)
```

```go file=examples/P2/dist/incgamma.go region=incgamma-cf
b := x + 1 - a
c := 1 / tiny
d := 1 / b
h := d
for n := 1; n < maxIter; n++ {
    an := -float64(n) * (float64(n) - a) // the n-th numerator
    b += 2                               // the n-th denominator
    d = an*d + b
    if math.Abs(d) < tiny {
        d = tiny
    }
    c = b + an/c
    if math.Abs(c) < tiny {
        c = tiny
    }
    d = 1 / d
    delta := d * c
    h *= delta
    if math.Abs(delta-1) < eps {
        break
    }
}
return h * gammaFront(a, x)
```

Then `ChiSquaredCDF(x, k)` returns $P(\frac k2, \frac x2)$ and `ChiSquaredSF(x, k)` returns $Q(\frac k2, \frac x2)$. The tests of the package check the closed forms $P(1, x) = 1 - e^{-x}$, $P(\frac12, x) = \operatorname{erf}(\sqrt x)$ and, for an even $k$, the Poisson sum $Q(\frac k2, \frac x2) = \sum_{j < k/2} e^{-x/2} \frac{(x/2)^j}{j!}$, each to a relative error of at most $10^{-12}$. @sec:sdist-f inverts these functions to get the upper points.

::: check chk:sdist-chi-squared
1. Let $Z_1, Z_2, Z_3$ be independent and standard normal. Give the law, the mean and the variance of $Z_1^2 + Z_2^2 + Z_3^2$.
2. Let $P$ be the projection matrix onto the plane $x_1 + x_2 + x_3 + x_4 = 0$ in $\mathbb{R}^4$. What is the law of $\mathbf{Z}^{\mathsf T}P\mathbf{Z}$, and what is $\operatorname{tr} P$?
3. Find $\chi^2_{2,0.01}$ and check that $\chi^2_{1,0.05}$ is the square of $z_{0.025} = 1.96$.
:::
