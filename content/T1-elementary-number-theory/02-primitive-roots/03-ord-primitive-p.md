---
title: Primitive roots modulo a prime
---

A unit whose powers give every unit is the most useful kind. This section shows that every prime has one, and gives a fast test and a program to find one.

::: definition def:ord-primitive-root (Primitive root)
Let $n \geq 2$. An integer $g$ with $\gcd(g, n) = 1$ is a **primitive root** modulo $n$ if $\operatorname{ord}_n(g) = \varphi(n)$.
:::

::: lean def:ord-primitive-root
:::

If $g$ is a primitive root modulo $n$, then the $\varphi(n)$ powers $1, g, \dots, g^{\varphi(n)-1}$ are different units by @prop:ord-divides. There are only $\varphi(n)$ units, so every unit is a power of $g$. Modulo 11, 2 is a primitive root, and 3 is not.

::: theorem thm:ord-primitive-p (Primitive roots modulo a prime)
Every prime $p$ has a primitive root. There are exactly $\varphi(p - 1)$ primitive roots modulo $p$ among $1, \dots, p - 1$. If $g$ is one of them, the others are the powers $g^k$ with $1 \leq k < p - 1$ and $\gcd(k, p - 1) = 1$.
:::

::: proof
Take $d = p - 1$ in @prop:ord-count-of-order-d: there are $\varphi(p - 1) \geq 1$ units of order $p - 1$. Each unit is a power $g^k$ with $0 \leq k < p - 1$, and by @prop:ord-order-of-power it has order $p - 1$ exactly when $\gcd(k, p - 1) = 1$.
:::

::: lean thm:ord-primitive-p
:::

Modulo 11 there are $\varphi(10) = 4$ primitive roots: $2$, $2^3 = 8$, $2^7 \equiv 7$ and $2^9 \equiv 6$. Modulo 13 there are $\varphi(12) = 4$ of them: 2, 6, 7 and 11. The proof does not tell us how to find one. It counts them, and the count shows that they are common. They make up the fraction $\varphi(p - 1)/(p - 1)$ of all units, which is at least a quarter when $p - 1$ has only the prime factors 2 and 3.

## A test for primitive roots

To check that $g$ is a primitive root by computing all its powers takes $p - 2$ multiplications. A few powers are enough.

::: proposition prop:ord-test (A test for primitive roots)
Let $n \geq 2$ and $\gcd(g, n) = 1$. Then $g$ is a primitive root modulo $n$ if and only if
$$
g^{\varphi(n)/q} \not\equiv 1 \pmod n
$$
for each prime $q$ that divides $\varphi(n)$.
:::

::: proof
Let $d = \operatorname{ord}_n(g)$, a divisor of $\varphi(n)$. If $d = \varphi(n)$, then $d$ does not divide $\varphi(n)/q$, so $g^{\varphi(n)/q} \not\equiv 1$ by @prop:ord-divides. If $d < \varphi(n)$, then $\varphi(n)/d > 1$ has a prime factor $q$. This $q$ divides $\varphi(n)$, and $d$ divides $\varphi(n)/q$, so $g^{\varphi(n)/q} \equiv 1$.
:::

::: example ex:ord-test-41 (The least primitive root modulo 41)
Here $p - 1 = 40 = 2^3 \cdot 5$, so we test the exponents $40/2 = 20$ and $40/5 = 8$. Since $2^{10} = 1024 = 25 \cdot 41 - 1$, we get $2^{20} \equiv 1$, and 2 fails. Since $3^4 = 81 \equiv -1$, we get $3^8 \equiv 1$, and 3 fails. The square $4 = 2^2$ fails too, as $4^{20} = 2^{40}$. For 5, $5^4 = 625 \equiv 10$ and $5^{20} = (5^4)^5 \equiv 10^5 \equiv 1$, and 5 fails. For 6, $6^2 \equiv -5$, $6^4 \equiv 25$, $6^8 \equiv 625 \equiv 10$ and $6^{20} = (6^4)^5 \equiv 25^5 \equiv -1$. So 6 is the least primitive root modulo 41.
:::

