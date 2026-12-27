---
title: Codes and laws, redundancy and regret
---

We want to compare codes for texts whose source is unknown. For this we first replace codes by laws. Then the extra cost of a code is a divergence, and all tools of Chapter 2 apply.

Let $\mathcal{X}$ be a finite alphabet and fix $n$. Let a uniquely decodable code give the word $x^n$ the length $\ell(x^n)$ in bits. The numbers $q(x^n) = 2^{-\ell(x^n)}$ have a sum of at most 1, as in the proof of @thm:srcd-entropy-bound. If the sum is smaller, we make one of the numbers larger until it is 1. So $q$ is a law on $\mathcal{X}^n$ with $\log \frac1{q(x^n)} \le \ell(x^n)$ for each word. In the other direction, let $q$ be any law on $\mathcal{X}^n$ with $q(x^n) > 0$ for all words. By @thm:srcd-arithmetic there is a prefix-free code with
$$ \ell(x^n) < \log \frac1{q(x^n)} + 2 . $$ {#eq:lziv-code-law}
So codes for words of length $n$ and laws on these words are the same up to 2 bits for the whole text. From now on we choose laws $q$, and we call $\log \frac1{q(x^n)}$ the cost of $x^n$.

::: definition def:lziv-regret (Redundancy and regret) {lean="none: not in Mathlib"}
Let $\mathcal{P}$ be a set of laws on $\mathcal{X}^n$, and let $q$ be a law on $\mathcal{X}^n$ with $q(x^n) > 0$ for all words. The redundancy of $q$ for the law $p$ in $\mathcal{P}$ is $D(p \,\Vert\, q)$. The **regret of a code** with the law $q$ for the word $x^n$, compared with $\mathcal{P}$, is
$$ \max_{p \in \mathcal{P}} \log \frac{p(x^n)}{q(x^n)} , $$ {#eq:lziv-regret}
if some law in $\mathcal{P}$ gives $x^n$ a positive probability and the maximum exists.
:::

Both numbers compare two costs. If $X^n$ has the law $p$, then $D(p \,\Vert\, q)$ is the mean of $\log \frac1{q(X^n)} - \log \frac1{p(X^n)}$. So the redundancy is the mean number of extra bits against a coder who knows $p$. The regret needs no random text. Look at one text after everything is over, and choose the law in $\mathcal{P}$ that fits it best. The regret is the number of bits that this law would have saved. Each redundancy is a mean of numbers that are at most the regret. So, if the maxima exist,
$$ D(p \,\Vert\, q) = \sum_{x^n} p(x^n) \log \frac{p(x^n)}{q(x^n)} \le \max_{x^n} \max_{p' \in \mathcal{P}} \log \frac{p'(x^n)}{q(x^n)} \qquad \text{for each } p \in \mathcal{P} . $$ {#eq:lziv-red-reg}
A bound of the regret for all words is the stronger promise. It holds for each text and says nothing about chance.

## Coins

Our first class is the set of all coins. For $\theta$ in $[0, 1]$ let $p_\theta$ be the law of $n$ independent bits that are 1 with the chance $\theta$. A word with $k$ ones has
$$ p_\theta(x^n) = \theta^k (1 - \theta)^{n - k} . $$ {#eq:lziv-coin}
Which coin fits the word best? Write $t = \frac kn$. Then
$$ \log \frac1{p_\theta(x^n)} = n \Big( t \log \frac1\theta + (1 - t) \log \frac1{1 - \theta} \Big) . $$
The bracket is the cost of a coin with the chance $t$ under the belief $\theta$. By @eq:mutu-cross it is $h(t)$ plus a divergence. By @thm:mutu-nonnegative it is at least $h(t)$, with equality exactly for $\theta = t$. This includes $t = 0$ and $t = 1$, where $0^0 = 1$. So
$$ \max_\theta p_\theta(x^n) = 2^{-n h(k/n)} , $$ {#eq:lziv-best-coin}
and the regret of $q$ for the word $x^n$ is $\log \frac1{q(x^n)} - n \, h(\frac kn)$. This is the number that we called the extra bits in @sec:lziv-opening.

::: proposition prop:lziv-two-part (Count first) {lean="none: not in Mathlib"}
Let $n \ge 1$, and for a word $x^n$ of bits with $k$ ones let
$$ q^*(x^n) = \frac1{(n + 1) \binom nk} . $$ {#eq:lziv-two-part}
This is a law on $\{0, 1\}^n$. Compared with all coins, its regret is at most $\log(n + 1)$ for each word, with equality exactly for $k = 0$ and $k = n$.
:::

::: proof
There are $\binom nk$ words with $k$ ones, so together they get $\frac1{n + 1}$. The $n + 1$ values of $k$ give the sum 1.

Let $\theta$ be a coin and let $x^n$ have $k$ ones. All words with $k$ ones have the same probability $p_\theta(x^n)$, and together they have at most 1. So $\binom nk p_\theta(x^n) \le 1$, and
$$ \frac{p_\theta(x^n)}{q^*(x^n)} = (n + 1) \binom nk p_\theta(x^n) \le n + 1 . $$
Equality for the best coin $\theta = \frac kn$ means that $n$ flips of this coin always show exactly $k$ ones. This holds for $\theta = 0$ and $\theta = 1$. For $0 < \theta < 1$ each count has a positive probability, so there is no equality.
:::

The law $q^*$ is the law of the first method in @sec:lziv-opening, without rounding. The bound $\log (n + 1)$ is too large for most words. For $n = 1000$ and $k = 100$ the regret is 5.39 bits, and $\log 1001 = 9.97$. The number of words with $k$ ones is much smaller than $2^{n h(k/n)}$, and this pays back a part of the price. @exr:lziv-round finds the same price in another way: it sends a rounded value of $\frac kn$.

For an alphabet with $m$ letters the same method sends the count of each letter but one. Its regret is at most $(m - 1) \log (n + 1)$. Section 4.5 used this idea for a set of words with one fixed rate (@thm:aepr-universal). Here the length can follow the text.

## Universal codes

For a class of sources we ask that the extra cost for each letter disappears.

::: definition def:lziv-universal (Universal code) {lean="none: not in Mathlib"}
Let $\mathcal{S}$ be a set of stationary sources with the finite alphabet $\mathcal{X}$. For each $n \ge 1$ let there be a uniquely decodable code for the words in $\mathcal{X}^n$, with the lengths $\ell_n(x^n)$. This sequence of codes is a **universal code** for $\mathcal{S}$ if for each source in $\mathcal{S}$, with its entropy rate $\overline H$,
$$ \frac1n \, \mathbb{E} \, \ell_n(X^n) \to \overline H \qquad (n \to \infty) . $$ {#eq:lziv-universal}
:::

The codes must not depend on the source. By @thm:srcd-entropy-bound and @thm:aepr-rate-exists the left side is at least $\frac1n H(X^n) \ge \overline H$ for each code. So the definition asks for the best possible limit, for all sources of the class at once. The speed can differ from source to source.

::: example ex:lziv-universal-coins (All coins)
Take the arithmetic code for the law $q^*$ of @prop:lziv-two-part. For a coin $\theta$ the mean length is less than $n h(\theta) + D(p_\theta \,\Vert\, q^*) + 2$, and by @eq:lziv-red-reg this is at most $n h(\theta) + \log(n + 1) + 2$. Divide by $n$. The limit is $h(\theta)$, so this code is universal for all coins. Here the speed is the same for all of them.

It is not universal for all stationary sources. The source that repeats one fair bit for ever has the rate 0, and the code is good for it, since the words $00 \ldots 0$ and $11 \ldots 1$ cost $\log (n + 1)$ bits. But take the source that alternates, $0101 \ldots$ or $1010 \ldots$ with equal chances. It has the rate 0 too, and half of its bits are 1. The code sees the count only and pays about 1 bit for each letter.
:::

::: pitfall pit:lziv-one-text (A code for one text)
"This code needs 5 bits for my text" says little. For each single text there is a code that gives it the word 0. The regret compares $q$ with a class $\mathcal{P}$, and the law $q$ is chosen before the text is seen.
:::

::: check chk:lziv-redundancy
1. Compute the regret of $q^*$ for a word with $n = 2$ and $k = 1$.
2. Let $\mathcal{P}$ contain only the uniform law on $\{0, 1\}^n$. Which law $q$ has the least maximal regret?
3. A set $\mathcal{P}$ contains $M$ laws. Let $q$ be their mean, with the weight $\frac1M$ for each. Show that the regret of $q$ is at most $\log M$.
:::
