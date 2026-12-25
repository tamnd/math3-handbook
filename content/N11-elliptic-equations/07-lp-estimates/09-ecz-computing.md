---
title: Computing with the symbol
---

## The cubes on a grid

The construction of @sec:ecz-cubes is an algorithm as it stands. On a computer the function has one value on each cell of a grid with $2^k \times 2^k$ cells, and the cutting ends at single cells.

::: algorithm alg:ecz-cubes (Stopping cubes)
Input: a function $f$ on a grid with $2^k$ cells on each side, and a height $t \ge |f|_{Q_0}$. Output: the stopping cubes. Cut the square in four. For each part compute the mean of $|f|$. If it is above $t$, put the part on the list. If not, and the part has more than one cell, cut it in the same way.
:::

```go file=examples/N11/lp/lp.go region=cubes
// Cubes returns the stopping squares of f at the height t. The grid f has
// 2^k rows and columns with one value for each cell. The caller must take t
// at least as large as the mean of |f|.
func Cubes(f [][]float64, t float64) []Square {
    var out []Square
    var cut func(i, j, side int)
    cut = func(i, j, side int) {
        h := side / 2
        for _, c := range [][2]int{{i, j}, {i + h, j}, {i, j + h}, {i + h, j + h}} {
            m := mean(f, c[0], c[1], h)
            if m > t {
                out = append(out, Square{c[0], c[1], h, m}) // stop
            } else if h > 1 {
                cut(c[0], c[1], h)
            }
        }
    }
    cut(0, 0, len(f))
    return out
}

// mean returns the mean of |f| over a square of cells.
func mean(f [][]float64, i, j, side int) float64 {
    sum := 0.0
    for _, row := range f[i : i+side] {
        for _, v := range row[j : j+side] {
            sum += math.Abs(v)
        }
    }
    return sum / float64(side*side)
}
```

Each cell is in at most one square of each size. So the work is at most $4^k$ additions for each of the $k$ sizes. The good part follows from the list. The program tests that the means are between $t$ and $4t$, that the good part is at most $4t$, and that no value above $t$ is left outside.

## The multiplier

