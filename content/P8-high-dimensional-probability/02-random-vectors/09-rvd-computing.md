---
title: Computing
---

How do we draw a random point of the sphere or of the ball? A point of the cube $[-1, 1]^n$ is easy to draw, and one could reject the points outside the ball. In dimension $3$ the ball has $52$ percent of the volume of the cube, but in dimension $20$ it has only the share $2.5 \cdot 10^{-8}$. @lem:rvd-direction gives a method for every dimension.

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

Step 2 is correct by @lem:rvd-direction. For step 3 use polar coordinates (@thm:cvar-polar). The length and the direction of a uniform point of the ball are independent, and the direction is uniform. The length is at most $\rho$ with the probability $\rho^n = \mathbb{P}(u^{1/n} \le \rho)$. For large $n$, $u^{1/n}$ is close to $1$, as in @ex:rvd-ball-shell.

::: example ex:rvd-sample (Lengths and angles of a sample)
The function `LengthsAndAngles` draws pairs of standard Gaussian vectors with seed $1$. It records the length of the first vector and the angle between the two.

| $n$ | pairs | mean length | standard deviation | least and largest | mean angle | standard deviation |
| --- | --- | --- | --- | --- | --- | --- |
| $3$ | $200{,}000$ | $1.594$ | $0.673$ | $0.04$, $5.46$ | $90.0^\circ$ | $39.1^\circ$ |
| $100$ | $20{,}000$ | $9.974$ | $0.703$ | $7.23$, $12.93$ | $90.0^\circ$ | $5.75^\circ$ |
| $1{,}000$ | $2{,}000$ | $31.640$ | $0.716$ | $28.64$, $34.22$ | $90.0^\circ$ | $1.79^\circ$ |

The mean lengths agree with @ex:rvd-gaussian-length up to the sampling error. For $N$ pairs this error has the order $0.7 / \sqrt N$, which is $0.0016$, $0.005$ and $0.016$ here. The standard deviation of the length hardly changes. For the two large dimensions the one of the angle is close to one radian divided by $\sqrt n$.
:::

The distance of two independent standard Gaussian vectors has the law of $\sqrt2 \, \lvert g \rvert$. So all distances in a cloud are close to $\sqrt{2n}$, if the number of points is small against an exponential in $n$. Then the nearest neighbour of a point is hardly nearer than the farthest one.

::: check chk:rvd-computing
1. Why is a uniform point of the cube $[-1, 1]^n$, divided by its length, not uniform on the sphere?
2. How do you draw a uniform point of the set $\{ x \in \mathbb{R}^n : 1 \le \lvert x \rvert \le 2 \}$?
:::
