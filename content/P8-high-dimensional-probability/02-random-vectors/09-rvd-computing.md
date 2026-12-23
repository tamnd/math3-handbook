---
title: Computing
---

How do we draw a random point of the sphere or of the ball? A point of the cube $[-1, 1]^n$ is easy to draw, and one could reject the points outside the ball. In dimension $3$ the ball has $52$ percent of the volume of the cube. In dimension $10$ it has $0.25$ percent, and in dimension $20$ it has $2.5 \cdot 10^{-8}$ of it. The method fails already there. @lem:rvd-direction gives a method for every dimension, because a Gaussian vector has a uniform direction.

::: algorithm alg:rvd-sphere (A random point of the sphere and of the ball)
Input: a dimension $n \ge 1$.

1. Draw $n$ independent standard normal numbers $x = (x_1, \ldots, x_n)$, and compute $r = \lvert x \rvert$. If $r = 0$, draw again.
2. For the sphere, return $\theta = x / r$.
3. For the ball, draw $u$ uniform on $[0, 1]$, and return $u^{1/n} \theta$.
:::

```go file=examples/P8/vectors/vectors.go region=sphere
// Sphere returns a random point of the unit sphere of dimension n - 1.
func Sphere(rng *rand.Rand, n int) []float64 {
    x := Gauss(rng, n)
    r := Norm(x)
    for r == 0 { // has the probability 0, and is possible for floats
        x = Gauss(rng, n)
        r = Norm(x)
    }
    for i := range x {
        x[i] /= r
    }
    return x
}

// Ball returns a random point of the unit ball of dimension n.
func Ball(rng *rand.Rand, n int) []float64 {
    x := Sphere(rng, n)
    r := math.Pow(rng.Float64(), 1/float64(n))
    for i := range x {
        x[i] *= r
    }
    return x
}
```

Step 2 is correct by @lem:rvd-direction. For step 3 let $U$ be uniform in the unit ball $B$. In polar coordinates (@thm:cvar-polar) the uniform law has the density $n \rho^{n-1}$ for the length and the law $\sigma_{n-1}$ for the direction, and the two are independent. So $\mathbb{P}(\lvert U \rvert \le \rho) = \rho^n$ for $0 \le \rho \le 1$, and this is $\mathbb{P}(u^{1/n} \le \rho)$. The numbers $u^{1/n}$ are close to $1$ for large $n$, in agreement with @ex:rvd-ball-shell.

::: example ex:rvd-sample (Lengths and angles of a sample)
The function `LengthsAndAngles` draws $2{,}000$ pairs of standard Gaussian vectors with seed $1$. For each pair it records the length of the first vector and the angle between the two.

| $n$ | mean length | standard deviation | least and largest | mean angle | standard deviation |
| --- | --- | --- | --- | --- | --- |
| $3$ | $1.604$ | $0.681$ | $0.16$, $4.21$ | $92.6^\circ$ | $39.0^\circ$ |
| $100$ | $9.974$ | $0.713$ | $7.35$, $12.29$ | $90.0^\circ$ | $5.67^\circ$ |
| $1{,}000$ | $31.640$ | $0.716$ | $28.64$, $34.22$ | $90.0^\circ$ | $1.79^\circ$ |

The means agree with @ex:rvd-gaussian-length up to the sampling error, which is about $0.7 / \sqrt{2{,}000} = 0.016$. The standard deviation of the length stays the same, and the one of the angle falls like $1/\sqrt n$: one radian divided by $\sqrt n$ is $5.73$ degrees for $n = 100$ and $1.81$ degrees for $n = 1{,}000$.
:::

The table has a consequence for data. In a cloud of independent points in high dimension the nearest neighbour of a point is hardly nearer than the farthest one. For two independent standard Gaussian vectors, $\lvert g - h \rvert$ is $\sqrt2$ times the length of a standard Gaussian vector, so all distances are close to $\sqrt{2n}$. A method that looks for the nearest point needs data with more structure than independent coordinates, for example data near a subspace of small dimension.

::: check chk:rvd-computing
1. Why is a uniform point of the cube $[-1, 1]^n$, divided by its length, not uniform on the sphere?
2. How do you draw a uniform point of the set $\{ x \in \mathbb{R}^n : 1 \le \lvert x \rvert \le 2 \}$?
:::
