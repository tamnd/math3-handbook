---
title: Characters modulo q
---

::: definition def:anch-character (Character modulo q)
Let $q \ge 1$. A Dirichlet character modulo $q$, or a character modulo $q$, is a function $\chi \colon \mathbb{Z} \to \mathbb{C}$ with

1. $\chi(mn) = \chi(m) \chi(n)$ for all $m$ and $n$;
2. $\chi(n + q) = \chi(n)$ for all $n$;
3. $\chi(n) \neq 0$ exactly when $\gcd(n, q) = 1$.
:::

The **principal character** $\chi_0$ modulo $q$ is $1$ at each $n$ with $\gcd(n, q) = 1$, and $0$ at the other $n$. For $q = 1$ it is the only character, and it is $1$ at every integer. The principal character depends on $q$, but we do not write this.

::: remark rem:anch-names (Other volumes)
N8 has the word Dirichlet character as its own concept, and A5 has characters of groups in general. This book uses only characters modulo $q$ and proves what it needs about them from primitive roots.
:::

Some facts follow at once. From $\chi(1) = \chi(1)^2 \neq 0$ we get $\chi(1) = 1$. If $\gcd(n, q) = 1$, then $n^{\varphi(q)} \equiv 1$ modulo $q$, so $\chi(n)^{\varphi(q)} = 1$ and $|\chi(n)| = 1$. The conjugate $\bar\chi$ is a character, with $\bar\chi(n) = \chi(n)^{-1}$ for these $n$. The product of two characters modulo $q$ is a character modulo $q$. Finally $\chi(-1)^2 = 1$. The character is *even* if $\chi(-1) = 1$, and *odd* if $\chi(-1) = -1$.

## How many there are

Modulo $5$ the value at the primitive root $2$ decides everything. The same holds for each odd prime power. The powers of $2$ need two values.

::: theorem thm:anch-count (The number of characters)
Let $q \ge 1$.

1. There are exactly $\varphi(q)$ characters modulo $q$.
2. If $\gcd(a, q) = 1$ and $a \not\equiv 1 \pmod q$, there is a character $\chi$ modulo $q$ with $\chi(a) \neq 1$.
3. Let $q = q_1 q_2$ with $\gcd(q_1, q_2) = 1$. Each character modulo $q$ is in exactly one way a product $\chi_1 \chi_2$ of a character $\chi_1$ modulo $q_1$ and a character $\chi_2$ modulo $q_2$, and each such product is a character modulo $q$.
:::

::: proof
We find all characters for prime powers and then prove part 3, which carries parts 1 and 2 to every $q$. For $q = 1$ there is nothing to do.

*Step 1: prime powers with a primitive root.* Let $q$ be $2$, $4$ or a power of an odd prime. Then $q$ has a primitive root $g$ (@prop:ord-lift-prime-power). Since $\chi(g^j) = \chi(g)^j$, the number $\omega = \chi(g)$ decides $\chi$, and $\omega^{\varphi(q)} = 1$. Now let $\omega$ be any of the $\varphi(q)$ complex numbers with $\omega^{\varphi(q)} = 1$. Put $\chi(n) = \omega^{\operatorname{ind}_g(n)}$ if $\gcd(n, q) = 1$, and $\chi(n) = 0$ otherwise. By @prop:ord-index-rules this is a character. So part 1 holds. If $a \equiv g^j$ with $0 < j < \varphi(q)$, the choice $\omega = e(\frac{1}{\varphi(q)})$ gives $\chi(a) = e(\frac{j}{\varphi(q)}) \neq 1$.

