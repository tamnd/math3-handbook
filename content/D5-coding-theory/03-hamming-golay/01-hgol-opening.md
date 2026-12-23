---
title: Balls that fill the space
---

A code that corrects $t$ errors has disjoint balls of radius $t$ around its codewords (@thm:chan-correct-detect). Usually many words lie in no ball. Can the balls fill the whole space?

::: definition def:hgol-perfect (Perfect code)
Let $A$ be an alphabet with $q$ letters and let $0 \le t \le n$. A block code $C \subseteq A^n$ is a **perfect code** with radius $t$ when every word of $A^n$ lies in the ball $B(c, t)$ of exactly one codeword $c$.
:::

::: lean def:hgol-perfect
:::

The $[7, 4, 3]$ code of A1 has this property with $t = 1$. Its 16 balls do not meet, since $d = 3$. Each ball has $1 + 7 = 8$ words, and $16 \cdot 8 = 128 = 2^7$, so no word is left over (@fig:hgol-tiling).

::: figure fig:hgol-tiling {fig=d5-hgol-tiling width=1}
The 128 words of $\mathbb{F}_2^7$ as 16 stars of 8 points. The center of each star is a codeword of the $[7, 4]$ code, printed below it, and the 7 points around it are the words at distance 1.
:::

The same count works in general. Let $C$ have $M \ge 2$ codewords and minimum distance $d$.

If $d \ge 2t + 1$, then the balls of radius $t$ are disjoint, and they hold $M \, V_q(n, t)$ words. So $C$ is perfect with radius $t$ exactly when
$$ M \, V_q(n, t) = q^n . $$ {#eq:hgol-perfect-count}

Conversely, if $C$ is perfect with radius $t$, then $d = 2t + 1$. First, let $c \ne c'$ be codewords with $d(c, c') \le 2t$. Change $c$ into $c'$ one letter at a time. After $\min(t, d(c, c'))$ changes we have a word at distance at most $t$ from both, and it lies in two balls. This is a contradiction, so $d \ge 2t + 1$. In particular $t < n$, so some word $y$ has distance $t + 1$ from $c$. It lies in the ball of another codeword $c'$, and $d(c, c') \le (t + 1) + t$. So $d \le 2t + 1$.

So the minimum distance of a perfect code with at least two words is odd.

## The trivial perfect codes

Three kinds of perfect codes need no work.

1. The whole space $A^n$, with $t = 0$.
2. A code with one word, with $t = n$.
3. The binary repetition code of odd length $n = 2t + 1$. A word of odd length has more 0s than 1s or more 1s than 0s. So exactly one of $00 \dots 0$ and $11 \dots 1$ is within distance $t$.

They are called the trivial perfect codes. A repetition code of length $n \ge 3$ over an alphabet with $q \ge 3$ letters is not perfect. For even $n$ its distance $d = n$ is even. For $n = 3$ the word $012$ has distance at least 2 from every word $aaa$, and @chk:hgol-opening treats the other odd lengths.

## What a perfect decoder does

A perfect code decodes every received word $y$ to the codeword whose ball contains $y$. It never reports a failure. If at most $t$ errors happen, the result is right. If more than $t$ errors happen, then $y$ is outside the ball of the word that was sent, so the result is always wrong.

For the binary symmetric channel this gives an exact formula in place of a bound. The probability of a wrong result is
$$ 1 - \sum_{i=0}^{t} \binom{n}{i} p^i (1 - p)^{n - i} . $$ {#eq:hgol-fail}
At $p = 0.01$ the $[7, 4]$ code fails with probability $0.0020$. Four bits sent without a code arrive with an error with probability $1 - 0.99^4 = 0.039$.

::: pitfall pit:hgol-perfect-best (Perfect is about counting)
The word "perfect" says that the balls fill the space. It does not say that the code is the best one for a channel. The Hamming code of length 127 is perfect, and at $p = 0.01$ it fails with probability $0.36$. Most good codes in this volume are not perfect.
:::

By @eq:hgol-perfect-count the number $V_q(n, t)$ must divide $q^n$. For $q = 2$ and $t = 1$ this says that $n + 1$ is a power of 2. The next section shows that every such $n \ge 3$ has a code.

::: check chk:hgol-opening
1. Can a binary perfect code with $t = 1$ have length 6? Can one have length 31, and how many words would it have?
2. A perfect code has 2 words and length 9 over a binary alphabet. Find $t$ and $d$.
3. Let $n = 2t + 1 \ge 3$ and $q \ge 3$. Find a word of $\{0, \dots, q - 1\}^n$ that is at distance more than $t$ from every word $aa \dots a$.
:::
