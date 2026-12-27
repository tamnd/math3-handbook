---
title: A stable substitute
---

To cut the series after $m$ terms, as in the last section, we need the singular functions. There is a substitute that needs only one linear equation of the second kind. We do not ask for $K f = g$. We look for a function that makes $\lVert K f - g \rVert$ small and is itself not large. For $\alpha > 0$ let
$$ \Phi_\alpha(f) = \lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2 \qquad (f \in L^2(I)) . $$ {#eq:hske-tikhonov-functional}
This is *Tikhonov's method*. The number $\alpha$ sets the price of a large $f$.

In this section $g$ are the exact data, and $g^\delta$ are the measured data with $\lVert g^\delta - g \rVert \le \delta$. We write $f_\alpha$ for the result from $g$ and $f_\alpha^\delta$ for the result from $g^\delta$.

::: theorem thm:hske-tikhonov (Tikhonov's method) {lean="none: the library has no Schmidt expansion and no method for ill-posed equations"}
Let $\alpha > 0$.

1. For each $g \in L^2(J)$ the functional $\Phi_\alpha$ has exactly one minimum point $f_\alpha$. It is the only solution of $\alpha f + K^* K f = K^* g$, and
$$ f_\alpha = (\alpha I + K^* K)^{-1} K^* g = \sum_n \frac{s_n}{s_n^2 + \alpha} \, \langle \tilde e_n, g \rangle \, e_n . $$ {#eq:hske-tikhonov}
2. Let $K f = g$ have a solution, let $f^\dagger$ be the one with the least norm, and let $\lVert g^\delta - g \rVert \le \delta$. Then
$$ \lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \lVert f_\alpha - f^\dagger \rVert , \qquad \lVert f_\alpha - f^\dagger \rVert \to 0 \quad (\alpha \to 0) . $$ {#eq:hske-tikhonov-error}
3. If we choose $\alpha = \alpha(\delta)$ such that $\alpha(\delta) \to 0$ and $\frac{\delta^2}{\alpha(\delta)} \to 0$ as $\delta \to 0$, then $f_{\alpha(\delta)}^\delta \to f^\dagger$ in $L^2(I)$.
:::

::: proof
*Part 1.* Let $f_\alpha$ be the sum on the right of @eq:hske-tikhonov. It converges in $L^2(I)$, since $\frac{s_n}{s_n^2 + \alpha}$ is bounded. From $K^* K f = \sum s_n^2 \langle e_n, f \rangle e_n$ and $K^* g = \sum s_n \langle \tilde e_n, g \rangle e_n$ we see that $\alpha f_\alpha + K^* K f_\alpha = K^* g$. For $h \in L^2(I)$ we multiply out:
$$ \Phi_\alpha(f_\alpha + h) = \Phi_\alpha(f_\alpha) + 2 \operatorname{Re} \langle K^*(K f_\alpha - g) + \alpha f_\alpha , h \rangle + \lVert K h \rVert^2 + \alpha \lVert h \rVert^2 . $$ {#eq:hske-tikhonov-square}
The scalar product is 0. So $\Phi_\alpha(f_\alpha + h) > \Phi_\alpha(f_\alpha)$ for $h \ne 0$, and $f_\alpha$ is the only minimum point. If $\alpha h + K^* K h = 0$, then $0 = \langle h, \alpha h + K^* K h \rangle = \alpha \lVert h \rVert^2 + \lVert K h \rVert^2$ and $h = 0$. So the equation has only one solution. Its right side can be any function in $L^2(I)$ by the Fredholm alternative, so $\alpha I + K^* K$ has an inverse.

*Part 2.* For $s > 0$ we have $s^2 + \alpha \ge 2 s \sqrt\alpha$, so $\frac{s}{s^2 + \alpha} \le \frac{1}{2 \sqrt\alpha}$. The method is linear in the data, and Bessel's inequality gives
$$ \lVert f_\alpha^\delta - f_\alpha \rVert^2 = \sum_n \Big( \frac{s_n}{s_n^2 + \alpha} \Big)^2 |\langle \tilde e_n, g^\delta - g \rangle|^2 \le \frac{\delta^2}{4 \alpha} . $$
This is the first bound. For the second, $\langle \tilde e_n, g \rangle = s_n \langle e_n, f^\dagger \rangle$, and $f^\dagger = \sum \langle e_n, f^\dagger \rangle e_n$ by @thm:hske-picard. So
$$ f^\dagger - f_\alpha = \sum_n \frac{\alpha}{s_n^2 + \alpha} \, \langle e_n, f^\dagger \rangle \, e_n . $$ {#eq:hske-bias}
In $\lVert f^\dagger - f_\alpha \rVert^2 = \sum_n \big( \frac{\alpha}{s_n^2 + \alpha} \big)^2 |\langle e_n, f^\dagger \rangle|^2$ each term goes to 0 as $\alpha \to 0$, and it is at most $|\langle e_n, f^\dagger \rangle|^2$, which has a finite sum. By dominated convergence for sums the total goes to 0.

*Part 3.* Both terms of the bound in @eq:hske-tikhonov-error go to 0.
:::

In @eq:hske-tikhonov the factor $\frac{1}{s_n}$ of Picard's series is replaced by $\frac{s_n}{s_n^2 + \alpha}$. For $s_n^2$ much larger than $\alpha$ the two are almost equal. For $s_n^2$ much smaller than $\alpha$ the new factor is near $\frac{s_n}{\alpha}$, so these terms almost disappear. In the package this is one line of code for the coefficients $c_n = \langle \tilde e_n, g \rangle$.

```go file=examples/N24/schmidt/schmidt.go region=tikhonov
c := s.Coefficients(g)
for n, sn := range s.S {
    c[n] *= sn / (sn*sn + alpha)
}
f := s.sum(c)
```

The error in @eq:hske-tikhonov-error has two parts that pull in different directions. The part $\frac{\delta}{2 \sqrt\alpha}$ comes from the errors of the data and grows if $\alpha$ becomes small. The part $\lVert f_\alpha - f^\dagger \rVert$ comes from the method and grows with $\alpha$. So there is a best $\alpha$ between.

::: example ex:hske-noisy-derivative (The derivative of a function with errors)
Let $g(x) = x - \frac{x^3}{3}$ on $[0, 1]$. The solution of $V f = g$ is $f^\dagger(x) = 1 - x^2$. We take 200 cells with the values of $g$ at their centres, and to each value we add a random number between $-0.01$ and $0.01$. The error has the norm $\delta = 0.00554$.

Difference quotients of neighbouring values are useless: the largest error is $3.76$. Tikhonov's method gives the following errors $\lVert f_\alpha^\delta - f^\dagger \rVert$. The row "method" is $\lVert f_\alpha - f^\dagger \rVert$, and the row "data" is $\lVert f_\alpha^\delta - f_\alpha \rVert$.

| $\alpha$ | $10^{-6}$ | $10^{-4}$ | $10^{-3}$ | $5 \cdot 10^{-3}$ | $10^{-2}$ | $10^{-1}$ | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| error | 1.7303 | 0.1565 | 0.0329 | 0.0155 | 0.0210 | 0.1465 | 0.5202 |
| method | 0.0000 | 0.0002 | 0.0020 | 0.0095 | 0.0184 | 0.1457 | 0.5200 |
| data | 1.7303 | 0.1565 | 0.0328 | 0.0111 | 0.0069 | 0.0014 | 0.0003 |

The smallest error is $0.0155$, near $\alpha = 0.0047$. @fig:hske-tikhonov shows the whole curve.
:::

::: figure fig:hske-tikhonov {fig=n24-hske-tikhonov width=0.8}
The error $\lVert f_\alpha^\delta - f^\dagger \rVert$ in @ex:hske-noisy-derivative as a function of $\alpha$, with logarithmic scales. The dashed lines are its two parts, from the data (falling) and from the method (rising).
:::

## How to choose the parameter

Part 3 of @thm:hske-tikhonov permits many rules, for example $\alpha = \delta$. Without one of the two conditions the method can fail.

- If $\alpha$ does not go to 0, for example $\alpha = \alpha_0$ for all $\delta$, then $f_{\alpha_0}^\delta \to f_{\alpha_0}$ as $\delta \to 0$, and by @eq:hske-bias this is not $f^\dagger$ if $f^\dagger \ne 0$.
- If $\alpha = \delta^2$ and $K$ has infinitely many singular values, take $\delta = s_n$ and $g^\delta = g + \delta \tilde e_n$. Then $f_\alpha^\delta - f_\alpha = \frac{s_n \delta}{s_n^2 + \alpha} e_n = \frac12 e_n$. So the result keeps the error $\frac12$ although $\delta = s_n \to 0$.

How fast does the error go to 0? There is no answer for all $f^\dagger$: the part $\lVert f_\alpha - f^\dagger \rVert$ can go to 0 as slowly as we want, if the coefficients $\langle e_n, f^\dagger \rangle$ fall slowly. The coefficient number $n$ of $f^\dagger - f_\alpha$ is $\frac{\alpha}{s_n^2 + \alpha} \langle e_n, f^\dagger \rangle$. It is at least half of $\langle e_n, f^\dagger \rangle$ if $s_n^2 \le \alpha$. We need to know something about $f^\dagger$. A **source condition** says that $f^\dagger$ itself comes out of the smoothing operator: $f^\dagger = K^* w$ with $w \in L^2(J)$, or more strongly $f^\dagger = K^* K w$ with $w \in L^2(I)$.

::: proposition prop:hske-rates (Rates) {lean="none: the library has no Schmidt expansion and no method for ill-posed equations"}
Let $K f = g$ have a solution, let $f^\dagger$ be the one with the least norm, and let $\lVert g^\delta - g \rVert \le \delta$ with $\delta > 0$.

1. If $f^\dagger = K^* w$ with $w \in L^2(J)$, then $\lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \frac{\sqrt\alpha}{2} \lVert w \rVert$. For $\alpha = \delta$ the error is at most $\frac{1 + \lVert w \rVert}{2} \, \delta^{1/2}$.
2. If $f^\dagger = K^* K w$ with $w \in L^2(I)$, then $\lVert f_\alpha^\delta - f^\dagger \rVert \le \frac{\delta}{2 \sqrt\alpha} + \alpha \lVert w \rVert$. For $\alpha = \delta^{2/3}$ the error is at most $\big( \frac12 + \lVert w \rVert \big) \, \delta^{2/3}$.
:::

::: proof
In the first case $\langle e_n, f^\dagger \rangle = \langle K e_n, w \rangle = s_n \langle \tilde e_n, w \rangle$. The coefficient in @eq:hske-bias becomes $\frac{\alpha s_n}{s_n^2 + \alpha} \langle \tilde e_n, w \rangle$, and $\frac{\alpha s_n}{s_n^2 + \alpha} \le \frac{\alpha}{2 \sqrt\alpha} = \frac{\sqrt\alpha}{2}$. By Bessel's inequality $\lVert f_\alpha - f^\dagger \rVert \le \frac{\sqrt\alpha}{2} \lVert w \rVert$. In the second case $\langle e_n, f^\dagger \rangle = \langle K^* K e_n, w \rangle = s_n^2 \langle e_n, w \rangle$, and $\frac{\alpha s_n^2}{s_n^2 + \alpha} \le \alpha$. So $\lVert f_\alpha - f^\dagger \rVert \le \alpha \lVert w \rVert$. Now use @eq:hske-tikhonov-error, and put in the values of $\alpha$.
:::

For a smoothing operator a source condition is a condition on the smoothness of $f^\dagger$ and on its values at the ends. For $V$ we have $(V^* w)(y) = \int_y^1 w(x) \, dx$. So $f^\dagger = V^* w$ means that $f^\dagger$ is absolutely continuous with $f^\dagger(1) = 0$ and $w = -(f^\dagger)' \in L^2[0, 1]$.

::: example ex:hske-rates (The two rates for the derivative)
For $f^\dagger = 1 - x^2$ we have $f^\dagger = V^* w_1$ with $w_1(x) = 2x$, and $w_1 = V w_2$ with $w_2 = 2$. So both source conditions hold, with $\lVert w_1 \rVert = \frac{2}{\sqrt3}$ and $\lVert w_2 \rVert = 2$. We repeat @ex:hske-noisy-derivative with random errors up to $\varepsilon$.

| $\varepsilon$ | $\delta$ | error for $\alpha = \delta$ | bound $1.077 \, \delta^{1/2}$ | error for $\alpha = \delta^{2/3}$ | bound $2.5 \, \delta^{2/3}$ | smallest error, with its $\alpha$ |
| --- | --- | --- | --- | --- | --- | --- |
| 0.1 | 0.0554 | 0.1001 | 0.2536 | 0.2007 | 0.3634 | 0.0627, 0.0195 |
| 0.01 | 0.00554 | 0.0158 | 0.0802 | 0.0549 | 0.0783 | 0.0155, 0.0047 |
| 0.001 | 0.000554 | 0.0051 | 0.0254 | 0.0128 | 0.0169 | 0.0038, 0.0012 |
| 0.0001 | 0.0000554 | 0.0023 | 0.0080 | 0.0028 | 0.0036 | 0.0010, 0.0003 |

All errors are below the bounds. For $\alpha = \delta^{2/3}$ the error is mostly from the method, near $\alpha \lVert w_2 \rVert$. For $\alpha = \delta$ it is smaller here, because random errors have only a small part in each direction $\tilde e_n$, and the bound is for the worst direction. Now compare the last two rows. The bound for $\alpha = \delta$ falls by the factor $\sqrt{10} = 3.2$, and the error only by $2.2$. It was far below the bound and comes nearer to it. The error for $\alpha = \delta^{2/3}$ falls by $4.5$, near $10^{2/3} = 4.6$.
:::

If $K$ has infinitely many singular values, the exponent $\frac23$ cannot be made larger by a better rule for $\alpha$ or by a smoother $f^\dagger$ (@exr:hske-tikhonov-order). The rules of @prop:hske-rates need $\delta$ and a source condition. In practice one also takes $\alpha$ from the data, for example so that $\lVert K f_\alpha^\delta - g^\delta \rVert$ has the size of $\delta$. The theory of such rules is in [@engl1996].

::: check chk:hske-tikhonov
1. What is $f_\alpha$ for the kernel $k = 1$ on $[0, 1]^2$ and the data $g = 1$? What is its limit for $\alpha \to 0$?
2. Is $\alpha = \delta^{1/2}$ a rule that part 3 of @thm:hske-tikhonov permits? What does part 1 of @prop:hske-rates give for it?
3. Does $f^\dagger = 1$ satisfy the source condition $f^\dagger = V^* w$?
:::
