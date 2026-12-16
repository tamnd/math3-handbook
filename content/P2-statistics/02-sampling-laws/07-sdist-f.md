---
title: Snedecor's F
---

Tom and Lan run two machines that cut steel rods. Do the machines have the same precision? Each takes a sample of rods and computes a sample variance. By @thm:sdist-normal-sample, each sample variance is a multiple of a chi-squared variable, and the two are independent. The ratio of two independent chi-squared variables, each divided by its degrees of freedom, has the $F$ law of this section. The same ratio compares the parts of the variation in the analysis of variance of Chapter 11 and in the linear model of Chapter 12. The section also computes the distribution functions of $t$ and $F$ and the points of all the tables.

## The definition and the density

::: definition def:sdist-f (The $F$ law)
Let $U$ and $V$ be independent, with $U \sim \chi^2(m)$ and $V \sim \chi^2(n)$. The law of
$$ F = \frac{U / m}{V / n} $$
is the **F distribution** with $m$ and $n$ degrees of freedom. We write $F \sim F(m, n)$, and $F_{m,n,\alpha}$ for its upper point, with $\mathbb{P}(F > F_{m,n,\alpha}) = \alpha$.
:::

The order of $m$ and $n$ matters: $m$ belongs to the numerator and $n$ to the denominator. Each of $\frac Um$ and $\frac Vn$ has the mean 1, so $F$ is near 1 when $m$ and $n$ are large.

::: proposition prop:sdist-f-density (The density of the $F$ law and its link with the beta law)
Let $F \sim F(m, n)$. Then $F$ has the density
$$ f_{m,n}(x) = \frac{(m/n)^{m/2}}{\mathrm{B}(\frac m2, \frac n2)} \, x^{m/2 - 1} \Big(1 + \frac{m}{n}x\Big)^{-(m+n)/2} , \qquad x > 0 , $$ {#eq:sdist-f-density}
and the variable $Y = \frac{mF}{mF + n}$ has the law $\operatorname{Beta}(\frac m2, \frac n2)$.
:::

::: proof
Write $F = \frac{U/m}{V/n}$ as in the definition. The pair $(U, V)$ has the density $g_m(u) g_n(v)$ on $(0, \infty)^2$, with $g_k$ as in @eq:sdist-chi-squared-density. Change the variables to $x = \frac{nu}{mv}$ and $w = v$. The inverse is $u = \frac mn xw$, $v = w$, with the Jacobian $\frac mn w$. By @thm:jd-change-of-variables, $(F, W)$ has the density $g_m(\frac mn xw) \, g_n(w) \frac mn w$. Integrate out $w$:
$$ f_{m,n}(x) = \frac{(m/n)^{m/2} x^{m/2 - 1}}{2^{(m+n)/2} \Gamma(\frac m2)\Gamma(\frac n2)} \int_0^\infty w^{\frac{m+n}{2} - 1} \exp\Big(-\frac w2\Big(1 + \frac mn x\Big)\Big) \, dw . $$
The gamma integral gives $\Gamma(\frac{m+n}{2}) \, 2^{(m+n)/2} (1 + \frac mn x)^{-(m+n)/2}$, and $\mathrm{B}(a, b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a + b)}$ (@eq:cl-beta-gamma) gives @eq:sdist-f-density.

For the beta law, note that $Y = \frac{mF}{mF + n} = \frac{U}{U + V}$. The map $x \mapsto y = \frac{mx}{mx + n}$ is increasing from $(0, \infty)$ onto $(0, 1)$, with the inverse $x = \frac nm \frac{y}{1 - y}$ and $\frac{dx}{dy} = \frac nm \frac{1}{(1 - y)^2}$. Also $1 + \frac mn x = \frac{1}{1 - y}$. So $Y$ has the density
$$ f_{m,n}\Big(\frac nm \frac{y}{1 - y}\Big) \frac nm \frac{1}{(1 - y)^2} = \frac{1}{\mathrm{B}(\frac m2, \frac n2)} \Big(\frac{y}{1 - y}\Big)^{m/2 - 1} (1 - y)^{(m+n)/2} \frac{1}{(1 - y)^2} = \frac{y^{m/2 - 1}(1 - y)^{n/2 - 1}}{\mathrm{B}(\frac m2, \frac n2)} , $$
which is the density of $\operatorname{Beta}(\frac m2, \frac n2)$ (@def:beta-law).
:::

