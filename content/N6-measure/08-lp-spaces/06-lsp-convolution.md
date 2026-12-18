---
title: Convolution and mollifiers
---

Chapter 7 defined the convolution $(f * g)(x) = \int f(x - y) \, g(y) \, dy$ of two integrable functions on $\mathbb{R}^n$ (@def:fub-convolution). The same formula defines $f * g$ for $f \in L^1$ and $g \in L^p$, at each $x$ where the integral converges absolutely. By @prop:lint-translation, the change of variable $y \mapsto x - y$ gives $(f * g)(x) = \int f(y) \, g(x - y) \, dy$. So $f * g$ is a mean of translates of $g$, with the weights $f(y)$.

## Young's inequality

::: proposition prop:lsp-young-convolution (Young's inequality for convolution)
Let $1 \le p \le \infty$, $f \in L^1(\mathbb{R}^n)$ and $g \in L^p(\mathbb{R}^n)$. Then $(f * g)(x)$ converges absolutely for almost every $x$, and
$$ \lVert f * g \rVert_p \le \lVert f \rVert_1 \, \lVert g \rVert_p . $$ {#eq:lsp-young-convolution}
:::

::: proof
For $p = \infty$, $\int |f(y)| \, |g(x - y)| \, dy \le \lVert f \rVert_1 \lVert g \rVert_\infty$ at every $x$. Let $p < \infty$, with $q$ the conjugate of $p$, and let $F(x) = \int |f(y)| \, |g(x - y)| \, dy$. For $p > 1$, write $|f| \, |g(x - \cdot)| = |f|^{1/q} \cdot |f|^{1/p} |g(x - \cdot)|$. Hölder's inequality gives
$$ F(x)^p \le \lVert f \rVert_1^{p/q} \int |f(y)| \, |g(x - y)|^p \, dy , $$
and for $p = 1$, where $\frac{p}{q} = 0$, this is an equality. Integrate over $x$, and change the order by Tonelli's theorem, with Borel versions of $f$ and $g$ as in @prop:fub-convolution-l1:
$$ \int F^p \le \lVert f \rVert_1^{p/q} \int |f(y)| \Big( \int |g(x - y)|^p \, dx \Big) dy = \lVert f \rVert_1^{p/q + 1} \lVert g \rVert_p^p = \lVert f \rVert_1^p \, \lVert g \rVert_p^p . $$
So $F < \infty$ almost everywhere, and $|f * g| \le F$ gives @eq:lsp-young-convolution.
:::

## Mollifiers

Convolution with a narrow bump of total mass $1$ replaces each value of $g$ by a mean of nearby values. This smooths $g$ and changes it little.

::: definition def:lsp-mollifier (Mollifier)
A **mollifier** on $\mathbb{R}^n$ is a function $\varphi \ge 0$ with derivatives of all orders, which is $0$ for $|x| \ge 1$ and has $\int \varphi = 1$. For $\varepsilon > 0$ it gives $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x / \varepsilon)$.
:::

The function $\varphi_\varepsilon$ is $0$ for $|x| \ge \varepsilon$, and $\int \varphi_\varepsilon = 1$ by @prop:lint-translation. The standard example is $\varphi(x) = c \, e^{-1/(1 - |x|^2)}$ for $|x| < 1$ and $\varphi(x) = 0$ otherwise. Like $e^{-1/t}$ at $t = 0$, it has derivatives of all orders. On $\mathbb{R}$ the constant is $c \approx 2.2523$.

Take $g = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Then $(g * \varphi_\varepsilon)(x) = \int_{x - 1}^{x} \varphi_\varepsilon(y) \, dy$, which rises from $0$ to $1$ on $[-\varepsilon, \varepsilon]$ and falls back on $[1 - \varepsilon, 1 + \varepsilon]$. @fig:lsp-mollifier draws it for three $\varepsilon$.

::: figure fig:lsp-mollifier {fig=n6-lsp-mollifier width=0.95}
Left: the mollifiers $\varphi_\varepsilon$ on $\mathbb{R}$ for $\varepsilon = \frac12, \frac14, \frac18$, each with area $1$. Right: $\mathbf{1}_{[0, 1]}$ (dashed) and its smoothings $\mathbf{1}_{[0, 1]} * \varphi_\varepsilon$ for the same $\varepsilon$. Each smoothing differs from $\mathbf{1}_{[0, 1]}$ only within $\varepsilon$ of the two jumps.
:::

For $\varepsilon \le \frac12$ the $L^1$ error is $2 \varepsilon \int |y| \varphi(y) \, dy \approx 0.669 \, \varepsilon$ (@exr:lsp-mollify-error). @alg:lsp-mollify finds it on a grid.

::: algorithm alg:lsp-mollify (Smoothing a step function)
1. given $\varepsilon$ and the grid step $h = \frac1N$
2. list the points $y_j = j h$ with $|y_j| < \varepsilon$, and the weights $w_j = \varphi(y_j / \varepsilon)$, divided by their sum
3. for each midpoint $x_i$ of the grid on $[-1, 2]$
4. | set $u_i = \sum_j w_j \, g(x_i - y_j)$ with $g = \mathbf{1}_{[0, 1]}$
5. return $E = h \sum_i |u_i - g(x_i)|$, the $L^1$ error
:::

Steps 2 to 5 are these lines of the Go package `lp`.

```go file=examples/N6/lp/lp.go region=mollify
var ys, ws []float64
total := 0.0
for j := -n; j <= n; j++ {
    y := float64(j) * h
    if w := Bump(y / eps); w > 0 {
        ys, ws = append(ys, y), append(ws, w)
        total += w
    }
}
errL1 := 0.0
for i := 0; i < 3*n; i++ {
    x := -1 + (float64(i)+0.5)*h
    u := 0.0
    for j, y := range ys {
        u += ws[j] / total * f(x-y)
    }
    errL1 += math.Abs(u-f(x)) * h
}
```

With $N = 4096$ it returns about $0.334$, $0.167$, $0.084$ and $0.042$ for $\varepsilon = \frac12, \frac14, \frac18, \frac1{16}$. The error halves with $\varepsilon$, and the tests of the package check it against $0.669 \, \varepsilon$.

::: proposition prop:lsp-mollify (Mollification)
Let $\varphi$ be a mollifier, $1 \le p < \infty$ and $g \in L^p(\mathbb{R}^n)$. Then $g * \varphi_\varepsilon$ is defined and continuous on all of $\mathbb{R}^n$, and $\lVert g * \varphi_\varepsilon - g \rVert_p \to 0$ as $\varepsilon \to 0$.
:::

::: proof
Let $q$ be the conjugate of $p$. By Hölder's inequality, $\int |g(x - y)| \varphi_\varepsilon(y) \, dy \le \lVert g \rVert_p \lVert \varphi_\varepsilon \rVert_q$, which is finite. So $g * \varphi_\varepsilon(x)$ is defined at every $x$, and in the same way
$$ |g * \varphi_\varepsilon(x + h) - g * \varphi_\varepsilon(x)| \le \int |g(x + h - y) - g(x - y)| \, \varphi_\varepsilon(y) \, dy \le \lVert \tau_h g - g \rVert_p \lVert \varphi_\varepsilon \rVert_q , $$
which tends to $0$ as $h \to 0$ by @prop:lsp-translation.

For the second claim, $g * \varphi_\varepsilon(x) - g(x) = \int \big( g(x - y) - g(x) \big) \varphi_\varepsilon(y) \, dy$, since $\int \varphi_\varepsilon = 1$. The measure $\varphi_\varepsilon(y) \, dy$ is a probability measure, and $t \mapsto |t|^p$ is convex. So Jensen's inequality gives, for almost every $x$,
$$ |g * \varphi_\varepsilon(x) - g(x)|^p \le \int |g(x - y) - g(x)|^p \, \varphi_\varepsilon(y) \, dy . $$
Integrate over $x$ and use Tonelli's theorem:
$$ \lVert g * \varphi_\varepsilon - g \rVert_p^p \le \int \lVert \tau_{-y} g - g \rVert_p^p \, \varphi_\varepsilon(y) \, dy \le \sup_{|y| \le \varepsilon} \lVert \tau_{-y} g - g \rVert_p^p , $$ {#eq:lsp-mollify-bound}
which tends to $0$ as $\varepsilon \to 0$ by @prop:lsp-translation.
:::

In fact $g * \varphi_\varepsilon$ has derivatives of all orders: differentiate $\int g(y) \varphi_\varepsilon(x - y) \, dy$ under the integral sign (@thm:mct-parameter-derivative). Near a point $x_0$, the envelope is $|g|$ on the ball $|y - x_0| \le \varepsilon + 1$ times a bound on the derivative of $\varphi_\varepsilon$, and $|g|$ is integrable on a ball by @prop:lsp-inclusions. If $g$ is $0$ outside a bounded set, so is $g * \varphi_\varepsilon$. With @thm:lsp-dense this shows that the functions with compact support and derivatives of all orders are dense in $L^p(\mathbb{R}^n)$ for $p < \infty$.

::: check chk:lsp-convolution
1. Let $f = \mathbf{1}_{[0, 1]}$ and $g = \mathbf{1}_{[0, 2]}$. Check @eq:lsp-young-convolution for $p = \infty$ and for $p = 1$.
2. Where is $\mathbf{1}_{[0, 1]} * \varphi_\varepsilon$ equal to $1$, for $\varepsilon < \frac12$?
3. Why is $g * \varphi_\varepsilon(x)$ defined at every $x$, and not only almost everywhere?
:::
