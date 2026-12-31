---
title: Characteristic functions
---

A coin that shows $1$ with the probability $0.3$ and $0$ otherwise gives $\mathbb{E}[e^{itX}] = 0.7 + 0.3 e^{it}$. As $t$ runs over $[0, 2\pi]$, this point runs once around the circle of the radius $0.3$ with the centre $0.7$. It touches the unit circle at $t = 0$ and $t = 2\pi$, and its modulus is smallest, $0.4$, at $t = \pi$. A sample shows the same picture: with seed $10$ and $10^5$ tosses, the mean of $e^{itx_j}$ differs from $0.7 + 0.3 e^{it}$ by at most $0.0006$ over $t \in [-5, 5]$.

## The definition and the first properties

::: definition def:chf-characteristic (Characteristic function)
The **characteristic function** of a random variable $X$ with the law $\mu$ is the function $\varphi_X : \mathbb{R} \to \mathbb{C}$,
$$ \varphi_X(t) = \mathbb{E}\big[e^{itX}\big] = \mathbb{E}[\cos tX] + i \, \mathbb{E}[\sin tX] = \int_{\mathbb{R}} e^{itx} \, d\mu(x) . $$
We also write $\varphi_\mu$ for it, since it depends only on the law.
:::

::: lean def:chf-characteristic
:::

::: proposition prop:chf-basic (Basic properties)
Let $\varphi$ be the characteristic function of $X$. Then:

1. $\varphi(0) = 1$ and $\lvert \varphi(t) \rvert \le 1$ for each $t$;
2. $\varphi(-t) = \overline{\varphi(t)}$, and this is the characteristic function of $-X$ at $t$;
3. $\varphi$ is uniformly continuous on $\mathbb{R}$;
4. $\varphi_{aX + b}(t) = e^{itb} \varphi_X(at)$ for real $a$ and $b$.
:::

::: proof
1. $e^{i0X} = 1$, and $\lvert \varphi(t) \rvert \le \mathbb{E}\lvert e^{itX} \rvert = 1$ by @lem:chf-modulus.
2. $\overline{e^{itX}} = e^{-itX} = e^{it(-X)}$ by @lem:chf-complex-exp, and the mean commutes with the conjugation.
3. For real $t$ and $h$,
$$ \lvert \varphi(t + h) - \varphi(t) \rvert = \big\lvert \mathbb{E}\big[e^{itX} (e^{ihX} - 1)\big] \big\rvert \le \mathbb{E}\lvert e^{ihX} - 1 \rvert . $$
The right side does not depend on $t$. As $h \to 0$, $e^{ihX} - 1 \to 0$ at each point, with $\lvert e^{ihX} - 1 \rvert \le 2$. By the bounded convergence theorem (@cor:mct-bounded), applied to $\lvert e^{ihX} - 1 \rvert$ along any sequence $h_n \to 0$, the right side tends to $0$.
4. $e^{it(aX + b)} = e^{itb} e^{i(at)X}$, and $e^{itb}$ is a constant.
:::

::: lean prop:chf-basic
:::

Part 4 says that a shift multiplies $\varphi$ by a factor of the modulus $1$, and a scaling stretches the variable $t$. Part 2 shows that $\varphi$ is real when $X$ and $-X$ have the same law.

## A table

::: proposition prop:chf-table (Characteristic functions of common laws)
The characteristic functions of seven laws are:

| law | $\varphi(t)$ |
| --- | --- |
| Bernoulli($p$): $\mathbb{P}(X = 1) = p = 1 - \mathbb{P}(X = 0)$ | $1 - p + p e^{it}$ |
| binomial($n$, $p$) | $(1 - p + p e^{it})^n$ |
| Poisson($\lambda$) | $\exp\big(\lambda (e^{it} - 1)\big)$ |
| uniform on $[-1, 1]$ | $\sin t / t$, with the value $1$ at $t = 0$ |
| exponential with the rate $\lambda$ | $\lambda / (\lambda - it)$ |
| standard normal | $e^{-t^2/2}$ |
| standard Cauchy | $e^{-\lvert t \rvert}$ |
:::

