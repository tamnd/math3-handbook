---
title: Exercises
---

::: exercise exr:cnvs-fair-bit {level=1}
Let $X$ be a fair bit, and let the best guess from an observation $Y$ be wrong with the chance 0.1.

1. Give an upper bound for $H(X \mid Y)$ and a lower bound for $I(X; Y)$.
2. Find an observation for which both bounds are reached.
3. Now let $Y$ be the output of an erasure channel. Which $\alpha$ gives the error 0.1, and what is $H(X \mid Y)$?
:::

::: exercise exr:cnvs-hundred-words {level=1}
A code has 100 codewords of length 20.

1. Find its rate.
2. How many codewords does a code of length 20 with the rate $\frac12$ have?
3. How long can 100 codewords be if the rate is to be at least $\frac12$?
:::

::: exercise exr:cnvs-table-decoder {level=1}
A channel has three outputs $a$, $b$, $c$. Three messages are sent with one use each, and their rows are
$$ (0.5, 0.3, 0.2) , \qquad (0.2, 0.5, 0.3) , \qquad (0.3, 0.3, 0.4) . $$

1. Find the best decoder for equally likely messages and its average error.
2. Now the first message has the chance 0.6 and each other one 0.2. Which decoder is best now?
:::

::: exercise exr:cnvs-erasure-bound {level=1}
Let the erasure channel have $\alpha = 0.4$.

1. Which lower bound for the average error does @thm:cnvs-weak-converse give for $R = 0.75$ and $n = 1000$?
2. A sender transmits 10 fair bits in 10 uses, without any code. Compare the exact error of the best decoder with the bound.
:::

::: exercise exr:cnvs-equality {level=2}
Let $X$, $\hat X$, $e$ and $k$ be as in @thm:cnvs-fano, with $\hat X$ in $\mathcal{X}$ and $0 < e < 1$.

1. Show that $H(X \mid \hat X) = \varphi_k(e)$ exactly if the following holds for each value $\hat x$ of $\hat X$ with a positive chance: given $\hat X = \hat x$, the letter $\hat x$ has the chance $1 - e$, and each other letter has the chance $\frac e{k - 1}$.
2. Let $X$ be uniform on $k$ letters. Find for each $e$ an observation $Y$ with equality in both parts of @eq:cnvs-fano.
:::

::: exercise exr:cnvs-list {level=2}
Let $\Lambda$ be a list of exactly $L$ different letters that is made from the observation $Y$, with $1 \le L < k$. Let $e = \mathbb{P}(X \notin \Lambda)$.

1. Show that $H(X \mid Y) \le h(e) + (1 - e) \log L + e \log (k - L)$.
2. Let $X$ be uniform on $k = M$ values. Show that $e \ge 1 - \frac{I(X; Y) + 1}{\log (M/L)}$.
3. In the game at the start of the chapter you may now name 10 of the 1000 numbers. What is the bound for the hint of 3 bits?
:::

::: exercise exr:cnvs-best-error {level=3}
Fano's inequality bounds the entropy by the error. This exercise looks at the other direction. Let $e^*$ be the error of the best guess of $X$ from $Y$.

1. Show that $e^* \le \frac{H(X \mid Y)}{\log e}$, where the $e$ in $\log e$ is Euler's number. Why does the alphabet of $X$ not matter, also if it is countable?
2. Find random variables $X_1, X_2, \ldots$ on the alphabet $\{0, 1, 2, \ldots\}$ such that the guess 0 for $X_n$ has an error that tends to 0, but $H(X_n) \to \infty$.
3. Why does this not contradict @thm:cnvs-continuity?
:::

::: exercise exr:cnvs-average-maximal {level=2}
1. Let an $(n, M)$ code with $M \ge 2$ have the average error $a$. Show that there is an $(n, \lceil \frac M2 \rceil)$ code with a maximal error of at most $2a$.
2. Change @def:cnvs-achievable: ask only that the average errors go to 0. Show that each rate below such a rate is achievable in the old sense. So the supremum of the rates is the same.
:::

::: exercise exr:cnvs-source {level=2}
The letters $X_1, \ldots, X_n$ are independent with the law $p$ on $k \ge 2$ letters, and $H = H(p)$. A coder stores the word $X^n$ as one of at most $2^{nR}$ files, and a decoder reads the file and guesses the word. Let $e$ be the chance that the guess is wrong.

1. Show that
$$ e \ge \frac{H - R - \frac1n}{\log k} . $$
2. Compute the bound for bits that are 1 with the chance 0.11, for $R = 0.4$ and $n = 1000$.
:::

::: exercise exr:cnvs-erasure-feedback {level=2}
A sender with feedback transmits $k$ bits over the erasure channel with $0 < \alpha < 1$ by the plan of @sec:cnvs-feedback. But the time is limited to $n$ uses. If not all bits have arrived by then, this is an error.

1. Let $S_k$ be the number of uses until $k$ bits have arrived, without the limit. Find its mean and its variance.
2. Let $k \le nR$ with $0 < R < 1 - \alpha$. Show that the error is at most $\frac{\alpha R}{n (1 - \alpha - R)^2}$.
3. What is this for $\alpha = 0.4$, $R = 0.5$ and $n = 1000$? Compare with @thm:cnvs-feedback for $R = 0.7$.
:::

::: exercise exr:cnvs-uniform-gap {level=2}
Let $p$ be a law on $k \ge 2$ letters, let $u$ be the uniform law, and let $t = d_{TV}(p, u)$.

