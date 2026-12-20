---
title: "Link: the rotation group"
---

G4 finds a loop of rotations that cannot be shrunk, while the same loop run twice can. This section reads that fact as a statement about a covering space. The later chapters do not depend on it.

## The rotation group and the belt trick {#sec:covr-link-belt link=G4}

G4 builds a map $\rho \colon S^3 \to SO(3)$ from the unit quaternions, with $\rho(q)(v) = q v \bar{q}$ (@thm:lgp-su2-so3). It is a homomorphism onto $SO(3)$ with kernel $\{ 1, -1 \}$, and it induces a homeomorphism from $S^3 / \{ \pm 1 \} = \mathbb{R}P^3$ onto $SO(3)$.

::: proposition prop:covr-so3 (The fundamental group of the rotation group)
The map $\rho$ is a $2$-sheeted covering map, $S^3$ is the universal cover of $SO(3)$, and $\pi_1(SO(3)) \cong \mathbb{Z}/2$. The class that is not trivial is the class of the loop $\gamma$ of the rotations $R(\mathbf{n}, \theta)$, $0 \le \theta \le 2 \pi$, about one axis $\mathbf{n}$.
:::

::: proof
The group $\{ 1, -1 \}$ acts on $S^3$ by $q \mapsto -q$, and $\rho(-q) = \rho(q)$. By @lem:covr-finite-free the action is a covering space action, so the quotient map $S^3 \to S^3 / \{ \pm 1 \}$ is a covering map (@thm:covr-orbit). Composed with the homeomorphism onto $SO(3)$, it is $\rho$. So $\rho$ is a covering map with two sheets, the fibers $\{ q, -q \}$. The sphere $S^3$ is simply connected, so it is the universal cover, and $\pi_1(SO(3)) \cong \mathbb{Z}/2$ by @cor:covr-rpn. By part 2 of @thm:lgp-su2-so3, the lift of $\gamma$ from $1$ is $\theta \mapsto \cos \frac{\theta}{2} + \sin \frac{\theta}{2} \, \mathbf{n}$, which ends at $-1$. It is not a loop, so the class of $\gamma$ is not in the image of $\rho_*$, which is trivial.
:::

G4 proves the same two facts about $\gamma$ by hand (@prop:lgp-loop), with a lifting lemma for $\rho$ that is the special case of @thm:covr-homotopy-lifting. The proposition gives them at once: $[\gamma]$ is the element of order $2$, so $[\gamma] \ne 1$ and $[\gamma]^2 = 1$.

The ball model of G4 (@prop:smf-so3-ball) shows the homotopy that shrinks $\gamma^2$. In it, a rotation by the angle $\theta \in [0, \pi]$ about the axis $\mathbf{n}$ is the point $\theta \mathbf{n}$ of the closed ball of radius $\pi$, and opposite points of the boundary sphere are the same rotation. The loop $\gamma$ runs from the centre $I$ along a diameter to the boundary point $\pi \mathbf{n}$, reappears at the opposite point $-\pi \mathbf{n}$, and runs back to the centre. The loop $\gamma^2$ crosses the boundary twice. @fig:covr-belt shows the homotopy in a plane through the centre.

::: figure fig:covr-belt {fig=g5-covr-belt width=1.0}
The loop $\gamma^2$ shrinks in the ball model of $SO(3)$, drawn in a plane through the centre. Opposite points of the boundary circle are one rotation, and each crossing of the boundary is drawn as a pair of opposite points of one shape. (a) The loop $\gamma^2$ crosses the boundary twice, near the top and bottom, with the second pair moved a little so that it can be seen. (b) The second pair turns round the circle. (c) The second pair has turned almost half a turn, and its points are close to those of the first pair, in the other order. (d) When the pairs meet, the two crossings cancel, and the loop lies inside the ball, where it shrinks to the centre.
:::

In each frame the two points of a crossing stay opposite, so each frame is a loop in $SO(3)$. Let $P$ and $-P$ be the points of the first pair. After half a turn, the second pair is at $-P$ and $P$. Then the loop runs from the centre to $P$ and reappears at $-P$. It runs into the ball and back to $-P$, reappears at $P$, and runs back to the centre. The part from $-P$ to $-P$ lies in the ball, and it shrinks to that point. The rest runs to $P$ and back the same way, and it shrinks to the centre. A loop with one crossing cannot be changed in this way. The number of crossings mod $2$ does not change when crossing pairs move, merge or split, and this number is the class in $\mathbb{Z}/2$.

The belt trick of G4 is the same homotopy made from a belt (@fig:lgp-belt). Fix one end of a belt and turn the other end by $4 \pi$ about the belt's line. By the proposition, a motion that undoes this twist exists, and no motion undoes a twist of $2 \pi$.

In physics, the double cover $\rho$ is the reason for spin: the state of an electron changes sign under the rotation by $2 \pi$. For $n \ge 3$ the group $SO(n)$ also has $\pi_1 \cong \mathbb{Z}/2$, and its universal cover is the spin group.

::: check chk:covr-link-g4
1. In the ball model, a loop of rotations crosses the boundary sphere five times. Is it nullhomotopic in $SO(3)$?
2. Find the two points of $S^3$ over the rotation $R(\mathbf{n}, \pi)$, by part 2 of @thm:lgp-su2-so3.
:::
