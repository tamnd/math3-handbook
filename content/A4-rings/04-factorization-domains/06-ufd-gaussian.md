---
title: The Gaussian integers
---

The ring $\mathbb{Z}[i]$ of Gaussian integers is Euclidean (@prop:ufd-gaussian-euclidean), so it is a PID (@thm:ufd-euclidean-pid) and a UFD (@thm:ufd-pid-ufd). Its irreducible elements are prime, and they are the Gaussian primes of T1. This section finds them all. The answer depends on the primes of $\mathbb{Z}$ modulo 4, and it gives Fermat's theorem on sums of two squares.

## The prime below a Gaussian prime

Let $\pi$ be a Gaussian prime. The set $(\pi) \cap \mathbb{Z}$ is a prime ideal of $\mathbb{Z}$: it is the preimage of the prime ideal $(\pi)$ under the inclusion of $\mathbb{Z}$ in $\mathbb{Z}[i]$ (@prop:rquo-image-preimage). It contains $N(\pi) = \pi \bar\pi \neq 0$, so it is $p\mathbb{Z}$ for a prime $p$. Then $\pi \mid p$, so $N(\pi) \mid N(p) = p^2$, and $N(\pi)$ is $p$ or $p^2$. So each Gaussian prime divides exactly one prime $p$ of $\mathbb{Z}$, and to find the Gaussian primes we factor each $p$ in $\mathbb{Z}[i]$.

::: proposition prop:ufd-gaussian-mod-p (The Gaussian integers modulo p)
For a prime $p$ of $\mathbb{Z}$,
$$ \mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1) . $$
:::

::: proof
This is the argument of @ex:rquo-two-steps with $p$ in place of $3$. Let $J = (p, x^2 + 1)$ in $\mathbb{Z}[x]$. Since $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$ (@ex:rquo-integer-adjoin), the third isomorphism theorem gives $\mathbb{Z}[x]/J \cong \mathbb{Z}[i]/(p)$. Reduction of the coefficients modulo $p$ gives $\mathbb{Z}[x]/J \cong \mathbb{F}_p[x]/(x^2 + 1)$ in the same way.
:::

::: lean prop:ufd-gaussian-mod-p
:::

So $p$ is a Gaussian prime exactly when $\mathbb{F}_p[x]/(x^2 + 1)$ is a domain (@prop:ufd-prime-ideal). A polynomial of degree 2 over a field is irreducible exactly when it has no root. If $x^2 + 1$ has no root in $\mathbb{F}_p$, the quotient is a field (@prop:rquo-irreducible-maximal). If it has a root $c$, then $(x - c)(x + c) = 0$ in the quotient with both factors nonzero. So $p$ stays prime in $\mathbb{Z}[i]$ exactly when $-1$ is not a square modulo $p$.

::: lemma lem:ufd-minus-one-square (When minus one is a square)
Let $p$ be an odd prime. Then $-1$ is a square modulo $p$ if and only if $p \equiv 1 \pmod 4$.
:::

::: proof
If $a^2 \equiv -1$, then $a^4 \equiv 1$ and $a^2 \not\equiv 1$, so $a$ has order 4 in the group $\mathbb{F}_p^\times$ of order $p - 1$. By Lagrange's theorem $4 \mid p - 1$.

Conversely, let $p = 4m + 1$. Pair each $k$ in $1, \dots, 2m$ with $p - k \equiv -k$. Wilson's theorem (@exr:pc-wilson) gives
$$ -1 \equiv (p - 1)! = \prod_{k=1}^{2m} k (p - k) \equiv \prod_{k=1}^{2m} (-k^2) = (-1)^{2m} \bigl( (2m)! \bigr)^2 . $$
So $a = (2m)!$ has $a^2 \equiv -1 \pmod p$.
:::

::: lean lem:ufd-minus-one-square
:::

For $p = 13$, $m = 3$ and $6! = 720 \equiv 5 \pmod{13}$, and indeed $5^2 = 25 \equiv -1$.

## The theorem

::: theorem thm:ufd-gaussian-primes (The Gaussian primes)
Let $p$ be a prime of $\mathbb{Z}$.

