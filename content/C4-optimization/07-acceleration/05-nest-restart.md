---
title: Restarting and what acceleration costs
---

On a strongly convex function the rate $1/k^2$ of @alg:nest-agd is too slow, and @alg:nest-agd-strong must know $\mu$. A restart repairs this. The section then discusses errors in the gradient and a differential equation.

## Ripples

On a strongly convex function $f(x_k)$ rises again and again. @fig:nest-ripples runs @alg:nest-agd on the valley $\frac12 (x^2 + 100 y^2)$ from $(1, 1)$ with $L = 100$. The first step sets $y$ to zero, so the run is a problem in $x$ with $\lambda = \mu = 1$. The coordinate $x_k$ changes sign after $k = 36$, $68$, $100$ and $131$, and $f(x_k)$ has local minima at $k = 37$, $69$, $100$, $132$ and $163$. We have $f(x_{100}) = 2.05 \cdot 10^{-8}$, but $f(x_{200}) = 6.70 \cdot 10^{-6}$ and $f(x_{300}) = 2.13 \cdot 10^{-6}$.

::: figure fig:nest-ripples {fig=c4-nest-ripples width=0.85}
Nesterov's method @alg:nest-agd on $\frac12 (x^2 + 100 y^2)$ from $(1, 1)$, for 300 steps, on a logarithmic scale. The values $f(x_k)$ fall to $2 \cdot 10^{-8}$ near $k = 100$ and rise again above $10^{-6}$. The dashed line is the bound $400/(k + 1)^2$ of @thm:nest-convex-rate.
:::

The momentum causes the ripples. On an eigenvector with the eigenvalue $\lambda$, put $h = \lambda/L$. With a constant momentum $m$, a step acts on the coordinate $u_k$ as
$$ u_{k+1} = (1 + m)(1 - h) u_k - m (1 - h) u_{k-1} . $$
When $m$ is near $1$, the characteristic roots solve $z^2 - 2(1 - h) z + (1 - h) = 0$. For small $h$ they have the modulus $\sqrt{1 - h}$ and the argument $\theta \approx \sqrt{h}$, so the coordinate changes sign every $\pi/\theta$ steps. For $\lambda = \mu$ this is $\pi \sqrt{\kappa} \approx 31.4$ steps, close to the measured gaps $32$, $32$ and $31$. The momentum of @alg:nest-agd tends to $1$, so on a strongly convex function it always ends too large.

## Adaptive restart

A large momentum helps far from the minimizer and harms near it, and a rise of $f$ is a sign of the second case.

::: definition def:nest-restart (Adaptive restart)
**Adaptive restart** by function values is the following change of @alg:nest-agd, due to O'Donoghue and Candès [@odonoghue2015]. If a step gives $f(x_{k+1}) > f(x_k)$, the method keeps $x_{k+1}$, sets $t = 1$ and $y_{k+1} = x_{k+1}$, and continues.
:::

::: lean def:nest-restart
:::

