---
title: All local fields
---

We have met two families of local fields: $\mathbb{Q}_p$ with its finite extensions, and $\mathbb{F}_q((t))$. There are no others.

::: theorem thm:lcdv-classification (Classification of local fields) {lean="none: Mathlib has local fields, but not their classification"}
Let $K$ be a local field with the residue field $\mathbb{F}_q$ of characteristic $p$.

1. If $K$ has characteristic $0$, then $K$ is a finite extension of $\mathbb{Q}_p$. Its degree is $e_Kf$ with $q = p^f$.
2. If $K$ has positive characteristic, then its characteristic is $p$ and $K \cong \mathbb{F}_q((t))$.

The number $q$ and the characteristic of $K$ determine $K$ up to isomorphism if the characteristic is $p$.
:::

::: proof
Part 1 is @prop:lcdv-over-qp. In part 2 the characteristic of $K$ is that of $k$, so $K$ has equal characteristic, and $k$ is finite and therefore perfect. Now @thm:lcdv-equal-characteristic gives $K \cong k((t))$. The last claim follows from part 2, since a finite field is determined by the number of its elements.
:::

Conversely each $\mathbb{F}_q((t))$ is a local field (@prop:lcmp-laurent-field). Each finite extension of $\mathbb{Q}_p$ is a local field too. For this one must extend the absolute value, and Chapter 5 does it. In characteristic $0$ the pair $(e_K, f)$ does not determine $K$: the fields $\mathbb{Q}_3(\sqrt3)$ and $\mathbb{Q}_3(\sqrt{-3})$ have the same pair $(2, 1)$, and only one of them has an element of order $3$. Chapter 6 shows that there are finitely many fields of each degree.

| | characteristic $0$ | characteristic $p$ |
| --- | --- | --- |
| field | finite extension of $\mathbb{Q}_p$ | $\mathbb{F}_q((t))$ |
| $e_K$ | $\geq 1$ | $\infty$ |
| $p$-th power on high levels | $n \mapsto n + e_K$ | $n \mapsto pn$ |
| $U_K^{(1)}$ as a $\mathbb{Z}_p$-module | $\mu_{p^r} \times \mathbb{Z}_p^d$ | product of countably many $\mathbb{Z}_p$ |
| $K^\times/K^{\times p}$ | finite | infinite |
| logarithm on $U_K^{(1)}$ | yes | no |

Let $e_K$ grow while $q$ is fixed. Then the behavior of the first levels in characteristic $0$ is that of characteristic $p$, by @lem:lcdv-p-power. We can say more. Modulo $p$ we have $(x + y)^{p^n} \equiv x^{p^n} + y^{p^n}$, so $[a + b] \equiv [a] + [b] \pmod p$ by @thm:lcdv-teichmuller. So the digits modulo $p$ form a field, and $\mathcal{O}_K/p\mathcal{O}_K \cong \mathbb{F}_q[t]/(t^{e_K})$. In this sense $\mathbb{F}_q((t))$ is a limit of fields of characteristic $0$. Chapter 10 uses this idea.

## Computing with a finite precision

A computer knows $x \in \mathbb{Z}_p$ modulo $p^N$. The representative $[a]$ is easy: iterate the $p$-th power.

::: algorithm alg:lcdv-teichmuller (Teichmüller digits)
Input: a prime $p$, an integer $x$ and $N \geq 1$. Output: the digits $a_0, \dots, a_{N - 1} \in \{0, \dots, p - 1\}$ with $x \equiv \sum [a_i]p^i \pmod{p^N}$.

1. For an integer $a$ compute $[a]$ modulo $p^N$ as $a^{p^{N - 1}}$, by $N - 1$ powers with the exponent $p$.
2. For $i = 0, \dots, N - 1$ let $a_i$ be the residue of $x$ modulo $p$. Replace $x$ by $(x - [a_i])/p$.

