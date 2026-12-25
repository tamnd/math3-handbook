---
title: The action as a function of the end point
---

The Hamilton-Jacobi equation has one solution with a direct meaning. It is the action of Chapter 3, computed along true motions and regarded as a function of the end [@landau1976, Chapter VII], [@arnold1989, §46].

## Hamilton's principal function

Let $L(q, v, t)$ be a hyperregular Lagrangian (@def:hmec-hyperregular) on an open set of positions in $\mathbb{R}^n$, and let $H$ be its Hamiltonian function. Fix a start $(q_0, t_0)$. The motion from $q_0$ is determined by its first momentum $p_0$. Its position at the time $t$ is a smooth function of $p_0$ and $t$.

::: definition def:hjac-principal-function (Hamilton's principal function)
Let $V$ be an open set of points $(q, t)$ with $t > t_0$. For each $(q, t) \in V$ let $\gamma_{q, t}$ be a motion on $[t_0, t]$ from $q_0$ to $q$ whose first momentum is a smooth function of $(q, t)$. **Hamilton's principal function** of this family is
$$ \mathcal{S}(q, t) = \int_{t_0}^tL\bigl( \gamma_{q, t}(s), \gamma_{q, t}'(s), s \bigr)\,ds . $$ {#eq:hjac-principal}
:::

::: lean def:hjac-principal-function
:::

In Chapter 3 the letter $S$ means the action of any curve (@def:varp-action). Here only motions are admitted, and $\mathcal{S}$ is a function on $V$, not on a space of curves.

When does such a family exist? If the derivative of the end $q$ with respect to $p_0$ is invertible at one motion, then @thm:inverse-function gives a family near it. For short times this is the case. Indeed $q = q_0 + (t - t_0)\,\partial H/\partial p(q_0, p_0, t_0) + O((t - t_0)^2)$, and the same holds for the derivatives in $p_0$, uniformly on compact sets of $p_0$. The matrix $\partial^2H/\partial p^2$ is invertible, since $L$ is hyperregular. So the derivative of $q$ is invertible for small $t - t_0 > 0$. At $t = t_0$ itself all motions are at $q_0$, and $\mathcal{S}$ has a singularity there.

::: theorem thm:hjac-principal-function (The principal function solves the equation)
On $V$ the function $\mathcal{S}$ is smooth, and
$$ d\mathcal{S} = p\,dq - H\,dt , $$ {#eq:hjac-dprincipal}
where $p$ is the last momentum of $\gamma_{q, t}$, and $H$ is taken at $(q, p, t)$. So $\mathcal{S}$ solves the Hamilton-Jacobi equation @eq:hjac-time.
:::

::: lean thm:hjac-principal-function
:::

You prove this in @exr:hjac-principal-function. The formula for $\partial\mathcal{S}/\partial q$ comes from the first variation (@thm:varp-first-variation) with a moving end. For a motion the integral in @eq:varp-first-variation-parts is $0$, and only the end term $L_v \cdot h = p \cdot h$ is left.

::: example ex:hjac-principal-free (Two principal functions)
Let $m = 1$ and $t_0 = 0$.

- For the free particle the motion to $(q, t)$ has the constant velocity $(q - q_0)/t$, so $\mathcal{S} = \lvert q - q_0 \rvert^2/(2t)$. Then $\partial\mathcal{S}/\partial q = (q - q_0)/t$ is the momentum, and $-\partial\mathcal{S}/\partial t = \lvert q - q_0 \rvert^2/(2t^2)$ is the energy.
- For the oscillator $H = \frac12(p^2 + \nu^2q^2)$ the motion with $q(0) = q_0$ and $q(t) = q$ exists and is unique for $0 < \nu t < \pi$, and
$$ \mathcal{S}(q, t) = \frac{\nu}{2\sin\nu t}\Bigl( (q^2 + q_0^2)\cos\nu t - 2qq_0 \Bigr) . $$ {#eq:hjac-principal-oscillator}
For $q_0 = 0$ and $q = \nu = 1$ this is the value $\frac12\cot t$ of @ex:varp-oscillator.
:::

## Where the motions cross

At $\nu t = \pi$ formula @eq:hjac-principal-oscillator breaks down. The motions from $q_0$ are $q(t) = q_0\cos\nu t + \frac{p_0}\nu\sin\nu t$, and at $t = \pi/\nu$ all of them are at $-q_0$, for every $p_0$ (@fig:hjac-principal). To this point there are infinitely many motions, and to every other point at this time there is none. So $\mathcal{S}$ is not defined there as a function of $q$. In Chapter 3 the same time appeared as the end of the interval on which the action has a minimum (@prop:varp-short-minimum).

::: figure fig:hjac-principal {fig=c8-hjac-principal width=0.85}
Motions of the oscillator with $\nu = 1$ from $q_0 = \frac12$ at $t = 0$, for first momenta from $-2$ to $2$. Between the $q$-axis and the dashed line each point $(q, t)$ lies on exactly one motion. At $t = \pi$ all motions meet at $q = -\frac12$.
:::

## Characteristics

We can also start with any first values $S(q, t_0) = \sigma(q)$. Let each point $q$ start with the momentum $p = \partial\sigma/\partial q$ and move by Hamilton's equations, and let $S$ grow along the motion at the rate $p \cdot q' - H = L$. As long as the map from the start $q$ to the position at the time $t$ is a diffeomorphism, this gives one value at each point, and the result solves @eq:hjac-time. The motions are the characteristics of the partial differential equation. So Hamilton's equations and the Hamilton-Jacobi equation are two forms of one problem [@evans2010, Section 3.3].

## The characteristic function

Let $L$ and $H$ not depend on $t$, and let $t_0 = 0$. Then we may ask for the motion from $q_0$ to $q$ with a given energy $E$ in place of a given time.

::: definition def:hjac-characteristic-function (Hamilton's characteristic function)
Suppose that $\partial^2\mathcal{S}/\partial t^2 \ne 0$ at a point of $V$. Near it, solve $-\partial\mathcal{S}/\partial t(q, t) = E$ for $t = t(q, E)$. **Hamilton's characteristic function** is
$$ W(q, E) = \mathcal{S}(q, t(q, E)) + E\,t(q, E) . $$ {#eq:hjac-characteristic}
:::

::: lean def:hjac-characteristic-function
:::

The number $E = -\partial\mathcal{S}/\partial t$ is the energy of the motion, by @eq:hjac-dprincipal. So $W$ comes from $-\mathcal{S}$ by the same step that makes $H$ from $L$, now in the pair $(t, E)$. From $dW = d\mathcal{S} + E\,dt + t\,dE$ we get
$$ dW = p\,dq + t\,dE , \qquad \text{so} \qquad H\Bigl( q, \frac{\partial W}{\partial q} \Bigr) = E , \qquad \frac{\partial W}{\partial E} = t . $$ {#eq:hjac-dw}
Along the motion $L + H = p \cdot q'$, and so $W = \int_0^tp \cdot q'\,ds$. This is the reduced action of @def:varp-reduced-action, taken along the motion.

::: example ex:hjac-characteristic-free (The free particle)
For $\mathcal{S} = \lvert q - q_0 \rvert^2/(2t)$ the energy is $E = \lvert q - q_0 \rvert^2/(2t^2)$. So $t = \lvert q - q_0 \rvert/\sqrt{2E}$, and $W = \sqrt{2E}\,\lvert q - q_0 \rvert$. Its derivative in $E$ is $\lvert q - q_0 \rvert/\sqrt{2E} = t$.
:::

::: pitfall pit:hjac-three-s (Three functions)
A generating function $S(q, P)$ may be any function with @eq:hjac-mixed. A complete integral is a generating function that also solves the Hamilton-Jacobi equation. The principal function $\mathcal{S}(q, t)$ is one single solution, and it belongs to one start.
:::

::: check chk:hjac-principal
1. Compute $\mathcal{S}(q, t)$ for a free particle of mass $m$, and check @eq:hjac-time.
2. Check from @eq:hjac-principal-oscillator that $\partial\mathcal{S}/\partial q$ is the last momentum of the motion.
3. For the oscillator with $\nu = 1$, $q_0 = \frac12$, how many motions go from $q_0$ to $q$ in the time $\frac{3\pi}2$?
:::
