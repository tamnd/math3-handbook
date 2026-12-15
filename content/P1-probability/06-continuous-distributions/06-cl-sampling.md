---
title: Drawing samples
---

How often is a help desk overloaded? Often the answer is too hard to compute exactly, and a program simulates the desk many times instead. For this, it needs samples from the laws of this chapter. A computer makes numbers that behave like independent samples of $\operatorname{Unif}(0, 1)$, and Chapter 13 studies how it does this. Here we ask a simpler question: how do we turn uniform numbers into samples of a given law?

## Inversion

The quantile transform of Chapter 3 answers the question for every law. If $F$ is a distribution function and $U \sim \operatorname{Unif}(0, 1)$, then $F^{-1}(U)$ has the distribution function $F$ (@thm:quantile-transform). When $F$ is continuous and strictly increasing on an interval $(c, d)$, with $F = 0$ to the left and $F = 1$ to the right, the quantile function $F^{-1}$ on $(0, 1)$ is the ordinary [[inverse-function]] of $F$ on $(c, d)$. Then $F^{-1}(u)$ is the solution $x$ of $F(x) = u$. So a law is easy to sample when we can solve this equation by a formula.

| law | $F(x)$ | sample $F^{-1}(U)$ |
|---|---|---|
| $\operatorname{Unif}(a, b)$ | $(x - a)/(b - a)$ | $a + (b - a) U$ |
| $\operatorname{Exp}(\lambda)$ | $1 - e^{-\lambda x}$ | $-\ln(1 - U)/\lambda$ |
| $\operatorname{Cauchy}(x_0, \gamma)$ | $\frac12 + \frac1\pi \arctan\big( (x - x_0)/\gamma \big)$ | $x_0 + \gamma \tan\big( \pi (U - \frac12) \big)$ |
| $\operatorname{Beta}(\alpha, 1)$ | $x^\alpha$ | $U^{1/\alpha}$ |
| $\mathcal{N}(0, 1)$ | $\Phi(x)$ | $\Phi^{-1}(U)$, by a program |

The sample of the exponential law can also be written $-\ln(U)/\lambda$, because $1 - U$ has the same law as $U$ (@prop:cl-uniform-facts). This is the form of @ex:rv-exponential-from-uniform. The Cauchy sample is the lighthouse of @prop:cl-cauchy-tangent, with the angle $\pi(U - \frac12)$.

::: example ex:cl-sample-exponential (A worked example: three waits)
A program draws the uniform numbers $0.12$, $0.65$ and $0.97$. Turn them into samples of $\operatorname{Exp}(2)$ and of the standard Cauchy law.

With $-\ln(1 - u)/2$ we get $-\ln(0.88)/2 \approx 0.064$, $-\ln(0.35)/2 \approx 0.525$ and $-\ln(0.03)/2 \approx 1.753$. With $\tan(\pi(u - \frac12))$ we get $\tan(-0.38\pi) \approx -2.53$, $\tan(0.15\pi) \approx 0.51$ and $\tan(0.47\pi) \approx 10.58$. A uniform number near 1 gives a long wait, and a large Cauchy value. The map $F^{-1}$ is increasing, so the order of the samples is the order of the uniform numbers.
:::

## The normal law by inversion

For the normal law there is no formula for $\Phi^{-1}$, but a program can solve $\Phi(x) = u$ numerically. Since $\Phi$ is continuous and strictly increasing, bisection works. Start with an interval $[\ell, r]$ with $\Phi(\ell) < u < \Phi(r)$. Look at the midpoint $m$, keep the half where the sign change happens, and repeat. The function `Quantile` of the package `examples/P1/normalcdf` does this with the reference value of @eq:cl-phi-erf.

```go file=examples/P1/normalcdf/normalcdf.go region=quantile
lo, hi := -40.0, 40.0 // PhiErf(lo) < p < PhiErf(hi)
for i := 0; i < 100; i++ {
    mid := (lo + hi) / 2
    if PhiErf(mid) < p {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2
```

