---
title: Source and channel can be separated
---

A real sender does not have equally likely messages. It has a text, a picture or a stream of measurements. Chapter 5 removes what is superfluous in such data, and this chapter adds protection against noise. Is it wise to do these two jobs one after the other? The first job takes out redundancy, and the second one puts redundancy in. Perhaps one clever encoder that sees the source and the channel together does better.

Let the source give letters $V_1, V_2, \ldots$ from a finite alphabet $\mathcal{V}$ with at least two letters. The channel is used once for each source letter.

::: definition def:ccth-source-channel (Source-channel code) {lean="none: not in Mathlib"}
A *source-channel code* of length $n$ for the channel $W$ has an encoder $f : \mathcal{V}^n \to \mathcal{X}^n$ and a decoder $g : \mathcal{Y}^n \to \mathcal{V}^n$. Let $Y^n$ be the output for the input $f(V^n)$. The *word error* is $\mathbb{P}(g(Y^n) \ne V^n)$.
:::

A **source-channel separation** is a code of a special form, as in @fig:ccth-separation. A source encoder turns the word $V^n$ into the number $m$ of a message, and it knows nothing about the channel. A channel encoder turns $m$ into a codeword, and it knows nothing about the source. The receiver works in the reverse order.

::: figure fig:ccth-separation {fig=p5-ccth-separation width=1.0}
Two encoders and two decoders in a row. The source code and the channel code meet only at the number $m$. A joint method replaces the first two boxes by one box, and the last two boxes also.
:::

::: theorem thm:ccth-separation (Separation of source and channel) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel with the capacity $C$.

