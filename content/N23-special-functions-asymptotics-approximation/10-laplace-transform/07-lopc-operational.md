---
title: Operational calculus
---

## Heaviside's rules

Oliver Heaviside solved differential equations of physics with a symbol $p$ for $\frac{d}{dt}$. He calculated with $p$ as with a number, and he judged his rules by their results. The transform makes statements out of such rules. An **operational calculus** is a method that replaces operations on functions, like the derivative and the integral, by multiplication with functions of one symbol. With the Laplace transform the symbol is the variable $s$:

- the derivative $f'$ becomes $s F(s) - f(0)$, by @eq:lopc-derivative-rule;
- the integral $\int_0^t f$ becomes $\frac{F(s)}{s}$;
- the convolution with a function $k$ becomes the product with $K(s)$.

Two further rules of Heaviside turn a function of $p$ into a function of $t$. The first expands in powers of $\frac1p$, and the second uses partial fractions.

::: proposition prop:lopc-heaviside (Two expansions) {lean="none: Mathlib has no operational rules for the Laplace transform"}
1. Let $|a_n| \le C R^n$ for $n = 0, 1, 2, \dots$, with constants $C, R \ge 0$. Then $f(t) = \sum_{n \ge 0} a_n \frac{t^n}{n!}$ converges for all $t \ge 0$, and
$$ F(s) = \sum_{n=0}^\infty \frac{a_n}{s^{n+1}} \qquad (\operatorname{Re} s > R) . $$ {#eq:lopc-heaviside-series}
2. Let $P$ and $Q$ be polynomials with $\deg P < \deg Q$, and let $Q$ have only simple zeros $\alpha_1, \dots, \alpha_m$. Then $\frac{P(s)}{Q(s)}$ is the transform, for $\operatorname{Re} s > \max_k \operatorname{Re} \alpha_k$, of
$$ f(t) = \sum_{k=1}^m \frac{P(\alpha_k)}{Q'(\alpha_k)} \, e^{\alpha_k t} . $$ {#eq:lopc-heaviside-expansion}
:::

::: proof
*Part 1.* We have $\sum_n |a_n| \frac{t^n}{n!} \le C e^{Rt}$, and $\int_0^\infty e^{-t \operatorname{Re} s} \, C e^{Rt} \, dt < \infty$ for $\operatorname{Re} s > R$. By dominated convergence for the partial sums (@thm:mct-dominated) we can integrate term by term, and $\mathcal{L}\{t^n\} = n! \, s^{-n-1}$.

*Part 2.* The function $\frac PQ - \sum_k \frac{P(\alpha_k)}{Q'(\alpha_k)} \frac{1}{s - \alpha_k}$ has only removable singularities, because the residue of $\frac PQ$ at a simple zero $\alpha_k$ of $Q$ is $\frac{P(\alpha_k)}{Q'(\alpha_k)}$. So it extends to an entire function. It tends to 0 as $|s| \to \infty$, and by Liouville's theorem (@thm:cif-liouville) it is 0. Each term $\frac{1}{s - \alpha_k}$ is the transform of $e^{\alpha_k t}$.
:::

The first rule gives in one line the calculation of @ex:lopc-bessel for $\operatorname{Re} s > 1$. It also works in the other direction. A function that is holomorphic for $|s| > R$ with the value 0 at $\infty$ is the transform of an entire function. Compare @ex:lopc-bessel-loop, where the singularities lie in $|s| \le 1$.

::: pitfall pit:lopc-order (The order of $p$ and $p^{-1}$)
Let $D$ be the derivative and $I$ the integral from 0. Then $D I f = f$ for a continuous $f$, but $I D f = f - f(0)$ for a function $f$ with a continuous derivative. So $p \, p^{-1} = 1$ and $p^{-1} p \ne 1$, and a calculation that cancels them in the wrong order loses the initial values. The transform keeps the account: $\frac1s \big( s F(s) - f(0) \big) = F(s) - \frac{f(0)}{s}$.
:::

## Integrals of any order

The rule with $\frac1s$ can be used again. The function $s^{-n} F(s)$ belongs to the integral that is repeated $n$ times. What belongs to $s^{-1/2} F(s)$? We need a function with the transform $s^{-\alpha}$. For $\alpha > 0$ and $s > 0$ the substitution $w = st$ gives
$$ \frac{1}{\Gamma(\alpha)} \int_0^\infty t^{\alpha - 1} e^{-st} \, dt = s^{-\alpha} . $$ {#eq:lopc-power}
The left side converges absolutely for $\operatorname{Re} s > 0$ and is holomorphic there (@thm:lopc-abscissa). The same is true for $s^{-\alpha}$ with the principal branch, $s^{-\alpha} = e^{-\alpha \operatorname{Log} s}$. By the identity theorem @eq:lopc-power holds for $\operatorname{Re} s > 0$. This leads to the next definition.

::: definition def:lopc-fractional (Fractional integral) {lean="none: Mathlib has no integral of fractional order"}
Let $\alpha > 0$ and $T > 0$, and let $f \in L^1[0, T]$. The **fractional integral** of $f$ of order $\alpha$ is
$$ I^\alpha f(t) = \frac{1}{\Gamma(\alpha)} \int_0^t (t - u)^{\alpha - 1} f(u) \, du $$ {#eq:lopc-fractional}
for each $t \in [0, T]$ at which the integral converges absolutely.
:::

For $\alpha = 1$ this is the integral $\int_0^t f$. The value at $t$ depends only on $f$ on $[0, t]$. So the definition also applies to a locally integrable function on $[0, \infty)$, and $T$ has no influence.

::: proposition prop:lopc-fractional (Rules for fractional integrals) {lean="none: Mathlib has no integral of fractional order"}
Let $\alpha, \beta > 0$ and $f \in L^1[0, T]$.

1. $I^\alpha f(t)$ exists for almost every $t \in [0, T]$, and
$$ \lVert I^\alpha f \rVert_1 \le \frac{T^\alpha}{\Gamma(\alpha + 1)} \, \lVert f \rVert_1 \qquad \text{in } L^1[0, T] . $$ {#eq:lopc-fractional-bound}
2. $I^\alpha I^\beta f = I^{\alpha + \beta} f$ almost everywhere on $[0, T]$.
3. Let $f$ be locally integrable on $[0, \infty)$, and let its transform converge absolutely at a point $s$ with $\operatorname{Re} s > 0$. Then the transform of $I^\alpha f$ converges absolutely at $s$, and it is $s^{-\alpha} F(s)$ with the principal branch.
:::

::: proof
*Part 1.* By Tonelli's theorem (@thm:fub-tonelli)
$$ \int_0^T \int_0^t (t - u)^{\alpha - 1} |f(u)| \, du \, dt = \int_0^T |f(u)| \, \frac{(T - u)^\alpha}{\alpha} \, du \le \frac{T^\alpha}{\alpha} \, \lVert f \rVert_1 . $$
So the inner integral is finite for almost every $t$. Division by $\Gamma(\alpha)$ gives the bound, since $\alpha \Gamma(\alpha) = \Gamma(\alpha + 1)$.

*Part 2.* First let $f \ge 0$. Tonelli's theorem gives for each $t$
$$ I^\alpha I^\beta f(t) = \frac{1}{\Gamma(\alpha) \Gamma(\beta)} \int_0^t f(u) \int_u^t (t - v)^{\alpha - 1} (v - u)^{\beta - 1} \, dv \, du . $$
In the inner integral we put $v = u + (t - u) w$. It is $(t - u)^{\alpha + \beta - 1} \int_0^1 (1 - w)^{\alpha - 1} w^{\beta - 1} \, dw$, and the last factor is $\frac{\Gamma(\alpha) \Gamma(\beta)}{\Gamma(\alpha + \beta)}$ by the formula for the [[beta-function]] (@prop:gz-beta-gamma). So $I^\alpha I^\beta f(t) = I^{\alpha + \beta} f(t)$ for each $t$, where both sides can be $\infty$. For a general $f$ the values for $|f|$ are finite for almost every $t$, by part 1. At such $t$ Fubini's theorem allows the same calculation for $f$.

*Part 3.* The function $I^\alpha f$ is the convolution of $f$ and $\frac{t^{\alpha - 1}}{\Gamma(\alpha)}$. The transform of the second function converges absolutely for $\operatorname{Re} s > 0$ and is $s^{-\alpha}$ by @eq:lopc-power. So the claim is @thm:lopc-convolution.
:::

If $f$ is continuous, part 2 holds at every $t$, because the values for $|f|$ are finite everywhere. The second part would also follow from the third and @cor:lopc-unique, after an extension of $f$ by 0 to $[0, \infty)$.

## Abel's equation

**Abel's integral equation** is the equation
$$ \frac{1}{\Gamma(\alpha)} \int_0^t (t - u)^{\alpha - 1} f(u) \, du = g(t) \qquad (0 \le t \le T) $$ {#eq:lopc-abel}
for an unknown $f$, with $0 < \alpha < 1$. The transform shows what the solution must be. In terms of transforms the equation is $s^{-\alpha} F = G$. So
$$ F = s^\alpha G = s^{\alpha - 1} \cdot s G = s^{-(1 - \alpha)} \big( g(0) + \mathcal{L}\{g'\} \big) , $$
and this is the transform of $g(0) \frac{t^{-\alpha}}{\Gamma(1 - \alpha)} + I^{1 - \alpha} g'$. The theorem says that this is right on a finite interval too, where no transform is needed.

::: theorem thm:lopc-abel-equation (The solution of Abel's equation) {lean="none: Mathlib has no theorem on Abel's integral equation"}
Let $0 < \alpha < 1$, let $T > 0$, and let $g$ be absolutely continuous on $[0, T]$. Then there is exactly one $f \in L^1[0, T]$, up to values on a set of measure 0, with $I^\alpha f = g$ almost everywhere on $[0, T]$. It is
$$ f(t) = \frac{1}{\Gamma(1 - \alpha)} \Big( g(0) \, t^{-\alpha} + \int_0^t (t - u)^{-\alpha} g'(u) \, du \Big) . $$ {#eq:lopc-abel-solution}
It is also the derivative of $I^{1 - \alpha} g$, almost everywhere.
:::

::: proof
*Uniqueness.* Let $f \in L^1[0, T]$ with $I^\alpha f = g$ almost everywhere. We apply $I^{1 - \alpha}$ to both sides. By @prop:lopc-fractional
$$ \int_0^t f(u) \, du = I^1 f(t) = I^{1 - \alpha} I^\alpha f(t) = I^{1 - \alpha} g(t) $$ {#eq:lopc-abel-step}
for almost every $t$. The left side is continuous in $t$, and its derivative is $f(t)$ for almost every $t$ (@thm:ldiff-ftc). The right side is continuous too, since $g$ is continuous and $I^{1 - \alpha} g(t) = \frac{1}{\Gamma(1 - \alpha)} \int_0^t w^{-\alpha} g(t - w) \, dw$. So @eq:lopc-abel-step holds for every $t$, and $g$ determines $f$ almost everywhere, as the derivative of $I^{1 - \alpha} g$.

*Existence.* Let $f$ be the function in @eq:lopc-abel-solution. Since $g' \in L^1[0, T]$, the second term is $I^{1 - \alpha} g'$, and it is in $L^1[0, T]$ by @prop:lopc-fractional. The first term is integrable because $\alpha < 1$. For $t > 0$ the substitution $u = tw$ gives
$$ I^\alpha \Big\{ \frac{u^{-\alpha}}{\Gamma(1 - \alpha)} \Big\}(t) = \frac{1}{\Gamma(\alpha) \Gamma(1 - \alpha)} \int_0^1 (1 - w)^{\alpha - 1} w^{-\alpha} \, dw = 1 , $$ {#eq:lopc-abel-one}
because the integral is $\Gamma(\alpha) \Gamma(1 - \alpha)$ by @prop:gz-beta-gamma. By part 2 of @prop:lopc-fractional $I^\alpha I^{1 - \alpha} g' = I^1 g'$ almost everywhere. Together
$$ I^\alpha f(t) = g(0) + \int_0^t g'(u) \, du = g(t) $$
for almost every $t \in [0, T]$, because $g$ is absolutely continuous (@thm:ldiff-ftc).
:::

::: example ex:lopc-abel (Abel's problem)
A bead slides without friction down a curve in a vertical plane, from rest at the height $h$ to the lowest point at the height 0. Suppose that we know the time $T(h)$ of the descent for each $h$. Can we find the curve?

Let $S(y)$ be the length of the curve from the lowest point to the height $y$, and let $\kappa$ be the acceleration of gravity. At the height $y$ the bead has the speed $\sqrt{2\kappa (h - y)}$. So
$$ T(h) = \int_0^h \frac{S'(y)}{\sqrt{2\kappa (h - y)}} \, dy , \qquad \text{or} \qquad I^{1/2} S' = \sqrt{\frac{2\kappa}{\pi}} \; T , $$
because $\Gamma(\frac12) = \sqrt\pi$. This is Abel's equation with $\alpha = \frac12$. For an absolutely continuous $T$ @thm:lopc-abel-equation gives
$$ S'(y) = \frac{\sqrt{2\kappa}}{\pi} \Big( \frac{T(0)}{\sqrt y} + \int_0^y \frac{T'(h)}{\sqrt{y - h}} \, dh \Big) . $$ {#eq:lopc-abel-curve}
For $T(h) = T_0 + bh$, for example, $S'(y) = \frac{\sqrt{2\kappa}}{\pi} \big( T_0 y^{-1/2} + 2b \, y^{1/2} \big)$.

What is the curve of equal time of descent? Now $T(h) = T_0$ for all $h$, and $S'(y) = \sqrt{2a/y}$ with $a = \frac{\kappa T_0^2}{\pi^2}$. Hence $S(y)^2 = 8ay$. A horizontal coordinate $x$ exists as long as $S'(y) \ge 1$, that is, for $y \le 2a$. The curve is
$$ x = a (\varphi + \sin\varphi) , \qquad y = a (1 - \cos\varphi) \qquad (0 \le \varphi \le \pi) , $$
half an arch of a cycloid. To check this, note that $dx^2 + dy^2 = 2a^2 (1 + \cos\varphi) \, d\varphi^2 = 4a^2 \cos^2\frac\varphi2 \, d\varphi^2$. So $S = 4a \sin\frac\varphi2$, and $S^2 = 16a^2 \sin^2\frac\varphi2 = 8ay$.

@fig:lopc-abel at the start of the chapter shows four beads on this curve. Along the curve the acceleration is $-\kappa \frac{dy}{dS} = -\frac{\kappa}{4a} S$. So $S(t) = S_0 \cos\omega t$ with $\omega = \sqrt{\kappa/(4a)}$, and each bead arrives after the time $\frac{\pi}{2\omega} = \pi \sqrt{a/\kappa} = T_0$.
:::

With measured data the integral over $g'$ is not a good way, because $g'$ is not known. The program solves the equation itself. It takes $f$ constant on each of $n$ intervals of the length $h = \frac Tn$ and asks for equality at the points $t_i = ih$. The integral of the kernel over one interval is known, and so
$$ \frac{h^\alpha}{\Gamma(\alpha + 1)} \sum_{j=1}^{i} \big( (i - j + 1)^\alpha - (i - j)^\alpha \big) f_j = g(t_i) \qquad (i = 1, \dots, n) . $$ {#eq:lopc-abel-steps}
The term with $j = i$ has the factor 1, so we find $f_1, f_2, \dots$ in turn.

```go file=examples/N23/laplace/abel.go region=abel
w := math.Gamma(alpha+1) / math.Pow(h, alpha)
for i := range f {
    s := w * g(float64(i+1)*h)
    for j := 0; j < i; j++ {
        k := float64(i - j)
        s -= (math.Pow(k+1, alpha) - math.Pow(k, alpha)) * f[j]
    }
    f[i] = s
}
```

For $\alpha = \frac12$ and the constant $g = 1$ the solution is $\frac{1}{\sqrt{\pi t}}$. With $n = 100$ intervals on $[0, 1]$ the last value is $0.567028$, and the solution at the middle of the last interval is $0.565605$. The difference is $0.0014$, and with $n = 200$ it is $0.0007$.

Volume N24 studies such equations further, with other kernels and with data that are not absolutely continuous. It also proves that a slide with a continuous slope and equal times of descent is an arc of a cycloid.

## The theorem of Titchmarsh

::: remark rem:lopc-titchmarsh (A product without divisors of zero)
We state the **Titchmarsh convolution theorem** without a proof, and nothing in this chapter depends on it [@titchmarsh1926]. Let $T > 0$ and $f, g \in L^1[0, T]$, with
$$ \int_0^t f(t - u) \, g(u) \, du = 0 \qquad \text{for almost every } t \in [0, T] . $$
Then there are $\lambda, \mu \in [0, T]$ with $\lambda + \mu \ge T$, such that $f = 0$ almost everywhere on $[0, \lambda]$ and $g = 0$ almost everywhere on $[0, \mu]$.
:::

So if $f$ and $g$ are locally integrable on $[0, \infty)$ and $f * g = 0$, then one of them is 0 almost everywhere. If both have a transform that converges absolutely somewhere, this is easy: $F G = 0$ in a half-plane, so $F = 0$ or $G = 0$ there. The theorem needs no condition on the growth. It says that the continuous functions on $[0, \infty)$, with the convolution as the product, form a ring without divisors of zero. Such a ring has a field of fractions. In this field one can divide by the operator of integration, and the symbol $p$ has a meaning without any transform.

::: check chk:lopc-operational
1. Find $I^{1/2} I^{1/2} f$ for $f = 1$ without a calculation of $I^{1/2} f$.
2. Solve $I^{1/2} f(t) = t$ on $[0, 1]$.
3. Which function has the transform $\frac{s + 3}{s^2 + 3s + 2}$?
:::
