---
title: Codes by deletion
---

A binary code of length $n$ is a set $C$ of words in $\{0, 1\}^n$. Its minimum distance is the least [[hamming-distance|Hamming distance]] $d_H(u, v)$ between two distinct words of $C$. A code with minimum distance $d$ corrects $\lfloor (d - 1)/2 \rfloor$ errors: a received word with at most that many errors is nearer to the sent word than to any other word of $C$. We want codes with many words and a large minimum distance. D5 Coding Theory treats codes in full. Here we only show that good codes exist, by the deletion method.

For $0 \le r \le n$, let
$$ V(n, r) = \sum_{i = 0}^{r} \binom{n}{i} $$
be the number of words at distance at most $r$ from a fixed word. It is the volume of the Hamming ball of radius $r$, and it does not depend on the center.

::: theorem thm:altr-codes (Codes by deletion)
Let $1 \le d \le n$. There is a binary code of length $n$ with minimum distance at least $d$ and at least
$$ \frac{2^{n - 1}}{V(n, d - 1)} $$
words.
:::

::: proof
Let $V = V(n, d - 1)$ and $q = 1/V$. Put each word of $\{0, 1\}^n$ into a set $S$ with probability $q$, independently of the other words. Call a pair $\{u, v\}$ of distinct words close if $d_H(u, v) \le d - 1$. Each word is close to $V - 1$ other words, so there are $2^n (V - 1)/2$ close pairs. A close pair lies in $S$ with probability $q^2$. Let $Y$ be the number of close pairs in $S$. By linearity of expectation,
$$ \mathbb{E} \bigl[ \lvert S \rvert - Y \bigr] = 2^n q - \frac{2^n (V - 1)}{2} q^2 \ge \frac{2^n}{V} - \frac{2^n}{2V} = \frac{2^{n - 1}}{V} . $$
Fix an outcome with $\lvert S \rvert - Y$ at least this mean. Remove one word of each close pair in $S$. At most $Y$ words go, and no close pair remains. So the words that remain form a code with minimum distance at least $d$ and at least $2^{n - 1}/V$ words.
:::

::: lean thm:altr-codes
:::

The proof is the proof of @thm:altr-independent in another graph. The words are the vertices, the close pairs are the edges, and every vertex has degree $V - 1$. A greedy choice does better by a factor 2. Take any word, remove all words close to it, and repeat. Each step removes at most $V$ words, so it makes at least $2^n / V$ steps. This is the Gilbert-Varshamov bound [@gilbert1952].

An upper bound comes from balls. Let $t = \lfloor (d - 1)/2 \rfloor$. The balls of radius $t$ around the words of a code with minimum distance $d$ are disjoint, by the triangle inequality for $d_H$. So the code has at most $2^n / V(n, t)$ words. This is the Hamming bound.

::: example ex:altr-codes-small (Length 7)
Let $n = 7$ and $d = 3$, so codes that correct one error. Here $V(7, 2) = 1 + 7 + 21 = 29$. @thm:altr-codes gives a code with at least $64/29 \approx 2.2$ words, so 3 words, and the greedy bound gives $128/29 \approx 4.4$, so 5 words. The Hamming bound is $2^7 / V(7, 1) = 128/8 = 16$, and the Hamming code of length 7 meets it. For short codes the random bounds are poor.
:::

For long codes the picture changes. @fig:altr-codes shows the bounds for $n = 20$ on a logarithmic scale. For codes whose minimum distance is a fixed part $d = \lambda n$ of the length, with $\lambda < 1/2$, both $\log_2$ of the deletion bound and $\log_2$ of the Hamming bound grow linearly in $n$. So the random codes have a positive rate, the ratio of $\log_2 \lvert C \rvert$ to $n$. No explicit construction of binary codes is known that reaches this rate for every $\lambda$.

::: figure fig:altr-codes {fig=d4-altr-codes width=1}
The bounds for binary codes of length $n = 20$, as $\log_2$ of the number of words, against the minimum distance $d$. The lower curve is the deletion bound $2^{19} / V(20, d - 1)$ of @thm:altr-codes, and the upper curve is the Hamming bound $2^{20} / V(20, \lfloor (d - 1)/2 \rfloor)$. The best codes lie between them.
:::

::: check chk:altr-codes
1. Compute $V(10, 2)$ and the bound of @thm:altr-codes for $n = 10$ and $d = 3$.
2. Why is a close pair of words like an edge in the proof of @thm:altr-independent?
3. What does the proof give for $d = 1$, and what is the best code in this case?
:::
