---
title: Two bodies become one
---

Two bodies in space have $6$ coordinates of position and $6$ of momentum. We want to know the smaller phase space that is left when the motion of the center of mass is taken out. First we put both bodies on a line, where every step is visible.

## Two bodies on a line

::: example ex:redu-two-bodies-line (Two bodies on a line)
The bodies have the masses $m_1, m_2$, the positions $q_1, q_2$ and the momenta $p_1, p_2$. The energy is
$$ H = \frac{p_1^2}{2m_1} + \frac{p_2^2}{2m_2} + V(q_1 - q_2) $$ {#eq:redu-two-bodies-energy}
with a smooth function $V$, on $\mathbb{R}^4$ with $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$. A translation moves both positions by the same $a$. It keeps $H$. Its Hamiltonian is the total momentum $P = p_1 + p_2$, because $X_P$ has $q_1' = q_2' = 1$ and $p_1' = p_2' = 0$.

With $m_{\mathrm{tot}} = m_1 + m_2$ take the new coordinates
$$ Q = \frac{m_1q_1 + m_2q_2}{m_{\mathrm{tot}}} , \quad r = q_1 - q_2 , \quad P = p_1 + p_2 , \quad p = \frac{m_2p_1 - m_1p_2}{m_{\mathrm{tot}}} . $$ {#eq:redu-center-coordinates}
We multiply out $dQ \wedge dP + dr \wedge dp$. The terms $dq_1 \wedge dp_2$ and $dq_2 \wedge dp_1$ cancel, and the other two have the coefficient $1$. So
$$ \omega_0 = dQ \wedge dP + dr \wedge dp , \qquad H = \frac{P^2}{2m_{\mathrm{tot}}} + \frac{p^2}{2m} + V(r) , \qquad \frac1m = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:redu-two-bodies-split}
The number $m$ is the [[reduced-mass|reduced mass]].

*Step 1.* The momentum $P$ is constant along each motion. We fix it, $P = c$. This leaves the space of the points $(Q, r, p)$, of dimension $3$. The form $\omega_0$ restricts to it as $dr \wedge dp$, since $dP = 0$ there.

*Step 2.* The restricted form does not contain $dQ$. A change of $Q$ is a translation, and the form does not see it. Nothing in the energy depends on $Q$ either. So we forget $Q$. This leaves the plane of the points $(r, p)$ with the symplectic form $dr \wedge dp$ and the energy $\frac{p^2}{2m} + V(r)$, up to a constant.
:::

The result is the phase space of one body of mass $m$ in the potential $V$. For $m_1 = 1$, $m_2 = 3$ and the spring $V(r) = \frac32r^2$ we get $m = \frac34$ and $r' = \frac43p$, $p' = -3r$. So $r'' = -4r$, and the period is $\pi$. The equations of the two bodies say the same: $q_1'' = -3r$ and $q_2'' = r$, so $r'' = -4r$.

Each of the two steps lowers the dimension by $1$. After one step the dimension is $3$, and a space of odd dimension carries no symplectic form. If we only fix $P$, the form has a kernel. If we only forget $Q$, there is no form at all, because $dQ \wedge dP$ does not go down to the points $(r, P, p)$. The two steps need each other.

## Two bodies in space

In space $q_1, q_2, p_1, p_2$ are vectors of $\mathbb{R}^3$, and the formulas of @eq:redu-center-coordinates hold for each component. The group $\mathbb{R}^3$ acts by translations, and its moment map is the vector $P = p_1 + p_2$ of the total momentum (@ex:momt-two-body). We fix the three numbers $P = c$. The form on this level is $\sum_i dr_i \wedge dp_i$, and it does not contain the three $dQ_i$. We divide by the three translations. The dimensions are
$$ 12 \;\to\; 12 - 3 = 9 \;\to\; 9 - 3 = 6 . $$ {#eq:redu-count}
The result is $T^*\mathbb{R}^3$ with its own canonical form, and the energy is again that of one body. If $V$ depends only on $\lvert r\rvert$, then the rotations of $r$ are symmetries too, and one can go on with them. @exr:redu-central-force does this.

## Why each symmetry counts twice

A field $\xi_M$ of a symmetry and its function $\mu_\xi$ belong together: $\omega(\xi_M, \cdot) = d\mu_\xi$. On the level of $\mu$ all the functions $\mu_\xi$ are constant. So for a vector $v$ tangent to the level
$$ \omega(\xi_M, v) = d\mu_\xi(v) = 0 . $$ {#eq:redu-kernel}
If the fields $\xi_M$ are tangent to the level, then they lie in the kernel of the restricted form. They have to go before the form can be symplectic. In linear algebra this is the passage from a coisotropic subspace $W$ to $W/W^\omega$ (@prop:slin-reduction). It takes $r$ dimensions away for the level and $r$ dimensions for the kernel. This answers the two questions of the introduction at each single point.

Two things are left to prove, and both are about the whole space and not about a point.

1. The level has to be a manifold, and the set of the orbits in it has to be a manifold as well.
2. The form on the level has to come from a form on this quotient.

In the example the coordinates $Q$, $r$ and $p$ did both. In general there are no such coordinates. A quotient can even be a bad space. The solutions of $x' = 1$, $y' = \sqrt2$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$ are dense lines (@prop:sie-dense-line). Each nonempty open set that is a union of such lines is the whole torus, so the only open sets of the quotient are the empty set and the whole space. The next section shows that this does not happen for a compact group if each of its elements, apart from the neutral one, moves every point.

::: check chk:redu-opening
1. Verify the coefficient of $dq_1 \wedge dp_2$ in $dQ \wedge dP + dr \wedge dp$.
2. Three bodies in space have $\dim M = 18$. What is the dimension after the reduction by the translations?
3. On $\mathbb{R}^4$ the function $q_1$ generates the flow $p_1 \mapsto p_1 - t$. What are the level $q_1 = 0$, the restricted form and the quotient?
:::