```go file=examples/T5/units/units.go region=teichmuller
// Teichmuller returns the representative [a] in Z_p modulo p^n.
func Teichmuller(a, p int64, n int) *big.Int {
    q := Pow(p, n)
    x := new(big.Int).Mod(big.NewInt(a), q)
    for i := 1; i < n; i++ {
        x.Exp(x, big.NewInt(p), q)
    }
    return x
}

// TeichmullerDigits returns a_0, ..., a_(n-1) with x = sum [a_i] p^i mod p^n.
func TeichmullerDigits(x *big.Int, p int64, n int) []int64 {
    bp, digits := big.NewInt(p), make([]int64, n)
    x = new(big.Int).Mod(x, Pow(p, n))
    for i := range digits {
        digits[i] = new(big.Int).Mod(x, bp).Int64()
        x.Sub(x, Teichmuller(digits[i], p, n-i))
        x.Div(x, bp)
    }
    return digits
}
```
:::

Step 1 is right by part 2 of @thm:lcdv-teichmuller, since $a^{1/p^n} = a$ in $\mathbb{F}_p$. After $i$ steps $x$ is known modulo $p^{N - i}$, and this is enough for the remaining digits.

For the logarithm the denominators cost digits. To know $x^n/n$ modulo $p^N$, we must know $x^n$ modulo $p^{N + v_p(n)}$.

::: algorithm alg:lcdv-log (Logarithm modulo $p^N$)
Input: a prime $p$, an integer $u = 1 + x$ with $p \mid x$, and $N \geq 1$. Output: $\log u$ modulo $p^N$.

1. Let $m = v_p(x)$. If $x = 0$ or $m \geq N$, the output is $0$. Otherwise find the largest $n$ with $nm - v_p(n) < N$, and call it $T$.
2. Let $g$ be the largest integer with $p^g \leq T$. Compute with $N + g$ digits.
3. Add $\pm x^n/n$ for $n \leq T$. For $n = p^ab$ with $p \nmid b$, divide the integer $x^n$ by $p^a$ exactly, and multiply by the inverse of $b$ modulo $p^N$.

```go file=examples/T5/units/units.go region=log
// Log returns log(u) modulo p^n for u = 1 modulo p.
func Log(u *big.Int, p int64, n int) *big.Int {
    x := new(big.Int).Sub(u, big.NewInt(1))
    sum, q := new(big.Int), Pow(p, n)
    if x.Sign() == 0 {
        return sum
    }
    last := LastTerm(Valuation(x, p), p, n)
    guard, power := Pow(p, n+Guard(last, p)), big.NewInt(1)
    for k := 1; k <= last; k++ {
        power.Mul(power, x).Mod(power, guard)
        term := Divide(power, int64(k), p, q)
        if k%2 == 0 {
            term.Neg(term)
        }
        sum.Add(sum, term)
    }
    return sum.Mod(sum, q)
}

// LastTerm returns the largest k with k m - v_p(k) < n, or 0. For k > 2 n + 1
// we have k - log_2(k) >= n, so the search can stop there.
func LastTerm(m int, p int64, n int) (last int) {
    for k := 1; k <= 2*n+1; k++ {
        if k*m-Valuation(big.NewInt(int64(k)), p) < n {
            last = k
        }
    }
    return last
}
```
:::

::: example ex:lcdv-precision (What the denominators cost)
To find $\log 6$ in $\mathbb{Q}_5$ with $N = 100$ digits we need $T = 100$ terms, since the term $n = 100$ has the valuation $98$. The denominators contain at most $5^2$, so $g = 2$, and we work with $102$ digits. In $\mathbb{Q}_2$ with $u = 3$ and $N = 100$ we need $T = 100$ and $g = 6$. @fig:lcdv-precision shows $g$ as a function of $T$. The loss grows like $\log_pT$, so it is small.
:::

