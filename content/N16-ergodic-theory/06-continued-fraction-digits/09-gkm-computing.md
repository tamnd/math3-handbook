---
title: Computing digits and laws
---

By @thm:gkm-lochs a floating point number with $16$ decimals fixes only about $16$ digits. So we compute with whole numbers, and with an interval in place of a point.

Suppose that $x$ is irrational and $\frac uv < x < \frac wz$. Then $\frac zw < \frac1x < \frac vu$. So $a_1(x)$ is at least $\lfloor \frac zw \rfloor$ and at most $\lceil \frac vu \rceil - 1$. If the two bounds are the same number $k$, the digit is certain, and $Gx$ is between $\frac zw - k$ and $\frac vu - k$.

::: algorithm alg:gkm-digits (The digits that are certain)
Input: integers $0 \le a < d$. Output: all digits that the irrational $x$ with $\frac ad < x < \frac{a+1}{d}$ have in common.

1. Put $(u, v) = (a, d)$ and $(w, z) = (a + 1, d)$.
2. If $u = 0$, stop. Let $k = \lfloor z / w \rfloor$ and $l = \lfloor (v - 1) / u \rfloor$. If $k \ne l$, stop.
3. Output $k$. Replace $(u, v)$ by $(z - k w, w)$ and $(w, z)$ by $(v - k u, u)$, both at the same time. Go to 2.
:::

```go file=examples/N16/gauss/gauss.go region=digits
// Digits returns the digits that all irrational x with a/d < x < (a+1)/d have
// in common, for 0 <= a < d.
func Digits(a, d *big.Int) []int64 {
    one := big.NewInt(1)
    u, v := new(big.Int).Set(a), new(big.Int).Set(d) // lower end u/v
    w, z := new(big.Int).Add(a, one), new(big.Int).Set(d)
    var out []int64
    for u.Sign() > 0 {
        k := new(big.Int).Div(z, w)
        l := new(big.Int).Sub(v, one)
        if l.Div(l, u); k.Cmp(l) != 0 {
            break
        }
        out = append(out, k.Int64())
        z.Sub(z, new(big.Int).Mul(k, w)) // 1/(w/z) - k = z/w
        v.Sub(v, new(big.Int).Mul(k, u)) // 1/(u/v) - k = v/u
        u, v, w, z = z, w, v, u
    }
    return out
}
```

For $\pi$ we take $d = 10^n$ and the first $n$ decimals after the point.

| decimals $n$ | $5$ | $10$ | $20$ | $50$ | $100$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| certain digits | 1 | 6 | 18 | 42 | 96 | 968 |

With $5$ decimals we know that $0.14159 < x < 0.14160$, and the second digit can be $15$ or $16$.

## The law of the iterates

Let $\Phi_n(t) = m \{ x : G^n x < t \}$. So $\Phi_0(t) = t$, and the preimages of $[0, t)$ give
$$ \Phi_{n+1}(t) = \sum_{k \ge 1} \Big( \Phi_n \Big( \frac1k \Big) - \Phi_n \Big( \frac{1}{k + t} \Big) \Big) . $$ {#eq:gkm-law-step}
We keep the values of $\Phi_n$ on a grid and interpolate with cubic polynomials. The first $K$ terms are added. An integral replaces the sum over $k > K$. It is the integral of $\Phi_n(\frac1s)$ over $K + \frac12 < s < K + \frac12 + t$, about $t \, \Phi_n \big( \frac{1}{K + 1/2 + t/2} \big)$.

```go file=examples/N16/gauss/gauss.go region=law
// Terms is the number of preimages that Next adds one by one.
const Terms = 200

// Next returns the values of the distribution function of Gx on an even grid
// of [0, 1], where f has the values for x on the same grid.
func Next(f []float64) []float64 {
    g := make([]float64, len(f))
    for i := range g {
        x := float64(i) / float64(len(f)-1)
        g[i] = x * at(f, 1/(Terms+0.5+x/2)) // the preimages k > Terms
        for k := 1.0; k <= Terms; k++ {
            g[i] += at(f, 1/k) - at(f, 1/(k+x))
        }
    }
    return g
}
```

With $201$ grid points this gives the table of @sec:gkm-kuzmin and the errors $7.5 \cdot 10^{-5}$, $2.3 \cdot 10^{-5}$ and $6.9 \cdot 10^{-6}$ for $n = 6, 7, 8$. A grid with $401$ points gives the same digits. The proved bound for $n = 8$ is $\theta^8 \log 2 = 0.076$.

::: check chk:gkm-computing
1. Apply @alg:gkm-digits to $a = 25$ and $d = 100$.
2. Why does the algorithm use $\lfloor (v - 1)/u \rfloor$ and not $\lfloor v/u \rfloor$?
3. Derive @eq:gkm-law-step from the preimages of $[0, t)$.
:::
