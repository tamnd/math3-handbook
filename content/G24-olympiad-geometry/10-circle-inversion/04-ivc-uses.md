---
title: First uses
---

An inversion at one of four points turns Ptolemy's inequality into the triangle inequality. An inversion at a limit point answers the opening question.

## Ptolemy's inequality in one line

::: proposition prop:ivc-ptolemy (Ptolemy's inequality by inversion) {lean="none: G24 writes no Lean; Mathlib proves the inequality in the same way as EuclideanGeometry.mul_dist_le_mul_dist_add_mul_dist in Mathlib/Geometry/Euclidean/Inversion/Basic.lean"}
For any four points $A$, $B$, $C$, $D$ of the plane, equal or not, @eq:lgt-ptolemy holds. If $D$ differs from $A$, $B$ and $C$, take the inversion with the centre $D$ and $k = 1$. Then equality holds exactly when $B'$ is on the segment $A'C'$.
:::

::: proof
If $D = A$, both sides of @eq:lgt-ptolemy are $\lvert AB \rvert \lvert CA \rvert$. If $D = C$, both sides are $\lvert BC \rvert \lvert CA \rvert$. If $D = B$, the right side is $0$. Now let $D$ differ from $A$, $B$ and $C$. By @eq:ivc-distance with $k = 1$, we have $\lvert X'Y' \rvert = \lvert XY \rvert / (\lvert DX \rvert \lvert DY \rvert)$ for $X, Y \in \{A, B, C\}$. By @thm:iso-triangle-inequality and the remark after it, $\lvert A'C' \rvert \le \lvert A'B' \rvert + \lvert B'C' \rvert$ for any three points, with equality exactly when $B'$ is on the segment $A'C'$. So
$$ \frac{\lvert AC \rvert}{\lvert DA \rvert \lvert DC \rvert} \le \frac{\lvert AB \rvert}{\lvert DA \rvert \lvert DB \rvert} + \frac{\lvert BC \rvert}{\lvert DB \rvert \lvert DC \rvert} , $$
with the same case of equality. Multiply by $\lvert DA \rvert \lvert DB \rvert \lvert DC \rvert > 0$. The result is $\lvert AC \rvert \lvert BD \rvert \le \lvert AB \rvert \lvert CD \rvert + \lvert BC \rvert \lvert DA \rvert$, which is @eq:lgt-ptolemy.
:::

Unlike @thm:lgt-ptolemy, the proposition allows equal points, and its proof works in space too. When equality holds, $A'$, $B'$, $C'$ lie on a line, so by @thm:ivc-line-circle (a) and (b) the four points lie on a line or a circle. @thm:lgt-ptolemy tells which orders give equality.

## Steiner's chain

Let $\omega_1$ and $\omega_2$ have the centres $O_1$, $O_2$ and the radii $r_1$, $r_2$. We say that $\omega_2$ lies *inside* $\omega_1$ when $\lvert O_1 O_2 \rvert < r_1 - r_2$. Then each point $X$ on or inside $\omega_2$ has $\lvert O_1 X \rvert \le \lvert O_1 O_2 \rvert + r_2 < r_1$, so it is inside $\omega_1$.

::: definition def:ivc-steiner-chain (A chain of circles) {lean="none: G24 writes no Lean; the definition uses the two kinds of touching of prop:hmt-tangent-circles"}
Let $\omega_2$ lie inside $\omega_1$, and let $n \ge 3$. A *chain* of $n$ circles for $\omega_1$ and $\omega_2$ is a list $\gamma_1, \dots, \gamma_n$ of different circles with two properties. Each $\gamma_i$ touches $\omega_1$ from inside and $\omega_2$ from outside. For $i < n$, the circles $\gamma_i$ and $\gamma_{i+1}$ touch from outside. The chain *closes* when also $\gamma_n$ and $\gamma_1$ touch from outside.
:::

Two circles with the centres $P_1 \ne P_2$ and the radii $\rho_1 \le \rho_2$ touch from outside when $\lvert P_1 P_2 \rvert = \rho_1 + \rho_2$, and from inside when $\lvert P_1 P_2 \rvert = \rho_2 - \rho_1$ (@prop:hmt-tangent-circles). Conversely, each equation makes the circles touch. A common point is on the line $P_1 P_2$ by the case of equality in the triangle inequality, and a ruler on this line leaves one point.

Let $D_i$ be the set of the points inside the circle with the centre $P_i$. If $\lvert P_1 P_2 \rvert = \rho_1 + \rho_2$, no point $X$ is in $D_1$ and $D_2$, as $\lvert P_1 P_2 \rvert \le \lvert P_1 X \rvert + \lvert X P_2 \rvert$. If $\lvert P_1 P_2 \rvert = \rho_2 - \rho_1$, then $D_1 \subseteq D_2$, as $\lvert P_2 X \rvert \le \lvert P_2 P_1 \rvert + \lvert P_1 X \rvert$. So touching circles touch from outside exactly when $D_1 \cap D_2$ is empty, and the first touches the second from inside exactly when $D_1 \subseteq D_2$.

::: theorem thm:ivc-steiner (Steiner's chain theorem) {lean="none: G24 writes no Lean; the proof inverts at a limit point and then turns the ring"}
Let $\omega_2$ lie inside $\omega_1$. Suppose that one chain of $n$ circles for $\omega_1$ and $\omega_2$ closes. Then every chain of $n$ circles for them closes. Every circle that touches $\omega_1$ from inside and $\omega_2$ from outside is the first circle of a chain of $n$ circles that closes.
:::

::: proof
*Two circles with one centre.* Let $\omega_1$ and $\omega_2$ have one centre $O$ and the radii $R > r$. A circle $\gamma$ with the centre $P$ and the radius $\rho$ touches $\omega_1$ from inside and $\omega_2$ from outside exactly when $\lvert OP \rvert = R - \rho$ and $\lvert OP \rvert = r + \rho$. So $\rho = (R - r)/2$, and $P$ is on the circle with the centre $O$ and the radius $d = (R + r)/2$. Let $\alpha$ be the angle with $0^\circ < \alpha < 90^\circ$ and $\sin \alpha = \rho/d = (R - r)/(R + r)$.

Let two such circles have the centres $P_1 \ne P_2$, and put $\theta = \angle P_1 O P_2$. The midpoint $T$ of $P_1 P_2$ has $OT \perp P_1 P_2$ and $\angle P_1 O T = \theta/2$ by @prop:iso-apex-line, so $\lvert P_1 P_2 \rvert = 2d \sin(\theta/2)$ (@fig:ivc-steiner). This also holds for $\theta = 180^\circ$, and it grows with $\theta$. So the two circles touch exactly when $\theta = 2\alpha$, and then from outside. They cannot touch from inside, as their radii are equal.

Write $P_i = O + d\,\mathbf{e}(\theta_i)$ for the centre of $\gamma_i$, with $\mathbf{e}$ as in @sec:lgt-isogonal and with angles up to multiples of $360^\circ$. Replace each $\theta_i$ by $-\theta_i$ if needed, so that $\theta_2 = \theta_1 + 2\alpha$. Suppose that $\theta_j = \theta_1 + 2(j - 1)\alpha$ for $j = i - 1$ and $j = i$, where $2 \le i < n$. Then $\theta_{i+1} = \theta_i \pm 2\alpha$, and the sign minus would give $\gamma_{i+1} = \gamma_{i-1}$. So $\theta_i = \theta_1 + 2(i - 1)\alpha$ for all $i$. The circles are different exactly when $2j\alpha$ is not a multiple of $360^\circ$ for $0 < j < n$. The chain closes when $\theta_1 = \theta_n \pm 2\alpha$. The sign minus would give $\gamma_{n-1} = \gamma_1$, so the chain closes exactly when $2n\alpha$ is a multiple of $360^\circ$.

Both conditions depend on $\alpha$ and $n$ only, not on $\theta_1$. So if one chain of $n$ circles closes, every list with $\theta_i = \theta_1 + 2(i - 1)\alpha$ is a chain that closes, for each $\theta_1$. This proves the theorem in this case.

*The general case.* Let $O_1 \ne O_2$. The circles have no common point, by the remark before the definition, so @thm:ivc-concentric applies. By @prop:rax-limit-points (d), as in its proof, one limit point is inside $\omega_2$. It is also inside $\omega_1$, so the other limit point $L$ is not inside $\omega_1$. By @thm:ivc-concentric, $L$ is not on $\omega_1$, so $\lvert O_1 L \rvert > r_1$. Invert at $L$ with any radius. Then $\omega_1'$ and $\omega_2'$ are circles with one centre.

Let $\gamma$, with the centre $P$ and the radius $\rho$, touch $\omega_1$ from inside. Then $\lvert PL \rvert \ge \lvert O_1 L \rvert - \lvert O_1 P \rvert > r_1 - (r_1 - \rho) = \rho$, so $L$ is outside $\gamma$. In the same way $L$ is outside $\omega_2$. For a circle $\kappa$ with $L$ outside it, @thm:ivc-line-circle (d) gives $\kappa' = h(\kappa)$, where $h$ has the centre $L$ and a factor $\lambda$. So $\operatorname{pow}(L, \kappa') = \lambda^2 \operatorname{pow}(L, \kappa) > 0$. With @eq:ivc-power, the inversion takes the inside points of $\kappa$ onto the inside points of $\kappa'$.

So it keeps the two relations of inside points above. It keeps touching at points other than $L$, by @prop:ivc-tangent (a), and so it keeps each kind of touching. Each point of $\omega_2'$ is inside $\omega_1'$, so $\omega_2'$ lies inside $\omega_1'$. Also $L$ is outside $\omega_1'$, so all this holds for the way back too. So $\gamma_1, \dots, \gamma_n$ is a chain for $\omega_1$ and $\omega_2$ exactly when $\gamma_1', \dots, \gamma_n'$ is a chain for $\omega_1'$ and $\omega_2'$, and the same holds for closing. The first case for $\omega_1'$ and $\omega_2'$ now gives the theorem.
:::

::: figure fig:ivc-steiner {fig=g24-ivc-steiner width=0.45}
The ring of @fig:ivc-opening after the inversion, with $R = 3$ and $r = 1$. The centres $P_1$ and $P_2$ of two neighbours make the angle $2\alpha$ at $O$, and the right triangle $OTP_1$ gives $\sin\alpha = \rho/d = 1/2$.
:::

Write $2n\alpha = 360^\circ \cdot m$. Then the chain goes $m$ times round $O$, and $\alpha < 90^\circ$ gives $n \ge 2m + 1$. A chain that goes once round closes exactly when $\sin(180^\circ/n) = (R - r)/(R + r)$. In @fig:ivc-steiner, $\alpha = 30^\circ$ and $n = 6$. This answers the opening question: the chain of @fig:ivc-opening closes after six circles for each first circle.

::: check chk:ivc-uses
1. Let $D = (0, 0)$, $A = (1, 0)$, $B = (1, 1)$ and $C = (0, 1)$. Compute both sides of @eq:lgt-ptolemy, and find $A'$, $B'$, $C'$ for the inversion at $D$ with $k = 1$.
2. Where does the proof of @prop:ivc-ptolemy use that $D$ differs from $A$, $B$ and $C$?
3. Two circles with one centre have the radii $R = 3$ and $r = 1$. Find $\rho$, $d$ and $\alpha$ in the proof of @thm:ivc-steiner.
4. Suppose that $\alpha = 72^\circ$. How many circles has a chain that closes, and how many times does it go round $O$?
:::
