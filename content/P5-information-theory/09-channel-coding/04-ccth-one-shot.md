---
title: A bound for one use, and the speed
---

The typical decoder makes three tests, and each test wastes something. One test is enough. It compares how likely the output is after the word with how likely it is without any knowledge of the word.

::: definition def:ccth-density (Information density) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$, let $p$ be a law on $\mathcal{X}$ and $q = pW$ its output law. For $q(y) > 0$ the **information density** of $x$ and $y$ is
$$ i(x; y) = \log \frac{W(y \mid x)}{q(y)} . $$ {#eq:ccth-density}
It is $-\infty$ if $W(y \mid x) = 0$. For $q(y) = 0$ we also put $i(x; y) = -\infty$.
:::

Let $(X, Y)$ have the joint law $p(x) W(y \mid x)$. Then $W(Y \mid X) > 0$ and $q(Y) > 0$ with probability one, so $i(X; Y)$ is finite, and $\mathbb{E} \, i(X; Y) = I(p, W)$ by @prop:mutu-forms. In Chapter 8 we used this density for a best input law. Here $p$ is any law, and $W$ may be a channel for one use or for a block.

::: theorem thm:ccth-one-shot (Dependence testing bound) {lean="none: not in Mathlib"}
Let $W$ be a channel, $p$ a law on $\mathcal{X}$ and $M \ge 2$. Put $t = \log \frac{M - 1}2$. There is a code with $M$ messages for one use of $W$ with an average error of at most
$$ \mathbb{E} \, 2^{- \max(0, \, i(X; Y) - t)} , $$ {#eq:ccth-one-shot}
where $(X, Y)$ has the law $p(x) W(y \mid x)$.
:::

The number $t$ is $-1$ for $M = 2$, so it can be negative. The bound comes from @polyanskiy2010, and the name says what the decoder does: it tests whether $x$ and $y$ depend on each other.

::: proof
*The codes.* Draw the codewords $X(1), \ldots, X(M)$, each with the law $p$, such that every two of them are independent.

*The decoder.* It takes the smallest $m$ with $i(x(m); y) > t$. If there is no such $m$, it answers 0. The value $t$ itself does not pass the test.

*The error of the message $m$.* An error needs one of two events. The right word fails the test, that is $i(X(m); Y) \le t$. Or an earlier word passes it: $i(X(m'); Y) > t$ for some $m' < m$. For the first event $(X(m), Y)$ has the law $p(x) W(y \mid x)$. For the second one $X(m')$ is independent of $X(m)$, and $Y$ depends only on $X(m)$ and the noise. So $X(m')$ and $Y$ are independent, with the laws $p$ and $q$. By the union bound the mean of $\lambda_m$ over all codes is at most
$$ \mathbb{P}\big( i(X; Y) \le t \big) + (m - 1) \, \mathbb{P}\big( i(\tilde X; Y) > t \big) , $$
where $\tilde X$ has the law $p$ and is independent of $Y$. The mean of $m - 1$ over the messages $1, \ldots, M$ is $\frac{M - 1}2 = 2^t$.

*Change of the law.* If $p(x) > 0$ and $i(x; y) > t$, then $W(y \mid x) > 0$ and $q(y) = W(y \mid x) \, 2^{-i(x; y)}$. Hence
$$ \mathbb{P}\big( i(\tilde X; Y) > t \big) = \sum_{x, y \, : \, i(x; y) > t} p(x) \, q(y) = \sum_{x, y \, : \, i(x; y) > t} p(x) \, W(y \mid x) \, 2^{-i(x; y)} . $$ {#eq:ccth-change}

*The sum.* So the mean over the codes of the average error is at most
$$ \sum_{x, y \, : \, i(x; y) \le t} p(x) W(y \mid x) + \sum_{x, y \, : \, i(x; y) > t} p(x) W(y \mid x) \, 2^{t - i(x; y)} . $$
This is the mean of 1 where $i(X; Y) \le t$, and of $2^{-(i(X; Y) - t)}$ where $i(X; Y) > t$. So it is @eq:ccth-one-shot. At least one code is not worse than the mean.
:::

The proof uses only that every *two* codewords are independent. @sec:ccth-linear rests on this.

::: corollary cor:ccth-simple (A simple form) {lean="none: not in Mathlib"}
For each $\gamma > 0$ the code of @thm:ccth-one-shot has an average error of at most
$$ \mathbb{P}\big( i(X; Y) \le \log M + \gamma \big) + 2^{-\gamma} . $$ {#eq:ccth-simple}
:::

::: proof
If $i(X; Y) > \log M + \gamma$, then $i(X; Y) - t > \log M - \log \frac{M - 1}2 + \gamma > \gamma$, and the variable in @eq:ccth-one-shot is less than $2^{-\gamma}$. Otherwise it is at most 1.
:::

Chapter 10 has outputs that are real numbers. Let the input alphabet be finite. For each input $x$ let the output have a piecewise continuous density $W(y \mid x) > 0$ on $\mathbb{R}$. Then $q(y) = \sum_x p(x) W(y \mid x)$ is a positive density, and $i(x; y)$ is defined as before. Given the word $x^n$, the outputs $Y_1, \ldots, Y_n$ are independent with the densities $W(y \mid x_j)$. The next proof needs only integrals over one variable.

::: corollary cor:ccth-real-output (Outputs with a density) {lean="none: not in Mathlib"}
Take such a channel, a law $p$ on its input alphabet, and $n, M \ge 1$ and $\gamma > 0$. Draw $M$ independent words, each with $n$ independent letters of the law $p$. For each table of words there is a decoder such that for each message $m$ the mean of the error $\lambda_m$ over the tables is at most
$$ \mathbb{P}\Big( \sum_{j=1}^n i(X_j; Y_j) \le \log M + \gamma \Big) + 2^{-\gamma} , $$ {#eq:ccth-real-output}
where the pairs $(X_j, Y_j)$ are independent with the law $p(x) W(y \mid x)$. So at least one table has an average error of at most this number.
:::

::: proof
Let $s = \log M + \gamma$. The decoder takes the smallest $m$ with $\sum_j i(x_j(m); y_j) > s$. As in the proof of @thm:ccth-one-shot, the mean of $\lambda_m$ is at most
$$ \mathbb{P}\Big( \sum_j i(X_j; Y_j) \le s \Big) + (M - 1) \, \mathbb{P}\Big( \sum_j i(\tilde X_j; Y_j) > s \Big) , $$
where the word $\tilde X^n$ has the law of $X^n$ and is independent of $Y^n$. By @thm:markov-inequality the last chance is at most $2^{-s}$ times the mean of the product $\prod_j 2^{i(\tilde X_j; Y_j)}$. Its $n$ factors are independent, so its mean is the product of $n$ means. Each of them is
$$ \sum_x p(x) \int q(y) \, \frac{W(y \mid x)}{q(y)} \, dy = \sum_x p(x) \int W(y \mid x) \, dy = 1 . $$
So the second term is at most $(M - 1) \, 2^{-s} < 2^{-\gamma}$. There are finitely many tables, and at least one is not worse than the mean.
:::

Now apply @cor:ccth-simple to $n$ uses, so to the channel $W^n$ with independent letters. The density of two words is a sum, $i(x^n; y^n) = \sum_i i(x_i; y_i)$. Its terms are independent with the mean $I(p, W)$. So for $R < C$ and a best law the weak law proves the coding theorem a second time, without typical sets. The new proof tells more, as @fig:ccth-density shows. The error comes from the few outputs whose density per letter falls below the rate.

::: figure fig:ccth-density {fig=p5-ccth-density width=1.0 panels=2}
The law of $\frac1n i(X^n; Y^n)$ for the noise 0.11, with $n = 100$ on the left and $n = 1000$ on the right. The bars have the height of the probabilities. The dashed line is the rate 0.404, and $C = 0.5$. The part below the rate is shaded. For $n = 100$ the share 0.133 of the law lies below the rate. For $n = 1000$ this share is 0.0010.
:::

## Exact sums for the symmetric channel

Take the binary symmetric channel with the noise $p$, where $0 < p < \frac12$, and fair input bits. If the noise flips $t$ of the $n$ bits, then $i(x^n; y^n) = n + \log \big( p^t (1 - p)^{n - t} \big)$. So @eq:ccth-one-shot becomes a sum over $t$:
$$ \sum_{t=0}^n \binom nt \min\Big( p^t (1 - p)^{n - t} , \; (M - 1) \, 2^{-n-1} \Big) . $$ {#eq:ccth-bsc-sum}
A computer adds these $n + 1$ terms quickly. The program in `examples/P5/coding2/` does it with logarithms, because the factors are too large and too small for its numbers.

```go file=examples/P5/coding2/coding2.go region=dtbound
// DTBound returns the sum of the dependence testing bound for a code of the
// length n on the binary symmetric channel with the noise p. The number of
// the messages is M, and logM1 is the logarithm of M - 1.
func DTBound(n int, logM1, p float64) float64 {
    wrong := logM1 - float64(n) - 1
    sum := 0.0
    for t := 0; t <= n; t++ {
        right := logNoise(n, t, p)
        sum += math.Exp2(logBinomial(n, t) + min(right, wrong))
    }
    return sum
}
```

For the noise 0.1, $n = 10{,}000$ and $M = 2^{5000}$ the sum is 0.000656. This is the code for the page of @sec:ccth-opening. For the rate 0.5 and the error 0.01 the length $n = 5300$ is enough.

## The price of a finite length

How close to $C$ can the rate be for a given $n$ and a given error? The answer needs one more number of the channel, the spread of the density.

::: definition def:ccth-dispersion (Dispersion) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ and $V(p, W) = \operatorname{Var} i(X; Y)$, where $(X, Y)$ has the law $p(x) W(y \mid x)$. The **channel dispersion** $V$ of $W$ is the smallest value of $V(p, W)$ over all best input laws $p$.
:::

The smallest value exists, because the set of the best laws is closed (@thm:cpty-exists) and $V(p, W)$ is continuous in $p$. The continuity needs a look at small $p(x)$. We have $p(x) W(y \mid x) \le q(y) \le 1$, so $|i(x; y)|$ is at most the larger of $\log \frac1{p(x)}$ and $\log \frac1{W(y \mid x)}$. So the term $p(x) W(y \mid x) \, i(x; y)^2$ tends to 0 with $p(x)$.

For the binary symmetric channel $V = p (1 - p) \log^2 \frac{1 - p}p$. As in Chapter 4, $Q^{-1}(\delta)$ is the number that a standard normal variable exceeds with the probability $\delta$.

::: corollary cor:ccth-dispersion (Rates close to capacity) {lean="none: not in Mathlib"}
Let $0 < \delta < 1$, let $p$ be any best input law, and let $V = V(p, W)$.

1. If $V > 0$, then for each $a > 0$ there is a number $n_0$ such that for each $n \ge n_0$ there is an $(n, M)$ code with an average error of at most $\delta$ and
$$ \log M \ge n C - \sqrt{n V} \, Q^{-1}(\delta) - a \sqrt n . $$ {#eq:ccth-dispersion}
2. If $V = 0$, then for each $n \ge 1$ there is an $(n, M)$ code with an average error of at most $\delta$ and $\log M \ge n C - \log \frac1{2 \delta}$.
:::

::: proof
Let $S_n = i(X^n; Y^n)$ be the sum of the $n$ densities. Its terms are independent, take finitely many values, and have the mean $C$ and the variance $V$.

*Part 1.* Let $z = Q^{-1}(\delta)$, let $L = nC - z \sqrt{nV} - a \sqrt n$ and $M = \lceil 2^L \rceil$. Since $V > 0$ forces $C > 0$, we have $L \ge 1$ for large $n$. So $M \ge 2$ and $\log M \le L + 1$. Use @cor:ccth-simple with $\gamma = \frac a2 \sqrt n$. The error is at most
$$ \mathbb{P}\Big( \frac{S_n - nC}{\sqrt{nV}} \le - z - \frac{a}{2 \sqrt V} + \frac1{\sqrt{nV}} \Big) + 2^{- \frac a2 \sqrt n} . $$
For large $n$ we have $\frac1{\sqrt{nV}} \le \frac a{4 \sqrt V}$. Then the first term is at most the chance of a value of at most $-z - \frac a{4 \sqrt V}$. By @thm:clt-mgf this chance tends to $\Phi(-z - \frac a{4 \sqrt V})$, where $\Phi$ is the distribution function of the standard normal law. This number is smaller than $\Phi(-z) = \delta$. The second term tends to 0. So the sum is at most $\delta$ for all large $n$.

*Part 2.* Now $S_n = nC$ with probability one. Let $M = 1 + \lfloor 2 \delta \, 2^{nC} \rfloor$. Then $M \ge 2 \delta \, 2^{nC}$, which is the bound for $\log M$. If $M = 1$, the code makes no error. If $M \ge 2$, then $t = \log \frac{M - 1}2 \le nC + \log \delta$. So @eq:ccth-one-shot is at most $2^{-(nC - t)} \le \delta$.
:::

For $\delta < \frac12$ the number $Q^{-1}(\delta)$ is positive. So the smallest $V$ gives the best bound, and this is why the dispersion is defined with the smallest value.

The corollary is one half of the truth. The other half is a theorem of @polyanskiy2010 that we state. Let $M^*(n, \delta)$ be the largest $M$ of an $(n, M)$ code with an average error of at most $\delta$. For each discrete memoryless channel and $0 < \delta \le \frac12$,
$$ \log M^*(n, \delta) = n C - \sqrt{n V} \, Q^{-1}(\delta) + O(\log n) . $$ {#eq:ccth-second-order}
For $\frac12 < \delta < 1$ the largest value of $V(p, W)$ over the best laws takes the place of $V$. There is one kind of exception, called "exotic" channels in the paper. For them this largest value is 0, but an input that no best law uses has the divergence $C$ and a density that is not constant. For $\delta > \frac12$ the paper then proves only an upper bound $nC + G n^{1/3}$ with a constant $G$.

For the noise $p$ with $0 < p < 1$ and $p \ne \frac12$ the paper finds the next term too: it is $\frac12 \log n$, up to a bounded error. The formula also settles the border case. If $V > 0$, a code with $M \ge 2^{nC}$ messages has for large $n$ an error above each $\delta < \frac12$. So the rate $C$ is not achievable.

::: example ex:ccth-speed (Short words for the noise 0.11)
Let $p = 0.11$. Then $C = 0.500$ and $V = 0.891$. The allowed error is $\delta = 0.001$, with $Q^{-1}(0.001) = 3.090$. For each $n$ the program finds the largest $M$ for which the sum @eq:ccth-bsc-sum is at most $\delta$. The table compares the rate $\frac1n \log M$ with $C - \sqrt{V/n} \, Q^{-1}(\delta)$, and with the same number plus $\frac{\log n}{2n}$.

| $n$ | proved rate | $C - \sqrt{V/n} \, Q^{-1}(\delta)$ | with $\frac{\log n}{2n}$ |
| --- | --- | --- | --- |
| 128 | 0.214 | 0.242 | 0.270 |
| 500 | 0.362 | 0.370 | 0.379 |
| 1000 | 0.404 | 0.408 | 0.413 |
| 2000 | 0.433 | 0.435 | 0.438 |

At $n = 1000$ a code reaches 81 percent of the capacity. The distance to $C$ shrinks like $\frac1{\sqrt n}$, so for half the distance the words must be about four times as long.
:::

@fig:ccth-speed shows the same numbers for more lengths.

::: figure fig:ccth-speed {fig=p5-ccth-speed width=1.0}
Rates for the noise 0.11 and the error 0.001 against the length $n$, on a logarithmic axis. Points: the rate that @thm:ccth-one-shot proves. Curve: the approximation $C - \sqrt{V/n} \, Q^{-1}(\delta)$. Dashed line: the capacity.
:::

::: check chk:ccth-one-shot
1. Compute the bound of @thm:ccth-one-shot for one use of the channel without noise on $k$ letters, with a uniform input and $M = k$. What is the best average error?
2. Compute $V$ for the erasure channel with the chance $\alpha$.
3. The typewriter of Chapter 7 has $V = 0$ for the uniform law. What does part 2 of @cor:ccth-dispersion promise for $\delta = 0.01$? How good is the code that uses every second letter?
4. A phone call needs words of at most $n = 128$ uses. Which share of the capacity 0.5 do we get for the error 0.001?
:::
