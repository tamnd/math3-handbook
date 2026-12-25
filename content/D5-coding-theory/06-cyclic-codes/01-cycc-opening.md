---
title: Codes closed under rotation
---

The Hamming code of A1 has as columns of its check matrix the numbers 1 to 7 in base two (@eq:hamming-matrix). In this order, $1110000$ is a codeword, since $1 + 2 = 3$ without carries. The shifted word $0111000$ is not. A better order of the columns comes from a field.

::: example ex:cycc-seven (The Hamming code in the order of the powers)
Let $\alpha \in \mathbb{F}_8$ with $\alpha^3 = \alpha + 1$. Write $a + b\alpha + c\alpha^2$ as the column $(a, b, c)$. The powers $\alpha^0, \dots, \alpha^6$ are the seven nonzero columns, and as numbers they are $1, 2, 4, 3, 6, 7, 5$. So this order of the columns gives an equivalent code (@def:lcod-equivalent), with the check matrix
$$ H = \begin{bmatrix} 1 & 0 & 0 & 1 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 & 1 & 1 & 1 \end{bmatrix} . $$ {#eq:cycc-seven-h}
A word $(c_0, \dots, c_6)$ is a codeword exactly when $c_0 + c_1 \alpha + \dots + c_6 \alpha^6 = 0$. Multiply this equation by $\alpha$ and use $\alpha^7 = 1$. We get $c_6 + c_0 \alpha + \dots + c_5 \alpha^6 = 0$. So the turned word $(c_6, c_0, \dots, c_5)$ is a codeword too.
:::

In this chapter the positions have the numbers $0, 1, \dots, n - 1$, and we read them modulo $n$.

::: definition def:cycc-cyclic (Cyclic code)
A linear code $C$ of length $n$ over $\mathbb{F}_q$ is a **cyclic code** when for each codeword $(c_0, c_1, \dots, c_{n-1})$ the shifted word $(c_{n-1}, c_0, \dots, c_{n-2})$ is also a codeword.
:::

::: lean def:cycc-cyclic
:::

::: example ex:cycc-first (Cyclic codes and others)
1. The codes $\{0\}$ and $\mathbb{F}_q^n$ are cyclic. So are the repetition code and the code of all words with $c_0 + \dots + c_{n-1} = 0$. For $q = 2$ the last one is the even weight code.
2. The code of @ex:cycc-seven is cyclic, but the Hamming code in the order of A1 is not. So this property depends on the order of the positions.
3. For $n = 1$ the shift changes nothing, so both linear codes of length 1 are cyclic.
4. The code $\{000, 110\}$ is linear and not cyclic.
:::

## Words as polynomials

We write the word $c = (c_0, \dots, c_{n-1})$ as the polynomial $c(x) = c_0 + c_1 x + \dots + c_{n-1} x^{n-1}$ in $\mathbb{F}_q[x]$. The position of a letter is now an exponent. The product $x \, c(x) = c_0 x + \dots + c_{n-2} x^{n-1} + c_{n-1} x^n$ is the shifted word if $x^n$ counts as 1. So we compute in the quotient ring $R_n = \mathbb{F}_q[x]/(x^n - 1)$.

By @thm:pring-division each class in $R_n$ contains exactly one polynomial that is 0 or has degree less than $n$. So the elements of $R_n$ are the words of length $n$, and we do not distinguish between a word $c$, its polynomial $c(x)$ and its class in $R_n$. The product is the convolution of @prop:ffc-convolution.

In $R_n$ the word $x \, c(x)$ is the shift of $c$, since
$$ x \, c(x) - c_{n-1} (x^n - 1) = c_{n-1} + c_0 x + \dots + c_{n-2} x^{n-1} . $$ {#eq:cycc-shift}

::: example ex:cycc-product (A product in the ring)
Let $q = 2$ and $n = 7$. The word $1101000$ is $c(x) = 1 + x + x^3$. Then $x^4 c(x) = x^4 + x^5 + x^7 = 1 + x^4 + x^5$, which is the word $1000110$.
:::

::: check chk:cycc-opening
1. Is the binary code $\{0000, 1010, 0101, 1111\}$ cyclic? Is $\{0000, 1100, 0011, 1111\}$?
2. Let $q = 3$ and $n = 4$. Which word is $x^3 (1 + 2x)$ in $R_4$?
3. A cyclic code of length $n$ contains a word of weight 1. Which code is it?
:::
