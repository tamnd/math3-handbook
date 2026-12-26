---
title: Computing with systems
---

The program of @ex:mps-tenth needs exact fractions. We take a fixed odd denominator $q$. Since $2 \cdot \frac aq \bmod 1 = \frac{2a \bmod q}{q}$, the orbit stays among the fractions with this denominator, and each step is exact.

::: algorithm alg:mps-exact-orbit (Exact orbits of the doubling map)
Input: a point $x \in [0, 1)$, a length $N$ and a large odd number $q < 2^{63}$.

1. Let $a$ be the integer nearest to $qx$, reduced modulo $q$.
2. Output $\frac aq$. Replace $a$ by $2a$, and subtract $q$ if the result is at least $q$.
3. Repeat step 2 until there are $N$ points.
:::

```go file=examples/N16/systems/systems.go region=exact-orbit
// ExactOrbit returns n points of the orbit of a/q under x -> 2x mod 1.
// It returns the numerators. It needs a < q < 1<<63.
func ExactOrbit(a, q uint64, n int) []uint64 {
    orbit := make([]uint64, n)
    for i := range orbit {
        orbit[i] = a
        a *= 2
        if a >= q {
            a -= q
        }
    }
    return orbit
}
```

The output is the exact orbit of a point at a distance of at most $\frac{1}{2q}$ from $x$. After $n$ steps the distance to the orbit of $x$ can be $\frac{2^n}{2q}$, so for $q \approx 2^{62}$ the two orbits separate after about $60$ steps. But for $a \ne 0$ the orbit does not end at $0$. It is periodic, and its period is the order of $2$ modulo $q$ if $a$ and $q$ have no common factor.

Take a prime $q = 2p + 1$ with $p$ prime. By @thm:fermat-little the order divides $2p$, and it is not $1$ or $2$ if $q > 3$. So it is at least $p$. The number $q = 2^{62} - 10565 = 4611686018427377339$ is such a prime, and the period is more than $2 \cdot 10^{18}$. For $x = 0.1$ the shares of the first $10^6$ points in the four quarters of $[0, 1)$ are $0.2504$, $0.2500$, $0.2500$ and $0.2496$.

::: pitfall pit:mps-modulus (A large prime with a short period)
The number $q = 2^{61} - 1$ is also a large prime. But $2^{61} \equiv 1 \pmod q$, so each orbit has a period that divides $61$.
:::

## Ulam's method

We want the invariant density of a map $T$ of $[0, 1)$ and cannot solve $\mathcal{L}\rho = \rho$. Replace $T$ by a Markov chain on small intervals. **Ulam's method** divides $[0, 1)$ into $n$ cells $I_1, \dots, I_n$ of equal length and moves mass from cell to cell in the proportions
$$ P_{ij} = \frac{m(I_i \cap T^{-1}I_j)}{m(I_i)} . $$ {#eq:mps-ulam}

::: algorithm alg:mps-ulam (Ulam's method)
Input: the map $T$, the number $n$ of the cells and the number of the steps.

1. Compute the stochastic matrix $P$ of @eq:mps-ulam.
2. Start with the masses $p = (\frac1n, \dots, \frac1n)$ and replace $p$ by $pP$ in each step.
3. Output the density with the value $n p_j$ on $I_j$.
:::

If $g$ is constant on each cell with the masses $p_i$, then $pP$ gives the masses of $\mathcal{L}g$ in the cells. So one step applies $\mathcal{L}$ and then takes the mean over each cell. For $x \mapsto \beta x \bmod 1$ the cell $I_i$ goes to an interval of $\beta$ cells, and the matrix need not be stored.

```go file=examples/N16/systems/systems.go region=ulam
// Ulam returns the density of Ulam's method for x -> beta*x mod 1 on n cells.
func Ulam(beta float64, n, steps int) []float64 {
    p := make([]float64, n)
    for i := range p {
        p[i] = 1 / float64(n)
    }
    for ; steps > 0; steps-- {
        next := make([]float64, n)
        for i, mass := range p {
            u, v := beta*float64(i), beta*float64(i+1)
            for j := math.Floor(u); j < v; j++ {
                part := math.Min(v, j+1) - math.Max(u, j)
                next[int(j)%n] += mass * part / beta
            }
        }
        p = next
    }
    for i := range p {
        p[i] *= float64(n)
    }
    return p
}
```

For the golden map the exact density is @eq:mps-golden. After $200$ steps the program has these distances in $L^1$ from it (@fig:mps-ulam):

| Cells | 16 | 64 | 256 | 1024 |
| --- | --- | --- | --- | --- |
| Error | 0.0297 | 0.0247 | 0.0058 | 0.0013 |

::: figure fig:mps-ulam {fig=n16-mps-ulam width=1.0}
Ulam's method for the golden map with $16$, $64$ and $256$ cells (solid) and the exact density (dashed). The largest errors are at the jump $\frac1\varphi$ and at the images of the cell that contains it.
:::

The errors become smaller, but not at a steady rate, since the jump at $\frac1\varphi$ lies at a different place in its cell each time. Li proved that the method converges for piecewise smooth maps with $\lvert T' \rvert > 2$ and one invariant density [@li1976]; @exr:mps-ulam-converges gives the proof. The golden map has the slope $1.618\ldots$, so this theorem does not cover it as it stands.

::: check chk:mps-computing
1. What is the orbit of $\frac{1}{23}$, and what is its period? Here $23 = 2 \cdot 11 + 1$.
2. Compute the matrix $P$ of @eq:mps-ulam for the doubling map and $n = 4$. Which law is stationary?
3. Why does the program for exact orbits need $q < 2^{63}$?
:::
