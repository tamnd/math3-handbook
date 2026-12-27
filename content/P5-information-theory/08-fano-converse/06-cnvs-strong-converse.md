---
title: The strong converse
---

The weak converse leaves a door open. For the rate 0.6 it allows a code that is right in 88 percent of all blocks. For a large block length no such code exists, and a count of sets shows why.

Take the binary symmetric channel with the noise 0.1 and $n = 1000$. For a fixed codeword about 100 bits are changed, and an output word with exactly 100 changed bits has the chance $0.1^{100} \cdot 0.9^{900} = 2^{-469}$. So a decoder that is right in a good part of the cases needs about $2^{469}$ words in each set $D_m$. The sets are disjoint and there are only $2^{1000}$ words. This is enough for about $2^{531}$ messages. A code with the rate 0.6 has $2^{600}$ messages, so the sets have at most $2^{400}$ words on average. That is a tiny part of what they need.

@fig:cnvs-decoder draws the two cases. The proof makes the count exact, and it replaces the number of words by a weight. For a general channel the right weight is the product law of $q^*$, the output law of all best input laws (@cor:cpty-minimax).

::: figure fig:cnvs-decoder {fig=p5-cnvs-decoder width=1.0 panels=2}
The space of all output words, cut into the disjoint sets $D_m$. The disks are the likely outputs of the codewords. Left: few messages, and each disk fits into its set. Right: too many messages, and each set covers only a small part of its disk. There one disk and its set are marked.
:::

