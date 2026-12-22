---
title: Lattice points
---

## The circle problem

Let $N(R)$ be the number of the points $k \in \mathbb{Z}^2$ with $|k| \le R$. Around each point put a square with side $1$. The squares have the total area $N(R)$. They lie in the disc of radius $R + \frac{\sqrt2}{2}$, and they cover the disc of radius $R - \frac{\sqrt2}{2}$. So
$$ |N(R) - \pi R^2| \le \pi \big( \sqrt2 \, R + \tfrac12 \big) . $$ {#eq:hos-gauss-bound}
This bound has the order of the length of the circle. @fig:hos-lattice shows the case $R = 10$. The question for the best exponent of the error is the **Gauss circle problem**.

::: figure fig:hos-lattice {fig=n13-hos-lattice width=0.5}
The $317$ integer points in the disc of radius $10$. The area of the disc is $314.16$.
:::

::: algorithm alg:hos-lattice (Counting integer points in a disc)
Input: an integer $R \ge 0$.

1. Start with $y = R$ and the count $0$. Let $x$ run from $0$ to $R$.
2. While $x^2 + y^2 > R^2$, lower $y$ by $1$. Then the column of $x$ has $2y + 1$ points.
3. Add $2y + 1$ for $x = 0$ and $2(2y + 1)$ for $x > 0$, which counts the column of $-x$ too.
:::

```go file=examples/N13/oscillatory/oscillatory.go region=lattice
y := r
for x := int64(0); x <= r; x++ {
    for x*x+y*y > r*r {
        y--
    }
    if x == 0 {
        count += 2*y + 1
    } else {
        count += 2 * (2*y + 1)
    }
}
```

The cost is $O(R)$, and all numbers are integers, so the count is exact.

| $R$ | $N(R)$ | $N(R) - \pi R^2$ | $R^{2/3}$ |
| --- | --- | --- | --- |
| $10$ | $317$ | $2.84$ | $4.6$ |
| $100$ | $31417$ | $1.07$ | $21.5$ |
| $1000$ | $3141549$ | $-43.65$ | $100$ |
| $10000$ | $314159053$ | $-212.36$ | $464.2$ |

The errors are much smaller than $R$. The curvature of the circle is the reason: only short parts of the boundary run along a row of integer points. For a square with sides parallel to the axes the error does have the order $R$.

::: theorem thm:hos-lattice (Integer points in a disc) {lean="none: new; Mathlib has only the main term for lattice points in bounded sets"}
There is a constant $C$ with $|N(R) - \pi R^2| \le C R^{2/3}$ for all $R \ge 1$.
:::

The idea is Poisson summation for the indicator function $\chi_R$ of the disc. The frequency $k = 0$ gives $\pi R^2$. The transform of $\chi_1$ has the size $|\xi|^{-3/2}$ because of the curvature, and $\sum_k |k|^{-3/2}$ diverges in the plane. So we first make $\chi_R$ smooth on a scale $\delta$. This cuts off the frequencies above $\frac1\delta$, but it costs an error of the order $R\delta$. The best $\delta$ makes both errors equal.

::: proof
*The transform of the disc.* We show that
$$ |\hat\chi_1(\xi)| \le C \, |\xi|^{-3/2} \qquad (\xi \ne 0) . $$ {#eq:hos-disc}
The vector field $x \mapsto \xi \, e^{-2\pi i x \cdot \xi}$ has the divergence $-2\pi i |\xi|^2 e^{-2\pi i x \cdot \xi}$. The normal of the circle at $x$ is $x$. So Green's theorem in flux form (@prop:green-flux-form) gives
$$ \hat\chi_1(\xi) = -\frac{1}{2\pi i |\xi|^2} \int_{S^1} (\xi \cdot x) \, e^{-2\pi i x \cdot \xi} \, d\sigma(x) . $$
The integral is $\xi_1 \hat\mu_1(\xi) + \xi_2 \hat\mu_2(\xi)$ with the measures $\mu_j = x_j \sigma$. By @thm:hos-surface-decay for $n = 2$ its modulus is at most $C |\xi| \, |\xi|^{-1/2}$. This proves @eq:hos-disc. By scaling $\chi_r$ has the transform $r^2 \hat\chi_1(r\xi)$.

*The smooth count.* Let $\rho \in C_c^\infty(\mathbb{R}^2)$ be nonnegative with support in the unit disc and $\int \rho \, dx = 1$. For $0 < \delta \le 1$ and $r > 0$ let
$$ N_\delta(r) = \sum_{k \in \mathbb{Z}^2} (\chi_r * \rho_\delta)(k) . $$
The function $\chi_r * \rho_\delta$ is in $C_c^\infty(\mathbb{R}^2)$, and its transform is $r^2 \hat\chi_1(r\xi) \, \hat\rho(\delta\xi)$. We apply @thm:psum-lattice with the lattice $\mathbb{Z}^2$ and $x = 0$. The term $k = 0$ is $r^2 \hat\chi_1(0) \hat\rho(0) = \pi r^2$. As $\hat\rho$ is a Schwartz function, $|\hat\rho(\xi)| \le \frac{C}{1 + |\xi|}$. So by @eq:hos-disc
$$ |N_\delta(r) - \pi r^2| \le C r^2 \sum_{k \ne 0} (r|k|)^{-3/2} \, \frac{1}{1 + \delta|k|} = C r^{1/2} \sum_{k \ne 0} \frac{|k|^{-3/2}}{1 + \delta|k|} . $$
There are at most $C 4^j$ points $k$ with $2^j \le |k| < 2^{j+1}$, and they contribute at most $C 2^{j/2}$ and at most $C 2^{-j/2} \delta^{-1}$. We use the first bound for $2^j \le \frac1\delta$ and the second for $2^j > \frac1\delta$. Both geometric sums are at most $C\delta^{-1/2}$. Hence
$$ |N_\delta(r) - \pi r^2| \le C \, r^{1/2} \, \delta^{-1/2} \qquad (r > 0, \ 0 < \delta \le 1) . $$ {#eq:hos-smooth-count}

*From above and from below.* Let $R \ge 2$ and $0 < \delta \le 1$. The value $(\chi_r * \rho_\delta)(x)$ is a mean of $\chi_r$ over points at a distance at most $\delta$ from $x$. If $|x| \le R$, all these points are in the disc of radius $R + \delta$. If $|x| > R$, none of them is in the disc of radius $R - \delta$. So
$$ \chi_{R - \delta} * \rho_\delta \le \chi_R \le \chi_{R + \delta} * \rho_\delta , \qquad N_\delta(R - \delta) \le N(R) \le N_\delta(R + \delta) . $$ {#eq:hos-sandwich}
Now @eq:hos-smooth-count for $r = R \pm \delta \le 2R$ gives
$$ |N(R) - \pi R^2| \le \pi \big( (R + \delta)^2 - R^2 \big) + C (R/\delta)^{1/2} \le C \big( R\delta + (R/\delta)^{1/2} \big) . $$
The two terms are equal for $\delta = R^{-1/3}$, and then both are $R^{2/3}$. For $1 \le R \le 2$ the theorem is trivial, because $N(R) \le 13$.
:::

@fig:hos-lattice-error shows the errors for the integers $R \le 1000$. The largest quotient of $|N(R) - \pi R^2|$ and $R^{2/3}$ is $2.60$, at $R = 72$.

::: figure fig:hos-lattice-error {fig=n13-hos-lattice-error width=0.9}
The error $N(R) - \pi R^2$ for the integers $R$ from $1$ to $1000$, with the curves $\pm R^{2/3}$ (dashed). Most of the errors lie between the curves.
:::

Hardy conjectured that the error is $O(R^{1/2 + \varepsilon})$ for each $\varepsilon > 0$, and this is open. The exponent $\frac12$ itself is not possible. The bound of Huxley with the exponent $\frac{131}{208} = 0.6298$ uses exponential sums (@exr:hos-huxley). These sums are the subject of the volume T19. In $\mathbb{R}^n$ the same proof works for balls (@exr:hos-ball).

::: check chk:hos-lattice
1. Which $\delta$ would we choose if the transform of $\chi_1$ were only $O(|\xi|^{-1})$? Which bound would follow?
2. Why do we not apply Poisson summation to $\chi_R$ itself?
3. Compute the number of integer points in the square $|x_1|, |x_2| \le R$ for an integer $R$, and compare it with the area.
:::
