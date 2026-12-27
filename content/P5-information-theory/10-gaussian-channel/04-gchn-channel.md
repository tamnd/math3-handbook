---
title: The channel with normal noise
---

A receiver reads a voltage. The sender has set it to $x$, and many small disturbances are added on the way. The central limit theorem of P1 suggests a normal law for their sum. This is the most common model for noise in a wire or a radio receiver.

For $N > 0$ we write $\varphi_N(z) = \frac1{\sqrt{2 \pi N}} e^{-z^2/(2N)}$ for the density of $\mathcal{N}(0, N)$.

::: definition def:gchn-gaussian-channel (Gaussian channel) {lean="none: a new tie, Mathlib has the normal law as ProbabilityTheory.gaussianReal"}
Let $N > 0$ and $P > 0$. In the **Gaussian channel** with the noise power $N$ each input is a real number. The input word $x^n = (x_1, \ldots, x_n)$ gives the outputs
$$ Y_i = x_i + Z_i , \qquad i = 1, \ldots, n , $$ {#eq:gchn-channel}
where $Z_1, \ldots, Z_n$ are independent with the law $\mathcal{N}(0, N)$.

An $(n, M)$ code gives each message $m$ a word $x^n(m) \in \mathbb{R}^n$. Its decoder has disjoint sets $D_1, \ldots, D_M$ in $\mathbb{R}^n$ and answers $m$ if the output lies in $D_m$. The code satisfies the **power constraint** $P$ if
$$ x_1(m)^2 + \cdots + x_n(m)^2 \le nP \qquad \text{for each message } m . $$ {#eq:gchn-power}
The quotient $\frac PN$ is the **signal-to-noise ratio**.
:::

The rate, the error $\lambda_m = \mathbb{P}(Y^n \notin D_m)$, the average and the maximal error are those of @def:cnvs-code. A rate is achievable with the power $P$ if the codes of @def:cnvs-achievable can be chosen with @eq:gchn-power. For the sets $D_m$ we only ask that the integrals of densities over them exist. The decoders of our proofs compare finitely many sums of logarithms of densities, and for their sets the integrals exist.

Why the square? The power of a voltage $x$ in a resistor grows like $x^2$. So @eq:gchn-power limits the mean power of each word. A single number of the word may be large, if others are small. Engineers write the ratio $\frac PN$ in decibels, as $10 \log_{10} \frac PN$. The factor 10 is 10 dB, the factor 1000 is 30 dB, and the factor 2 is about 3 dB.

## The information of one use

Let $X$ be a random input that is independent of the noise $Z$. We allow two kinds: $X$ takes finitely many values, or $X$ has a density. In both cases $Y = X + Z$ has a density.

::: lemma lem:gchn-output (The density of the output) {lean="none: not in Mathlib"}
Let $Z$ have the law $\mathcal{N}(0, N)$, and let $X$ be independent of $Z$, with finitely many values or with a density, and with $\mathbb{E} X^2 < \infty$. Then $Y = X + Z$ has the density
$$ q(y) = \mathbb{E} \, \varphi_N(y - X) . $$ {#eq:gchn-output}
It is positive, continuous and at most $\frac1{\sqrt{2 \pi N}}$, and $\mathbb{E} Y^2 = \mathbb{E} X^2 + N$. So $q$ is tame, and $h(Y)$ exists.
:::

::: proof
Let $X$ take the values $x$ with the chances $p(x)$. Then $\mathbb{P}(Y \le t) = \sum_x p(x) \, \mathbb{P}(Z \le t - x)$. So $\sum_x p(x) \varphi_N(y - x)$ is a density of $Y$. If $X$ has a density, the formula is @thm:convolution-density. The function $\varphi_N$ is positive, bounded by $\varphi_N(0)$, and it has a bounded derivative, say $|\varphi_N'| \le L$. The mean over $X$ keeps the first two properties, and it gives $|q(y) - q(y')| \le L \, |y - y'|$. Finally $\mathbb{E}(X + Z)^2 = \mathbb{E} X^2 + 2 \, \mathbb{E} X \, \mathbb{E} Z + \mathbb{E} Z^2$ by independence, and $\mathbb{E} Z = 0$.
:::

For letters the information is $I(X; Y) = H(Y) - H(Y \mid X)$. If the input is $x$, then $Y = x + Z$ has the entropy $h(Z)$ for each $x$, by @prop:gchn-scaling. So for this channel we put
$$ I(X; Y) = h(X + Z) - h(Z) . $$ {#eq:gchn-information}
If $X$ takes finitely many values, this is also the mean of a divergence, as in @eq:mutu-mean-divergence:
$$ I(X; Y) = \sum_x p(x) \int \varphi_N(y - x) \log \frac{\varphi_N(y - x)}{q(y)} \, dy . $$ {#eq:gchn-mean-divergence}
To see this, split the logarithm. The first part gives $-h(Z)$ for each $x$. The second part gives $-\int q \log q = h(Y)$, by @eq:gchn-output. Both parts converge: $p(x) \varphi_N(y - x) \le q(y) \le \varphi_N(0)$ for each value $x$, so $|\log q(y)|$ is at most a polynomial of degree 2 in $y$.

## The capacity formula

::: theorem thm:gchn-capacity-formula (Capacity formula) {lean="none: a new tie, not in Mathlib"}
Let $Z$ have the law $\mathcal{N}(0, N)$. For each $X$ that is independent of $Z$, has finitely many values or a density, and satisfies $\mathbb{E} X^2 \le P$,
$$ h(X + Z) - h(Z) \le C = \frac12 \log \Big( 1 + \frac PN \Big) . $$ {#eq:gchn-capacity}
Equality holds exactly if $X$ has the law $\mathcal{N}(0, P)$.
:::

::: proof
By @lem:gchn-output the variable $Y = X + Z$ has a tame density and $\mathbb{E} Y^2 \le P + N$. So @thm:gchn-gaussian-maximum gives $h(Y) \le \frac12 \log(2 \pi e (P + N))$. We subtract $h(Z) = \frac12 \log(2 \pi e N)$ and get @eq:gchn-capacity.

Equality holds exactly if $Y$ has the law $\mathcal{N}(0, P + N)$. If $X$ has the law $\mathcal{N}(0, P)$, this is true by @ex:jd-normal-sum. Conversely let $Y$ have this law. For each real $t$ the independent positive variables $e^{tX}$ and $e^{tZ}$ satisfy $\mathbb{E} e^{tX} \, \mathbb{E} e^{tZ} = \mathbb{E} e^{tY}$. So by @prop:mgf-normal $\mathbb{E} e^{tX} = e^{(P + N) t^2/2 - N t^2/2} = e^{P t^2/2}$. By @thm:mgf-uniqueness $X$ has the law $\mathcal{N}(0, P)$.
:::

The number $C$ plays the role of the capacity of Chapter 7. The next two sections prove that it is the border for the rates of codes.

| $\frac PN$ | in decibels | $C$ |
| --- | --- | --- |
| 1 | 0 | 0.500 |
| 3 | 4.8 | 1.000 |
| 15 | 11.8 | 2.000 |
| 100 | 20 | 3.329 |
| 1000 | 30 | 4.984 |

For small power, $\ln(1 + t) \approx t$, so $C$ is about $\frac{P}{2N} \log e$, and twice the power gives nearly twice the bits. For large power twice the power adds only about half a bit.

## Few levels

A normal input takes every real value. Real transmitters use a few fixed levels. Take $m$ levels with equal distances, symmetric about 0 and equally likely. For the mean square $P$ they are
$$ x_j = (2j - 1 - m) \sqrt{\frac{3P}{m^2 - 1}} , \qquad j = 1, \ldots, m . $$ {#eq:gchn-levels}
By @thm:gchn-capacity-formula they lose something against $C$. How much?

The information @eq:gchn-mean-divergence is an integral that a program must compute. Substitute $y = x + z$. Then the integral over $z$ has the smooth factor $\varphi_N(z)$ and a logarithm that grows slowly. The program adds the values on a fine grid. A bound on the second derivative controls the error, and @exr:gchn-many-levels derives it. With the step 0.001 the sum differs from the integral by less than 0.0001 in the table below. Rounding inside the computer is not part of this bound.

```go file=examples/P5/gaussian/gaussian.go region=information
// Information returns I(X; Y) in bits for Y = X + Z with normal noise Z of
// the power 1. The input has the values x with the chances p. The integral
// over the noise z is a sum with the given step from -10 to 10.
func Information(x, p []float64, step float64) float64 {
    sum := 0.0
    for i := -int(10 / step); i <= int(10/step); i++ {
        z := float64(i) * step
        density := math.Exp(-z*z/2) / math.Sqrt(2*math.Pi)
        for j := range x {
            q := 0.0
            for k := range x {
                d := x[j] - x[k]
                q += p[k] * math.Exp(-d*d/2-d*z)
            }
            sum -= density * p[j] * math.Log2(q)
        }
    }
    return sum * step
}
```

::: example ex:gchn-levels (Two, four and eight levels)
The table shows $I(X; Y)$ for the noise power 1 and equally likely levels @eq:gchn-levels.

| $\frac PN$ in dB | 2 levels | 4 levels | 8 levels | $C$ |
| --- | --- | --- | --- | --- |
| 0 | 0.486 | 0.495 | 0.496 | 0.500 |
| 5 | 0.859 | 0.987 | 0.996 | 1.029 |
| 10 | 0.997 | 1.582 | 1.634 | 1.730 |
| 15 | 1.000 | 1.964 | 2.341 | 2.514 |
| 20 | 1.000 | 2.000 | 2.901 | 3.329 |

At 0 dB two levels lose less than 3 percent. At 20 dB they are useless for the high rates, because two levels never carry more than 1 bit. In general $m$ equally likely levels carry at most $\log m$ bits, since $q(y) \ge \frac1m \varphi_N(y - x)$ makes each logarithm in @eq:gchn-mean-divergence at most $\log m$.
:::

@fig:gchn-capacity shows the same curves. Each number of levels follows $C$ for a while and then becomes flat. So a good modem changes its set of levels when the noise changes.

::: figure fig:gchn-capacity {fig=p5-gchn-capacity width=1.0}
The capacity $C = \frac12 \log(1 + \frac PN)$ against the signal-to-noise ratio in decibels, and the information for two, four and eight equally likely levels with the same power, all in bits for each use.
:::

::: check chk:gchn-channel
1. A code of the length 4 has the power constraint $P = 1$. Which of the words $(1, 1, 1, 1)$, $(2, 0, 0, 0)$ and $(2, 1, 0, 0)$ may it use?
2. The signal-to-noise ratio is 20 dB. What is $\frac PN$, and what changes for $C$ if the noise power is halved?
3. Why is $h(X + Z) - h(Z)$ the same number if all voltages are measured in millivolts?
4. The levels $-3, -1, 1, 3$ are equally likely and $N = 1$. Compute $P$ and $C$.
:::
