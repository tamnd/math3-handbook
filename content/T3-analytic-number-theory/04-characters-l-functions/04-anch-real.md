---
title: Real characters
---

A **real character** is a character whose values are $0$, $1$ and $-1$. The Legendre symbol $\big( \frac np \big)$ is one for each odd prime $p$. Real characters are the hard case in Chapters 5 and 8. So we list them all.

## Building blocks

We need three characters at the prime $2$. For odd $n$ let
$$ \chi_{-4}(n) = (-1)^{\frac{n - 1}{2}} , \qquad \chi_8(n) = (-1)^{\frac{n^2 - 1}{8}} , \qquad \chi_{-8}(n) = \chi_{-4}(n) \, \chi_8(n) , $$ {#eq:anch-chi-two}
and let the values at even $n$ be $0$. At $n = 1, 3, 5, 7$ the values of $\chi_8$ are $1, -1, -1, 1$. For an odd prime $p$ put $p^* = (-1)^{\frac{p - 1}{2}} p$ and $\chi_{p^*}(n) = \big( \frac np \big)$. So $p^* \equiv 1 \pmod 4$. For example $3^* = -3$ and $5^* = 5$.

::: definition def:anch-fundamental (Fundamental discriminants)
The numbers $-4$, $8$, $-8$ and $p^*$ for the odd primes $p$ are the prime discriminants. A fundamental discriminant is a product $D = P_1 \cdots P_r$ with $r \ge 1$ of prime discriminants that are pairwise coprime. For such $D$ let $\chi_D = \chi_{P_1} \cdots \chi_{P_r}$, a character modulo $|D|$.
:::

The factors are determined by $D$: for each odd prime $p \mid D$ one of them is $p^*$, and the quotient of $D$ by all these is $1$, $-4$, $8$ or $-8$. So the fundamental discriminants are the squarefree numbers $D \equiv 1 \pmod 4$ with $D \neq 1$, and the numbers $D = 4m$ with $m$ squarefree and $m \equiv 2$ or $3 \pmod 4$. The first ones are $-3$, $-4$, $5$, $-7$, $8$, $-8$, $-11$, $12$, $13$ and $-15$. For example $12 = (-3)(-4)$.

## The list

::: theorem thm:anch-real-characters (Real primitive characters)
1. The real primitive characters with a modulus greater than $1$ are the characters $\chi_D$ of the fundamental discriminants $D$. The modulus of $\chi_D$ is $|D|$, and different $D$ give different characters.
2. $\chi_D(-1)$ is the sign of $D$.
3. For odd $n > 0$ the value $\chi_D(n)$ is the Jacobi symbol $\big( \frac Dn \big)$. At the prime $2$
$$ \chi_D(2) = \begin{cases} 1 & \text{if } D \equiv 1 \pmod 8 , \\ -1 & \text{if } D \equiv 5 \pmod 8 , \\ 0 & \text{if } D \text{ is even.} \end{cases} $$ {#eq:anch-chi-two-rule}
:::

::: proof

*Step 1: odd prime powers.* Let $g$ be a primitive root modulo $p^k$. A real character has $\chi(g) = \pm 1$, so there are two of them. One is $\chi_0$. The other one is induced by the Legendre symbol, since $\big( \frac gp \big) = -1$. It is primitive only for $k = 1$.

*Step 2: powers of 2.* Modulo $2$ there is only $\chi_0$, with the conductor $1$. Modulo $4$ the character $\chi_{-4}$ is primitive. Let $k \ge 3$. A real character modulo $2^k$ has $\chi(5) = \pm 1$, so $\chi(5^j) = 1$ for even $j$. The $n \equiv 1 \pmod 8$ are the $5^j$ with even $j$, since $5^j \equiv 5$ for odd $j$ and $-5^j \equiv 7$ or $3$. So $\chi$ is induced from the modulus $8$, and it can be primitive only for $k = 3$. Modulo $8$ the test @eq:anch-induced-test for $d = 4$ asks whether $\chi(5) = 1$. So exactly the two characters with $\chi(5) = -1$ are primitive. These are $\chi_8$ and $\chi_{-8}$.

*Step 3: all moduli.* Let $\chi$ be a character modulo $q > 1$, and write it as a product with one factor for each prime power in $q$ (@thm:anch-count). By @lem:anch-conductor-product, $\chi$ is primitive exactly when all factors are primitive. By the proof of @thm:anch-count the values of each factor are values of $\chi$, so $\chi$ is real exactly when all factors are real. By Steps 1 and 2 the factors are then $\chi_{P_1}, \dots, \chi_{P_r}$ with coprime prime discriminants, and $\chi = \chi_D$ with $q = |D|$. Different $D$ have a different factor at some prime, and the factors are unique.

*Step 4: the sign.* From the formulas, $\chi_{-4}(-1) = -1$, $\chi_8(-1) = 1$ and $\chi_{-8}(-1) = -1$. By @prop:rcp-jacobi-rules, $\chi_{p^*}(-1) = \big( \frac{-1}{p} \big) = (-1)^{\frac{p - 1}{2}}$, which is the sign of $p^*$. So part 2 holds for prime discriminants, and both sides of it are multiplicative.

*Step 5: the symbol.* Let $n > 0$ be odd. Both sides of $\chi_D(n) = \big( \frac Dn \big)$ are multiplicative in $D$, so let $D$ be a prime discriminant. We have $\big( \frac{-4}{n} \big) = \big( \frac{-1}{n} \big) = \chi_{-4}(n)$ and $\big( \frac 8n \big) = \big( \frac 2n \big) = \chi_8(n)$, and their product is the case $-8$. For $D = p^*$ and $p \nmid n$ use @thm:rcp-jacobi-reciprocity:
$$ \Big( \frac{p^*}{n} \Big) = \Big( \frac{-1}{n} \Big)^{\frac{p - 1}{2}} \Big( \frac pn \Big) = (-1)^{\frac{p - 1}{2} \cdot \frac{n - 1}{2}} \Big( \frac pn \Big) = \Big( \frac np \Big) . $$
For the prime $2$ and odd $D$, note that $\big( \frac 2p \big) = 1$ if $p \equiv \pm 1 \pmod 8$, that is $p^* \equiv 1 \pmod 8$, and $\big( \frac 2p \big) = -1$ if $p^* \equiv 5 \pmod 8$. Since $5 \cdot 5 \equiv 1$ modulo $8$, the product over the $p \mid D$ is $1$ for $D \equiv 1$ and $-1$ for $D \equiv 5$.
:::

By part 3, $\big( \frac Dn \big)$ is a function of $n$ with the period $|D|$. This is quadratic reciprocity in another form.

::: example ex:anch-minus-163 (A character with many equal values)
Let $D = -163$, a prime discriminant. Here $\chi_D(p) = -1$ for all twelve primes $p \le 37$, and $\chi_D(41) = \chi_D(43) = 1$. So for $n \le 40$, $\chi_D(n)$ is $1$ or $-1$ as the number of prime factors of $n$ is even or odd.
:::

In T2, $\chi_D$ is the character of the quadratic field with the discriminant $D$, and $\chi_D(p)$ says how the prime $p$ splits there.

::: check chk:anch-real
1. Is $-20$ a fundamental discriminant? Is $20$? Is $-12$?
2. Find $\chi_{21}(2)$, $\chi_{21}(5)$ and $\chi_{21}(-1)$.
3. How many real characters modulo $24$ are there, and which $D$ belong to them?
:::
