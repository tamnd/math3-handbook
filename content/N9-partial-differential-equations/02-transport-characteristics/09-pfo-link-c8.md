---
title: "Link: Volume in phase space"
---

## Volume in phase space {#sec:pfo-c8-link link=C8}

This optional section links the chapter to C8 Classical Mechanics. The rest of the book does not depend on it.

Let $H(q, p)$ be a function of class $C^3$ on $\mathbb{R}^n \times \mathbb{R}^n$, the energy of a mechanical system with positions $q$ and momenta $p$. Hamilton's equations are
$$ q_i' = \frac{\partial H}{\partial p_i} , \qquad p_i' = -\frac{\partial H}{\partial q_i} \qquad (1 \le i \le n) . $$
They are the equations of the flow of the field $b = (H_p, -H_q)$ on the space $\mathbb{R}^{2n}$ of all pairs $(q, p)$, called phase space. The field $b$ is of class $C^2$, and by the symmetry of second derivatives (@thm:schwarz)
$$ \operatorname{div} b = \sum_{i=1}^n \Big( \frac{\partial^2 H}{\partial q_i \partial p_i} - \frac{\partial^2 H}{\partial p_i \partial q_i} \Big) = 0 . $$
Suppose that all solutions exist for all time. Then $J_t = 1$ by @eq:pfo-jacobian, and @prop:pfo-continuity with $\rho_0 = 1$ says that the flow keeps the volume of every measurable set of phase space. This is Liouville's theorem of mechanics.

Now take many copies of the system, with initial states spread with a density $\rho_0(q, p)$ of class $C^1$. The density at the time $t$ solves
$$ \rho_t + H_p \cdot \nabla_q \rho - H_q \cdot \nabla_p \rho = 0 , $$ {#eq:pfo-liouville}
which is both the continuity equation and the transport equation, since $\operatorname{div} b = 0$. So the density is constant along each path: an observer who moves with one copy always sees the same density of the others.

For the oscillator $H = \frac12 (p^2 + q^2)$ the flow is the rotation of the plane, and sets keep their shape. For the pendulum, $H = \frac12 p^2 - \cos q$, the angular velocity depends on the energy, as in the shear of @ex:pfo-shear. A small disc of initial states is drawn out into a long thin spiral, with the same area at all times. C8 studies such systems. Its chapter on Hamiltonian mechanics proves Liouville's theorem and draws its consequences.
