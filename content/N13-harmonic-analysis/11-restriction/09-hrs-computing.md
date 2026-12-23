---
title: Computing
---

## The extension operator by a sum

On the unit circle we write $\omega_j = (\cos\theta_j, \sin\theta_j)$ with $\theta_j = \frac{2\pi j}{M}$. The integral $Eg(x)$ is the integral of a smooth periodic function of $\theta$ if $g$ is smooth. For such integrals a sum with equal weights has a small error.

::: algorithm alg:hrs-extension (Extension of a function on the circle)
Input: a function $g$ on the unit circle, a point $x \in \mathbb{R}^2$, and a number $M$ of nodes.

1. Set $s = 0$.
2. For $j = 0, 1, \dots, M - 1$: add $g(\omega_j) \, e^{2\pi i x \cdot \omega_j}$ to $s$.
3. The approximation of $Eg(x)$ is $\frac{2\pi}{M} \, s$.
:::

How many nodes do we need? The integrand contains the function $e^{2\pi i |x| \cos\theta}$ of $\theta$. Its Fourier coefficients are small only for the frequencies beyond $2\pi|x|$. So $M$ must be larger than $2\pi|x|$. For $g = 1$ and $|x| = 10$ the exact value is $2\pi J_0(20\pi) = 0.4463$, and $2\pi|x| \approx 62.8$. At $x = (10, 0)$ the sum with $M = 60$ nodes has an error larger than $2$. With $M = 100$ the error at $x = (6, 8)$ is below $10^{-9}$.

```go file=examples/N13/restriction/extension.go region=extension
var s complex128
for j := range m {
    theta := 2 * math.Pi * float64(j) / float64(m)
    phase := 2 * math.Pi * (x[0]*math.Cos(theta) + x[1]*math.Sin(theta))
    s += g(theta) * cmplx.Rect(1, phase)
}
return complex(2*math.Pi/float64(m), 0) * s
```

With this sum we can draw the two tests of Section 11.3 (@fig:hrs-extension).

::: figure fig:hrs-extension {fig=n13-hrs-extension width=0.95}
The modulus $|Eg(x)|$ in the square $|x_1|, |x_2| \le 6$, computed with sums as in @alg:hrs-extension. Left: $g = 1$. The rings fall off like $|x|^{-1/2}$ in every direction. Right: $g = 1$ on the arc $|\theta| \le \frac14$ and $0$ elsewhere. Most of the mass is in a tube along the direction $(1, 0)$ of the middle of the arc.
:::

For a sphere in $\mathbb{R}^3$ the same sum works with nodes and weights on the sphere. The test compares it with $\frac{2\sin(2\pi|x|)}{|x|}$ from @ex:hrs-constant.

## The fourth power by counting

For polynomials with frequencies in $\mathbb{Z}^2$ no integral is needed. We compute the coefficients $b_m$ of $P^2$ and use @eq:hrs-energy.

::: algorithm alg:hrs-energy (The norm in $L^4$ by counting sums)
Input: a finite set $\Lambda \subset \mathbb{Z}^2$ and integers $c_k$ for $k \in \Lambda$.

1. Make an empty table $b$ with keys in $\mathbb{Z}^2$ and the value $0$ for each new key.
2. For all pairs $(k, l) \in \Lambda \times \Lambda$: add $c_k c_l$ to $b_{k + l}$.
3. The sum of $b_m^2$ over all keys $m$ is $\lVert P \rVert_4^4$ for $P = \sum c_k e^{2\pi i k \cdot x}$.
:::

```go file=examples/N13/restriction/energy.go region=energy
b := map[Point]int{}
for k, ck := range c {
    for l, cl := range c {
        b[Point{k.X + l.X, k.Y + l.Y}] += ck * cl
    }
}
sum := 0
for _, v := range b {
    sum += v * v
}
return sum
```

For $N$ points this takes $N^2$ steps and no rounding. For the circle $|k| = 5$ and $c_k = 1$ it returns $396$.

::: check chk:hrs-computing
1. What does @alg:hrs-extension compute exactly, for each $M$: the extension operator of which measure?
2. How large must $M$ be at least for a picture of $|Eg|$ on the disc $|x| \le 50$?
3. What does @alg:hrs-energy return for one point $k$ with $c_k = 2$?
:::
