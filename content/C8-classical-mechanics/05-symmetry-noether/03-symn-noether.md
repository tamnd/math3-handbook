---
title: Noether's theorem
---

A one-parameter group of symmetries gives an integral, and there is a formula for it [@noether1918; @arnold1989, §20]. No special chart is needed.

## The integral of a vector field

For a point $(p, v)$ of $TQ$ and a vector $w \in T_pQ$ write
$$ \Bigl\langle\frac{\partial L}{\partial v}(p, v), w\Bigr\rangle = \frac{d}{ds}\Big|_{s=0} L(p, v + sw) = \sum_i \frac{\partial L}{\partial v^i}(q, v)\,w^i . $$ {#eq:symn-fiber}
The middle term uses no chart, so the right side is the same number in every natural chart. The covector $\partial L/\partial v$ has the generalized momenta $p_i$ as its components.

::: definition def:symn-noether-integral (Noether integral)
Let $X$ be a smooth vector field on $Q$. It gives the function
$$ I_X(p, v) = \Bigl\langle\frac{\partial L}{\partial v}(p, v), X(p)\Bigr\rangle $$ {#eq:symn-noether-integral}
on $TQ$. If the flow $h_s$ of $X$ keeps $L$, then $I_X$ is the Noether integral of $h_s$.
:::

::: lean def:symn-noether-integral
:::

::: theorem thm:symn-noether (Noether's theorem)
Let $(Q, L)$ be a Lagrangian system and let $h_s$ be a one-parameter group of symmetries with the generator $X$. Then
$$ I_X = \Bigl\langle\frac{\partial L}{\partial v}, \frac{d}{ds}\Big|_{s=0} h_s\Bigr\rangle $$
is constant along each motion. The same is true if $h_s$ is only the local flow of a field $X$ that keeps $L$. If $L$ does not depend on $t$ and the matrix $W$ is invertible on $TQ$, then $I_X$ is a first integral of the field $Z$ of the motions on $TQ$.
:::

::: lean thm:symn-noether
:::

This is **Noether's theorem** for mechanics. We give two proofs. The first is a short calculation. The second shows where the constant comes from.

::: proof
Plan: compute the derivative of $I_X$ along any curve, and then use the equations.

Let $q(t)$ be a smooth curve in a chart, and let $\mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i}$ along it. The product rule gives
$$ \frac{d}{dt}I_X(q, q') = \sum_i \mathcal{E}_iX^i + \Bigl( \sum_i X^i\frac{\partial L}{\partial q^i} + \sum_{i,j} \frac{\partial X^i}{\partial q^j}(q^j)'\frac{\partial L}{\partial v^i} \Bigr) . $$ {#eq:symn-identity}
This holds for every curve. If $X$ keeps $L$, the bracket is $0$ by @eq:symn-infinitesimal. If the curve is a motion, all $\mathcal{E}_i$ are $0$. So $I_X$ has the derivative $0$ in each chart, and it is constant along the whole motion. The last statement follows from @prop:lagm-second-order-field, since each point of $TQ$ is the start of a motion.
:::

The proof uses the condition only at the points of the lifted curve. It does not need that $h_s$ exists for all $s$. The identity @eq:symn-identity also says something about curves that are not motions, and Noether stated her theorem in this form.

## The proof by Hamilton's principle

The action of a curve $\gamma \colon [a, b] \to Q$ is the integral of $L$ along its lift. Chapter 3 proves Hamilton's principle: a motion is a curve whose action is stationary when the ends are held fixed. The maps $h_s$ keep the action, but they move the ends. So we cannot put $h_s \circ \gamma$ into the principle as it stands. The second proof switches the symmetry on and off inside the interval.

::: proof
Let $\gamma$ be a motion on an interval, $t_0$ a time inside it, and $[a, b]$ a small interval around $t_0$ whose image lies in one chart. Let $\eta$ be a smooth function on $[a, b]$ that is $0$ near $a$ and near $b$. For small $s$ define the curves
$$ \gamma_s(t) = h_{s\eta(t)}(\gamma(t)) . $$ {#eq:symn-cutoff}
They agree with $\gamma$ near the ends, so this is an allowed variation. Put $\delta q = \partial\gamma_s/\partial s$ at $s = 0$. Then $\delta q = \eta X$, and
$$ \frac{d}{ds}\Big|_{s=0}\int_a^b L(\gamma_s, \gamma_s', t)\,dt = \int_a^b \sum_i\Bigl( \frac{\partial L}{\partial q^i}\delta q^i + \frac{\partial L}{\partial v^i}(\delta q^i)' \Bigr)dt = -\int_a^b \sum_i \mathcal{E}_i\,\delta q^i\,dt = 0 . $$ {#eq:symn-stationary}
The integration by parts has no end terms, because $\delta q$ is $0$ near $a$ and $b$. This is the part of Hamilton's principle that we need.

Now compute the same derivative with the symmetry. By the chain rule in $t$, with $\sigma = s\eta(t)$,
$$ \gamma_s'(t) = d(h_\sigma)(\gamma'(t)) + s\eta'(t)\,X(\gamma_s(t)) . $$
Without the last term, $L$ would be $L(Th_\sigma(\gamma, \gamma')) = L(\gamma, \gamma')$, which does not depend on $s$. The last term changes $L$ to first order in $s$ by $s\eta'(t)\,I_X(\gamma, \gamma')$, by @eq:symn-fiber. So @eq:symn-stationary says
$$ \int_a^b \eta'(t)\,I_X(\gamma(t), \gamma'(t))\,dt = 0 , \qquad \text{hence} \qquad \int_a^b \eta\,\frac{d}{dt}I_X(\gamma, \gamma')\,dt = 0 $$ {#eq:symn-eta}
for every such $\eta$. If the derivative of $I_X$ were not $0$ at $t_0$, it would have one sign near $t_0$. A function $\eta \ge 0$ with $\eta(t_0) > 0$ that is $0$ outside this part would then give a nonzero integral. So the derivative is $0$ at $t_0$, and $t_0$ was any time inside the interval.
:::

The second proof explains the integral. The symmetry moves the whole curve at no cost. The cost of a change of $s$ in time is $\eta' I_X$, and on a motion this cost must cancel for every $\eta$. So $I_X$ cannot vary.

## A screw field

A wire is wound around the $z$ axis as a helix that rises by $2\pi\beta$ in each turn. Its field of force does not change under the screw maps
$$ h_s(\mathbf{x}) = R_s\mathbf{x} + \beta s\,\mathbf{e}_3 , \qquad X(\mathbf{x}) = \mathbf{e}_3 \times \mathbf{x} + \beta\mathbf{e}_3 , $$ {#eq:symn-screw}
where $R_s$ is the rotation about the $z$ axis by the angle $s$. It changes under the rotations, and under the shifts.

::: example ex:symn-screw (The integral of a screw field)
Let $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$ with $U \circ h_s = U$. The maps $h_s$ are isometries, so they are symmetries by @prop:symn-natural. The Noether integral is
$$ I = m\mathbf{x}' \cdot (\mathbf{e}_3 \times \mathbf{x}) + \beta mz' = M_z + \beta p_z , $$ {#eq:symn-screw-integral}
since $\mathbf{x}' \cdot (\mathbf{e}_3 \times \mathbf{x}) = \mathbf{e}_3 \cdot (\mathbf{x} \times \mathbf{x}')$. In general $M_z$ and $p_z$ both change. What the point loses in $M_z$ it gains in $\beta p_z$.
:::

@fig:symn-noether shows a point that is held on a cylinder of radius $1$ in such a field. The coordinates are the angle $\varphi$ and the height $z$. With $m = 1$, $\beta = \frac12$ and $U = \cos(\varphi - 2z)$ we have $L = \frac12(\varphi'^2 + z'^2) - U$. The orbits of the group are the lines of slope $\frac12$, which are helices on the cylinder, and $I = \varphi' + \frac12z'$.

::: figure fig:symn-noether {fig=c8-symn-noether width=0.95}
(a) The cylinder, cut open. The gray lines are orbits of the screw maps, and $U$ is constant on each of them. The curve is the motion from $\varphi = 0$, $z = 0.2$ with $\varphi' = 1$, $z' = 0.8$. (b) Along this motion $\varphi'$ and $\frac12z'$ change, and their sum keeps the value $1.4$.
:::

## Points and groups of maps

::: example ex:symn-shift-rotation (Shifts and rotations of $N$ points)
Let $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x}_1, \dots, \mathbf{x}_N)$. If $U$ does not change when all points shift by $s\mathbf{b}$, the generator is $X = (\mathbf{b}, \dots, \mathbf{b})$ and
$$ I_X = \sum_i m_i\mathbf{v}_i \cdot \mathbf{b} = \mathbf{P} \cdot \mathbf{b} . $$
If $U$ does not change when all points turn about the unit vector $\mathbf{n}$, then $X = (\mathbf{n} \times \mathbf{x}_i)_i$ and
$$ I_X = \sum_i m_i\mathbf{v}_i \cdot (\mathbf{n} \times \mathbf{x}_i) = \mathbf{n} \cdot \sum_i \mathbf{x}_i \times m_i\mathbf{v}_i = \mathbf{M} \cdot \mathbf{n} . $$
Here $\mathbf{P}$ is the [[linear-momentum|linear momentum]] (@def:nwtn-linear-momentum) and $\mathbf{M}$ the total [[angular-momentum|angular momentum]].
:::

The first line is part 2 of @prop:nwtn-momentum again. The symmetry may also hold for one direction only. In the field of the weight, $U = \sum_i m_igz_i$, the integrals are $P_x$, $P_y$ and $M_z$.

For free motion on a Riemannian manifold, $L = \frac12\lvert v\rvert_g^2$, each Killing field $X$ gives the integral $\langle X, v\rangle_g$. On a surface of revolution with the distance $r$ from the axis, this is $r^2\varphi'$. It is the product of $r$ and the velocity across the meridians.

::: pitfall pit:symn-family (One symmetry gives no integral)
The potential $U = x^4 + y^4$ is symmetric under a quarter turn. The angular momentum is not constant, since the force is not central. The theorem needs maps $h_s$ for all small $s$, and a finite group of symmetries has no generator.
:::

::: check chk:symn-noether
1. Let $L = \frac12(x'^2 + y'^2) - U(x - y)$. Find a one-parameter group of symmetries and its integral.
2. A point moves in the field of the weight on a smooth cone with a vertical axis. Which integral comes from the symmetry?
3. In the second proof, take $\eta = 1$ on all of $[a, b]$ and a curve with ends that move. What does the calculation say then?
:::
