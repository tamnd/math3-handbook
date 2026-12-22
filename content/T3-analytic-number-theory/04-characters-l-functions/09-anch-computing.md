---
title: Computing L-functions
---

This section turns three proofs into programs: the list of characters, the values $L(s, \chi)$ and the zeros on the critical line.

## The table of characters

::: algorithm alg:anch-character-table (All characters modulo q)
**Input:** an integer $q \ge 1$.

1. For each odd prime power $P = p^k$ in $q$, find a primitive root $g$ modulo $P$ and store the index of each unit $g^j$. For $P = 4$ use $g = 3$. For $P = 2^k$ with $k \ge 3$ store the two numbers $i$ and $j$ with $n \equiv (-1)^i 5^j$.
2. Let $m_1, \dots, m_r$ be the numbers of values of these indices, and let $m$ be their least common multiple.
3. For each vector $(j_1, \dots, j_r)$ with $0 \le j_i < m_i$ and each $n$ prime to $q$, store $h(n) = \sum_i j_i \operatorname{ind}_i(n) \frac{m}{m_i}$ modulo $m$.

**Output:** $\varphi(q)$ tables with $\chi(n) = e(\frac{h(n)}{m})$, by @eq:anch-index-form.
:::

The program keeps the integers $h(n)$ and not the complex values. So products, conductors and the question whether $\chi$ is real need no rounding. In the listing `Axes(q)` returns one entry for each index, with the table `Ind` modulo the prime power `P`, where $-1$ marks the $n$ that are not prime to $P$.

```go file=examples/T3/characters/characters.go region=all
axes := Axes(q)
m := 1
for _, a := range axes {
    m = m / GCD(m, a.Order) * a.Order
}
roots := make([]complex128, m)
for k := range roots {
    roots[k] = E(k, m)
}
var list []*Character
for i := 0; i < Phi(q); i++ {
    c := &Character{Modulus: q, Exponent: m, Index: make([]int, len(axes)), phase: make([]int, q), roots: roots}
    for r, rest := 0, i; r < len(axes); r++ {
        c.Index[r], rest = rest%axes[r].Order, rest/axes[r].Order
    }
    for n := range c.phase {
        for r, a := range axes {
            if a.Ind[n%a.P] < 0 {
                c.phase[n] = -1
                break
            }
            c.phase[n] = (c.phase[n] + c.Index[r]*a.Ind[n%a.P]*(m/a.Order)) % m
        }
    }
    list = append(list, c)
}
return list
```

The conductor comes from @lem:anch-induced: test the divisors $d$ of $q$ in increasing order until $\chi(n) = 1$ for all units $n \equiv 1$ modulo $d$. For $q \le 100$ the program finds $1816$ primitive characters among $3044$, as @eq:anch-primitive-count says, and $|g(\chi)| = \sqrt q$ for each of them.

## Values

::: algorithm alg:anch-l-value (A value of an L-function with a bound)
**Input:** a character $\chi \neq \chi_0$ modulo $q$, a complex number $s$, and integers $N \ge 0$ and $K \ge 0$ with $\sigma > -2K - 1$.

1. For each $a$ with $1 \le a \le q$ and $\gcd(a, q) = 1$, compute the sum in @eq:anch-hurwitz-em for $\zeta(s, \frac aq)$ and the bound for its error. Use $\frac{x^{1 - s} - 1}{s - 1}$ in place of $\frac{x^{1 - s}}{s - 1}$.
2. Add these sums with the weights $\chi(a)$, and add the bounds.
3. Multiply both results by $q^{-s}$ and by $q^{-\sigma}$.

**Output:** $L(s, \chi)$ and a bound for the error, apart from rounding.
:::

The change in step 1 subtracts $\frac{1}{s - 1}$ from every Hurwitz zeta function. This does not change the result, since $\sum_a \chi(a) = 0$. The new term has the limit $-\log x$ at $s = 1$, so the program works there too.

```go file=examples/T3/characters/lfunc.go region=lvalue
q := c.Modulus
for a := 1; a <= q; a++ {
    if c.Phase(a) >= 0 {
        v, b := Hurwitz(s, float64(a)/float64(q), N, K)
        value += c.At(a) * v
        bound += b
    }
}
p := zeta.Power(float64(q), s)
return p * value, cmplx.Abs(p) * bound
```

The table has $L(1, \chi_{-4}) = \frac\pi4 = 0.785398163397\ldots$ from a few terms.

| $N$ | $K$ | result | bound for the error |
|---|---|---|---|
| $1$ | $1$ | $0.785886766638$ | $1.1 \cdot 10^{-3}$ |
| $2$ | $2$ | $0.785393752140$ | $9.9 \cdot 10^{-6}$ |
| $5$ | $2$ | $0.785398144337$ | $7.5 \cdot 10^{-8}$ |
| $5$ | $5$ | $0.785398163404$ | $1.6 \cdot 10^{-11}$ |

