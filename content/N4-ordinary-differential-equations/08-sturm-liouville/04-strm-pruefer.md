---
title: The Prüfer angle
---

The theorems of Sturm compare two equations at a time. To count eigenvalues we need the zeros of $y$ as a function of $\lambda$, for all $\lambda$ at once. In 1926 Heinz Prüfer wrote the solution in polar coordinates. The angle then solves an equation of first order, and the zeros of $y$ become the times at which the angle passes a multiple of $\pi$.

## Polar coordinates in the phase plane

Fix $\lambda$ and let $Q = \lambda w - q$. A real solution $y \ne 0$ of $(p y')' + Q y = 0$ gives the curve $t \mapsto \big( p(t) y'(t), y(t) \big)$ in the plane. By @prop:strm-simple this curve never passes through the origin, so it has polar coordinates.

::: definition def:strm-pruefer (Prüfer transformation)
Let $y \ne 0$ be a real solution of $(p y')' + Q y = 0$ on $[a, b]$. Its **Prüfer transformation** is the pair of functions $\rho > 0$ and $\theta$, continuous on $[a, b]$, with
$$ y = \rho \sin\theta , \qquad p y' = \rho \cos\theta . $$ {#eq:strm-polar}
The function $\theta$ is the Prüfer angle of $y$.
:::

::: lean def:strm-pruefer
:::

The radius is $\rho = \sqrt{y^2 + (p y')^2}$. The angle is determined up to a multiple of $2\pi$ at one point, and then on all of $[a, b]$ by continuity, as for the angle of a closed curve in N2. Differentiation of $\tan\theta = y / (p y')$, or of $\theta = \operatorname{atan2}(y, p y')$, gives
$$ \theta' = \frac{(p y') \, y' - y \, (p y')'}{\rho^2} = \frac{(p y')^2 / p + Q y^2}{\rho^2} . $$
With @eq:strm-polar this becomes
$$ \theta' = \frac{\cos^2\theta}{p} + Q \sin^2\theta , \qquad \rho' = \Big( \frac{1}{p} - Q \Big) \rho \sin\theta \cos\theta . $$ {#eq:strm-pruefer}
The second equation follows in the same way from $\rho \rho' = y y' + (p y') (p y')'$. The first equation contains only $\theta$, not $\rho$. It is a nonlinear equation of first order, and its right side $f(t, \theta)$ is continuous, with $|\partial f / \partial \theta| = |\sin 2\theta \, (Q - 1/p)| \le \max |Q| + \max 1/p$. So by the theory of Chapter 3 each initial value $\theta(a)$ gives exactly one solution on $[a, b]$. Conversely, each solution $\theta$ of the first equation gives $\rho$ by the linear second equation, and $y = \rho \sin\theta$ solves the equation of second order.

Three facts follow from @eq:strm-pruefer.

1. The zeros of $y$ are the points where $\theta$ is a multiple of $\pi$.
2. At such a point $\theta' = 1 / p > 0$. So $\theta$ passes each level $j \pi$ upward, and once above it, it stays above it.
3. The boundary condition $\cos\alpha \, y(a) - \sin\alpha \, p(a) y'(a) = 0$ reads $\rho \sin(\theta(a) - \alpha) = 0$, that is $\theta(a) \equiv \alpha \pmod{\pi}$. In the same way the condition at $b$ is $\theta(b) \equiv \beta \pmod{\pi}$.

For the problem we fix the initial angle $\theta(a) = \alpha \in [0, \pi)$, and write $\theta(t, \lambda)$ for the solution of @eq:strm-pruefer with $Q = \lambda w - q$. The solution $y$ of the equation with $y(a) = \sin\alpha$ and $p(a) y'(a) = \cos\alpha$ meets the condition at $a$, and $\theta(\cdot, \lambda)$ is its angle. By the second fact $\theta(t, \lambda) > 0$ for $t > a$: if $\alpha > 0$, the angle can never fall to the level $0$, and if $\alpha = 0$, it rises at once. So $\lambda$ is an eigenvalue exactly when
$$ \theta(b, \lambda) = \beta + j \pi \quad \text{for some integer } j \ge 0 . $$ {#eq:strm-eigen-angle}
This is why we take $\beta$ in $(0, \pi]$: then $\beta + j\pi$ for $j \ge 0$ runs through all the values in $(0, \infty)$ that are $\equiv \beta \pmod \pi$.

## A comparison lemma for the angle

::: lemma lem:strm-angle-comparison (Comparison of angles)
Let $f_1 \le f_2$ be continuous on $[a, b] \times \mathbb{R}$, with $|f_2(t, \theta) - f_2(t, \psi)| \le K |\theta - \psi|$. Let $\theta_1' = f_1(t, \theta_1)$ and $\theta_2' = f_2(t, \theta_2)$ on $[a, b]$ with $\theta_1(a) \le \theta_2(a)$. Then $\theta_1 \le \theta_2$ on $[a, b]$.
:::

::: proof
Let $d = \theta_1 - \theta_2$. Then $d' = f_1(t, \theta_1) - f_2(t, \theta_2) \le f_2(t, \theta_1) - f_2(t, \theta_2) \le K |d|$. Suppose $d(t^*) > 0$ for some $t^*$. Let $s$ be the last point in $[a, t^*]$ with $d(s) \le 0$. It exists since $d(a) \le 0$, and $d(s) = 0$ and $d > 0$ on $(s, t^*]$. There $d' \le K d$, so $(e^{-K t} d)' \le 0$, and $e^{-K t^*} d(t^*) \le e^{-K s} d(s) = 0$. This is false.
:::

## The angle grows with the parameter

::: proposition prop:strm-pruefer-monotone (Monotone angle)
For a regular Sturm-Liouville problem, the function $\lambda \mapsto \theta(b, \lambda)$ is continuous and strictly increasing on $\mathbb{R}$, with
$$ \lim_{\lambda \to -\infty} \theta(b, \lambda) = 0 , \qquad \lim_{\lambda \to \infty} \theta(b, \lambda) = \infty . $$
:::

::: proof
Continuity follows from @prop:dep-parameters, since $\lambda$ enters the right side of @eq:strm-pruefer continuously. For $\lambda_1 < \lambda_2$ the right sides $f_1$ and $f_2$ of @eq:strm-pruefer differ by $(\lambda_2 - \lambda_1) w \sin^2\theta \ge 0$, so $\theta_1 \le \theta_2$ by @lem:strm-angle-comparison, with $\theta_i = \theta(\cdot, \lambda_i)$. For strictness let $d = \theta_2 - \theta_1 \ge 0$ and let $K$ be the bound of the derivative of $f_2$ in $\theta$. Then
$$ d' = \big( f_2(t, \theta_2) - f_2(t, \theta_1) \big) + (\lambda_2 - \lambda_1) w \sin^2 \theta_1 \ge -K d + (\lambda_2 - \lambda_1) w \sin^2\theta_1 , $$
so $(e^{K t} d)' \ge (\lambda_2 - \lambda_1) e^{K t} w \sin^2\theta_1$. The right side is continuous, not negative, and $0$ only where $\theta_1$ is a multiple of $\pi$, which by the second fact above happens at isolated points. Integration from $a$ gives $e^{K b} d(b) > 0$.

For $\lambda \to \infty$ we compare with a constant coefficient. Let $P = \max p$, $m_w = \min w$, and let $\lambda$ be so large that $M = \lambda m_w - \max q > 0$. Then $f(t, \theta) \ge \cos^2\theta / P + M \sin^2\theta = g(\theta)$, and by the lemma $\theta(t, \lambda) \ge \psi(t)$, where $\psi' = g(\psi)$ and $\psi(a) = \alpha$. This equation separates. Since
$$ \int_0^\pi \frac{d\psi}{\cos^2\psi / P + M \sin^2\psi} = \pi \sqrt{\frac{P}{M}} , $$
the angle $\psi$ needs the time $\pi \sqrt{P / M}$ to grow by $\pi$. So $\psi(b) \ge \big( \lfloor (b - a) \sqrt{M / P} / \pi \rfloor \big) \pi$, which tends to infinity with $M$.

For $\lambda \to -\infty$ let $0 < \varepsilon < \pi - \alpha$, and let $\lambda$ be so negative that $Q = \lambda w - q \le -N$ on $[a, b]$ with $N \sin^2 \varepsilon > \max(1/p) + 1$. In the strip $\varepsilon \le \theta \le \pi - \varepsilon$ the right side of @eq:strm-pruefer is then at most $\max(1/p) - N \sin^2\varepsilon$, a negative number $-C$ with $C \to \infty$ as $\lambda \to -\infty$. If $\alpha < \varepsilon$, the angle cannot cross the level $\varepsilon$ upward, since its derivative there is negative, and so $0 < \theta(b, \lambda) < \varepsilon$. If $\alpha \ge \varepsilon$, the angle decreases at a rate of at least $C$ until it reaches $\varepsilon$, which takes a time at most $(\alpha - \varepsilon)/C$. For large $C$ this is less than $b - a$, and again $0 < \theta(b, \lambda) < \varepsilon$.
:::

@fig:strm-pruefer shows $\theta(1, \lambda)$ for the string of @ex:strm-euler, with $\alpha = 0$ and $\beta = \pi$. It rises from values close to $0$ and crosses the levels $\pi$, $2\pi$, $3\pi$ and $4\pi$ at $\lambda = 20.79$, $82.42$, $185.13$ and $328.93$, the eigenvalues @eq:strm-euler. The derivative $v = \partial\theta / \partial\lambda$ also solves a linear equation: by @cor:dep-parameter-derivative, $v' = (Q - 1/p) \sin(2\theta) \, v + w \sin^2\theta$ with $v(a) = 0$, and the variation of constants formula shows $v(b) > 0$ once more.

::: figure fig:strm-pruefer {fig=n4-strm-pruefer width=1.0}
The Prüfer angle $\theta(1, \lambda)$ of the string $-y'' = \lambda w y$ with $w = 1/(1 + t)^2$ and $y(0) = 0$, for $-40 \le \lambda \le 380$. It increases with $\lambda$, tends to $0$ as $\lambda \to -\infty$, and meets the levels $\pi$, $2\pi$, $3\pi$, $4\pi$ (dotted) exactly at the eigenvalues $20.79$, $82.42$, $185.13$, $328.93$.
:::

## Shooting in the parameter

The proposition turns the eigenvalue problem into a root problem for an increasing function, as in the shooting method @alg:bvp-shooting. There the unknown was the slope at $a$. Here the unknown is $\lambda$, and the miss is measured by the angle at $b$. @fig:strm-shooting shows the solutions with $y(0) = 0$ and $y'(0) = 1$ of the string for three values of $\lambda$. Below $\lambda_1$ the solution has not yet come down to $0$ at $t = 1$, and above it the solution crosses $0$ before $t = 1$.

::: figure fig:strm-shooting {fig=n4-strm-shooting width=1.0}
Solutions of $-y'' = \lambda y / (1 + t)^2$ with $y(0) = 0$ and $y'(0) = 1$ for $\lambda = 14$ (dashed), $\lambda = \lambda_1 = 20.79$ (solid) and $\lambda = 28$ (dotted). The end values $y(1)$ are $0.206$, $0$ and $-0.131$. Only the eigenvalue meets the condition $y(1) = 0$.
:::

The value $y(1)$ is not a good function for a search, since for large $\lambda$ it oscillates in $\lambda$ and its sign does not tell which eigenvalue lies near. The angle counts the zeros, so it tells which one: the $k$-th eigenvalue is the root of $\theta(b, \lambda) = \beta + (k - 1)\pi$, as the next section proves.

::: algorithm alg:strm-pruefer-shoot (Eigenvalues by the Prüfer angle)
1. input: the functions $p$, $q$, $w$, the interval $[a, b]$, the angles $\alpha$, $\beta$, the index $k \ge 1$, the number $n$ of Runge-Kutta steps and a tolerance $\varepsilon$
2. set the target $\tau = \beta + (k - 1)\pi$, and define $\Theta(\lambda)$ as the value at $b$ of the solution of @eq:strm-pruefer with $\theta(a) = \alpha$, by @alg:foe-rk4 with $n$ steps
3. set $\ell = -1$; while $\Theta(\ell) \ge \tau$, double $\ell$
4. set $h = 1$; while $\Theta(h) < \tau$, double $h$
5. while $h - \ell > \varepsilon \max(1, |h|)$:
6. $\quad$ let $m = (\ell + h)/2$; if $\Theta(m) < \tau$, set $\ell = m$, else set $h = m$
7. return $(\ell + h)/2$
:::

The Go package `sturm` of this volume has the method as `Eigenvalue`. Its loops stop with an error after $60$ doublings, which happens only when the problem is not regular. Steps 2 to 7 are these lines.

```go file=examples/N4/sturm/sturm.go region=pruefer-shoot
target := pr.Beta + float64(k-1)*math.Pi
lo, hi := -1.0, 1.0
for i := 0; pr.Theta(lo, n) >= target; i++ {
    if i == 60 {
        return 0, ErrNoBracket
    }
    lo *= 2
}
for i := 0; pr.Theta(hi, n) < target; i++ {
    if i == 60 {
        return 0, ErrNoBracket
    }
    hi *= 2
}
for hi-lo > tol*math.Max(1, math.Abs(hi)) {
    mid := (lo + hi) / 2
    if pr.Theta(mid, n) < target {
        lo = mid
    } else {
        hi = mid
    }
}
return (lo + hi) / 2, nil
```

The tests of the package check the method on three problems with known eigenvalues: $-y'' = \lambda y$ on $[0, 1]$ with Dirichlet conditions, where $\lambda_k = (k\pi)^2$, the same with Neumann conditions, where $\lambda_k = ((k - 1)\pi)^2$, and the string of @ex:strm-euler. With $n = 4000$ steps and $\varepsilon = 10^{-12}$, the first five eigenvalues of the string agree with @eq:strm-euler to a relative error of $10^{-6}$, and the $k$-th eigenfunction has $k - 1$ sign changes. A fourth test takes the problem of @fig:strm-weyl, with a condition of the third kind, and checks that $\theta(b, \lambda)$ and the eigenvalues increase.

::: check chk:strm-pruefer
1. Find the Prüfer angle of $y = \sin t$ for $p = 1$, and check @eq:strm-pruefer with $Q = 1$.
2. Which angle $\theta(a)$ belongs to the condition $y'(a) = 0$?
3. For $-y'' = \lambda y$ on $[0, \pi]$ with $y(0) = 0$, compute $\theta(\pi, 1)$ and $\theta(\pi, 4)$.
:::
