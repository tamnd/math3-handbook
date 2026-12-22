---
title: Computing primes by classes
---

This section describes the programs behind the tables: a sieve that counts by classes, the record of a race, and the constants $B(q, a)$ to nine digits.

## Counting

The sieve of Chapter 1 works block by block, so it needs little memory. We only add a counter for each class.

::: algorithm alg:anpr-class-count (Primes by classes)
**Input:** integers $x \ge 1$ and $q \ge 1$, and a block length $H$.

1. find the primes up to $\sqrt x$, and set $C(a) = 0$ for $0 \le a < q$
2. for each block $[u, v]$ of length $H$ from 1 to $x$
   | compute $\tau(n)$ for $u \le n \le v$ with @alg:ands-segmented-sieve
   | for each $n$ in the block with $\tau(n) = 2$ add 1 to $C(n \bmod q)$

**Output:** $C(a) = \pi(x; q, a)$ for $0 \le a < q$.
:::

```go file=examples/T3/progressions/count.go region=count
// EachPrime calls f for the primes up to x in increasing order.
func EachPrime(x int, f func(p int)) {
    arith.Blocks(x, 1<<16, func(b *arith.Block) {
        for i, tau := range b.Tau {
            if tau == 2 { // a prime has two divisors
                f(b.Lo + i)
            }
        }
    })
}

// ClassCount returns the counts π(x; q, a) for a = 0, ..., q-1.
func ClassCount(x, q int) []int {
    count := make([]int, q)
    EachPrime(x, func(p int) { count[p%q]++ })
    return count
}
```

The number of steps is $O(x \log\log x)$ for the sieve and does not depend on $q$, and the memory is $O(\sqrt x + H + q)$. A good test is the sum of all $C(a)$ with $\gcd(a, q) = 1$. It must be $\pi(x)$ minus the number of primes $p \le x$ that divide $q$. The value $\pi(x)$ comes from @alg:anpt-prime-count, which does not use a sieve.

## The leader

The race of @sec:anpr-races looks at the counts after each prime. A naive program would store all of them. It is enough to keep the last leader.

::: algorithm alg:anpr-race (All changes of the leader)
**Input:** an integer $x$, a modulus $q$ and a list of classes modulo $q$.

1. set $C(a) = 0$ for each class of the list, and let there be no last leader
2. for each prime $p \le x$ in increasing order, if its class $a$ is in the list
   | add 1 to $C(a)$, and find the greatest count
   | if two classes have the greatest count, note a tie and go to the next prime
   | if one class $b$ has it, add 1 to the number of primes at which $b$ leads
   | if $b$ is not the last leader, write down $(p, b)$, and let $b$ be the last leader

**Output:** the list of the pairs $(p, b)$, the number of primes for each leader, and the number of ties.
:::

```go file=examples/T3/progressions/race.go region=race
r := Race{Primes: map[int]int{}, Count: map[int]int{}}
in := make([]bool, q)
for _, a := range classes {
    in[a] = true
}
last := -1 // the last class that was the only leader
EachPrime(x, func(p int) {
    if !in[p%q] {
        return
    }
    r.Count[p%q]++
    best, first := -1, 0
    for _, a := range classes {
        if n := r.Count[a]; n > first {
            best, first = a, n
        } else if n == first {
            best = -1 // a tie
        }
    }
    if best < 0 {
        r.Ties++
        return
    }
    r.Primes[best]++
    if best != last {
        r.Changes, last = append(r.Changes, Lead{p, best}), best
    }
})
return r
```

For $q = 4$ and $x = 10^6$ the list has 49 entries. It begins with $(3, 3)$, $(26\,861, 1)$, $(26\,879, 3)$, $(616\,841, 1)$ and $(617\,039, 3)$. A pair $(p, b)$ appears only if the leader is a new one. So a tie between two leads of the same class leaves no trace in the list.

## The constants

By @cor:anpr-mertens we could find $B(q, a)$ from the sum over the primes up to $x$. But the error is of the size $\frac{1}{\log x}$ in the bound, and at $x = 10^5$ the true error is still about $3 \cdot 10^{-4}$. As for the constant of Mertens in @prop:ands-mertens-series, values of L-functions at integers are much better.

