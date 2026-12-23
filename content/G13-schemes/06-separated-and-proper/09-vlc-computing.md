---
title: Finding a limit by machine
---

## A point over a field of series

The criterion for $\mathbb{P}^n$ gives a rule that a program can follow. Let $k((t))$ be the field of formal Laurent series, the fraction field of $k[[t]]$. A point of $\mathbb{P}^n(k((t)))$ is given by $n + 1$ series. By @ex:vlc-projective-space its limit at $t = 0$ needs one division, and then we set $t = 0$. For the program the entries are Laurent polynomials, so they have finitely many terms.

::: algorithm alg:vlc-limit (The limit of a point at t = 0)
*Input:* Laurent polynomials $f_0, \dots, f_n$ over $k$, not all $0$. *Output:* the limit of $(f_0 : \dots : f_n)$ in $\mathbb{P}^n(k)$ at $t = 0$.

1. Let $m$ be the least exponent that has a nonzero coefficient in some $f_i$.
2. Put out the vector of the coefficients of $t^m$ in $f_0, \dots, f_n$.
:::

*Why it is correct.* The vector $t^{-m}(f_0, \dots, f_n)$ gives the same point over $k((t))$. Its entries lie in $k[[t]]$, and at least one of them has a nonzero constant term. So it is unimodular, and it gives the lift over $k[[t]]$. The limit is its value at $t = 0$.

```go file=examples/G13/limits/limits.go region=limit
// Limit returns the limit at t = 0 of the point (f[0] : ... : f[n]). Not all f[i] are 0.
func Limit(f []Laurent) []*big.Rat {
    m := math.MaxInt
    for _, g := range f {
        for e, c := range g {
            if c.Sign() != 0 {
                m = min(m, e)
            }
        }
    }
    p := make([]*big.Rat, len(f))
    for i, g := range f {
        p[i] = new(big.Rat)
        if c, ok := g[m]; ok {
            p[i].Set(c)
        }
    }
    return p
}
```

::: example ex:vlc-limit (A curve in the plane)
The point $(t : t^2 : t^3)$ has $m = 1$ and the limit $(1 : 0 : 0)$. We can see this by hand, since $(t : t^2 : t^3) = (1 : t : t^2)$. At $t = \infty$ we write $s = 1/t$. The same point is $(s^{-1} : s^{-2} : s^{-3})$ with the least exponent $-3$, and the limit is $(0 : 0 : 1)$.
:::

If one entry of the input is a series with infinitely many terms, the program needs only its first nonzero term. But it cannot know from finitely many zero coefficients that a series is $0$. So a program for all series needs a bound for the order as a part of the input.

## A rational point modulo all primes

For a point of $\mathbb{P}^n(\mathbb{Q})$ and a prime $p$ the valuation is $v_p$, and $p$ takes the place of $t$.

::: algorithm alg:vlc-reduce (The reduction of a rational point)
*Input:* rational numbers $a_0, \dots, a_n$, not all $0$, and a prime $p$. *Output:* the reduction of $(a_0 : \dots : a_n)$ in $\mathbb{P}^n(\mathbb{F}_p)$.

1. Let $m$ be the least of the numbers $v_p(a_i)$ for $a_i \ne 0$.
2. If $a_i \ne 0$ and $v_p(a_i) = m$, write $a_i = p^m u/v$ with integers $u$ and $v$ prime to $p$. The entry $i$ of the result is $uv^{-1}$ in $\mathbb{F}_p$.
3. All other entries are $0$.
:::

*Why it is correct.* The vector $p^{-m}(a_0, \dots, a_n)$ is unimodular over $\mathbb{Z}_{(p)}$, so it gives the lift. The entries with $v_p(a_i) > m$ are $0$ modulo $p$.

```go file=examples/G13/limits/limits.go region=reduce
// Reduce returns the reduction modulo the prime p of the point (a[0] : ... : a[n]). Not all a[i] are 0.
func Reduce(a []*big.Rat, p *big.Int) []*big.Int {
    m := math.MaxInt
    for _, x := range a {
        if x.Sign() != 0 {
            m = min(m, Order(x, p))
        }
    }
    r := make([]*big.Int, len(a))
    for i, x := range a {
        r[i] = new(big.Int)
        if x.Sign() != 0 && Order(x, p) == m {
            u, v := unit(x.Num(), p), unit(x.Denom(), p)
            r[i].Mul(u, v.ModInverse(v, p)).Mod(r[i], p)
        }
    }
    return r
}
```

::: example ex:vlc-reduce (One point, two methods)
Let $P = (2/3 : 4/5)$. *With valuations.* The values of the entries at $2$ are $1$ and $2$. So $m = 1$, and $P$ becomes $(1 : 0)$ modulo $2$. At $3$ the values are $-1$ and $0$, and the reduction is $(1 : 0)$. At $5$ they are $0$ and $-1$, and the reduction is $(0 : 1)$. At $7$ both are $0$. We have $3^{-1} = 5$ and $5^{-1} = 3$ in $\mathbb{F}_7$, so the entries are $10 = 3$ and $12 = 5$.

*With a common denominator.* Multiply by $15$ and divide by $2$. This gives $P = (5 : 6)$, and we reduce this vector modulo each prime:

| $p$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
|---|---|---|---|---|---|---|
| $(5 : 6)$ | $(1 : 0)$ | $(2 : 0)$ | $(0 : 1)$ | $(5 : 6)$ | $(5 : 6)$ | $(5 : 6)$ |
| $u = b/a$ | $0$ | $0$ | $\infty$ | $4$ | $10$ | $9$ |

Modulo $7$ the first method has $5/3 = 5 \cdot 5 = 4$, the same value. These are the marked points of @fig:vlc-reduction.
:::

The second method treats all primes at once, because $\mathbb{Z}$ is a principal ideal domain. In a Dedekind domain with nonprincipal ideals there may be no common vector that is unimodular at all primes. The first method still works, one prime at a time, and @prop:vlc-dedekind says that the results fit together.

The tests of the package compare the methods on random points. They also check that the limit does not depend on the coordinates. Let $M(t)$ be a matrix over $k[t]$ whose value $M(0)$ is invertible, and let $f$ be a vector of Laurent polynomials. Then the limit of $M(t)f$ is $M(0)$ times the limit of $f$, because $M(t)$ is an automorphism of $\mathbb{P}^n$ over $k[[t]]$.

::: check chk:vlc-computing
1. Find the limits of $(t + t^2 : 3t : t^{4})$ at $t = 0$ and at $t = \infty$.
2. Reduce $(1/2 : 1/3 : 1/4)$ modulo $2$ and modulo $3$ by both methods.
3. Give a matrix $M(t)$ over $k[t]$ with $\det M \ne 0$ and a point $f$ such that the limit of $M(t)f$ is not $M(0)$ times the limit of $f$.
4. Let $A = \mathbb{Z}[\sqrt{-5}]$. Show that no vector in $A^2$ that gives the point $(2 : 1 + \sqrt{-5})$ is unimodular.
:::
