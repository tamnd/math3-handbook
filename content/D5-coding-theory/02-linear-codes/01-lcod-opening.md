---
title: A code that fits in a matrix
---

Take a code of length 400 for blocks of 200 bits. A table of its $2^{200} \approx 1.6 \cdot 10^{60}$ codewords is out of the question, and so is the search of @alg:chan-nearest. We need codes with a short description that helps the decoder.

The Hamming code of A1 shows the way. It is the null space of a matrix over $\mathbb{F}_2$, so sums of codewords are codewords. D2, Section 4.6, promised a volume about codes of this kind.

## Codes that are subspaces

In this volume $q$ is a power of a prime, and $\mathbb{F}_q$ is the [[finite-field|field]] with $q$ elements (@thm:ffld-existence). Chapter 5 shows how to compute in it when $q$ is not prime. Until then the examples use $q = 2$ and $q = 3$, with residues. The words of length $n$ are the row vectors of $\mathbb{F}_q^n$.

::: definition def:lcod-linear-code (Linear code)
A **linear code** of length $n$ over $\mathbb{F}_q$ is a subspace $C$ of $\mathbb{F}_q^n$. If $C$ has [[dimension]] $k$, we call it an $[n, k]_q$ code. If $C \ne \{0\}$ has the minimum distance $d$, it is an $[n, k, d]_q$ code. For $q = 2$ we omit the index and write $[n, k]$ and $[n, k, d]$.
:::

::: lean def:lcod-linear-code
:::

So $C$ contains the zero word, the sum of two codewords, and each multiple of a codeword. For $q = 2$ the only multiples are $0$ and $c$, so a nonempty set of binary words is a linear code exactly when it is closed under sums.

An $[n, k]_q$ code has $q^k$ codewords. Take a [[basis]] $g_1, \dots, g_k$ of $C$. Each codeword is $m_1 g_1 + \dots + m_k g_k$ for exactly one choice of the $k$ coefficients in $\mathbb{F}_q$ (@prop:unique-combination), and there are $q^k$ choices. So the rate of the code is $(\log_q q^k)/n = k/n$. In the notation of Chapter 1, an $[n, k, d]_q$ code is an $(n, q^k, d)_q$ code.

::: example ex:lcod-first (Four linear codes)
1. The repetition code $\{00 \dots 0, 11 \dots 1\}$ of length $n$ is an $[n, 1, n]$ code.
2. The even weight code holds the binary words of length $n \ge 2$ with an even number of 1s, that is, with $x_1 + \dots + x_n = 0$ in $\mathbb{F}_2$. This is one linear equation, so the code is a subspace of dimension $n - 1$. It has no word of weight 1, and $110 \dots 0$ has weight 2. So it is an $[n, n - 1, 2]$ code. For $n = 3$ it is the code of @ex:parity-code.
3. The Hamming code of A1 is the null space of a $3 \times 7$ matrix, a subspace with 16 words. So it is a [7,4] code, and by Chapter 1 its minimum distance is 3.
4. The words $(a, b, a + b, a + 2b)$ with $a, b \in \mathbb{F}_3$ form a $[4, 2]_3$ code with 9 codewords, the tetracode. We compute its minimum distance below.
:::

The set $\{000, 110, 101\}$ is not linear, because $110 + 101 = 011$ is missing.

## The minimum distance is a weight

To find the minimum distance of a code with $M$ words we must compare $M(M - 1)/2$ pairs. For a linear code one pass over the codewords is enough.

::: theorem thm:lcod-min-weight (Minimum distance and minimum weight)
Let $C \ne \{0\}$ be a linear code. Then
$$ d(C) = \min \{ \operatorname{wt}(c) : c \in C, \ c \ne 0 \} . $$ {#eq:lcod-min-weight}
:::

::: proof
Let $w$ be the minimum on the right. Let $c \ne c'$ be codewords. The difference $c - c'$ is a nonzero codeword, since $C$ is a subspace. By @prop:chan-weight-distance, $d(c, c') = \operatorname{wt}(c - c') \ge w$. So $d(C) \ge w$. On the other hand, let $c$ be a nonzero codeword of weight $w$. The zero word is a codeword too, and $d(c, 0) = \operatorname{wt}(c) = w$. So $d(C) \le w$.
:::

::: lean thm:lcod-min-weight
:::

::: example ex:lcod-weights (Weights of the Hamming code and the tetracode)
The Hamming code of A1 has one word of weight 0, seven of weight 3, seven of weight 4 and one of weight 7. So $d = 3$, after 15 weights in place of 120 distances.

In the tetracode the word $(a, b, a + b, a + 2b)$ is $(0, b, b, 2b)$ for $a = 0$ and $(a, 0, a, a)$ for $b = 0$. If $a$ and $b$ are both nonzero, then $b = a$ or $b = 2a$, and exactly one of $a + 2b$ and $a + b$ is zero. All 8 nonzero words have weight 3, and the tetracode is a $[4, 2, 3]_3$ code.
:::

::: check chk:lcod-opening
1. Is the set $\{0000, 1100, 0011, 1111\}$ a linear code? If so, find its parameters $[n, k, d]$.
2. How many codewords does a $[10, 4]_3$ code have, and what is its rate?
3. A linear code contains words of weight 5 and 7, and none of weight 1, 2 or 3. Which values can $d$ have?
:::
