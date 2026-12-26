---
title: Which moduli have primitive roots
---

@fig:ord-orders-table shows primitive roots modulo 9, 18 and 2, 4, but none modulo 8, 12, 15, 16 and 20. This section explains the pattern. We go from a prime $p$ to its powers $p^k$, then to $2p^k$, and then show that no other modulus has a primitive root.

## From p to its powers

The step from $p$ to $p^k$ rests on one computation with the binomial theorem.

::: proposition prop:ord-lift-step (Raising 1 plus a multiple of a prime power to the power p)
Let $p$ be a prime, $m \geq 1$, and $x = 1 + p^m u$ with $p \nmid u$. If $p$ is odd, or if $p = 2$ and $m \geq 2$, then $x^p = 1 + p^{m+1} u'$ with $p \nmid u'$.
:::

::: proof
By the binomial theorem,
$$
x^p = 1 + p \cdot p^m u + \binom{p}{2} p^{2m} u^2 + \sum_{i=3}^{p} \binom{p}{i} p^{im} u^i.
$$
The second term is $p^{m+1} u$. For odd $p$, $p$ divides $\binom{p}{2}$, so the third term is divisible by $p^{2m+1}$, and $2m + 1 \geq m + 2$. The terms with $i \geq 3$ are divisible by $p^{3m}$, and $3m \geq m + 2$. So $x^p = 1 + p^{m+1}(u + pt)$ for an integer $t$, and $p \nmid u + pt$. For $p = 2$ the sum is $x^2 = 1 + 2^{m+1} u + 2^{2m} u^2 = 1 + 2^{m+1}(u + 2^{m-1} u^2)$, and $u + 2^{m-1} u^2$ is odd when $u$ is odd and $m \geq 2$.
:::

::: proposition prop:ord-lift-prime-power (Primitive roots modulo odd prime powers)
Let $p$ be an odd prime and $g$ a primitive root modulo $p$.

1. If $g^{p-1} \not\equiv 1 \pmod{p^2}$, then $g$ is a primitive root modulo $p^k$ for every $k \geq 1$.
2. If $g^{p-1} \equiv 1 \pmod{p^2}$, then $g + p$ is a primitive root modulo $p$ with $(g + p)^{p-1} \not\equiv 1 \pmod{p^2}$.

So $p^k$ has a primitive root for every $k \geq 1$.
:::

::: proof
1. Write $g^{p-1} = 1 + pu$. Then $p \nmid u$, since $g^{p-1} \not\equiv 1 \pmod{p^2}$. Apply @prop:ord-lift-step $j$ times: $g^{(p-1)p^j} = 1 + p^{j+1} u_j$ with $p \nmid u_j$. Now let $d$ be the order of $g$ modulo $p^k$. From $g^d \equiv 1 \pmod{p^k}$ we get $g^d \equiv 1 \pmod p$, so $p - 1$ divides $d$. Also $d$ divides $\varphi(p^k) = p^{k-1}(p - 1)$. So $d = (p - 1)p^j$ with $j \leq k - 1$. But $g^{(p-1)p^j} \equiv 1 \pmod{p^k}$ needs $j + 1 \geq k$. So $j = k - 1$, and $d = \varphi(p^k)$.
2. By the binomial theorem, $(g + p)^{p-1} \equiv g^{p-1} + (p - 1) g^{p-2} p \equiv 1 - p g^{p-2} \pmod{p^2}$, and $p g^{p-2} \not\equiv 0 \pmod{p^2}$, since $p \nmid g$. The class of $g + p$ modulo $p$ is that of $g$, so it is a primitive root modulo $p$.
:::

::: pitfall pit:ord-lift-fails (A primitive root modulo p may fail modulo p squared)
The case of part 2 happens, but rarely. The number 10 is a primitive root modulo 487, and also $10^{486} \equiv 1 \pmod{487^2}$. So 10 has order 486 modulo $487^2$, not $\varphi(487^2) = 486 \cdot 487$, and $10 + 487 = 497$ is a primitive root modulo every power of 487. For the base 2, the only primes below $10^{15}$ with $2^{p-1} \equiv 1 \pmod{p^2}$ are 1093 and 3511.
:::

For $2p^k$, note that $\varphi(2p^k) = \varphi(p^k)$. Let $g$ be a primitive root modulo $p^k$, and let $h$ be the odd one of $g$ and $g + p^k$. Then $h$ is a unit modulo $2p^k$, and $\operatorname{ord}_{2p^k}(h) = \operatorname{lcm}(\operatorname{ord}_2(h), \operatorname{ord}_{p^k}(h)) = \operatorname{lcm}(1, \varphi(p^k)) = \varphi(2p^k)$. So $h$ is a primitive root modulo $2p^k$. For example 2 is a primitive root modulo 9, so $2 + 9 = 11$ is one modulo 18.

