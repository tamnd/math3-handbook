---
title: Computing with plane lattices
---

This section makes two results of the chapter into programs: the reduction of a basis, and the choice of a random lattice. For $n = 2$ the reduction is easy to do. It looks like Euclid's algorithm, with vectors in place of numbers.

::: algorithm alg:mahl-reduce (Lagrange's reduction)
**Input:** a basis $v, w$ of a lattice in the plane. **Output:** a basis $v, w$ with $|v| \le |w|$ and $|\langle v, w \rangle| \le \frac12|v|^2$.

1. If $|w| < |v|$, exchange $v$ and $w$.
2. Let $m$ be an integer nearest to $\langle v, w \rangle/|v|^2$, and let $u = w - mv$.
3. If $|u| \ge |w|$, stop. If not, replace $w$ by $u$ and go to step 1.
:::

The algorithm stops, because each new round makes the number $|v|^2 + |w|^2$ smaller, and a lattice has only finitely many vectors of bounded length. At the end $m = 0$ is a possible choice in step 2, so the output is as promised. The first vector is then a shortest one, by the computation in @eq:mahl-form-bound.

::: example ex:mahl-reduce (Two reductions)
Let $v = (7, 1)$ and $w = (5, 1)$, so the covolume is $2$. Exchange them and subtract once: the basis is $(5, 1)$, $(2, 0)$. Exchange again. Now $\langle v, w \rangle/|v|^2 = \frac{10}{4}$, and both $2$ and $3$ are nearest integers. With $m = 2$ the basis is $(2, 0)$, $(1, 1)$. After one more exchange we subtract $(1, 1)$ from $(2, 0)$ and get
$$ v = (1, 1) , \qquad w = (1, -1) . $$ {#eq:mahl-reduced}
The two vectors are orthogonal. So this is a square lattice of covolume $2$, and its shape is $\tau = i$.
:::

The loop in Go follows the algorithm line by line. It stops also in the case of a tie, where $|u| = |w|$.

```go file=examples/G12/lattices/reduce.go region=reduce
func Reduce(v, w Vec) (Vec, Vec) {
    for {
        if Dot(w, w) < Dot(v, v) {
            v, w = w, v
        }
        m := math.Round(Dot(v, w) / Dot(v, v))
        if m == 0 {
            return v, w
        }
        u := Vec{w[0] - m*v[0], w[1] - m*v[1]}
        if Dot(u, u) >= Dot(w, w) { // a tie, |<v, w>| = <v, v>/2
            return v, w
        }
        w = u
    }
}
```

Now we choose a random lattice. By Section 12.3 the shape has the density $\frac3\pi \, dx \, dy/y^2$ on $\mathcal{F}$, and the direction is uniform. We first choose $x$ and then $y$. The computation @eq:mahl-area shows that $x$ has the density $\frac3\pi(1 - x^2)^{-1/2}$. So $x = \sin s$ with $s$ uniform in $[-\frac\pi6, \frac\pi6]$. For a fixed $x$ the probability that $y$ is larger than $c \ge \sqrt{1 - x^2}$ is $\sqrt{1 - x^2}/c$. So $\sqrt{1 - x^2}/y$ is uniform in $(0, 1]$.

::: algorithm alg:mahl-sample (A random lattice of the plane)
**Input:** independent uniform random numbers. **Output:** a reduced basis of a random lattice with the law $\lambda_1$ on $X_2$.

1. Choose $s$ in $[-\frac\pi6, \frac\pi6]$ and $u$ in $(0, 1]$. Let $x = \sin s$ and $y = \sqrt{1 - x^2}/u$.
2. Choose $\theta$ in $[0, 2\pi)$, and let $v = y^{-1/2}(\cos\theta, \sin\theta)$.
3. Let $w = (x + iy)v$, as a product of complex numbers. Return $v, w$.
:::

```go file=examples/G12/lattices/sample.go region=random
func Random(r *rand.Rand) (Vec, Vec) {
    x := math.Sin((r.Float64() - 0.5) * math.Pi / 3)
    y := math.Sqrt(1-x*x) / (1 - r.Float64())
    sin, cos := math.Sincos(2 * math.Pi * r.Float64())
    a := 1 / math.Sqrt(y)
    return Vec{a * cos, a * sin}, Vec{a * (x*cos - y*sin), a * (x*sin + y*cos)}
}
```

The tests of the package compare a sample of $100000$ lattices with the theorems of Section 12.6. The mean number of primitive points in a disk of area $5$ and in a half disk of area $5$ must be near $30/\pi^2 = 3.0396$. The part of the lattices with $\ell < \frac12$ must be near $0.2387$. In all cases the difference must be less than four standard errors.

The third task is to follow an orbit of $g_t$. For each $t$ we reduce the basis $g_t(1, 0)$, $g_t(\alpha, 1)$ and take the length of the first vector. This is how @fig:mahl-dani was made. The basis $e^t(1, 0)$, $(e^t\alpha, e^{-t})$ has long and almost parallel vectors for large $t$, and then the subtraction loses digits. The rounding error of $e^t\alpha$ is multiplied by a coefficient of size about $e^t$. So with the usual $16$ digits and $\alpha$ near $1$ the length has an error of about $e^{2t} \cdot 10^{-16}$. For $t \le 10$ this is below $10^{-7}$, but for $t = 14$ it is about $10^{-4}$.

::: example ex:mahl-orbit-table (The orbit of $\frac27$)
For $\alpha = \frac27$ and $t = 0, 1, 2, 3, 4$ the program gives the lengths $1$, $0.8594$, $0.9473$, $0.3485$ and $0.1282$. The last three numbers are $7e^{-2}$, $7e^{-3}$ and $7e^{-4}$. From $t = 2$ on the vector $(0, 7)$ of $\Lambda_\alpha$ is the shortest one.
:::

::: check chk:mahl-computing
1. Reduce the basis $(4, 1)$, $(7, 2)$.
2. In @alg:mahl-sample show that $\ell(\Lambda) = y^{-1/2}$ for the result, and find the largest value that it can take.
3. How can one obtain a random lattice of covolume $5$?
:::
