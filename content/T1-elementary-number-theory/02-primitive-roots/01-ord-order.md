---
title: The order of a unit
---

Euler's theorem gives one exponent that sends every unit to 1. For a single unit, a smaller exponent often does the same. Modulo 11, $3^5 \equiv 1$ although $\varphi(11) = 10$, and modulo 12 every unit has $a^2 \equiv 1$.

::: definition def:ord-order (Order modulo n)
Let $n \geq 2$ and $\gcd(a, n) = 1$. The **multiplicative order** of $a$ modulo $n$ is the least integer $k \geq 1$ with $a^k \equiv 1 \pmod n$. We write it $\operatorname{ord}_n(a)$, and we often say the order of $a$.
:::

::: lean def:ord-order
:::

The order exists, since $a^{\varphi(n)} \equiv 1$ by @prop:euler-theorem, so some exponent $k \geq 1$ works. Only units have an order: if $a^k \equiv 1$ with $k \geq 1$, then $a \cdot a^{k-1} \equiv 1$, so $a$ is a unit. The orders modulo 11 are

$$
\begin{array}{c|cccccccccc} a & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline \operatorname{ord}_{11}(a) & 1 & 10 & 5 & 5 & 5 & 10 & 10 & 10 & 5 & 2 \end{array}
$$

Every order here divides 10. This is no accident, and the next result says why.

::: proposition prop:ord-divides (Exponents that give 1)
Let $\gcd(a, n) = 1$ and $d = \operatorname{ord}_n(a)$. Then $a^m \equiv 1 \pmod n$ if and only if $d \mid m$. More generally, $a^i \equiv a^j$ if and only if $i \equiv j \pmod d$. In particular $d$ divides $\varphi(n)$.
:::

::: proof
Divide $m$ by $d$: $m = qd + r$ with $0 \leq r < d$. Then $a^m = (a^d)^q a^r \equiv a^r$. If $a^m \equiv 1$, then $a^r \equiv 1$, and $r = 0$, since $d$ is the least positive exponent that gives 1. So $d \mid m$. Conversely, if $m = qd$, then $a^m = (a^d)^q \equiv 1$. For the second claim, let $i \geq j$ and multiply $a^i \equiv a^j$ by the inverse of $a^j$: it holds exactly when $a^{i-j} \equiv 1$, that is, when $d \mid i - j$. Euler's theorem and the first claim give $d \mid \varphi(n)$.
:::

::: lean prop:ord-divides
:::

So the powers $1, a, a^2, \dots, a^{d-1}$ are $d$ different units, and after them the list repeats with period $d$. On a clock of the units, the powers of $a$ form a closed cycle of length $d$, as in @fig:ord-opening. The proposition also makes large powers easy. Modulo 11, $3^{1000} \equiv 1$, since $5 \mid 1000$.

@fig:ord-orders-table shows the orders for all moduli up to 20. In some rows an order equal to $\varphi(n)$ appears, and in the rows of 8, 12, 15, 16 and 20 it does not. @sec:ord-which-n explains this pattern.

::: figure fig:ord-orders-table {fig=t1-ord-orders-table width=0.95}
The orders modulo $n$ for $n = 2, \dots, 20$. The cell in the row $n$ and the column $a$ holds $\operatorname{ord}_n(a)$, or a dot when $a$ is not a unit. Blue cells have the order $\varphi(n)$. The rows of 8, 12, 15, 16 and 20 (orange) have no blue cell.
:::

How does the order change when we take a power of $a$? A power of a unit of order $d$ has an order that divides $d$. The exact value depends on a greatest common divisor.

::: proposition prop:ord-order-of-power (The order of a power)
Let $\gcd(a, n) = 1$, $d = \operatorname{ord}_n(a)$ and $k \geq 1$. Then
$$
\operatorname{ord}_n(a^k) = \frac{d}{\gcd(k, d)}.
$$
In particular $a^k$ has order $d$ exactly when $\gcd(k, d) = 1$.
:::

::: proof
Let $g = \gcd(k, d)$. By @prop:ord-divides, $(a^k)^m \equiv 1$ exactly when $d \mid km$. Divide by $g$: this holds exactly when $d/g$ divides $(k/g) m$. Since $\gcd(d/g, k/g) = 1$, it holds exactly when $d/g \mid m$, by Euclid's lemma. So the least such $m \geq 1$ is $d/g$.
:::

::: lean prop:ord-order-of-power
:::

Modulo 11, 2 has order 10. So $4 = 2^2$ has order $10/2 = 5$, $10 \equiv 2^5$ has order $10/5 = 2$, and $8 = 2^3$ has order 10, as the table shows. Among the powers $a, a^2, \dots, a^d$, exactly $\varphi(d)$ have the full order $d$, one for each $k \leq d$ coprime to $d$.

Two facts about orders under the Chinese remainder theorem will be useful. Let $\gcd(m, n) = 1$. Then $a^e \equiv 1 \pmod{mn}$ exactly when $a^e \equiv 1$ modulo $m$ and modulo $n$. So by @prop:ord-divides,
$$
\operatorname{ord}_{mn}(a) = \operatorname{lcm}\bigl(\operatorname{ord}_m(a), \operatorname{ord}_n(a)\bigr).
$$
For example $\operatorname{ord}_{77}(2) = \operatorname{lcm}(3, 10) = 30$, since 2 has order 3 modulo 7 and order 10 modulo 11.

::: check chk:ord-order
1. Find $\operatorname{ord}_{13}(3)$ and $\operatorname{ord}_{13}(2)$.
2. The order of 2 modulo 7 is 3. For which $m$ is $2^m \equiv 1 \pmod 7$? Find $2^{100} \bmod 7$.
3. If $\operatorname{ord}_n(a) = 12$, what is the order of $a^8$? Of $a^5$?
:::
