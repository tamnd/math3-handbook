---
title: Hamilton's equations
---

Lagrange's equations are $n$ equations of second order for $q(t)$. In the variables $(q, p)$ they become $2n$ equations of first order, and one function gives all of them.

## The Hamiltonian function

::: definition def:hmec-hamiltonian-function (Hamiltonian function) {lean="none: math3-lean has this definition for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $L$ be a hyperregular Lagrangian on $Q$ and $E$ its energy function (@def:lagm-energy-function). The **Hamiltonian function** of $L$ is the function $H = E \circ (\mathbb{F}L)^{-1}$ on $T^*Q$. In a natural chart
$$ H(q, p) = \sum_{i=1}^n p_iv^i - L(q, v) , \qquad \text{where } v \text{ solves } p = \frac{\partial L}{\partial v}(q, v) . $$ {#eq:hmec-hamiltonian}
If $L$ depends on $t$, so does $H$.
:::

The energy function is $E = \sum v^i\,\partial L/\partial v^i - L$, so the two descriptions agree. If $v \mapsto L(q, v)$ is convex as in @prop:hmec-legendre-involution, then $p \mapsto H(q, p)$ is its Legendre transform. In that case the transform of $H$ gives $L$ back.

For a natural system $p = Wv$ and $T = \frac12v \cdot Wv$. By @ex:hmec-quadratic,
$$ H(q, p) = \tfrac12p \cdot W(q)^{-1}p + U(q) , \qquad H = T + U . $$ {#eq:hmec-natural}

::: pitfall pit:hmec-express (H is a function of q and p)
The formula $\sum p_iv^i - L$ gives $H$ only after $v$ is replaced by its expression in $q$ and $p$. The partial derivative $\partial H/\partial q^i$ is taken with $p$ fixed, and $\partial L/\partial q^i$ with $v$ fixed. For $L = \frac12mr^2\theta'^2$ the first is $\partial H/\partial r = -p_\theta^2/(mr^3)$ and the second is $mr\theta'^2 = p_\theta^2/(mr^3)$. They have opposite signs.
:::

## The equations

::: theorem thm:hmec-hamilton-equations (Hamilton's equations) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $L$ be a hyperregular Lagrangian on $Q$, which may depend on $t$, and let $H$ be its Hamiltonian function.

1. A curve $q(t)$ in $Q$ is a motion of $L$ exactly when the curve $(q, p)(t) = \mathbb{F}L(q(t), q'(t))$ in $T^*Q$ satisfies **Hamilton's equations** in natural charts:
    $$ \frac{dq^i}{dt} = \frac{\partial H}{\partial p_i} , \qquad \frac{dp_i}{dt} = -\frac{\partial H}{\partial q^i} , \qquad i = 1, \dots, n . $$ {#eq:hmec-hamilton}
2. Each solution $(q, p)(t)$ of @eq:hmec-hamilton is of this form. So $q(t)$ is a motion, and $p = \mathbb{F}L(q, q')$.
3. Along each solution $dH/dt = \partial H/\partial t$, and at corresponding points $\partial H/\partial t = -\partial L/\partial t$. In particular, $H$ is constant along each solution if $L$ does not depend on $t$.
:::

::: proof
We work in a natural chart. The map $(t, q, v) \mapsto (t, q, \partial L/\partial v)$ is smooth and bijective onto its image, and the determinant of its derivative is $\det W \ne 0$. So by @thm:inverse-function its inverse is smooth, and it has the form $(t, q, p) \mapsto (t, q, V(t, q, p))$. Then
$$ H = \sum_j p_jV^j - L(t, q, V) , \qquad p_j = \frac{\partial L}{\partial v^j}(t, q, V) . $$
We differentiate. In each derivative the terms with derivatives of $V$ have the factors $p_j - \partial L/\partial v^j = 0$. What is left is
$$ \frac{\partial H}{\partial p_i} = V^i , \qquad \frac{\partial H}{\partial q^i} = -\frac{\partial L}{\partial q^i} , \qquad \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t} , $$ {#eq:hmec-derivatives}
where the derivatives of $L$ are taken at $(t, q, V)$.

1. Let $p(t) = \partial L/\partial v$ along $q(t)$. Then $V = q'$, so the first half of @eq:hmec-hamilton holds for every curve $q(t)$. The second half says $\frac{d}{dt}\partial L/\partial v^i = \partial L/\partial q^i$ along the curve, and these are Lagrange's equations @eq:lagm-lagrange.
2. Let $(q, p)(t)$ be a solution. The first half says $q' = V(t, q, p)$, so $p = \mathbb{F}L(q, q')$. Now part 1 applies.
3. By the chain rule and @eq:hmec-hamilton,
    $$ \frac{dH}{dt} = \sum_i \Bigl( \frac{\partial H}{\partial q^i}\frac{\partial H}{\partial p_i} - \frac{\partial H}{\partial p_i}\frac{\partial H}{\partial q^i} \Bigr) + \frac{\partial H}{\partial t} = \frac{\partial H}{\partial t} . $$
    The other claim is in @eq:hmec-derivatives.
:::

Part 3 is @thm:lagm-energy in new variables. If $H$ does not contain $q^i$, the second half gives $p_i' = 0$ at once: the momentum of a cyclic coordinate is a [[first-integral|first integral]].

N4 studied the systems $\mathbf{x}' = J\nabla H(\mathbf{x})$ with $J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix}$ on open sets of $\mathbb{R}^{2n}$ (@def:lyap-hamiltonian). For $\mathbf{x} = (q, p)$ these are the equations @eq:hmec-hamilton with an $H$ that does not depend on $t$. N4 took their form as given. Now we know where it comes from: every hyperregular Lagrangian that does not depend on $t$ gives such a system in each natural chart.

::: example ex:hmec-pendulum (The pendulum from L to H)
Let $\nu > 0$ be the angular frequency of the small swings of a pendulum of mass $m$ and length $\ell$. Then $L = \frac12m\ell^2q'^2 + m\ell^2\nu^2\cos q$, as in @ex:lagm-pendulum, since the acceleration of gravity is $\ell\nu^2$. We compute in four steps.

1. The momentum is $p = m\ell^2q'$, the angular momentum about the pivot.
2. The way back is $q' = p/(m\ell^2)$.
3. So $H = pq' - L = \dfrac{p^2}{2m\ell^2} - m\ell^2\nu^2\cos q$.
4. Hamilton's equations are $q' = p/(m\ell^2)$ and $p' = -m\ell^2\nu^2\sin q$. Together they give $q'' = -\nu^2\sin q$. In units of time with $\nu = 1$ this is @eq:nwtn-pendulum.

We measure time in units of $1/\nu$, momentum in units of $m\ell^2\nu$, and energy in units of $m\ell^2\nu^2$. Then $H = \frac12p^2 - \cos q$, with $q' = p$ and $p' = -\sin q$. This is the system of @fig:hmec-opening.
:::

::: example ex:hmec-time (A Lagrangian that depends on time)
Let $L = e^{ct}\bigl( \frac12mv^2 - U(q) \bigr)$ on the line, with constants $m > 0$ and $c > 0$. Then $p = e^{ct}mv$ and
$$ H = e^{-ct}\frac{p^2}{2m} + e^{ct}U(q) . $$ {#eq:hmec-time}
Hamilton's equations are $q' = e^{-ct}p/m$ and $p' = -e^{ct}U'(q)$. We eliminate $p$ and get $mq'' = -U'(q) - cmq'$. This is a point with friction. So friction can have a Hamiltonian function, but $H$ depends on time and $p$ is not $mv$. The energy $\frac12mv^2 + U$ is $e^{-ct}H$, and it decreases while the point moves.
:::

::: check chk:hmec-equations
1. Solve Hamilton's equations for $H = \frac12(p^2 + \nu^2q^2)$ with $q(0) = a$ and $p(0) = 0$. On which curve does $(q, p)$ move, and in which sense?
2. Which function $L(q, v)$ on the line has the transform $H = \frac34\lvert p\rvert^{4/3} + U(q)$ in $v$? Is this $L$ regular?
3. Let $H(q, p)$ not depend on $t$, and let $z_*$ be a state of rest. Can every solution that starts near $z_*$ tend to $z_*$ as $t \to \infty$?
:::
