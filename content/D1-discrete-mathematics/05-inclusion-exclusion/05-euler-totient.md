---
title: Euler's totient function
---

Which fractions $m/12$ with $1 \le m \le 12$ are already in lowest terms? Those with $\gcd(m, 12) = 1$: the numerators 1, 5, 7 and 11. The number of such $m$ is a basic function of number theory, and inclusion and exclusion gives a formula for it.

## The definition

::: definition def:euler-totient (Euler's totient function)
For an integer $n \ge 1$, let $\varphi(n)$ be the number of integers $m$ with $1 \le m \le n$ and $\gcd(m, n) = 1$. The function $\varphi$ is **Euler's totient function**.
:::

So $\varphi(n)$ counts the numbers in $[n]$ that are [[coprime]] to $n$. We have $\varphi(1) = 1$, since $\gcd(1, 1) = 1$, and $\varphi(12) = 4$ from the list above. If $p$ is a prime, each of $1, \dots, p - 1$ is coprime to $p$ and $p$ is not, so $\varphi(p) = p - 1$. The first values are below.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varphi(n)$ | 1 | 1 | 2 | 2 | 4 | 2 | 6 | 4 | 6 | 4 | 10 | 4 |

## The product formula

Recall that a prime is an integer $p \ge 2$ whose only positive divisors are 1 and $p$. We need one fact: if $d \ge 2$, then some prime divides $d$. Indeed, the smallest divisor $q \ge 2$ of $d$ is a prime, since a divisor of $q$ between 2 and $q - 1$ would be a smaller divisor of $d$. F1 Chapter 9 proves more: each $n \ge 2$ is a product of primes in one way only.

::: theorem thm:totient-formula (The product formula)
Let $n \ge 1$, and let $p_1, \dots, p_r$ be the different primes that divide $n$. Then
$$ \varphi(n) = n \prod_{i=1}^{r} \left( 1 - \frac{1}{p_i} \right) . $$ {#eq:ie-totient}
:::

::: proof
Let $U = [n]$, and let $A_i$ be the set of multiples of $p_i$ in $[n]$. First, $m \in [n]$ is coprime to $n$ exactly when it lies in none of the $A_i$. If $p_i \mid m$, then $p_i$ is a common divisor of $m$ and $n$ larger than 1, so $\gcd(m, n) \ne 1$. If $\gcd(m, n) = d \ge 2$, some prime $p$ divides $d$, so $p$ divides $n$ and is one of the $p_i$, and it divides $m$.

Next, for $J \subseteq [r]$ let $d_J = \prod_{i \in J} p_i$, with $d_\varnothing = 1$. An integer divisible by each $p_i$ with $i \in J$ is divisible by $d_J$, by @cor:div-coprime-product applied again and again, since different primes are coprime. So $A_J$ is the set of multiples of $d_J$ in $[n]$. Since $d_J$ divides $n$, there are exactly $n / d_J$ of them. By @thm:inclusion-exclusion,
$$ \varphi(n) = \sum_{J \subseteq [r]} (-1)^{\lvert J \rvert} \frac{n}{d_J} = n \sum_{J \subseteq [r]} \prod_{i \in J} \left( -\frac{1}{p_i} \right) = n \prod_{i=1}^{r} \left( 1 - \frac{1}{p_i} \right) . $$
The last step expands the product: each term of the expansion picks, from each factor $1 - 1/p_i$, either the 1 or the $-1/p_i$, and the set $J$ records the factors where it picks $-1/p_i$.
:::

For $n = 30 = 2 \cdot 3 \cdot 5$ the formula gives $\varphi(30) = 30 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 8$. @fig:ie-totient-sieve shows the same count as a sieve: cross out the multiples of each prime factor, and count what is left.

::: figure fig:ie-totient-sieve {fig=d1-totient-sieve width=0.85}
The numbers 1 to 30 with the multiples of 2, 3 and 5 crossed out, each prime with its own stroke. The eight numbers left, shaded, are the numbers coprime to 30, so $\varphi(30) = 8$. A number with two or three strokes is crossed out more than once, which is why inclusion and exclusion is needed to count the crossed out numbers.
:::

::: example ex:ie-totient-values (Prime powers and others)
If $n = p^a$ with $p$ prime and $a \ge 1$, the only prime factor is $p$, and $\varphi(p^a) = p^a (1 - 1/p) = p^a - p^{a-1}$. A direct count agrees: the numbers in $[p^a]$ that are not coprime to $p^a$ are the multiples of $p$, and there are $p^{a-1}$ of them. So $\varphi(8) = 4$ and $\varphi(81) = 54$. For $n = 100 = 2^2 \cdot 5^2$, $\varphi(100) = 100 \cdot \frac12 \cdot \frac45 = 40$.
:::

The formula depends only on the set of prime factors and on $n$, not on the exponents. It also shows that $\varphi(mn) = \varphi(m) \varphi(n)$ when $\gcd(m, n) = 1$, since then the primes of $mn$ are those of $m$ together with those of $n$, with none in common; @exr:ie-totient-product asks for the details.

## Sieves

The Greek scholar Eratosthenes found the primes up to $n$ by crossing out. Keep 2 and cross out its larger multiples; keep the next number not crossed out, 3, and cross out its multiples; and so on. Each number that survives is a prime, since no smaller prime divides it. The program below does this, and starts the crossing out for $p$ at $p^2$, since a smaller multiple $kp$ with $k < p$ has a prime factor less than $p$ and was crossed out before.

```go file=examples/D1/sieve/sieve.go region=eratosthenes
composite := make([]bool, n+1)
var primes []int
for p := 2; p <= n; p++ {
    if composite[p] {
        continue // a smaller prime divides p
    }
    primes = append(primes, p)
    for m := p * p; m <= n; m += p { // the multiples below p*p are already crossed out
        composite[m] = true
    }
}
return primes
```

The same idea computes $\varphi(m)$ for all $m \le n$ at once, without factoring each $m$. Start with $\varphi(m) = m$ and multiply by $1 - 1/p$ once for each prime $p$ that divides $m$.

::: algorithm alg:totient-sieve (The totient sieve)
Input: an integer $n \ge 1$. Output: $\varphi(m)$ for $1 \le m \le n$.

1. For each $m \le n$ set $t(m) = m$.
2. For $p = 2, 3, \dots, n$: if $t(p) = p$, then for each multiple $m$ of $p$ with $m \le n$, replace $t(m)$ by $t(m) - t(m)/p$.
3. Return $t$.
:::

Why is this correct? Right before $p$ is handled, $t(m) = m \prod (1 - 1/q)$ over the primes $q < p$ that divide $m$, so $t(p) = p$ exactly when no prime below $p$ divides $p$, that is, when $p$ is prime. When a prime $p$ divides $m$, the number $t(m)$ is still divisible by $p$: it equals $(m / \prod q) \prod (q - 1)$, and $p$ divides $m / \prod q$. So $t(m) - t(m)/p = t(m) (1 - 1/p)$ is an integer, and the steps stay exact. At the end each prime factor of $m$ has been used once, and $t(m) = \varphi(m)$ by @eq:ie-totient.

```go file=examples/D1/sieve/sieve.go region=totient
phi := make([]int, n+1)
for m := range phi {
    phi[m] = m
}
for p := 2; p <= n; p++ {
    if phi[p] != p {
        continue // p is not prime: a prime below p has already changed phi[p]
    }
    for m := p; m <= n; m += p {
        phi[m] -= phi[m] / p // multiply phi[m] by (1 - 1/p), exactly
    }
}
return phi
```

The tests check the sieve against a count of the $m$ with $\gcd(m, n) = 1$ for each $n \le 2000$. The example of the package prints the values for $n \le 12$, as in the table above:

```text
[1 1 2 2 4 2 6 4 6 4 10 4]
```

::: check chk:ie-totient
1. Compute $\varphi(36)$, $\varphi(49)$ and $\varphi(210)$.
2. For which $n$ is $\varphi(n)$ odd?
3. How many fractions $m/60$ with $1 \le m \le 60$ are in lowest terms?
:::