::: figure fig:lcdv-precision {fig=t5-lcdv-precision width=0.95}
The number $g$ of extra digits in @alg:lcdv-log against the number $T$ of terms, for $p = 2$ and $p = 5$. A step occurs at each power of $p$.
:::

One more idea saves terms. We have $\log u = p^{-s}\log(u^{p^s})$, and $u^{p^s}$ has a higher level. With $s$ near $\sqrt N$ the number of terms falls from about $N$ to about $\sqrt N$, and we lose $s$ digits.

The exponential needs more care, since $v_p(n!)$ grows like $\frac n{p - 1}$, and not like a logarithm.

::: algorithm alg:lcdv-exp (Exponential modulo $p^N$)
Input: a prime $p$, an integer $x$ with $v_p(x) > \frac1{p - 1}$, and $N \geq 1$. Output: $\exp x$ modulo $p^N$.

1. Let $m = v_p(x)$. If $x = 0$ or $m \geq N$, the output is $1$. Otherwise find the largest $n$ with $nm - \lfloor \frac{n - 1}{p - 1} \rfloor < N$, and call it $T$.
2. Compute the powers $x^n$ with $N + \lfloor \frac T{p - 1} \rfloor + 1$ digits. Keep $n! = p^{l_n}b_n$ as the pair of the exponent $l_n$ and of $b_n$ modulo $p^N$.
3. Add $\frac{x^n}{p^{l_n}} \cdot b_n^{-1}$ for $0 \leq n \leq T$.

```go file=examples/T5/units/units.go region=exp
// Exp returns exp(x) modulo p^n for v_p(x) > 1/(p-1).
func Exp(x *big.Int, p int64, n int) *big.Int {
    if x.Sign() == 0 {
        return big.NewInt(1)
    }
    m, last := Valuation(x, p), 0
    for k := 1; k*m-(k-1)/int(p-1) < n; k++ {
        last = k
    }
    q := Pow(p, n)
    guard := Pow(p, n+last/int(p-1)+1)
    sum, power, fact, lost := big.NewInt(1), big.NewInt(1), big.NewInt(1), 0
    for k := 1; k <= last; k++ {
        power.Mul(power, x).Mod(power, guard)
        r := int64(k)
        for ; r%p == 0; r /= p {
            lost++
        }
        fact.Mul(fact, big.NewInt(r)).Mod(fact, q)
        term := new(big.Int).Quo(power, Pow(p, lost))
        sum.Add(sum, term.Mul(term, new(big.Int).ModInverse(fact, q)))
    }
    return sum.Mod(sum, q)
}
```
:::

By @eq:lcdv-denominators we have $l_n \leq \frac{n - 1}{p - 1}$, so the terms with $n > T$ are divisible by $p^N$, and step 2 keeps enough digits. For $\mathbb{Q}_5$, $x = 5$ and $N = 100$ we get $T = 131$ and $33$ extra digits, where the logarithm needs $2$. The test of the package computes $\exp(\log u)$ and finds $u$ again to $40$ digits.

::: pitfall pit:lcdv-precision (Digits that are not there)
If $u$ is known only modulo $p^N$, then $\log u$ is known only modulo $p^N$, by part 2 of @thm:lcdv-log-exp. For $p = 2$ this needs $N \geq 2$. No larger working precision can give more. The extra digits in step 2 are for the powers $x^n$ of one fixed integer $x$, and not for unknown digits of $u$.
:::

::: check chk:lcdv-classification
1. A local field $K$ has $25$ elements in its residue field, and $5$ is not $0$ in $K$ and has the valuation $3$. What do you know about $K$?
2. Is the completion of $\mathbb{Q}(\sqrt[3]7)$ at a prime over $7$ isomorphic to $\mathbb{F}_7((t))$?
3. How many terms and how many extra digits does @alg:lcdv-log need for $\log 4$ in $\mathbb{Q}_3$ modulo $3^{10}$?
:::
