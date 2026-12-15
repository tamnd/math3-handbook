---
title: Solutions
---

## Check yourself

::: answer chk:ode-intro
1. $y' = 2x \cdot Ce^{x^2} = 2xy$. The condition $y(0) = C = 3$ gives $y = 3e^{x^2}$.
2. The slope at $(1, 2)$ is $1 + 4 = 5$. The slope $x^2 + y^2$ is 0 only at the origin.
3. By @ex:ode-antiderivative, $y = 2 + \int_0^x \cos t\,dt = 2 + \sin x$.
:::

::: answer chk:ode-exponential
1. $T_{1/2} = (\ln 2)/0.1 = 6.93$ days.
2. By @eq:ode-exp-solution, $y = 2e^{-3(x - 1)}$.
3. $k = (\ln 2)/20$ per year, and $e^{kt} = 10$ gives $t = 20 \ln 10 / \ln 2 = 66.4$ years.
:::

::: answer chk:ode-separable
1. $e^y y' = 1$, so $e^y = x + C$, and $y(0) = 0$ gives $C = 1$. So $y = \ln(1 + x)$, on $(-1, \infty)$.
2. $y y' = x$, so $y^2 = x^2 + 1$. Since $y(0) = 1 > 0$, $y = \sqrt{x^2 + 1}$, on $\mathbb{R}$.
3. By @eq:ode-logistic-solution, $y = 50$ when $9 e^{-0.5t} = 1$, so $t = 2 \ln 9 = 4.39$ years.
:::

::: answer chk:ode-linear
1. $(e^{2x} y)' = 4e^{2x}$, so $e^{2x} y = 2e^{2x} - 2$ and $y = 2 - 2e^{-2x}$.
2. $(y/x)' = (y' - y/x)/x = 1$, so $y/x = x + C$ and $y = x^2 + Cx$.
3. By @ex:ode-forced, $y(x) - \tfrac12(\sin x - \cos x) = Ce^{-x}$ with $C = y(0) + \tfrac12$.
:::

::: answer chk:ode-oscillator
1. $y = 2 \cos x - \sin x$, by @thm:sin-cos-ode.
2. $R = \sqrt 2$ and $\cos \varphi = \sin \varphi = 1/\sqrt 2$, so $\varphi = \pi/4$ and $\cos x + \sin x = \sqrt 2 \cos(x - \pi/4)$.
3. $(\sin 2x)'' = -4 \sin 2x$, so $y'' + y = -3 \sin 2x$, which is not 0. The function solves $y'' + 4y = 0$.
:::

::: answer chk:ode-picard
1. $\varphi_1 = 1 + x^2$, $\varphi_2 = 1 + \int_0^x 2t(1 + t^2)\,dt = 1 + x^2 + x^4/2$, $\varphi_3 = 1 + x^2 + x^4/2 + x^6/6$. These are partial sums of the series of $e^{x^2}$, the solution.
2. Yes, with $L = 1$, since $\big| |y| - |z| \big| \le |y - z|$. No for $\sqrt{|y|}$: with $z = 0$ the quotient $\sqrt{|y|}/|y| = 1/\sqrt{|y|}$ is not bounded as $y \to 0$.
3. On $R$ we have $|1 + y^2| \le 2 = M$ and $|y^2 - z^2| \le 2|y - z|$, so $L = 2$ and $h = \min(1, \tfrac12) = \tfrac12$. The solution $\tan x$ exists on $(-\pi/2, \pi/2)$, which is longer.
:::

::: answer chk:ode-euler
1. $y_1 = 1 + 0.5 \cdot 1 = 1.5$ and $y_2 = 1.5 + 0.5 \cdot (0.5 + 1.5) = 2.5$. The solution has $y(1) = 2e - 2 = 3.4366$, so the error is $0.94$.
2. $s_1 = 1$ and $s_2 = 1 + h$, so $y_1 = 1 + \tfrac12 h (2 + h) = 1 + h + h^2/2$. This is the start of the series of $e^h$, and the difference is about $h^3/6$.
3. The error of Euler's method is about $ch$, so $h$ must shrink by the factor 10. For Heun's method the error is about $ch^2$, and the factor is $\sqrt{10} = 3.16$.
:::