The test needs the prime factors of $\varphi(n)$. For a prime $p$ with hundreds of digits, factoring $p - 1$ can be hard. This is why programs that need a primitive root often choose $p$ with $p - 1 = 2q$ for a prime $q$. Then $g$ is a primitive root exactly when $g^2 \not\equiv 1$ and $g^q \not\equiv 1$.

## Two algorithms

The same idea computes the order of any unit. Start from $k = \varphi(n)$. For each prime $q$ of $\varphi(n)$, divide $k$ by $q$ as long as $q \mid k$ and $a^{k/q} \equiv 1$.

::: algorithm alg:ord-order (The order from the factors of phi(n))
1. given $n \geq 2$, a unit $a$, and the primes $q_1, \dots, q_r$ that divide $\varphi(n)$
2. let $k = \varphi(n)$
3. for $i = 1$ to $r$
4. | while $q_i \mid k$ and $a^{k/q_i} \equiv 1 \pmod n$
5. | | replace $k$ with $k/q_i$
6. return $k$, which is $\operatorname{ord}_n(a)$
:::

At each step $a^k \equiv 1$, so the order divides $k$. When the loop for $q_i$ ends, the exponent of $q_i$ in $k$ equals its exponent in the order, and the later steps do not change it. So the result is the order. The Go function `Order` of the package `modarith` follows the algorithm, with $\varphi(n)$ and its primes from trial division.

```go file=examples/T1/modarith/order.go region=order
    k := Phi(n) // a^k ≡ 1 by Euler's theorem
    qs, _ := Factor(k)
    for _, q := range qs {
        for k%q == 0 && PowMod(a, k/q, n) == 1 {
            k /= q // a^(k/q) ≡ 1 too, so the order divides k/q
        }
    }
    return k, true
```

To find the least primitive root modulo $p$, try $g = 2, 3, \dots$ with the test of @prop:ord-test.

::: algorithm alg:ord-primitive-root (The least primitive root modulo p)
1. given an odd prime $p$ and the primes $q_1, \dots, q_r$ that divide $p - 1$
2. for $g = 2, 3, \dots$
3. | if $g^{(p-1)/q_i} \not\equiv 1 \pmod p$ for $i = 1, \dots, r$, return $g$
:::

```go file=examples/T1/modarith/order.go region=primroot
    qs, _ := Factor(p - 1)
    for g := uint64(2); ; g++ {
        ok := true
        for _, q := range qs {
            if PowMod(g, (p-1)/q, p) == 1 {
                ok = false // the order of g divides (p-1)/q
                break
            }
        }
        if ok {
            return g
        }
    }
```

The loop ends, by @thm:ord-primitive-p. The least primitive roots of the primes below 100 are

$$
\begin{array}{c|ccccccccccccc} p & 3 & 5 & 7 & 11 & 13 & 17 & 19 & 23 & 29 & 31 & 37 & 41 & 43 \\ g & 2 & 2 & 3 & 2 & 2 & 3 & 2 & 5 & 2 & 3 & 2 & 6 & 3 \\ \hline p & 47 & 53 & 59 & 61 & 67 & 71 & 73 & 79 & 83 & 89 & 97 & & \\ g & 5 & 2 & 2 & 2 & 2 & 7 & 5 & 3 & 2 & 3 & 5 & & \end{array}
$$

@fig:ord-least-root plots the least primitive root of every prime below 1000. It is usually small, and the largest value in this range is 21, for $p = 409$. No formula for it is known, and no refereed proof is known as of December 2026 that it is less than a fixed power of $\log p$ for all odd $p$.

::: figure fig:ord-least-root {fig=t1-ord-least-root width=0.95}
The least primitive root $g(p)$ of each prime $p < 1000$. Most values are 2, 3, 5 or 6. The largest is $g(409) = 21$ (orange).
:::

::: check chk:ord-primitive-p
1. Find all primitive roots modulo 7.
2. Use @prop:ord-test to show that 2 is a primitive root modulo 29.
3. Given that 3 is a primitive root modulo 17, list all primitive roots modulo 17.
:::
