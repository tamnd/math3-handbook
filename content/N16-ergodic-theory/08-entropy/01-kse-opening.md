---
title: Two kinds of coin
---

Let $\sigma$ be the shift on the two-sided sequences. Take the [[bernoulli-shift|Bernoulli shift]] for $(\frac12, \frac12)$ and the one for $(\frac13, \frac13, \frac13)$. Are they isomorphic modulo null sets, in the sense of @eq:kpm-isomorphic?

The tools of the earlier chapters do not decide this. Both systems are ergodic and mixing (@thm:wmx-mixing-examples). Both have countable Lebesgue spectrum, so they are spectrally isomorphic (@thm:kpm-lebesgue).

Count words instead. In $n$ steps the first system gives one of $2^n$ words, all with the same probability. The second gives one of $3^n = 2^{1.585 n}$ words. To write down $n$ steps of the first system we need $n$ bits. For the second we need about $1.585 \, n$ bits. But an isomorphism may send one symbol to a pattern that uses many symbols, even infinitely many. So we must show that no clever coding saves bits.

There is a second question. What replaces the number of words if the words do not have the same probability? Take a coin that shows $1$ with the probability $0.1$. A typical word of length $n$ has about $\frac{n}{10}$ ones, and most of the $2^n$ words are far from that. Put the words in the order of falling probability, and count how many of them we need for a total probability of $0.99$. @fig:kse-opening shows this number.

::: example ex:kse-count (A thousand tosses)
For $n = 1000$ there are $2^{1000}$ words, about $1.07 \cdot 10^{301}$. For the coin $(\frac12, \frac12)$ we need $99$ percent of them. For the coin $(0.9, 0.1)$ we need only about $1.02 \cdot 10^{160} = 2^{531.5}$ words. That is $0.532$ bits per symbol. For $n = 100$ the number is $0.629$ bits per symbol.
:::

The numbers per symbol go down to a limit. We guess it as follows. A typical word of length $n$ has about $0.1 \, n$ ones, so its probability is about
$$ 0.1^{0.1 n} \cdot 0.9^{0.9 n} = e^{-hn} , \qquad h = -0.1 \log 0.1 - 0.9 \log 0.9 = 0.3251 . $$ {#eq:kse-guess}
So about $e^{hn}$ such words carry a mass near $1$. In bits, $h$ is $0.4690$.

@thm:kse-smb proves this for each ergodic system in place of a coin. Before that we need the number $h$ for a system without symbols. It will be the supremum of the information per step over all partitions. This does not depend on names, so isomorphic systems have the same entropy. One good partition is enough for the supremum, by the theorem of Kolmogorov and Sinai.

::: check chk:kse-opening
1. How many bits per symbol do we need for a fair die with six faces?
2. A coin shows $1$ with the probability $0.1$. Which word of length $n$ has the largest probability? Is this word typical?
:::
