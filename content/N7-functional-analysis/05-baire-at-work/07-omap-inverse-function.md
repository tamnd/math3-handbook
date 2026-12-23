---
title: The inverse function theorem
---

The inverse function theorem of N3 asks for a derivative $D f(a)$ that is invertible, a bijection with a bounded inverse. The notes of N3 promised that a bijection is enough. In examples it is often easy to solve the linear equation $D f(a) h = k$, and hard to bound the solution.

::: corollary cor:omap-inverse-function (Inverse function theorem with a bijective derivative)
Let $X$ and $Y$ be Banach spaces, let $U \subseteq X$ be open, let $f \colon U \to Y$ be $C^1$, and let $a \in U$. If $D f(a)$ is a bijection of $X$ onto $Y$, then $f$ has a $C^1$ local inverse at $a$ (@def:bder-local-inverse).
:::

::: proof
$D f(a)$ is a bounded bijection between Banach spaces, so its inverse is bounded by @thm:omap-bounded-inverse. So $D f(a)$ is invertible, and @thm:bder-inverse-function applies.
:::

::: lean cor:omap-inverse-function
:::

In the same way, Newton's method (@thm:bder-newton) converges near a zero $p$ of $f$ at which $D f(p)$ is a bijection and $D f$ is Lipschitz.

## A nonlinear Volterra equation

Let $X = C[0, 1]$ with the max norm, and let $(V f)(x) = \int_0^x f$, the Volterra operator of @def:bop-volterra on continuous functions. Then $\lVert V f \rVert_\infty \le \lVert f \rVert_\infty$. We solve
$$ u + V(u^2) = g , \qquad \text{that is,} \qquad u(x) + \int_0^x u(t)^2 \, dt = g(x) , $$ {#eq:omap-volterra-equation}
for a given $g \in C[0, 1]$. Let $F(u) = u + V(u^2)$. Then $F(a + h) - F(a) = h + 2 V(a h) + V(h^2)$, and $\lVert V(h^2) \rVert_\infty \le \lVert h \rVert_\infty^2$. So $F$ is differentiable with
$$ D F(a) h = h + 2 V(a h) , $$
and $\lVert D F(a) - D F(b) \rVert \le 2 \lVert a - b \rVert_\infty$. So $F$ is $C^1$, and $D F$ is Lipschitz.

To show that $D F(a)$ is a bijection, let $k \in C[0, 1]$, and look for $h$ with $h + 2 V(a h) = k$. Let $w = V(a h)$. Then $h = k - 2 w$, and $w$ solves the linear differential equation $w' = a h = a (k - 2 w)$ with $w(0) = 0$. With $A = V a$, its only solution is
$$ w(x) = \int_0^x e^{-2 (A(x) - A(t))} \, a(t) \, k(t) \, dt . $$
Conversely, this $w$ is $C^1$ with $w(0) = 0$ and $w' = a (k - 2 w)$, so $h = k - 2 w$ is continuous with $V(a h) = w$ and $h + 2 V(a h) = k$. If $k = 0$, the same equation gives $w = 0$ and $h = 0$. So $D F(a)$ is a bijection for each $a \in C[0, 1]$. We did not have to bound its inverse. By @cor:omap-inverse-function, for each $a$ and each $g$ close to $F(a)$, the equation @eq:omap-volterra-equation has exactly one solution $u$ close to $a$, and $u$ depends on $g$ in a $C^1$ way.

## The theorem is local

The corollary gives a local inverse of $F$ at each point, and still $F$ is not onto. Let $g(x) = -3 x$, and let $u \in C[0, 1]$ solve @eq:omap-volterra-equation. Then $u = g - V(u^2)$ is $C^1$, with $u(0) = 0$ and $u' = -3 - u^2$. The function $v = \arctan(u / \sqrt3)$ has $v(0) = 0$ and
$$ v' = \frac{\sqrt3 \, u'}{3 + u^2} = -\sqrt3 , $$
so $v(x) = -\sqrt3 \, x$ and $u(x) = -\sqrt3 \tan(\sqrt3 \, x)$. But $|v| < \frac{\pi}{2}$, and $\sqrt3 > \frac{\pi}{2}$, so $v(1)$ cannot be $-\sqrt3$. So no continuous solution exists, and $g$ is not in the range of $F$. The solution of the differential equation goes to $-\infty$ at $x = \pi / (2 \sqrt3) \approx 0.907$. Each point of $C[0, 1]$ has a neighbourhood that $F$ maps one to one onto an open set, but these open sets do not cover $C[0, 1]$. For $g(x) = -c x$ with $c > 0$, the same argument shows that a solution exists exactly when $\sqrt{c} < \frac{\pi}{2}$, that is, when $c < \pi^2 / 4 \approx 2.47$. @fig:omap-blowup shows the solutions for $c = 1, 2, 3$.

