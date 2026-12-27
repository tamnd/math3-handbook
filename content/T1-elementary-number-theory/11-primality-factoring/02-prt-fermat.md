---
title: The Fermat test and its failures
---

By Fermat's theorem (@thm:fermat-little), a prime $n$ has $a^{n-1} \equiv 1 \pmod n$ for every $a$ with $1 \leq a \leq n - 1$. So a single base $a$ with $a^{n-1} \not\equiv 1$ proves that $n$ is composite, without finding a factor.

::: algorithm alg:prt-fermat (The Fermat test)
1. given $n \geq 5$ and a count $t$ of rounds
2. repeat $t$ times
3. | choose a random $a$ with $2 \leq a \leq n - 2$
4. | if $a^{n-1} \bmod n \neq 1$, return "composite"
5. return "probably prime"
:::

```go file=examples/T1/primality/primality.go region=fermat
// Fermat reports whether n >= 2 passes the Fermat test to the base a, that
// is, whether a^(n-1) ≡ 1 (mod n). A prime n passes for every a with
// gcd(a, n) = 1. A composite n that passes is a pseudoprime to the base a.
func Fermat(n, a uint64) bool {
    return modarith.PowMod(a, n-1, n) == 1
}
```

The answer "composite" is always right. The answer "probably prime" can be wrong, and the rest of this section shows how.

## Pseudoprimes

::: definition def:prt-pseudoprime (Pseudoprime)
Let $a \geq 2$. A composite number $n$ with $a^{n-1} \equiv 1 \pmod n$ is a **pseudoprime** to the base $a$.
:::

::: lean def:prt-pseudoprime
:::

In 1820 Sarrus noticed that $341 = 11 \cdot 31$ is a pseudoprime to the base 2 [@sarrus1820]. Indeed $2^{10} = 1024 = 3 \cdot 341 + 1$, so $2^{340} = (2^{10})^{34} \equiv 1 \pmod{341}$. The base 3 exposes it, since $3^{340} \equiv 56 \pmod{341}$. Pseudoprimes are rare. Below $10^6$ there are 78498 primes but only 245 pseudoprimes to the base 2, as @fig:prt-pseudoprimes shows.

::: figure fig:prt-pseudoprimes {fig=t1-prt-pseudoprimes width=0.85}
The number of primes, of pseudoprimes to the base 2, and of Carmichael numbers up to $x$, for $10^2 \leq x \leq 10^6$, on logarithmic scales. Up to $10^6$ the counts are 78498, 245 and 43. The first pseudoprime to the base 2 is 341, and there are 22 of them below $10^4$.
:::

If $n$ fails the test for one unit $b$, then it fails for at least half of the units. Indeed, if $a$ is a liar, with $a^{n-1} \equiv 1$, then $(ab)^{n-1} \equiv b^{n-1} \not\equiv 1$. So $a \mapsto ab$ maps the liars one to one into the other units, and there are at most $\varphi(n)/2$ liars. Each round of @alg:prt-fermat would then halve the chance of a wrong answer. The trouble is that some composite numbers have no such $b$.

## Carmichael numbers

::: definition def:prt-carmichael (Carmichael number)
A **Carmichael number** is a composite $n$ such that $a^{n-1} \equiv 1 \pmod n$ for every $a$ with $\gcd(a, n) = 1$.
:::

::: lean def:prt-carmichael
:::

By @def:ord-carmichael, a composite $n$ is a Carmichael number exactly when $\lambda_C(n) \mid n - 1$. Korselt found the following test, **Korselt's criterion**, in 1899, before any example was known [@korselt1899].

::: theorem thm:prt-korselt (Korselt's criterion)
A composite $n$ is a Carmichael number if and only if $n$ is squarefree and $p - 1 \mid n - 1$ for every prime $p \mid n$.
:::

::: proof
By @prop:ord-carmichael-formula, $\lambda_C(n)$ is the least common multiple of the $\lambda_C(p^e)$ over the prime powers $p^e$ that exactly divide $n$. So $\lambda_C(n) \mid n - 1$ exactly when each $\lambda_C(p^e)$ divides $n - 1$.

Let $n$ be even. A composite even $n$ is divisible by 4 or by an odd prime $p$, and then $\lambda_C(4) = 2$, $\lambda_C(2^e) = 2^{e-2}$ for $e \geq 3$, or $\lambda_C(p^e) = p^{e-1}(p - 1)$ is even. So $\lambda_C(n)$ is even and does not divide the odd $n - 1$, and $n$ is not a Carmichael number. Korselt's condition also fails, since $n$ is not squarefree, or $p - 1$ is even and does not divide $n - 1$.

Let $n$ be odd. Each $\lambda_C(p^e) = p^{e-1}(p - 1)$ divides $n - 1$ exactly when $e = 1$ and $p - 1 \mid n - 1$, since $p \mid n$ cannot divide $n - 1$.
:::

::: lean thm:prt-korselt
:::

The number $561 = 3 \cdot 11 \cdot 17$ is squarefree, and $2$, $10$ and $16$ divide $560$. So 561 is a Carmichael number, the least one. Carmichael published it in 1910 [@carmichael1910], and the next are $1105 = 5 \cdot 13 \cdot 17$ and $1729 = 7 \cdot 13 \cdot 19$. Korselt's criterion also shows that a Carmichael number is odd and has at least three prime factors (@exr:prt-carmichael-shape). There are 43 of them below $10^6$. In 1994 Alford, Granville and Pomerance proved that there are infinitely many, and in fact more than $x^{2/7}$ below $x$ for all large $x$ [@alford1994].

For a Carmichael number, the Fermat test answers "composite" only for a base $a$ with $\gcd(a, n) > 1$. If the prime factors of $n$ are large, such bases are rare, and the test nearly always answers "probably prime". The next two sections repair this.

::: check chk:prt-fermat
1. Is 15 a pseudoprime to the base 4? To the base 2?
2. Use Korselt's criterion to decide whether $2821 = 7 \cdot 13 \cdot 31$ is a Carmichael number.
3. Compute $\lambda_C(561)$ and check that it divides 560.
:::
