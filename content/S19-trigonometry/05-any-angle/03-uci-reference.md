---
title: "Reference angles and symmetries"
---

A calculator gives $\sin 150^\circ = 0.5$, the same value as $\sin 30^\circ$. It also gives $\cos 150^\circ \approx -0.866$, the value of $\cos 30^\circ$ with the opposite sign. This is no accident. The point $P(150^\circ)$ is the mirror image of $P(30^\circ)$ in the $y$-axis, as @fig:uci-reference shows. In this section we use the flips and turns of S12 to get every value of the sine and the cosine from the values for acute angles.

::: figure fig:uci-reference {fig=s19-uci-reference width=0.55}
The angle $150^\circ$ makes the acute angle $30^\circ$ with the $x$-axis. The point $P = P(150^\circ)$ is the mirror image of $Q = P(30^\circ)$ in the $y$-axis.
:::

## Four symmetries of the circle

Each flip in an axis, the flip in the line $y = x$ and the half turn about $O$ keep distances, so each of them takes the unit circle to itself. We now find where each of them takes the point $P(\theta)$.

::: theorem thm:uci-symmetry (Symmetry rules)
For every angle $\theta$:

(a) $\sin(-\theta) = -\sin\theta$ and $\cos(-\theta) = \cos\theta$;

(b) $\sin(180^\circ - \theta) = \sin\theta$ and $\cos(180^\circ - \theta) = -\cos\theta$;

(c) $\sin(180^\circ + \theta) = -\sin\theta$ and $\cos(180^\circ + \theta) = -\cos\theta$;

(d) $\sin(90^\circ - \theta) = \cos\theta$ and $\cos(90^\circ - \theta) = \sin\theta$.
:::

::: proof
Let $P(\theta) = (x, y)$, so $x = \cos\theta$ and $y = \sin\theta$.

(a) The flip in the $x$-axis takes $(x, y)$ to $(x, -y)$ by @prop:mov-flip-axes. It keeps the positive $x$-axis in its place and reverses the direction of every turn about $O$, because a flip turns the plane over. So it takes the terminal side of $\theta$ to the terminal side of $-\theta$, and $P(-\theta) = (x, -y)$.

(b) The flip in the $y$-axis takes $(x, y)$ to $(-x, y)$. It takes the positive $x$-axis to the negative $x$-axis, which is the terminal side of $180^\circ$, and it reverses the direction of turns. So the ray that the turn through $\theta$ reaches from the positive $x$-axis goes to the ray that a turn through $-\theta$ reaches from the terminal side of $180^\circ$. This is the terminal side of $180^\circ - \theta$, and $P(180^\circ - \theta) = (-x, y)$.

(c) The half turn about $O$ is a turn through $180^\circ$, so it takes the terminal side of $\theta$ to the terminal side of $180^\circ + \theta$. By @prop:mov-half-turn, $P(180^\circ + \theta) = (-x, -y)$.

(d) The flip in the line $y = x$ takes $(x, y)$ to $(y, x)$ by @prop:mov-flip-diagonal. It takes the positive $x$-axis to the positive $y$-axis, the terminal side of $90^\circ$, and it reverses the direction of turns. As in (b), it takes the terminal side of $\theta$ to the terminal side of $90^\circ - \theta$. So $P(90^\circ - \theta) = (y, x)$.

In each case we read the sine and the cosine from the coordinates of the image.
:::

@fig:uci-symmetry shows the first three rules. The four points $P(\theta)$, $P(-\theta)$, $P(180^\circ - \theta)$ and $P(180^\circ + \theta)$ are the corners of a rectangle with its centre at $O$, and their coordinates differ only in their signs. Rule (d) is the rule @prop:rtt-complement for complementary angles, now for all angles.

::: figure fig:uci-symmetry {fig=s19-uci-symmetry width=0.6}
The point $P(\theta)$ and its images under the flip in the $x$-axis, the flip in the $y$-axis and the half turn. The four points are the corners of a rectangle.
:::

