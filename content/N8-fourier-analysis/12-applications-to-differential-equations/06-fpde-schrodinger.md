---
title: The free Schrödinger equation
---

In quantum mechanics a particle at the time $t$ is described by a complex function $u(\cdot, t)$. Up to a constant factor, $|u(x, t)|^2$ is the density of the probability to find it at $x$. Without forces, and in suitable units, it obeys the **free Schrödinger equation**
$$ i u_t + \Delta u = 0 . $$ {#eq:fpde-schrodinger}
By the table of @sec:fpde-examples the multiplier is $h_t(\xi) = e^{-4\pi^2 i t |\xi|^2}$. It is the factor of the heat equation at the imaginary time $it$. Now $|h_t| = 1$, and $t$ may be negative.

::: theorem thm:fpde-schrodinger (The free Schrödinger equation) {lean="none: Mathlib has no Schrödinger equation for tempered distributions"}
Let $f \in \mathcal{S}'(\mathbb{R}^n)$.

1. There is exactly one family $u(t) \in \mathcal{S}'(\mathbb{R}^n)$, $t \in \mathbb{R}$, that is bounded on each interval $[-T, T]$, with $u'(t) = i \Delta u(t)$ and $u(0) = f$. It is $u(t) = T_{h_t} f$.
2. If $f \in \mathcal{S}(\mathbb{R}^n)$, then $u(t) \in \mathcal{S}(\mathbb{R}^n)$, and $u$ is a solution of @eq:fpde-schrodinger with derivatives of all orders on $\mathbb{R}^n \times \mathbb{R}$.
3. If $f \in H^s(\mathbb{R}^n)$, then $\lVert u(t) \rVert_{H^s} = \lVert f \rVert_{H^s}$ for all $t$. In particular $\lVert u(t) \rVert_2 = \lVert f \rVert_2$ for $f \in L^2(\mathbb{R}^n)$.
:::

::: proof
Each derivative of $h_t$ in $\xi$ is $h_t$ times a polynomial in $t$ and $\xi$. So $h_t$ is of temperate growth, with the same constants for all $|t| \le T$, and $h_t \psi$ has the derivative $-4\pi^2 i |\xi|^2 h_t \psi$ in $\mathcal{S}(\mathbb{R}^n)$ with respect to $t$. As in the proof of @thm:fpde-wave this gives existence and part 2.

For uniqueness let $u$ be such a family, $\chi \in \mathcal{S}(\mathbb{R}^n)$ and $\varphi_t = h_{-t} \chi$, so that $\varphi_t' = 4\pi^2 i |\xi|^2 \varphi_t$. By @lem:fpde-product the derivative of $\hat u(t)(\varphi_t)$ is $\hat u(t)(-4\pi^2 i |\xi|^2 \varphi_t + \varphi_t') = 0$. So $\hat u(t)(h_{-t} \chi) = \hat f(\chi)$, and $\chi = h_t \psi$ gives $\hat u(t)(\psi) = \hat f(h_t \psi)$.

Part 3 holds because $|h_t \hat f| = |\hat f|$ in @eq:tdis-sobolev, and $H^0 = L^2$ with the same norm.
:::

The operator $T_{h_{-t}}$ undoes $T_{h_t}$. The heat equation cannot be undone like this, as @exr:fpde-backward shows.

## The kernel and the decay

For the heat equation at a complex time $z$ with $\operatorname{Re} z > 0$ let
$$ g_z(x) = \frac{1}{(4\pi z)^{n/2}} \, e^{-|x|^2/(4z)} , \qquad (4\pi z)^{-n/2} = |4\pi z|^{-n/2} e^{-i n \arg(z)/2} , \quad |\arg z| < \frac\pi2 . $$