For a letter $x$ and an output $y$ with $W(y \mid x) > 0$ let
$$ i(x; y) = \log \frac{W(y \mid x)}{q^*(y)} . $$ {#eq:cnvs-density}
Here $q^*(y) > 0$, because a best law reaches each output that can be reached at all (@sec:cpty-kkt). If $Y$ has the law $W_x$, the mean of $i(x; Y)$ is $D(W_x \,\Vert\, q^*)$, and by @cor:cpty-minimax this is at most $C$. Let $V$ be the largest variance of $i(x; Y)$ under $W_x$, over all letters $x$. For the noise 0.1 the law $q^*$ is uniform. The value of $i$ is $\log 1.8 = 0.848$ for a right bit and $\log 0.2 = -2.322$ for a wrong one. So the mean is 0.531 and $V = 0.09 \cdot (\log 9)^2 = 0.904$ for both letters.

::: theorem thm:cnvs-strong-converse (Strong converse) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$, and let $V$ be as above. Each $(n, M)$ code with the rate $R$, without feedback, has for each $\delta > 0$ an average chance of success of at most
$$ 2^{-n (R - C - \delta)} + \frac V{n \delta^2} . $$ {#eq:cnvs-strong}
So for a fixed rate $R > C$ the average error of all codes tends to 1 for $n \to \infty$.
:::

::: proof
Let $Q(y^n) = \prod_i q^*(y_i)$. For the message $m$ let $B_m$ be the set of all output words with
$$ W^n(y^n \mid x^n(m)) > 2^{n (C + \delta)} Q(y^n) . $$ {#eq:cnvs-bad-set}

*The set $B_m$ is rare.* Send $m$, and let $x_i$ be the letters of $x^n(m)$. The outputs $Y_1, \ldots, Y_n$ are independent, and $Y_i$ has the law $W_{x_i}$. Only words with a positive probability occur, and for them @eq:cnvs-bad-set says that $\sum_i i(x_i; Y_i) > n (C + \delta)$. The sum has a mean of at most $nC$ and a variance of at most $nV$. So it is above its mean by more than $n \delta$, and by @thm:chebyshev-inequality
$$ W^n(B_m \mid x^n(m)) \le \frac{nV}{(n \delta)^2} = \frac V{n \delta^2} . $$

*Outside of $B_m$.* There $W^n(y^n \mid x^n(m)) \le 2^{n (C + \delta)} Q(y^n)$. We add this over the words of $D_m$ that are not in $B_m$:
$$ W^n(D_m \mid x^n(m)) \le \frac V{n \delta^2} + 2^{n (C + \delta)} Q(D_m) . $$
The sets $D_m$ are disjoint, so the numbers $Q(D_m)$ have a sum of at most 1. The mean over the $M = 2^{nR}$ messages is at most @eq:cnvs-strong.

*The limit.* Let $R > C$ and $\delta = \frac12 (R - C)$. The bound is $2^{-n (R - C)/2} + \frac{4V}{n (R - C)^2}$, and it goes to 0.
:::

By @prop:cnvs-ml a decoder with extra randomness is not better, so the bound holds for it too. A theorem of this type, "above capacity the error tends to 1", is called a **strong converse**. So for these channels capacity is a sharp border. Below it, as Chapter 9 shows, the best error goes to 0, and above it the best error goes to 1.

::: example ex:cnvs-strong-numbers (How long is long?)
Take the noise 0.1. For each $n$ we choose the best $\delta$ with a program. The numbers are rounded up.

| $n$ | $R = 0.6$ | $R = 0.75$ |
| --- | --- | --- |
| 100 | no bound | 0.343 |
| 1000 | 0.243 | 0.0214 |
| 10000 | 0.0199 | 0.0020 |
| 100000 | 0.0020 | 0.0002 |

For $R = 0.6$ and $n = 100$ the formula is larger than 1 for each $\delta$, so it says nothing. For $n = 1000$ the best $\delta$ is 0.0625, close to the gap $R - C = 0.069$. The first term is then 0.011, and most of the bound comes from Chebyshev's inequality.
:::

@fig:cnvs-strong shows the bound for three lengths. For longer codes the fall comes closer to the capacity.

::: figure fig:cnvs-strong {fig=p5-cnvs-strong width=1.0}
The upper bound @eq:cnvs-strong for the average chance of success on the binary symmetric channel with the noise 0.1, with the best $\delta$ for each rate. The thin line is for $n = 1000$, the middle one for $n = 10000$ and the thick one for $n = 100000$. The dashed line is the capacity. Where the formula is above 1 it says nothing, and the picture shows 1.
:::

If all variances are 0, the second term vanishes, and we can let $\delta$ go to 0. For the typewriter with 26 keys $q^*$ is uniform and $i(x; Y) = \log 13$ always. So the success is at most $\frac{13^n}M$ for each code with $M$ messages.

## Where it fails

The strong converse needs a channel that behaves the same in the long run. Suppose nature decides once, with the chance 0.1, that the link is dead for the whole block, and then each output is the sign "?". Otherwise every bit arrives. A sender without any code transmits $n$ bits in $n$ uses and has the rate 1. The information about the message is $0.9 \, n$ bits, so this rate is above the information for each use. But the error is about 0.1 for each large $n$. It goes neither to 0 nor to 1. In the sense of @def:cnvs-achievable no positive rate is achievable here, because each code with $M \ge 2$ messages has an error of at least $0.1 \cdot \frac12$. So the number 0.9 is not a capacity. Such a channel has memory, and the first case of the list in @sec:cnvs-opening is real for it.

::: remark rem:cnvs-lists (Lists of answers) {lean="none: not in Mathlib"}
Let the decoder answer with a list of at most $L$ messages, and call it a success if the sent message is on the list. Now $D_m$ is the set of words whose list contains $m$, and each word lies in at most $L$ of these sets. So the numbers $Q(D_m)$ have a sum of at most $L$, and the rest of the proof is the same. The bound @eq:cnvs-strong holds with $R - \frac1n \log L$ in place of $R$. A list whose length does not grow exponentially in $n$ does not raise the largest rate. D5 (Coding Theory) finds a border of the same form, $1 - h(\varrho)$, for lists against every pattern of at most $\varrho n$ errors.
:::

::: remark rem:cnvs-exponent (How fast?) {lean="none: not in Mathlib"}
Chebyshev's inequality gives a bound of the order $\frac1n$. The truth is an exponential decay, as @exr:cnvs-exponent shows with Hoeffding's inequality. In 1973 Suguru Arimoto gave a bound of the form $2^{-nE}$ with a formula for the exponent $E > 0$ [@arimoto1973]. The converse also holds with feedback, and @exr:cnvs-strong-feedback asks you to prove it.
:::

::: check chk:cnvs-strong-converse
1. A code for the typewriter with 26 keys has $n = 10$ and the rate $\log 13 + 0.5$. How large can its chance of success be?
2. Which step of the proof would fail for sets $D_m$ that overlap?
3. A channel has $C = 0.4$ and $V = 1$. Give a bound for the success of codes with $R = 0.6$ and $n = 10000$. Use $\delta = 0.1$.
4. Does the theorem say that each single message has a small chance of success above capacity?
:::