After 100 halvings the interval has the length $80 / 2^{100}$, far below the precision of a `float64`, so the result is limited only by the precision of `PhiErf`. For example, `Quantile(0.975)` returns $1.959963984540054$, the well known $1.96$ of @sec:cl-normal. The function `Normal` of the package applies `Quantile` to a uniform number. In a test with 100000 samples it gave the sample mean $0.0015$, the sample variance $1.0076$, and the fraction $0.9501$ of samples in $[-1.96, 1.96]$. These are close to the true values 0, 1 and 0.95. Every normal law follows from the standard one: $\mu + \sigma Z \sim \mathcal{N}(\mu, \sigma^2)$ by @thm:normal-affine.

Bisection is slow, because each sample needs 100 evaluations of the error function. Real libraries use faster methods. In 1958 George Box and Mervin Muller found a way to turn two independent uniform numbers $U_1$ and $U_2$ into two independent standard normal numbers [@box1958]:
$$ Z_1 = \sqrt{-2 \ln U_1} \, \cos(2\pi U_2) , \qquad Z_2 = \sqrt{-2 \ln U_1} \, \sin(2\pi U_2) . $$
The idea is the dart of @ex:cl-dart, read backward. The squared distance $R^2 = Z_1^2 + Z_2^2$ should be $\operatorname{Exp}(\frac12)$, and $-2 \ln U_1$ is a sample of this law. The angle of the point should be uniform, and $2\pi U_2$ is uniform. The proof that $Z_1$ and $Z_2$ are independent and normal needs the change of variables for joint densities of Chapter 7. Chapter 13 gives it.

## Sums and other transformations

Some laws are easy to sample through their relations with other laws.

- $\operatorname{Gamma}(r, \lambda)$ for an integer $r$: the sum of $r$ independent $\operatorname{Exp}(\lambda)$ samples, that is $-\ln(U_1 U_2 \cdots U_r)/\lambda$ (Chapter 7 proves the law of the sum).
- $\chi^2(k)$: the sum of the squares of $k$ independent standard normal samples, as in @fig:cl-chi-squared.
- The log-normal law: $e^{\mu + \sigma Z}$ for a standard normal sample $Z$.
- $\operatorname{Beta}(k, n + 1 - k)$: the $k$-th smallest of $n$ independent uniform samples (@exr:cl-beta-order-statistics).

For other laws, such as a gamma law with a shape that is not an integer, a method called rejection works. It draws points under a simple density that lies above the wanted one, and keeps only the points that fall under the wanted density. Luc Devroye (1986) collects such methods for hundreds of laws [@devroye1986], and Chapter 13 proves that rejection is correct.

A non-example: a law that is given only through a long table of probabilities, or through a density that we know only up to a constant, is not easy to sample by these methods. Chapter 13 treats such laws with the alias method and with Markov chains.

::: pitfall pit:cl-log-zero (The logarithm of zero)
Many generators return numbers in $[0, 1)$, so $U = 0$ can happen, with a small probability. Then $-\ln(U)/\lambda$ is $+\infty$, and the program fails or returns a wrong value. Use $-\ln(1 - U)/\lambda$, which is safe on $[0, 1)$, or draw again when $U = 0$, as the function `Normal` does. The same care is needed at $U = 0$ for $\Phi^{-1}(U)$ and for the tangent of the Cauchy sample.
:::

::: check chk:cl-sampling
1. Give a formula that turns a uniform number $U$ into a sample of $\operatorname{Unif}(-1, 3)$, and one that turns it into a sample of $\operatorname{Exp}(\frac12)$.
2. The density $2x$ on $[0, 1]$ is $\operatorname{Beta}(2, 1)$. Find a formula for a sample of it, and the sample for $U = 0.25$.
3. Explain how to sample $\mathcal{N}(10, 9)$ from the function `Normal`.
:::