1. Show that $\log k - H(p) = D(p \,\Vert\, u)$ and that
$$ \frac2{\ln 2} t^2 \le \log k - H(p) \le h(t) + t \log (k - 1) . $$
2. Show that the gap is also at most $\frac{2k}{\ln 2} t^2$. (Look at @exr:mutu-chi-square.)
3. Compute the three bounds for $k = 4$ and $t = 0.01$.
:::

::: exercise exr:cnvs-noisy-scale {level=2}
One of $N$ coins is heavier than the others, each with the same chance. In each weighing you put equally many coins on the two pans of a scale. It shows "left", "right" or "equal". The scale tells the truth with the chance $1 - \varepsilon$, and it gives each of the two wrong answers with the chance $\frac\varepsilon2$, independently each time. You may plan each weighing after you see the earlier results.

1. Describe the search as a feedback code. What are the message, the input letter and the output letter?
2. Find the capacity of the channel.
3. Let $N = 1000$ and $\varepsilon = 0.1$. How many weighings do you need at least for an error of at most 0.1? How many does a scale without errors need at least?
:::

::: exercise exr:cnvs-good-bits {level=2}
A code sends $k$ fair bits. Let $b$ be its bit error @eq:cnvs-bit-error, and let $e$ be the chance that at least one bit is wrong.

1. Show that $b \le e \le k b$.
2. Suppose the bits are wrong independently with the chance 0.001 each, and $k = 1000$. Find $e$.
3. Use the same code for $N$ messages one after the other, over a channel without memory. Find the bit error and the block error of the long message with $Nk$ bits. So can a family of codes have a small constant bit error and a block error that tends to 1, below capacity?
:::

::: exercise exr:cnvs-strong-feedback {level=3}
Prove that the bound @eq:cnvs-strong holds for each feedback code too. (Fix the message. Compare $\sum_i i(X_i; Y_i)$ with $\sum_i D(W_{X_i} \,\Vert\, q^*)$, and show that the differences $U_i = i(X_i; Y_i) - D(W_{X_i} \,\Vert\, q^*)$ satisfy $\mathbb{E}[U_i U_j] = 0$ for $i \ne j$.)
:::

::: exercise exr:cnvs-exponent {level=3}
Let $c > 0$ be a number such that for each input $x$ the values $i(x; y)$ with $W(y \mid x) > 0$ lie in an interval of length $c$.

1. Show that each code without feedback has an average chance of success of at most $2^{-n (R - C - \delta)} + e^{-2 n \delta^2 / c^2}$, for each $\delta > 0$.
2. Conclude that for $R > C$ the success is at most $2 \cdot 2^{-nE}$ with a number $E > 0$ that does not depend on $n$ or on the code. Find such an $E$ for the noise 0.1 and $R = 0.75$, and compare the bound for $n = 1000$ with @ex:cnvs-strong-numbers.
3. Let a code with the rate $R_0 < R$ have a maximal error of at most $\frac12$. Add messages to it, and show that the success at the rate $R$ can be at least $\frac12 \cdot 2^{-n (R - R_0)}$. So the decay is not faster than exponential.
:::

::: exercise exr:cnvs-state-feedback {level=4 source=shraderpermuter2009}
A channel has the inputs 0, 1, 2, 3 and a state. Nature tosses a fair coin once, before the first use, and keeps the state for ever. In state $A$ the letters 0 and 1 arrive, and 2 and 3 become the sign ?. In state $B$ the letters 2 and 3 arrive, and 0 and 1 become ?. Sender and receiver do not know the state. Achievable rates are defined as in @def:cnvs-achievable.

1. Show that no rate above $\frac32$ is achievable without feedback.
2. Show that each rate below $\frac32$ is achievable without feedback, even with no error at all.
3. Show that with feedback each rate below $\log 3 = 1.585$ is achievable, and no rate above it.
:::

::: exercise exr:cnvs-random-codes {level=2 compute=true}
Take the binary symmetric channel with the noise 0.1 and $n = 10$. Choose $M$ codewords at random: all $10 M$ bits are independent and fair. The exact average error of the best decoder is a sum over the 1024 output words, by @prop:cnvs-ml.

1. Compute the mean of this error over 200 random codes for $M = 2^5$, $2^6$ and $2^8$. Say which generator and seed you use.
2. Compare with the lower bound of @cor:cnvs-bsc.
3. The rate 0.5 is below capacity. Why is the error still large?
:::

::: exercise exr:cnvs-lean-converse {level=2 lean=true}
The last step of @thm:cnvs-weak-converse is a statement about real numbers. Let `H` be $H(m \mid Y^n)$ and `I` the information $I(m; Y^n)$. Prove in Lean:

```lean
import Mathlib.Tactic

theorem weak_converse_arith (n R C H I e : ℝ) (hn : 0 < n) (hR : 0 < R)
    (hsplit : n * R ≤ H + I) (hfano : H ≤ 1 + e * (n * R))
    (hinfo : I ≤ n * C) : 1 - C / R - 1 / (n * R) ≤ e := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the game of the 1000 numbers why a hint of 3 bits leaves more than half of the guesses wrong. Then let your classmate find the bound for 6 bits.
- **Discuss.** A teacher repeats a sentence until the class nods. A radio program cannot do this. Which of the two has feedback, and what does the feedback change: how much is understood in an hour, or how hard it is to plan the talk?
- **Project.** Choose 16 words with 7 bits as codewords. Let a friend flip each bit with the chance 0.1, for example with a die with ten faces, and decode by the smallest distance. Count the errors of blocks and of bits in 50 rounds, and compare them with the two bounds of @sec:cnvs-converse for the rate $\frac47$. What does the bound for blocks say here?
