---
title: The wave equation
---

The **wave equation** is $u_{tt} = \Delta u$ for a function $u(x, t)$ with $x \in \mathbb{R}^n$ and $t \in \mathbb{R}$. It describes a string for $n = 1$, a membrane for $n = 2$ and sound for $n = 3$, in units in which the speed of the waves is $1$. The data are the position $u = f$ and the velocity $u_t = g$ at $t = 0$. At the frequency $\xi$ the equation is $\hat u_{tt} = -(2\pi|\xi|)^2 \hat u$, with the solution $\hat u(\cdot, t) = C_t \hat f + S_t \hat g$, where
$$ C_t(\xi) = \cos(2\pi t |\xi|) , \qquad S_t(\xi) = \frac{\sin(2\pi t |\xi|)}{2\pi |\xi|} , \qquad S_t(0) = t . $$ {#eq:fpde-wave-factors}

## The solution

The function $|\xi|$ has no derivative at $0$, but $C_t$ and $S_t$ have derivatives of all orders. Their power series are
$$ C_t(\xi) = \sum_{j \ge 0} \frac{(-1)^j (2\pi t)^{2j}}{(2j)!} \, |\xi|^{2j} , \qquad S_t(\xi) = \sum_{j \ge 0} \frac{(-1)^j (2\pi)^{2j} t^{2j + 1}}{(2j + 1)!} \, |\xi|^{2j} . $$
They contain only even powers of $|\xi|$, and $|\xi|^2 = \xi_1^2 + \dots + \xi_n^2$ is a polynomial. For $|\xi| \ge 1$ each derivative of $|\xi|$ of order at least $1$ is bounded. So each derivative of $C_t$ and $S_t$ in $\xi$ is bounded, uniformly for $|t| \le T$. Hence $C_t$ and $S_t$ are of temperate growth and act on $\mathcal{S}'(\mathbb{R}^n)$.

::: theorem thm:fpde-wave (The wave equation)
Let $f, g \in \mathcal{S}'(\mathbb{R}^n)$.

1. There is exactly one family $u(t) \in \mathcal{S}'(\mathbb{R}^n)$, $t \in \mathbb{R}$, with $u''(t) = \Delta u(t)$, $u(0) = f$ and $u'(0) = g$, such that $u(t)$ and $u'(t)$ are bounded families on each interval $[-T, T]$. It is given by $\hat u(t) = C_t \hat f + S_t \hat g$.
2. If $f, g \in \mathcal{S}(\mathbb{R}^n)$, then $u$ is a function with derivatives of all orders on $\mathbb{R}^n \times \mathbb{R}$, $u_{tt} = \Delta u$, and $u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$ for each $t$.
:::

::: proof
The plan is to move $C_t$ and $S_t$ to the test function for existence, and to test with a solution that runs backwards for uniqueness.

Existence. Let $\psi \in \mathcal{S}(\mathbb{R}^n)$. By the bounds above, $q_N(C_t \psi)$ and $q_N(S_t \psi)$ are at most $C q_N(\psi)$ for $|t| \le T$. By Taylor's formula in $t$, $C_t \psi$ and $S_t \psi$ have derivatives with respect to $t$ in $\mathcal{S}(\mathbb{R}^n)$, namely $-4\pi^2 |\xi|^2 S_t \psi$ and $C_t \psi$. So $\hat u(t)(\psi) = \hat f(C_t \psi) + \hat g(S_t \psi)$ has the second derivative $\hat u(t)(-4\pi^2 |\xi|^2 \psi)$, with the values $\hat f(\psi)$ and $\hat g(\psi)$ of the function and its derivative at $t = 0$. The inverse transform gives $u$, with $u$ and $u'$ bounded on $[-T, T]$.

Uniqueness. Let $u$ be any such family, fix $t$, and let $\varphi_s = S_{t - s} \psi$. Then $\varphi_s' = -C_{t - s} \psi$ and $\varphi_s'' = -4\pi^2 |\xi|^2 \varphi_s$. By @lem:fpde-product the function $G(s) = \hat u'(s)(\varphi_s) - \hat u(s)(\varphi_s')$ has the derivative
$$ G'(s) = \hat u''(s)(\varphi_s) - \hat u(s)(\varphi_s'') = \hat u(s)\big( -4\pi^2 |\xi|^2 \varphi_s + 4\pi^2 |\xi|^2 \varphi_s \big) = 0 . $$
At $s = t$ we have $\varphi_t = 0$ and $\varphi_t' = -\psi$, so $G(t) = \hat u(t)(\psi)$. At $s = 0$ we get $G(0) = \hat g(S_t \psi) + \hat f(C_t \psi)$. Since $G(t) = G(0)$, the data determine $\hat u(t)$.

Part 2. Now $\hat u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$, so $u(\cdot, t) \in \mathcal{S}(\mathbb{R}^n)$ and $u(x, t) = \int \hat u(\xi, t) e^{2\pi i x \cdot \xi} \, d\xi$. All derivatives in $x$ and $t$ may be taken under the integral (@thm:mct-parameter-derivative).
:::

## One dimension

::: proposition prop:fpde-dalembert (d'Alembert's formula)
Let $n = 1$, let $f$ be of class $C^2$ and $g$ of class $C^1$ on $\mathbb{R}$. Then
$$ u(x, t) = \frac{f(x + t) + f(x - t)}{2} + \frac12 \int_{x - t}^{x + t} g(y) \, dy $$ {#eq:fpde-dalembert}
is of class $C^2$, and it is the only $C^2$ solution of $u_{tt} = u_{xx}$ on $\mathbb{R}^2$ with $u(x, 0) = f(x)$ and $u_t(x, 0) = g(x)$. For $f, g \in \mathcal{S}(\mathbb{R})$ it is the solution of @thm:fpde-wave.
:::

::: proof
Two derivatives show that @eq:fpde-dalembert is a solution with these data. Let $u$ be any $C^2$ solution, and $w = u_t + u_x$. Then $w_t - w_x = u_{tt} - u_{xx} = 0$. So $w$ is constant on the lines where $x + t$ is constant, and $w(x, t) = h(x + t)$ with $h = g + f'$. On a line $x = a + s$, $t = s$, the function $u$ has the derivative $w = h(a + 2s)$ in $s$. We integrate from $0$ to $t$, with $a = x - t$:
$$ u(x, t) = f(x - t) + \int_0^t h(x - t + 2s) \, ds = f(x - t) + \frac12 \int_{x - t}^{x + t} \big( g(y) + f'(y) \big) \, dy . $$
This is @eq:fpde-dalembert. The function of @thm:fpde-wave is a $C^2$ solution too, so it is the same.
:::

The transform shows the same formula in its own way. We have $C_t(\xi) = \frac12 (e^{2\pi i t \xi} + e^{-2\pi i t \xi})$, which is half the sum of two translations. And $S_t(\xi) = \frac{\sin 2\pi t \xi}{2\pi \xi}$ is the transform of $\frac12 \mathbf{1}_{[-t, t]}$ for $t > 0$. @fig:fpde-wave shows the two terms.

::: figure fig:fpde-wave {fig=n8-fpde-wave width=0.95}
The two parts of d'Alembert's formula at $t = 0$ (thin), $1$ and $2.5$. Left: $f = e^{-\pi x^2}$, $g = 0$. The bump splits into two of half the height. Right: $f = 0$, $g = e^{-\pi x^2}$. The solution rises to $\frac12$ and stays there between the two fronts.
:::

The value $u(x, t)$ depends only on the data in $[x - t, x + t]$. So a signal travels at most at the speed $1$. The wave equation does not smooth: if $g = 0$ and $f$ has one corner, then $u$ has two corners at each time $t \ne 0$.

## Energy

::: proposition prop:fpde-wave-energy (The energy is constant)
Let $f \in H^1(\mathbb{R}^n)$, $g \in L^2(\mathbb{R}^n)$, and let $u$ be the solution of @thm:fpde-wave. Then $u(t) \in H^1(\mathbb{R}^n)$ and $u'(t) \in L^2(\mathbb{R}^n)$ for each $t$, and the energy
$$ E(t) = \frac12 \int_{\mathbb{R}^n} \big( |u'(t)|^2 + |\nabla u(t)|^2 \big) \, dx $$
does not depend on $t$.
:::

::: proof
Let $a(t) = 2\pi |\xi| \, \hat u(t)$, $b(t) = \hat u'(t)$ and $\alpha = 2\pi t |\xi|$. By @eq:fpde-wave-factors,
$$ a(t) = \cos \alpha \; a(0) + \sin \alpha \; b(0) , \qquad b(t) = -\sin \alpha \; a(0) + \cos \alpha \; b(0) . $$
Here $a(0) = 2\pi|\xi| \hat f$ and $b(0) = \hat g$ are in $L^2(\mathbb{R}^n)$, so $a(t)$ and $b(t)$ are too. Also $\hat u(t) \in L^2(\mathbb{R}^n)$, because $|C_t| \le 1$ and $|S_t| \le |t|$. The matrix is a rotation, so $|a(t)|^2 + |b(t)|^2 = |a(0)|^2 + |b(0)|^2$ at almost every $\xi$. By Plancherel's theorem $\int |\nabla u(t)|^2 = \int |a(t)|^2$ and $\int |u'(t)|^2 = \int |b(t)|^2$. We integrate over $\xi$.
:::

So the energy at each frequency is constant, and at each frequency it moves back and forth between the two terms. The heat equation has nothing like this: there $\lVert u(\cdot, t) \rVert_2$ falls.

## Three dimensions

For $n = 3$ let $M_t h(x)$ be the mean of $h$ over the sphere $|y - x| = t$. If $f$ is of class $C^3$ and $g$ of class $C^2$, then for $t > 0$ the solution is given by Kirchhoff's formula
$$ u(x, t) = \frac{\partial}{\partial t} \big( t \, M_t f(x) \big) + t \, M_t g(x) . $$ {#eq:fpde-kirchhoff}
We only state it here [@kirchhoff1883], [@evans2010, Section 2.4.1]. @exr:fpde-kirchhoff derives it for data in $\mathcal{S}(\mathbb{R}^3)$, and N9 proves it as stated by means over spheres.

Let $f$ and $g$ vanish outside the ball of radius $r$ about $0$. The sphere of radius $t$ about $x$ meets this ball only if $t - r \le |x| \le t + r$. So outside this shell $u(x, t) = 0$ (@fig:fpde-light-cone). A listener at the distance $|x| > r$ hears nothing before the time $|x| - r$, and nothing after $|x| + r$. This is the *sharp front*: a short sound stays short.

::: figure fig:fpde-light-cone {fig=n8-fpde-light-cone width=0.75}
Waves in $\mathbb{R}^3$ from data in the ball of radius $r = \frac12$, on the slice $x_2 = x_3 = 0$. The solution can be nonzero only in the shaded set $t - r \le |x| \le t + r$. The dashed lines are $|x| = t$. A listener at $x_1 = 2$ hears the wave from $t = 1.5$ to $t = 2.5$.
:::

The front is not sharp in every dimension. For $n = 1$ the first term of @eq:fpde-dalembert has a sharp front. The second does not: for $g \ge 0$ the value behind the front stays at $\frac12 \int g$, as on the right of @fig:fpde-wave. For $n = 2$ the solution uses the data in the whole disc $|y - x| \le t$, and a wave on a membrane leaves a tail. In every dimension the speed is at most $1$. We state this for $n \ge 2$, and N9 proves it from the energy in a cone.

::: algorithm alg:fpde-wave (The wave equation by two factors)
1. input: samples $f_j$ and $g_j$ on $[-\frac L2, \frac L2)$ as in @alg:fpde-heat, and a time $t$
2. $c, d \leftarrow$ the fast transforms of $f$ and $g$
3. for each $k$ with its frequency $\xi$: $w \leftarrow 2\pi|\xi|$; $s \leftarrow \sin(wt)/w$ if $w > 0$, else $t$; $c_k \leftarrow \cos(wt) \, c_k + s \, d_k$
4. return the inverse fast transform of $c$
:::

```go file=examples/N8/pde/pde.go region=wave
```

The answer is right as long as no wave from a copy next door has arrived. There is no error in $t$: one step reaches any time.

::: check chk:fpde-wave
1. Let $n = 1$, $f = 0$, and let $g$ be the indicator of $[-1, 1]$. Find $u(0, t)$ for $t > 0$.
2. Why is $\sin(2\pi t|\xi|)$ without the denominator not of temperate growth?
3. Let $f \in L^2(\mathbb{R}^n)$ and $g = 0$. Show that $\lVert u(t) \rVert_2 \le \lVert f \rVert_2$. Is there equality?
:::
