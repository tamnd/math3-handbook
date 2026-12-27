---
title: Primes and Euclid's lemma
---

Take 12 counters and lay them out in a rectangle. You can do it in several ways: one row of 12, two rows of 6, or three rows of 4. Now take 7 counters. The only rectangle is one row of 7. A number like 7, which makes no rectangle with two or more rows of two or more counters, is a prime.

## Primes

::: definition def:prime (Prime numbers)
A natural number $p$ is **prime** if $p \geq 2$ and the only positive divisors of $p$ are 1 and $p$. A natural number $n \geq 2$ that is not prime is **composite**.
:::

::: lean def:prime
:::

So $n \geq 2$ is composite exactly when $n = ab$ for natural numbers $a$ and $b$ with $1 < a < n$ and $1 < b < n$. If $n$ has a positive divisor $a$ other than 1 and $n$, then $n = ab$, and $b = n / a$ also lies strictly between 1 and $n$.

::: example ex:pc-small-primes (Small primes)
- The primes below 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29.
- 2 is the only even prime: each even number $n > 2$ has the divisor 2 with $1 < 2 < n$.
- $91 = 7 \cdot 13$ is composite, though it looks prime at first.
- 1 is neither prime nor composite. The definition asks for $p \geq 2$.
:::

How do you test whether a number such as 97 is prime? You could try each divisor from 2 to 96. The next proposition shows that you can stop much earlier.

::: proposition prop:pc-trial-division (Trial division)
If $n \geq 2$ is composite, then $n$ has a prime divisor $p$ with $p^2 \leq n$.
:::

::: proof
Write $n = ab$ with $1 < a \leq b < n$. Then $a^2 \leq ab = n$. The number $a \geq 2$ has a prime divisor $p$ (@ex:ind-prime-divisor), and $p \leq a$, so $p^2 \leq a^2 \leq n$. Since $p \mid a$ and $a \mid n$, also $p \mid n$.
:::

::: lean prop:pc-trial-division
:::

For 97, the primes with $p^2 \leq 97$ are 2, 3, 5 and 7, since $11^2 = 121$. None of them divides 97, so 97 is prime. For 91, the test finds $7 \mid 91$ at the fourth try.

## The sieve of Eratosthenes

To list all the primes up to $n$, it is faster to cross out the composite numbers than to test each number. This is the **sieve of Eratosthenes**, which you met in the opening of the chapter.

::: algorithm alg:sieve (The sieve of Eratosthenes)
1. given $n \geq 2$
2. write the numbers $2, 3, \dots, n$, none of them crossed out
3. for $p = 2, 3, \dots, n$
4. | if $p$ is not crossed out, then $p$ is prime; cross out $p^2, p^2 + p, p^2 + 2p, \dots$ up to $n$
5. return the numbers that are not crossed out
:::

::: lean alg:sieve
:::

Why does the crossing out start at $p^2$? A smaller multiple $kp$ with $2 \leq k < p$ has a prime factor less than $p$, so an earlier round has already crossed it out. For the same reason, the rounds with $p^2 > n$ cross out nothing. For $n = 100$ the work ends after $p = 7$, as @fig:sieve-100 shows. The algorithm is correct. A number is crossed out only when it is a multiple $kp$ with $k \geq 2$, so it is composite. Each composite $n$ is crossed out in the round of its least prime factor. In Go:

```go file=examples/F1/sieve/sieve.go region=sieve
// Primes returns the primes p with 2 <= p <= n, in increasing order.
func Primes(n int) []int {
    crossed := make([]bool, n+1)
    var primes []int
    for p := 2; p <= n; p++ {
        if crossed[p] {
            continue
        }
        primes = append(primes, p)
        for m := p * p; m <= n; m += p {
            crossed[m] = true
        }
    }
    return primes
}
```

The same package factors a number by trial division:

```go file=examples/F1/sieve/sieve.go region=factor
// Factor returns the prime factors of n >= 2, in increasing order and with
// repeats: Factor(360) is [2 2 2 3 3 5]. It tries the divisors d with
// d*d <= n, since a number with no such divisor is prime.
func Factor(n int) []int {
    var fs []int
    for d := 2; d*d <= n; d++ {
        for n%d == 0 {
            fs = append(fs, d)
            n /= d
        }
    }
    if n > 1 {
        fs = append(fs, n)
    }
    return fs
}
```

## Euclid's lemma

Here is the property of primes that the rest of the chapter rests on. Start with a number that is not prime. The number 6 divides $4 \cdot 9 = 36$, but 6 divides neither 4 nor 9: the factor 2 of 6 sits in 4, and the factor 3 sits in 9. A prime cannot split in this way.

::: theorem thm:euclid-lemma (Euclid's lemma)
Let $p$ be a prime, and let $a$ and $b$ be integers. If $p \mid ab$, then $p \mid a$ or $p \mid b$.
:::

::: proof
Suppose that $p \mid ab$ and $p \nmid a$. The number $\gcd(p, a)$ is a positive divisor of $p$, so it is 1 or $p$. It is not $p$, because $p \nmid a$. So $\gcd(p, a) = 1$, and @lem:div-coprime-divides gives $p \mid b$.
:::

::: lean thm:euclid-lemma
:::

This is **Euclid's lemma**, Proposition 30 of Book VII of the Elements. The proof is short because Bézout's identity did the work in Chapter 8. A test: $7 \mid 8 \cdot 35$, and 7 divides 35. The lemma says that one of the two factors must be a multiple of 7, and so it is.

Euclid's lemma describes the primes: a number $n \geq 2$ that is not prime fails it. Write $n = ab$ with $1 < a, b < n$. Then $n \mid ab$, but $n \nmid a$ and $n \nmid b$, since $0 < a, b < n$. This is the example of 6, 4 and 9 in general.

The lemma extends to products of more than two factors.

::: corollary cor:pc-euclid-many (Primes and long products)
Let $p$ be a prime. If $p \mid a_1 a_2 \cdots a_k$, then $p \mid a_i$ for some $i$. In particular, if $p$ divides a product of primes $q_1 q_2 \cdots q_k$, then $p = q_i$ for some $i$.
:::

::: proof
By induction on $k$. For $k = 1$ there is nothing to prove. Let $k \geq 1$, and suppose that $p \mid (a_1 \cdots a_k) a_{k+1}$. By @thm:euclid-lemma, $p \mid a_1 \cdots a_k$ or $p \mid a_{k+1}$. In the first case the induction hypothesis gives an $i \leq k$ with $p \mid a_i$. For the second part, $p \mid q_i$ with $q_i$ prime, and $p \geq 2$, so $p = q_i$.
:::

::: lean cor:pc-euclid-many
:::

::: pitfall pit:pc-one-not-prime
Do not count 1 as a prime. The reason is not a whim. If 1 were prime, then $6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3 = 1 \cdot 1 \cdot 2 \cdot 3$ would be three different factorizations into primes, and the uniqueness of @sec:unique-factorization would fail. Note also that the primes of this book are positive. The number $-7$ has the property of Euclid's lemma, but we call it the negative of a prime.
:::

::: check chk:pc-primes
1. Which of 51, 53, 57 and 59 are prime?
2. Which primes must you try to prove that 199 is prime?
3. Find integers $a$ and $b$ with $10 \mid ab$, $10 \nmid a$ and $10 \nmid b$. Why does this not contradict @thm:euclid-lemma?
4. Let $p$ be prime. Prove that if $p \mid a^2$, then $p \mid a$.
:::