The last row uses $5$ terms for each of two classes. The first $1000$ terms of Leibniz's series give $0.784898$. The cost is about $\varphi(q) (N + K)$ steps, and $N$ must be a little larger than $\frac{|t|}{2}$, as in Section 2.9. For large $q$ this is much work, because each class has its own sum.

## Zeros

On the critical line @eq:anch-xi-reflection says $\xi(\frac12 + it, \chi) = W(\chi) \, \overline{\xi(\frac12 + it, \chi)}$. Choose $w$ with $w^2 = W(\chi)$. Then $|w| = 1$, and $w^{-1} \xi(\frac12 + it, \chi)$ is equal to its conjugate. So it is real. Divide by the absolute value of the factor before $L$ in @eq:anch-xi:
$$ Z(t, \chi) = \frac{w^{-1} \, \xi(\frac12 + it, \chi)}{\big| (\frac q\pi)^{(s + a)/2} \, \Gamma(\frac{s + a}{2}) \big|} , \quad s = \tfrac12 + it , \qquad |Z(t, \chi)| = |L(\tfrac12 + it, \chi)| . $$ {#eq:anch-hardy}
This is a real function, so each change of its sign is a zero of $L(s, \chi)$ on the critical line. In the program `logFactor` is the logarithm of the factor. The number $w$ is one of two roots, so $Z$ is defined up to a sign.

```go file=examples/T3/characters/lfunc.go region=hardy
w := cmplx.Sqrt(RootNumber(c))
return func(t float64) float64 {
    s := complex(0.5, t)
    f := cmplx.Exp(complex(0, imag(logFactor(s, c)))) // the factor of ξ(s, χ), without its absolute value
    return real(f * L(s, c) / w)
}
```

| $D$ | $L(1, \chi_D)$ | $L(\frac12, \chi_D)$ | first zeros $\frac12 + i\gamma$ with $\gamma > 0$ |
|---|---|---|---|
| $-3$ | $0.604600$ | $0.480868$ | $8.039737$, $11.249206$ |
| $-4$ | $0.785398$ | $0.667691$ | $6.020949$, $10.243770$ |
| $5$ | $0.430409$ | $0.231751$ | $6.648453$, $9.831444$ |
| $-163$ | $0.246069$ | $0.068532$ | $0.202901$, $2.368534$, $4.055069$ |

For $\zeta$ the first zero is at $14.13$. A larger modulus brings the zeros down, as the factor $q|t|$ in @eq:anch-factor-size suggests. For $D = -163$ the first zero is far below all others (@fig:anch-real-line). Here a careless search fails. With steps of length $\frac12$ that begin at $t = 1$, or at $-\frac14$, the program misses $0.202901$: in the second case the zeros $\pm 0.202901$ are in the same step, and $Z$ has the same sign at both ends. A search from $t = 0$ finds it. A real character has $Z(t, \chi) = Z(-t, \chi)$, so always begin at $0$, and compute $L(\frac12, \chi)$ first: a small value is a warning.

::: figure fig:anch-real-line {fig=t3-anch-real-line width=0.85}
$L(\sigma, \chi_D)$ for $0 \le \sigma \le 2$ and $D = -4$ (solid), $-3$ (dashed), $5$ (dotted) and $-163$ (dash-dotted). The dots are the values at $\sigma = 1$. No curve reaches $0$ for $\sigma > 0$. The last one stays below $0.25$ from $\frac12$ to $1$.
:::

How do we know that no zero below a height is missed? The number of zeros of $\xi(s, \chi)$ in a rectangle is the number of turns of $\xi(s, \chi)$ around $0$ on the boundary, by @thm:argp-argument-principle. For $\chi_{-4}$ and the rectangle $-\frac12 \le \sigma \le \frac32$, $0 \le t \le 30$ the program counts $10$ turns, and $Z$ has $10$ changes of sign for $0 < t < 30$. So all zeros up to the height $30$ are on the critical line and simple. This is a computation with floating-point numbers and not a proof, because the rounding errors are not bounded. Section 7.7 has a formula for the number of zeros.

::: check chk:anch-computing
1. How many steps does @alg:anch-l-value need for $L(\frac12 + 100i, \chi)$ with $q = 100$, roughly?
2. For complex $\chi$, why must a search for zeros also use negative $t$?
3. Why can the program compare $\chi^2$ with $\chi_0$ exactly, although it uses floating-point numbers for $L(s, \chi)$?
:::