Let $\chi \ne \chi_0$, and let $s > 1$. The character $\chi^k$ has the value $\chi(p)^k$ at $p$. By @eq:anpr-log-l
$$ \sum_{k = 1}^\infty \frac{\mu(k)}{k} \log L(ks, \chi^k) = \sum_p \sum_{n = 1}^\infty \frac{\chi(p)^n}{n\, p^{ns}} \sum_{k \mid n} \mu(k) = \sum_p \frac{\chi(p)}{p^s} . $$ {#eq:anpr-moebius-log}
The order does not matter, because the double sum converges absolutely, as in the proof of @prop:ands-mertens-series. Now let $s \to 1$. For $k \ge 2$ we have $|\log L(ks, \chi^k)| \le \sum_{n \ge 2} n^{-k} \le 3 \cdot 2^{-k}$, so the terms with $k \ge 2$ converge uniformly. The term with $k = 1$ has a limit by the proof of @prop:anpr-reduction, and we call it $\log L(1, \chi)$. The series $\sum \frac{\chi(p)}{p}$ converges (@exr:anpr-chi-sum), so by @thm:ands-convergence the right side tends to its value. This gives
$$ \sum_p \frac{\chi(p)}{p} = \sum_{k = 1}^\infty \frac{\mu(k)}{k} \log L(k, \chi^k) . $$ {#eq:anpr-prime-sum}

To make the terms smaller, take the primes $p \le y$ out. Their terms $\frac{\chi(p)}{p}$ are added one by one, and $L(k, \chi^k)$ is divided by their Euler factors. The logarithm of the rest is then about $y^{1 - k}$. The program uses $y = 100$ and $k \le 20$.

```go file=examples/T3/progressions/constants.go region=primesum
primes := arith.Primes(y)
mu := arith.SieveBlock(1, kmax, primes).Mu
var sum complex128
for _, p := range primes {
    sum += c.At(p) / complex(float64(p), 0)
}
for k := 1; k <= kmax; k++ {
    if mu[k-1] == 0 {
        continue
    }
    rest := powerL(k, c) // L(k, χ^k) without the factors of the primes up to y
    for _, p := range primes {
        if c.Phase(p) >= 0 {
            u := characters.E(k*c.Phase(p), c.Exponent)
            rest *= 1 - u*complex(math.Pow(float64(p), -float64(k)), 0)
        }
    }
    sum += complex(float64(mu[k-1])/float64(k), 0) * cmplx.Log(rest)
}
return sum
```

The function `powerL` computes $L(k, \chi^k)$ with Hurwitz zeta functions, and `cmplx.Log` takes the logarithm with the imaginary part in $(-\pi, \pi]$. For $k \ge 2$ this is the right one, since the series is smaller than 1. For $k = 1$ it could differ by a multiple of $2\pi i$, and the test compares with a direct sum over the primes.

Now add over the characters. By orthogonality, for $\gcd(a, q) = 1$
$$ B(q, a) = \frac{1}{\varphi(q)} \Big( B - \sum_{p \mid q} \frac1p + \sum_{\chi \ne \chi_0} \overline{\chi(a)} \sum_p \frac{\chi(p)}{p} \Big) . $$ {#eq:anpr-b-formula}
Here $B = 0.2614972128\ldots$ is the constant of Mertens. It belongs to $\chi_0$, since the sum of $\frac1p$ over all $p \nmid q$ is $\log\log x + B - \sum_{p \mid q} \frac1p + O_q(\frac{1}{\log x})$.

| $q$ | $a$ | $B(q, a)$ | $q$ | $a$ | $B(q, a)$ |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | $-0.35689048$ | 5 | 3 | $0.13865040$ |
| 3 | 2 | $0.28505436$ | 5 | 4 | $-0.26441522$ |
| 4 | 1 | $-0.28674206$ | 8 | 1 | $-0.28641774$ |
| 4 | 3 | $0.04823927$ | 8 | 3 | $0.16232335$ |
| 5 | 1 | $-0.20883445$ | 8 | 5 | $-0.00032432$ |
| 5 | 2 | $0.39609648$ | 8 | 7 | $-0.11408408$ |

The least primes of a class have the greatest influence. The class 2 modulo 5 begins with $\frac12$, and it has the greatest constant of the table. As a check, $B(8, 1) + B(8, 5) = B(4, 1)$.

## All values at 1

To find $L(1, \chi)$ for all characters modulo $q$, use @alg:anch-l-value at $s = 1$. Its sums for the numbers $\frac aq$ do not depend on $\chi$. So it is enough to compute $\varphi(q)$ of them, and then each $L(1, \chi)$ is one sum with $\varphi(q)$ terms. For $q = 5$ this gives $0.864806 \pm 0.204153 i$ and $0.430409$. Such a list shows $L(1, \chi) \ne 0$ for one $q$. The proof of @thm:anpr-nonvanishing shows it for all.

::: check chk:anpr-computing
1. Why does @alg:anpr-class-count find the prime 2 in the class 2 for $q = 4$, and why is it not in the race?
2. Check with the table that the sum of all $B(5, a)$ is $B - \frac15$.
3. Write the first three terms of @eq:anpr-prime-sum that are not 0 for $\chi_{-4}$. Which L-functions occur?
:::