## The powers of 2

Modulo 2 the unit 1 is a primitive root, and modulo 4 the unit 3 is one. From 8 on, no unit is.

::: proposition prop:ord-two-power (The units modulo a power of 2)
Let $k \geq 3$. Every odd $a$ has $a^{2^{k-2}} \equiv 1 \pmod{2^k}$, and 5 has order $2^{k-2}$ modulo $2^k$. Each unit modulo $2^k$ is congruent to exactly one of the numbers $\pm 5^j$ with $0 \leq j < 2^{k-2}$. In particular $2^k$ has no primitive root.
:::

::: proof
For odd $a$, $a^2 - 1 = (a - 1)(a + 1)$ is a product of two consecutive even numbers, so $8 \mid a^2 - 1$. If $x \equiv 1 \pmod{2^m}$ with $m \geq 1$, then $x^2 - 1 = (x - 1)(x + 1)$ and $x + 1$ is even, so $x^2 \equiv 1 \pmod{2^{m+1}}$. Starting from $a^2 \equiv 1 \pmod 8$ and squaring $k - 3$ times gives $a^{2^{k-2}} \equiv 1 \pmod{2^k}$.

Now $5 = 1 + 2^2 \cdot 1$, and @prop:ord-lift-step with $p = 2$ gives $5^{2^j} = 1 + 2^{j+2} u_j$ with $u_j$ odd. So $5^{2^{k-3}} \not\equiv 1 \pmod{2^k}$. The order of 5 divides $2^{k-2}$ and not $2^{k-3}$, so it is $2^{k-2}$.

The $2^{k-2}$ powers $5^j$ with $0 \leq j < 2^{k-2}$ are different by @prop:ord-divides, and all are $\equiv 1 \pmod 4$. Their negatives are different too, and all are $\equiv 3 \pmod 4$. These are $2^{k-1} = \varphi(2^k)$ different units, so they are all the units. The largest order is $2^{k-2} < \varphi(2^k)$.
:::

@fig:ord-power-cycles shows the case $k = 4$. Modulo 16, the powers of 5 are 1, 5, 9, 13, and their negatives 15, 11, 7, 3 give the other units.

::: figure fig:ord-power-cycles {fig=t1-ord-power-cycles width=0.45}
The eight units modulo 16. The powers of 3 (blue) are 1, 3, 9, 11, and the powers of 5 (orange) are 1, 5, 9, 13. Both cycles have length 4, half of $\varphi(16) = 8$, and no unit has order 8.
:::

## The main theorem

::: theorem thm:ord-which-n (Which moduli have primitive roots)
Let $n \geq 2$. There is a primitive root modulo $n$ if and only if $n$ is 2, 4, $p^k$ or $2p^k$, for an odd prime $p$ and $k \geq 1$.
:::

::: proof
For 2 and 4 we have the primitive roots 1 and 3, and for $p^k$ and $2p^k$ we have shown that a primitive root exists. Every other $n \geq 2$ is $2^k$ with $k \geq 3$, which has none by @prop:ord-two-power, or a product $n = m_1 m_2$ with $\gcd(m_1, m_2) = 1$, $m_1 > 2$ and $m_2 > 2$. Indeed, such a split exists when $n$ has two odd prime factors, or when $4 \mid n$ and $n$ has an odd prime factor.

In the second case $\varphi(m_1)$ and $\varphi(m_2)$ are both even, since $\varphi(m)$ is even for every $m > 2$. Let $L = \operatorname{lcm}(\varphi(m_1), \varphi(m_2))$. Both $\varphi(m_i)$ are even, so $L \leq \varphi(m_1)\varphi(m_2)/2 < \varphi(n)$. For each unit $a$ modulo $n$, Euler's theorem gives $a^L \equiv 1$ modulo $m_1$ and modulo $m_2$, so modulo $n$. So every order is at most $L < \varphi(n)$.
:::

::: lean thm:ord-which-n
:::

The moduli up to 20 with no primitive root are 8, 12, 15, 16 and 20, as @fig:ord-orders-table shows. Modulo 15, for example, $L = \operatorname{lcm}(2, 4) = 4$, and every unit has $a^4 \equiv 1$.

::: check chk:ord-which-n
1. Which of 18, 25, 28, 50, 54 and 100 have a primitive root?
2. 2 is a primitive root modulo 3. Is it one modulo 9 and modulo 27?
3. Write 7 modulo 16 in the form $\pm 5^j$.
:::