@fig:sdist-f-densities shows four of the densities. For $m = 1$ and $m = 2$ the density is largest at 0. For $m \ge 3$ it has a peak at $\frac{m - 2}{m} \frac{n}{n + 2}$, below 1.

::: figure fig:sdist-f-densities {fig=p2-sdist-f-densities width=1}
The densities of $F(1, 10)$, $F(3, 20)$, $F(10, 10)$ and $F(30, 60)$ on $0 < x \le 4$. The upper 5 percent point of each law is marked on the axis: 4.965, 3.098, 2.978 and 1.649. As both degrees of freedom grow, the law concentrates near 1.
:::

## Two identities

::: proposition prop:sdist-t-squared-f (Squares and reciprocals)
1. If $T \sim t(k)$, then $T^2 \sim F(1, k)$.
2. If $F \sim F(m, n)$, then $\frac1F \sim F(n, m)$.

So $F_{1,k,\alpha} = t_{k,\alpha/2}^2$ and $F_{m,n,1-\alpha} = \frac{1}{F_{n,m,\alpha}}$.
:::

::: proof
For part 1, write $T = \frac{Z}{\sqrt{V/k}}$. Then $T^2 = \frac{Z^2/1}{V/k}$, where $Z^2 \sim \chi^2(1)$ (@prop:sdist-chi-squared-additive) is independent of $V \sim \chi^2(k)$. This is the definition of $F(1, k)$. For part 2, $\frac1F = \frac{V/n}{U/m}$ is a ratio of the same form with the roles of $U$ and $V$ exchanged.

For the points: $\mathbb{P}(T^2 > t_{k,\alpha/2}^2) = \mathbb{P}(|T| > t_{k,\alpha/2}) = \alpha$, by the symmetry of $t(k)$. And $\mathbb{P}(F < \frac{1}{F_{n,m,\alpha}}) = \mathbb{P}(\frac1F > F_{n,m,\alpha}) = \alpha$, so $\frac{1}{F_{n,m,\alpha}}$ is the point with the probability $1 - \alpha$ above it.
:::

For example $t_{10,0.025}^2 = 2.2281^2 = 4.965 = F_{1,10,0.05}$. Tables of $F$ give only upper points with small $\alpha$; part 2 gives the lower points.

## The ratio of two sample variances

