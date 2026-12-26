---
title: Time and energy
---

Chapter 2 proved that the energy is constant when $L$ does not depend on $t$. This is a symmetry under shifts of time. But such a shift is not a map of $Q$. We add the time to the configuration space [@arnold1989, §20].

## Time as a coordinate

Let $L$ be a Lagrangian on $Q$ that may depend on $t$. Describe a curve in $Q$ by a parameter $\tau$ that need not be the time: $q = q(\tau)$, $t = t(\tau)$ with $dt/d\tau > 0$. This is a curve in the extended configuration space $Q \times \mathbb{R}$. Write $(w, u)$ for its velocity $(dq/d\tau, dt/d\tau)$. The velocity in $Q$ is $w/u$, and $dt = u\,d\tau$. So the action $\int L\,dt$ is the integral over $\tau$ of
$$ \hat{L}(q, t, w, u) = L\Bigl(q, \frac wu, t\Bigr)u , \qquad u > 0 . $$ {#eq:symn-extended}
This is a Lagrangian on $Q \times \mathbb{R}$, defined on the open part $u > 0$ of the tangent bundle. Lagrange's equations and the proof of @thm:symn-noether use only values of the Lagrangian near the lifted curve, so they hold for $\hat{L}$ too.

::: proposition prop:symn-energy (Energy is the integral of the shifts of time) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
1. The momentum of the coordinate $t$ is $\partial\hat{L}/\partial u = -E(q, w/u, t)$, with the energy function $E$ of $L$.
2. A curve $q(t)$ is a motion of $(Q, L)$ exactly when, for every parameter $\tau$ with $dt/d\tau > 0$, the curve $(q(\tau), t(\tau))$ satisfies Lagrange's equations of $\hat{L}$.
3. If $L$ does not depend on $t$, the shifts $h_s(q, t) = (q, t + s)$ keep $\hat{L}$, and their Noether integral is $-E$.
:::

::: proof
1. The chain rule and @def:lagm-energy-function give, at $v = w/u$,
$$ \frac{\partial\hat{L}}{\partial u} = L - \sum_i \frac{w^i}{u}\frac{\partial L}{\partial v^i} = L - \sum_i v^i\frac{\partial L}{\partial v^i} = -E , \qquad \frac{\partial\hat{L}}{\partial w^i} = \frac{\partial L}{\partial v^i} . $$ {#eq:symn-extended-momenta}
2. Since $d/d\tau = u\,d/dt$, the equation of $\hat{L}$ for $q^i$ is $u\bigl( \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i} \bigr) = 0$, which is Lagrange's equation of $L$. The equation for $t$ is $u\bigl( -\frac{dE}{dt} - \frac{\partial L}{\partial t} \bigr) = 0$. It holds along each motion by @thm:lagm-energy.
3. If $L$ does not depend on $t$, then $t$ does not occur in $\hat{L}$. The generator is $\partial/\partial t$, and @eq:symn-noether-integral with part 1 gives $-E$.
:::

So energy belongs to time as momentum belongs to space, with a minus sign. The equation for $t$ follows from the other $n$ equations, because we can choose the parameter $\tau$ freely. @exr:symn-noether1918 makes this precise.

::: example ex:symn-turning-field (A field that turns)
Let a field turn about the $z$ axis at the rate $\Omega$, so $U(\mathbf{x}, t) = U_0(R_{-\Omega t}\mathbf{x})$, where $R_\alpha$ is the rotation by the angle $\alpha$. In general neither $E$ nor $M_z$ is constant. But the maps
$$ h_s(\mathbf{x}, t) = (R_{\Omega s}\mathbf{x}, t + s) $$
of $\mathbb{R}^3 \times \mathbb{R}$ keep $\hat{L}$. Their generator is $(\Omega\mathbf{e}_3 \times \mathbf{x}, 1)$, so the Noether integral is
$$ I = \Omega M_z - E . $$ {#eq:symn-turning}
In the frame that turns with the field, $\mathbf{x} = R_{\Omega t}\mathbf{y}$ and $\mathbf{x}' = R_{\Omega t}(\mathbf{y}' + \Omega\mathbf{e}_3 \times \mathbf{y})$. This gives
$$ E - \Omega M_z = \tfrac12m\lvert\mathbf{y}'\rvert^2 + U_0(\mathbf{y}) - \tfrac12m\lvert\Omega\mathbf{e}_3 \times \mathbf{y}\rvert^2 . $$
This is the energy function @eq:lagm-frame-energy of the turning frame. In astronomy it is called Jacobi's integral [@jacobi1836], and you use it in @exr:symn-jacobi.
:::

## Maps that change L by a time derivative

A uniform motion $\mathbf{x} \mapsto \mathbf{x} + \mathbf{u}t$ maps motions of $N$ points to motions, by Galileo's principle. But it changes the kinetic energy, so it does not keep $L$. It changes $L$ by the time derivative of a function, and such a term does not change the equations (@prop:lagm-gauge). Noether's theorem has a version for this case.

::: proposition prop:symn-up-to-derivative (Symmetry up to a time derivative) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $X(q, t)$ be a vector field on $Q$ and $f(q, t)$ a function, both smooth. Suppose that for each smooth curve $q(t)$ in a chart
$$ \sum_i \Bigl( \frac{\partial L}{\partial q^i}X^i + \frac{\partial L}{\partial v^i}\frac{d}{dt}X^i(q, t) \Bigr) = \frac{d}{dt}f(q, t) . $$ {#eq:symn-quasi}
Then $\sum_i \frac{\partial L}{\partial v^i}X^i - f$ is constant along each motion.
:::

The left side of @eq:symn-quasi is the first-order change of $L$ along the curve when the curve moves in the direction $X$. For $f = 0$ and an $X$ without $t$, this is the first part of @thm:symn-noether. You prove the proposition in @exr:symn-noether.

::: proposition prop:symn-boost (Boosts give the motion of the center of mass)
Let $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x})$, where $U$ does not change when all points shift by the same vector. Let $m = \sum_i m_i$. For $\mathbf{u} \in \mathbb{R}^3$ let $h_s(\mathbf{x}_i) = \mathbf{x}_i + st\mathbf{u}$. Along each curve $h_s$ changes $L$ by
$$ \frac{d}{dt}\Bigl( s\,m\mathbf{X} \cdot \mathbf{u} + \tfrac12s^2m\lvert\mathbf{u}\rvert^2t \Bigr) , $$ {#eq:symn-boost}
and along each motion $\mathbf{K} \cdot \mathbf{u}$ is constant, where $\mathbf{K} = m\mathbf{X} - t\mathbf{P}$.
:::

::: lean prop:symn-boost
:::

The proof is @exr:symn-boost. The formula for $\mathbf{K}$ contains $t$. So $\mathbf{K}$ is a function on $TQ \times \mathbb{R}$, and not a first integral of the field $Z$ on $TQ$.

| Symmetry | Integral | Needs |
| --- | --- | --- |
| shifts of space | $\mathbf{P}$ | $U$ does not change under shifts |
| rotations | $\mathbf{M}$ | $U$ does not change under rotations about the origin |
| shift of time | $E$ | $L$ does not depend on $t$ |
| boosts, up to $df/dt$ | $m\mathbf{X} - t\mathbf{P}$ | $U$ does not change under shifts |

::: check chk:symn-time
1. Compute $\hat{L}$ for $L = \frac12mv^2 - U(q)$, and check that $\partial\hat{L}/\partial u = -E$.
2. A bead moves on a hoop that a motor turns about its vertical diameter at a constant rate. Is the energy function constant? Is it $T + U$?
3. For a free point on a line, write $K = mx - tp$ along $x = x_0 + v_0t$. What is its value?
:::
