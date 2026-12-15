---
title: Peano's existence theorem
---

The theorem of Picard and Lindelöf (@thm:cmap-picard-local) solves $y' = f(t, y)$ when $f$ satisfies a Lipschitz condition in $y$. Without that condition, a solution still exists when $f$ is continuous. Uniqueness can fail, so no contraction can find the solution. The proof instead takes Euler polygons with smaller and smaller steps, and uses the theorem of Arzelà and Ascoli to extract a convergent subsequence.

We work with one real equation. Let $\alpha, r > 0$, and let $f$ be continuous on the rectangle
$$ R = [a, a + \alpha] \times [y_0 - r, y_0 + r] . $$ {#eq:asc-rectangle}
Let $M > 0$ be a number with $|f| \le M$ on $R$, and let $h = \min(\alpha, r/M)$ and $J = [a, a + h]$, as in @thm:cmap-picard-local.

## Euler polygons

For $m \ge 1$ let $\tau = h/m$ and $t_i = a + i\tau$ for $i = 0, \dots, m$. The Euler polygon $\varphi_m$ of @def:euler-method has the values
$$ y_{i+1} = y_i + \tau f(t_i, y_i) \qquad (i = 0, \dots, m - 1) $$ {#eq:asc-euler-step}
at the nodes $t_i$, and it is linear between the nodes.

::: lemma lem:asc-euler-polygons (Euler polygons stay in the rectangle)
Each polygon $\varphi_m$ is defined on $J$, satisfies $|\varphi_m(t) - y_0| \le M(t - a) \le r$, and has slopes at most $M$:
$$ |\varphi_m(t) - \varphi_m(t')| \le M |t - t'| \qquad (t, t' \in J) . $$ {#eq:asc-euler-lipschitz}
Let $g_m(s) = f(t_i, y_i)$ for $t_i \le s < t_{i+1}$, and $g_m(t_m) = f(t_{m-1}, y_{m-1})$. Then
$$ \varphi_m(t) = y_0 + \int_a^t g_m(s) \, ds \qquad (t \in J) . $$ {#eq:asc-euler-integral}
:::

::: proof
We show by induction on $i$ that $|y_i - y_0| \le M(t_i - a)$. This holds for $i = 0$. If it holds for $i < m$, then $|y_i - y_0| \le Mh \le r$, so $(t_i, y_i) \in R$ and $|f(t_i, y_i)| \le M$. Then @eq:asc-euler-step gives $|y_{i+1} - y_0| \le M(t_i - a) + M\tau = M(t_{i+1} - a)$. So each segment has a slope $f(t_i, y_i)$ of absolute value at most $M$, which gives @eq:asc-euler-lipschitz and the bound $|\varphi_m(t) - y_0| \le M(t - a)$. The function $g_m$ is the slope of $\varphi_m$ on each segment, which gives @eq:asc-euler-integral.
:::

@fig:asc-euler-polygons shows four Euler polygons for one equation. They approach the solution as the step shrinks, and they all have slopes at most $\tfrac54$.

::: figure fig:asc-euler-polygons {fig=n3-asc-euler-polygons width=0.62}
The Euler polygons of $y' = t - y^2$, $y(0) = 1$ on $[0, 3]$ with $m = 2, 4, 8$ and $16$ steps, and the solution in black. The polygons end at $1.375$, $1.559$, $1.639$ and $1.636$, and the solution ends at $1.633$. All of them have slopes at most $\tfrac54$, so they form an equicontinuous family.
:::

## The theorem

::: theorem thm:asc-peano (Peano's existence theorem)
Let $f$ be continuous on the rectangle $R$ of @eq:asc-rectangle, with $|f| \le M$ on $R$. Then the problem $y' = f(t, y)$, $y(a) = y_0$ has a solution $y \colon J \to [y_0 - r, y_0 + r]$ on $J = [a, a + h]$, where $h = \min(\alpha, r/M)$. A subsequence of the Euler polygons $\varphi_m$ converges to such a solution uniformly on $J$.
:::

::: proof
By @lem:asc-euler-polygons the polygons satisfy $|\varphi_m| \le |y_0| + r$ and have slopes at most $M$. So they form a bounded and equicontinuous set of $C(J)$ (@prop:asc-lipschitz-family). By @thm:asc-arzela-ascoli some subsequence $\varphi_{m_k}$ converges uniformly on $J$ to a function $\varphi \in C(J)$. Its values lie in $[y_0 - r, y_0 + r]$, since the values of each $\varphi_m$ do.

We show that $g_{m_k}(s) \to f(s, \varphi(s))$ uniformly on $J$. The function $f$ is uniformly continuous on the compact set $R$ (@thm:mcont-heine-cantor). Let $\varepsilon > 0$, and take $\eta > 0$ with $|f(s, y) - f(s', y')| < \varepsilon$ whenever $|s - s'| < \eta$ and $|y - y'| < \eta$. Let $s \in J$, and let $t_i$ be the node of $\varphi_m$ with $g_m(s) = f(t_i, y_i)$. Then $|s - t_i| \le h/m$, and by @eq:asc-euler-lipschitz
$$ |y_i - \varphi(s)| \le |\varphi_m(t_i) - \varphi_m(s)| + |\varphi_m(s) - \varphi(s)| \le \frac{Mh}{m} + \lVert \varphi_m - \varphi \rVert_\infty . $$
For $m = m_k$ with $k$ large, both bounds are less than $\eta$, for all $s$ at once. Then $|g_{m_k}(s) - f(s, \varphi(s))| < \varepsilon$ for all $s \in J$.

Fix $t \in J$ and let $k \to \infty$ in @eq:asc-euler-integral with $m = m_k$. The left side tends to $\varphi(t)$. On the right, the integrals differ from $\int_a^t f(s, \varphi(s)) \, ds$ by at most $h \sup_{s \in J} |g_{m_k}(s) - f(s, \varphi(s))|$, which tends to $0$. So
$$ \varphi(t) = y_0 + \int_a^t f(s, \varphi(s)) \, ds \qquad (t \in J) . $$
The integrand is continuous, so $\varphi$ solves the problem by @lem:ode-integral-equation.
:::

The proof gives no formula and no rate for the subsequence. When the solution is unique, no subsequence is needed.

::: corollary cor:asc-euler-convergence (Euler's method converges)
If the problem of @thm:asc-peano has exactly one solution $y$ on $J$ with values in $[y_0 - r, y_0 + r]$, then the whole sequence $\varphi_m$ converges to $y$ uniformly on $J$.
:::

::: proof
Suppose not. Then there are an $\varepsilon > 0$ and indices $m_1 < m_2 < \cdots$ with $\lVert \varphi_{m_k} - y \rVert_\infty \ge \varepsilon$ for all $k$. The proof of @thm:asc-peano, applied to the polygons $\varphi_{m_k}$, gives a further subsequence that converges uniformly to a solution with values in $[y_0 - r, y_0 + r]$. This solution is $y$, which contradicts the choice of the $m_k$.
:::

Unlike @prop:euler-method-error, this corollary needs no Lipschitz condition. It gives no rate either.

## Many solutions

::: example ex:asc-sqrt-solutions (The equation y' = sqrt |y|)
The function $f(t, y) = \sqrt{|y|}$ is continuous on $\mathbb{R}^2$, so @thm:asc-peano applies to each initial value. It has no Lipschitz condition near $y = 0$, since $\sqrt{y}/y = 1/\sqrt{y}$ is unbounded. For $c_1 \le 0 \le c_2$ the function
$$ y(t) = \begin{cases} -\tfrac14 (t - c_1)^2 , & t \le c_1 , \\ 0 , & c_1 \le t \le c_2 , \\ \tfrac14 (t - c_2)^2 , & t \ge c_2 \end{cases} $$ {#eq:asc-sqrt-solutions}
solves $y' = \sqrt{|y|}$ with $y(0) = 0$. On $t \ge c_2$ we have $y' = \tfrac12 (t - c_2) = \sqrt{y}$. On $t \le c_1$ we have $y' = -\tfrac12 (t - c_1) = \sqrt{-y}$. At the joins both pieces have the value $0$ and the derivative $0$. So the problem has infinitely many solutions, as in @ex:ode-non-unique. @exr:asc-sqrt-solutions shows that there are no others.
:::

@fig:asc-peano-solutions shows these solutions, and Euler polygons from starting values near $0$. From $y(0) = 0$ every Euler polygon is $0$, so the polygons converge to the solution $y = 0$. From $y(0) = 10^{-k}$ the solution is unique, and the polygons rise after a delay.

::: figure fig:asc-peano-solutions {fig=n3-asc-peano-solutions width=1}
The problem $y' = \sqrt{|y|}$, $y(0) = 0$. (a) The solutions of @eq:asc-sqrt-solutions with $c_1 \in \{ 0, -1, -2 \}$ and $c_2 \in \{ 0, 1, 2 \}$, with the one for $c_1 = -1$ and $c_2 = 2$ in colour. (b) The Euler polygons with the step $\tfrac1{16}$ from $y(0) = 10^{-k}$ for $k = 2, 4, 8, 16$, and from $y(0) = 0$, with $t^2/4$ dashed. From $0$ the polygon stays on the axis. From $10^{-k}$ it rises after a few steps.
:::

## A program

The proof suggests a program. It halves the step again and again, checks the bounds of @lem:asc-euler-polygons, and reports the distance between consecutive polygons.

::: algorithm alg:asc-euler-polygon (Euler polygons with halved steps)
1. given $f$, the interval $[a, b]$ with $b - a \le r/M$, the value $y_0$, the bounds $r$ and $M$, the first count $m_0$ of steps and the count of levels
2. for $l = 0, 1, 2, \dots$ up to the number of levels
3. | set $m = 2^l m_0$ and compute the Euler polygon $\varphi_m$ by @eq:asc-euler-step with $\tau = (b - a)/m$
4. | if some value $y_i$ has $|y_i - y_0| > r$, or some slope exceeds $M$, stop with an error
5. | if $l > 0$, compute $\lVert \varphi_m - \varphi_{m/2} \rVert_\infty$ as the largest difference at the nodes of the two polygons
6. return the end values, the largest slopes and the distances
:::

The difference of two polygons is linear between the nodes of both, so step 5 needs only the nodes. The Euler step is the loop of @eq:asc-euler-step, where the program calls the step $\tau$ by the name `h`.

```go file=examples/N3/peano/peano.go region=step
for i := 0; i < m; i++ {
    p.T[i+1] = a + float64(i+1)*h
    p.Y[i+1] = p.Y[i] + h*f(p.T[i], p.Y[i])
}
```

Each level checks the box and the slopes, and measures the gap to the polygon of the level before.

```go file=examples/N3/peano/peano.go region=refine
p := Euler(f, a, b, y0, m)
for _, y := range p.Y {
    if math.Abs(y-y0) > r {
        return rep, ErrBox
    }
}
slope := p.MaxSlope()
if slope > bound {
    return rep, ErrSlope
}
gap := 0.0
if l > 0 {
    gap = Dist(p, prev)
}
```

For $y' = \sqrt{|y|}$ on $[0, 2]$ from $y(0) = 10^{-4}$, the polygon with $10$ steps ends at $0.649$, with $160$ steps at $0.991$, and with $20480$ steps at $1.0199$. The solution $(\tfrac{t}{2} + 10^{-2})^2$ ends at $1.0201$. The convergence is slow, since the slope $\sqrt{|y|}$ changes fast near $y = 0$. @exr:asc-euler-compute asks for more such runs.

::: pitfall
@thm:asc-peano fails for equations in some infinite-dimensional Banach spaces. In $c_0$, let $f(x)_n = \sqrt{|x_n|} + \frac{1}{n + 1}$. Since $|\sqrt{|u|} - \sqrt{|v|}| \le \sqrt{|u - v|}$, this map $c_0 \to c_0$ is continuous. Suppose that $x \colon [0, h] \to c_0$ solves $x' = f(x)$, $x(0) = 0$. Each coordinate satisfies $x_n' = \sqrt{|x_n|} + \frac{1}{n + 1} > 0$, so $x_n(t) > 0$ for $t > 0$. There $(2\sqrt{x_n})' = x_n'/\sqrt{x_n} \ge 1$, which gives $x_n(t) \ge t^2/4$ for each $n$. This contradicts $x(t) \in c_0$. The proof of @thm:asc-peano breaks down because a bounded set of $c_0$ need not be relatively compact.
:::

::: check chk:asc-peano
1. For $y' = 1 + y^2$, $y(0) = 0$ on the rectangle with $\alpha = r = 1$, find $M$ and $h$.
2. Compute the Euler polygon of $y' = \sqrt{|y|}$, $y(0) = 1$ on $[0, 2]$ with $m = 2$ steps.
3. Why do the Euler polygons from $y(0) = 0$ not find the solution $t^2/4$ of $y' = \sqrt{|y|}$?
:::
