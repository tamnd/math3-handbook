---
title: Concatenated codes
---

There is another way from a large alphabet to a small one. We write each large letter in small letters, and we protect these with a second code.

## Two codes in a row

::: definition def:rsb-concatenated (Concatenated code)
Let $C_{\mathrm{out}}$ be an $[N, K, D]$ code over $\mathbb{F}_{q^m}$, the **outer code**. Let $C_{\mathrm{in}}$ be an $[n, m, d]$ code over $\mathbb{F}_q$, the **inner code**, and let $\varphi \colon \mathbb{F}_{q^m} \to C_{\mathrm{in}}$ be an $\mathbb{F}_q$-linear bijection. The **concatenated code** is
$$ \{ (\varphi(c_1), \varphi(c_2), \dots, \varphi(c_N)) : c \in C_{\mathrm{out}} \} \subseteq \mathbb{F}_q^{Nn} . $$
:::

::: lean def:rsb-concatenated
:::

The dimension of the inner code is exactly $m$, so each letter of the outer code is one inner message (@fig:rsb-concat). A basis of $\mathbb{F}_{q^m}$ and a generator matrix of $C_{\mathrm{in}}$ give such a map $\varphi$.

::: figure fig:rsb-concat {fig=d5-rsb-concat width=1}
A codeword of $\operatorname{RS}_8[7, 3]$ with the points $\alpha^0, \dots, \alpha^6$, and below each letter its codeword in the $[7, 3, 4]$ simplex code. The nonzero columns have weight 4 each. The outer word has five nonzero letters, so the whole word has weight 20.
:::

::: theorem thm:rsb-concatenated (Parameters of a concatenated code)
The concatenated code of an $[N, K, D]$ code over $\mathbb{F}_{q^m}$ and an $[n, m, d]$ code over $\mathbb{F}_q$ is an $[Nn, Km]$ code over $\mathbb{F}_q$. Its minimum distance is at least $dD$.
:::

::: proof
The map $c \mapsto (\varphi(c_1), \dots, \varphi(c_N))$ is $\mathbb{F}_q$-linear and one to one. The outer code has $q^{mK}$ words, so the image has the dimension $Km$. Let $c \ne 0$. Then at least $D$ of the letters $c_i$ are nonzero. For each of them $\varphi(c_i)$ is a nonzero word of the inner code, with weight at least $d$. So the weight of the whole word is at least $dD$.
:::

::: lean thm:rsb-concatenated
:::

The minimum distance can be larger than $dD$. For $\operatorname{RS}_8[7, 3, 5]$ and the trivial inner code $[3, 3, 1]$ over $\mathbb{F}_2$, the bound is 5, and `TestConcat` finds that the $[21, 9]$ code has $d = 6$.

::: algorithm alg:rsb-concat (Encoding with a concatenated code)
1. input: the message $m_0, \dots, m_{K-1} \in \mathbb{F}_{q^m}$, the points of the outer code, and an $m \times n$ generator matrix $A$ of the inner code
2. $c \leftarrow$ the outer codeword, by @alg:rsb-encode
3. for $i = 1, \dots, N$: write $c_i = \sum_s z_s \beta_s$ in the basis $\beta_1, \dots, \beta_m$, and output the row $z A$
:::

::: lean alg:rsb-concat
:::

In the program $q$ is a prime $p$, and the basis is $1, x, \dots, x^{m-1}$. Then a field element is a number whose digits in base $p$ are the coordinates.

```go file=examples/D5/rs/rs.go region=concat
for _, s := range Encode(f, a, Ones(len(a)), message) {
    block := make([]int, len(inner[0]))
    for _, row := range inner {
        for i, x := range row {
            block[i] = (block[i] + s%p*x) % p
        }
        s /= p
    }
    word = append(word, block...)
}
```

## Short codes inside long ones

G. D. Forney introduced concatenation with this problem in mind: find codes with a rate near capacity whose decoder is not too slow [@forney1966]. Take an inner code of length about $\log N$. It is so short that a search for a good code, and nearest codeword decoding by a table, take a time polynomial in $N$. The outer code is a Reed-Solomon code. It corrects the few letters that the inner decoder gets wrong, and Chapter 8 decodes it fast.

The same plan gives long codes with a good distance.

