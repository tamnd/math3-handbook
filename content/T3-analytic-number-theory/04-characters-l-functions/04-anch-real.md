---
title: Real characters
---

Which characters have only real values? The Legendre symbol $\big( \frac np \big)$ is one for each odd prime $p$. Modulo $8$ and $12$ all characters are real. A **real character** is a character whose values are $0$, $1$ and $-1$. Real characters are the hard case in Chapter 5, where $L(1, \chi) \neq 0$ is most difficult for them, and in Chapter 8. So we list them all.

## Building blocks

We need three characters at the prime $2$. For odd $n$ let
$$ \chi_{-4}(n) = (-1)^{\frac{n - 1}{2}} , \qquad \chi_8(n) = (-1)^{\frac{n^2 - 1}{8}} , \qquad \chi_{-8}(n) = \chi_{-4}(n) \, \chi_8(n) , $$ {#eq:anch-chi-two}
and let the values at even $n$ be $0$. The first one is the function @eq:anch-chi-four. The others are $1, -1, -1, 1$ and $1, 1, -1, -1$ at $n = 1, 3, 5, 7$. For an odd prime $p$ put
$$ p^* = (-1)^{\frac{p - 1}{2}} p , \qquad \chi_{p^*}(n) = \Big( \frac np \Big) . $$ {#eq:anch-p-star}
So $p^* \equiv 1 \pmod 4$. For example $3^* = -3$, $5^* = 5$ and $7^* = -7$.

::: definition def:anch-fundamental (Fundamental discriminants)
The numbers $-4$, $8$, $-8$ and $p^*$ for the odd primes $p$ are the prime discriminants. A fundamental discriminant is a product $D = P_1 \cdots P_r$ with $r \ge 1$ of prime discriminants that are pairwise coprime. For such $D$ let $\chi_D = \chi_{P_1} \cdots \chi_{P_r}$, a character modulo $|D|$.
:::

The factors are determined by $D$: for each odd prime $p \mid D$ one of them is $p^*$, and the quotient of $D$ by all these is $1$, $-4$, $8$ or $-8$. In other words, the fundamental discriminants are the squarefree numbers $D \equiv 1 \pmod 4$ with $D \neq 1$, and the numbers $D = 4m$ with $m$ squarefree and $m \equiv 2$ or $3 \pmod 4$. The first ones are
$$ -3, \ -4, \ 5, \ -7, \ 8, \ -8, \ -11, \ 12, \ 13, \ -15, \ 17, \ \dots $$
There are $30$ positive and $31$ negative ones with $|D| \le 100$. For example $12 = (-3)(-4)$. Many books also count $D = 1$. We do not.

## The list

::: theorem thm:anch-real-characters (Real primitive characters)
1. The real primitive characters with a modulus greater than $1$ are the characters $\chi_D$ of the fundamental discriminants $D$. The modulus of $\chi_D$ is $|D|$, and different $D$ give different characters.
2. $\chi_D(-1)$ is the sign of $D$.
3. For odd $n > 0$ the value $\chi_D(n)$ is the Jacobi symbol $\big( \frac Dn \big)$. At the prime $2$
$$ \chi_D(2) = \begin{cases} 1 & \text{if } D \equiv 1 \pmod 8 , \\ -1 & \text{if } D \equiv 5 \pmod 8 , \\ 0 & \text{if } D \text{ is even.} \end{cases} $$ {#eq:anch-chi-two-rule}
:::

::: proof
We find the real primitive characters for prime powers, multiply them, and then compute with one prime discriminant at a time.

*Step 1: odd prime powers.* Let $g$ be a primitive root modulo $p^k$. A real character has $\chi(g) = \pm 1$, so there are two of them. One is $\chi_0$. The other one is induced by the Legendre symbol, since $\big( \frac gp \big) = -1$. It is primitive only for $k = 1$.

*Step 2: powers of 2.* Modulo $2$ there is only $\chi_0$, with the conductor $1$. Modulo $4$ the character $\chi_{-4}$ is primitive. Let $k \ge 3$. A real character modulo $2^k$ has $\chi(5) = \pm 1$, so $\chi(5^j) = 1$ for even $j$. The $n \equiv 1 \pmod 8$ are the $5^j$ with even $j$, since $5^j \equiv 5$ for odd $j$ and $-5^j \equiv 7$ or $3$. So $\chi$ is induced from the modulus $8$, and it can be primitive only for $k = 3$. Modulo $8$ the test @eq:anch-induced-test for $d = 4$ asks whether $\chi(5) = 1$. So exactly the two characters with $\chi(5) = -1$ are primitive. These are $\chi_8$ and $\chi_{-8}$.

*Step 3: all moduli.* Let $\chi$ be a character modulo $q > 1$, and write it as a product with one factor for each prime power in $q$ (@thm:anch-count). By @lem:anch-conductor-product, $\chi$ is primitive exactly when all factors are primitive. By @eq:anch-factor the values of each factor are values of $\chi$, so $\chi$ is real exactly when all factors are real. By Steps 1 and 2 the factors are then $\chi_{P_1}, \dots, \chi_{P_r}$ with coprime prime discriminants, and $\chi = \chi_D$ with $q = |D|$. Different $D$ have a different factor at some prime, and the factors are unique.

*Step 4: the sign.* From the formulas, $\chi_{-4}(-1) = -1$, $\chi_8(-1) = 1$ and $\chi_{-8}(-1) = -1$. By @prop:rcp-jacobi-rules, $\chi_{p^*}(-1) = \big( \frac{-1}{p} \big) = (-1)^{\frac{p - 1}{2}}$, which is the sign of $p^*$. So part 2 holds for prime discriminants, and both sides of it are multiplicative.

*Step 5: the symbol.* Let $n > 0$ be odd. Both sides of $\chi_D(n) = \big( \frac Dn \big)$ are multiplicative in $D$, so let $D$ be a prime discriminant. We have $\big( \frac{-4}{n} \big) = \big( \frac{-1}{n} \big) = \chi_{-4}(n)$ and $\big( \frac 8n \big) = \big( \frac 2n \big) = \chi_8(n)$, and their product is the case $-8$. For $D = p^*$ both sides are $0$ if $p \mid n$. Otherwise @thm:rcp-jacobi-reciprocity gives
$$ \Big( \frac{p^*}{n} \Big) = \Big( \frac{-1}{n} \Big)^{\frac{p - 1}{2}} \Big( \frac pn \Big) = (-1)^{\frac{p - 1}{2} \cdot \frac{n - 1}{2}} \Big( \frac pn \Big) = \Big( \frac np \Big) . $$
For the prime $2$ and odd $D$, note that $\big( \frac 2p \big) = 1$ if $p \equiv \pm 1 \pmod 8$, that is $p^* \equiv 1 \pmod 8$, and $\big( \frac 2p \big) = -1$ if $p^* \equiv 5 \pmod 8$. Since $5 \cdot 5 \equiv 1$ modulo $8$, the product over the $p \mid D$ is $1$ for $D \equiv 1$ and $-1$ for $D \equiv 5$.
:::

By part 3, $\chi_D(n) = \big( \frac Dn \big)$ is a function of $n$ with the period $|D|$. This is quadratic reciprocity in another form. The symbol $\big( \frac{12}{n} \big)$ for $n = 1, 5, 7, 11$ is $1, -1, -1, 1$, the last row of the table modulo $12$.

::: example ex:anch-minus-163 (A character with many equal values)
Let $D = -163$. This is a prime discriminant, since $163 \equiv 3 \pmod 4$, and $D \equiv 5 \pmod 8$. So $\chi_D(2) = -1$. The table shows $\chi_D(p)$ for the primes up to $43$.

| $p$ | $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37$ | $41$ | $43$ |
|---|---|---|---|
| $\chi_{-163}(p)$ | $-1$ | $1$ | $1$ |

Twelve values $-1$ in a row have an effect. Then $\chi_D(n)$ is $1$ or $-1$ as the number of prime factors of $n$ is even or odd, for all $n \le 40$. We see this character again in Section 4.9, where its function has a zero near the real axis.
:::

In the language of T2, $\chi_D$ is the character of the quadratic field with the discriminant $D$, and $\chi_D(p)$ says how the prime $p$ splits there. This book does not use that.

::: check chk:anch-real
1. Is $-20$ a fundamental discriminant? Is $20$? Is $-12$?
2. Find $\chi_{21}(2)$, $\chi_{21}(5)$ and $\chi_{21}(-1)$.
3. How many real characters modulo $24$ are there, and which $D$ belong to them?
:::
