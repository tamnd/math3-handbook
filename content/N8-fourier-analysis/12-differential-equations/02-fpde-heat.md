---
title: The heat equation on the whole space
---

We solve $u_t = \Delta u$ on $\mathbb{R}^n$ for $t > 0$ with $u = f$ at $t = 0$. The factor $e^{-4\pi^2 t |\xi|^2}$ of the table is the transform of a Gaussian that we know. In @eq:ftr-gauss-kernel take $\delta = 4\pi t$.

::: definition def:fpde-heat-kernel (Heat kernel)
The **heat kernel** on $\mathbb{R}^n$ is the family of functions
$$ K_t(x) = \frac{1}{(4\pi t)^{n/2}} \, e^{-|x|^2/(4t)} , \qquad t > 0 , \qquad \text{with } \hat K_t(\xi) = e^{-4\pi^2 t |\xi|^2} . $$ {#eq:fpde-heat-kernel}
:::

::: proposition prop:fpde-heat-good-kernel (The heat kernel is a good kernel)
1. $K_t > 0$ and $\int_{\mathbb{R}^n} K_t = 1$ for each $t > 0$.
2. For each $\delta > 0$, $\int_{|x| \ge \delta} K_t(x) \, dx \to 0$ as $t \to 0$.
3. $K_s * K_t = K_{s + t}$ for $s, t > 0$.
4. As a function of $x$ and $t > 0$, $K_t$ has derivatives of all orders, and $\partial_t K_t = \Delta K_t$.
:::

::: proof
The integral is $\hat K_t(0) = 1$. For part 2, substitute $x = \sqrt t \, z$. The integral becomes $\int_{|z| \ge \delta/\sqrt t} K_1(z) \, dz$, the tail of an integrable function. For part 3, both sides have the transform $e^{-4\pi^2 (s + t) |\xi|^2}$ by @thm:ftr-convolution, and @cor:ftr-injective applies. For part 4, differentiate:
$$ \partial_t K_t = \Big( \frac{|x|^2}{4t^2} - \frac{n}{2t} \Big) K_t , \qquad \partial_j^2 K_t = \Big( \frac{x_j^2}{4t^2} - \frac{1}{2t} \Big) K_t , $$
and the sum over $j$ of the second formula is the first.
:::

@fig:fpde-heat shows the kernel on the line. The width grows like $\sqrt t$: in a time $4t$ heat spreads only twice as far as in the time $t$.

::: figure fig:fpde-heat {fig=n8-fpde-heat width=0.8}
The heat kernel on $\mathbb{R}$ at the times $t = 0.01$, $0.1$ and $1$. The heights at $0$ are $2.821$, $0.892$ and $0.282$, and each area is $1$.
:::

The next lemma extends @prop:lsp-mollify to kernels without compact support. It serves here with $K = K_1$ and $\varepsilon = \sqrt t$, since $K_t(x) = \varepsilon^{-n} K_1(x/\varepsilon)$. Section 12.4 uses it again.

::: lemma lem:fpde-means (Means with a positive kernel)
Let $K \ge 0$ on $\mathbb{R}^n$ with $\int K = 1$, and let $K_\varepsilon(x) = \varepsilon^{-n} K(x/\varepsilon)$ for $\varepsilon > 0$.

1. Let $f \in L^p(\mathbb{R}^n)$ with $1 \le p < \infty$. Then $\lVert K_\varepsilon * f \rVert_p \le \lVert f \rVert_p$, and $K_\varepsilon * f \to f$ in $L^p$ as $\varepsilon \to 0$.
2. Let $f$ be bounded and measurable. Then $|K_\varepsilon * f| \le \sup |f|$. If $f$ is continuous at $x_0$, then $(K_\varepsilon * f)(x) \to f(x_0)$ as $(x, \varepsilon) \to (x_0, 0)$. If $f$ is uniformly continuous, then $K_\varepsilon * f \to f$ uniformly.
:::

::: proof
Part 1. The bound is Young's inequality. With $y = \varepsilon z$ we get $(K_\varepsilon * f)(x) - f(x) = \int K(z) \big( f(x - \varepsilon z) - f(x) \big) \, dz$. Here $K(z) \, dz$ is a probability measure, so Jensen's inequality and Tonelli's theorem give
$$ \lVert K_\varepsilon * f - f \rVert_p^p \le \int K(z) \, \lVert f(\cdot - \varepsilon z) - f \rVert_p^p \, dz . $$
For each $z$ the norm tends to $0$ (@prop:lsp-translation), and its $p$-th power is at most $2^p \lVert f \rVert_p^p$. Dominated convergence finishes the proof.

Part 2. We have $|(K_\varepsilon * f)(x) - f(x_0)| \le \int K(z) \, |f(x - \varepsilon z) - f(x_0)| \, dz$. The integrand is at most $2 \sup |f| \, K(z)$, and for each $z$ it tends to $0$ as $(x, \varepsilon) \to (x_0, 0)$. Dominated convergence applies along every sequence. If $f$ is uniformly continuous, then $\sup_x |f(x - \varepsilon z) - f(x)|$ tends to $0$ for each $z$, and the same argument gives the uniform claim.
:::

## The solution

For $f \in \mathcal{S}'(\mathbb{R}^n)$ the convolution $K_t * f$ is the function $x \mapsto f(K_t(x - \cdot))$ of Chapter 8. If $f \in L^p$, it is the integral $\int K_t(x - y) f(y) \, dy$.

::: theorem thm:fpde-heat (The heat equation on the whole space)
Let $f \in \mathcal{S}'(\mathbb{R}^n)$ and $u(\cdot, t) = K_t * f$ for $t > 0$.

1. The function $u$ has derivatives of all orders on $\mathbb{R}^n \times (0, \infty)$, $u_t = \Delta u$, and $u(\cdot, t)$ has the transform $e^{-4\pi^2 t |\xi|^2} \hat f$.
2. As $t \to 0$, $u(\cdot, t) \to f$ in $\mathcal{S}'(\mathbb{R}^n)$. If $f \in \mathcal{S}(\mathbb{R}^n)$, then $u(\cdot, t) \to f$ in $\mathcal{S}(\mathbb{R}^n)$.
3. If $f \in L^p(\mathbb{R}^n)$ with $1 \le p < \infty$, then $\lVert u(\cdot, t) \rVert_p \le \lVert f \rVert_p$, and $u(\cdot, t) \to f$ in $L^p$.
4. If $f \in L^\infty(\mathbb{R}^n)$, then $|u| \le \lVert f \rVert_\infty$, and $u(x, t) \to f(x_0)$ as $(x, t) \to (x_0, 0)$ at each point $x_0$ where $f$ is continuous. If $f$ is bounded and uniformly continuous, then $u(\cdot, t) \to f$ uniformly.
:::

::: proof
The plan is to move all derivatives in part 1 to the kernel, to prove part 2 on the side of the frequencies, and to take parts 3 and 4 from the lemma.

Part 1. Let $k(x, t; y) = K_t(x - y)$. Each derivative of $k$ in $x$, $t$ and $y$ is a polynomial in $x - y$ and powers of $\frac1t$, times $k$. So for $(x, t)$ in a compact set $M \subset \mathbb{R}^n \times (0, \infty)$ it is at most $C_m (1 + |y|)^{-m}$, for every $m$. By Taylor's formula the difference quotients of $k$ in $x_j$ and in $t$ tend to the derivatives in $\mathcal{S}(\mathbb{R}^n)$, as functions of $y$. The functional $f$ is continuous on $\mathcal{S}(\mathbb{R}^n)$. So $u(x, t) = f(k(x, t; \cdot))$ has the partial derivatives $f(\partial_{x_j} k)$ and $f(\partial_t k)$. The same step applies to these, so $u$ has derivatives of all orders. In particular
$$ u_t - \Delta u = f \big( \partial_t k - \Delta_x k \big) = 0 . $$
The transform is part 3 of @prop:tdis-rules.

Part 2. Let $g_t(\xi) = e^{-4\pi^2 t |\xi|^2}$ and $\psi \in \mathcal{S}(\mathbb{R}^n)$. We claim that $g_t \psi \to \psi$ in $\mathcal{S}(\mathbb{R}^n)$. For $0 < t \le 1$ we have $|g_t - 1| \le 4\pi^2 t |\xi|^2$. Each derivative of $g_t$ of order at least $1$ is $t \, g_t$ times a polynomial in $t$ and $\xi$. So all derivatives of $g_t - 1$ are at most $t$ times a power of $1 + |\xi|$, up to a constant, and Leibniz's rule gives the claim. For $f \in \mathcal{S}(\mathbb{R}^n)$ it gives $\hat u(\cdot, t) = g_t \hat f \to \hat f$ in $\mathcal{S}(\mathbb{R}^n)$, and the inverse transform is continuous there (@thm:ftr-schwartz-invariant). For $f \in \mathcal{S}'(\mathbb{R}^n)$ it gives $(g_t \hat f)(\psi) = \hat f(g_t \psi) \to \hat f(\psi)$, and @thm:tdis-isomorphism applies.

Parts 3 and 4 are @lem:fpde-means with $K = K_1$ and $\varepsilon = \sqrt t$. A change of $f$ on a null set does not change $K_t * f$, so $\sup |f|$ can be replaced by $\lVert f \rVert_\infty$.
:::

Part 3 fails for $p = \infty$. Every $u(\cdot, t)$ is continuous, and a uniform limit of continuous functions is continuous. So the indicator of $[-1, 1]$ is not the limit of its $u(\cdot, t)$ in $L^\infty$.

::: corollary cor:fpde-heat-smoothing (Smoothing)
Let $t > 0$.

1. For every $f \in \mathcal{S}'(\mathbb{R}^n)$, $K_t * f$ is a function of temperate growth, with derivatives of all orders.
2. If $f \in L^p(\mathbb{R}^n)$ with $1 \le p \le \infty$, then $|(K_t * f)(x)| \le (4\pi t)^{-n/(2p)} \lVert f \rVert_p$ for all $x$.
3. If $f \ge 0$ is bounded or integrable and not $0$ almost everywhere, then $(K_t * f)(x) > 0$ for all $x$.
:::

::: proof
Part 1 is @prop:tdis-convolution-smooth. For part 2 let $q$ be the conjugate exponent of $p$. If $q < \infty$, then $\int K_t^q \le (\sup K_t)^{q - 1} \int K_t = (4\pi t)^{-n(q - 1)/2}$. So $\lVert K_t \rVert_q \le (4\pi t)^{-n/(2p)}$, also for $q = \infty$, and Hölder's inequality finishes. In part 3 the integrand $K_t(x - y) f(y)$ is positive on a set of positive measure.
:::

::: example ex:fpde-heat-box (A hot segment)
Let $f = \mathbf{1}_{[-1, 1]}$ on the line. Then
$$ u(x, t) = \int_{-1}^{1} K_t(x - y) \, dy = \frac{1}{\sqrt \pi} \int_{(x - 1)/(2\sqrt t)}^{(x + 1)/(2\sqrt t)} e^{-s^2} \, ds . $$
At the edge $x = 1$ the limit for $t \to 0$ is $\frac12$, the mean of the two sides. At the center, $u(0, 0.1) = 0.975$ and $u(0, 1) = 0.520$. At $x = 3$ and $t = 0.01$ the temperature is about $10^{-45}$: very small, but not $0$. By part 3 of @cor:fpde-heat-smoothing heat has no greatest speed. @fig:fpde-heat-solution shows the curves.
:::

::: figure fig:fpde-heat-solution {fig=n8-fpde-heat-solution width=0.8}
The temperature that starts as the indicator of $[-1, 1]$ (thin), at $t = 0.01$, $0.1$ and $1$. The values at $x = 0$ are $1.000$, $0.975$ and $0.520$. All curves have the area $2$.
:::

## Uniqueness

::: proposition prop:fpde-heat-uniqueness (Uniqueness for polynomial growth)
Let $T > 0$, and let $u$ be continuous on $\mathbb{R}^n \times [0, T]$. Let $u_t$ and the derivatives of $u$ in $x$ up to order $2$ be continuous on $\mathbb{R}^n \times (0, T)$, with $u_t = \Delta u$ there. Suppose that
$$ |u(x, t)| \le C (1 + |x|)^N \qquad \text{for all } x \in \mathbb{R}^n , \ 0 \le t \le T . $$ {#eq:fpde-growth}
Then $u(\cdot, t) = K_t * f$ for $0 < t \le T$, where $f = u(\cdot, 0)$.
:::

::: proof
Let $u(t)$ be the tempered distribution $\psi \mapsto \int u(x, t) \psi(x) \, dx$. By @eq:fpde-growth these form a bounded family on $[0, T]$, and $t \mapsto u(t)(\psi)$ is continuous by dominated convergence.

First let $\psi \in C_c^\infty(\mathbb{R}^n)$. For $0 < t < T$ we may differentiate under the integral and integrate by parts:
$$ \frac{d}{dt} \, u(t)(\psi) = \int \Delta u(x, t) \, \psi(x) \, dx = u(t)(\Delta \psi) . $$
So $u(t)(\psi) = u(0)(\psi) + \int_0^t u(s)(\Delta \psi) \, ds$ for $0 \le t \le T$. Both sides are bounded by a constant times some $q_m(\psi)$, and $C_c^\infty(\mathbb{R}^n)$ is dense in $\mathcal{S}(\mathbb{R}^n)$ (@lem:tdis-dense). Hence the formula holds for all $\psi \in \mathcal{S}(\mathbb{R}^n)$, and so does the formula for the derivative. For the transforms it says that $\hat u'(t) = -4\pi^2 |\xi|^2 \, \hat u(t)$.

Now let $\chi \in C_c^\infty(\mathbb{R}^n)$ and $\varphi_t = e^{4\pi^2 t |\xi|^2} \chi$. The factor grows fast, but $\chi$ has compact support, so $\varphi_t \in C_c^\infty(\mathbb{R}^n)$ and $\varphi_t' = 4\pi^2 |\xi|^2 \varphi_t$. By @lem:fpde-product the derivative of $\hat u(t)(\varphi_t)$ on $(0, T)$ is $\hat u(t)(-4\pi^2 |\xi|^2 \varphi_t + \varphi_t') = 0$. This function is continuous on $[0, T]$, so $\hat u(t)(\varphi_t) = \hat f(\chi)$. For given $t$, every $\theta \in C_c^\infty(\mathbb{R}^n)$ is $\varphi_t$ for the choice $\chi = e^{-4\pi^2 t |\xi|^2} \theta$. So $\hat u(t) = e^{-4\pi^2 t |\xi|^2} \hat f$ on $C_c^\infty(\mathbb{R}^n)$, and by density on $\mathcal{S}(\mathbb{R}^n)$.
:::

Without a bound such as @eq:fpde-growth, uniqueness fails. Tychonoff found a function $u$ on $\mathbb{R} \times \mathbb{R}$ with derivatives of all orders such that $u_t = u_{xx}$, $u = 0$ for $t \le 0$, and $u \ne 0$ at some points with $t > 0$ [@tychonoff1935b]. By the proposition it grows faster than every polynomial. We state this without proof; @exr:fpde-tychonoff leads to one, and N9 gives the proof in full. The same paper shows that the bound $C e^{a|x|^2}$ still gives uniqueness.

## The program

On a computer we use a large interval $[-\frac L2, \frac L2)$ and $N$ samples. The discrete transform of Chapter 9 takes the function to have the period $L$, so its frequencies are the multiples of $\frac1L$.

::: algorithm alg:fpde-heat (The heat equation on a large interval)
1. input: $N$ samples $f_j = f(x_j)$ with $x_j = -\frac L2 + \frac{jL}{N}$, $N$ a power of $2$, and a time $t > 0$
2. $c \leftarrow$ the fast transform of $f_0, \dots, f_{N - 1}$
3. for $k = 0, \dots, N - 1$: $\xi \leftarrow \frac kL$ if $k \le \frac N2$, else $\frac{k - N}{L}$; $c_k \leftarrow e^{-4\pi^2 t \xi^2} c_k$
4. return the inverse fast transform of $c$
:::

```go file=examples/N8/pde/pde.go region=heat
```

The program solves the equation for the periodic function $\sum_m f(x + mL)$. So its error is the heat that comes in from the copies next door. @exr:fpde-heat-compute measures it.

::: check chk:fpde-heat
1. Let $f = K_1$. Find $K_t * f$ without an integral.
2. Let $f(x) = x^2$ on the line. Show that $u = x^2 + 2t$ solves the heat equation. Why is it $K_t * f$?
3. In which sense does $K_t$ itself tend to $\delta$ as $t \to 0$? Is this convergence in $L^1$?
:::
