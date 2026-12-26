---
title: Equations with a memory
---

Fix $T > 0$, and let $\Delta = \{(t, s) : 0 \le s \le t \le T\}$.

::: definition def:volt-equation (Volterra equations) {lean="none: Mathlib has no name for these equations"}
Let $k$ be a function on $\Delta$. The operator $K$ with the **Volterra kernel** $k$ is
$$ (Ku)(t) = \int_0^t k(t, s) \, u(s) \, ds , \qquad 0 \le t \le T . $$ {#eq:volt-operator}
Let $g$ and $f$ be functions on $[0, T]$. The equation $u = g + Ku$ for an unknown function $u$ is a **Volterra equation of the second kind**. The equation $Ku = f$ is a **Volterra equation of the first kind**.
:::

If we put $k(t, s) = 0$ for $s > t$, then $K$ is an integral operator as in N7. The zeros above the diagonal are what makes these equations special. Think of $t$ as time. The value $u(t)$ depends on the past and not on the future, as @fig:volt-triangle shows. A matrix with zeros on and above the diagonal behaves in a similar way: some power of it is 0.

::: figure fig:volt-triangle {fig=n24-volt-triangle width=0.5}
The triangle $\Delta$. The integral for $u(t_0)$ runs over the thick segment. It contains values $u(t)$ with $t \le t_0$, and each of them has its own segment. So $u(t_0)$ depends on $k$ in the dark triangle only.
:::

Here are three sources of such equations.

*A population.* Let $B(t)$ be the rate of births at the time $t$. Let $m(x)$ be the rate at which a person of the age $x$ has children, times the probability to reach this age. The parents who were born after the time 0 give the integral, and those who were there at the start give a known function $g$. So $B(t) = g(t) + \int_0^t m(t - s) B(s) \, ds$. The opening example is the case where each bulb has exactly one child, at the moment of its failure.

*A material that remembers.* Pull a plastic bar with the strain $\varepsilon(t)$. The stress is $\sigma(t) = E \varepsilon(t) - \int_0^t \rho(t - s) \varepsilon(s) \, ds$, since the material slowly forgets old strains. If the strain is known, this is an integral. If the stress is known, it is an equation of the second kind for $\varepsilon$, with the kernel $\rho(t - s)/E$.

*A differential equation with initial values.* Two integrations turn it into a Volterra equation.

::: proposition prop:volt-from-ode (From an initial value problem) {lean="none: Mathlib has the integral form only for equations of the first order"}
Let $p, q, f \in C[0, T]$ and $u_0, u_1 \in \mathbb{C}$. Consider the problem
$$ u'' + p u' + q u = f \ \text{ on } [0, T] , \qquad u(0) = u_0 , \quad u'(0) = u_1 . $$ {#eq:volt-ivp}

1. If $u \in C^2[0, T]$ solves @eq:volt-ivp, then $v = u''$ solves the equation $v = g + Kv$ with
$$ k(t, s) = -p(t) - q(t) (t - s) , \qquad g(t) = f(t) - u_1 p(t) - (u_0 + u_1 t) q(t) . $$ {#eq:volt-ode-kernel}
Conversely, if $v \in C[0, T]$ solves this equation, then
$$ u(t) = u_0 + u_1 t + \int_0^t (t - s) v(s) \, ds $$ {#eq:volt-two-integrals}
is in $C^2[0, T]$ and solves @eq:volt-ivp, and $u'' = v$.
2. Let $p = 0$. Then $u \in C^2[0, T]$ solves @eq:volt-ivp if and only if $u \in C[0, T]$ and
$$ u(t) = u_0 + u_1 t + \int_0^t (t - s) f(s) \, ds - \int_0^t (t - s) q(s) u(s) \, ds . $$ {#eq:volt-ode-direct}
:::

::: proof
First we show a formula. Let $v \in C[0, T]$, and let $w(t) = \int_0^t (t - s) v(s) \, ds = t \int_0^t v - \int_0^t s v(s) \, ds$. The product rule gives $w'(t) = \int_0^t v(s) \, ds$ and $w'' = v$. Also $w(0) = w'(0) = 0$. So the function $u$ in @eq:volt-two-integrals has $u'' = v$, $u(0) = u_0$ and $u'(0) = u_1$. A function in $C^2[0, T]$ is determined by $u''$, $u(0)$ and $u'(0)$. So @eq:volt-two-integrals holds for each $u \in C^2[0, T]$ with these initial values and $v = u''$.

*Part 1.* Let $u$ and $v$ be connected by @eq:volt-two-integrals. Then $u'(t) = u_1 + \int_0^t v(s) \, ds$, and
$$ f - p u' - q u = f - u_1 p - (u_0 + u_1 t) q - \int_0^t \big( p(t) + q(t)(t - s) \big) v(s) \, ds = g + Kv . $$
The differential equation says that $v$ is equal to the left side. So it holds if and only if $v = g + Kv$.

*Part 2.* If $u \in C^2[0, T]$ solves the problem, put $v = f - qu$ in @eq:volt-two-integrals. This is @eq:volt-ode-direct. Conversely, let $u \in C[0, T]$ satisfy @eq:volt-ode-direct. Then @eq:volt-two-integrals holds with the continuous function $v = f - qu$. So $u \in C^2[0, T]$, the initial values are right, and $u'' = f - qu$.
:::

The initial values are now a part of the equation, inside $g$. This is a gain, since we can solve the integral equation without a separate rule for the constants.

::: example ex:volt-airy (An equation of Airy's type)
Let $u'' = t u$ with $u(0) = 1$ and $u'(0) = 0$. Here $q(t) = -t$ and $f = 0$, so @eq:volt-ode-direct is
$$ u(t) = 1 + \int_0^t (t - s) \, s \, u(s) \, ds . $$ {#eq:volt-airy}
Start with the function 1 and put it into the right side again and again. Since $\int_0^t (t - s) s^{m + 1} \, ds = \frac{t^{m+3}}{(m + 2)(m + 3)}$, the first steps give
$$ 1 + \frac{t^3}{2 \cdot 3} + \frac{t^6}{(2 \cdot 3)(5 \cdot 6)} + \frac{t^9}{(2 \cdot 3)(5 \cdot 6)(8 \cdot 9)} + \cdots . $$
Each term is small against the one before it. At $t = 1$ four terms give $1.1722994$, and the exact value is $1.1722999701 \ldots$. @sec:volt-resolvent proves that the method always converges.
:::

## The first kind is different

For $k = 1$ the equation $Ku = f$ says $\int_0^t u(s) \, ds = f(t)$. So $u = f'$, and there is no solution unless $f(0) = 0$ and $f$ is absolutely continuous. For $k = 1$ the equation of the second kind is $u = g + \int_0^t u(s) \, ds$, and it has a solution for each continuous $g$.

The two kinds also react to errors in different ways. Let $f_n(t) = \frac{1}{\sqrt n} \sin nt$. These data tend to 0 uniformly, and the solutions $f_n'(t) = \sqrt n \cos nt$ of $\int_0^t u = f_n$ grow without a bound. So a small error in $f$ can become a large error in $u$. For the second kind, @sec:volt-comparison bounds the error of $u$ by a constant times the error of $g$. @sec:volt-first-kind comes back to the first kind.

::: check chk:volt-memory
1. Write $u' = pu + f$, $u(0) = u_0$, as a Volterra equation of the second kind.
2. In @prop:volt-from-ode find $k$ and $g$ for $u'' + u' = 1$ with $u(0) = u'(0) = 0$. Then check that $v = e^{-t}$ solves $v = g + Kv$.
3. Let $k$ be continuous on $\Delta$ and $u$ continuous. What is $(Ku)(0)$? What does this say about the data $f$ of an equation of the first kind?
:::