::: proof
The Bernoulli law gives $(1 - p) e^{0} + p e^{it}$. The binomial law is the law of a sum of $n$ independent Bernoulli variables, so @prop:chf-sum below gives the $n$th power. For the Poisson law, by @eq:chf-exp-series and @lem:chf-complex-exp,
$$ \varphi(t) = \sum_{k=0}^{\infty} e^{-\lambda} \frac{\lambda^k}{k!} e^{itk} = e^{-\lambda} \sum_{k=0}^{\infty} \frac{(\lambda e^{it})^k}{k!} = e^{-\lambda} e^{\lambda e^{it}} = e^{\lambda(e^{it} - 1)} . $$
For the uniform law and $t \ne 0$, the derivative rule of @lem:chf-complex-exp gives
$$ \varphi(t) = \frac12 \int_{-1}^{1} e^{itx} \, dx = \frac{e^{it} - e^{-it}}{2it} = \frac{\sin t}{t} . $$
For the exponential law, put $z = it - \lambda$. Then $\lvert e^{zx} \rvert = e^{-\lambda x} \to 0$ as $x \to \infty$, and
$$ \varphi(t) = \int_0^\infty \lambda e^{-\lambda x} e^{itx} \, dx = \lambda \Big[ \frac{e^{zx}}{z} \Big]_0^\infty = \frac{-\lambda}{z} = \frac{\lambda}{\lambda - it} . $$