1. If $p = 2$, then $2 = -i(1 + i)^2$, and $1 + i$ is a Gaussian prime.
2. If $p \equiv 3 \pmod 4$, then $p$ is a Gaussian prime.
3. If $p \equiv 1 \pmod 4$, then $p = \pi \bar\pi$ for a Gaussian prime $\pi$ with $N(\pi) = p$, and $\pi$ and $\bar\pi$ are not associates.

Every Gaussian prime is an associate of exactly one of the primes in this list.
:::

::: proof
An element of prime norm is irreducible: if $\pi = \alpha \beta$, then $N(\alpha) N(\beta)$ is prime, so $N(\alpha) = 1$ or $N(\beta) = 1$, and one factor is a unit (@prop:idom-units-norm). This proves part 1, since $N(1 + i) = 2$ and $(1 + i)^2 = 2i$.

Part 2 follows from @lem:ufd-minus-one-square and the remark before it.

For part 3, choose $c$ with $p \mid c^2 + 1 = (c + i)(c - i)$, by the lemma. The prime $p$ divides neither factor, since $(c \pm i)/p$ has the imaginary part $\pm 1/p$. So $p$ is not prime, and in the PID $\mathbb{Z}[i]$ it is not irreducible either. Write $p = \alpha \beta$ with nonunits. Then $N(\alpha) N(\beta) = p^2$ with both norms larger than 1, so $N(\alpha) = p$. Let $\pi = \alpha$. Then $\pi$ is irreducible, $\pi \bar\pi = N(\pi) = p$, and so $\beta = \bar\pi$. If $\bar\pi = u \pi$ with $\pi = a + bi$, a check of the four units gives $a = 0$, $b = 0$ or $a = \pm b$. Then $p = a^2 + b^2$ is a square or even, which is false.

Last, let $\pi$ be any Gaussian prime, and let $p$ be the prime below it. Then $\pi$ divides the factorization of $p$ in the list, so it is an associate of one of its factors, since these are prime. Two primes in the list with the same $p$ and $N(\pi) = p$ are $\pi$ and $\bar\pi$, which are not associates.
:::

::: lean thm:ufd-gaussian-primes
:::

In the language of algebraic number theory, $2$ *ramifies* in $\mathbb{Z}[i]$, a prime $p \equiv 3 \pmod 4$ is *inert*, and a prime $p \equiv 1 \pmod 4$ *splits*. @fig:ufd-split-inert shows the three kinds for $p < 50$, and @fig:ufd-gaussian-primes shows all Gaussian primes of norm at most 400.

::: figure fig:ufd-split-inert {fig=a4-ufd-split-inert width=0.95}
The primes $p < 50$ in three rows. Top row: $p = 2$, which ramifies as $-i(1 + i)^2$. Middle row: the primes $p \equiv 1 \pmod 4$, each over its two factors $a + bi$ and $a - bi$ with $a > b > 0$. Bottom row: the primes $p \equiv 3 \pmod 4$, which stay prime.
:::

::: figure fig:ufd-gaussian-primes {fig=a4-ufd-gaussian-primes width=0.8}
The 316 Gaussian primes of norm at most 400, as dots at the points $(a, b)$ for $a + bi$. The dots on the axes are the associates of the primes $3, 7, 11, 19$ of $\mathbb{Z}$. The picture is symmetric under the quarter turn (multiplication by $i$) and under the reflection in the real axis (conjugation). The circle has radius $20$.
:::

## Sums of two squares

