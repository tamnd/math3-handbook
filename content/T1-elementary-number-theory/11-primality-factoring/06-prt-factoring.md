---
title: Factoring
---

A failed Miller-Rabin test proves that $n$ is composite but rarely gives a factor. Finding the factors is a different and much harder problem. Trial division finds a prime factor $p$ after about $p$ divisions, so it is the right first step for small factors. This section gives three methods that do better for special or medium-sized factors, and the idea behind the methods that hold the records.

## Fermat's method

::: proposition prop:prt-fermat-factor (Factors and differences of squares)
Let $n$ be odd.

1. The factorizations $n = ab$ with $a \geq b \geq 1$ correspond one to one to the ways of writing $n = x^2 - y^2$ with $x > y \geq 0$, by $x = (a + b)/2$ and $y = (a - b)/2$.
2. Let $b$ be the largest divisor of $n$ with $b \leq \sqrt n$, and $a = n/b$. The least $x \geq \sqrt n$ with $x^2 - n$ a square is $x = (a + b)/2$, and $x - \sqrt n = (\sqrt a - \sqrt b)^2/2$.
:::

::: proof
1. Since $a$ and $b$ are odd, $x$ and $y$ are integers, and $x^2 - y^2 = ab$. Conversely $n = x^2 - y^2 = (x + y)(x - y)$ gives $a = x + y$ and $b = x - y$.
2. By part 1 the $x$ in question are the $(b' + n/b')/2$ for divisors $b' \leq \sqrt n$, and $b' + n/b'$ decreases as $b'$ grows up to $\sqrt n$. The least is $(a + b)/2$, and $(a + b)/2 - \sqrt n = (a + b)/2 - \sqrt{ab} = (\sqrt a - \sqrt b)^2/2$.
:::

