---
title: The weak converse
---

A code turns a message into a guess of the message, and the only link between the two is the channel. The channel carries at most $nC$ bits. Fano's inequality says what this means for the error.

::: theorem thm:cnvs-weak-converse (Weak converse) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$. Each $(n, M)$ code with $M \ge 2$ and the rate $R = \frac1n \log M$ has an average error of at least
$$ 1 - \frac CR - \frac1{nR} . $$ {#eq:cnvs-weak-converse}
This holds for each encoder and each decoder, also if the decoder uses extra randomness. In particular, no rate above $C$ is achievable.
:::

::: proof
Let the message $m$ be uniform on $\{1, \ldots, M\}$. Let $X^n = x^n(m)$, let $Y^n$ be the output, and let $\hat m$ be the answer of the decoder. Given $X^n$ the output does not depend on the message, and $\hat m$ is made from $Y^n$. So $m \to X^n \to Y^n$ and $m \to Y^n \to \hat m$ are Markov triples. By @thm:mutu-data-processing and @thm:cpty-n-letters,
$$ I(m; Y^n) \le I(X^n; Y^n) \le n C . $$ {#eq:cnvs-message-information}
The first step reads the triple $m \to X^n \to Y^n$ backwards, as @sec:mutu-data-processing allows. The chance of $\hat m \ne m$ is the average error of the code. By @cor:cnvs-uniform-guess it is at least $1 - \frac{nC + 1}{\log M}$, and $\log M = nR$.

Now let $R > C$ and suppose that $R$ is achievable. The codes from the definition have rates $R_n \ge R$. Their maximal errors are at least their average errors, and these are at least $1 - \frac C{R_n} - \frac1{n R_n} \ge 1 - \frac CR - \frac1{nR}$. The limit of the right side is $1 - \frac CR > 0$. So the errors do not go to 0.
:::

This is called the **weak converse**. It says that the errors do not go to 0, but it does not say that they go to 1. The proof is short because each step has its own theorem: Fano's inequality for the guess, data processing for the encoder, and Chapter 7 for the $n$ uses.

::: corollary cor:cnvs-bsc (The binary symmetric channel) {lean="none: not in Mathlib"}
Let $0 \le \varepsilon \le 1$. Each code with $M \ge 2$ messages, the length $n$ and the rate $R$ for the binary symmetric channel with the noise $\varepsilon$ has an average error of at least
$$ 1 - \frac{1 - h(\varepsilon)}R - \frac1{nR} . $$
:::

::: proof
For each input law $I(X; Y) = H(Y) - h(\varepsilon) \le 1 - h(\varepsilon)$, with equality for a fair bit $X$, because then $Y$ is fair too. So this channel has $C = 1 - h(\varepsilon)$.
:::

The first chapter of D5 (Coding Theory) states this bound with the same constants, and it refers to this volume for the tools. So the gap in that chapter is now closed.

::: example ex:cnvs-bsc-numbers (Two rates for the noise 0.1)
Here $C = 0.531$. For $R = 0.6$ the error is at least $1 - \frac{0.531}{0.6} - \frac1{0.6 \, n}$. For $n = 1000$ this is 0.1133, and for $n \to \infty$ it rises to 0.115. For $R = 0.75$ the two numbers are 0.2907 and 0.292.

Short codes are a different matter. The code with two checks has $n = 5$ and $R = 0.6$. There the bound is $-0.218$, while the true error is 0.213. For $R = 0.6$ the bound is positive only from $n = 15$ on.
:::

## Errors of bits

A wrong block can have one wrong bit or many. A buyer who sends pictures cares about the share of wrong bits. Let the message be a word $S^k$ of $k \ge 1$ independent fair bits, so $M = 2^k$ and $R = \frac kn$. The decoder answers with a word $\hat S^k$ of $k$ bits. The *bit error* of the code is
$$ b = \frac1k \sum_{j=1}^k \mathbb{P}(\hat S_j \ne S_j) , $$ {#eq:cnvs-bit-error}
the mean share of wrong bits.

::: proposition prop:cnvs-bit-error (Bits are wrong too) {lean="none: not in Mathlib"}
Each code with $k = nR$ message bits as above has
$$ R \, \big( 1 - h(b) \big) \le C . $$ {#eq:cnvs-bit-bound}
So if $R > C$, then $b \ge b_0$, where $b_0$ is the number between 0 and $\frac12$ with $h(b_0) = 1 - \frac CR$.
:::

::: proof
Let $b_j = \mathbb{P}(\hat S_j \ne S_j)$. By part 3 of @thm:entr-chain-rule and @thm:entr-conditioning, $H(S^k \mid Y^n) \le \sum_j H(S_j \mid Y^n)$. By @thm:cnvs-fano for two letters each term is at most $h(b_j)$. The function $h$ is concave on $[0, 1]$ (@thm:entr-concave). We use the inequality there $k - 1$ times, once for each new term of the mean, and get
$$ H(S^k \mid Y^n) \le \sum_{j=1}^k h(b_j) \le k \, h(b) . $$
On the other side $H(S^k \mid Y^n) = k - I(S^k; Y^n) \ge k - nC$ by @eq:cnvs-message-information. Together $k (1 - h(b)) \le nC$, and we divide by $n$. If $R > C$, then $h(b) \ge 1 - \frac CR > 0$. The function $h$ increases from 0 to 1 between 0 and $\frac12$, so $b \ge b_0$ or $b > \frac12$. In both cases $b \ge b_0$.
:::

The bound does not contain $n$. For the noise 0.1 and $R = 0.6$ we get $h(b) \ge 0.115$ and $b \ge 0.0154$. A message of 600 bits has at least 9 wrong bits on average. For $R = 0.75$ the bound is $b \ge 0.0513$.

@fig:cnvs-weak shows both bounds. Slightly above capacity the bit error may be tiny. The curve for blocks starts with the slope 1. The curve for bits starts with the slope 0, because $h$ is infinitely steep at 0. Its slope then grows so fast that the picture hardly shows the flat start.

::: figure fig:cnvs-weak {fig=p5-cnvs-weak width=1.0}
Lower bounds above capacity, against the rate as a multiple of $C$. The upper curve is the limit $1 - \frac CR$ of the bound for blocks. The lower curve is the bound $b_0$ for bits, with $h(b_0) = 1 - \frac CR$.
:::

How good are the bounds? Suppose that codes with a rate slightly below $C$ and small errors exist, as Chapter 9 proves. Then a sender with a rate $R > C$ can send a part $\frac CR$ of the bits safely, and the receiver tosses a coin for the others. The bit error is about $\frac12 (1 - \frac CR)$. For $R = 0.6$ this is 0.0575, almost four times the bound 0.0154.

::: check chk:cnvs-converse
1. A code for a channel with $C = 0.5$ has the rate 0.8. Which bound for the average error remains for $n \to \infty$?
2. A channel has the capacity 0. What does the weak converse say about a code with $M = 2$ and about one with $M = 1024$? What is the exact best average error for $M$ messages?
3. Where does the proof use that the channel has no memory?
4. A code with $R = 2C$ has the bit error $b$. Show that $b \ge 0.11$.
:::
