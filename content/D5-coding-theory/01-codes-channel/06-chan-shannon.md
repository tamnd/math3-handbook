---
title: Shannon's theorem for the binary symmetric channel
---

Repetition makes the failure and the rate small together. In 1948 Shannon showed that this trade is not forced [@shannon1948].

::: theorem thm:chan-shannon-bsc (Shannon's theorem for the BSC) {lean="none: a random code with a concentration bound; Mathlib has no channel coding theorem and the proof is long"}
Let $0 \le p < 1/2$ and $0 < R < 1 - h(p)$, and let $\varepsilon > 0$. For all large $n$ there is a binary code $C$ of length $n$ with $2^{\lceil Rn \rceil}$ codewords and a decoder with this property. For every codeword $c \in C$ sent through the binary symmetric channel with crossover probability $p$, the decoder fails with probability less than $\varepsilon$.
:::

The proof draws the codewords at random, shows that the random code is good on average, and keeps its good part. This is the probabilistic method of D1.

::: proof
We may assume $\varepsilon < 1/2$. Since $h$ is continuous and $h(p) < 1 - R$, there is $\gamma > 0$ with $p + \gamma < 1/2$ and $h(p + \gamma) < 1 - R$. Put $\eta = 1 - R - h(p + \gamma) > 0$, $r = \lfloor (p + \gamma) n \rfloor$ and $k = \lceil Rn \rceil$.

*The decoder.* For a list $x_1, \dots, x_N$ of words of length $n$, the ball decoder returns the index $j$ with $x_j \in B(y, r)$ if there is exactly one, and otherwise it fails. It fails on $x_i$ sent and $y$ received only if $d(x_i, y) > r$, or $x_j \in B(y, r)$ for some $j \ne i$.

*The random list.* Let $N = 2^{k+1}$. Draw $x_1, \dots, x_N$ uniformly and independently from $\{0, 1\}^n$, and draw the noise $z$ of the channel. All this lives on one product space (@def:dp-product-space). Fix an index $i$, send $x_i$, and let $y = x_i + z$. The weight $\operatorname{wt}(z)$ has the mean $pn$ and the variance $p(1 - p) n$. If $\operatorname{wt}(z) > r$, then $\operatorname{wt}(z) - pn > \gamma n$, since $r + 1 > (p + \gamma) n$. By Chebyshev's inequality (@thm:chebyshev-finite),
$$ \mathbb{P}(\operatorname{wt}(z) > r) \le \frac{p(1 - p) n}{\gamma^2 n^2} = \frac{p(1 - p)}{\gamma^2 n} . $$ {#eq:chan-shannon-cheb}
Now let $j \ne i$. For each fixed value of $x_i$ and $z$, exactly $V_2(n, r)$ of the $2^n$ values of $x_j$ lie in $B(y, r)$, and $x_j$ is uniform and drawn apart from $x_i$ and $z$. So $\mathbb{P}(x_j \in B(y, r)) = V_2(n, r)/2^n$. Since $r/n \le p + \gamma < 1/2$, @thm:chan-ball-entropy and @prop:chan-entropy-increasing give $V_2(n, r) \le 2^{h(r/n) n} \le 2^{h(p + \gamma) n}$. Let $X_i$ be the number of indices $j \ne i$ with $x_j \in B(y, r)$. By linearity of expectation (@thm:linearity-expectation-finite),
$$ \mathbb{E}[X_i] \le N \, 2^{h(p + \gamma) n - n} \le 2^{Rn + 2 - (1 - h(p + \gamma)) n} = 4 \cdot 2^{-\eta n} , $$
since $k + 1 \le Rn + 2$. By Markov's inequality (@prop:dp-markov), $\mathbb{P}(X_i \ge 1) \le \mathbb{E}[X_i]$.

*The average code is good.* For a fixed list, let $P_i$ be the probability over the noise that the ball decoder fails when $x_i$ is sent. The two bounds show that the mean of $P_i$ over the random list is at most $p(1 - p)/(\gamma^2 n) + 4 \cdot 2^{-\eta n}$. Take $n$ so large that this is less than $\varepsilon/2$. Then the mean of $\bar{P} = \frac{1}{N} \sum_i P_i$ is less than $\varepsilon/2$. A random variable takes a value at most its mean (@prop:dp-first-moment), so some list has $\bar{P} < \varepsilon/2$. Fix it.

*Delete the worse half.* By Markov's inequality the fraction of indices with $P_i \ge \varepsilon$ is at most $\bar{P}/\varepsilon < 1/2$. So at least $N/2 = 2^k$ indices have $P_i < \varepsilon$. Keep $2^k$ of them, and let $C$ be the set of their words. These words are distinct. If $x_i = x_j$ with $i \ne j$, the decoder fails on $x_i$ whenever $\operatorname{wt}(z) \le r$, so $P_i \ge 1 - \varepsilon/2 > \varepsilon$ by @eq:chan-shannon-cheb, and $i$ was not kept. Use the ball decoder of the kept list. Deleting words removes indices $j$ from the second cause of failure and adds none. So for each kept $i$ the failure probability is still at most $P_i < \varepsilon$.
:::

The code has rate at least $R$, and its failure probability is small for every codeword, not only on average.

The bound $1 - h(p)$ cannot be passed. We state the converse without proof, which uses the mutual information of P5 (Information Theory) and Fano's inequality.

::: proposition prop:chan-shannon-converse (The converse, stated) {lean="none: Mathlib has no mutual information of random variables and no inequality of Fano"}
Let $0 \le p \le 1/2$. Let $C$ be a binary code of length $n$ with $2^{Rn}$ codewords, where $R > 0$, used with any decoder on the binary symmetric channel with crossover probability $p$, and with all codewords equally likely. Then the decoder fails with probability at least
$$ 1 - \frac{1 - h(p)}{R} - \frac{1}{nR} . $$
:::

So for a fixed $R > 1 - h(p)$ the failure stays away from 0 as $n$ grows. The number $1 - h(p)$ is the capacity of the binary symmetric channel, in the sense of P5. For $p = 0.01$ it is $0.919$, and for $p = 0.1$ it is $0.531$. The binary erasure channel has capacity $1 - p$ (@exr:chan-shannon-bec).

::: example ex:chan-hamming-family (Hamming codes against the bound)
For each $r \ge 2$, Chapter 3 builds a Hamming code of length $n = 2^r - 1$ with $2^{n - r}$ codewords. It fails exactly when two or more bits flip, as in @ex:chan-fail-small. At $p = 0.01$ the codes for $r = 2, \dots, 7$ have the rates $0.33$, $0.57$, $0.73$, $0.84$, $0.90$ and $0.94$, and they fail with the probabilities $0.0003$, $0.002$, $0.010$, $0.038$, $0.13$ and $0.36$. The rates rise, but so do the failures. Shannon's theorem promises codes of rate $0.9$ with failure $10^{-6}$, at a large length. @fig:chan-shannon shows these codes against the promise.
:::

::: figure fig:chan-shannon {fig=d5-chan-shannon width=1}
Rate $R$ and failure probability (logarithmic scale) on the binary symmetric channel with $p = 0.01$. Repetition codes (circles) of length $1, 3, 5, 7$ and Hamming codes (dots) of length $3, 7, \dots, 127$. The dashed line is the capacity $0.919$: left of it Shannon's theorem gives any failure above 0 at a large length, right of it the converse keeps the failure of long codes away from 0.
:::

The gap is wide. Shannon's code is a random list of $2^k$ words, so the encoder stores $n 2^k$ bits and the decoder compares $y$ with every word. For $R = 1/2$ and $n = 200$, that is $2^{100}$ words. A useful code needs structure. Chapter 2 starts with linear codes, which a matrix of $k n$ bits describes, and Chapter 4 shows that random linear codes do as well as random codes in the trade of rate against distance. Parts II and IV of this volume build codes with fast decoders.

::: check chk:chan-shannon
1. Find $1 - h(p)$ for $p = 0.05$. Can a code of rate $0.8$ reach a small failure probability on this channel?
2. In the proof, why does the random list have $2^{k+1}$ words and not $2^k$?
3. Where does the proof use that $p + \gamma < 1/2$?
:::
