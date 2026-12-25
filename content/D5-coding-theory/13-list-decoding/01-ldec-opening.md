---
title: More errors than half the distance
---

The code $\operatorname{RS}_{32}[32, 4]$ has minimum distance 29, so its unique decoding radius is 14. With 15 errors a word can be nearer to a wrong codeword than to the sent one. But how often does a wrong codeword come near? Choose a word $y$ of length 32 over $\mathbb{F}_{32}$ at random. The mean number of codewords within distance 20 of $y$ is
$$ \frac{32^4}{32^{32}} \sum_{j=12}^{32} \binom{32}{j} 31^{32-j} \approx 1.1 \cdot 10^{-4} , $$
where $j$ counts the letters that agree. So a list of all codewords within distance 20 usually has one element. If it has more, the receiver needs other information, for example a checksum in the message.

::: definition def:ldec-radius (Decoding radius)
Let $C \subseteq A^n$ be a code. Let a decoder map each word $y \in A^n$ to a finite set of codewords, where the empty set is a failure. Its **decoding radius** is the largest $e \le n$ with this property: for all $c \in C$ and all $y$ with $d(y, c) \le e$, the answer for $y$ contains $c$.
:::

::: lean def:ldec-radius
:::

Bounded distance decoding with radius $t < n$ has decoding radius $t$. A decoder whose answers have at most one element cannot exceed the unique decoding radius.

::: definition def:ldec-list-decodable (List decoding)
**List decoding** of a code $C$ with radius $e$ maps a word $y$ to the list of all codewords in the ball $B(y, e)$. Let $0 \le \rho \le 1$, and let $L \ge 1$ be an integer. A code $C \subseteq A^n$ is a $(\rho, L)$-**list decodable code** if
$$ |C \cap B(y, \lfloor \rho n \rfloor)| \le L \qquad \text{for every } y \in A^n . $$ {#eq:ldec-list-decodable}
:::

::: lean def:ldec-list-decodable
:::

For $L = 1$ this is unique decoding of $\lfloor \rho n \rfloor$ errors. Every code is $(1, |C|)$-list decodable, so the definition is useful only when $L$ is small.

How large can $\rho$ be when $L$ is small? Sections 13.2 and 13.3 answer this. How do we compute the list? Sections 13.4 to 13.7 answer this for Reed-Solomon codes, with a parameter $r \ge 1$, the multiplicity. The table gives the numbers for $\operatorname{RS}_{32}[32, 4]$, computed with @alg:ldec-parameters.

| Multiplicity $r$ | Letters that must agree | Radius | Equations |
| --- | --- | --- | --- |
| 1 | 13 | 19 | 32 |
| 2 | 12 | 20 | 96 |
| 3 | 11 | 21 | 192 |
| 4 to 16 | 11 | 21 | 320 to 4352 |
| 17 | 10 | 22 | 4896 |

The number $n - \sqrt{n(k - 1)} = 32 - \sqrt{96} \approx 22.2$ is the limit of the method (@fig:ldec-opening).

::: check chk:ldec-opening
1. What is the decoding radius of the decoder that always returns the empty set? Can @def:ldec-radius be applied to it?
2. Let $C$ have minimum distance $d \ge 2$. For which $e$ does list decoding with radius $e$ always return at most one codeword?
3. The receiver gets a list of three codewords. Name two ways to choose one of them.
:::