For the standard normal law with the density $\phi(x) = e^{-x^2/2}/\sqrt{2\pi}$, the imaginary part $\int \sin(tx) \phi(x) \, dx$ is $0$, since the integrand is odd. So $\varphi(t) = \int \cos(tx) \phi(x) \, dx$. The derivative of $\cos(tx) \phi(x)$ in $t$ is $-x \sin(tx) \phi(x)$, which is at most $\lvert x \rvert \phi(x)$ in size, an integrable function. By @thm:mct-parameter-derivative,
$$ \varphi'(t) = -\int x \sin(tx) \, \phi(x) \, dx = \int \sin(tx) \, \phi'(x) \, dx = -t \int \cos(tx) \, \phi(x) \, dx = -t \varphi(t) . $$
The second step uses $\phi'(x) = -x \phi(x)$, and the third integrates by parts on $[-R, R]$ and lets $R \to \infty$: the boundary terms $\pm \sin(tR) \phi(R)$ tend to $0$. So $\big(\varphi(t) e^{t^2/2}\big)' = (\varphi'(t) + t \varphi(t)) e^{t^2/2} = 0$, and $\varphi(t) e^{t^2/2} = \varphi(0) = 1$.

The Cauchy case needs the inversion formula, and @ex:chf-laplace-cauchy proves it.
:::

::: lean prop:chf-table
:::

With @prop:chf-basic, the table gives more laws. The normal law $N(m, s^2)$ is the law of $m + sZ$, so its characteristic function is $e^{itm - s^2 t^2/2}$. The uniform law on $[a, b]$ has $(e^{itb} - e^{ita}) / (it(b - a))$.

@fig:chf-table shows two facts that hold in general. First, the smoother the density, the faster $\varphi$ falls: the uniform density has jumps and $\sin t / t$ falls like $1/t$, while the normal density is smooth and $e^{-t^2/2}$ falls fast. Second, a law that lives on the integers has $e^{2\pi i k} = 1$ for each integer $k$, so $\varphi(t + 2\pi) = \varphi(t)$. Its characteristic function never tends to $0$, and the Bernoulli and Poisson curves return to the modulus $1$ at $t = 2\pi$.

::: figure fig:chf-table {fig=p3-chf-table width=1.0 panels=2}
Characteristic functions of six laws. (a) Three symmetric laws, whose characteristic functions are real: the uniform law on $[-1, 1]$, the standard normal law and the standard Cauchy law. (b) The modulus $\lvert \varphi(t) \rvert$ for the Bernoulli law with $p = 0.3$, the Poisson law with $\lambda = 2$ and the exponential law with the mean $1$.
:::

## Sums of independent variables

The main use of characteristic functions comes from the next fact, the same as for moment generating functions in @thm:mgf-sum-independent.

::: proposition prop:chf-sum (Sums multiply characteristic functions)
If $X$ and $Y$ are independent, then $\varphi_{X+Y} = \varphi_X \varphi_Y$. For independent $X_1, \ldots, X_n$, the characteristic function of $X_1 + \cdots + X_n$ is the product of the $\varphi_{X_k}$.
:::

::: proof
First let $Z = g(X)$ and $W = h(Y)$ be bounded complex random variables, with Borel functions $g$ and $h$. Write $Z = U + iV$ and $W = U' + iV'$. Then $ZW = UU' - VV' + i(UV' + VU')$. Each product pairs a bounded function of $X$ with a bounded function of $Y$, so by @prop:indep-mean-product its mean is the product of the means. Collecting the terms gives $\mathbb{E}[ZW] = \mathbb{E}[Z] \, \mathbb{E}[W]$. Apply this with $Z = e^{itX}$ and $W = e^{itY}$, since $e^{it(X+Y)} = e^{itX} e^{itY}$ by @lem:chf-complex-exp. For $n$ variables, use induction: $X_1 + \cdots + X_{n-1}$ is independent of $X_n$ by @thm:indep-grouping.
:::

::: lean prop:chf-sum
:::

So the sum of independent Poisson variables with the means $\lambda$ and $\kappa$ has the characteristic function $e^{(\lambda + \kappa)(e^{it} - 1)}$. Once we know that $\varphi$ fixes the law (@thm:chf-uniqueness), this proves that the sum is Poisson with the mean $\lambda + \kappa$.

## Checking the table by simulation

::: algorithm alg:chf-empirical (The empirical characteristic function) {lean="none: checked by the Go tests"}
Given a sample $x_1, \ldots, x_n$ and a real $t$, return the mean of the points $e^{itx_j}$, computed as the mean of $\cos tx_j$ plus $i$ times the mean of $\sin tx_j$.

```go file=examples/P3/charfn/charfn.go region=empirical
var c, s float64
for _, x := range xs {
    c += math.Cos(t * x)
    s += math.Sin(t * x)
}
n := float64(len(xs))
return complex(c/n, s/n)
```
:::

By the strong law of large numbers, applied to the real and imaginary parts, the empirical characteristic function tends to $\varphi(t)$ almost surely for each $t$. Its error has the standard deviation at most $1/\sqrt{n}$, since $\operatorname{Var}(\cos tX) + \operatorname{Var}(\sin tX) \le \mathbb{E}\lvert e^{itX} \rvert^2 = 1$.

::: example ex:chf-table-check (The table against samples)
For each law of @prop:chf-table the Go program draws $10^5$ values, with the seeds $10$ to $16$, and finds the largest gap between the empirical and the exact characteristic function over $501$ points of $[-5, 5]$. The table also lists $\varphi(1)$.

| law | largest gap | $\varphi(1)$ |
| --- | --- | --- |
| Bernoulli($0.3$) | $0.0006$ | $0.8621 + 0.2524i$ |
| binomial($10$, $0.3$) | $0.0044$ | $-0.3275 + 0.0988i$ |
| Poisson($2$) | $0.0035$ | $-0.0446 + 0.3963i$ |
| uniform on $[-1, 1]$ | $0.0041$ | $0.8415$ |
| exponential, mean $1$ | $0.0043$ | $0.5 + 0.5i$ |
| standard normal | $0.0034$ | $0.6065$ |
| standard Cauchy | $0.0063$ | $0.3679$ |

The other gaps are one to two times $1/\sqrt{10^5} = 0.0032$. The Bernoulli gap is the smallest, since its empirical characteristic function is $1 - \hat p + \hat p e^{it}$, with only one random number $\hat p$, the proportion of ones.
:::

::: check chk:chf-definition
1. Let $X$ be Poisson with the mean $2$. Find the characteristic function of $X + 1$ and of $3X$.
2. Is $\cos t$ a characteristic function? Is $\cos^2 t$? Find the laws.
3. Let $X$ be standard normal. Find the characteristic function of $2X - 1$ and its value at $t = \pi$.
:::
