---
title: Computing exponential sums
---

How many digits of a sum of a million terms $e(n^2\alpha)$ are right?

## Two errors

A `float64` has 53 binary digits. For $n = 10^6$ the number $n^2\alpha$ is about $10^{12}$, so 40 digits are used for the integer part, and only 13 digits remain for the phase. So we reduce modulo 1 before we round. We store $\alpha$ modulo 1 as an integer $A$ with $\frac{A}{2^{64}} \le \alpha < \frac{A + 1}{2^{64}}$. A product of unsigned 64-bit integers is computed modulo $2^{64}$, and this is the reduction modulo 1. So $n^2 A$ has no rounding error, only the error of $A$ times $n^2$. This is at most $n^2 \cdot 2^{-64}$, which is less than $6 \cdot 10^{-8}$ for $n \le 10^6$. For the primes $p \le 10^6$ the error of $p\alpha$ is less than $6 \cdot 10^{-14}$.

The second error comes from the addition. Each of the $N$ additions can lose half a unit in the last place of the partial sum. The program keeps the lost part and adds it at the end.

```go file=examples/T3/exponential/sums.go region=sum
func twoSum(a, b, lost float64) (sum, newLost float64) {
    sum = a + b
    if math.Abs(a) >= math.Abs(b) {
        return sum, lost + ((a - sum) + b)
    }
    return sum, lost + ((b - sum) + a)
}
```

::: algorithm alg:anex-prime-sum (A sum over the primes)
**Input:** an integer $N \ge 2$ and $A = \lfloor 2^{64} \{\alpha\} \rfloor$.

1. Run a sieve in blocks over the integers up to $N$.
2. For each prime $p$ compute $B = pA$ modulo $2^{64}$, and take $y = B \, 2^{-64}$, or $y - 1$ if $y \ge \frac12$.
3. Add $\log p \cdot (\cos 2\pi y + i \sin 2\pi y)$ to the sum, and keep the lost part.

**Output:** the sum of $\log p \; e(p\alpha)$ for $p \le N$.
:::

```go file=examples/T3/exponential/sums.go region=prime-sum
// PrimeSum returns the sum of log p * e(p a) over the primes p <= N.
func PrimeSum(N int, a Angle) complex128 {
    var s Sum
    arith.Blocks(N, 1<<16, func(b *arith.Block) {
        for i := range b.Mu {
            if n := b.Lo + i; b.Omega[i] == 1 && b.Mu[i] == -1 { // n is a prime
                s.Add(complex(b.Lambda[i], 0) * (Angle(n) * a).E())
            }
        }
    })
    return s.Value()
}
```

The function `arith.Blocks` is from Chapter 1.

## Good fractions

The theorems need a fraction $\frac aq$ near $\alpha$, with $q$ in a good range. Euclid's algorithm for $2^{64}$ and $A$ gives the convergents of $\frac{A}{2^{64}}$. For $q < 2^{31}$ they satisfy $|\alpha - \frac aq| \le \frac{1}{q^2}$. The denominators for $\sqrt2$ are $1, 2, 5, 12, 29, 70, 169, 408, 985, \dots$ If the list has a large gap, then there are $N$ without a good $q$.

## The lengths in Vaughan's identity

Here are the sizes of the four sums of @alg:anex-vaughan-split for $\alpha = \frac{\sqrt5 - 1}{2}$ and $N = 10^6$. Their sum has the size 2855.5.

| $U = V$ | first | second | third | fourth |
| --- | --- | --- | --- | --- |
| 30 | 3.6 | 89.3 | 552.8 | 3302.3 |
| 100 | 13.2 | 554.2 | 1991.5 | 1120.9 |
| 251 | 36.8 | 771.9 | 1447.7 | 1616.5 |
| 1000 | 63.3 | 3778.9 | 4120.4 | 0.0 |

Here $251 = \lfloor N^{2/5} \rfloor$ is the choice in the proof of @thm:anex-vinogradov. For $U = V = 1000$ the type II sum is empty, because $mk > UV = N$. Then the two type I sums are longer, and each is larger than the total.

::: check chk:anex-computing
1. How large is the error of $n^2 A$ for $n = 10^8$? Is the method still good enough?
2. Why can one test a program for @alg:anex-vaughan-split without knowing the sum over the primes?
:::