On the torus the operator $T$ is a multiplication of the Fourier coefficients. Let $f$ be periodic with period $1$ in $x$ and $y$ and with the mean $0$, and let $-\Delta u = f$. For $k \in \mathbb{Z}^2$, $k \ne 0$, the coefficients satisfy
$$ \widehat{\partial_{ij} u}(k) = -\frac{k_i k_j}{|k|^2} \, \hat f(k) . $$ {#eq:ecz-torus}
The factor depends only on the direction of $k$ (@fig:ecz-symbol). High and low frequencies are treated alike. This is the reason why no exponent $p$ is excluded by scaling. It is also the reason why a computation is stable: the largest factor is $1$.

::: algorithm alg:ecz-symbol (Second derivatives from the right side)
Input: the values of $f$ on a grid with $N \times N$ points, and $i$, $j$. Output: the values of $\partial_{ij} u$. Transform $f$, multiply by the factors in @eq:ecz-torus, put $0$ at $k = 0$, and transform back.
:::

```go file=examples/N11/lp/lp.go region=symbol
// Second returns the second derivative number (a, b), with a and b in {0, 1},
// of the periodic solution of -Laplace u = f on the unit square. The values
// f[i][j] belong to the points (i/n, j/n), n is a power of 2, and the mean of
// f is taken to be 0.
func Second(f [][]float64, a, b int) [][]float64 {
    n := len(f)
    z := Transform2(toComplex(f), -1)
    for i := range z {
        for j := range z[i] {
            xi := [2]float64{freq(i, n), freq(j, n)}
            if i == 0 && j == 0 || a != b && (2*i == n || 2*j == n) {
                z[i][j] = 0
                continue
            }
            m := -xi[a] * xi[b] / (xi[0]*xi[0] + xi[1]*xi[1])
            z[i][j] *= complex(m/float64(n*n), 0)
        }
    }
    return toReal(Transform2(z, 1))
}

// freq returns the frequency of the index i: 0, 1, ..., n/2, ..., -2, -1.
func freq(i, n int) float64 {
    if 2*i > n {
        i -= n
    }
    return float64(i)
}
```

The frequencies $\frac N2$ and $-\frac N2$ are the same on the grid. The factor for $i \ne j$ has opposite signs for them, so the program takes $0$ there. For smooth $f$ this does not matter, because the coefficient is tiny.

::: figure fig:ecz-symbol {fig=n11-ecz-symbol width=0.95}
(a) The factors in @eq:ecz-torus on the unit circle against the angle: $-\cos^2\theta$ for $\partial_{11} u$ and $-\cos\theta \sin\theta$ for $\partial_{12} u$. (b) The largest relative error of the computed $\partial_{12} u$ for $u = \exp(\sin 2\pi x + \cos 2\pi(x + y))$ against $N$, with @alg:ecz-symbol (solid) and with difference quotients (dashed).
:::

For a smooth function the error falls faster than every power of $N$. With $32$ points in each direction it is already below $10^{-11}$ of the largest value. Difference quotients gain a factor of only $4$ when $N$ is doubled.

## Watching the inequality fail

Now take a right side that is bounded but not continuous. The function
$$ f(x, y) = -\frac{\sin 2\pi x \, \sin 2\pi y}{\sin^2 \pi x + \sin^2 \pi y} $$ {#eq:ecz-bounded-f}
has period $1$ and the mean $0$. Near $0$ it is close to $-\frac{4xy}{r^2}$, which is $-\Delta(xy \log r)$. So $\partial_{12} u$ should behave like $\log r$.

::: example ex:ecz-grid-log (The logarithm on a grid)
The table shows the output of @alg:ecz-symbol. The last three columns are the quotients $\lVert \partial_{12} u \rVert_p / \lVert f \rVert_p$ on the unit square.

| $N$ | $\max \lvert f \rvert$ | $\max \lvert \partial_{12} u \rvert$ | $p = 2$ | $p = 4$ | $p = 16$ |
| --- | --- | --- | --- | --- | --- |
| $64$ | $1.9952$ | $3.3448$ | $0.4746$ | $0.6448$ | $1.3470$ |
| $128$ | $1.9988$ | $4.0383$ | $0.4745$ | $0.6530$ | $1.4999$ |
| $256$ | $1.9997$ | $4.7315$ | $0.4745$ | $0.6561$ | $1.6223$ |
| $512$ | $1.9999$ | $5.4247$ | $0.4745$ | $0.6572$ | $1.7198$ |
| $1024$ | $2.0000$ | $6.1179$ | $0.4745$ | $0.6576$ | $1.7964$ |

The maximum grows by $0.693 = \log 2$ in each row. This is the logarithm, seen at the distance $\frac1N$ from its singularity. For $p = 2$ and $p = 4$ the quotients settle at once, for $p = 16$ slowly. For $p = 2$ the quotient is below $\frac12$, as it must be (@exr:ecz-symbol).
:::

One function gives a lower bound for the constant in @thm:ecz-inequality. Better functions give better bounds. The functions $u = xy \, r^{-\beta}$ have second derivatives that are homogeneous of the degree $-\beta$. For $\beta \to \frac2p$ from below, with a cutoff, the integrals of $|\partial_{12} u|^p$ and $|\Delta u|^p$ near $0$ go to infinity. So in the limit only the angle counts, and
$$ \lVert T_{12} \rVert_p \ge \frac{ \big\lVert 1 - \beta + \frac14 \beta (\beta + 2) \sin^2 2\theta \big\rVert_p }{ \frac12 \beta (4 - \beta) \, \lVert \sin 2\theta \rVert_p } , \qquad \beta = \frac2p , $$ {#eq:ecz-power-bound}
with the norms in $L^p$ of the circle (@exr:ecz-power-bound). The exact norm is known: it is $\frac12 (p - 1)$ for $p \ge 2$ and $\frac12 (p' - 1)$ for $p \le 2$ [@geiss2010]. We state this without proof.

| $p$ | $2$ | $3$ | $4$ | $8$ | $16$ | $64$ |
| --- | --- | --- | --- | --- | --- | --- |
| bound @eq:ecz-power-bound | $0.433$ | $0.715$ | $0.997$ | $2.084$ | $4.172$ | $16.345$ |
| norm of $T_{12}$ | $0.5$ | $1$ | $1.5$ | $3.5$ | $7.5$ | $31.5$ |

For large $p$ the simple functions reach about half of the norm. They show that the growth with $p$ is linear. For $p$ below about $1.9$ the powers of $r$ do better (@exr:ecz-power-bound).

## Link to N13 {#sec:ecz-n13-link link=N13}

N13 takes the three properties listed after @thm:ecz-weak-bound as a definition and studies all such operators at once, with kernels that need not depend on $x - y$. There the split of @lem:ecz-stopping-cubes gets its general form, and the functions of @lem:ecz-exponential become a space, which is the dual of a space of integrable functions with cancellation. The missing end points of @thm:ecz-inequality are then theorems too.

::: check chk:ecz-computing
1. Compute the good part of the function on a grid of $4$ cells with the values $0, 1, 2, 9$ at the height $t = 4$.
2. Why must the mean of $f$ be $0$ on the torus?
3. The factor for $\partial_{11} u$ is between $-1$ and $0$. What does this say about $\int f \, \partial_{11} u \, dx$?
4. In the table of @ex:ecz-grid-log, predict $\max |\partial_{12} u|$ for $N = 4096$.
:::
