---
title: The Miller-Rabin test
---

Modulo a prime $p$, the only square roots of 1 are $\pm 1$, since $p \mid (x - 1)(x + 1)$ forces $p \mid x - 1$ or $p \mid x + 1$. The Miller-Rabin test looks for another square root of 1 among the powers that Fermat's test computes anyway.

Let $n$ be odd, and write $n - 1 = 2^s d$ with $d$ odd. For a base $a$, each term of the chain
$$
a^d, \ a^{2d}, \ a^{4d}, \ \dots, \ a^{2^s d} = a^{n-1} \pmod n
$$
is the square of the one before. If $n$ is prime, the chain ends in 1 by Fermat's theorem, and either $a^d \equiv 1$ or the term before the first 1 is $-1$ (@exr:prt-chain-prime).

::: definition def:prt-strong-pseudoprime (Strong pseudoprime)
Let $n$ be odd and composite, with $n - 1 = 2^s d$ and $d$ odd, and let $1 \leq a \leq n - 1$. Then $n$ is a **strong pseudoprime** to the base $a$, and $a$ is a strong liar for $n$, if $a^d \equiv 1 \pmod n$ or $a^{2^r d} \equiv -1 \pmod n$ for some $r$ with $0 \leq r < s$.
:::

::: lean def:prt-strong-pseudoprime
:::

The **Miller-Rabin test** checks this for random bases.

::: algorithm alg:prt-miller-rabin (The Miller-Rabin test)
1. given an odd $n \geq 5$ and a count $t$ of rounds
2. write $n - 1 = 2^s d$ with $d$ odd
3. repeat $t$ times
4. | choose a random $a$ with $2 \leq a \leq n - 2$, and let $x = a^d \bmod n$
5. | if $x = 1$ or $x = n - 1$, go on to the next round
6. | repeat $s - 1$ times: replace $x$ with $x^2 \bmod n$, and if $x = n - 1$, go on to the next round
7. | return "composite"
8. return "probably prime"
:::

When the test answers "composite", the chain has reached 1 without passing through $-1$, or it never reached 1. In the first case it has found $x$ with $x^2 \equiv 1$ and $x \not\equiv \pm 1$, so $\gcd(x - 1, n)$ is a proper factor of $n$, as for 561 in @fig:prt-opening. The Go version below uses fixed bases, explained at the end of the section.

```go file=examples/T1/primality/primality.go region=miller-rabin
// Strong reports whether the odd n >= 3 passes the Miller-Rabin test to the
// base a, with 1 <= a < n. Write n - 1 = 2^s d with d odd. Then n passes
// when a^d ≡ 1 or a^(2^r d) ≡ -1 (mod n) for some r < s.
func Strong(n, a uint64) bool {
    d, s := n-1, 0
    for d%2 == 0 {
        d /= 2
        s++
    }
    x := modarith.PowMod(a, d, n)
    if x == 1 || x == n-1 {
        return true
    }
    for r := 1; r < s; r++ {
        x = modarith.MulMod(x, x, n)
        if x == n-1 {
            return true
        }
        if x == 1 {
            return false // a square root of 1 that is not ±1
        }
    }
    return false
}

// bases are the first twelve primes. No composite n < 3.18 × 10^23 passes
// the test to all twelve, so they decide every n < 2^64.
var bases = []uint64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}

// IsPrime reports whether n is prime, for every n < 2^64.
func IsPrime(n uint64) bool {
    if n < 2 {
        return false
    }
    for _, p := range bases {
        if n%p == 0 {
            return n == p
        }
    }
    for _, a := range bases {
        if !Strong(n, a) {
            return false
        }
    }
    return true
}
```

The least strong pseudoprime to the base 2 is $2047 = 23 \cdot 89$. Here $2046 = 2 \cdot 1023$ and $2^{11} = 2048 \equiv 1$, so $2^{1023} = (2^{11})^{93} \equiv 1 \pmod{2047}$. The base 3 exposes it.

## How often the test lies

The argument of @sec:prt-fermat bounds the liars once one unit is known to be honest. For strong liars the honest unit always exists.

::: lemma lem:prt-half (Half of the bases expose a composite)
Let $n$ be odd and composite. Then at most $\varphi(n)/2$ of the units modulo $n$ are strong liars. If $n = p^e$ with $e \geq 2$, then at most $p - 1$ of them are, and $p - 1 \leq (n - 1)/4$.
:::

