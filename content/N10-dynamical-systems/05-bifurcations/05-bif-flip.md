---
title: The flip bifurcation
---

At a multiplier $-1$ the fixed point does not disappear: $f(x) - x$ has derivative $-2$ there, so by the implicit function theorem the fixed point continues as $\mu$ moves. What changes is the second iterate. The fixed point is a fixed point of $f^2$ with multiplier $\lambda^2$, which passes through $1$, and a pair of fixed points of $f^2$ can branch off it. They are not fixed by $f$, so they form a cycle of period $2$. This section proves that this happens under a condition on three derivatives, and applies it to the logistic map.

::: definition def:bif-flip (Flip bifurcation)
Let $f(x, \mu)$ be a family of maps with a fixed point $p(\mu)$ that depends continuously on $\mu$. The family has a **flip bifurcation** at $\mu_0$ if $f_{\mu_0}$ has the multiplier $-1$ at $p(\mu_0)$ and the following holds. On one side of $\mu_0$ a cycle of period $2$ exists and shrinks to $p(\mu_0)$ as $\mu \to \mu_0$, and on the other side there is none near $p(\mu_0)$. It is also called a **period-doubling bifurcation**.
:::

## The theorem

Move the fixed point to $0$, so that $f(0, \mu) = 0$ for all $\mu$, and let $\lambda(\mu) = f_x(0, \mu)$. The coefficient that decides the bifurcation is
$$ c = \frac14 f_{xx}(0, 0)^2 + \frac16 f_{xxx}(0, 0) . $$ {#eq:bif-flip-coefficient}
If $f(x, 0) = -x + ax^2 + bx^3 + O(x^4)$, then $c = a^2 + b$, the coefficient of the normal form @eq:bif-flip-normal. Composing,
$$ f(f(x, 0), 0) = x - 2(a^2 + b) x^3 + O(x^4) = x - 2c x^3 + O(x^4) , $$ {#eq:bif-flip-second}
since $f(y) = -y + ay^2 + by^3 + \cdots$ with $y = -x + ax^2 + bx^3 + \cdots$ gives $x - ax^2 - bx^3$ from $-y$, then $ax^2 - 2a^2 x^3$ from $ay^2$ and $-bx^3$ from $by^3$.

::: theorem thm:bif-flip (Flip bifurcation)
Let $f(x, \mu)$ be a $C^4$ family of maps of $\mathbb{R}$ with $f(0, \mu) = 0$ for all $\mu$. Suppose that $\lambda(\mu) = f_x(0, \mu)$ has $\lambda(0) = -1$ and $\lambda'(0) \ne 0$, and that $c \ne 0$ in @eq:bif-flip-coefficient. Then there are $\varepsilon > 0$ and $\mu_0 > 0$ such that for $0 < |\mu| < \mu_0$ the point $0$ is the only fixed point of $f_\mu$ in $(-\varepsilon, \varepsilon)$, and:

1. if $\lambda'(0)\mu/c < 0$, then $f_\mu$ has exactly one cycle of period $2$ in $(-\varepsilon, \varepsilon)$. Its points $x_1 < 0 < x_2$ satisfy $x_i^2 = -\lambda'(0)\mu/c \, (1 + o(1))$, and its multiplier is
$$ (f_\mu^2)'(x_i) = 1 - 4c x_i^2 (1 + o(1)) = 1 + 4\lambda'(0)\mu \, (1 + o(1)) , $$ {#eq:bif-flip-multiplier}
so the cycle attracts if $c > 0$ and repels if $c < 0$;
2. if $\lambda'(0)\mu/c > 0$, then $f_\mu$ has no cycle of period $2$ in $(-\varepsilon, \varepsilon)$.
:::

::: proof
Since $f_x(0, 0) = -1$, for $(x, \mu)$ near $(0, 0)$ we have $f(x, \mu) - x = x \int_0^1 (f_x(sx, \mu) - 1) \, ds$, and the integral is close to $-2$. So $0$ is the only fixed point near $0$. Let $f^2(x, \mu) = f(f(x, \mu), \mu)$, a $C^4$ function with $f^2(0, \mu) = 0$, and put
$$ G(x, \mu) = \frac{f^2(x, \mu) - x}{x} = \int_0^1 \big( f^2_x(sx, \mu) - 1 \big) \, ds , $$
which is $C^3$. For $x \ne 0$ near $0$, $G(x, \mu) = 0$ exactly when $x$ is a fixed point of $f_\mu^2$ that $f_\mu$ does not fix, that is a point of a cycle of period $2$. By the chain rule $f^2_x(0, \mu) = \lambda(\mu)^2$, so
$$ G(0, \mu) = \lambda(\mu)^2 - 1 , \qquad G_\mu(0, 0) = 2\lambda(0)\lambda'(0) = -2\lambda'(0) \ne 0 . $$
By @eq:bif-flip-second, $G(x, 0) = -2cx^2 + O(x^3)$, so $G_x(0, 0) = 0$ and $G_{xx}(0, 0) = -4c$.

By @thm:bder-implicit-function the zeros of $G$ near $(0, 0)$ form a $C^3$ curve $\mu = m(x)$ with $m(0) = 0$. As in the proof of @thm:bif-hopf, $m'(0) = 0$ and $m''(0) = -G_{xx}/G_\mu = -2c/\lambda'(0)$, so
$$ m(x) = kx^2 + O(x^3) , \qquad k = -\frac{c}{\lambda'(0)} . $$
On each of $(-\delta, 0)$ and $(0, \delta)$ the function $m$ is strictly monotone, with values of the sign of $k$. For $\mu$ of the other sign, $G(\cdot, \mu)$ has no zero $x \ne 0$ near $0$, which is 2. For small $\mu$ of the sign of $k$ there is exactly one zero $x_1 \in (-\delta, 0)$ and exactly one $x_2 \in (0, \delta)$, with $x_i^2 = (\mu/k)(1 + o(1))$. A cycle of period $2$ near $0$ has two distinct points, both zeros of $G$, and $f_\mu$ maps each to the other side of $0$, since $f(x, \mu) = -x(1 + o(1))$. So $\{ x_1, x_2 \}$ is the only cycle. This proves 1 except for the multiplier.

At a zero of $G$, $f^2_x = 1 + G + xG_x = 1 + xG_x$. Differentiating $G(x, m(x)) = 0$ gives $G_x = -G_\mu \, m'(x) = -(-2\lambda'(0) + o(1))(2kx + O(x^2)) = -4cx(1 + o(1))$. So $f^2_x(x_i, \mu) = 1 - 4cx_i^2(1 + o(1))$, and the multiplier is the same at both points of the cycle (@prop:orb-cycle-derivative). Substituting $x_i^2 = -\lambda'(0)\mu/c \, (1 + o(1))$ gives the second form of @eq:bif-flip-multiplier.
:::

The fixed point $0$ has the multiplier $\lambda(\mu) = -1 + \lambda'(0)\mu + o(\mu)$, so it repels when $\lambda'(0)\mu < 0$ and attracts when $\lambda'(0)\mu > 0$. If $c > 0$ the cycle exists on the side where $0$ repels, and it attracts: the flip is supercritical, and an attracting fixed point hands its stability to an attracting cycle of twice the period. If $c < 0$ a repelling cycle surrounds the attracting fixed point and shrinks onto it: the flip is subcritical.

## The logistic map

::: proposition prop:bif-logistic-flip (The first flip of the logistic map)
The logistic family $f_\mu(x) = \mu x(1 - x)$ has a supercritical flip bifurcation at $\mu = 3$, at the fixed point $p_3 = \frac23$. For $\mu$ slightly above $3$ the new cycle of period $2$ attracts, its points lie at distance $\frac13\sqrt{\mu - 3} \, (1 + o(1))$ from the fixed point $p_\mu = 1 - 1/\mu$, and its multiplier is $1 - 4(\mu - 3)(1 + o(1))$.
:::

::: proof
Put $x = p_\mu + y$ and $\nu = \mu - 3$. Since $\mu p_\mu(1 - p_\mu) = p_\mu$ and $\mu(1 - 2p_\mu) = 2 - \mu$,
$$ g(y, \nu) = f_\mu(p_\mu + y) - p_\mu = (2 - \mu) y - \mu y^2 = -(1 + \nu) y - (3 + \nu) y^2 . $$
So $g(0, \nu) = 0$, $\lambda(\nu) = -1 - \nu$ with $\lambda'(0) = -1$, $g_{yy}(0, 0) = -6$ and $g_{yyy} = 0$. Hence $c = \frac14 \cdot 36 = 9 > 0$, and @thm:bif-flip applies. Since $\lambda'(0)\nu/c = -\nu/9$, the cycle exists for $\nu > 0$, with $y_i^2 = \frac{\nu}{9}(1 + o(1))$, and its multiplier is $1 + 4\lambda'(0)\nu(1 + o(1)) = 1 - 4\nu(1 + o(1))$.
:::

For the logistic map everything is explicit. In @ex:orb-logistic-two-cycle the cycle is
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
whose points lie at the distance $\sqrt{(\mu + 1)(\mu - 3)}/(2\mu)$ from their midpoint $(\mu + 1)/(2\mu)$. The midpoint is $\nu/(2\mu)$ from $p_\mu$, so the distances from $p_\mu$ are $\frac13 \sqrt\nu \, (1 + O(\sqrt\nu))$. The cycle has the multiplier $4 + 2\mu - \mu^2 = 1 - 4\nu - \nu^2$. The theorem gets the first terms right. The exact multiplier reaches $-1$ at $\mu = 1 + \sqrt6$, where the cycle has a flip of its own. Chapter 7 follows the cascade of flips that continues from there. @fig:bif-flip shows the second iterate as the first flip happens.

::: figure fig:bif-flip {fig=n10-bif-flip panels=3 width=1.0}
The second iterate $f_\mu^2$ of the logistic map (accent) and the diagonal, near the fixed point $p_\mu$. (a) $\mu = 2.9$: the graph crosses the diagonal once, at $p_\mu = 0.6552$, with slope $(2 - \mu)^2 = 0.81$. (b) $\mu = 3$: it touches the diagonal at $p_3 = \frac23$ with slope $1$, and crosses it there because of the cubic term. (c) $\mu = 3.2$: the slope at $p_\mu = 0.6875$ is $1.44$, and two new crossings at $0.5130$ and $0.7995$ form the attracting $2$-cycle.
:::

The same theorem applies to periodic orbits of flows through a Poincaré map. When a multiplier of a periodic orbit in $\mathbb{R}^3$ passes through $-1$, a new periodic orbit appears that closes after going around twice, with about twice the period. In the plane this cannot happen, since the Poincaré map of a planar periodic orbit is increasing, so its multiplier is positive.

## Following a branch

To find the bifurcations of a given family one follows a branch of fixed points numerically and watches the multipliers. Write $F(x, \mu) = f(x, \mu) - x$ for a map of $\mathbb{R}^n$, or $F = V$ for a vector field; the branch is a curve in $\mathbb{R}^{n+1}$ on which $F = 0$. Stepping in $\mu$ and solving for $x$ by Newton's method fails at a fold, where the branch turns back in $\mu$ and $D_x F$ is singular. Pseudo-arclength continuation steps along the curve instead. At a point $u = (x, \mu)$ of the branch where $DF(u)$ has rank $n$, the unit tangent $t$ spans the kernel of $DF(u)$. The $(n + 1) \times (n + 1)$ matrix with the rows of $DF(u)$ and the row $t$ is then invertible, also at a fold. The next point is found by Newton's method on $F(v) = 0$, $t \cdot (v - u - st) = 0$, for a step $s$ along the curve. At a fold the $\mu$-component of $t$ changes sign. For a map, $\det(D_x f + I) = \prod_i (\lambda_i + 1)$ changes sign where a real multiplier $\lambda_i$ passes through $-1$; a complex pair contributes $|\lambda + 1|^2 > 0$.

::: algorithm alg:bif-continuation (Pseudo-arclength continuation)
1. input: $F \colon \mathbb{R}^{n+1} \to \mathbb{R}^n$, a point $(x_0, \mu_0)$ near the branch, a step $s > 0$, the count of steps, and whether $F = f - x$ for a map $f$
2. correct $(x_0, \mu_0)$ by Newton's method with $\mu$ fixed, and find the unit tangent $t$ from $DF(u) \, t = 0$, $e_{n+1} \cdot t = 1$
3. repeat: predict $p = u + st$; correct $p$ to $v$ by Newton's method on $F(v) = 0$, $t \cdot (v - p) = 0$; find the new tangent $w$ from $DF(v) \, w = 0$, $t \cdot w = 1$, and normalize it
4. if the $\mu$-components of $t$ and $w$ have opposite signs, a fold lies between $u$ and $v$. For a map, if $\det(D_x F + 2I)$ has opposite signs at $u$ and $v$, a flip lies between them; locate each by bisection in the step $s$
5. move to $(v, w)$, and finally return the points and the folds and flips found
:::

```go file=examples/N10/continuation/continuation.go region=continuation
step := func(u, t []float64, s float64) ([]float64, []float64, error) {
    p := make([]float64, n+1)
    for k := range p {
        p[k] = u[k] + s*t[k]
    }
    v, err := correct(F, p, t)
    if err != nil {
        return nil, nil, err
    }
    w, err := tangent(F, v, t)
    return v, w, err
}
for i := 0; i < steps; i++ {
    v, w, err := step(u, t, ds)
    if err != nil {
        return pts, evs, err
    }
    // a fold: the mu-component of the tangent changes sign
    if t[n]*w[n] < 0 {
        e, err := locate(step, u, t, ds, func(_, w []float64) float64 { return w[n] })
        if err == nil {
            evs = append(evs, Event{"fold", e})
        }
    }
    // a flip: det(D_x f + I) changes sign
    if isMap && flipTest(F, u)*flipTest(F, v) < 0 {
        e, err := locate(step, u, t, ds, func(v, _ []float64) float64 { return flipTest(F, v) })
        if err == nil {
            evs = append(evs, Event{"flip", e})
        }
    }
    u, t = v, w
    pts = append(pts, Point{X: append([]float64{}, u[:n]...), Mu: u[n]})
}
```

The condition $t \cdot w = 1$ keeps the direction of travel. The tests of the program run it on four families. For $x' = \mu - x^2$ it finds the fold at $\mu = 0$. For $x' = \mu + x - x^3$ it finds the folds at $\mu = \pm 2/(3\sqrt3) = \pm 0.3849$, where the branch turns back twice: the hysteresis of @eq:foe-hysteresis. For the logistic map it finds the flip at $\mu = 3$, $x = \frac23$. For the Hénon map $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ with $b = 0.3$ it finds the flip at $a = \frac34 (1 - b)^2 = 0.3675$ (@exr:bif-henon-flip).

::: check chk:bif-flip
1. Compute $c$ in @eq:bif-flip-coefficient for $f(x, \mu) = -(1 + \mu)x + x^2$, and decide on which side of $\mu = 0$ the cycle of period $2$ exists and whether it attracts.
2. Why can a fixed point of an increasing map of $\mathbb{R}$ not have a flip bifurcation?
3. At $\mu = 3.2$ the logistic map has the cycle $\{ 0.5130, 0.7995 \}$. Compute its multiplier from @ex:orb-logistic-two-cycle, and compare with $1 - 4(\mu - 3)$.
:::
