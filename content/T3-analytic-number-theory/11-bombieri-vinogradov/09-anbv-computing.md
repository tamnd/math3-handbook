---
title: Computing the errors
---

The tables of this chapter need the errors of all classes for all moduli $q \le Q$. One pass over the primes is enough.

## All classes at once

::: algorithm alg:anbv-error-table (Errors for all moduli)
**Input:** the limits $x$ and $Q$.

1. For each $q \le Q$ set up $q$ counters, one for each class modulo $q$, all 0.
2. For each prime $p \le x$ and each $q \le Q$ add 1 to the counter of the class $p \bmod q$ of $q$.
3. For each $q \le Q$ compute the share $s = \frac{\operatorname{li}(x)}{\varphi(q)}$. For each class $a$ prime to $q$ let $e_a$ be its counter minus $s$. Find $\max_a |e_a|$, $\sum_a e_a$ and $\sum_a e_a^2$.

**Output:** the three numbers for each $q \le Q$.
:::

The work is $Q \, \pi(x)$ divisions, and the memory holds $\frac{Q(Q + 1)}{2}$ counters. For $Q = 3200$ these are 5 million. The program exchanges the two loops in Step 2. It stores the primes and treats one $q$ after the other, so it needs the counters of one modulus only. With the weights $\Lambda(n)$ for the prime powers in place of 1 for the primes, the same function gives the errors for $\psi$.

```go file=examples/T3/average/errors.go region=table
// Errors returns the rows of the moduli q = 0, ..., Q. The row 0 is empty.
func Errors(s Sequence, Q int) []Row {
    rows := make([]Row, Q+1)
    for q := 1; q <= Q; q++ {
        sum := make([]float64, q)
        for i, n := range s.N {
            sum[n%uint32(q)] += s.Weight[i]
        }
        share := s.Main / float64(characters.Phi(q))
        for a := 1; a <= q; a++ {
            if characters.GCD(a, q) > 1 {
                continue
            }
            e := sum[a%q] - share
            if math.Abs(e) > rows[q].Largest {
                rows[q].Largest, rows[q].Class = math.Abs(e), a
            }
            rows[q].Total += e
            rows[q].Squares += e * e
        }
    }
    return rows
}
```

The number $\sum_a e_a$ is a test of the program. By the check in @sec:anbv-opening it is $\pi(x) - \operatorname{li}(x) - \omega(q)$ for $q \le x$.

## The measured level

@fig:anbv-sum shows the sum of the largest errors as a function of $Q$. Where does it reach a given share of $\pi(x)$? Let $Q_s$ be the greatest $Q$ for which the sum is at most $s \, \pi(x)$. The number $\frac{\log Q_s}{\log x}$ is a measured level for this $x$ and $s$.

::: figure fig:anbv-sum {fig=t3-anbv-sum width=0.85}
The sum of the largest errors for $q \le Q$, divided by $\pi(x)$. Solid: $x = 10^6$. Dashed: $x = 10^5$. Dotted: $x = 10^4$. The horizontal line is the share $0.1$.
:::

| $x$ | $Q_s$ for $s = 0.05$ | $\frac{\log Q_s}{\log x}$ | $Q_s$ for $s = 0.1$ | $\frac{\log Q_s}{\log x}$ | $Q_s$ for $s = 0.2$ | $\frac{\log Q_s}{\log x}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $10^4$ | 4 | 0.151 | 10 | 0.250 | 28 | 0.362 |
| $10^5$ | 22 | 0.268 | 54 | 0.346 | 125 | 0.419 |
| $10^6$ | 79 | 0.316 | 198 | 0.383 | 482 | 0.447 |
| $10^7$ | 362 | 0.366 | 883 | 0.421 | 2218 | 0.478 |
| $10^8$ | 1634 | 0.402 | 4190 | 0.453 | 11224 | 0.506 |

The measured level grows with $x$. If the sum has the size $\sqrt{xQ}$ up to logarithms, as for random errors, then $Q_s$ is about $x$ divided by a power of $\log x$, and the measured level tends to 1. For $x = 10^8$ and $s = 0.2$ it is already above $\frac12$. No table can prove a level, since a level is a statement about $x \to \infty$.

The last two rows are long runs. In the folder `examples` the command `go test -v ./T3/average -run TestLevel -args -level 10000000` takes about one minute of processor time. The last row needs `go test -v -timeout 3h ./T3/average -run TestLevel -args -level 100000000 -upto 11500`, which takes about 11 minutes of processor time.

## The sum over the divisors

::: algorithm alg:anbv-titchmarsh-sum (The sum of the numbers of divisors of $p - 1$)
**Input:** a limit $x$.

1. Compute $\tau(n)$ for all $n \le x$ in blocks, by a sieve that divides out the primes up to $\sqrt x$.
2. Keep $\tau(n - 1)$ while $n$ goes up. If $\tau(n) = 2$, then $n$ is a prime, and we add $\tau(n - 1)$ to the sum.

**Output:** $\sum_{p \le x} \tau(p - 1)$.
:::

```go file=examples/T3/average/shifted.go region=titchmarsh
// ShiftedDivisors returns the sum of τ(p-1) over the primes p <= x.
func ShiftedDivisors(x int) int {
    sum, before := 0, 0 // before is τ(n-1)
    arith.Blocks(x, 1<<16, func(b *arith.Block) {
        for _, tau := range b.Tau {
            if tau == 2 {
                sum += before
            }
            before = tau
        }
    })
    return sum
}
```

The work is $O(x \log\log x)$. The variable `before` keeps its value from one block to the next. For $x = 20$ the result is 31, as in @sec:anbv-titchmarsh.

::: check chk:anbv-computing
1. How many divisions does @alg:anbv-error-table make for $x = 10^6$ and $Q = 1000$?
2. The class of $p$ modulo $q$ is prime to $q$, except for the primes $p \mid q$. What does the program do with these primes?
:::
