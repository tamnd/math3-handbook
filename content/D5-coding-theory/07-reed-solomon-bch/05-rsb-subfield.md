---
title: Subfield subcodes and the trace
---

A Reed-Solomon code needs many letters. For a binary channel we can keep only the codewords whose letters are 0 and 1.

## Words over the small field

::: definition def:rsb-subfield-subcode (Subfield subcode)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_{q^m}$. Its **subfield subcode** over $\mathbb{F}_q$ is
$$ C|_{\mathbb{F}_q} = C \cap \mathbb{F}_q^n . $$
:::

::: lean def:rsb-subfield-subcode
:::

This is a linear code over $\mathbb{F}_q$. If it is not $\{0\}$, its minimum distance is at least that of $C$. How large is it?

::: proposition prop:rsb-subfield-dimension (The dimension of a subfield subcode) {lean="none: needs a check matrix that is expanded over the subfield and a rank bound over two fields; the proof is long"}
Let $C$ be an $[n, k]$ code over $\mathbb{F}_{q^m}$. Then
$$ n - m(n - k) \le \dim_{\mathbb{F}_q} C|_{\mathbb{F}_q} \le k . $$ {#eq:rsb-subfield-dimension}
:::

::: proof
Let $H$ be a parity check matrix of $C$, with $n - k$ rows, and let $\beta_1, \dots, \beta_m$ be a basis of $\mathbb{F}_{q^m}$ over $\mathbb{F}_q$. Write a row of $H$ as $\sum_s \beta_s h^{(s)}$ with $h^{(s)} \in \mathbb{F}_q^n$. For $x \in \mathbb{F}_q^n$ the product of the row with $x$ is $\sum_s (h^{(s)} \cdot x) \beta_s$. It is 0 exactly when the $m$ equations $h^{(s)} \cdot x = 0$ hold. So $C|_{\mathbb{F}_q}$ is given by $m(n - k)$ linear equations over $\mathbb{F}_q$, and its dimension is at least $n - m(n - k)$.

For the upper bound take words in $\mathbb{F}_q^n$ that are independent over $\mathbb{F}_q$. Some square submatrix of full size has a nonzero determinant, and this does not change in the larger field. So the words are independent in $C$, and there are at most $k$ of them.
:::

::: proposition prop:rsb-bch-subfield (BCH codes inside Reed-Solomon codes) {lean="none: rests on thm:rsb-cyclic-rs"}
Let $n = q^m - 1 \ge 2$, let $\alpha$ generate $\mathbb{F}_{q^m}^\times$, and let $2 \le \delta \le n$. The BCH code of length $n$ over $\mathbb{F}_q$ with designed distance $\delta$ is the subfield subcode of $\operatorname{RS}_{q^m}[n, n - \delta + 1]$ with the points $1, \alpha, \dots, \alpha^{n-1}$.
:::

::: proof
Let $c \in \mathbb{F}_q^n$. By @thm:rsb-cyclic-rs and @thm:cycc-zeros, $c$ lies in the Reed-Solomon code exactly when $c(\alpha^j) = 0$ for $j = 1, \dots, \delta - 1$. By @prop:ffc-conjugate-spectrum, $C_{qj} = C_j^q$ for the transform of a word over $\mathbb{F}_q$. So then $c(\alpha^j) = 0$ for all $j$ in the cosets $K_1, \dots, K_{\delta - 1}$. This says that $c$ is in the BCH code. The converse is clear, since these cosets contain $1, \dots, \delta - 1$.
:::

@fig:rsb-subfield compares the two dimensions for length 15.

::: figure fig:rsb-subfield {fig=d5-rsb-subfield width=1}
Binary words inside $\operatorname{RS}_{16}[15, k]$. For each $k$ the light bar is the dimension $k$ over $\mathbb{F}_{16}$, and the dark bar is the dimension of the binary subcode over $\mathbb{F}_2$.
:::

For $k = 11$ we have $\delta = 5$, and the binary subcode is the $[15, 7, 5]$ code. The bound $n - m(n - k) = 15 - 16$ says nothing there. The conjugate zeros make the BCH codes larger than the general bound shows.

## The trace of the dual code

For a word $y = (y_1, \dots, y_n)$ over $\mathbb{F}_{q^m}$ let $\operatorname{Tr}(y) = (\operatorname{Tr}(y_1), \dots, \operatorname{Tr}(y_n))$, with the trace from $\mathbb{F}_{q^m}$ to $\mathbb{F}_q$ of @eq:ffc-trace. For a linear code $D$ over $\mathbb{F}_{q^m}$ the set $\operatorname{Tr}(D) = \{\operatorname{Tr}(y) : y \in D\}$ is a linear code over $\mathbb{F}_q$.

::: theorem thm:rsb-delsarte (Theorem of Delsarte) {lean="none: needs the trace form between the two fields and a dual space argument over both fields; the proof is long"}
Let $C$ be a linear code of length $n$ over $\mathbb{F}_{q^m}$. Then
$$ \bigl( C|_{\mathbb{F}_q} \bigr)^{\perp} = \operatorname{Tr}(C^{\perp}) . $$ {#eq:rsb-delsarte}
The dual on the left is taken in $\mathbb{F}_q^n$, and the dual on the right in $\mathbb{F}_{q^m}^n$.
:::

::: proof
We show that the dual of $\operatorname{Tr}(C^{\perp})$ in $\mathbb{F}_q^n$ is $C|_{\mathbb{F}_q}$. The claim follows by taking duals (@prop:lcod-double-dual).

For $x \in \mathbb{F}_q^n$ and $y \in \mathbb{F}_{q^m}^n$ the trace is $\mathbb{F}_q$-linear, so
$$ x \cdot \operatorname{Tr}(y) = \sum_i x_i \operatorname{Tr}(y_i) = \operatorname{Tr}(x \cdot y) . $$ {#eq:rsb-trace-dot}
If $x \in C|_{\mathbb{F}_q}$ and $y \in C^{\perp}$, the right side is $\operatorname{Tr}(0) = 0$. So $x$ is orthogonal to $\operatorname{Tr}(C^{\perp})$.

Conversely, let $x \in \mathbb{F}_q^n$ be orthogonal to $\operatorname{Tr}(C^{\perp})$, and let $y \in C^{\perp}$. For each $\lambda \in \mathbb{F}_{q^m}$ the word $\lambda y$ is in $C^{\perp}$ too. So $\operatorname{Tr}(\lambda (x \cdot y)) = 0$ for all $\lambda$. By @thm:ffc-trace-functionals only $a = 0$ gives the functional $\lambda \mapsto \operatorname{Tr}(a \lambda) = 0$. So $x \cdot y = 0$. This holds for all $y \in C^{\perp}$, so $x \in (C^{\perp})^{\perp} = C$.
:::

::: example ex:rsb-trace-dual (The dual of the two-error code)
Let $C = \operatorname{RS}_{32}[31, 27]$ with the points $\alpha^0, \dots, \alpha^{30}$. By @thm:rsb-cyclic-rs its check matrix has the rows $(\alpha^{ij})_i$ for $j = 1, 2, 3, 4$. So the dual of the $[31, 21, 5]$ code consists of the words with the letters
$$ \operatorname{Tr}(a_1 X + a_2 X^2 + a_3 X^3 + a_4 X^4) \qquad (X = \alpha^i) . $$
We have $\operatorname{Tr}(z^2) = \operatorname{Tr}(z)$, and each element is a square. So we can move $a_2 X^2$ and $a_4 X^4$ into the first term. The words are $\operatorname{Tr}(aX + bX^3)$ with $a, b \in \mathbb{F}_{32}$. There are $2^{10}$ of them, as the dimension $31 - 21 = 10$ demands.
:::

## Alternant codes and Goppa codes

A subfield subcode of a GRS code is called an alternant code. Its points and multipliers are free, so there are many more of them than BCH codes. The Goppa codes are a part of this family, in which a polynomial $G$ over $\mathbb{F}_{q^m}$, with no root among the points $\alpha_i$, gives the multipliers. A word $c \in \mathbb{F}_q^n$ is in the Goppa code when the sum of the $c_i/(x - \alpha_i)$ is 0 modulo $G$. Chapter 12 of [@macwilliams1977] studies them. They share the polynomial methods of Chapter 8.

::: check chk:rsb-subfield
1. Let $C$ be the repetition code of length $n$ over $\mathbb{F}_{q^m}$. Find $C|_{\mathbb{F}_q}$ and $\operatorname{Tr}(C)$.
2. Which bound does @prop:rsb-subfield-dimension give for the binary subcode of $\operatorname{RS}_{16}[15, 13]$, and what is the true dimension?
3. Where does the proof of @thm:rsb-delsarte use that $C^{\perp}$ is closed under multiplication by all of $\mathbb{F}_{q^m}$?
:::
