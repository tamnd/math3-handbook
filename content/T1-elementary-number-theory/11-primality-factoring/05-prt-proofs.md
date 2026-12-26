---
title: Proofs of primality
---

The tests so far prove that a number is composite. To prove that $n$ is prime, it is enough to find a unit of order $n - 1$, since then all of $1, \dots, n - 1$ are units. The orders of Chapter 2 check this when the factors of $n - 1$ are known.

## Lucas and Pocklington

::: theorem thm:prt-lucas (Lucas's test)
Let $n \geq 2$ and let $a$ be an integer with $a^{n-1} \equiv 1 \pmod n$ and $a^{(n-1)/q} \not\equiv 1 \pmod n$ for each prime $q \mid n - 1$. Then $n$ is prime.
:::

::: proof
The first congruence makes $a$ a unit. By @prop:ord-divides its order divides $n - 1$ but none of the $(n - 1)/q$, so it is $n - 1$, as in @prop:ord-test. The order also divides $\varphi(n)$ by @prop:euler-theorem, so $n - 1 \leq \varphi(n)$. Then every $k$ with $1 \leq k \leq n - 1$ is coprime to $n$, and $n$ is prime.
:::

::: lean thm:prt-lucas
:::

This is **Lucas's test**, which Lucas gave in 1876 [@lucas1878]. It needs the prime factors of $n - 1$, and these are known for numbers built to have them, such as $k \cdot 2^m + 1$. A partial factorization is enough.

::: theorem thm:prt-pocklington (Pocklington's test)
Let $n - 1 = FR$ with $F \geq \sqrt n$, where the prime factors of $F$ are known. Suppose that for each prime $q \mid F$ there is $a_q$ with $a_q^{n-1} \equiv 1 \pmod n$ and $\gcd(a_q^{(n-1)/q} - 1, n) = 1$. Then $n$ is prime.
:::

::: proof
Let $p$ be a prime factor of $n$, and let $q^e$ exactly divide $F$. The order of $a_q$ modulo $p$ divides $n - 1$ but not $(n - 1)/q$, since $p \nmid a_q^{(n-1)/q} - 1$. So $q^e$ divides that order, which divides $p - 1$. Hence $F \mid p - 1$, and $p > F \geq \sqrt n$. A composite $n$ has a prime factor $p \leq \sqrt n$ by @prop:pc-trial-division, so $n$ is prime.
:::

Pocklington published the test in 1914 [@pocklington1914]. It proves the primality of a prime $p$ once the factors of about half the digits of $p - 1$ are known.

For the Fermat numbers $F_n = 2^{2^n} + 1$ of @sec:rcp-applications, $F_n - 1$ is a power of 2, and one base is enough.

::: proposition prop:prt-pepin (Pépin's test)
Let $n \geq 1$. Then $F_n$ is prime if and only if $3^{(F_n - 1)/2} \equiv -1 \pmod{F_n}$.
:::

::: proof
@sec:rcp-applications proved the congruence for a prime $F_n$. Conversely, if it holds, then $3^{F_n - 1} \equiv 1$. The only prime factor of $F_n - 1 = 2^{2^n}$ is 2, and $3^{(F_n - 1)/2} \equiv -1 \not\equiv 1$. So $F_n$ is prime by @thm:prt-lucas.
:::

::: lean prop:prt-pepin
:::

Pépin gave the test in 1877 [@pepin1877]. It takes $2^n - 1$ squarings modulo $F_n$. The **Fermat numbers** $F_0, \dots, F_4$ are prime, and no other Fermat prime is known.

## Mersenne numbers

By @prop:arf-mersenne-prime-exponent, $M_p = 2^p - 1$ can be prime only for a prime $p$. Here $M_p + 1$ is a power of 2, and a test of Lucas, put in its final form by Lehmer in 1930, uses this [@lucas1878; @lehmer1930].

::: theorem thm:prt-lucas-lehmer (The Lucas-Lehmer test)
Let $p$ be an odd prime. Let $s_0 = 4$ and $s_{k+1} = s_k^2 - 2$ for $k \geq 0$. Then $M_p$ is prime if and only if $M_p \mid s_{p-2}$.
:::

::: proof
We prove that $M_p \mid s_{p-2}$ makes $M = M_p$ prime. @exr:prt-ll-converse proves the converse. Let $\omega = 2 + \sqrt 3$ and $\bar\omega = 2 - \sqrt 3$, so $\omega \bar\omega = 1$. By induction $s_k = \omega^{2^k} + \bar\omega^{2^k}$, since
$$
\big(\omega^{2^k} + \bar\omega^{2^k}\big)^2 - 2 = \omega^{2^{k+1}} + \bar\omega^{2^{k+1}} + 2(\omega \bar\omega)^{2^k} - 2 .
$$
Suppose that $M$ is composite, and let $q$ be its least prime factor, so $q^2 \leq M$ and $q$ is odd. Let $X$ be the set of $a + b\sqrt 3$ with $a, b \in \mathbb{Z}_q$, multiplied by the rule $(\sqrt 3)^2 = 3$. It is a ring with $q^2$ elements, so at most $q^2 - 1$ of them are units. Since $q \mid s_{p-2}$, in $X$
$$
\omega^{2^{p-2}} = -\bar\omega^{2^{p-2}}, \qquad \text{so} \qquad \omega^{2^{p-1}} = -(\omega \bar\omega)^{2^{p-2}} = -1 .
$$
So $\omega$ is a unit of $X$ with $\omega^{2^p} = 1$ and $\omega^{2^{p-1}} \neq 1$, and its order is $2^p$ by the argument of @prop:ord-divides. Its powers $\omega, \omega^2, \dots, \omega^{2^p}$ are distinct units, so $2^p \leq q^2 - 1 < M = 2^p - 1$, a contradiction.
:::

::: lean thm:prt-lucas-lehmer
:::

::: algorithm alg:prt-lucas-lehmer (The Lucas-Lehmer test)
1. given an odd prime $p$, let $M = 2^p - 1$ and $s = 4$
2. repeat $p - 2$ times: replace $s$ with $(s^2 - 2) \bmod M$
3. return "prime" if $s = 0$, else "composite"
:::

```go file=examples/T1/primality/primality.go region=lucas-lehmer
// LucasLehmer reports whether the Mersenne number M = 2^p - 1 is prime, for
// an odd prime p. It computes s_0 = 4 and s_(k+1) = s_k^2 - 2 modulo M, and
// M is prime exactly when s_(p-2) ≡ 0 (mod M).
func LucasLehmer(p uint) bool {
    two := big.NewInt(2)
    m := new(big.Int).Lsh(big.NewInt(1), p)
    m.Sub(m, big.NewInt(1))
    s := big.NewInt(4)
    for range p - 2 {
        s.Mul(s, s).Sub(s, two).Mod(s, m)
    }
    return s.Sign() == 0
}
```

This is the **Lucas-Lehmer test**. @fig:prt-lucas-lehmer runs it for $p = 7$ and $p = 11$. The test costs $p - 2$ squarings of numbers of $p$ bits, and the reduction modulo $2^p - 1$ is a shift and an addition.

::: figure fig:prt-lucas-lehmer {fig=t1-prt-lucas-lehmer width=0.9}
The Lucas-Lehmer test. Left: the terms $s_0, \dots, s_5 = 4, 14, 67, 42, 111, 0$ modulo $M_7 = 127$, drawn on a circle of 127 residues; $s_5 = 0$, so 127 is prime. Right: the terms $s_0, \dots, s_9$ modulo $M_{11} = 2047 = 23 \cdot 89$, which end in $1736 \neq 0$.
:::

Since 1952, when Robinson found $M_{521}$ with a computer, most record primes have been Mersenne primes found by this test, as @fig:prt-record-primes shows. The Great Internet Mersenne Prime Search has run it since 1996. In October 2024 Luke Durant found $M_{136279841}$, with 41,024,320 digits [@gimps].

::: figure fig:prt-record-primes {fig=t1-prt-record-primes width=0.85}
The number of digits of the largest known prime, from 1952 to 2024, on a logarithmic scale. All records but one are Mersenne primes; the exception is $391581 \cdot 2^{216193} - 1$ of 1989. The records found by GIMPS, from $M_{1398269}$ in November 1996 on, are in the second colour.
:::

## Primality in polynomial time

In 2002 Agrawal, Kayal and Saxena found a test that decides primality with no randomness and no unproved hypothesis [@agrawal2004]. Its count of digit operations is at most a power of the number of digits. It rests on the identity $(x + a)^n \equiv x^n + a$ modulo $n$, which holds for prime $n$, checked modulo $x^r - 1$ for a small $r$. Their test is a landmark of theory, but in practice it is far slower than the tests above.

::: check chk:prt-proofs
1. Prove that 97 is prime by @thm:prt-lucas with $a = 5$, given $5^{48} \equiv 96$ and $5^{32} \equiv 35 \pmod{97}$. Why does $a = 3$ fail, given $3^{48} \equiv 1$?
2. Compute $s_0, \dots, s_3$ modulo $M_5 = 31$, and conclude.
3. How many squarings does Pépin's test need for $F_{20}$?
:::