::: proposition prop:fpde-dispersion (The kernel and the dispersive bound) {lean="none: Mathlib has no Schrödinger kernel and no dispersive bound"}
Let $f \in L^1(\mathbb{R}^n)$ and $t \ne 0$. The solution $u(t)$ of @thm:fpde-schrodinger is the function
$$ u(x, t) = \frac{1}{(4\pi i t)^{n/2}} \int_{\mathbb{R}^n} e^{i|x - y|^2/(4t)} \, f(y) \, dy , \qquad \frac{1}{(4\pi i t)^{n/2}} = \frac{e^{-i\pi n \operatorname{sgn}(t)/4}}{(4\pi|t|)^{n/2}} , $$ {#eq:fpde-schrodinger-kernel}
and $|u(x, t)| \le (4\pi|t|)^{-n/2} \, \lVert f \rVert_1$ for all $x$.
:::

::: proof
The plan is to find the transform of $g_z$ for complex $z$, and to let $z = \varepsilon + it$ tend to $it$.

For $z > 0$ we have $\hat g_z(\xi) = e^{-4\pi^2 z|\xi|^2}$ by @eq:fpde-heat-kernel. For fixed $\xi$ both sides are holomorphic in $z$ for $\operatorname{Re} z > 0$, the left one by differentiation under the integral. So they agree there (@thm:cif-identity).

Let $z = \varepsilon + it$ with $\varepsilon > 0$. The function $g_z * f$ has the transform $e^{-4\pi^2 (\varepsilon + it)|\xi|^2} \hat f(\xi)$. As $\varepsilon \to 0$ this tends to $h_t \hat f$ at each $\xi$, and it is at most $\lVert f \rVert_1$ in size. So it tends to $h_t \hat f$ in $\mathcal{S}'(\mathbb{R}^n)$ by dominated convergence, and $g_z * f \to u(t)$ in $\mathcal{S}'(\mathbb{R}^n)$.

Now $|e^{-|x|^2/(4z)}| = e^{-\varepsilon|x|^2/(4|z|^2)} \le 1$, so $|g_z| \le (4\pi|z|)^{-n/2} \le (4\pi|t|)^{-n/2}$. As $\varepsilon \to 0$, $\arg z \to \frac\pi2 \operatorname{sgn}(t)$. By dominated convergence $(g_z * f)(x)$ tends to the right side of @eq:fpde-schrodinger-kernel for each $x$, and all these functions are at most $(4\pi|t|)^{-n/2} \lVert f \rVert_1$. So the limit in $\mathcal{S}'(\mathbb{R}^n)$ is this function too.
:::

The kernel has a constant absolute value, so it is not in $L^1(\mathbb{R}^n)$, and @thm:ftr-convolution does not apply to it. For $f \in L^1 \cap L^2$ the integral $\int |u|^2$ is constant, and $\sup |u|$ falls like $|t|^{-n/2}$. So the solution must spread. Different frequencies travel at different speeds, and this is called *dispersion*.

## A wave packet

::: example ex:fpde-packet (A Gaussian wave packet)
Let $n = 1$ and $f(x) = e^{2\pi i k x} e^{-\pi x^2}$ with $k \in \mathbb{R}$, so $\hat f(\xi) = e^{-\pi(\xi - k)^2}$. In the inverse transform of $h_t \hat f$ put $\xi = k + \eta$ and $w = 1 + 4\pi i t$:
$$ u(x, t) = e^{2\pi i k x - 4\pi^2 i k^2 t} \int e^{-\pi w \eta^2 + 2\pi i \eta (x - 4\pi k t)} \, d\eta = e^{2\pi i k x - 4\pi^2 i k^2 t} \, \frac{1}{\sqrt w} \, e^{-\pi(x - 4\pi k t)^2 / w} . $$
Here $\sqrt w$ has a positive real part, and we used the transform of $g_z$ with $z = \frac{w}{4\pi}$. Since $|w|^2 = 1 + 16\pi^2 t^2$ and $\operatorname{Re} \frac1w = |w|^{-2}$,
$$ |u(x, t)|^2 = \frac{1}{\sqrt{1 + 16\pi^2 t^2}} \, \exp\Big( -\frac{2\pi (x - 4\pi k t)^2}{1 + 16\pi^2 t^2} \Big) . $$
The center moves with the speed $4\pi k$, and the width grows by the factor $\sqrt{1 + 16\pi^2 t^2}$. The area under $|u|^2$ is $\frac{1}{\sqrt2}$ at all times (@fig:fpde-schrodinger).
:::

::: figure fig:fpde-schrodinger {fig=n8-fpde-schrodinger width=0.9}
The density $|u(x, t)|^2$ of the wave packet with $k = 1$ at $t = 0$, $0.1$ and $0.25$. The centers are $0$, $1.257$ and $3.142$, and the heights $1$, $0.623$ and $0.303$. The dashed curve is the real part of $u(x, 0)$.
:::

::: algorithm alg:fpde-schrodinger (The free Schrödinger equation on a large interval)
1. input: complex samples $f_j$ on $[-\frac L2, \frac L2)$ as in @alg:fpde-heat, and a time $t$
2. $c \leftarrow$ the fast transform of $f$
3. for each $k$ with its frequency $\xi$: $c_k \leftarrow e^{-4\pi^2 i t \xi^2} c_k$
4. return the inverse fast transform of $c$, and compare its $L^2$ norm with that of $f$
:::

```go file=examples/N8/pde/pde.go region=schrodinger
c := Forward(f)
for k := range c {
    xi := Freq(k, len(c), length)
    c[k] *= cmplx.Exp(complex(0, -4*math.Pi*math.Pi*t*xi*xi))
}
u := Backward(c)
```

In our tests the norm $\big( \frac LN \sum_j |u_j|^2 \big)^{1/2} = 2^{-1/4}$ of the packet stays constant to $12$ digits.

::: check chk:fpde-schrodinger
1. Let $f(x) = e^{2\pi i k x}$ on the line, a function in $\mathcal{S}'(\mathbb{R})$. Find $u(x, t)$ and its speed. Compare with the speed of the packet.
2. Let $u$ solve @eq:fpde-schrodinger. Which equation does $\overline{u(x, -t)}$ solve?
3. Can the solution for some $f \in \mathcal{S}(\mathbb{R}^n)$, $f \ne 0$, tend to $0$ in $L^2$ as $t \to \infty$?
:::
