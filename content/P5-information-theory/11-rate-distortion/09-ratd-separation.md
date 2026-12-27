---
title: Separation with a distortion
---

A source must go through a noisy channel, and the channel is too weak for an exact copy. In Chapter 9 the story ended there. Now we ask for the best copy that the channel allows.

The source gives independent letters $V_1, V_2, \ldots$ with the law $p$ on $\mathcal{V}$, and $d$ is a distortion function with answers in $\hat{\mathcal{V}}$. The channel has no memory and the capacity $C$. We use it once for each letter. So a code of length $n$ is a source-channel code as in @def:ccth-source-channel, but its decoder $g : \mathcal{Y}^n \to \hat{\mathcal{V}}^n$ gives answers. Its mean distortion is $\mathbb{E} \, d(V^n, \hat V^n)$, where $\hat V^n$ is the answer word.

::: theorem thm:ratd-separation (Separation with a distortion) {lean="none: not in Mathlib"}
Let the letters of the source be independent with the law $p$, and let the channel be memoryless with the capacity $C$.

1. If $D \ge D_{\min}$ and $R(D) < C$, then for each $\delta > 0$ and all large $n$ there is a code of length $n$ with a mean distortion of at most $D + \delta$.
2. If some code of some length $n$ has a mean distortion of at most $D$, then $R(D) \le C$.
:::

::: proof
*Part 1.* Choose $R$ with $R(D) < R < C$. By @thm:ratd-coding, for all large $n$ there is a source code with $M \le 2^{nR}$ words and a mean distortion of at most $D + \frac\delta2$. By @thm:ccth-coding there are channel codes with at least $2^{nR}$ codewords and maximal errors $\mu_n \to 0$. The source encoder gives a number $m$, and the channel code sends it.

If the number arrives, the answer is the one of the source code. If not, the distortion is at most the largest value $d_{\max}$ of $d$. For *each* number $m$ the chance of a wrong number is at most $\mu_n$. So the mean distortion is at most $D + \frac\delta2 + d_{\max} \mu_n$, and for all large $n$ this is at most $D + \delta$.

*Part 2.* Let $D' \le D$ be the mean distortion of the code, $X^n$ the input of the channel and $Y^n$ its output. By @lem:ratd-words, by @thm:mutu-data-processing for the chain $V^n \to X^n \to Y^n \to \hat V^n$, and by @thm:cpty-n-letters
$$ n R(D) \le n R(D') \le I(V^n; \hat V^n) \le I(X^n; Y^n) \le n C . $$ {#eq:ratd-separation}
:::

Let $C > 0$, and let $D^*$ be the smallest $D$ with $R(D) \le C$. It exists, because $R$ is continuous. By part 2 no code of any length has a mean distortion below $D^*$. Above $D^*$ we have $R(D) < C$, since $R$ falls strictly until it is 0. So by part 1 each mean distortion above $D^*$ is possible for long words. The theorem does not say if a code has the mean distortion $D^*$ itself.

::: example ex:ratd-coin-bsc (Two coins over one channel)
The binary symmetric channel with the noise 0.11 has the capacity $1 - h(0.11) = 0.5001$.

*A fair coin.* The equation $1 - h(D) = 1 - h(0.11)$ gives $D^* = 0.11$. But if we send each toss as it is, the share of wrong bits is also 0.11. So the best result comes without any code, at $n = 1$ and without delay. The same holds for each noise $q < \frac12$: the fair bit has $R(q) = 1 - h(q) = C$.

*A coin with the chance 0.2.* Now $R(D) = h(0.2) - h(D)$. The equation $0.7219 - h(D) = 0.5001$ gives $D^* = 0.0356$. The tosses without a code still have the share 0.11 of errors. So here long codes can remove two thirds of the errors.
:::

Why is the fair coin so lucky? In @eq:ratd-separation all steps are equalities for it. The fair bit is the best input of the channel, and the channel is the best test channel of the fair bit. For the second coin both sentences are false.

@fig:ratd-separation shows another side of the fair coin. A separated plan is made for one noise.

::: figure fig:ratd-separation {fig=p5-ratd-separation width=0.9}
A fair coin over the binary symmetric channel with the noise $q$. The line is the share of errors without a code, and by the theorem no code gets below it. The flat piece is the limit for separated plans with the source code made for $D = 0.11$. Such a plan works for each noise below 0.11, but less noise does not improve the result.
:::

The source code of the plan has already lost 11 percent of the bits, before the channel does anything. A better channel cannot give them back. The bits without a code get better with each improvement of the channel. If the noise is above 0.11, the line shows that no plan keeps the share 0.11.

So the theorem says that two separate machines are enough *in the limit*, for a channel that we know. It does not say that they are the best choice for short words, or for a channel that changes.

::: check chk:ratd-separation
1. A fair bit goes over a memoryless channel with $C = \frac12$, one use for each bit. Is the mean share of errors 0.1 possible? Is 0.12 possible?
2. We may use the channel twice for each letter. Which condition takes the place of $R(D) < C$?
3. Where does the proof use that the *maximal* error of the channel code is small?
:::
