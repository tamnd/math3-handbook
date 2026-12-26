---
title: Equations of the first kind
---

Now the unknown function stands only under the integral:
$$ \int_0^t k(t, s) \, u(s) \, ds = f(t) , \qquad 0 \le t \le T . $$ {#eq:volt-first-kind}
This is a [[volterra-first-kind|Volterra equation of the first kind]]. For $k = 1$ we differentiate and find $u = f'$. The same idea works for other kernels, if $k$ is not 0 on the diagonal.

Let $\partial_1 k$ be the derivative of $k(t, s)$ in $t$. We say that it is continuous on $\Delta$ if it exists for $0 \le s \le t \le T$, with a derivative from the right at $t = s$, and is a continuous function there.

::: theorem thm:volt-first-kind (Equations of the first kind) {lean="none: Mathlib has no Volterra equations"}
Let $k$ and $\partial_1 k$ be continuous on $\Delta$, and let $k(t, t) \ne 0$ for all $t \in [0, T]$.

1. Let $f \in C^1[0, T]$ with $f(0) = 0$. Then @eq:volt-first-kind has exactly one solution $u \in C[0, T]$. It is the solution of the equation of the second kind
$$ u(t) + \int_0^t \frac{\partial_1 k(t, s)}{k(t, t)} \, u(s) \, ds = \frac{f'(t)}{k(t, t)} . $$ {#eq:volt-first-to-second}
2. Let $f$ be absolutely continuous on $[0, T]$ with $f(0) = 0$. Then @eq:volt-first-kind has exactly one solution $u \in L^1(0, T)$. It is the solution of @eq:volt-first-to-second in $L^1(0, T)$.
3. For each $u \in L^1(0, T)$ the function $Ku$ is absolutely continuous, and $(Ku)(0) = 0$. So the conditions on $f$ in part 2 are necessary.
:::

::: proof
First we differentiate $Ku$ for $u \in L^1(0, T)$. For $s \le t$ we have $k(t, s) = k(s, s) + \int_s^t \partial_1 k(x, s) \, dx$. Put this into $Ku$ and change the order of the integrals by Fubini's theorem:
$$ (Ku)(t) = \int_0^t k(s, s) u(s) \, ds + \int_0^t \int_0^x \partial_1 k(x, s) \, u(s) \, ds \, dx = \int_0^t \Big( k(x, x) u(x) + (K_1 u)(x) \Big) \, dx , $$ {#eq:volt-differentiate}
where $K_1$ has the kernel $\partial_1 k$. The function in the bracket is in $L^1(0, T)$. So $Ku$ is absolutely continuous, it is 0 at 0, and $(Ku)'(t) = k(t, t) u(t) + (K_1 u)(t)$ for almost every $t$. This proves part 3.

Let $f$ be absolutely continuous with $f(0) = 0$. Two absolutely continuous functions that are equal at 0 are equal if and only if their derivatives are equal almost everywhere (@thm:ldiff-ftc). So for $u \in L^1(0, T)$, the equation $Ku = f$ holds if and only if $k(t, t) u + K_1 u = f'$ almost everywhere. The function $k(t, t)$ is continuous and not 0, so we may divide by it, and we get @eq:volt-first-to-second. Its kernel $-\partial_1 k(t, s) / k(t, t)$ is continuous on $\Delta$, and its right side is in $L^1(0, T)$. By @thm:volt-resolvent it has exactly one solution in $L^1(0, T)$. This is part 2. For $f \in C^1[0, T]$ the right side is continuous, and so is the solution. This is part 1.
:::

::: example ex:volt-cosine (The kernel cos(t - s))
Solve $\int_0^t \cos(t - s) u(s) \, ds = f(t)$ with $f \in C^1[0, T]$ and $f(0) = 0$. Here $k(t, t) = 1$ and $\partial_1 k = -\sin(t - s)$, so @eq:volt-first-to-second is
$$ u(t) = f'(t) + \int_0^t \sin(t - s) \, u(s) \, ds . $$
The resolvent kernel of $\sin(t - s)$ is $r = t - s$. To check this, compute $\int_0^y \sin(y - x) \, x \, dx = y - \sin y$, which is $r = k + k \circ r$. So
$$ u(t) = f'(t) + \int_0^t (t - s) f'(s) \, ds = f'(t) + \int_0^t f(s) \, ds . $$
For $f(t) = \sin t$ this is $\cos t + 1 - \cos t = 1$, and $\int_0^t \cos(t - s) \, ds = \sin t$ is right.
:::

## When the diagonal vanishes

The condition $k(t, t) \ne 0$ is not a detail. Without it both parts of the theorem fail.

*More conditions on $f$.* Let $k(t, s) = t - s$. By the proof of @prop:volt-from-ode, $(Ku)'' = u$ and $(Ku)(0) = (Ku)'(0) = 0$ for $u \in C[0, T]$. So $Ku = f$ has a solution in $C[0, T]$ if and only if $f \in C^2[0, T]$ and $f(0) = f'(0) = 0$. The solution is $u = f''$. There are two conditions at 0 in place of one, and errors become worse: the second derivative of an error $\varepsilon \sin nt$ has the size $\varepsilon n^2$. @fig:volt-first-kind compares the two kernels for one $f$.

::: figure fig:volt-first-kind {fig=n24-volt-first-kind width=1}
(a) The data $f(t) = \frac{t^2}{2} + 0.01 \sin^2 10t$. The ripple has the height 0.01. (b) The solution of $Ku = f$ for $k = 1$. The ripple has the height 0.1. (c) The solution for $k(t, s) = t - s$, on another scale. The ripple has the height 2, and it hides the function 1 that belongs to $\frac{t^2}{2}$.
:::

*No uniqueness.* It is enough that $k(t, t)$ is 0 at the one point $t = 0$. Let $k(t, s) = t - 2s$. Then $\int_0^t (t - 2s) \, ds = t^2 - t^2 = 0$ for all $t$. So $u = 1$ is a solution for $f = 0$, and a solution of @eq:volt-first-kind is never unique for this kernel.

*A singular kernel.* If $k(t, s) = (t - s)^{-\alpha}$ with $0 < \alpha < 1$, there is no value on the diagonal at all, and we cannot differentiate under the integral. Abel solved this equation with another idea. Chapter 4 starts with it.

::: check chk:volt-first-kind
1. Solve $\int_0^t e^{t - s} u(s) \, ds = t$.
2. For which $f$ does $\int_0^t (1 + t - s) u(s) \, ds = f(t)$ have a solution $u \in L^1(0, T)$? Write the equation of the second kind.
3. For $k(t, s) = t - 2s$ write the equation $k(t, t) u + K_1 u = f'$ and divide by $k(t, t)$. Which hypothesis of @thm:volt-resolvent fails?
:::
