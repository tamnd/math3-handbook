---
title: Computing curvature
---


## The second structure equation

::: theorem thm:rcur-cartan-second (Second structure equation)
Let $(e_i)$ be an orthonormal frame with the dual forms $\theta^i$ and the connection forms $\omega^i_j$. The forms
$$ \Omega^i_j = d\omega^i_j + \omega^i_k \wedge \omega^k_j $$ {#eq:rcur-cartan-second}
satisfy $\Omega^i_j(X, Y) = \langle R(X, Y) e_j, e_i \rangle$, $\Omega^i_j = -\Omega^j_i$ and $\Omega^i_j \wedge \theta^j = 0$. In particular, $K(e_i, e_j) = \Omega^i_j(e_i, e_j)$ for $i \ne j$.
:::

::: proof
The first claim is @thm:lcc-structure for $\nabla$ on $TM$, and the second is part 1 of @prop:rcur-symmetries. The derivative of $d\theta = -\omega \wedge \theta$ is
$$ 0 = -d\omega \wedge \theta + \omega \wedge d\theta = -d\omega \wedge \theta - \omega \wedge \omega \wedge \theta = -\Omega \wedge \theta . $$
Put $X = e_i$ and $Y = e_j$ in the first claim to get $K(e_i, e_j)$.
:::

The equation $\Omega \wedge \theta = 0$ is the first Bianchi identity. The method is: choose a frame, find $\omega$ from the first structure equation (@thm:lcc-cartan-first), and differentiate.

## Warped products

::: proposition prop:rcur-warped (Curvature of a warped product)
Let $g = dr^2 + f(r)^2 g_N$ on $I \times N$, where $f > 0$ and $N$ has dimension $n - 1$. For orthonormal vectors $X, Y$ tangent to $N$
$$ K(\partial_r, X) = -\frac{f''}{f} , \qquad K(X, Y) = \frac{K_N - f'^2}{f^2} , $$ {#eq:rcur-warped}
where $K_N$ is the curvature of the plane of $X, Y$ in $(N, g_N)$. Moreover $\operatorname{Ric}(\partial_r, X) = 0$ and
$$ \operatorname{Ric}(\partial_r, \partial_r) = -(n-1) \frac{f''}{f} , \qquad \operatorname{Ric} = \operatorname{Ric}_N - \big( f f'' + (n-2) f'^2 \big) g_N \quad \text{on } TN . $$ {#eq:rcur-warped-ricci}
:::

::: proof
Let $\hat{\theta}^i$ be an orthonormal frame of $1$-forms of $N$, with the connection forms $\hat{\omega}^i_j$ and the curvature forms $\hat{\Omega}^i_j$. Put $\theta^0 = dr$ and $\theta^i = f \, \hat{\theta}^i$. Then $d\theta^i = f' \, dr \wedge \hat{\theta}^i - \hat{\omega}^i_j \wedge \theta^j$. So the first structure equation holds with
$$ \omega^i_0 = f' \, \hat{\theta}^i = -\omega^0_i , \qquad \omega^i_j = \hat{\omega}^i_j . $$
Now @eq:rcur-cartan-second gives
$$ \Omega^i_0 = f'' \, dr \wedge \hat{\theta}^i + f' \big( d\hat{\theta}^i + \hat{\omega}^i_j \wedge \hat{\theta}^j \big) = -\frac{f''}{f} \, \theta^i \wedge \theta^0 , \qquad \Omega^i_j = \hat{\Omega}^i_j - f'^2 \, \hat{\theta}^i \wedge \hat{\theta}^j . $$
Evaluate these forms on the frame. A vector of length $1$ for $g$ is $\frac{1}{f}$ times a vector of length $1$ for $g_N$, so $\hat{\Omega}^i_j(e_i, e_j) = K_N / f^2$. For $\operatorname{Ric}$ take the sums @eq:rcur-averages. The forms $\Omega^i_j$ have no term with $\theta^0$, so $\operatorname{Ric}(\partial_r, e_j) = \sum_i \Omega^i_j(e_i, \partial_r) = 0$.
:::

For $N = S^{n-1}$ the functions $f = \sin r$, $r$ and $\sinh r$ give $K = 1$, $0$ and $-1$ for both kinds of planes, as in @ex:rcur-models.

::: example ex:rcur-tanh (A space that ends like a cylinder)
Let $f = \tanh r$ and $N = S^2$. Then $g$ is a smooth metric on $\mathbb{R}^3$, since $f$ is odd with $f'(0) = 1$ (Section 1.3). With $s = 1/\cosh r$ we have $f' = s^2$ and $f'' = -2 s^2 \tanh r$. So $K(\partial_r, X) = 2 s^2$ and $K(X, Y) = (1 - s^4)/\tanh^2 r = 1 + s^2$. At $r = 0$ both are $2$. For $r \to \infty$ they go to $0$ and $1$, the values of $S^2 \times \mathbb{R}$ (@fig:rcur-warped).
:::

::: figure fig:rcur-warped {fig=g8-rcur-warped width=1.0}
The metric $dr^2 + \tanh^2 r \, ds^2$ of @ex:rcur-tanh. (a) The profile $f = \tanh r$, with the profiles $r$ and $\sin r$ of $\mathbb{R}^3$ and $S^3$ (dashed). (b) The curvature $-f''/f$ of the planes that contain $\partial_r$, and the curvature $(1 - f'^2)/f^2$ of the planes tangent to the spheres.
:::

## A conformal change

::: proposition prop:rcur-conformal (Conformal change)
Let $g' = e^{2u} g$, and let $B = -\operatorname{Hess} u + du \otimes du - \frac{1}{2} |du|^2 g$. Then, as $4$-linear forms,
$$ R' = e^{2u} ( R + B \odot g ) . $$ {#eq:rcur-conformal}
So if $X, Y$ are orthonormal for $g$, then their plane has $K' = e^{-2u} \big( K + B(X, X) + B(Y, Y) \big)$. For $n = 2$ this is $K' = e^{-2u} (K - \Delta u)$. For $n \ge 3$ the Weyl forms satisfy $W' = e^{2u} W$.
:::

::: proof
Let $G = \operatorname{grad} u$ and $A(Y, Z) = (Yu) Z + (Zu) Y - \langle Y, Z \rangle G$. Then $\nabla' = \nabla + A$ by @eq:lcc-conformal. Take fields with commuting $X, Y$ and with $\nabla X = \nabla Y = \nabla Z = 0$ at $p$. At $p$
$$ R'(X, Y)Z - R(X, Y) Z = (\nabla_X A)(Y, Z) - (\nabla_Y A)(X, Z) + A(X, A(Y, Z)) - A(Y, A(X, Z)) . $$
We pair with $W$. Let $h = \operatorname{Hess} u$. In the first two terms $h(X, Y) Z$ cancels, and what remains is
$$ h(X, Z) \langle Y, W \rangle - h(Y, Z) \langle X, W \rangle - \langle Y, Z \rangle h(X, W) + \langle X, Z \rangle h(Y, W) = -(h \odot g)(X, Y, Z, W) . $$
In the last two terms $A(Y, Z) u = 2 (Yu)(Zu) - \langle Y, Z \rangle |G|^2$. The terms that are symmetric in $X, Y$ cancel. What remains, paired with $W$, is $\big( du \otimes du - \frac{1}{2} |du|^2 g \big) \odot g$, because it is
$$ (Yu)(Zu) X - (Xu)(Zu) Y + \big( (Xu) \langle Y, Z \rangle - (Yu) \langle X, Z \rangle \big) G - |G|^2 \big( \langle Y, Z \rangle X - \langle X, Z \rangle Y \big) . $$ The factor $e^{2u}$ in @eq:rcur-conformal comes from $\langle \cdot, W \rangle' = e^{2u} \langle \cdot, W \rangle$.

For $K'$, divide $R'(X, Y, Y, X)$ by $e^{4u}$. For $n = 2$ the sum $B(X, X) + B(Y, Y)$ is $-\Delta u + |du|^2 - |du|^2$. For $n \ge 3$ write $R = P \odot g + W$. Then $R' = (P + B) \odot g' + e^{2u} W$, and the last form has the Ricci form $0$. By the uniqueness in @prop:rcur-decomposition it is $W'$.
:::

So a metric of dimension $n \ge 4$ with $W \ne 0$ has no chart in which $g_{ij} = e^{2u} \delta_{ij}$.

::: example ex:rcur-half-space (The half-space)
On $x_n > 0$ let $g$ be the flat metric and $u = -\log x_n$. Then $\operatorname{Hess} u = du \otimes du = x_n^{-2} dx_n^2$ and $|du|^2 = x_n^{-2}$. So $B = -\frac{1}{2} x_n^{-2} g = -\frac{1}{2} g'$ and $R' = -\frac{1}{2} \, g' \odot g'$. This is the constant curvature $-1$.
:::

## A program

A jet of order $2$ holds the value, the first and the second derivatives of a function at a point. The product rule tells how to multiply jets. If you evaluate the formula of $g_{ij}$ on the jets of the coordinates, then you get all derivatives in @eq:rcur-chart, with no error except rounding.

::: algorithm alg:rcur-riemann (The curvature tensor of a metric)
Input: a metric $g$ on jets of order $2$ and a point $x$.

1. Evaluate $g$ at the jets of the coordinates $x^1, \dots, x^n$.
2. Compute the inverse $(g^{mp})$ of the matrix of values.
3. Return the numbers @eq:rcur-chart, with the derivatives read from the jets.
:::

```go file=examples/G8/curvature/curvature.go region=riemann

// Riemann returns the metric h at the point x, its inverse, and the tensor R[i][j][k][l] = <R(d_i, d_j)d_k, d_l>.
func Riemann(g Metric, x []float64) (h, inv [][]float64, R [][][][]float64) {
    n, a := len(x), g(Vars(x))
    h = values(a)
    inv = inverse(h)
    // low is <nabla_{d_i} d_j, d_l>, the Christoffel symbol with the upper index lowered
    low := func(l, i, j int) float64 { return (a[j][l].D[i] + a[i][l].D[j] - a[i][j].D[l]) / 2 }
    R = tensor(n)
    each(n, func(i, j, k, l int) {
        s := (a[j][l].H[i][k] + a[i][k].H[j][l] - a[j][k].H[i][l] - a[i][l].H[j][k]) / 2
        for m := range n {
            for p := range n {
                s += inv[m][p] * (low(m, i, k)*low(p, j, l) - low(m, j, k)*low(p, i, l))
            }
        }
        R[i][j][k][l] = s
    })
    return h, inv, R
}
```

The function `Ricci` of the package takes the traces. In the tests, for $20$ random metrics in dimension $4$ the symmetries of @prop:rcur-symmetries hold up to $2 \cdot 10^{-16}$. The three models give $1$, $0$ and $-1$ up to $10^{-10}$, and @prop:rcur-warped and @prop:rcur-conformal agree with the direct computation.

::: check chk:rcur-computing
1. For which $f > 0$ does $dr^2 + f(r)^2 ds^2$ on $I \times S^{n-1}$ have $K(\partial_r, X) = 0$ for all $X$?
2. Compute the curvature of $e^{2u}(dx^2 + dy^2)$ with $u = x^2 + y^2$.
3. Why has $S^2 \times S^2$ no chart with $g_{ij} = e^{2u} \delta_{ij}$?
:::