::: proposition prop:rsb-zyablov (Zyablov bound) {lean="none: rests on thm:cbd-varshamov"}
Let $q$ be a prime power, $\theta = 1 - 1/q$ and $0 < \delta < \theta$. Let $h_q^{-1}$ be the inverse of $h_q$ on $[0, \theta]$. For every $r$ with $0 < r < 1 - h_q(\delta)$ and every $\varepsilon > 0$ there are concatenated codes over $\mathbb{F}_q$, of arbitrarily large length, with relative distance at least $\delta - \varepsilon$ and rate at least
$$ r \Bigl( 1 - \frac{\delta}{h_q^{-1}(1 - r)} \Bigr) - \varepsilon . $$ {#eq:rsb-zyablov}
:::

We give only the idea. The entropy function and its inverse are those of @def:chan-entropy and @prop:chan-entropy-increasing. By @thm:cbd-asymptotic there are inner codes of rate near $r$ and relative distance near $h_q^{-1}(1 - r)$. An outer Reed-Solomon code of rate $R$ has relative distance above $1 - R$. Choose $R$ so that the product $(1 - R) \, h_q^{-1}(1 - r)$ is $\delta$. The best choice of $r$ gives the Zyablov bound [@zyablov1971]. A full proof is in [@roth2006].

For $q = 2$ and $\delta = 0.1$ the best value is $0.142$, with $r$ near $0.318$. The Gilbert-Varshamov bound promises the rate $1 - h(0.1) = 0.531$. So we lose rate, but we can build the code in polynomial time.

## Codes of Justesen

A table search for the inner code is not a formula. In 1972 J. Justesen avoided the search. He took a different inner code for each position, from a list of codes most of which are good [@justesen1972].

::: proposition prop:rsb-justesen (Justesen codes) {lean="none: needs the ensemble of inner codes of Justesen and entropy estimates for binomial sums; the proof is long"}
Let $0 < R < 1/2$. There are binary linear codes $C_1, C_2, \dots$, given by explicit formulas, whose lengths go to infinity and whose rates go to $R$. For each $\varepsilon > 0$ all but finitely many of them have relative distance at least
$$ (1 - 2R) \, h^{-1}(1/2) - \varepsilon , \qquad h^{-1}(1/2) = 0.1100\ldots $$ {#eq:rsb-justesen}
So these codes, from some index on, are an [[asymptotically-good-codes|asymptotically good family]].
:::

*The idea.* Let $\alpha$ generate $\mathbb{F}_{2^m}^\times$ and let $N = 2^m - 1$. The outer code is $\operatorname{RS}_{2^m}[N, K]$ with $K/N$ near $2R$. The inner code number $i$ is
$$ \{ (x, \alpha^i x) : x \in \mathbb{F}_{2^m} \} \qquad (0 \le i < N) , $$ {#eq:rsb-wozencraft}
read as a binary $[2m, m]$ code. This list of codes is the ensemble of Wozencraft. A nonzero pair $(x, y)$ lies in at most one of the codes, since $x \ne 0$ and $y$ determine $\alpha^i = y/x$. The number of binary words of length $2m$ and weight at most $2m\omega$ is at most $2^{2m h(\omega)}$ (@thm:chan-ball-entropy). For $\omega < h^{-1}(1/2)$ this is a vanishing fraction of $N$. So almost all inner codes have relative distance above $\omega$. A nonzero codeword has more than $N - K$ nonzero blocks, and nearly all of them have at least $2m\omega$ ones. @exr:rsb-wozencraft makes this precise.

Justesen's codes were among the first asymptotically good codes with an explicit construction. The random codes of Chapter 4 are better, but there we only know that they exist.

## Lists from the inner decoder {#sec:rsb-link-d16}

The inner decoder can give more than one answer. If it returns a short list for each block, the outer decoder must find all codewords that agree with many of the lists. Chapter 13 gives such decoders for Reed-Solomon codes. D16 uses concatenated codes with list decoding to build objects that look random, for example extractors.

::: check chk:rsb-concatenation
1. Find the parameters and the distance bound of the concatenation of $\operatorname{RS}_4[4, 2]$ with the binary $[3, 2, 2]$ code.
2. Why must $\varphi$ be $\mathbb{F}_q$-linear in @def:rsb-concatenated? What remains true for any bijection?
3. For $R = 1/4$, compute the limit of the bound @eq:rsb-justesen for $\varepsilon \to 0$.
:::
