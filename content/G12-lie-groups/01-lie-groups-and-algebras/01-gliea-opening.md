---
title: Two small rotations
---

A9 expanded the commutator of two small matrices near $I$ up to second order (@prop:lalg-group-commutator). New here is an exact formula for the four turns, which holds for all angles.

Put a box on a table. Turn it by an angle $t$ about the $x$-axis, then by $t$ about the $y$-axis, then back by $t$ about $x$, and back by $t$ about $y$. The axes are fixed in the room. Does the box come back to its first position?

Let $X = \hat{e}_1$, $Y = \hat{e}_2$ and $Z = \hat{e}_3$ be the matrices of $\mathfrak{so}(3)$ for the three axes. By @prop:lgp-so3-cross, $[X, Y] = Z$. The turns by $t$ about $x$ and $y$ are $R_x(t) = e^{tX}$ and $R_y(t) = e^{tY}$ (@prop:lgp-rodrigues). The first turn stands on the right, so the four turns together are
$$ P(t) = R_y(-t) \, R_x(-t) \, R_y(t) \, R_x(t) . $$ {#eq:gliea-four-turns}

::: proposition prop:gliea-four-turns (The angle of the four turns) {lean="none: the statement uses the angle of a rotation of space, which this library has not defined yet"}
For $0 \le t \le \pi$, $P(t)$ is a rotation by the angle
$$ \theta(t) = 4 \arcsin\big( \sin^2 \tfrac{t}{2} \big) $$ {#eq:gliea-angle}
about some axis, and $P(t) = I - t^2 [X, Y] + t^3 S(t)$ with $S(t)$ bounded for $0 \le t \le 1$.
:::

::: proof
Put $c = \cos \frac t2$, $s = \sin \frac t2$, $p = c + s\mathbf{i}$ and $q = c + s\mathbf{j}$. By @thm:lgp-su2-so3, $R_x(t) = \rho(p)$ and $R_y(t) = \rho(q)$, so $P(t) = \rho(\bar q \bar p q p)$. Now
$$ pq = c^2 + cs\,\mathbf{i} + cs\,\mathbf{j} + s^2 \mathbf{k} , \qquad qp = c^2 + cs\,\mathbf{i} + cs\,\mathbf{j} - s^2 \mathbf{k} . $$
The real part of $\bar q \bar p q p = \overline{pq} \, qp$ is the scalar product of $pq$ and $qp$ in $\mathbb{R}^4$. It is $c^4 + 2c^2s^2 - s^4 = 1 - 2s^4$, because $(c^2 + s^2)^2 = 1$. On the other hand, @thm:lgp-su2-so3 gives the real part $\cos \frac\theta2 = 1 - 2\sin^2\frac\theta4$ to a rotation by $\theta$. So $\sin\frac\theta4 = s^2$ for a $\theta$ between $0$ and $2\pi$.

For the second claim, put $-Y$ and $-X$ in the place of $X$ and $Y$ in @prop:lalg-group-commutator. The quadratic term is $[-Y, -X] = [Y, X] = -[X, Y]$.
:::

Since $\sin^2\frac t2 = \frac{t^2}{4} - \frac{t^4}{48} + \cdots$, the angle is $\theta(t) = t^2 - \frac{t^4}{12} + \cdots$. @fig:gliea-commutator compares it with $t^2$.

::: figure fig:gliea-commutator {fig=g12-gliea-commutator width=0.85}
The angle $\theta(t)$ of the four turns against the angle $t$ of each turn (solid), and the parabola $t^2$ (dashed), both in degrees. For small $t$ the two curves agree. At $t = 90^\circ$ the angle is $120^\circ$ and the parabola gives $141.4^\circ$.
:::

::: example ex:gliea-four-turns (Small turns and quarter turns)
For $t = 0.1$, @eq:gliea-angle gives $\theta = 0.00999$, which is $0.5725^\circ$. The product
$$ R_y(-0.1) \, R_x(-0.1) \, R_y(0.1) \, R_x(0.1) $$
has the rotation vector (axis times angle) $(0.0005, -0.0005, -0.00997)$. This is near the vector $(0, 0, -0.01)$ of $-[X, Y]/100$. So the box turns by about half a degree, and it turns backward about the vertical axis.

For $t = 90^\circ$ we have $\sin^2 45^\circ = \frac12$, and $\theta = 4 \cdot 30^\circ = 120^\circ$. The product maps $e_1 \mapsto -e_2$, $e_2 \mapsto e_3$, $e_3 \mapsto -e_1$. It is a third of a full turn about the diagonal $(1, -1, -1)$, which is far from the vertical axis.
:::

::: pitfall pit:gliea-moving-axes
If the axes are fixed in the box and turn with it, each new turn stands on the right. The product is then $R_x(t) R_y(t) R_x(-t) R_y(-t) = I + t^2[X, Y] + \cdots$, and the box turns forward about the vertical axis. A sign error in a bracket often comes from such a change of order.
:::

The two parts of the example ask two different questions. The [[lie-algebra-of-group|Lie algebra]] has the bracket, and the bracket gives the effect of small turns. How much of the effect of large turns does it know? Chapter 2 gives the first part of the answer: near $e$, the bracket determines the whole product. Chapter 4 gives the second part: what is left is the shape of the group as a space. This chapter prepares both. It collects the groups that we study, and it shows how to pass from a group to its Lie algebra and back to facts about the group.

::: check chk:gliea-opening
1. Find $P(t)$ for $t = 180^\circ$ without a formula, and compare with @eq:gliea-angle.
2. By which angle does the box turn for $t = 60^\circ$?
3. How large may $t$ be if the box is to turn by at most one degree?
:::
