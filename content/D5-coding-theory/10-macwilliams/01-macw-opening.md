---
title: Errors that go unseen
---

A code that only detects errors makes one kind of mistake: the channel turns the sent codeword into another codeword. Then all checks hold, and the error is undetected. By @thm:chan-correct-detect this needs at least $d$ wrong letters. Its probability depends on the number of codewords at each distance.

::: definition def:macw-weight-distribution (Weight distribution)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_q$, and let $A_i$ be the number of codewords of Hamming weight $i$. The list $(A_0, A_1, \dots, A_n)$ is the **weight distribution** of $C$.
:::

::: lean def:macw-weight-distribution
:::

So $A_0 = 1$ and $\sum_i A_i = |C|$. If $C \ne \{0\}$ has minimum distance $d$, then $A_i = 0$ for $0 < i < d$, and $A_d > 0$.

::: definition def:macw-weight-enumerator (Weight enumerator)
The **weight enumerator** of $C$ is the polynomial
$$ W_C(x, y) = \sum_{c \in C} x^{n - \operatorname{wt}(c)} y^{\operatorname{wt}(c)} = \sum_{i=0}^{n} A_i \, x^{n-i} y^i . $$ {#eq:macw-enumerator}
:::

::: lean def:macw-weight-enumerator
:::

Each zero letter contributes a factor $x$, and each nonzero letter a factor $y$. The code $\{0\}$ has the weight enumerator $x^n$. The whole space $\mathbb{F}_q^n$ has $(x + (q - 1)y)^n$, since each letter is 0 or one of $q - 1$ others. The binary repetition code has $x^n + y^n$, and the $[7, 4]$ Hamming code has $x^7 + 7x^4y^3 + 7x^3y^4 + y^7$.

::: proposition prop:macw-undetected (The probability of an undetected error)
Let $C$ be a binary linear code of length $n$. A codeword is sent over a binary symmetric channel with crossover probability $p$. The probability that a different codeword arrives is the same for every sent codeword, namely
$$ P_{\mathrm{ud}}(C, p) = \sum_{i=1}^{n} A_i \, p^i (1 - p)^{n-i} = W_C(1 - p, p) - (1 - p)^n . $$ {#eq:macw-undetected}
:::

::: proof
Let $c \in C$ be sent, and let $c + z$ arrive (@def:chan-bsc). Since $C$ is linear, $c + z \in C$ exactly when $z \in C$. So the error is undetected exactly when $z$ is a nonzero codeword. A fixed word $z$ of weight $i$ occurs with probability $p^i (1 - p)^{n-i}$, and there are $A_i$ codewords of weight $i$.
:::

::: lean prop:macw-undetected
:::

::: example ex:macw-hamming-undetected (The Hamming code of length 7)
Here $P_{\mathrm{ud}} = 7p^3(1 - p)^4 + 7p^4(1 - p)^3 + p^7$. For $p = 0.01$ a block arrives wrong with probability $1 - 0.99^7 \approx 0.0679$. It is wrong and passes all checks with probability about $6.8 \cdot 10^{-6}$, a ten thousandth of this. For $p = 1/2$ all 128 words arrive with the same probability, and 15 of them are wrong codewords. This gives $15/128$.
:::

In the same way $P_{\mathrm{ud}}(C, 1/2) = (|C| - 1)/2^n$ for every binary linear code. This is not always the worst case for $p \le 1/2$. The code $\{00\dots0, 10\dots0\}$ has $P_{\mathrm{ud}} = p(1 - p)^{n-1}$, with its maximum at $p = 1/n$.

For a code with few words, a program visits them. One word from each line through 0 is enough, because the $q - 1$ nonzero multiples of a word have the same weight.

::: algorithm alg:macw-distribution (The weight distribution by enumeration)
1. input: a generator matrix with rows $g_1, \dots, g_k$ over $\mathbb{F}_q$
2. set $N_0 = \dots = N_n = 0$
3. for $r = 1, \dots, k$: visit each word $g_r + m_{r+1} g_{r+1} + \dots + m_k g_k$ with $m_j \in \mathbb{F}_q$, and add 1 to $N_w$ for its weight $w$
4. output: $A_0 = 1$ and $A_w = (q - 1) N_w$ for $w \ge 1$
:::

This takes $(q^k - 1)/(q - 1)$ visits, so it is practical for binary codes up to about $k = 24$. The Hamming code $[127, 120, 3]$ has $2^{120}$ codewords, but its dual, the simplex code, has only 128. The next two sections show that they are enough.

::: check chk:macw-opening
1. Find the weight enumerator of the binary code of all words of even weight of length 3.
2. Which linear codes have $P_{\mathrm{ud}}(C, p) = 0$ for all $p$?
3. Why does a code with minimum distance $d$ have $P_{\mathrm{ud}}(C, p) \le (|C| - 1) p^d$ for $0 \le p \le 1$?
:::