*Step 2: powers of 2.* Let $q = 2^k$ with $k \ge 3$. There is no primitive root. By @prop:ord-two-power each odd $n$ is congruent to exactly one number $(-1)^i 5^j$ with $0 \le i < 2$ and $0 \le j < 2^{k - 2}$. The orders of $-1$ and $5$ are $2$ and $2^{k - 2}$. So for a product $nn'$ the exponents $i$ add modulo $2$, and the exponents $j$ add modulo $2^{k - 2}$. As in Step 1, the characters are the functions
$$ \chi\big( (-1)^i 5^j \big) = \varepsilon^i \omega^j , \qquad \varepsilon = \pm 1 , \quad \omega^{2^{k - 2}} = 1 , $$ {#eq:anch-two-power}
with $\varepsilon = \chi(-1)$ and $\omega = \chi(5)$. Their number is $2 \cdot 2^{k - 2} = \varphi(2^k)$. If $a \not\equiv 1$ has $i = 1$, take $\varepsilon = -1$ and $\omega = 1$. If it has $i = 0$ and $j > 0$, take $\omega = e(2^{2 - k})$.

*Step 3: products.* Let $q = q_1 q_2$ as in part 3. Then $\gcd(n, q) = 1$ exactly when $n$ is prime to both $q_1$ and $q_2$, so $\chi_1 \chi_2$ is a character modulo $q$. Now let $\chi$ be a character modulo $q$. For $n$ prime to $q_1$, let $n'$ be a solution of $n' \equiv n \pmod{q_1}$ and $n' \equiv 1 \pmod{q_2}$. It exists and is unique modulo $q$ by @thm:zn-crt-map. If $\chi = \chi_1 \chi_2$, then
$$ \chi_1(n) = \chi_1(n') \chi_2(n') = \chi(n') , $$ {#eq:anch-factor}
so $\chi_1$ is unique, and $\chi_2$ is unique in the same way. For the existence, define $\chi_1$ by @eq:anch-factor, and $\chi_2$ by $\chi_2(n) = \chi(n'')$ with $n'' \equiv 1 \pmod{q_1}$ and $n'' \equiv n \pmod{q_2}$. Both are characters. Since $n'n'' \equiv n$ modulo $q$, we get $\chi = \chi_1 \chi_2$.

*Step 4: all moduli.* By part 3 the numbers of characters multiply, and so does $\varphi$. This gives part 1. If $a \not\equiv 1$ modulo $q$, then $a \not\equiv 1$ modulo one of the prime powers in $q$. Take a character with $\chi_1(a) \neq 1$ for this prime power and the principal character for the rest.
:::

The proof is also a formula. Let $m_1, \dots, m_r$ be the numbers $\varphi(p^k)$ for the prime powers in $q$, where a factor $2^k$ with $k \ge 3$ gives the two numbers $2$ and $2^{k - 2}$. Each $n$ prime to $q$ has a vector of indices $\operatorname{ind}_i(n)$ modulo $m_i$. The characters are
$$ \chi(n) = e\Big( \frac{j_1 \operatorname{ind}_1(n)}{m_1} + \cdots + \frac{j_r \operatorname{ind}_r(n)}{m_r} \Big) , \qquad 0 \le j_i < m_i . $$ {#eq:anch-index-form}

::: example ex:anch-five-eight-twelve (Four characters modulo 5, 8 and 12)
$\varphi(5) = \varphi(8) = \varphi(12) = 4$. The table of Section 4.1 has the four characters modulo $5$. Modulo $8$ the units are $1$, $3 \equiv -5$, $5$ and $7 \equiv -1$, and @eq:anch-two-power has the signs $\varepsilon = \pm 1$ and $\omega = \pm 1$. Modulo $12 = 3 \cdot 4$ the characters are the products of the two characters modulo $3$ and the two modulo $4$.

| $n$ modulo $8$ | $1$ | $3$ | $5$ | $7$ |
|---|---|---|---|---|
| $\varepsilon = 1$, $\omega = 1$ | $1$ | $1$ | $1$ | $1$ |
| $\varepsilon = -1$, $\omega = 1$ | $1$ | $-1$ | $1$ | $-1$ |
| $\varepsilon = 1$, $\omega = -1$ | $1$ | $-1$ | $-1$ | $1$ |
| $\varepsilon = -1$, $\omega = -1$ | $1$ | $1$ | $-1$ | $-1$ |

| $n$ modulo $12$ | $1$ | $5$ | $7$ | $11$ |
|---|---|---|---|---|
| $\chi_0$ | $1$ | $1$ | $1$ | $1$ |
| from modulus $3$ | $1$ | $-1$ | $1$ | $-1$ |
| from modulus $4$ | $1$ | $1$ | $-1$ | $-1$ |
| product of both | $1$ | $-1$ | $-1$ | $1$ |

Modulo $5$ the values are the four numbers $\pm 1, \pm i$. Modulo $8$ and $12$ all values are real, because $n^2 \equiv 1$ for each unit $n$ (@fig:anch-table).
:::

::: figure fig:anch-table {fig=t3-anch-table width=0.95}
The characters modulo $5$ (left) and modulo $8$ (right). Each arrow is the value $\chi(n)$ on the unit circle, and a dot is the value $0$. The rows are the characters in the order of the two tables.
:::

## Orthogonality

In Section 4.1 a mean over four functions picked out one class. The reason is a cancellation: the values of a character that is not principal add to $0$.

::: theorem thm:anch-orthogonality (Orthogonality of characters)
Let $q \ge 1$, let $\chi$ and $\psi$ be characters modulo $q$, and let $a$ and $n$ be integers with $\gcd(a, q) = 1$. Then
$$ \sum_{n \bmod q} \chi(n) \overline{\psi(n)} = \begin{cases} \varphi(q) & \text{if } \chi = \psi , \\ 0 & \text{if } \chi \neq \psi , \end{cases} $$ {#eq:anch-orthogonality-n}
$$ \sum_{\chi} \overline{\chi(a)} \, \chi(n) = \begin{cases} \varphi(q) & \text{if } n \equiv a \pmod q , \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:anch-orthogonality-chi}
:::

::: proof
The proof multiplies a sum by one of its terms and sees that the sum does not change.

For @eq:anch-orthogonality-n, the character $\chi\bar\psi$ is principal exactly when $\chi = \psi$. So let $\psi = \chi_0$ and $S = \sum_n \chi(n)$. If $\chi = \chi_0$, then $S = \varphi(q)$. If $\chi \neq \chi_0$, there is a $b$ prime to $q$ with $\chi(b) \neq 1$. As $n$ runs through all classes, so does $bn$. Hence $\chi(b) S = \sum_n \chi(bn) = S$, and $S = 0$.

For @eq:anch-orthogonality-chi, choose $a'$ with $aa' \equiv 1$ modulo $q$. Then $\overline{\chi(a)} \chi(n) = \chi(a'n)$, and $a'n \equiv 1$ exactly when $n \equiv a$. So let $a = 1$ and $S = \sum_\chi \chi(n)$. If $n \equiv 1$, all $\varphi(q)$ terms are $1$. If $\gcd(n, q) > 1$, all terms are $0$. In the other cases @thm:anch-count gives a character $\psi$ with $\psi(n) \neq 1$. As $\chi$ runs through all characters, so does $\psi\chi$. Hence $\psi(n) S = S$, and $S = 0$.
:::

For @eq:anch-orthogonality-n multiply two rows of a table of characters. @fig:anch-orthogonality shows this for $q = 7$.

::: figure fig:anch-orthogonality {fig=t3-anch-orthogonality width=0.9}
Left: the table of the six characters modulo $7$ with $\chi_j(3^k) = e(\frac{jk}{6})$. The columns are the powers of $3$, and each cell shows the direction of the value. Right: the products $\chi_1(n) \overline{\chi_3(n)}$ of two rows. The six directions add to $0$.
:::

The second relation is the tool of Chapter 5. For every sequence $c_n$ for which the sums converge absolutely, and for $\gcd(a, q) = 1$,
$$ \sum_{n \equiv a \, (q)} c_n = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_n c_n \chi(n) . $$ {#eq:anch-class-sum}
A question about one class becomes $\varphi(q)$ questions about multiplicative functions. The condition $\gcd(a, q) = 1$ is necessary, since all characters are $0$ at the other classes.

The first relation bounds every sum of consecutive values. For $\chi \neq \chi_0$ the sum over a full period is $0$, so only the last incomplete period counts:
$$ \Big| \sum_{M < n \le M + N} \chi(n) \Big| \le \varphi(q) < q \qquad (\chi \neq \chi_0, \text{ all integers } M \text{ and } N \ge 0). $$ {#eq:anch-trivial-sum}
Section 4.5 replaces $q$ by about $\sqrt q$.

::: check chk:anch-characters
1. How many characters modulo $24$ are there, and what are their possible values?
2. For which $q$ is $\chi_0$ the only character modulo $q$?
3. Find $\sum_\chi \chi(n)^2$ over the characters modulo $5$ for $n = 2$ and $n = 4$.
:::
