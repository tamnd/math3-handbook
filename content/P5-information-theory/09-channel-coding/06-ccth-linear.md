---
title: Linear codes are good enough
---

A random table needs a memory of $n 2^{nR}$ bits. A linear code needs a small matrix. This section shows that for the binary symmetric channel we lose nothing if all codewords come from one matrix.

A message is now a row $u$ of $k$ bits, so $M = 2^k$. Let $G$ be a matrix of bits with $k$ rows and $n$ columns. The codeword of $u$ is $uG$, where all sums are taken modulo 2. The set of the words $uG$ is a *linear code* with the *generator matrix* $G$. For a fixed word $v$ of $n$ bits the words $uG + v$ form a shifted code.

If the rows of $G$ are not independent, some $u \ne 0$ has $uG = 0$. Then each codeword belongs to at least two messages. For each output the decoder can name only one message, so the average chance of success is at most $\frac1M \sum_{y^n} \max_u W^n(y^n \mid uG)$. This is at most $\frac1M$ times the number of different codewords, so at most $\frac12$. Thus a code with an average error below $\frac12$ has a matrix of rank $k$.

::: lemma lem:ccth-linear-pairs (Two words are independent) {lean="none: not in Mathlib"}
Let all bits of $G$ and $v$ be independent and fair. For two different messages $u$ and $u'$ the words $uG + v$ and $u'G + v$ are independent, and each is uniform on $\{0, 1\}^n$.
:::

::: proof
Let $w = u - u'$. Some bit $w_j$ is 1. The word $wG$ is the row $j$ of $G$ plus a sum of other rows. The row $j$ is uniform and independent of the other rows, so $wG$ is uniform. The word $v$ is uniform and independent of $G$. So $(u'G + v, \, wG)$ is a uniform pair of words: given $G$, the first word is uniform, and $wG$ depends only on $G$. The first word of the lemma is the sum of the two, and $(a, b) \mapsto (a + b, a)$ is a bijection of pairs of words. So the two words in the lemma are a uniform pair as well.
:::

Every three of the words are independent too, since two different differences that are not 0 are linearly independent over bits. Four words need not be. For the messages $0$, $u$, $u'$ and $u + u'$ the sum of the four words is 0. But @thm:ccth-one-shot needs only pairs.

::: theorem thm:ccth-linear (Linear codes reach capacity) {lean="none: not in Mathlib"}
Take the binary symmetric channel with the noise $p$, where $0 < p < \frac12$. Let $0 < R < 1 - h(p)$ and $k_n = \lceil nR \rceil$. For each $n \ge 1$ there is a generator matrix $G_n$ with $k_n$ rows and $n$ columns such that the maximal errors of these codes, with the best decoders, go to 0 for $n \to \infty$. For large $n$ the matrix $G_n$ has the rank $k_n$.
:::

::: proof
*A shifted code.* The uniform law on $\{0, 1\}$ is a best input law, so the density $S_n = i(X^n; Y^n)$ has the mean $nC$ with $C = 1 - h(p)$ and the variance $nV$. Let $\kappa = C - R > 0$ and use $M = 2^{k_n}$ and $\gamma = \frac{n \kappa}2$ in @cor:ccth-simple. The codewords $uG + v$ are uniform and independent in pairs by @lem:ccth-linear-pairs, and the proof of @thm:ccth-one-shot needs no more. Since $k_n \le nR + 1$, the mean over $(G, v)$ of the average error is at most
$$ \mathbb{P}\Big( S_n \le nC - \frac{n \kappa}2 + 1 \Big) + 2^{-n \kappa / 2} \le \frac{nV}{(\frac{n \kappa}2 - 1)^2} + 2^{-n \kappa / 2} $$
for $n \kappa > 2$, by Chebyshev's inequality. This goes to 0. For each $n$ choose a pair $(G_n, v_n)$ that is not worse than the mean.

*No shift.* Let $g$ be the decoder for the shifted code. The channel adds a random word $Z^n$ of flips that does not depend on the input. So $uG_n + v_n + Z^n$ is the output of the shifted code, and $uG_n + Z^n$ is the output of the linear code. Give the linear code the decoder $y \mapsto g(y + v_n)$. Then both codes make the same errors for the same flips, and the average errors agree.

*The maximal error.* For large $n$ the average error is below $\frac12$, so $G_n$ has the rank $k_n$. Let $L$ be the set of codewords. The words $y + L = \{y + c : c \in L\}$ form a *coset*, and the cosets cut $\{0, 1\}^n$ into disjoint parts. In each coset choose one word $e$ with the fewest ones, its *leader*. The decoder takes the leader $e$ of the coset of $y$ and answers the message $u$ with $uG_n = y - e$. This codeword is as close to $y$ as possible, so by @prop:cnvs-ml no decoder has a smaller average error. The answer is right exactly if the word of flips $Z^n$ is a leader. This event does not depend on $u$. So all messages have the same error, and the maximal error is equal to the average error.
:::

For the noise $p > \frac12$ the receiver first flips all bits and has the noise $1 - p$. For $p = 0$ take the first $k_n$ columns of $G_n$ as the unit matrix.

So for this channel the search can be limited to matrices. For $n = 1000$ and $k = 500$ a matrix has 500,000 bits instead of $1000 \cdot 2^{500}$. The encoder adds rows. But the decoder is still slow in general, because it needs a leader for each of the $2^{n - k}$ cosets.

For small $n$ a matrix with a plan beats a random table by far.

::: example ex:ccth-hamming (Sixteen words of length 7)
The Hamming code has $k = 4$, $n = 7$ and the matrix
$$ G = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{pmatrix} . $$
Two different codewords differ in at least 3 places. The $2^{7 - 4} = 8$ leaders are the zero word and the 7 words with a single one. So for the noise 0.05 the error of each message is
$$ 1 - 0.95^7 - 7 \cdot 0.05 \cdot 0.95^6 = 0.0444 . $$

Now draw 16 words of 7 fair bits. The mean over all $2^{112}$ tables of the average error can be computed exactly, and with the best decoder it is 0.181. This is four times as much. A reason is easy to see: 16 random words are all different only with the chance 0.376. The bound of @thm:ccth-one-shot is 0.360 here.

Longer random codes with the same rate $\frac47$ are better. The mean is 0.145 for $n = 14$ and 0.103 for $n = 28$, and it goes to 0, since $\frac47 < C = 0.714$. The Hamming code has only one length. To use it on a longer page we must repeat it, and then more pages fail.
:::

The mean for the random table comes from a sum over the number $t$ of flips. Let $a = \binom7t 2^{-7}$ be the chance that a random word has the distance $t$ from the output, and $b$ the chance of a larger distance. If the decoder tosses a fair coin between equally close words, the sent word wins with the chance $\frac{(a + b)^{16} - b^{16}}{16 a}$. The mean of this number over $t$ is the chance of success. @exr:ccth-nearest-word asks for the reason.

::: check chk:ccth-linear
1. Let $k = 2$ and $n = 3$. Which chance does a random matrix $G$ have to be of rank 2?
2. Show that for a linear code of rank $k$ the smallest distance between two codewords is the smallest number of ones in a codeword that is not 0.
3. Where does the proof use that the channel adds a word of flips that is independent of the input?
:::
