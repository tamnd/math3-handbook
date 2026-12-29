---
title: Metric regularity
---

Solve $x^2 = y$ for $x$ near $1$ and $y$ near $1$. The solution $\sqrt y$ moves by about $\frac12 \lvert y' - y \rvert$ when $y$ moves to $y'$. A different question is more useful in practice: if $x^2$ is near $y$, is $x$ near a solution? Here $\lvert x - \sqrt y \rvert = \lvert x^2 - y \rvert / (x + \sqrt y)$, so the distance to the solutions is at most a constant times the residual. This estimate is metric regularity. It needs no inverse function, and it makes sense for set-valued maps.

In this section $X$ and $Y$ are Banach spaces. A set-valued map $F \colon X \rightrightarrows Y$ assigns a set $F(x) \subseteq Y$ to each $x$. Its graph is $\operatorname{gra} F = \{ (x, y) : y \in F(x) \}$, and $F^{-1}(y) = \{ x : y \in F(x) \}$. We put $\operatorname{dist}(x, \varnothing) = +\infty$.

## The definition

::: definition def:vrnl-metric-regularity (Metric regularity) {lean="none: Mathlib has no metric regularity of a set-valued map"}
Let $F \colon X \rightrightarrows Y$ and $(\bar x, \bar y) \in \operatorname{gra} F$. The map $F$ is metrically regular at $\bar x$ for $\bar y$ with the constant $\kappa > 0$ if there are neighborhoods $U$ of $\bar x$ and $V$ of $\bar y$ with
$$ \operatorname{dist}(x, F^{-1}(y)) \le \kappa \operatorname{dist}(y, F(x)) \qquad \text{for all } x \in U , \ y \in V . $$ {#eq:vrnl-regular}
The infimum of these constants is the modulus $\operatorname{reg} F(\bar x \mid \bar y)$.
:::

This property is **metric regularity**. The left side of @eq:vrnl-regular is the distance across, from $x$ to the solutions of $y \in F(x')$. The right side is the residual, the distance up from $y$ to the values at $x$ (@fig:vrnl-regularity). The estimate also says that $F^{-1}(y) \ne \varnothing$ for $y \in V$ as soon as $F(x) \ne \varnothing$ for some $x \in U$.

For $F(x) = x^2$ on $\mathbb{R}$ at $\bar x = 1$, $\bar y = 1$, take $U = V = [1 - \delta, 1 + \delta]$ with $0 < \delta < 1$. For $x, y \in U$ the nearest solution of $x'^2 = y$ is $\sqrt y$, and for $y \ne x^2$
$$ \frac{\operatorname{dist}(x, F^{-1}(y))}{\lvert y - x^2 \rvert} = \frac{1}{x + \sqrt y} \le \kappa(\delta) = \frac{1}{(1 - \delta) + \sqrt{1 - \delta}} . $$
The bound is attained at $x = y = 1 - \delta$, so $\kappa(\delta)$ is the best constant for these neighborhoods. For $\delta = 0.1$ it is $0.540926$, and as $\delta \to 0$ it tends to $\frac12$. So $\operatorname{reg} F(1 \mid 1) = \frac12 = 1 / F'(1)$. The function `SquareKappa` checks $\kappa(\delta)$ on a grid.

```go file=examples/C17/variational/variational.go region=square
for i := 0; i < n; i++ {
    x := 1 - delta + 2*delta*float64(i)/float64(n-1)
    for j := 0; j < n; j++ {
        y := 1 - delta + 2*delta*float64(j)/float64(n-1)
        res := math.Abs(y - x*x)
        if res == 0 {
            continue
        }
        d := math.Min(math.Abs(x-math.Sqrt(y)), math.Abs(x+math.Sqrt(y)))
        grid = math.Max(grid, d/res)
    }
}
exact = 1 / ((1 - delta) + math.Sqrt(1-delta))
```

At $\bar x = 0$, $\bar y = 0$ the same map is not metrically regular. For $y < 0$ the set $F^{-1}(y)$ is empty, so the left side of @eq:vrnl-regular is $+\infty$ while the right side is finite. Here $F'(0) = 0$ is not onto.

::: figure fig:vrnl-regularity {fig=c17-vrnl-regularity width=0.8}
The graph of $F(x) = x^2$ near $(1, 1)$. The axes cross at $(0.5, 0.45)$. For the point $(x, y)$, the residual $\lvert y - x^2 \rvert$ is the vertical distance up to the graph, and $\operatorname{dist}(x, F^{-1}(y)) = \lvert x - \sqrt y \rvert$ is the horizontal distance across to it. Their ratio is $1/(x + \sqrt y)$, near $\frac12$.
:::

## The theorem of Lyusternik and Graves

::: theorem thm:vrnl-lyusternik-graves (Lyusternik-Graves theorem) {lean="none: Mathlib has HasStrictFDerivAt.map_nhds_eq_of_surj, which gives the open image but not the distance estimate"}
Let $X$ and $Y$ be Banach spaces, and let $F \colon X \to Y$ be [[strict-derivative|strictly differentiable]] at $\bar x$ with a derivative $A$ that is onto. Let $c$ be a constant of part 2 of @thm:omap-open-mapping for $A$. Then $F$ is metrically regular at $\bar x$ for $F(\bar x)$ with every constant $\kappa > c$. So $\operatorname{reg} F(\bar x \mid F(\bar x)) \le c$.
:::

This is the **Lyusternik-Graves theorem**. The plan of the proof is Newton's method with a frozen derivative. Start at $x$ and correct by a step $h$ with $A h = y - F(x)$ and $\lVert h \rVert \le c \lVert y - F(x) \rVert$. Strict differentiability makes each new residual at most $c \varepsilon$ times the old one. The steps form a convergent geometric series, and its sum bounds the distance from $x$ to a solution.

::: proof
Fix $\varepsilon > 0$ with $q = c \varepsilon < 1$, and put $\kappa = c / (1 - q)$. Every number above $c$ has this form for some $\varepsilon$. By @eq:bder-strict there is a $\delta > 0$ with
$$ \lVert F(u) - F(u') - A (u - u') \rVert \le \varepsilon \lVert u - u' \rVert \qquad \text{for } u, u' \in B(\bar x, \delta) . $$ {#eq:vrnl-strict}
Choose $\alpha, \beta > 0$ with $\alpha + \kappa \bigl( \beta + (\lVert A \rVert + \varepsilon) \alpha \bigr) < \delta$, and put $U = B(\bar x, \alpha)$ and $V = B(F(\bar x), \beta)$.

Let $x \in U$ and $y \in V$, and put $r_0 = \lVert y - F(x) \rVert$. By @eq:vrnl-strict with $u = x$ and $u' = \bar x$,
$$ r_0 \le \lVert y - F(\bar x) \rVert + \lVert F(x) - F(\bar x) \rVert < \beta + (\lVert A \rVert + \varepsilon) \alpha . $$
If $r_0 = 0$, then $x \in F^{-1}(y)$ and the estimate holds. So let $r_0 > 0$. Put $x_0 = x$. Given $x_n$, choose $h_n$ with $A h_n = y - F(x_n)$ and $\lVert h_n \rVert \le c \lVert y - F(x_n) \rVert$, and put $x_{n+1} = x_n + h_n$. We show by induction that
$$ \lVert y - F(x_n) \rVert \le q^n r_0 \quad \text{and} \quad \lVert x_n - x \rVert \le c (1 + q + \cdots + q^{n-1}) r_0 . $$
For $n = 0$ this holds. Assume it for $n$. Then $\lVert h_n \rVert \le c q^n r_0$, and $\lVert x_{n+1} - x \rVert \le c (1 + \cdots + q^n) r_0 < \kappa r_0$. So $x_n$ and $x_{n+1}$ lie in $B(\bar x, \delta)$, as $\alpha + \kappa r_0 < \delta$. Since $A h_n = y - F(x_n)$,
$$ y - F(x_{n+1}) = - \bigl( F(x_{n+1}) - F(x_n) - A h_n \bigr) , $$
and @eq:vrnl-strict gives $\lVert y - F(x_{n+1}) \rVert \le \varepsilon \lVert h_n \rVert \le q^{n+1} r_0$.

The steps satisfy $\sum \lVert h_n \rVert \le \kappa r_0$, so $(x_n)$ is a Cauchy sequence. As $X$ is complete, $x_n \to x'$ with $\lVert x' - x \rVert \le \kappa r_0$ and $x' \in B(\bar x, \delta)$. By @eq:vrnl-strict, $F$ is continuous on $B(\bar x, \delta)$, so $F(x') = \lim F(x_n) = y$. Thus $\operatorname{dist}(x, F^{-1}(y)) \le \lVert x - x' \rVert \le \kappa \lVert y - F(x) \rVert$. The completeness of $Y$ entered through @thm:omap-open-mapping.
:::

Differentiability at $\bar x$ is not enough. Let $F(x) = x + 2 x^2 \sin(1/x)$ with $F(0) = 0$. Then $F'(0) = 1$, but $F'(z) = -1$ at $z = 1/(2 \pi k)$. On $(-\frac12, 0)$ we have $F < 0$, and on $(0, \frac12)$ we have $F > 0$. Let $x_m$ maximize $F$ on $[0, z]$. As $F(0) = 0$ and $F$ decreases near $z$, $x_m$ lies in $(0, z)$. For $r > 0$ every solution of $F(x') = F(x_m) + r$ near $0$ has $x' > z$. So the ratio in @eq:vrnl-regular at $x_m$ and $y = F(x_m) + r$ is at least $(z - x_m)/r$, which is unbounded as $r \downarrow 0$. As $k \to \infty$, $x_m \to 0$, so $F$ is not metrically regular at $0$ for $0$. The proof used @eq:vrnl-strict at pairs of points near $\bar x$, not only at $\bar x$.

Lyusternik proved the tangent space theorem below in 1934, and Graves proved the regularity estimate in 1950. Graves apparently did not know of the earlier result [@ioffe2016; @graves1950].

## Tangent spaces and multipliers

We use the tangent cone of @def:kkt-tangent-cone in $X$ with the same definition: $h \in T_M(\bar x)$ if $x_k = \bar x + t_k h_k \in M$ for some $t_k \downarrow 0$ and $h_k \to h$.

::: corollary cor:vrnl-tangent-space (Lyusternik's tangent space theorem) {lean="none: Mathlib has no tangent cone of a level set in this form"}
Let $F$ be as in @thm:vrnl-lyusternik-graves with $F(\bar x) = 0$, and put $M = F^{-1}(0)$. Then $T_M(\bar x) = \ker A$.
:::

::: proof
Let $h \in T_M(\bar x)$ with $\bar x + t_k h_k \in M$. Then $0 = F(\bar x + t_k h_k) - F(\bar x) = t_k A h_k + o(t_k)$, so $A h_k \to 0$ and $A h = 0$. Conversely let $A h = 0$. Then $F(\bar x + t h) = t A h + o(t) = o(t)$ as $t \downarrow 0$. For small $t$ the point $\bar x + t h$ lies in $U$ and $0$ lies in $V$, so @eq:vrnl-regular gives $\operatorname{dist}(\bar x + t h, M) \le \kappa \lVert F(\bar x + t h) \rVert = o(t)$. Choose $x_t \in M$ with $\lVert x_t - \bar x - t h \rVert \le \operatorname{dist}(\bar x + t h, M) + t^2$. Then $(x_t - \bar x)/t \to h$, so $h \in T_M(\bar x)$.
:::

The hypothesis $F(\bar x) = 0$ only says that $\bar x \in M$. Without the onto derivative the corollary fails. For $F(x) = x_1^2 + x_2^2$ on $\mathbb{R}^2$ the set $M$ is $\{ 0 \}$, so $T_M(0) = \{ 0 \}$, while $\ker F'(0) = \mathbb{R}^2$.

::: theorem thm:vrnl-lagrange (Lagrange multipliers in Banach spaces) {lean="none: the tie to the multiplier rules of Mathlib is left to a later pass"}
Let $F$ be as in @cor:vrnl-tangent-space, and let $f \colon X \to \mathbb{R}$ be Fréchet differentiable at $\bar x$. If $\bar x$ is a local minimizer of $f$ on $M$, then there is exactly one $y^* \in Y^*$ with $f'(\bar x) = y^* \circ A$.
:::

::: proof
Let $h \in \ker A$. By @cor:vrnl-tangent-space, $\bar x + t_k h_k \in M$ with $t_k \downarrow 0$ and $h_k \to h$. For large $k$, $0 \le f(\bar x + t_k h_k) - f(\bar x) = t_k f'(\bar x) h_k + o(t_k)$, so $f'(\bar x) h \ge 0$. With $-h$ in place of $h$, $f'(\bar x) h = 0$. For $y \in Y$ put $y^*(y) = f'(\bar x) h$ for any $h$ with $A h = y$. Two such $h$ differ by an element of $\ker A$, so $y^*$ is well defined, and it is linear. With $\lVert h \rVert \le c \lVert y \rVert$ we get $\lvert y^*(y) \rvert \le c \lVert f'(\bar x) \rVert \lVert y \rVert$. So $y^* \in Y^*$ and $y^* \circ A = f'(\bar x)$. As $A$ is onto, $y^*$ is unique.
:::

The functional $y^*$ is the [[lagrange-multiplier|Lagrange multiplier]], and the rule says that $f - y^* \circ F$ has derivative $0$ at $\bar x$. Here is a case where $Y^*$ is a space of measures. Let $X = C[0, 1] \times \mathbb{R}$ with the norm $\max(\lVert u \rVert_\infty, \lvert s \rvert)$ and $Y = C[0, 1]$. Put
$$ F(u, s)(t) = u(t) - s t , \qquad f(u, s) = \int_0^1 u(t)^2 \, dt - 2 u(1) . $$
The map $F$ is linear and bounded, so $A = F$, and $A(y, 0) = y$ shows that $A$ is onto with $c = 1$. On $M$ we have $u(t) = s t$ and $f = s^2/3 - 2 s$, so the minimizer is $s = 3$, $\bar u(t) = 3 t$. The derivative is $f'(\bar u, 3)(h, \sigma) = 6 \int_0^1 t h(t) \, dt - 2 h(1)$. By @thm:rmk-dual the multiplier is a signed measure $\nu$ on $[0, 1]$, and $y^* \circ A = f'(\bar u, 3)$ reads
$$ \int_0^1 \bigl( h(t) - \sigma t \bigr) \, d\nu(t) = 6 \int_0^1 t h(t) \, dt - 2 h(1) \qquad \text{for all } h, \sigma . $$
The choice $\sigma = 0$ forces $\nu = 6 t \, dt - 2 \delta_1$, where $\delta_1$ is the unit mass at $1$. Then the terms with $\sigma$ agree too, since $\int_0^1 t \, d\nu = 2 - 2 = 0$. The multiplier has the positive density $6 t$ and the negative mass $-2$ at the end point.

For $F(x) = x_1^2 + x_2^2$ and $f(x) = x_1$ the point $0$ minimizes $f$ on $M = \{ 0 \}$. A multiplier would need $(1, 0) = y^* F'(0) = 0$, so none exists. The derivative of $F$ at $0$ is not onto.

::: check chk:vrnl-regularity
1. Find the best constant $\kappa$ of @eq:vrnl-regular for $F(x) = 2 x$ on $\mathbb{R}$, with any neighborhoods.
2. Find $\operatorname{reg} F(-1 \mid 1)$ for $F(x) = x^2$ on $\mathbb{R}$.
3. Use @thm:vrnl-lagrange to find the multiplier for the minimum of $x_1 + x_2$ on the circle $x_1^2 + x_2^2 = 2$.
:::