::: algorithm alg:nest-restart (Nesterov's method with adaptive restart) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, the constant $L$, a start $x_0$ and a count of steps $n$.
1. set $x = y = x_0$ and $t = 1$; record $f(x)$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $x^+ = y - \nabla f(y)/L$
4. | if $f(x^+) > f(x)$: note $k$ as a restart, set $t = 1$ and $y = x^+$
5. | else: set $t^+ = (1 + \sqrt{1 + 4t^2})/2$, $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$ and $t = t^+$
6. | set $x = x^+$; record $f(x)$
7. return $x$, the record and the restart steps
:::

The function `Restart` in `examples/C4/accel/` follows the algorithm. After the gradient step it runs

```go file=examples/C4/accel/accel.go region=restart
if p.F(next) > tr.F[len(tr.F)-1] { // f went up: forget the momentum
    restarts = append(restarts, k)
    t = 1
    copy(y, next)
} else {
    tn := NextT(t)
    m := (t - 1) / tn
    for i := range y {
        y[i] = next[i] + m*(next[i]-x[i])
    }
    t = tn
}
```

@fig:nest-restart repeats the run of @fig:nest-ripples with restart. The method restarts after $k = 37$, $75$, $113$, and so on to $265$, every 38 steps, each time at the bottom of a ripple. It reaches $f(x_{300}) = 5.1 \cdot 10^{-27}$, against $2.1 \cdot 10^{-6}$ without restart (`TestRateAndRestart`). The decimal logarithm of $f$ falls by about $0.086$ per step, ten times the $0.0087$ of gradient descent.

::: figure fig:nest-restart {fig=c4-nest-restart width=0.85}
The run of @fig:nest-ripples with adaptive restart @alg:nest-restart, on a logarithmic scale. The points mark the steps after a restart. The values fall in a staircase close to a straight line. The dotted curve is the run without restart.
:::

O'Donoghue and Candès also restart when $\langle \nabla f(y_k), x_{k+1} - x_k \rangle > 0$. This test needs no value of $f$.

## Fixed restart

O'Donoghue and Candès analyse adaptive restart on quadratics. A restart at fixed intervals has a short proof of a linear rate.

::: proposition prop:nest-restart-linear (Fixed restart) {lean="none: the proof needs the convergence rate of the accelerated method, which Mathlib does not have"}
Let $f$ be $\mu$-strongly convex and L-smooth with the minimizer $x^*$, and let $K \ge 1$ with $K + 1 \ge \sqrt{8 \kappa}$. Run @alg:nest-agd for $K$ steps from $\hat x_0 = x_0$, and call the last iterate $\hat x_1$. Restart from $\hat x_1$ with $t = 1$ for $K$ more steps, and so on. Then for each $j \ge 0$
$$ f(\hat x_j) - f^* \le 2^{-j} \big( f(x_0) - f^* \big) . $$ {#eq:nest-restart-linear}
:::

::: proof
A cycle is a run of @alg:nest-agd from $\hat x_j$, so @thm:nest-convex-rate with $k = K$ gives
$$ f(\hat x_{j+1}) - f^* \le \frac{2L \lVert \hat x_j - x^* \rVert^2}{(K + 1)^2} . $$
Since $\nabla f(x^*) = 0$, the bound @eq:cvxf-strong-lower at $x^*$ gives $\lVert \hat x_j - x^* \rVert^2 \le \frac{2}{\mu} (f(\hat x_j) - f^*)$. Together,
$$ f(\hat x_{j+1}) - f^* \le \frac{4 \kappa}{(K + 1)^2} \big( f(\hat x_j) - f^* \big) \le \frac12 \big( f(\hat x_j) - f^* \big) , $$
since $(K + 1)^2 \ge 8 \kappa$. Induction on $j$ gives @eq:nest-restart-linear.
:::

So $\lceil \log_2 (1/\varepsilon) \rceil$ cycles of about $\sqrt{8 \kappa}$ steps reduce the gap by the factor $\varepsilon$. This is about $4.1 \sqrt{\kappa} \log(1/\varepsilon)$ steps, the order of the lower bound @thm:nest-lower-strong. The value $\mu$ enters only the choice of $K$: on the valley $K = 28$, since $\sqrt{800} \approx 28.3$, while adaptive restart finds its interval of 38 steps without $\mu$.

## Errors in the gradient

Acceleration is more sensitive to errors in the gradient than gradient descent is. Suppose that the gradients are accurate to a level $\delta$ in the sense of Devolder, Glineur and Nesterov [@devolder2014]. Then the error of gradient descent stays of the order of $\delta$, but that of the fast method can grow like $k \delta$: the momentum carries old errors forward. They show that every first-order method with the rate $1/k^2$ on exact gradients accumulates errors in this way.

## A differential equation

As the step goes to $0$, gradient descent follows the gradient flow $X' = -\nabla f(X)$. Su, Boyd and Candès found the limit of Nesterov's method [@su2016].

::: proposition prop:nest-ode (The differential equation of Nesterov's method) {lean="none: the limit of the iterates to the solution of a differential equation is not in Mathlib"}
Let $f$ be convex and L-smooth with a minimizer $x^*$. Run @alg:nest-agd with the step $s \le 1/L$ in place of $1/L$. As $s \to 0$, the iterates $x_k$ follow the solution $X(t)$, at the time $t = k \sqrt{s}$, of
$$ X'' + \frac{3}{t} X' + \nabla f(X) = 0 , \qquad X(0) = x_0 , \quad X'(0) = 0 . $$ {#eq:nest-ode}
For each $t > 0$,
$$ f(X(t)) - f^* \le \frac{2 \lVert x_0 - x^* \rVert^2}{t^2} . $$ {#eq:nest-ode-rate}
:::

To see the equation, write $x_{k+1} - x_k = m_{k-1} (x_k - x_{k-1}) - s \nabla f(y_k)$ with $m_{k-1} \approx 1 - 3/k = 1 - 3\sqrt{s}/t$, put $x_k = X(k \sqrt{s})$, keep the terms of order $s$, and divide by $s$. This gives @eq:nest-ode. So the friction $3/t$ comes from the momentum $1 - 3/(k + 3)$ of @sec:nest-method. The heavy ball, with a constant momentum $1 - c \sqrt{s}$, has the constant friction $c$. Su, Boyd and Candès prove the convergence to the solution; we prove only the rate, by an energy.

::: proof (Proof of @eq:nest-ode-rate)
Put $V(t) = X + \frac{t}{2} X' - x^*$ and
$$ E(t) = t^2 \big( f(X(t)) - f^* \big) + 2 \lVert V(t) \rVert^2 . $$
By @eq:nest-ode, $V' = \frac32 X' + \frac{t}{2} X'' = -\frac{t}{2} \nabla f(X)$. So
$$ E' = 2t (f(X) - f^*) + t^2 \langle \nabla f(X), X' \rangle - 2t \Big\langle X - x^* + \frac{t}{2} X', \nabla f(X) \Big\rangle = 2t \big( f(X) - f^* - \langle \nabla f(X), X - x^* \rangle \big) . $$
By convexity @eq:cvxf-first-order at $X$ toward $x^*$, $E' \le 0$. Since $X'(0) = 0$, $t^2 (f(X(t)) - f^*) \le E(t) \le E(0) = 2 \lVert x_0 - x^* \rVert^2$.
:::

With $t = 2 t_{k-1} \sqrt{s}$ and $s = 1/L$, half of $E$ is the energy @eq:nest-energy to leading order, and the rate $1/t^2$ is the rate $L/k^2$ of @thm:nest-convex-rate.

::: check chk:nest-restart
Take $\kappa = 100$. Which $K$ does @prop:nest-restart-linear choose, and how many steps does it guarantee to reduce $f - f^*$ by the factor $10^{-6}$? Compare with the 84 steps of @alg:nest-agd-strong and the 653 steps of gradient descent on the valley.
:::
