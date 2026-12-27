---
title: Several uses, several channels
---

A single use of a channel is rarely enough. This section computes the capacity of a word of uses, of two channels side by side, and of a choice between two channels. At the end we ask what is left if no error is allowed.

## Many uses

::: theorem thm:cpty-n-letters (Words carry at most the sum) {lean="none: not in Mathlib"}
Let $W_1, \ldots, W_n$ be channels, where $W_i$ goes from $\mathcal{X}_i$ to $\mathcal{Y}_i$. Let $X^n$ be a random word with any joint law, and let the output $Y^n$ have the probability $\prod_i W_i(y_i \mid x_i)$ given $X^n = x^n$. Then
$$ I(X^n; Y^n) \le \sum_{i=1}^n I(X_i; Y_i) \le \sum_{i=1}^n C(W_i) . $$ {#eq:cpty-n-letters}
If $X_1, \ldots, X_n$ are independent, the first inequality is an equality.
:::

::: proof
Add the joint law over all letters except $x_i$ and $y_i$. This gives $\mathbb{P}(X_i = x, Y_i = y) = \mathbb{P}(X_i = x) W_i(y \mid x)$. So the pair $(X_i, Y_i)$ belongs to the channel $W_i$, and $I(X_i; Y_i) \le C(W_i)$. This is the second inequality.

Fix a word $x^n$ with a positive probability. Given $X^n = x^n$, the letters of $Y^n$ are independent. By @cor:entr-subadditivity, $H(Y^n \mid X^n = x^n) = \sum_i H(W_i(\cdot \mid x_i))$. The mean over $x^n$ is
$$ H(Y^n \mid X^n) = \sum_{i=1}^n H(Y_i \mid X_i) . $$
By the same corollary $H(Y^n) \le \sum_i H(Y_i)$. We subtract and use @eq:mutu-forms:
$$ I(X^n; Y^n) = H(Y^n) - H(Y^n \mid X^n) \le \sum_{i=1}^n \big( H(Y_i) - H(Y_i \mid X_i) \big) = \sum_{i=1}^n I(X_i; Y_i) . $$
If the inputs are independent, then the joint law of $X^n$ and $Y^n$ is a product over $i$. So the outputs are independent too, and $H(Y^n) = \sum_i H(Y_i)$.
:::

So the typewriter carries at most $n \log 13$ bits in $n$ strokes, for each choice of words. The theorem needs a channel without memory. In @ex:cpty-one-noise each $I(X_i; Y_i)$ is 0, but the word can carry $n - 1$ bits. It also needs a use without feedback, since the joint law enters the proof.

Two channels *side by side* form the product channel. Its inputs are the pairs $(x_1, x_2)$, and it has the probability $W_1(y_1 \mid x_1) W_2(y_2 \mid x_2)$ for the output $(y_1, y_2)$. The product of $n$ channels is defined in the same way, with one factor for each channel.

::: corollary cor:cpty-product (Channels side by side) {lean="none: not in Mathlib"}
The product of $W_1, \ldots, W_n$ has the capacity $C(W_1) + \cdots + C(W_n)$. In particular $C(W^n) = n \, C(W)$.
:::

::: proof
The theorem gives the upper bound for each input law. Take independent inputs, where $X_i$ has a best law for $W_i$. Then the information is $\sum_i I(X_i; Y_i) = \sum_i C(W_i)$.
:::

## A choice between two channels

Now let the sender use only one of two channels each time. The two channels have no common input letter and no common output letter, so the reader sees which one was used. This is the *sum* of the channels. Its matrix has the two matrices on the diagonal and zeros elsewhere.

::: proposition prop:cpty-sum (The sum of two channels) {lean="none: not in Mathlib"}
Let the channels $W_1$ and $W_2$ have the capacities $C_1$ and $C_2$. Their sum has the capacity $C$ with
$$ 2^C = 2^{C_1} + 2^{C_2} . $$ {#eq:cpty-sum}
A best law uses $W_1$ with the probability $\mu = 2^{C_1 - C}$, and inside each channel it is a best law of this channel.
:::

::: proof
Let a law use $W_1$ with the probability $\lambda$, with the law $p_1$ inside $W_1$ and $p_2$ inside $W_2$. If $\lambda$ is 0 or 1, one of the two laws is arbitrary. Let $U$ be 1 or 2, for the channel in use. It is a function of the output $Y$, because the output alphabets are disjoint. So @thm:entr-chain-rule gives $H(Y) = H(U, Y) = H(U) + H(Y \mid U)$, and this is $h(\lambda) + \lambda H(p_1 W_1) + (1 - \lambda) H(p_2 W_2)$. By @eq:mutu-ipw the information of the sum is
$$ I = h(\lambda) + \lambda I(p_1, W_1) + (1 - \lambda) I(p_2, W_2) \le h(\lambda) + \lambda C_1 + (1 - \lambda) C_2 , $$
with equality if $p_1$ and $p_2$ are best laws. Let $S = 2^{C_1} + 2^{C_2}$ and $\mu = 2^{C_1}/S$. Then $0 < \mu < 1$, $C_1 = \log S + \log \mu$ and $C_2 = \log S + \log(1 - \mu)$. So the right side is
$$ \log S + h(\lambda) + \lambda \log \mu + (1 - \lambda) \log (1 - \mu) = \log S - d(\lambda \,\Vert\, \mu) . $$
By @thm:mutu-nonnegative it has its largest value $\log S$ exactly at $\lambda = \mu$.
:::

So $2^C$ counts letters. A channel with the capacity $C$ is worth as much as $2^C$ letters without noise, and a choice adds these numbers.

::: example ex:cpty-silence (A bit or silence)
Take the binary symmetric channel with the noise 0.1, and let the sender also be silent. The reader always notices silence. A silent letter is a channel with one input, so its capacity is 0, and it counts as $2^0 = 1$ letter. The bit counts as $2^{0.531} = 1.445$ letters. So
$$ C = \log (1.445 + 1) = 1.290 . $$
The best sender is silent with the probability $\frac1{2.445} = 0.409$. The possible silence more than doubles the capacity.
:::

@fig:cpty-parallel shows the two ways. If two noisy bits with the noise 0.1 stand side by side, the capacity is 1.062. As a choice they have $\log (2 \cdot 1.445) = 1.531$, because the choice itself is one bit without noise.

::: figure fig:cpty-parallel {fig=p5-cpty-parallel width=1.0 panels=2}
Two ways to use a noisy bit and a second channel. Left: side by side, both are used each time, and the capacities add. Right: a choice, one of them is used each time, and the numbers $2^{C}$ add.
:::

## No error at all

The capacity will turn out to be the limit for errors that are small but not 0. What can we send if the reader must never be wrong?

Two different input letters $x$ and $x'$ can be *confused* if some output $y$ has $W(y \mid x) > 0$ and $W(y \mid x') > 0$. Draw a graph with the input letters as vertices and an edge between letters that can be confused. Two different words $x^n$ and $z^n$ can be confused if they can give the same output word. By @eq:cpty-memoryless this means that in each place $x_i = z_i$, or $x_i$ and $z_i$ can be confused. Let $\alpha_n$ be the largest number of words of length $n$ such that no two can be confused. For $n = 1$ this is the independence number of the graph.

::: proposition prop:cpty-zero-limit (The limit exists) {lean="none: not in Mathlib"}
For each channel $W$ the numbers $\frac1n \log \alpha_n$ converge to their supremum, and this limit lies between 0 and $C(W)$.
:::

::: proof
Let $a_n = \log \alpha_n$ and $a_0 = 0$. One word is always allowed, so $a_n \ge 0$. Take a good set of $\alpha_m$ words of length $m$ and one of $\alpha_n$ words of length $n$, and join each word of the first with each word of the second. Two different joined words differ in one of the two parts, and there they cannot be confused. So $a_{m+n} \ge a_m + a_n$.

*The limit.* Let $s$ be the supremum of the numbers $\frac{a_n}n$. It is at most $\log |\mathcal{X}|$, since $\alpha_n \le |\mathcal{X}|^n$. Let $\varepsilon > 0$, and choose $m$ with $\frac{a_m}m > s - \varepsilon$. For $n \ge m$ write $n = km + r$ with $0 \le r < m$. Then $a_n \ge k a_m + a_r \ge k a_m$, and
$$ s \ge \frac{a_n}n \ge \frac{km}n \cdot \frac{a_m}m \ge \Big( 1 - \frac mn \Big) \frac{a_m}m . $$
The right side is larger than $s - \varepsilon$ for all large $n$. So $\frac{a_n}n \to s$.

*The bound.* Let $X^n$ be uniform on a good set of $\alpha_n$ words. The output word determines the input word. So $I(X^n; Y^n) = H(X^n) = \log \alpha_n$, and by @thm:cpty-n-letters it is at most $n C$.
:::

::: definition def:cpty-zero-error (Zero-error capacity) {lean="none: not in Mathlib"}
The **zero-error capacity** of the channel $W$ is
$$ C_0(W) = \lim_{n \to \infty} \frac1n \log \alpha_n . $$ {#eq:cpty-zero-error}
:::

Only the places of the zeros in the matrix matter. For the binary symmetric channel with $0 < \varepsilon < 1$ all words can be confused, so $\alpha_n = 1$ and $C_0 = 0$, however small $\varepsilon$ is. For the typewriter with 26 keys the 13 safe keys give $C_0 \ge \log 13 = C$, so $C_0 = C$.

::: example ex:cpty-pentagon (Five keys)
Let the typewriter have only 5 keys, $0, 1, 2, 3, 4$. As in @eq:cpty-typewriter, the information is $H(Y) - 1$, and the uniform law gives the largest value $C = \log 5 - 1 = \log \frac52 = 1.322$. The graph is a cycle of length 5, and $\alpha_1 = 2$. So one stroke carries 1 bit without error.

Words of length 2 do better. Take the five words $(i, 2i \bmod 5)$, that is,
$$ (0, 0), \quad (1, 2), \quad (2, 4), \quad (3, 1), \quad (4, 3) . $$
Two of them with the first letters $i \ne j$ can be confused only if $i - j$ and $2(i - j)$ are both $1$ or $-1$ modulo 5. But if $i - j = \pm 1$, then $2(i - j) = \pm 2$. So $\alpha_2 \ge 5$, while single letters give only $2^2 = 4$ words.

More than five words are impossible. Among the words that start with $i$ or $i + 1$, the first letters are equal or can be confused. So the second letters must be different and never confused, and there are at most 2 such words. Add this over the five values of $i$. Each word is counted twice, so $2 \alpha_2 \le 10$. Hence $\alpha_2 = 5$ and
$$ C_0 \ge \tfrac12 \log 5 = 1.161 . $$
:::

@fig:cpty-pentagon shows the five words. Shannon found five such words in 1956 [@shannon1956]. In 1979 László Lovász proved that longer words do not help: $C_0 = \frac12 \log 5$ [@lovasz1979a]. His bound for graphs needs tools that are not in this volume.

::: figure fig:cpty-pentagon {fig=p5-cpty-pentagon width=1.0 panels=2}
Left: the five keys, with an edge between keys that can be confused. Right: the 25 words of length 2. The five marked words are pairwise safe. The shaded square shows the four outputs that are possible for the word (1, 2).
:::

For 7 keys $C_0$ is unknown on 2026-12-27. The bound of Lovász gives $2^{C_0} \le 3.3177$. A preprint of Pjotr Buys, Sven Polak and Jeroen Zuiddam of July 2026 gives $2^{C_0} \ge 3.258805$, with a proof that is checked in Lean [@buys2026]. A preprint of Ravi Tandon of August 2026 raises this to 3.258832 [@tandon2026]. Later claims are slightly larger, up to about 3.25886 in December 2026, and not all of them are checked. So the best law of a channel is a short computation, but its capacity without errors can be out of reach for a cycle of length 7.

::: check chk:cpty-composition
1. A sender has two binary erasure channels with $\alpha = \frac12$. Find the capacity if both are used each time, and if one of them is chosen each time.
2. What is the zero-error capacity of the binary erasure channel with $0 < \alpha < 1$?
3. Let $X_1$ be a fair bit and $X_2 = X_1$, and send both through the binary symmetric channel with the noise 0.1. Is $I(X^2; Y^2)$ equal to $2 \cdot 0.531$?
:::
