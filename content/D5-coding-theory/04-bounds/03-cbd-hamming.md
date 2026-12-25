---
title: The Hamming bound
---

A code that corrects $t$ errors has disjoint balls of radius $t$ around its codewords. The space has only $q^n$ words, and this limits the number of balls. We used the idea for one code in @ex:chan-no-six. Recall that $V_q(n, t) = \sum_{i=0}^{t} \binom{n}{i} (q - 1)^i$ is the number of words in a ball of radius $t$ (@thm:chan-ball-volume).

::: theorem thm:cbd-hamming (Hamming bound)
Let $1 \le d \le n$ and $t = \lfloor (d - 1)/2 \rfloor$. Then
$$ A_q(n, d) \, V_q(n, t) \le q^n . $$ {#eq:cbd-hamming}
This is the **Hamming bound**, or sphere packing bound.
:::

::: proof
Let $C$ be a code with $M = A_q(n, d)$ words and all distances at least $d$. Suppose that a word $y$ lies in the balls of radius $t$ around two different codewords $c$ and $c'$. Then $d(c, c') \le d(c, y) + d(y, c') \le 2t \le d - 1$ by the triangle inequality, which is impossible. So the $M$ balls are disjoint, as in @fig:cbd-hamming. Each has $V_q(n, t)$ words, and together they have at most $q^n$ words.
:::

::: lean thm:cbd-hamming
:::

::: figure fig:cbd-hamming {fig=d5-cbd-hamming width=0.7}
The 64 binary words of length 6, with the first three bits as the row and the last three bits as the column. The 8 codewords have thick frames, and each ball of radius 1 has 7 cells with the same number. The balls cover 56 words.
:::

In @fig:cbd-hamming we have $n = 6$ and $d = 3$, so $t = 1$ and $64/7 \approx 9.1$. The Hamming bound allows 9 codewords, but no such code exists: $A_2(6, 3) = 8$. The 8 words outside the balls contain no ball of radius 1.

::: example ex:cbd-hamming-ten (Length 10, distance 5)
Here $t = 2$ and $V_2(10, 2) = 1 + 10 + 45 = 56$. So $A_2(10, 5) \le 1024/56 \approx 18.3$, and $A_2(10, 5) \le 18$ since the size is an integer. The Singleton bound gives only 64. The next section gives a better bound for this case than both.
:::

A code with equality in @eq:cbd-hamming is called perfect. Its balls of radius $t$ fill the whole space.

::: example ex:cbd-perfect (Codes with equality, from Chapter 3)
The binary Hamming code of length $n = 2^r - 1$ has $2^{n - r}$ words and $d = 3$. Its balls have $1 + n = 2^r$ words, and $2^{n - r} \cdot 2^r = 2^n$. The binary Golay code has length 23, $2^{12}$ words and $d = 7$. Its balls of radius 3 have $1 + 23 + 253 + 1771 = 2048 = 2^{11}$ words, and $2^{12} \cdot 2^{11} = 2^{23}$. So $A_2(2^r - 1, 3) = 2^{n - r}$ and $A_2(23, 7) = 4096$.
:::

For even $d$ the bound wastes some information. The radius $t$ is the same for $d = 5$ and $d = 6$. For binary codes we can use @lem:cbd-change-length first. For $n = 8$ and $d = 4$ the bound gives $256/9$, so at most 28 words. But $A_2(8, 4) = A_2(7, 3) \le 128/8 = 16$, which is the true value.

::: check chk:cbd-hamming
1. Compute the Hamming bound for $A_2(9, 3)$ and compare it with @fig:cbd-opening.
2. For which $d$ is the Hamming bound the trivial statement $A_q(n, d) \le q^n$?
3. Show that the tetracode, with $q = 3$, $n = 4$ and $d = 3$, meets the Hamming bound.
:::