Dividing the rules for the sine by the rules for the cosine gives the rules for the tangent, wherever it is defined: $\tan(-\theta) = -\tan\theta$, $\tan(180^\circ - \theta) = -\tan\theta$ and $\tan(180^\circ + \theta) = \tan\theta$. The last rule says that the tangent repeats after a half turn, not only after a full turn.

In the language of S17, rule (a) says that the cosine is an even function and the sine is an odd function (@def:eo-even, @def:eo-odd). Chapter 7 sees this in their graphs.

## Reference angles

::: definition def:uci-reference (Reference angle)
Let $\theta$ be an angle in standard position that lies in a quadrant. Its **reference angle** is the acute angle between its terminal side and the $x$-axis.
:::

For $\theta$ between $0^\circ$ and $360^\circ$, the reference angle $\theta'$ is $\theta$ in the first quadrant, $180^\circ - \theta$ in the second, $\theta - 180^\circ$ in the third and $360^\circ - \theta$ in the fourth. For other angles, first find the coterminal angle between $0^\circ$ and $360^\circ$.

::: proposition prop:uci-reference (Values from the reference angle)
Let $\theta$ lie in a quadrant, with the reference angle $\theta'$. Then $\sin\theta = \pm\sin\theta'$, $\cos\theta = \pm\cos\theta'$ and $\tan\theta = \pm\tan\theta'$, where each sign is the sign of the function in the quadrant of $\theta$.
:::

::: proof
By @prop:uci-bounds we may take $0^\circ < \theta < 360^\circ$. In the second quadrant $\theta = 180^\circ - \theta'$, in the third $\theta = 180^\circ + \theta'$, and in the fourth $\theta = -\theta' + 360^\circ$, which has the values of $-\theta'$. By @thm:uci-symmetry, in each case the sine and the cosine of $\theta$ are those of $\theta'$ up to the sign. The sign is the sign that the function has in the quadrant of $\theta$, as in @fig:uci-signs. The rule for the tangent follows by division.
:::

So three steps give any value: find the quadrant, find the reference angle, and take the value for the reference angle with the sign of the quadrant.

::: example ex:uci-exact (Exact values)
(a) $\sin 120^\circ$: the angle lies in the second quadrant, the reference angle is $60^\circ$, and the sine is positive there. So $\sin 120^\circ = \sin 60^\circ = \frac{\sqrt3}{2}$.

(b) $\cos 225^\circ$: third quadrant, reference angle $45^\circ$, the cosine is negative. So $\cos 225^\circ = -\frac{\sqrt2}{2}$.

(c) $\tan 300^\circ$: fourth quadrant, reference angle $60^\circ$, the tangent is negative. So $\tan 300^\circ = -\sqrt3$.

(d) $\sin(-750^\circ)$: $-750^\circ + 3 \cdot 360^\circ = 330^\circ$, in the fourth quadrant with the reference angle $30^\circ$. So $\sin(-750^\circ) = -\frac12$.
:::

::: pitfall pit:uci-reference-wrong (The reference angle is measured to the x-axis)
For $\theta = 120^\circ$ the reference angle is $60^\circ$, the angle to the negative $x$-axis, and not $30^\circ$, the angle to the $y$-axis. With $30^\circ$ you would get $\sin 120^\circ = \frac12$, which is wrong. Always measure the reference angle to the $x$-axis.
:::

::: check chk:uci-reference
1. Find the reference angle of $200^\circ$, $-50^\circ$ and $520^\circ$.
2. Find the exact values of $\cos 150^\circ$, $\sin 315^\circ$ and $\tan 240^\circ$.
3. Given $\sin 20^\circ \approx 0.342$, find $\sin 160^\circ$, $\sin 200^\circ$, $\sin(-20^\circ)$ and $\cos 70^\circ$.
:::
