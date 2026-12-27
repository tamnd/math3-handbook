---
title: Codes and their errors
---

To prove that no code can do something, we have to say what a code is. The definition should leave out nothing that a clever engineer could try.

::: definition def:cnvs-code (Channel code) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$, and let $n, M \ge 1$. An $(n, M)$ **channel code** has two parts.

1. The *encoder* gives each message $m \in \{1, \ldots, M\}$ a word $x^n(m) \in \mathcal{X}^n$, its *codeword*.
2. The *decoder* is a function $g$ from $\mathcal{Y}^n$ to $\{0, 1, \ldots, M\}$. The value 0 means "I cannot decide".

The *rate* of the code is $R = \frac1n \log M$ bits for each use. Let $D_m$ be the set of the output words $y^n$ with $g(y^n) = m$. The *error* of the message $m$ is
$$ \lambda_m = 1 - W^n(D_m \mid x^n(m)) = \sum_{y^n \notin D_m} W^n(y^n \mid x^n(m)) . $$ {#eq:cnvs-lambda}
The *average error* is $\frac1M \sum_m \lambda_m$, and the **maximal error of the code** is $\max_m \lambda_m$.
:::

A message with 600 bits is one of $M = 2^{600}$ messages, so a code with $n = 1000$ has the rate 0.6. The average error is the chance of a wrong block if all messages are equally likely. It is at most the maximal error. So a lower bound for the average error is the stronger statement, and we prove our bounds for the average.

The sets $D_1, \ldots, D_M$ are disjoint, because the decoder gives one answer for each word. This small fact is the heart of @sec:cnvs-strong-converse. Two messages may have the same codeword, but then their two errors have a sum of at least 1.

::: example ex:cnvs-small-codes (Three small codes)
Take the binary symmetric channel with the noise 0.1.

1. *Three copies.* Let $n = 3$, $M = 2$, with the words 000 and 111, and the majority decides. The rate is $\frac13$. Both errors are $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$.
2. *Five copies.* The rate is $\frac15$, and both errors are 0.00856.
3. *Two checks.* Let $n = 5$ and $M = 8$. The message is $(a, b, c)$ with three bits, and the codeword is $(a, b, c, a + b, a + c)$ modulo 2. The rate is $\frac35$. The decoder looks at the two checks. If both hold, it changes nothing. If both fail, it flips $a$. If only the first fails, it flips $b$, and if only the second fails, it flips $c$.

The third decoder is right if no bit is wrong, or if exactly one of the first three bits is wrong and no other. In every other case it gives a wrong message. So each message has the error
$$ 1 - \big( 0.9^5 + 3 \cdot 0.1 \cdot 0.9^4 \big) = 1 - 0.787 = 0.213 . $$
Three bits without any check are all right with the chance $0.9^3 = 0.729$. The checks help a little, and the price is a lower rate.
:::

## The best decoder

The encoder is fixed, and all messages are equally likely. Which decoder has the smallest average error? Look at one output word. The decoder should name a message that gives this word the largest chance.

::: proposition prop:cnvs-ml (The best decoder) {lean="none: not in Mathlib"}
Let the codewords $x^n(1), \ldots, x^n(M)$ be fixed. Each decoder has an average chance of success of at most
$$ \frac1M \sum_{y^n \in \mathcal{Y}^n} \max_{1 \le m \le M} W^n(y^n \mid x^n(m)) . $$ {#eq:cnvs-ml}
Equality holds exactly if $g(y^n)$ is a message with the largest $W^n(y^n \mid x^n(m))$ for each word $y^n$ where this largest value is positive. A decoder that uses extra randomness has the same upper bound.
:::

::: proof
Let the decoder answer $m$ with the probability $\rho(m \mid y^n)$. For a decoder without randomness this is 1 for $m = g(y^n)$ and 0 otherwise. The average chance of success is
$$ \frac1M \sum_{m=1}^M \sum_{y^n} W^n(y^n \mid x^n(m)) \, \rho(m \mid y^n) = \frac1M \sum_{y^n} \sum_{m=1}^M \rho(m \mid y^n) \, W^n(y^n \mid x^n(m)) . $$
For fixed $y^n$ the weights $\rho(m \mid y^n)$ are at least 0 and have a sum of at most 1. So the inner sum is at most the largest value of $W^n(y^n \mid x^n(m))$. If this value is positive, equality needs the full weight 1 on messages that reach it. If it is 0, the answer does not matter.
:::

Such a decoder is called a *maximum likelihood* decoder. For the binary symmetric channel with a noise $0 < \varepsilon < \frac12$ the chance $\varepsilon^t (1 - \varepsilon)^{n - t}$ falls with the number $t$ of changed bits. So the best decoder takes a codeword at the smallest [[hamming-distance|Hamming distance]] from the output. All three decoders of @ex:cnvs-small-codes do this. For the two checks, each of the 32 output words is a codeword or differs from one in a single bit.

For large $n$ the proposition describes a goal, not a program. A code with $n = 1000$ and the rate 0.5 has $2^{500}$ codewords, and nobody can compare them all. The lower bounds of this chapter hold for the best decoder, so they hold for each decoder that is fast enough to be built.

## Achievable rates

A code with a fixed length on a noisy channel usually has some error. So we ask for a sequence of codes whose errors go to 0 while the rate stays up.

::: definition def:cnvs-achievable (Achievable rate) {lean="none: not in Mathlib"}
A number $R \ge 0$ is an **achievable rate** of the channel $W$ if for each $n \ge 1$ there is an $(n, M_n)$ code with $M_n \ge 2^{nR}$ such that the maximal errors of these codes go to 0 for $n \to \infty$.
:::

The definition asks for the maximal error, so every message is safe in the end. @exr:cnvs-average-maximal shows that the average error would give the same rates, up to the border. If $R$ is achievable, then each smaller rate is achievable too, with the same codes.

The rate 0 is always achievable, with one message. Repetition gives no more: for a binary symmetric channel the errors of the codes with $n$ copies go to 0 for $\varepsilon < \frac12$, but their rates $\frac1n$ go to 0 as well. A typewriter that prints the letter of the key or the next one has the achievable rate $\log 13$, with $n$ letters from the 13 safe keys and no error at all (@sec:cpty-opening).

Which rates are achievable for the channel with the noise 0.1? The next section shows that none is above 0.531. Chapter 9 shows that all rates below 0.531 are achievable.

::: check chk:cnvs-codes
1. A code has the rate $\frac12$ and the length 20. How many messages does it have?
2. For the code with two checks, the word 11111 arrives. What does the decoder say?
3. A code has an average error of 0.01 and $M = 100$ messages. How large can the maximal error be?
4. The decoder in the code with two checks may also answer 0 if a check fails. What is its chance of an error now, and what is its chance of a wrong message?
:::
