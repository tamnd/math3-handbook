---
title: The inversion
---

Let $0 < \alpha < 1$ and $T > 0$. *Abel's equation* is
$$ \int_0^t \frac{u(s)}{(t - s)^\alpha} \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-abel}
The bead has $\alpha = \frac12$, the unknown function $S'$, and the right side $\sqrt{2g} \, T(h)$. The kernel has a weak singularity (@def:volt-weak), and @sec:volt-weak treated such kernels in equations of the second kind. For the first kind the resolvent series does not help. The kernel has no value on the diagonal either, so @thm:volt-first-kind does not apply.

## Integrals of any order

For $\beta > 0$ let
$$ (J^\beta u)(t) = \frac{1}{\Gamma(\beta)} \int_0^t (t - s)^{\beta - 1} u(s) \, ds . $$ {#eq:abeq-order}
We call $J^\beta u$ the integral of order $\beta$ of $u$. The name comes from the whole numbers: $J^1 u$ is the integral of $u$ from 0 to $t$, and $J^n u$ is the result of $n$ such integrations (@prop:bop-volterra-powers). By @lem:volt-weak-composition, $J^\beta$ is a bounded operator on $L^1(0, T)$, and it maps $C[0, T]$ into itself. The same lemma and @eq:volt-beta-integral give the kernel of a product of two of them, and it is
$$ J^\beta J^\gamma = J^{\beta + \gamma} , \qquad \beta, \gamma > 0 . $$ {#eq:abeq-semigroup}

@fig:abeq-orders shows $J^\beta$ of the constant 1. By the same integral formula, for every $\gamma > -1$,
$$ J^\beta t^\gamma = \frac{\Gamma(\gamma + 1)}{\Gamma(\gamma + \beta + 1)} \, t^{\gamma + \beta} . $$ {#eq:abeq-power}

::: figure fig:abeq-orders {fig=n24-abeq-orders width=0.72}
The integrals $J^\beta 1 = \frac{t^\beta}{\Gamma(\beta + 1)}$ for $\beta = \frac14, \frac12, \frac34, 1$. For $\beta < 1$ the graph has a vertical tangent at 0.
:::

Abel's equation is $\Gamma(1 - \alpha) \, J^{1 - \alpha} u = f$. So an integral of order $1 - \alpha$ is given. We integrate again, with the order $\alpha$. Then the two orders add up to 1, and an ordinary derivative gives $u$.

::: theorem thm:abeq-inversion (Abel's inversion) {lean="none: Mathlib has no Abel equation"}
Let $0 < \alpha < 1$, let $f \in L^1(0, T)$, and let $g(x) = \int_0^x f(t) \, (x - t)^{\alpha - 1} \, dt$.

1. If $u \in L^1(0, T)$ satisfies @eq:abeq-abel for almost every $t$, then $g(x) = \frac{\pi}{\sin \pi\alpha} \int_0^x u(s) \, ds$ for almost every $x$. So @eq:abeq-abel has at most one solution in $L^1(0, T)$, and it is
$$ u(x) = \frac{\sin \pi\alpha}{\pi} \, \frac{d}{dx} \int_0^x \frac{f(t)}{(x - t)^{1 - \alpha}} \, dt . $$ {#eq:abeq-inversion}
2. A solution $u \in L^1(0, T)$ exists if and only if $g$ is equal almost everywhere to an absolutely continuous function $G$ on $[0, T]$ with $G(0) = 0$. Then $u = \frac{\sin \pi\alpha}{\pi} \, G'$.
:::

In @eq:abeq-inversion the integral stands for the function $G$ of part 2, and the derivative exists almost everywhere.

::: proof
*Part 1.* Put $\beta = 1 - \alpha$ in @eq:volt-beta-integral. For $s < x$ this gives, with Euler's reflection formula (@thm:gz-reflection),
$$ \int_s^x \frac{dt}{(x - t)^{1 - \alpha} (t - s)^\alpha} = B(\alpha, 1 - \alpha) = \Gamma(\alpha) \Gamma(1 - \alpha) = \frac{\pi}{\sin \pi\alpha} . $$ {#eq:abeq-reflection}
The number on the right depends on neither $s$ nor $x$. Put $f = \Gamma(1 - \alpha) \, J^{1 - \alpha} u$ into $g = \Gamma(\alpha) \, J^\alpha f$. By @eq:abeq-semigroup
$$ g = \Gamma(\alpha) \Gamma(1 - \alpha) \, J^\alpha J^{1 - \alpha} u = \frac{\pi}{\sin \pi\alpha} \, J^1 u $$
almost everywhere. The change of the order of the integrals, with absolute values, is a part of @lem:volt-weak-composition. The function $J^1 u$ is absolutely continuous, it is 0 at 0, and its derivative is $u$ almost everywhere (@thm:ldiff-ftc, for the real and the imaginary part). This is @eq:abeq-inversion, and it determines $u$.

*Part 2.* If a solution exists, then part 1 gives $G = \frac{\pi}{\sin \pi\alpha} J^1 u$. Conversely, let $G$ be absolutely continuous with $G(0) = 0$ and $G = g$ almost everywhere. Then $u = \frac{\sin \pi\alpha}{\pi} G'$ is in $L^1(0, T)$. We must show that this $u$ is a solution. Let $f_1 = \Gamma(1 - \alpha) \, J^{1 - \alpha} u$ be the left side of @eq:abeq-abel for this $u$. Part 1 for $f_1$ in the place of $f$ gives
$$ \Gamma(\alpha) \, J^\alpha f_1 = \frac{\pi}{\sin \pi\alpha} \, J^1 u = J^1 G' = G = \Gamma(\alpha) \, J^\alpha f $$
almost everywhere. So $J^\alpha (f_1 - f) = 0$. Apply $J^{1 - \alpha}$ to get $J^1 (f_1 - f) = 0$. The derivative of the zero function is 0, so $f_1 = f$ almost everywhere.
:::

The formula has the derivative outside the integral. For smooth data we can take it inside. A value $f(0) \ne 0$ then leaves a term of its own.

::: corollary cor:abeq-smooth-data (Smooth data) {lean="none: Mathlib has no Abel equation"}
Let $f$ be absolutely continuous on $[0, T]$. Then @eq:abeq-abel has exactly one solution in $L^1(0, T)$, and for almost every $t$ it is
$$ u(t) = \frac{\sin \pi\alpha}{\pi} \bigg( \frac{f(0)}{t^{1 - \alpha}} + \int_0^t \frac{f'(s)}{(t - s)^{1 - \alpha}} \, ds \bigg) . $$ {#eq:abeq-smooth-data}
If $f \in C^1[0, T]$ and $f(0) = 0$, then the solution is continuous on $[0, T]$, and $u(0) = 0$.
:::

::: proof
We have $f = f(0) + J^1 f'$. By @eq:abeq-power, $J^\alpha 1 = \frac{t^\alpha}{\Gamma(\alpha + 1)}$, and this is $J^1 \frac{t^{\alpha - 1}}{\Gamma(\alpha)}$. So
$$ g = \Gamma(\alpha) \, J^\alpha f = J^1 \big( f(0) \, t^{\alpha - 1} + \Gamma(\alpha) \, J^\alpha f' \big) . $$
The function in the bracket is in $L^1(0, T)$. So $g$ is absolutely continuous with $g(0) = 0$, and part 2 of @thm:abeq-inversion gives @eq:abeq-smooth-data. If $f'$ is continuous and $f(0) = 0$, then $u$ is a multiple of $J^\alpha f'$, which is continuous and at most $\frac{t^\alpha}{\Gamma(\alpha + 1)} \max |f'|$.
:::

::: example ex:abeq-powers (Powers of $t$)
Let $f(t) = t^\gamma$ with $\gamma > -1$. We look for $u = c \, t^{\gamma + \alpha - 1}$. This is in $L^1$ if $\gamma + \alpha > 0$, and then @eq:abeq-power gives
$$ u(t) = \frac{\Gamma(\gamma + 1)}{\Gamma(1 - \alpha) \, \Gamma(\gamma + \alpha)} \, t^{\gamma + \alpha - 1} . $$ {#eq:abeq-power-solution}
For $\alpha = \frac12$ and $\gamma = \frac12$ this is the constant $\frac{\Gamma(3/2)}{\Gamma(1/2) \Gamma(1)} = \frac12$. Check: $\int_0^t \frac{ds}{2\sqrt{t - s}} = \sqrt t$. For $\gamma = \frac32$ it is $\frac34 t$.

For $-1 < \gamma \le -\alpha$ there is no solution in $L^1$. Here $g$ is a multiple of $x^{\gamma + \alpha}$. This is a constant other than 0 for $\gamma = -\alpha$, and it is not bounded near 0 for $\gamma < -\alpha$. So $g$ is not equal to an absolutely continuous function with the value 0 at 0. In the case $\gamma = -\alpha$ the right side is the kernel $t^{-\alpha}$ itself. The "solution" would be the mass 1 at the point 0, which is not a function.
:::

A solution in $L^1$ need not be bounded. If $|u| \le M$, then $|f(t)| \le \frac{M}{1 - \alpha} \, t^{1 - \alpha}$, so $f$ goes to 0 at 0. For a continuous $f$ with $f(0) \ne 0$ the solution is therefore never bounded. The bead shows why this is right: a wire on which a short way takes a long time must be almost horizontal near the ground, so $S'(y)$ cannot stay bounded as $y \to 0$.

## The program

A program that computes $g$ and then differentiates it would work. It is simpler to replace $u$ by a step function and to use the equation at the ends of the steps.

::: algorithm alg:abeq-invert (Abel's equation with step functions)
Input: the numbers `f[i-1]`, equal to $f(ih)$ for $i = 1, \dots, n$, the exponent `a`, equal to $\alpha$, the step $h$, and a function `k`. For @eq:abeq-abel take $k = 1$. Another function $k$ gives the equation of @sec:abeq-general. Output: the numbers `u[j]`, approximations of $u$ in the middle of the step from $jh$ to $(j + 1)h$. The function `weight` returns the exact integral $\int (t - s)^{-\alpha} \, ds$ over one step. Each equation contains one new unknown, so the program finds the values from left to right. It is the function `Invert` of `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=invert
u := make([]float64, len(f))
for i := range u {
    t := float64(i+1) * h
    rest := f[i]
    for j := 0; j <= i; j++ {
        lo, hi := float64(j)*h, float64(j+1)*h
        w := k(t, (lo+hi)/2) * weight(t, lo, hi, a)
        if j < i {
            rest -= w * u[j]
        } else {
            u[i] = rest / w
        }
    }
}
return u
```
:::

For $f(t) = \sqrt t$ and $\alpha = \frac12$ the solution is the constant $\frac12$. A step function can be equal to it, and the program is exact up to rounding. For $f(t) = t$ the solution is $\frac2\pi \sqrt t$. The largest error in the middle points of the steps between $\frac12$ and 1 is this.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| largest error | $2.24 \cdot 10^{-5}$ | $5.62 \cdot 10^{-6}$ | $1.41 \cdot 10^{-6}$ | $3.52 \cdot 10^{-7}$ |

Half the step gives a quarter of the error. Near 0 the error is larger, because the solution $\frac2\pi \sqrt t$ has a vertical tangent there. In the first step of the length $h$ it is about $0.05 \sqrt h$. This is $0.0070$ for 50 steps and $0.0025$ for 400 steps.

::: check chk:abeq-inversion
1. Solve $\int_0^t \frac{u(s)}{\sqrt[3]{t - s}} \, ds = t$.
2. Let $f(t) = 0$ for $t < \frac12$ and $f(t) = 1$ for $t \ge \frac12$. Does @eq:abeq-abel have a solution in $L^1(0, 1)$, though $f$ has a jump? Find it.
3. The proof of part 2 of @thm:abeq-inversion uses that $J^\alpha w = 0$ gives $w = 0$ for $w \in L^1(0, T)$. Show the same for $J^\beta$ with each $\beta > 0$.
:::