::: theorem thm:ufd-two-squares (Fermat's theorem on sums of two squares)
An odd prime $p$ is a sum of two squares $a^2 + b^2$ if and only if $p \equiv 1 \pmod 4$. Then the pair $\{a^2, b^2\}$ is unique.
:::

::: proof
A square is $0$ or $1$ modulo 4, so $a^2 + b^2 \not\equiv 3 \pmod 4$. If $p \equiv 1 \pmod 4$, write $p = \pi \bar\pi$ as in @thm:ufd-gaussian-primes, and $\pi = a + bi$. Then $p = N(\pi) = a^2 + b^2$.

If also $p = c^2 + d^2$, then $p = (c + di)(c - di)$ is a second factorization into elements of norm $p$, which are prime. By unique factorization, $c + di$ is an associate of $\pi$ or of $\bar\pi$. The eight associates of $\pm a \pm bi$ and $\pm b \pm ai$ all give $\{c^2, d^2\} = \{a^2, b^2\}$.
:::

::: lean thm:ufd-two-squares
:::

The proof gives an algorithm. Find $c$ with $c^2 \equiv -1 \pmod p$. Then $\gcd(p, c + i)$ is a factor of $p$ of norm $p$, since a factor $\pi$ of $p$ divides $c + i$ or $c - i$, and in the second case $\bar\pi$ divides $c + i$. For $p = 13$ and $c = 5$, the Euclidean algorithm gives $13 = 3(5 + i) + (-2 - 3i)$ and $5 + i = (-1 + i)(-2 - 3i)$, so $\gcd(13, 5 + i) = 2 + 3i$ up to a unit, and $13 = 2^2 + 3^2$. @fig:ufd-two-squares shows the result for every prime below 100.

```go file=examples/A4/gaussint/primes.go region=split
x := SqrtMinusOne(p)                     // p divides x^2 + 1 = (x + i)(x - i)
pi := GCD(Int{p, 0}, Int{x, 1}).Normal() // a proper factor of p, of norm p
```

In the code, `x` plays the role of $c$, and `SqrtMinusOne` finds it as a power $g^{(p-1)/4}$ of a number $g$ that is not a square modulo $p$.

::: figure fig:ufd-two-squares {fig=a4-ufd-two-squares width=0.95}
The primes $p < 100$ with $p = 2$ or $p \equiv 1 \pmod 4$. Each is drawn as a square of area $p$ on the hypotenuse of a right triangle with legs $a$ and $b$, where $p = a^2 + b^2$, as in Pythagoras.
:::

## Factoring a Gaussian integer

To factor $z \neq 0$, factor its norm in $\mathbb{Z}$. Each Gaussian prime $\pi \mid z$ divides $N(z)$, so it lies above a prime $p \mid N(z)$. For each such $p$ the theorem lists the Gaussian primes above $p$, and we divide $z$ by each of them as often as we can. What is left is a unit.

::: algorithm alg:ufd-gaussian-factor (Factoring in Z[i])
1. factor $N(z)$ in $\mathbb{Z}$
2. for each prime $p$ that divides $N(z)$
3. | list the Gaussian primes above $p$ by @thm:ufd-gaussian-primes
4. | for each $\pi$ in the list, divide $z$ by $\pi$ while $\pi \mid z$, and record the exponent
5. return the unit $z$ and the recorded primes with their exponents
:::

```go file=examples/A4/gaussint/primes.go region=above
switch {
case p == 2:
    return []Int{{1, 1}} // 2 = -i (1 + i)^2: 2 ramifies
case p%4 == 3:
    return []Int{{p, 0}} // p stays prime, and N(p) = p^2
}
pi := SplitPrime(p) // p = 1 mod 4 splits: p = pi times its conjugate
return []Int{pi, pi.Conj().Normal()}
```

For example, $N(11 + 3i) = 130 = 2 \cdot 5 \cdot 13$, and
$$ 11 + 3i = -i \, (1 + i)(2 + i)(3 + 2i) . $$
The factor above $5$ is $2 + i$, not $2 - i$, and the factor above $13$ is $3 + 2i$, not $2 + 3i$: the division tells which one it is. The tests of the package check that the product of the factors gives back $z$ for every $z = a + bi$ with $|a|, |b| \leq 60$, and that each factor is prime by the definition for small norms.

::: check chk:ufd-gaussian
1. Factor $5$, $7$ and $13$ in $\mathbb{Z}[i]$.
2. Is $4 + i$ a Gaussian prime? Is $6$?
3. Factor $3 + 4i$ in $\mathbb{Z}[i]$.
4. Write $29$ as a sum of two squares, and find the two Gaussian primes above it.
:::