## Exercises

::: solution exr:ode-verify
1. $y' = e^x + x e^x = e^x + y$.
2. $y' = -2x/(1 + x^2)^2 = -2x y^2$.
3. $y' = 1/(2\sqrt x)$, so $2xy' = \sqrt x = y$.
4. $y'' = -3 \cos x + \sin x = -y$, $y(0) = 3$ and $y'(0) = -3 \sin 0 - \cos 0 = -1$.
:::

::: solution exr:ode-separable-practice
1. $y y' = x^2$ gives $y^2 = 1 + \tfrac23 x^3$, so $y = \sqrt{1 + 2x^3/3}$, for $x > -(3/2)^{1/3} = -1.1447$.
2. $y'/(1 + y^2) = 1$ gives $\arctan y = x + \pi/4$, so $y = \tan(x + \pi/4)$, on $(-3\pi/4, \pi/4)$.
3. $y'/y = \cos x$ gives $\ln(y/2) = \sin x$, so $y = 2e^{\sin x}$, on $\mathbb{R}$.
:::

::: solution exr:ode-linear-practice
1. $(e^{3x} y)' = 6e^{3x}$, so $y = 2 - 2e^{-3x}$.
2. With $P = -x^2$: $(e^{-x^2} y)' = x e^{-x^2}$, so $e^{-x^2} y = \tfrac12 - \tfrac12 e^{-x^2}$ and $y = \tfrac12 (e^{x^2} - 1)$.
3. $(xy)' = xy' + y = x^2$, so $xy = x^3/3 + C$, and $y(1) = 1$ gives $C = \tfrac23$. So $y = x^2/3 + 2/(3x)$.
:::

::: solution exr:ode-euler-hand
The steps give $y_1 = 1$, $y_2 = 0.875$, $y_3 = 0.65625$ and $y_4 = 0.41015625$. The solution has $e^{-1} = 0.367879$ at $x = 1$, so the error is $0.0423$.
:::

::: solution exr:ode-cooling
1. $u = T - A$ satisfies $u' = -ku$, so $T(t) = A + (T_0 - A) e^{-kt}$ by @thm:exp-ode-unique.
2. $20 + 70 e^{-5k} = 80$ gives $k = \ln(7/6)/5 = 0.03083$ per minute.
3. $70 e^{-kt} = 30$ gives $t = \ln(7/3)/k = 27.5$ minutes.
:::

::: solution exr:ode-logistic-solve
1. Let $c = K/y_0 - 1$ and $D = 1 + ce^{-rt}$, so $y = K/D$. Then $y' = Krce^{-rt}/D^2$, and $ry(1 - y/K) = r(K/D)(D - 1)/D = Krce^{-rt}/D^2$. Also $y(0) = K/(1 + c) = y_0$. For $y_0 > 0$ we have $c > -1$, so $D > 0$ for $t \ge 0$.
2. $y = K/2$ if and only if $ce^{-rt} = 1$, that is $t = (\ln c)/r = t^*$, and $c > 1$ for $y_0 < K/2$. Since $ce^{-rt^*} = 1$, we get $y(t^* \pm s) = K/(1 + e^{\mp rs})$, and $\dfrac{1}{1 + e^{-rs}} + \dfrac{1}{1 + e^{rs}} = 1$.
3. For $y_0 < 0$ we have $c < -1$, and $D$ is 0 at $t_1 = \ln(-c)/r > 0$. The solution decreases and tends to $-\infty$ as $t \to t_1$. A population is never negative, so this case has no meaning for the model.
:::

