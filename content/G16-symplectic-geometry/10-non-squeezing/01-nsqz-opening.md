---
title: The eye of a needle
---

The open ball $B^4(1)$ has the volume $\frac12\pi^2 = 4.93$. The open cylinder $Z(\frac1{10}) = \{ |z_1| < \frac1{10} \}$ in $\mathbb{R}^4$ is thin, but it has an infinite volume, since the coordinates $q_2$ and $p_2$ are free. So the volume is no reason against a map that puts the ball into this cylinder.

## A map that keeps volume

The linear map
$$ (q_1, p_1, q_2, p_2) \mapsto \bigl(\tfrac1{10}q_1,\ \tfrac1{10}p_1,\ 10\,q_2,\ 10\,p_2\bigr) $$ {#eq:nsqz-needle}
has the determinant $1$, so it keeps the volume. The image of the ball lies in $Z(\frac1{10})$. It is $20$ units long in the directions of $q_2$ and $p_2$. Panel (b) of @fig:nsqz-needle shows such a map, with $\frac25$ in place of $\frac1{10}$. The ball goes through the eye of the needle after a long stretch.

Think of a point of $\mathbb{R}^4$ as the state of two particles on a line, with positions $q_1$, $q_2$ and momenta $p_1$, $p_2$. A measurement gives us a cloud of possible states and not one state. The map @eq:nsqz-needle would sharpen our knowledge: after it, both the position and the momentum of the first particle are known to within $\frac1{10}$. We pay with the second particle.

## A map that comes from mechanics

A mechanical system moves the cloud by the flow of a [[hamiltonian-vector-field|Hamiltonian field]]. The flow keeps the form $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$, and so it keeps the volume. Can we build a system, with any forces we like, whose motion does what @eq:nsqz-needle does? Let us try three systems.

1. The function $H = -cq_1p_1$ has the flow $q_1 \mapsto e^{-ct}q_1$, $p_1 \mapsto e^{ct}p_1$. The position of the first particle becomes sharp, and its momentum gets as much wider. The shadow of the cloud in the plane of $(q_1, p_1)$ keeps its area $\pi$.
2. The function $H = q_1p_2 - q_2p_1$ turns the plane of $(q_1, q_2)$ and the plane of $(p_1, p_2)$ by the same angle. After a quarter turn the two particles have exchanged their roles. The shadow is again the unit disc.
3. The function $H = -q_1q_2$ gives $p_1 \mapsto p_1 + tq_2$ and $p_2 \mapsto p_2 + tq_1$. The shadow is now an ellipse with the area $\pi\sqrt{1 + t^2}$, which is more than $\pi$.

These flows are linear, and @thm:slin-nonsqueezing forbids a success for each linear symplectic map. That proof compares two rows of one matrix. A flow with general forces can bend and fold the cloud, and at each point its derivative is another matrix. It can turn the shadow into a long snake that is thin at each place. Can it roll up the shadow into a small disc, with the rest of the cloud stored in the other coordinates?

Gromov proved in 1985 that it cannot [@gromov1985]. If the cloud starts as a ball of the radius $r$, then at no time does its shadow in the plane of $(q_1, p_1)$ fit into a disc of a radius less than $r$. No choice of forces helps. This is the theorem that we prove in this chapter.

## What a proof must do

The statement compares two radii, and a map can have any shape. So a proof needs a number that belongs to a set in $\mathbb{R}^{2n}$, that no symplectic map changes, and that is finite for the cylinder. The volume fails at the last point.

Closed orbits give such numbers. A symplectic map carries the orbits of a function $H$ to those of the moved function $H \circ \varphi^{-1}$, and the periods stay the same. In a thin cylinder a function that rises to a large maximum must have a fast orbit. The reason is visible for $n = 1$. In a disc of the area $a$ a function of $\pi|z|^2$ rises from $0$ to the maximum $m$ over a distance $a$, so somewhere its slope has at least the size $m/a$. We see in @sec:nsqz-periodic-orbits that the slope is the frequency of the orbit. If $m > a$, then an orbit closes in a time less than $1$.

In more than two dimensions the function has more room to rise slowly. The surprise is that this room does not help. The proof finds the fast orbit as a critical point of a functional on a space of loops, and a [[linking-argument|linking argument]] shows that this point exists.

::: check chk:nsqz-opening
1. Give a linear map of $\mathbb{R}^4$ with the determinant $1$ that puts $B^4(3)$ into $Z(1)$, and find the least length of an interval that contains the values of $q_2$ on the image.
2. Which of the numbers $q_1$, $p_1$, $q_2$, $p_2$ does @eq:nsqz-needle need to stretch? Find the number $\omega_0(v, w)$ before and after the map for $v$ and $w$ the unit vectors of $q_1$ and $p_1$.
3. Find a flow of a Hamiltonian system on $\mathbb{R}^4$ that puts the unit ball into $\{ |q_1| < \frac1{10} \}$.
:::