::: figure fig:omap-blowup {fig=n7-omap-blowup width=0.6}
The solutions $u(x) = -\sqrt{c} \tan(\sqrt{c} \, x)$ of $u' = -c - u^2$ with $u(0) = 0$. For $c = 1$ and $c = 2$ they are continuous on $[0, 1]$ and solve $u + V(u^2) = -c x$. For $c = 3$ the solution goes to $-\infty$ before the dashed line at $x = \pi / (2 \sqrt3)$.
:::

The corollary does not say how large the neighbourhoods are. Near $a = 0$ a direct argument gives a size. There $F(0) = 0$ and $D F(0) = I$, and the equation is $u = \Phi(u)$ with $\Phi(u) = g - V(u^2)$. Let $\lVert g \rVert_\infty < \frac14$, let $R = 2 \lVert g \rVert_\infty$, and let $\bar B$ be the closed ball with center $0$ and radius $R$. For $u, w \in \bar B$,
$$ \lVert \Phi(u) \rVert_\infty \le \lVert g \rVert_\infty + R^2 \le R , \qquad \lVert \Phi(u) - \Phi(w) \rVert_\infty \le \lVert u + w \rVert_\infty \lVert u - w \rVert_\infty \le 2 R \lVert u - w \rVert_\infty , $$
and $2 R < 1$. The ball $\bar B$ is complete, so by @thm:cmap-banach the equation has exactly one solution in $\bar B$. The function $g(x) = -3 x$ above has the norm $3$, far outside this ball.

## Newton's method

A Newton step from $u_k$ solves $D F(u_k)(u_{k+1} - u_k) = g - F(u_k)$. Adding $u_k + 2 V(u_k^2)$ to both sides and moving the term $V(u_k^2)$ to the left gives the linear Volterra equation
$$ u_{k+1} + V(2 u_k u_{k+1} - u_k^2) = g . $$
On a grid, the trapezoid rule turns it into one pass from left to right. The equation at $x_i$ contains only the values at $x_0, \dots, x_i$. So each grid step solves one linear equation in one unknown, with the coefficient $1 + \tau \, a(x_i)$, which is not $0$ when $\tau \lVert a \rVert_\infty < 1$.

::: algorithm alg:omap-newton (Newton's method for the Volterra equation)
1. given $g$, the number $m$ of grid steps and the number of Newton steps
2. let $\tau = 1/m$, $x_i = i \tau$ and $u_0 = 0$
3. for each Newton step, let $a = u_k$, and compute $v = u_{k+1}$ at the grid points:
4. | let $v(x_0) = g(0)$
5. | for $i = 1, \dots, m$, replace $\int_0^{x_i} (2 a v - a^2)$ by its trapezoid sum, and solve the linear equation for $v(x_i)$
6. return the iterates $u_0, u_1, \ldots$
:::

```go file=examples/N7/baire/baire.go region=newton
tau := 1 / float64(m)
a := make([]float64, m+1) // u_0 = 0
iterates := [][]float64{a}
for k := 0; k < steps; k++ {
    u := make([]float64, m+1)
    u[0] = g(0)
    sum := 0.0 // the trapezoid sum of 2 a u - a^2 up to the last point
    for i := 1; i <= m; i++ {
        f0 := 2*a[i-1]*u[i-1] - a[i-1]*a[i-1]
        sum += tau / 2 * f0
        // u_i + sum + (tau/2)(2 a_i u_i - a_i^2) = g(x_i)
        u[i] = (g(float64(i)*tau) - sum + tau/2*a[i]*a[i]) / (1 + tau*a[i])
        sum += tau / 2 * (2*a[i]*u[i] - a[i]*a[i])
    }
    iterates = append(iterates, u)
    a = u
}
return iterates
```

For $g(x) = x/2$ the equation says $u(0) = 0$ and $u' = \frac12 - u^2$. Its solution is $u(x) = \tanh(x/\sqrt2)/\sqrt2$. The first step gives $u_1 = g$. With $m = 16000$ the errors $\lVert u_k - u \rVert_\infty$ for $k = 0, 1, 2, 3$ are $0.4305$, $0.0695$, $6.66 \cdot 10^{-4}$ and $3.07 \cdot 10^{-8}$. The number of correct digits roughly doubles at each step, as @thm:bder-newton predicts, until the error of the grid takes over. @fig:omap-newton shows the iterates and the errors.

::: figure fig:omap-newton {fig=n7-omap-newton width=0.95}
Newton's method for $u + V(u^2) = x/2$. Left: the first iterate $u_1 = x/2$ and the solution $u(x) = \tanh(x/\sqrt2)/\sqrt2$. Right: the errors $\lVert u_k - u \rVert_\infty$ on a logarithmic scale fall quadratically.
:::

::: check chk:omap-inverse-function
1. Find $D G(a)$ for $G(u) = u + V(u^3)$ on $C[0, 1]$.
2. For the constant $a = c$, solve $h + 2 c V h = k$ for $h$ with the formula for $w$.
3. Where does the proof of @cor:omap-inverse-function use that $Y$ is complete?
:::