::: solution exr:ode-oscillator
1. By the chain rule $z'(x) = y'(x/\omega)/\omega$ and $z''(x) = y''(x/\omega)/\omega^2 = -y(x/\omega) = -z(x)$. So $z = a \cos + b \sin$, and $y(x) = z(\omega x) = a \cos \omega x + b \sin \omega x$.
2. $\omega = \sqrt{50/0.5} = 10$ per second, so the period is $2\pi/10 = 0.628$ seconds.
:::

::: solution exr:ode-blow-up
1. $y'/y^3 = 1$ gives $\tfrac12(1 - y^{-2}) = x$, so $y = 1/\sqrt{1 - 2x}$ for $x < \tfrac12$. It tends to infinity as $x \to \tfrac12$.
2. In the same way $y = c/\sqrt{1 - 2c^2 x}$, for $x < 1/(2c^2)$.
3. By @thm:linear-first-order the solution exists on all of $\mathbb{R}$. It is continuous there, so it is bounded on each closed interval by @thm:extreme-value, and it cannot tend to infinity at a finite point.
:::

::: solution exr:ode-picard-practice
1. $\varphi_1 = \int_0^x t\,dt = x^2/2$, $\varphi_2 = \int_0^x (t + t^2/2)\,dt = x^2/2 + x^3/6$, and $\varphi_3 = x^2/2 + x^3/6 + x^4/24$.
2. $\varphi_n = \sum_{k=2}^{n+1} x^k/k!$, by induction. The limit is $e^x - 1 - x$.
3. $(e^{-x} y)' = x e^{-x}$ gives $e^{-x} y = 1 - (x + 1) e^{-x}$, so $y = e^x - x - 1$, the same function.
:::

::: solution exr:ode-bernoulli
1. $v' = (1 - m) y^{-m} y' = (1 - m) y^{-m} (q y^m - p y) = (1 - m)(q - p v)$.
2. The logistic equation is $y' - ry = -(r/K) y^2$, with $m = 2$, $p = -r$ and $q = -r/K$. So $v = 1/y$ satisfies $v' + rv = r/K$, with the solution $v = 1/K + (1/y_0 - 1/K)e^{-rt}$ by @thm:linear-first-order. Then $y = 1/v$ is @eq:ode-logistic-solution.
:::

::: hint exr:ode-continuous-dependence
Apply @thm:gronwall to $u = |y - z|$ with $C = |y_0 - z_0|$. For $y' = y$ the difference is exactly $(y_0 - z_0)e^{x - x_0}$. In part 3 the distance is $0.001\, e^{10} = 22.0$.
:::

::: hint exr:ode-lipschitz
For $\sin(xy)$ and $xy^2$ use @prop:mvt-lipschitz with the derivatives $x \cos(xy)$ and $2xy$ in $y$. For $x|y|$ use $\big| |y| - |z| \big| \le |y - z|$. For $\sqrt{|y|}$ compare with $z = 0$. In part 2, try $y = x^2/4$ for $x \ge 0$.
:::

::: hint exr:ode-euler-stability
In part 1, $|1 - \lambda h| < 1$ if and only if $0 < \lambda h < 2$. In part 2, with $s = \lambda h$, the number $1 - s + s^2/2$ is at least $\tfrac12$, and it is less than 1 if and only if $0 < s < 2$. In part 3, solve $y_{k+1} = y_k - \lambda h y_{k+1}$ for $y_{k+1}$.
:::

::: hint exr:ode-heun-order
The solution at $x = 2$ is $e^{-4}$. In part 2 the local error is $\sum_{k \ge 3} h^k/k!$. In part 3 the ratio tends to 16: the method has order 4.
:::

::: hint exr:ode-peano
In step 2, choose for each $\varepsilon > 0$ finitely many rational points of $J$ with gaps less than $\varepsilon/(3M)$; the bound of step 1 controls the values between them. In step 3, $\psi_n'$ is equal to $f$ at the left end of each step, and the uniform continuity of $f$ (@thm:heine-cantor, in its form for a rectangle) makes the difference to $f(t, \psi_n(t))$ small.
:::
