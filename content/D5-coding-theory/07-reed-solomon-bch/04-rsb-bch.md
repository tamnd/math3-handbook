---
title: BCH codes
---

The proof in Section 7.3 used a run of consecutive zeros. A run of zeros gives a distance for every cyclic code, over every field.

## A bound from consecutive zeros

::: theorem thm:rsb-bch-bound (BCH bound)
Let $\gcd(n, q) = 1$, and let $\alpha$ be an element of order $n$ in an extension of $\mathbb{F}_q$. Let $C \ne \{0\}$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the defining set $T$ with respect to $\alpha$. If $T$ contains the $\delta - 1$ consecutive exponents
$$ b, \ b + 1, \ \dots, \ b + \delta - 2 \pmod n $$
for some $b \in \mathbb{Z}$ and some $\delta$ with $2 \le \delta \le n$, then the minimum distance of $C$ is at least $\delta$.
:::

::: lean thm:rsb-bch-bound
:::

This is the **BCH bound**. The run may pass from $n - 1$ to 0.

::: proof
Suppose that a codeword $c \ne 0$ has weight $w \le \delta - 1$, with its nonzero letters at the positions $i_1, \dots, i_w$. Put $X_r = \alpha^{i_r}$. These elements are distinct and nonzero. By @thm:cycc-zeros, $c(\alpha^{b+s}) = 0$ for $0 \le s \le \delta - 2$. Use the first $w$ of these equations:
$$ \sum_{r=1}^{w} c_{i_r} X_r^b \, X_r^s = 0 \qquad (s = 0, 1, \dots, w - 1) . $$ {#eq:rsb-bch-system}
This is a linear system for the numbers $c_{i_r} X_r^b$, and its matrix is a Vandermonde matrix. By @prop:rsb-vandermonde it is invertible. So $c_{i_r} X_r^b = 0$ and $c_{i_r} = 0$ for all $r$, a contradiction.
:::

::: example ex:rsb-golay-bound (The Golay code)
The cyclic Golay code of @prop:cycc-golay-cyclic has the defining set $T = \{1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18\}$ modulo 23. The run $1, 2, 3, 4$ gives $d \ge 5$, as Chapter 6 promised. The true value is 7, and the square root bound (@thm:cycc-square-root) proves $d \ge 7$. So the longest run does not always give the distance.
:::

## Codes with a designed distance

Now start from the run. The smallest defining set that contains it gives the largest code.

::: definition def:rsb-bch (BCH code)
Let $\gcd(n, q) = 1$, let $\alpha$ have order $n$ in an extension of $\mathbb{F}_q$, and let $2 \le \delta \le n$ and $b \in \mathbb{Z}$. The **BCH code** of length $n$ over $\mathbb{F}_q$ with the **designed distance** $\delta$ and the start $b$ is the cyclic code with the defining set
$$ T = K_b \cup K_{b+1} \cup \dots \cup K_{b + \delta - 2} . $$ {#eq:rsb-bch-set}
Here $K_s$ is the cyclotomic coset of $q$ modulo $n$ that contains $s$.
:::

::: lean def:rsb-bch
:::

If we do not name a start, then $b = 1$. In that case $0 \notin T$, since a coset contains 0 only if it is $\{0\}$. So the code contains the word $11 \cdots 1$ and is not $\{0\}$. The designed distance belongs to the construction and not to the code. Two values of $\delta$ can give the same code, and the minimum distance can be larger than $\delta$. The bound says $d \ge \delta$.

For $q - 1 = n$ the cosets have one element, and the BCH code with designed distance $\delta$ is $\operatorname{RS}_q[n, n - \delta + 1]$ by @thm:rsb-cyclic-rs, for $q \ge 3$.

::: proposition prop:rsb-bch-dimension (The dimension of a BCH code) {lean="none: rests on thm:cycc-zeros"}
Let $m$ be the order of $q$ modulo $n$. A BCH code with designed distance $\delta$ has dimension at least $n - m(\delta - 1)$. For $q = 2$, $b = 1$ and $\delta = 2t + 1 \le n$, the dimension is at least $n - mt$.
:::

::: proof
The dimension is $n - |T|$ by @thm:cycc-zeros, and each coset has at most $m$ elements (@prop:ffc-coset-degree). This gives the first claim. For $q = 2$ we have $K_{2i} = K_i$. So the even exponents add nothing, and $T = K_1 \cup K_3 \cup \dots \cup K_{2t-1}$ is a union of $t$ cosets.
:::

If the bound is negative or 0, it says nothing.

::: algorithm alg:rsb-bch (The generator polynomial of a BCH code)
1. input: $q$, an element $\alpha$ of order $n$, the start $b$ and the designed distance $\delta$
2. $T \leftarrow \varnothing$ and $g \leftarrow 1$
3. for $i = b, b + 1, \dots, b + \delta - 2$, if $i \bmod n \notin T$:
4. $g \leftarrow g \, M_i$, with $M_i$ the minimal polynomial of $\alpha^i$ over $\mathbb{F}_q$
5. $T \leftarrow T \cup K_i$
6. output: $T$ and $g$
:::

In the program the field contains $\alpha$, and `MinPoly` is the function of Chapter 5.

```go file=examples/D5/rs/rs.go region=bch
g = gf.Poly{1}
for i := b; i <= b+delta-2; i++ {
    s := i % n
    if slices.Contains(zeros, s) {
        continue // a conjugate of an earlier zero
    }
    g = f.PolyMul(g, f.MinPoly(f.Pow(alpha, s), q))
    for j := s; !slices.Contains(zeros, j); j = j * q % n {
        zeros = append(zeros, j)
    }
}
```

## Lengths 15 and 31

Take $q = 2$ and $n = 15$, with $\alpha \in \mathbb{F}_{16}$ from @ex:ffld-f16. The cosets are $K_1 = \{1, 2, 4, 8\}$, $K_3 = \{3, 6, 9, 12\}$, $K_5 = \{5, 10\}$ and $K_7 = \{7, 11, 13, 14\}$, with $K_0 = \{0\}$. @fig:rsb-bch shows three unions of them.

::: figure fig:rsb-bch {fig=d5-rsb-bch width=1}
The defining sets of the binary BCH codes of length 15 for $\delta = 3$, $5$ and $7$. Filled points are the exponents in $T$. The arc marks the run $1, \dots, \delta - 1$ that the construction asks for.
:::

::: example ex:rsb-fifteen (Three codes of length 15)
For $\delta = 3$ we need the exponents 1 and 2. They lie in $K_1$, so the dimension is $15 - 4 = 11$, and the next proposition shows that this is a Hamming code. For $\delta = 5$ we need the exponents 1 to 4. They lie in $K_1 \cup K_3$, so the dimension is $15 - 8 = 7$. The program finds
$$ g = 1 + x^4 + x^6 + x^7 + x^8 . $$
The bound gives $d \ge 5$, and $g$ is a codeword of weight 5. So this is a $[15, 7, 5]$ code. For $\delta = 7$ we add $K_5$. The dimension is 5, and $g = 1 + x + x^2 + x^4 + x^5 + x^8 + x^{10}$ has weight 7. So this is a $[15, 5, 7]$ code. For length 15 and $d = 5$ the Hamming bound allows at most 270 words, and the first code has 128.
:::

::: proposition prop:rsb-hamming-bch (Hamming codes are BCH codes) {lean="none: rests on prop:cycc-hamming-cyclic"}
Let $m \ge 2$ and $n = 2^m - 1$, and let $\alpha$ generate $\mathbb{F}_{2^m}^\times$. The binary BCH code of length $n$ with designed distance 3 is equivalent to $\operatorname{Ham}(m, 2)$.
:::

::: proof
The defining set is $K_1 \cup K_2 = K_1$. This is the code of @prop:cycc-hamming-cyclic.
:::

The next table lists the binary BCH codes of length 31 for odd $\delta = 2t + 1$. An even $\delta$ gives the same code as $\delta + 1$, since the new exponent $\delta$ lies in $K_{\delta/2}$. The program found the true minimum distance $d$ by going through all codewords, at most $2^{26}$ of them.

| $\delta$ | $k$ | $n - mt$ | $d$ |
| --- | --- | --- | --- |
| 3 | 26 | 26 | 3 |
| 5 | 21 | 21 | 5 |
| 7 | 16 | 16 | 7 |
| 9 | 11 | 11 | 11 |
| 11 | 11 | 6 | 11 |
| 13 | 6 | 1 | 15 |
| 15 | 6 | $-4$ | 15 |
| 17 to 31 | 1 | negative | 31 |

For $\delta = 9$ the exponents are 1 to 8. The coset $K_5 = \{5, 10, 20, 9, 18\}$ also contains 9 and 10, so the run has the length 10. The code is the same as for $\delta = 11$. For $\delta = 5$ we get the $[31, 21, 5]$ code, which corrects two errors with 10 check bits.

::: check chk:rsb-bch
1. A binary cyclic code of length 15 has the defining set $\{0\} \cup K_1$. Which distance does the BCH bound give?
2. Find the dimension of the binary BCH code of length 63 with $\delta = 5$. The coset $K_3$ modulo 63 has 6 elements.
3. Why does @thm:rsb-bch-bound need $C \ne \{0\}$? For which cyclic code does $T$ contain a run of $n$ exponents?
:::