::: algorithm alg:prt-fermat-factor (Fermat's method)
1. given an odd $n \geq 3$, let $x = \lceil \sqrt n \rceil$
2. while $x^2 - n$ is not a square, replace $x$ with $x + 1$
3. let $y = \sqrt{x^2 - n}$, and return $x - y$ and $x + y$
:::

For $n = 8051$, $\lceil \sqrt n \rceil = 90$ and $90^2 - 8051 = 49 = 7^2$, so $8051 = 83 \cdot 97$ at the first step. This is **Fermat's method**. Since $(\sqrt a - \sqrt b)^2 = (a - b)^2/(\sqrt a + \sqrt b)^2 \leq (a - b)^2/(4\sqrt n)$, it succeeds at once when $a - b < 2 n^{1/4}$. So the two primes of an RSA key must not be close.

## Pollard's p - 1 method

A number is **smooth**, or $B$-smooth, if all its prime factors are at most $B$. Many numbers are smooth for a modest $B$, and **Pollard's p - 1 method** of 1974 exploits a prime factor $p$ of $n$ for which $p - 1$ is smooth [@pollard1974].

::: proposition prop:prt-pollard-p-1 (Pollard's p - 1 method)
Let $B \geq 2$ and $L = \operatorname{lcm}(1, 2, \dots, B)$. Let $p$ be a prime factor of $n$ such that every prime power dividing $p - 1$ is at most $B$, and let $p \nmid a$. Then $p \mid \gcd(a^L - 1, n)$.
:::

::: proof
Each prime power $q^e$ that exactly divides $p - 1$ is at most $B$, so it divides $L$. Hence $p - 1 \mid L$, and $a^L \equiv 1 \pmod p$ by @thm:fermat-little.
:::

::: lean prop:prt-pollard-p-1
:::

::: algorithm alg:prt-pollard-p-1 (Pollard's p - 1 method)
1. given $n$ and a bound $B$, let $x = 3$
2. for each prime $q \leq B$: let $q^e$ be the largest power of $q$ with $q^e \leq B$, and replace $x$ with $x^{q^e} \bmod n$
3. let $g = \gcd(x - 1, n)$; return $g$ if $1 < g < n$, else "failure"
:::

The loop computes $x = 3^L \bmod n$. For $F_5 = 4294967297 = 641 \cdot 6700417$, the prime $641$ has $640 = 2^7 \cdot 5$, while $6700416 = 2^7 \cdot 3 \cdot 17449$. With $B = 128$ the method returns 641, and with $B = 100$ it fails, since $2^7 > 100$. The method fails when every $p - 1$ has a large prime factor, as for the safe primes $p = 2q + 1$ with $q$ prime.

## Pollard's rho method

**Pollard's rho method** of 1975 iterates $x \mapsto x^2 + c$ modulo $n$, from $x_0 = 2$ [@pollard1975]. Modulo an unknown prime factor $p$ of $n$, the sequence takes at most $p$ values, so it must repeat, and from then on it is periodic. Its picture is the Greek letter rho, a tail and a cycle. If $x_i \equiv x_j \pmod p$ but $x_i \neq x_j$, then $\gcd(x_i - x_j, n)$ is a proper factor of $n$.

::: proposition prop:prt-rho-birthday (The birthday bound and Floyd's cycle)
1. Let $k$ values be chosen independently and uniformly from a set of $p$ elements. The probability that they are all distinct is at most $e^{-k(k-1)/(2p)}$.
2. Let $x_{i+1} = f(x_i)$ in a finite set, and let $x_t$ be the first term that recurs, with $x_{t+c} = x_t$ for the least $c \geq 1$. Then $x_i = x_{2i}$ for some $i$ with $1 \leq i \leq t + c$.
:::

::: proof
1. The $j$th value avoids the $j - 1$ before it with probability $1 - (j - 1)/p \leq e^{-(j-1)/p}$. Multiply over $j = 2, \dots, k$, and sum $1 + 2 + \dots + (k - 1) = k(k - 1)/2$.
2. From $x_t$ on the sequence has period $c$, so $x_i = x_{2i}$ when $i \geq t$ and $c \mid i$. The least multiple $i$ of $c$ with $i \geq \max(t, 1)$ has $i \leq t + c$.
:::

So if the map behaves like a random one, a repetition modulo $p$ appears after about $\sqrt{2p}$ steps, with probability $1 - e^{-1}$. For the least prime factor $p \leq \sqrt n$ the method takes about $n^{1/4}$ steps, against $\sqrt n$ for trial division. Floyd's idea in part 2 compares $x_i$ with $x_{2i}$, and stores two numbers only.

::: algorithm alg:prt-pollard-rho (Pollard's rho method)
1. given a composite $n$ and $c$, let $x = y = 2$ and $g = 1$
2. while $g = 1$: replace $x$ with $f(x)$ and $y$ with $f(f(y))$, where $f(z) = (z^2 + c) \bmod n$, and let $g = \gcd(|x - y|, n)$
3. return $g$ if $g < n$, else "failure", and then try another $c$
:::

```go file=examples/T1/factor/factor.go region=pollard-rho
// Rho runs Pollard's rho method on a composite n with 4 <= n < 2^63, with
// the map x -> x^2 + c (mod n). Floyd's method moves x one step and y two
// steps at a time, until gcd(x - y, n) > 1. It returns that gcd and whether
// it is a proper factor; if not, try another c.
func Rho(n, c uint64) (uint64, bool) {
    f := func(x uint64) uint64 { return (modarith.MulMod(x, x, n) + c) % n }
    x, y, d := uint64(2), uint64(2), uint64(1)
    for d == 1 {
        x = f(x)
        y = f(f(y))
        d = gcd(max(x, y)-min(x, y), n)
    }
    return d, d != n
}
```

For $n = 8051$ and $c = 1$ the pairs $(x_i, x_{2i})$ are $(5, 26)$, $(26, 7474)$ and $(677, 871)$. The first two gcds are 1, and $\gcd(677 - 871, 8051) = \gcd(194, 8051) = 97$. @fig:prt-rho shows the sequence modulo the two prime factors.

::: figure fig:prt-rho {fig=t1-prt-rho width=0.9}
The sequence $x_{i+1} = x_i^2 + 1$ from $x_0 = 2$, modulo the two prime factors of $8051 = 83 \cdot 97$. Modulo 83 it has the tail $2, 5, 26, 13$ and the cycle $4, 17, 41, 22, 70$. Modulo 97 it has the tail $2$ and the cycle $5, 26, 95$, so $x_3 \equiv x_6 \pmod{97}$, and Floyd's method finds 97 at $i = 3$.
:::

## Sieves

The fastest methods look for $x^2 \equiv y^2 \pmod n$ with $x \not\equiv \pm y$. Then $n$ divides $(x - y)(x + y)$ but neither factor, and $\gcd(x - y, n)$ is a proper factor. For $n = 1649$, $41^2 \equiv 32$ and $43^2 \equiv 200$, and neither is a square, but $32 \cdot 200 = 80^2$. So $(41 \cdot 43)^2 \equiv 80^2$, and $41 \cdot 43 \equiv 114$ gives $\gcd(114 - 80, 1649) = 17$ [@pomerance1996]. The quadratic sieve collects many $x$ near $\sqrt{kn}$ for which $x^2 \bmod n$ is smooth, and finds a product of them that is a square by linear algebra modulo 2 on the exponents. The number field sieve does the same in a ring of algebraic integers.

@fig:prt-factoring-records shows the challenge numbers of RSA Laboratories as they fell. RSA-250, with 250 digits, was factored by the number field sieve in February 2020 by Boudot, Gaudry, Guillevic, Heninger, Thomé and Zimmermann [@boudot2020].

::: figure fig:prt-factoring-records {fig=t1-prt-factoring-records width=0.85}
The RSA challenge numbers by the year they were factored, from RSA-100 in 1991 to RSA-250 in 2020. Each record for the number of digits is joined to the next by a staircase. The others are drawn lighter.
:::

::: check chk:prt-factoring
1. Factor 5959 by Fermat's method. How many values of $x$ does it try?
2. Explain why @alg:prt-pollard-p-1 with $B = 10$ returns 61 for $n = 4087 = 61 \cdot 67$.
3. Continue the sequence of @fig:prt-rho modulo 83, and find the least $i \geq 1$ with $x_i \equiv x_{2i} \pmod{83}$.
:::