Let $X_1, \ldots, X_{n_1}$ be i.i.d. $\mathcal{N}(\mu_1, \sigma_1^2)$ and $Y_1, \ldots, Y_{n_2}$ be i.i.d. $\mathcal{N}(\mu_2, \sigma_2^2)$, with the two samples independent. By @thm:sdist-normal-sample, $\frac{(n_1 - 1)S_1^2}{\sigma_1^2} \sim \chi^2(n_1 - 1)$ and $\frac{(n_2 - 1)S_2^2}{\sigma_2^2} \sim \chi^2(n_2 - 1)$, and they are independent. Divide each by its degrees of freedom:
$$ \frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2} \sim F(n_1 - 1, n_2 - 1) . $$ {#eq:sdist-variance-ratio}
When $\sigma_1 = \sigma_2$, the ratio $\frac{S_1^2}{S_2^2}$ of the two sample variances has the law $F(n_1 - 1, n_2 - 1)$, whatever the common value of $\sigma$ and the means.

::: example ex:sdist-two-machines (Comparing two machines)
Tom measures 10 rods from his machine and Lan measures 15 rods from hers. They find $s_1^2 = 0.042$ and $s_2^2 = 0.020$ square millimetres, a ratio of 2.10. If the machines have the same $\sigma$, the ratio is a value of $F(9, 14)$. The upper and lower 2.5 percent points are $F_{9,14,0.025} = 3.209$ and $F_{9,14,0.975} = \frac{1}{F_{14,9,0.025}} = \frac{1}{3.798} = 0.263$. The value 2.10 lies between them: $\mathbb{P}(F > 2.10) = 0.103$ for $F \sim F(9, 14)$. Ten and fifteen rods cannot tell a ratio of 2 in the variances from chance.
:::

::: pitfall pit:sdist-f-order (Which degrees of freedom come first)
$F(9, 14)$ and $F(14, 9)$ are different laws: their upper 2.5 percent points are 3.209 and 3.798. The first number belongs to the variance in the numerator. A common error in the example above is to put Lan's sample in the numerator and keep Tom's degrees of freedom first. A second error is to look up a lower point in a table of upper points; use $F_{m,n,1-\alpha} = \frac{1}{F_{n,m,\alpha}}$ with the degrees exchanged. The ratio of variances is also not robust: for data with heavy tails its law is far from $F$, for the reason of @pit:sdist-variance-not-robust.
:::

## Computing the distribution functions

By @prop:sdist-f-density, $\mathbb{P}(F \le x) = \mathbb{P}(Y \le \frac{mx}{mx + n})$ for a beta variable $Y$. The distribution function of the beta law is the regularized incomplete beta function
$$ I_x(a, b) = \frac{1}{\mathrm{B}(a, b)} \int_0^x t^{a-1}(1 - t)^{b-1} \, dt , \qquad 0 \le x \le 1 , $$
so $\mathbb{P}(F \le x) = I_{mx/(mx+n)}(\frac m2, \frac n2)$. For $t$, part 1 of @prop:sdist-t-squared-f and the symmetry give, for $x \ge 0$,
$$ \mathbb{P}(T > x) = \frac12 \mathbb{P}(F(1, k) > x^2) = \frac12 I_{k/(k + x^2)}\Big(\frac k2, \frac12\Big) , $$ {#eq:sdist-t-tail}
where the last step uses $1 - I_x(a, b) = I_{1-x}(b, a)$, which follows from the substitution $t \mapsto 1 - t$.

To compute $I_x(a, b)$ we use a continued fraction [@olver2026, §8.17(v)]:
$$ I_x(a, b) = \frac{x^a(1 - x)^b}{a \, \mathrm{B}(a, b)} \cdot \cfrac{1}{1 + \cfrac{d_1}{1 + \cfrac{d_2}{1 + \cdots}}} , $$ {#eq:sdist-beta-fraction}
with $d_{2m+1} = -\frac{(a + m)(a + b + m)x}{(a + 2m)(a + 2m + 1)}$ and $d_{2m} = \frac{m(b - m)x}{(a + 2m - 1)(a + 2m)}$. It converges fast for $x < \frac{a + 1}{a + b + 2}$, the point near the mean of the beta law. For larger $x$ we compute $I_{1-x}(b, a)$ instead, which puts the argument on the good side.

::: algorithm alg:sdist-incomplete-beta (The regularized incomplete beta function)
Input: $a > 0$, $b > 0$ and $0 \le x \le 1$. Output: $I_x(a, b)$.

1. If $x = 0$, return 0. If $x = 1$, return 1.
2. If $x \ge \frac{a + 1}{a + b + 2}$, return $1 - I_{1-x}(b, a)$, computed by steps 3 to 5 with $a$ and $b$ exchanged and $1 - x$ for $x$.
3. Set $w = \exp\big(\ln\Gamma(a + b) - \ln\Gamma(a) - \ln\Gamma(b) + a\ln x + b\ln(1 - x)\big)$, $C = 1$, $D = \frac{1}{1 + d_1}$ and $h = D$.
4. For $m = 1, 2, \ldots$: for $d = d_{2m}$ and then $d = d_{2m+1}$, set $D = \frac{1}{1 + dD}$, $C = 1 + \frac dC$ and $h = hCD$. Stop when $|CD - 1| < \varepsilon$.
5. Return $\frac{wh}{a}$.
:::

As in @alg:sdist-incomplete-gamma, a value 0 of $C$ or of $1 + dD$ is replaced by $10^{-300}$. The Go code:

```go file=examples/P2/dist/incbeta.go region=incbeta
switch {
case x <= 0:
    return 0
case x >= 1:
    return 1
case x < (a+1)/(a+b+2): // the fraction converges fast on this side
    return betaFront(a, b, x) * betaFraction(a, b, x) / a
default: // use I_x(a, b) = 1 - I_{1-x}(b, a)
    return 1 - betaFront(a, b, x)*betaFraction(b, a, 1-x)/b
}
```

```go file=examples/P2/dist/incbeta.go region=incbeta-cf
c := 1.0
d := 1 / nonzero(1-(a+b)*x/(a+1)) // the step with d1
h := d
for m := 1; m < maxIter; m++ {
    fm := float64(m)
    for _, dm := range [2]float64{
        fm * (b - fm) * x / ((a + 2*fm - 1) * (a + 2*fm)),            // d(2m)
        -(a + fm) * (a + b + fm) * x / ((a + 2*fm) * (a + 2*fm + 1)), // d(2m+1)
    } {
        d = 1 / nonzero(1+dm*d)
        c = nonzero(1 + dm/c)
        h *= d * c
    }
    if math.Abs(d*c-1) < eps { // the last factor is 1 to the precision
        break
    }
}
return h
```

The tests check $I_x(3, 1) = x^3$, $I_x(1, b) = 1 - (1 - x)^b$ and $I_x(\frac12, \frac12) = \frac2\pi\arcsin\sqrt x$, and the $t$ functions against $t(1)$, the Cauchy law with $\mathbb{P}(T \le x) = \frac12 + \frac1\pi\arctan x$, and $t(2)$, with $\mathbb{P}(T \le x) = \frac12 + \frac{x}{2\sqrt{x^2 + 2}}$.

## Computing the points

An upper point is the root of an equation such as $\mathbb{P}(T > x) = \alpha$. The tail is a decreasing function of $x$ whose derivative is minus the density, so Newton's method applies: from a guess $x$, the step is $x + \frac{\mathbb{P}(T > x) - \alpha}{f(x)}$. Newton's method converges fast near the root, but from a poor start it can jump out of the range. Bisection always converges, but slowly. The algorithm keeps an interval that contains the root and takes a Newton step when the step lands inside it, and a bisection step otherwise.

::: algorithm alg:sdist-quantile (Points by Newton steps inside a bracket)
Input: an increasing continuous function $g$ on $[\ell, \infty)$ with $g(\ell) \le 0$, its derivative $g'$ and a starting point $h > \ell$. Output: the root $x$ of $g$.

1. While $g(h) < 0$: set $\ell = h$ and $h = 2h$. Set $x = \frac{\ell + h}{2}$.
2. Repeat:
3. | Compute $v = g(x)$. If $v = 0$, return $x$. If $v < 0$ set $\ell = x$, otherwise set $h = x$.
4. | Set $x' = x - \frac{v}{g'(x)}$. If $x'$ is not inside $(\ell, h)$, set $x' = \frac{\ell + h}{2}$.
5. | If $|x' - x| \le 4 \cdot 10^{-16}|x'|$ or $h - \ell \le 4 \cdot 10^{-16} h$, return $x'$. Otherwise set $x = x'$.
:::

```go file=examples/P2/dist/dist.go region=quantile
for g(hi) < 0 { // step 1: find a bracket [lo, hi] with a sign change
    lo, hi = hi, 2*hi
}
x := lo + (hi-lo)/2
for range 500 {
    v := g(x)
    if v == 0 {
        return x
    }
    if v < 0 { // step 2: keep the root inside [lo, hi]
        lo = x
    } else {
        hi = x
    }
    next := x - v/dg(x) // step 3: a Newton step
    if !(next > lo && next < hi) {
        next = lo + (hi-lo)/2 // step 4: a bisection step instead
    }
    if math.Abs(next-x) <= 4e-16*math.Abs(next) || hi-lo <= 4e-16*hi {
        return next
    }
    x = next
}
return x
```

For the upper point $t_{k,\alpha}$ the program solves $g(x) = \alpha - \mathbb{P}(T > x) = 0$ on $[0, \infty)$, with $g' = f_k$. For $\chi^2$ and $F$ it solves on the smaller tail: for $\alpha = 10^{-10}$, the equation $\mathbb{P}(V \le x) = 1 - 10^{-10}$ keeps only about six digits of the tail, since $1 - 10^{-10}$ is stored with an error near $10^{-16}$, and the equation $\mathbb{P}(V > x) = 10^{-10}$ keeps all sixteen. The package `examples/P2/dist` exports `UpperT`, `UpperChiSquared`, `UpperF` and `UpperZ`, the quantile functions `TQuantile`, `ChiSquaredQuantile` and `FQuantile`, and the distribution functions. It gives $t_{10,0.025} = 2.2281388520$, $\chi^2_{1,0.05} = 3.8414588207$ and $F_{3,20,0.05} = 3.0983912121$. The tests compare the points with closed forms, $t_{1,\alpha} = \cot(\pi\alpha)$, $\chi^2_{2,\alpha} = -2\ln\alpha$ and $F_{2,2,\alpha} = \frac{1 - \alpha}{\alpha}$, for $\alpha$ down to $10^{-10}$, with a relative error below $10^{-10}$.

::: check chk:sdist-f
1. Use $t_{20,0.025} = 2.086$ to find $F_{1,20,0.05}$.
2. Given $F_{10,5,0.05} = 4.735$, find the point $c$ with $\mathbb{P}(F < c) = 0.05$ for $F \sim F(5, 10)$.
3. Let $Y \sim \operatorname{Beta}(2, 3)$. Which $F$ law does $\frac{3Y}{2(1 - Y)}$ have?
:::
