---
title: Quadratic congruences modulo n
---

This section solves $a x^2 + b x + c \equiv 0$ modulo any $n$. The Chinese remainder theorem reduces the problem to prime powers, as in @prop:zn-root-count, and completing the square reduces it to $x^2 \equiv d$.

## Completing the square

Let $p$ be an odd prime and $p \nmid a$. Multiply the congruence by the unit $4a$:
$$
4a(a x^2 + b x + c) = (2 a x + b)^2 - (b^2 - 4ac).
$$
So $a x^2 + b x + c \equiv 0 \pmod p$ exactly when $y = 2ax + b$ satisfies $y^2 \equiv D$, with the discriminant $D = b^2 - 4ac$. Each $y$ gives one $x$, since $2a$ is a unit. So the number of solutions is $1 + \left(\frac{D}{p}\right)$, as for real quadratic equations with the sign of $D$.

For example, $x^2 + x + 1 \equiv 0 \pmod 7$ has $D = -3 \equiv 4 = 2^2$. Then $2x + 1 \equiv \pm 2$, so $x \equiv 4$ or $x \equiv 2$, and indeed $4^2 + 4 + 1 = 21$ and $2^2 + 2 + 1 = 7$. The congruence $3x^2 + 5x + 1 \equiv 0 \pmod 7$ has $D = 13 \equiv -1$, a nonresidue modulo 7, so it has no solution.

The formula needs $p$ odd, since it divides by 2. Modulo 2, test $x = 0$ and $x = 1$.

## Odd prime powers

Let $p$ be an odd prime and $p \nmid d$. A root of $x^2 \equiv d \pmod p$ lifts to $p^k$ by Hensel's lemma (@thm:zn-hensel), since the derivative $2x$ is not $\equiv 0$ modulo $p$. So $x^2 \equiv d \pmod{p^k}$ has exactly two solutions if $\left(\frac{d}{p}\right) = 1$ and none if $\left(\frac{d}{p}\right) = -1$.

For example, $x^2 \equiv -1 \pmod{25}$. Modulo 5, $x \equiv 2$. Put $x = 2 + 5t$: then $x^2 = 4 + 20t + 25t^2 \equiv -1 \pmod{25}$ means $5 + 20t \equiv 0$, that is, $1 + 4t \equiv 0 \pmod 5$, and $t \equiv 1$. So $x = 7$, and $49 \equiv -1 \pmod{25}$. The other root is $-7 \equiv 18$.

## Powers of 2

Modulo powers of 2, Hensel's lemma does not apply, since the derivative $2x$ is even. The answer depends on the class of $d$ modulo 8.

::: proposition prop:qres-mod-2k (Odd squares modulo powers of 2)
Let $d$ be odd and $k \geq 1$.

1. For $k = 1$, $x^2 \equiv d \pmod 2$ always has the one solution $x \equiv 1$.
2. For $k = 2$, it has two solutions if $d \equiv 1 \pmod 4$ and none otherwise.
3. For $k \geq 3$, it has four solutions if $d \equiv 1 \pmod 8$ and none otherwise.
:::

::: proof
Parts 1 and 2 are checked by hand: modulo 4 the odd squares are $1^2 \equiv 3^2 \equiv 1$. For part 3, let $x$ be odd. Then $x^2 - 1 = (x - 1)(x + 1)$ is a product of two consecutive even numbers, one of them divisible by 4, so $8 \mid x^2 - 1$. Hence a solution needs $d \equiv 1 \pmod 8$.

Now let $d \equiv 1 \pmod 8$. We show by induction on $k \geq 3$ that a solution exists. For $k = 3$, take $x = 1$. Let $x^2 = d + 2^k m$ with $x$ odd. If $m$ is even, $x$ is a solution modulo $2^{k+1}$. If $m$ is odd, put $y = x + 2^{k-1}$:
$$
y^2 = x^2 + 2^k x + 2^{2k-2} \equiv d + 2^k (m + x) \pmod{2^{k+1}},
$$
since $2k - 2 \geq k + 1$. Here $m + x$ is even, so $y^2 \equiv d \pmod{2^{k+1}}$.

To count the solutions, note that the odd $d \equiv 1 \pmod 8$ are $2^{k-3}$ of the $2^{k-1}$ units modulo $2^k$, and each is a square. If $y^2 \equiv d$, the solutions of $x^2 \equiv d$ are the $x = y u$ with $u^2 \equiv 1$. So all squares have the same number of roots, and this number is $2^{k-1}/2^{k-3} = 4$.
:::

The four square roots of 1 modulo $2^k$, $k \geq 3$, are $\pm 1$ and $\pm 1 + 2^{k-1}$. This agrees with @prop:ord-two-power: the units are $\pm 5^j$, and the squares are the $5^{2j}$. @fig:qres-mod-2k shows the case $2^5 = 32$.

::: figure fig:qres-mod-2k {fig=t1-qres-mod-2k width=0.95}
The squares of the odd numbers modulo 32. All sixteen arrows end at 1, 9, 17 or 25, the classes $\equiv 1 \pmod 8$, and each of these receives four arrows.
:::

## Any modulus

The Chinese remainder theorem combines the prime powers.

::: proposition prop:qres-mod-n-count (Square roots modulo n)
Let $n = 2^e p_1^{e_1} \cdots p_r^{e_r}$ with $p_1, \dots, p_r$ different odd primes and $e_i \geq 1$, and let $d$ be a unit modulo $n$. The number of solutions of $x^2 \equiv d \pmod n$ is
$$
N_2 \cdot \prod_{i=1}^{r} \Bigl( 1 + \left(\frac{d}{p_i}\right) \Bigr),
$$
where $N_2 = 1$ for $e \leq 1$, $N_2 = 2$ or $0$ for $e = 2$, and $N_2 = 4$ or $0$ for $e \geq 3$, as in @prop:qres-mod-2k.
:::

::: proof
By @prop:zn-root-count, the number of solutions modulo $n$ is the product of the numbers modulo $2^e$ and modulo each $p_i^{e_i}$. Modulo $p_i^{e_i}$ it is $1 + \left(\frac{d}{p_i}\right)$, as shown above with Hensel's lemma.
:::

So $x^2 \equiv d \pmod n$ is solvable exactly when $d$ is a residue modulo each odd prime of $n$ and $d$ has the right class modulo 4 or 8. Then the number of roots is a power of 2. For $n = 77$ and $d = 15$: $15 \equiv 1 \pmod 7$ and $15 \equiv 4 \pmod{11}$ are residues, so there are four roots. They have $x \equiv \pm 1 \pmod 7$ and $x \equiv \pm 2 \pmod{11}$, which gives $x = 13, 20, 57, 64$. Indeed $13^2 = 169 = 2 \cdot 77 + 15$.

Modulo $n = pq$ with two large primes, a program that knows $p$ and $q$ finds the four roots with the Tonelli-Shanks algorithm and the Chinese remainder theorem. Without the factors, no fast method is known. In fact, two roots $x$ and $y$ with $y \not\equiv \pm x$ give the factor $\gcd(x - y, n)$, since $n \mid (x - y)(x + y)$. For $n = 77$, $\gcd(57 - 13, 77) = 11$. So computing square roots modulo $n$ is as hard as factoring $n$. Rabin's cryptosystem rests on this, and Chapter 11 uses it.

::: check chk:qres-mod-n
1. How many solutions does $x^2 + 3x + 1 \equiv 0 \pmod{11}$ have?
2. Which of 17, 21, 25 are squares modulo 32?
3. How many solutions does $x^2 \equiv 1 \pmod{120}$ have?
:::
