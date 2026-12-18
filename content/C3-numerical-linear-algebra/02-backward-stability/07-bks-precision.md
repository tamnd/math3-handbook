---
title: Low precision and running error bounds
---

The bounds of the earlier sections are a priori: they hold before the computation starts, for all data. They are also pessimistic, by the factor $\sqrt n$ or more that @fig:bks-dot-error shows. This section treats three ways to do better: bounds computed with the result, probabilistic bounds, and a careful use of low precision.

## Running error bounds

C1 computed a bound for Horner's method while it evaluated the polynomial (@alg:flp-horner-running). The idea works for any algorithm built from sums and products.

::: definition def:bks-running-bound (Running error bound) {lean="none: a definition for the analysis of rounding errors, as in A2"}
A **running error bound** of an algorithm is a bound on the error of its result that the algorithm computes along with the result, from the computed intermediate values.
:::

A [[running-error-bound|running error bound]] uses the second form of the model @eq:bks-model, $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)/(1 + \eta)$. Then the error of each operation is $\eta$ times the computed result, which the program knows.

::: proposition prop:bks-running-dot (A running bound for an inner product) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $\hat{z}_i = \operatorname{fl}(x_i y_i)$, $\hat{s}_1 = \hat{z}_1$ and $\hat{s}_i = \operatorname{fl}(\hat{s}_{i - 1} + \hat{z}_i)$ for $i = 2, \dots, n$. Then
$$ \lvert \hat{s}_n - x^{\mathsf T} y \rvert \le u \sum_{i = 1}^{n} \bigl( \lvert \hat{s}_i \rvert + \lvert \hat{z}_i \rvert \bigr) . $$ {#eq:bks-running-dot}
:::

::: proof
By the second form of the model, $\hat{z}_i (1 + \epsilon_i) = x_i y_i$ and $\hat{s}_i (1 + \eta_i) = \hat{s}_{i - 1} + \hat{z}_i$, with $\lvert \epsilon_i \rvert , \lvert \eta_i \rvert \le u$ and $\eta_1 = 0$. So $\hat{z}_i = x_i y_i - \epsilon_i \hat{z}_i$ and $\hat{s}_i = \hat{s}_{i - 1} + \hat{z}_i - \eta_i \hat{s}_i$. Add these equations for $i = 1, \dots, n$, with $\hat{s}_0 = 0$:
$$ \hat{s}_n = \sum_{i = 1}^{n} x_i y_i - \sum_{i = 1}^{n} (\epsilon_i \hat{z}_i + \eta_i \hat{s}_i) . $$
The triangle inequality gives @eq:bks-running-dot.
:::

The program adds $\lvert \hat{s}_i \rvert + \lvert \hat{z}_i \rvert$ in each step. This sum is itself computed in floating point, with a relative error of at most about $\gamma_{2n}$, which does not matter for a bound.

```go file=examples/C3/fpa/fpa.go region=running-dot
mu := 0.0
for i := range x {
    z := float64(x[i] * y[i]) // rounded, so no fused multiply-add
    s += z
    mu += math.Abs(s) + math.Abs(z)
}
return s, mu * Double.U()
```

The test `TestRunningDot` uses random normal data in double precision. For $n = 10^6$ the error is $2.09 \cdot 10^{-11}$, the running bound is $1.03 \cdot 10^{-7}$, and the a priori bound $\gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$ is $7.07 \cdot 10^{-5}$. The running bound is better by a factor of 700, because it sees that the partial sums stay small. It costs two more additions per step.

## Probabilistic bounds

The rate $\sqrt n$ of @fig:bks-dot-error has a reason. If the rounding errors $\delta_i$ were independent random variables with mean 0, their sum would grow like $\sqrt n \, u$, as a random walk does. N. Higham and T. Mary made this precise [@highammary2019].

::: proposition prop:bks-probabilistic (A probabilistic bound) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $\delta_1, \dots, \delta_n$ be independent random variables with mean 0 and $\lvert \delta_i \rvert \le u$, and let $\rho_i = \pm 1$. For every $\lambda > 0$,
$$ \Bigl\lvert \prod_{i = 1}^{n} (1 + \delta_i)^{\rho_i} - 1 \Bigr\rvert \le \exp \Bigl( \lambda \sqrt n \, u + \frac{n u^2}{1 - u} \Bigr) - 1 = \lambda \sqrt n \, u + O(u^2) $$ {#eq:bks-probabilistic}
with probability at least $1 - 2 \exp(-\lambda^2 (1 - u)^2/2)$. If the rounding errors of an inner product of length $n$ satisfy these assumptions, then $\lvert \hat{s} - s \rvert \le (\lambda \sqrt n \, u + O(u^2)) \lvert x \rvert^{\mathsf T} \lvert y \rvert$ with probability at least $1 - 2n \exp(-\lambda^2 (1 - u)^2/2)$.
:::

The proof takes logarithms, so that the product becomes a sum of bounded independent terms, and applies a concentration inequality of Hoeffding to the sum [@highammary2019]. With $\lambda = 10$ the probability of failure is about $4n \cdot 10^{-22}$, so the bound holds in practice, with $10 \sqrt n$ in place of $n$. For $n = 10^6$ in single precision this is the difference between $6 \cdot 10^{-2}$ and $6 \cdot 10^{-4}$.

The assumptions are not always true. Rounding to nearest is a fixed function, not a random one. @fig:bks-dot-error shows an example: for positive data the partial sums grow, the gap between floating point numbers near them grows too, and the errors of the late additions acquire a common sign. There the error rises above $\sqrt n \, u$ at $n = 10^6$. The worst case $nu$ can also occur, as the next example shows.

## Half precision and its pitfalls

The range of half precision is small: its largest number is $65504$, so $300^2 = 90000$ overflows. Below $6.1 \cdot 10^{-5}$ the numbers are subnormal and lose relative accuracy, and below $2^{-25} \approx 3 \cdot 10^{-8}$ they round to 0. An algorithm in half precision must scale its data to avoid both ends. The format bfloat16 has the range of single precision, so it rarely overflows, but it has only about two decimal digits.

Rounding to nearest can also stop a sum from growing. In half precision the numbers from 2048 to 4096 have the gap 2. So $2048 + 1 = 2049$ is a tie between 2048 and 2050, and rounding to even gives 2048. A sum of 4096 ones in half precision stops at 2048, and in bfloat16 it stops at 256. This is called stagnation. The relative error is $1/2$ and $15/16$, far beyond $\sqrt n \, u$.

## Stochastic rounding

**Stochastic rounding** rounds $x$ up or down at random. If $x$ lies between neighbours $a < b$ of the format, it returns $b$ with probability $(x - a)/(b - a)$ and $a$ otherwise. The expected value of the result is then $x$ itself. So each rounding error has mean 0, whatever the data.

```go file=examples/C3/fpa/fpa.go region=stochastic
if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
    return x
}
q := f.spacing(x)
lo := math.Floor(x / q)
p := x/q - lo // the probability of rounding up, in [0, 1)
r := lo * q
if rng.Float64() < p {
    r = (lo + 1) * q
}
if math.Abs(r) > f.Max() {
    return math.Copysign(math.Inf(1), x)
}
return r
```

With [[stochastic-rounding|stochastic rounding]] the sum of ones no longer stagnates. At 2048 the next sum rounds up to 2050 with probability $\frac12$, and on average the sum grows by 1 at each step. The test `TestSumOnes` finds the sums 4152, 4100, 4042, 4068 and 4048 in half precision for the seeds 1 to 5, with the mean 4082. In bfloat16 the sums vary more, from 3680 to 4256, since the gap from 2048 to 4096 is 16 in this format. @fig:bks-stochastic shows the sums.

::: figure fig:bks-stochastic {fig=c3-bks-stochastic width=0.95}
The sum of $n$ ones for $n$ up to 4096. With rounding to nearest the sum in half precision stops at 2048, and the sum in bfloat16 at 256. With stochastic rounding in half precision the sum stays close to the exact value $n$.
:::

The errors of stochastic rounding have mean 0 by construction, and they satisfy the model with $2u$ in place of $u$ (@exr:bks-stochastic-mean). They are not independent, but each has mean 0 given the earlier ones. M. Connolly, N. Higham and T. Mary showed with a martingale argument that a bound of the kind of @prop:bks-probabilistic, with $2u$, then holds without any assumption on the data [@connollyhighammary2021]. Some hardware for machine learning offers it for this reason.

## Mixed precision

**Mixed precision** uses two or more formats in one algorithm: a low precision for the expensive part and a higher precision where accuracy is needed. A product of two half precision numbers has at most 22 significant bits, so it is exact in single precision. Many processors multiply in half precision and add the products in single precision. Then @prop:bks-dot-order holds with $u$ of single precision for the sums, and the only error of half precision is in the storage of the data. The plan of Chapter 3 is of this kind: it factors $A$ in low precision and computes the residuals of iterative refinement in high precision. The factors are rough, but the refinement recovers the accuracy of the high precision.

::: check chk:bks-precision
1. Run the algorithm of @prop:bks-running-dot by hand on $x = (1, 2, 3)$ and $y = (1, 1, 1)$ in exact arithmetic. What is the running bound in units of $u$?
2. Which is the first integer that does not exist in half precision? Where does a sum of ones stop in a format with $p$ bits?
3. Stochastic rounding of $x = 2049$ in half precision gives 2048 or 2050. With which probabilities? Check that the mean is 2049.
:::
