---
title: Adiabatic invariants
---

Hang a lamp on a rope and pull the rope in slowly while the lamp swings. The energy changes, since you do work. The amplitude and the frequency change too. But one quantity stays almost constant, and it is the action.

## A parameter that changes slowly

Let $H(q, p, \tau)$ be a Hamiltonian function with one degree of freedom that depends on a parameter $\tau$. We let the parameter move slowly, with $\tau = \varepsilon t$. Up to the time $1/\varepsilon$ the parameter goes from $0$ to $1$, so it makes a change of finite size. The energy does the same in general.

::: definition def:kam-adiabatic-invariant (Adiabatic invariant)
A function $A(q, p, \tau)$ is an **adiabatic invariant** of $H(q, p, \varepsilon t)$ if for each $\kappa > 0$ there is an $\varepsilon_0 > 0$ such that for $0 < \varepsilon < \varepsilon_0$ the solutions considered satisfy
$$ \bigl\lvert A\bigl( q(t), p(t), \varepsilon t \bigr) - A\bigl( q(0), p(0), 0 \bigr) \bigr\rvert < \kappa \qquad \text{for } 0 \le t \le \frac1\varepsilon . $$ {#eq:kam-adiabatic-def}
:::

::: lean def:kam-adiabatic-invariant
:::

::: proposition prop:kam-adiabatic (The action is an adiabatic invariant)
Suppose that for each fixed $\tau$ in an open interval that contains $[0, 1]$ the system $H(q, p, \tau)$ has action-angle variables $(\varphi, I)$ on a region with $a < I < b$. Here $I$ is the area inside the closed orbit divided by $2\pi$. Let the variables depend smoothly on $\tau$, and let the frequency be $\nu(I, \tau) > 0$. Let $a < a' < b' < b$. Then there are $C$ and $\varepsilon_0 > 0$ such that for $0 < \varepsilon < \varepsilon_0$ each solution with $a' \le I(0) \le b'$ satisfies
$$ \lvert I(t) - I(0)\rvert \le C\varepsilon \qquad \text{for } 0 \le t \le \frac1\varepsilon . $$ {#eq:kam-adiabatic-bound}
:::

::: lean prop:kam-adiabatic
:::

You prove this in @exr:kam-adiabatic. Two facts carry the proof. First, along a solution $I' = \varepsilon g(\varphi, I, \tau)$, since $I$ is constant for a frozen $\tau$. Second, the mean of $g$ over $\varphi$ is $0$. The reason is an area. The map $(\varphi, I) \mapsto (q, p)$ preserves areas for each $\tau$. So the curve $I = \text{const}$ encloses the same area $2\pi I$ for each $\tau$, and its points move outward as much as inward. The averaging principle then gives $J' = 0$, and with one angle and $\nu > 0$ it is correct up to an error of the size $\varepsilon$.

The hypothesis $\nu > 0$ is needed. Near a separatrix the frequency goes to $0$, and there the change of the action is not $O(\varepsilon)$.

## The pendulum on a rope

::: example ex:kam-pendulum-rope (A pendulum with a slowly growing length)
Let the pendulum have mass $1$ and the length $\ell(\tau)$ with $\tau = \varepsilon t$. The Hamiltonian function is
$$ H(q, p, \tau) = \frac{p^2}{2\ell(\tau)^2} - g\ell(\tau)\cos q , $$ {#eq:kam-rope}
up to a term that depends on the time only. For small swings about $q = 0$ with the energy $E$ above the lowest point, the system is an oscillator with $\nu = \sqrt{g/\ell}$. Its action is $I \approx E/\nu$. So a constant action means
$$ E \propto \ell^{-1/2} , \qquad \text{amplitude} \propto \ell^{-3/4} . $$ {#eq:kam-rope-laws}
The second law follows from $E \approx \frac12g\ell\,q_{\max}^2$. If the length doubles slowly, the energy above the lowest point falls by the factor $0.71$, and the angle of the swing by the factor $0.59$.
:::

For a large swing the action has no elementary formula, but @prop:larn-pendulum writes it with elliptic integrals. The package `examples/C8/kam` computes the action from the arithmetic-geometric mean and follows the pendulum with the method of @alg:foe-rk4. We take $g = 1$, $\ell = 1 + \varepsilon t$ and a start at rest with $q(0) = 1$.

| $\varepsilon$ | 0.01 | 0.005 | 0.0025 |
| --- | --- | --- | --- |
| largest relative change of $I$ | 0.0083 | 0.0041 | 0.0021 |

For $\varepsilon = 0.01$ the energy above the lowest point falls from $0.4597$ to $0.3329$, and this is a loss of $28$ percent. The action changes by less than $1$ percent, and the change is proportional to $\varepsilon$.

In @fig:kam-adiabatic the orbit changes its shape and keeps its area.

::: figure fig:kam-adiabatic {fig=c8-kam-adiabatic width=0.95}
The pendulum with $\ell = 1 + \varepsilon t$ and $\varepsilon = 0.01$. (a) The orbit in the plane of $q$ and $p$ during the first swing (dashed) and the last one (accent). The curve becomes narrow and high, and its area stays the same. (b) The energy above the lowest point (light) and the action (accent), each divided by its first value, against $\varepsilon t$.
:::

Look at the two curves of @fig:kam-adiabatic(a) as a picture of the proof. A family of points on the first curve moves to a family near the last one. The flow preserves areas by @thm:hmec-liouville, and the slow change treats all points of the curve almost alike.

::: check chk:kam-adiabatic
1. A ball of mass $1$ bounces between two walls at the distance $L$ with the speed $v$. Find its action. What happens to its energy if $L$ slowly becomes half as large?
2. A child on a swing doubles the amplitude in a few swings by moving its body. Why does this not contradict @prop:kam-adiabatic?
:::