1. Let $H$ be a number with $\frac1n \log \frac1{p(V^n)} \to H$ in probability, and let $H < C$. Then for each $n$ there is a source code and a channel code such that their combination has a word error that goes to 0 for $n \to \infty$.
2. Let the source be stationary with the entropy rate $\overline H > C$. Then each source-channel code of the length $n \ge 1$, separated or not, has a word error of at least
$$ \frac{\overline H - C}{\log |\mathcal{V}|} - \frac1{n \log |\mathcal{V}|} . $$ {#eq:ccth-separation}
:::

::: proof
*Part 1.* Choose $\varepsilon > 0$ and $R$ with $H + \varepsilon \le R < C$. Let $T$ be the set of the words $v^n$ with $p(v^n) > 0$ and $|\frac1n \log \frac1{p(v^n)} - H| \le \varepsilon$. Each word in $T$ has a probability of at least $2^{-n (H + \varepsilon)}$, so $T$ has at most $2^{n (H + \varepsilon)} \le 2^{nR}$ words. The source encoder numbers the words of $T$, and it sends the number 1 for each word outside $T$. By @thm:ccth-coding there are $(n, M_n)$ codes with $M_n \ge 2^{nR}$ and maximal errors $\mu_n \to 0$. So there is a codeword for each number.

If $V^n$ is in $T$ and the channel decoder is right, the word is right. The channel code has an error of at most $\mu_n$ for *each* number. So the word error is at most
$$ \mathbb{P}(V^n \notin T) + \mu_n . $$ {#eq:ccth-separation-error}
The first term goes to 0 by the hypothesis on the source.

*Part 2.* Let $X^n = f(V^n)$, $\hat V^n = g(Y^n)$, and let $e$ be the word error. Then $V^n \to X^n \to Y^n$ is a Markov triple. By @thm:mutu-data-processing and @thm:cpty-n-letters, $I(V^n; Y^n) \le I(X^n; Y^n) \le nC$. Fano's inequality (@thm:cnvs-fano) for the $|\mathcal{V}|^n$ possible words gives $H(V^n \mid Y^n) \le 1 + e \, n \log |\mathcal{V}|$. By @thm:aepr-rate-exists, $H(V^n) \ge n \overline H$. Together
$$ n \overline H \le H(V^n) = I(V^n; Y^n) + H(V^n \mid Y^n) \le nC + 1 + e \, n \log |\mathcal{V}| . $$ {#eq:ccth-separation-chain}
Solve this for $e$.
:::

Part 1 needs codes with a small *maximal* error, and this is why we expurgated. The typical words are not exactly equally likely. The noise could hit the more likely ones, if we knew only the average.

The number $H$ has the same meaning in both parts for the sources of Chapter 4. For independent letters with one law it is the entropy $H(V_1)$, and $\overline H = H(V_1)$. For a stationary irreducible Markov chain $H = \overline H$ is the entropy rate by @thm:aepr-markov-aep and @thm:aepr-markov-rate. In these cases our proof is complete. For all ergodic sources part 1 holds by @thm:aepr-smb, which we stated without proof. So for these sources the simple test $\overline H < C$ or $\overline H > C$ decides, and a joint code can do nothing that separated codes cannot do for long words.

::: example ex:ccth-markov-source (A lamp over a noisy line)
The chain of @ex:aepr-chain goes from 0 to 1 with the chance 0.1 and from 1 to 0 with the chance 0.4. Its entropy rate is 0.569. The binary symmetric channel with the noise 0.05 has $C = 0.714$. So one use for each letter is enough.

The source code must know the memory of the chain. The letter 1 has the share 0.2, and $h(0.2) = 0.722$. A code that treats the letters as independent needs 0.722 bits for each letter. This is more than $C$, and the plan fails.

With the noise 0.1 we have $C = 0.531$, and here $\log |\mathcal{V}| = 1$. Now each method has a word error of at least $0.0384 - \frac1n$.
:::

The theorem is why a compressed file can go over a radio link, a wire or a disk. The programmer who writes the compression does not ask which one. The two sides agree on bits.

## What separation costs

The theorem speaks about long words. For short words a joint method can win, and sometimes no coding at all is best.

::: example ex:ccth-uncoded (A fair bit with no code)
The source gives fair bits, and the channel is the erasure channel with $\alpha = \frac12$. So $H = 1 > C = \frac12$, and some bits must get lost. The receiver marks the bits that it does not know, and all others must be right for sure. How many bits are marked on average?

*No code can do better than one half.* Let $L$ be the number of marked bits in a word of $n$ bits. Given the output, only the marked bits are uncertain, so $H(V^n \mid Y^n) \le \mathbb{E}(L)$. But $H(V^n \mid Y^n) = n - I(V^n; Y^n) \ge n - \frac n2$. So $\mathbb{E}(L) \ge \frac n2$.

*No code at all reaches this.* Send each bit as it is. On average $\frac n2$ bits are lost, for each $n$, already for $n = 1$. There is no delay and no table.

*Separated codes for $n = 2$.* The source code keeps $k$ of the two bits, and the channel code sends the kept bits as one number in 2 uses. Its decoder gives the whole number or nothing. For $k = 0$ two bits are lost. For $k = 1$ the kept bit is lost only if both uses fail, so $1 + \frac14 = 1.25$ bits are lost on average. For $k = 2$ both uses must succeed, and $2 \cdot \frac34 = 1.5$ bits are lost. The best of these three plans loses 1.25 bits, and the plan without a code loses 1.
:::

Here the source fits the channel by luck: the channel destroys bits in exactly the way that is allowed. Chapter 11 treats such a loss in general, with separation for sources that need not arrive exactly.

For networks separation can fail for all lengths. We state an example of Thomas Cover, Abbas El Gamal and Masoud Salehi [@covergamalsalehi1980]. Two senders have one bit each, and the pair $(U, V)$ is uniform on $(0, 0)$, $(0, 1)$, $(1, 1)$. The receiver gets the sum of the two inputs as a number 0, 1 or 2. If each sender sends its bit without a code, the sum shows the pair exactly. Now separate the two jobs. The pair has $\log 3 = 1.585$ bits, and independent inputs give the receiver at most 1.5 bits. So the separated plan fails. Chapter 12 has the tools for the number 1.5.

::: check chk:ccth-separation
1. A source of independent letters has the law $(\frac12, \frac14, \frac18, \frac18)$. Over which binary symmetric channels can it be sent with one use for each letter? Over which with three uses?
2. In part 2 let $|\mathcal{V}| = 2$, $\overline H = 0.9$ and $C = 0.5$. Find the bound for $n = 5$ and for $n \to \infty$.
3. Why is the average error of the channel code not enough in part 1?
4. In @ex:ccth-uncoded let $\alpha = 0.1$. Compare the plan with $k = 2$ and the plan without a code for $n = 2$.
:::