::: proof
Let $n = p^e$ with $e \geq 2$. A strong liar $a$ has $a^{n-1} \equiv 1$. Write $a \equiv g^i$ for a primitive root $g$ modulo $p^e$ (@thm:ord-which-n), whose order is $\varphi = p^{e-1}(p - 1)$. Then $a^{n-1} \equiv 1$ exactly when $\varphi \mid i(n - 1)$, which holds for $\gcd(n - 1, \varphi)$ values of $i$ in $0 \leq i < \varphi$. Since $p \nmid n - 1$, this is $\gcd(n - 1, p - 1) \leq p - 1$. Also $4(p - 1) \leq (p - 1)(p + 1) \leq n - 1$.

Otherwise $n = n_1 n_2$ with coprime $n_1, n_2 \geq 3$. Since $(-1)^d = -1$, some unit $b$ has $b^{2^j d} \equiv -1$ for some $j < s$; take $j$ as large as possible, and let $m = 2^j d$. Each strong liar $a$ has $a^m \equiv \pm 1$: either $a^d \equiv 1$, or $a^{2^r d} \equiv -1$ with $r \leq j$, and then $a^m$ is a power of $-1$. By @thm:zn-crt-map there is $c$ with $c \equiv b \pmod{n_1}$ and $c \equiv 1 \pmod{n_2}$. Then $c^m \equiv -1 \pmod{n_1}$ and $c^m \equiv 1 \pmod{n_2}$, so $c^m \not\equiv \pm 1 \pmod n$. If $a^m \equiv \pm 1$, then $(ac)^m \equiv \pm c^m \not\equiv \pm 1$. So $a \mapsto ac$ maps the units with $a^m \equiv \pm 1$ one to one into the units without this property, and at most half of the units have it.
:::

The truth is better. Rabin and Monier proved in 1980, independently, that the bound is a quarter [@rabin1980; @monier1980]. The proof counts the solutions of $x^{2^r d} \equiv -1$ modulo each prime power of $n$ with primitive roots, and is in [@crandall2005].

::: theorem thm:prt-miller-rabin (Rabin and Monier)
An odd composite $n$ has at most $(n - 1)/4$ strong liars.
:::

The bound is reached for $n = 9$, whose strong liars are 1 and 8. @fig:prt-liars shows that most composite numbers have far fewer. So $t$ rounds of @alg:prt-miller-rabin answer "probably prime" for a composite $n$ with probability at most $4^{-t}$. The Carmichael number 561 has 10 strong liars, against 80 Euler liars and 320 Fermat liars.

::: figure fig:prt-liars {fig=t1-prt-liars width=0.85}
The share of strong liars among the bases $1 \leq a \leq n - 1$, for the odd composite $n < 2000$. No share exceeds $1/4$, which $n = 9$ reaches. The next largest is $5/21$, for $1891 = 31 \cdot 61$. Three quarters of the numbers have a share below $1/100$. The Carmichael numbers 561, 1105 and 1729 are marked.
:::

## Fixed bases

For $n$ below a known bound, a few fixed bases decide primality. No composite $n < 2047$ is a strong pseudoprime to the base 2, and no composite $n < 341550071728321$ is one to all seven prime bases up to 17 [@jaeschke1993]. Sorenson and Webster showed in 2017 that the twelve prime bases up to 37 decide every $n < 3.18 \times 10^{23}$, and the thirteen up to 41 every $n < 3.31 \times 10^{24}$ [@sorenson2017]. So `IsPrime` above is a proof of primality for all $n < 2^{64}$.

Miller proved in 1976 that if the generalized Riemann hypothesis holds, then the bases up to a constant times $(\log n)^2$ decide primality [@miller1976]. Rabin turned the test into the random algorithm above, which needs no hypothesis but gives no proof [@rabin1980].

::: check chk:prt-miller-rabin
1. Compute the chain for $n = 1105$ and $a = 2$, and use it to find a proper factor of 1105.
2. Check that 1 and 8 are the strong liars for 9.
3. How many rounds of @alg:prt-miller-rabin bring the chance of a wrong answer below $2^{-128}$?
:::
