---
title: The binary symmetric channel
---

So far an adversary flipped at most $t$ bits. Real noise is random: each bit flips with a small probability, independently, and we ask how often a code fails.

::: definition def:chan-bsc (Binary symmetric and erasure channels)
Let $0 \le p \le 1$. The **binary symmetric channel** with crossover probability $p$ takes a word $x \in \{0, 1\}^n$ and returns $y = x + z$. The noise $z \in \mathbb{F}_2^n$ is drawn from the product (@def:dp-product-space) of $n$ copies of the space $\{0, 1\}$ in which 1 has the weight $p$ and 0 has the weight $1 - p$. The **binary erasure channel** with erasure probability $p$ replaces each bit of $x$ by $?$ with probability $p$, independently.
:::

::: lean def:chan-bsc
:::

So the noise lives on a [[finite-probability-space|finite probability space]], and a position with $z_i = 1$ is an error. For a fixed word $x$ the channel returns $y$ with probability
$$ \mathbb{P}(y \mid x) = p^{d(x, y)} (1 - p)^{n - d(x, y)} , $$ {#eq:chan-bsc-law}
since $y = x + z$ exactly when $z = x + y$, a vector of weight $d(x, y)$. @fig:chan-channels draws both channels for one bit.

::: figure fig:chan-channels {fig=d5-chan-channels width=1}
The two channels on one bit. Left: the binary symmetric channel flips the bit with probability $p$. Right: the binary erasure channel replaces it by $?$ with probability $p$.
:::

::: algorithm alg:chan-bsc (The binary symmetric channel)
1. for $i = 1, 2, \dots, n$
2. | draw $u$ uniform in $[0, 1)$
3. | if $u < p$, let $y_i \leftarrow 1 - x_i$, else $y_i \leftarrow x_i$
4. return $y$
:::

```go file=examples/D5/channel/channel.go region=bsc
y := make([]int, len(x))
for i, b := range x {
    y[i] = b
    if rng.Float64() < p {
        y[i] = 1 - b
    }
}
return y
```

## The most likely codeword

Maximum likelihood decoding picks a codeword $c$ with $\mathbb{P}(y \mid c)$ as large as possible. When all messages are equally likely, this is the codeword that is most likely given $y$.

::: proposition prop:chan-ml-nearest (Maximum likelihood is nearest codeword)
On the binary symmetric channel with $0 < p < 1/2$, a codeword maximizes $\mathbb{P}(y \mid c)$ exactly when it minimizes $d(y, c)$. So maximum likelihood decoding is nearest codeword decoding.
:::

::: proof
By @eq:chan-bsc-law, $\mathbb{P}(y \mid c) = (1 - p)^n \lambda^{d(y, c)}$ with $\lambda = p/(1 - p)$. Since $0 < p < 1/2$, we have $0 < \lambda < 1$, so the probability strictly decreases as $d(y, c)$ grows.
:::

::: lean prop:chan-ml-nearest
:::

For $p = 0$ the channel returns the codeword sent, which is the only codeword at distance 0 from $y$. For $p > 1/2$ the receiver should first flip every bit, and for $p = 1/2$ the output says nothing. So we assume $p < 1/2$.

## How often a code fails

The number of errors $\operatorname{wt}(z)$ is binomial (@prop:dp-binomial), with $\mathbb{P}(\operatorname{wt}(z) = i) = \binom{n}{i} p^i (1 - p)^{n - i}$, mean $pn$ and variance $p(1 - p) n$. A code that corrects $t$ errors fails only when more than $t$ errors happen.

::: example ex:chan-fail-small (The repetition and Hamming codes)
The repetition code of length 3 fails exactly when 2 or 3 bits flip, with probability $3p^2(1 - p) + p^3$, which is $0.028$ for $p = 0.1$. The Hamming code fails exactly when 2 or more bits flip. Then the decoder returns the codeword within distance 1 of $y$, which exists since the balls fill all words (@ex:chan-no-six), and it is not $c$. So the Hamming code fails with probability $1 - (1 - p)^7 - 7p(1 - p)^6$, which is $0.00203$ for $p = 0.01$. Without a code, 4 bits fail with probability $1 - 0.99^4 = 0.0394$.
:::

The function `Simulate` sends $10^5$ random data words of 4 bits through the channel with $p = 0.05$ (seed 1). The repetition scheme (12 bits) failed 2799 times, against the prediction $10^5 (1 - (1 - 3p^2 + 2p^3)^4) = 2868.6 \pm 52.8$. The Hamming scheme (7 bits) failed 4399 times, against $4438.1 \pm 65.1$.

Longer repetition codes fail less often (@fig:chan-repetition).

::: proposition prop:chan-repetition (Repetition drives the failure to 0) {lean="none: the bound for the binomial tail and its limit are not in the module; the proof is long"}
Let $0 < p < 1/2$ and $n = 2m + 1$. The repetition code of length $n$ with majority vote fails with probability
$$ P_n = \sum_{i=m+1}^{n} \binom{n}{i} p^i (1 - p)^{n - i} \le p \, \bigl(4p(1 - p)\bigr)^m , $$
and $P_n \to 0$ as $m \to \infty$.
:::

::: proof
The vote is wrong exactly when at least $m + 1$ copies flip. For $i \ge m + 1$, $p^i (1 - p)^{n - i} = p^{m+1} (1 - p)^m \lambda^{i - m - 1} \le p^{m+1} (1 - p)^m$ with $\lambda = p/(1 - p) < 1$. The $\binom{n}{i}$ with $i \ge m + 1$ add up to half of $2^n$, since $\binom{n}{i} = \binom{n}{n - i}$. So
$$ P_n \le 2^{2m} p^{m+1} (1 - p)^m = p \, \bigl(4p(1 - p)\bigr)^m . $$
Now $4p(1 - p) = 1 - (1 - 2p)^2 < 1$, so the bound tends to 0.
:::

::: figure fig:chan-repetition {fig=d5-chan-repetition width=1}
The failure probability $P_n$ of the repetition codes of length $n = 1, 3, 5, 7$ against $p$, on a logarithmic scale. At $p = 0.1$ the values are $0.1$, $0.028$, $0.0086$ and $0.0027$.
:::

The price is the rate $1/n$, which tends to 0. The next two sections show that codes of a fixed rate $R > 0$ can also drive the failure to 0.

::: check chk:chan-channel
1. On the binary symmetric channel with $p = 0.2$, compute $\mathbb{P}(y \mid x)$ for $x = 00000$ and $y = 01001$.
2. The repetition code of length 5 receives $10110$. Which bit does maximum likelihood decoding return when $p = 0.1$, and which when $p = 0.9$?
3. Why does the Hamming code fail every time that exactly two of its bits flip?
:::
