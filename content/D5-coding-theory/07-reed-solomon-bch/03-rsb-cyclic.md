---
title: Reed-Solomon codes as cyclic codes
---

In this section $q \ge 3$, $n = q - 1$, and $\alpha$ is a generator of $\mathbb{F}_q^\times$. The points are $\alpha_i = \alpha^{i-1}$, so all nonzero elements occur. As in Chapter 6 we number the positions from 0, and a message $f$ has the codeword $c_i = f(\alpha^i)$ for $0 \le i < n$. This is the transform of $f$ itself (@def:ffc-fourier). A second transform brings back the coefficients in the reverse order.

::: theorem thm:rsb-cyclic-rs (Reed-Solomon codes are cyclic) {lean="none: needs the zeros of the codeword polynomials at the powers of a primitive element and a count of dimensions; the proof is long"}
Let $q \ge 3$, $n = q - 1$ and $1 \le k < n$. The code $\operatorname{RS}_q[n, k]$ with the points $1, \alpha, \dots, \alpha^{n-1}$ is the cyclic code with the generator polynomial
$$ g(x) = \prod_{j=1}^{n-k} (x - \alpha^j) . $$ {#eq:rsb-cyclic-g}
:::

::: proof
Let $f = f_0 + \dots + f_{n-1} x^{n-1}$ with $f_l = 0$ for $l \ge k$, and let $c_i = f(\alpha^i)$. The transform of $c$ is
$$ C_j = \sum_{i=0}^{n-1} f(\alpha^i) \, \alpha^{ij} = \sum_{l=0}^{n-1} f_l \sum_{i=0}^{n-1} \alpha^{i(l + j)} = n f_{-j} , $$ {#eq:rsb-spectrum}
with the index $-j$ read modulo $n$. The inner sum is $n$ if $l + j \equiv 0 \pmod n$. Otherwise it is a geometric sum with the value 0, as in @thm:ffc-fourier-inverse. For $1 \le j \le n - k$ the index $-j$ stands for $n - j \ge k$, so $C_j = 0$.

Let $T = \{1, \dots, n - k\}$. We have $\alpha \in \mathbb{F}_q$, so each cyclotomic coset has one element, and $T$ is the defining set of the cyclic code of $g$. By @thm:cycc-zeros this code contains $c$, and its dimension is $n - (n - k) = k$. The Reed-Solomon code has the same dimension, so the two codes are equal.
:::

In $\mathbb{F}_q$ the number $n = q - 1$ is $-1$, so @eq:rsb-spectrum says $C_j = -f_{-j}$. In characteristic 2 the sign disappears (@fig:rsb-spectrum).

::: figure fig:rsb-spectrum {fig=d5-rsb-spectrum width=1}
A word $f$ of 5 coefficients over $\mathbb{F}_{16}$, its codeword $c$ in $\operatorname{RS}_{16}[15, 5]$, and the transform $C$ of $c$. A number $e$ stands for $\alpha^e$, and an empty cell is 0. The transform is 0 at the 10 positions $1, \dots, 10$. The other cells hold the message in reverse order.
:::

## Two encoders

::: algorithm alg:rsb-encode-cyclic (Encoding by the generator polynomial)
1. input: a generator $\alpha$ of $\mathbb{F}_q^\times$ and a message $m_0, \dots, m_{k-1}$ with $1 \le k < n = q - 1$
2. $g \leftarrow \prod_{j=1}^{n-k} (x - \alpha^j)$
3. $\rho \leftarrow x^{n-k} m(x) \bmod g(x)$, by the register of @alg:cycc-encode
4. output: $x^{n-k} m(x) - \rho(x)$
:::

By @prop:cycc-encoding the last $k$ letters of the output are the message. For a fixed $k$ the register does $k(n - k)$ multiplications.

::: example ex:rsb-two (One message, two codewords)
Take $\operatorname{RS}_{16}[15, 5]$ and the message $m = 1 + x^3$, that is, $10010$. @alg:rsb-encode gives the values $1 + \alpha^{3i}$. They repeat with the period 5:
$$ 0, \ \alpha^{14}, \ \alpha^{13}, \ \alpha^7, \ \alpha^{11}, \ 0, \ \alpha^{14}, \ \dots $$
@alg:rsb-encode-cyclic gives the word
$$ \alpha^5, \ \alpha^9, \ \alpha^3, \ \alpha^6, \ \alpha^{13}, \ \alpha^2, \ \alpha^{12}, \ \alpha^3, \ \alpha^4, \ \alpha^9, \ 1, \ 0, \ 0, \ 1, \ 0 . $$
Both words are in the code, but they are different. The two encoders send a message to different codewords. The set of all codewords is the same.
:::

`TestTwoEncoders` checks this for nine fields with at most 16 elements, for each $k < n$ and 40 random messages. The values have a transform with the zeros $1, \dots, n - k$. The systematic word, interpolated, gives a polynomial of degree less than $k$.

::: check chk:rsb-cyclic
1. For $q = 5$ and $\alpha = 2$, multiply out the generator polynomial of $\operatorname{RS}_5[4, 2]$.
2. In @fig:rsb-spectrum, which entry of $C$ is the coefficient $f_4$?
3. Why is $\operatorname{RS}_q[q, k]$, with 0 among its points, not covered by @thm:rsb-cyclic-rs?
:::
