---
title: Bodies of constant width
---

The Reuleaux triangle of @sec:cbod-opening has the width $1$ in each direction.

::: definition def:cbod-constant-width (Body of constant width) {lean="none: Mathlib has no width of a convex body"}
Let $w > 0$. A convex body $K \subseteq \mathbb{R}^n$ is a **body of constant width** $w$ if $w_K(u) = w$ for all $u \in S^{n-1}$.
:::

By @prop:cbod-support-rules, $h_{K - K}(u) = h_K(u) + h_K(-u) = w_K(u)$. So $K$ has constant width $w$ if and only if $h_{K - K} = h_{wB}$, that is $K - K = wB$ by @thm:cbod-support.

The width controls the diameter. Let $x \ne y$ lie in $K$ and $u = (x - y)/|x - y|$. Then $|x - y| = \langle x - y, u \rangle \le h_K(u) + h_K(-u) = w_K(u)$. Conversely $w_K(u) = \langle x - y, u \rangle \le |x - y|$ for $x \in F(K, u)$ and $y \in F(K, -u)$. So
$$ \operatorname{diam} K = \max_{u \in S^{n-1}} w_K(u) , $$ {#eq:cbod-diameter}
and a body of constant width $w$ has the diameter $w$.

## Perimeter

::: definition def:cbod-perimeter (Perimeter) {lean="none: Mathlib has no perimeter of a convex set"}
A convex polygon $P$ is the hull of a finite set $V \subseteq \mathbb{R}^2$. For a unit vector $u$ the face $F(P, u)$ is the hull of the points of $V$ in it. It lies in the line $\langle x, u \rangle = h_P(u)$, so it is a point or a segment. It is a segment only if $u$ is orthogonal to $x - y$ for two different points $x, y \in V$, so for finitely many $u$. The perimeter $\operatorname{per}(P)$ is the sum of the lengths of $F(P, u)$ over these finitely many $u$. The perimeter of a convex body $K \subseteq \mathbb{R}^2$ is the supremum of $\operatorname{per}(P)$ over all convex polygons $P \subseteq K$.
:::

So the perimeter adds the lengths of the edges, and a point has the perimeter $0$. A segment of length $l$ has the perimeter $2l$, since it is its own face for two unit vectors $u$ and $-u$.

::: proposition prop:cbod-perimeter (Perimeter from the support function) {lean="none: Mathlib has no perimeter of a convex set"}
For each convex body $K \subseteq \mathbb{R}^2$,
$$ \operatorname{per}(K) = \int_0^{2\pi} h_K(\theta) \, d\theta = \pi \, w(K) . $$ {#eq:cbod-perimeter}
:::

::: proof
*Step 1: polygons.* Write $u(\theta) = (\cos\theta, \sin\theta)$ and $u^\perp(\theta) = (-\sin\theta, \cos\theta)$, so that $\frac{d}{d\theta} u = u^\perp$ and $\frac{d}{d\theta} u^\perp = -u$. Let $P = \operatorname{conv} V$ with $V$ finite. If $P$ is a point, then $h_P(\theta) = \langle v, u(\theta) \rangle$ for this point $v$, and both sides are $0$. Now let $P$ have more than one point. Let $\theta_1 < \dots < \theta_m$ be the angles in $[0, 2\pi)$ for which $F(P, u(\theta))$ is a segment, and let $l_i > 0$ be its length at $\theta_i$. We use the indices modulo $m$, and put $\theta_0 = \theta_m - 2\pi$, so that $u^\perp(\theta_0) = u^\perp(\theta_m)$.

On an open arc without such angles, $F(P, u(\theta))$ is one point $v(\theta)$ of $V$. The set of the angles with $v(\theta) = v$ is open, because $\langle v, u(\theta) \rangle > \langle x, u(\theta) \rangle$ for the finitely many other $x \in V$ stays true near $\theta$. The arc is connected, so $v(\theta)$ is constant on it. In particular $m \ge 1$: a constant $v(\theta) = v$ for all $\theta$ gives $\langle x - v, u \rangle \le 0$ for all $u$ and all $x \in P$, so $P = \{v\}$. Let $v_i$ be the point for the arc from $\theta_{i-1}$ to $\theta_i$.

At $\theta_i$ the face is a segment $[a, b]$ with $b - a = l_i u^\perp(\theta_i)$. The points of $V$ outside this segment have a smaller product with $u(\theta_i)$, and so also with $u(\theta)$ for $\theta$ near $\theta_i$. The derivative of $\langle x, u(\theta) \rangle$ at $\theta_i$ is $\langle x, u^\perp(\theta_i) \rangle$, and on the segment it is largest at $b$ and least at $a$. So $v_{i+1} = b$ and $v_i = a$, that is $v_{i+1} - v_i = l_i u^\perp(\theta_i)$. For $m = 1$ this would give $l_1 = 0$, so $m \ge 2$. Since $h_P(\theta) = \langle v_i, u(\theta) \rangle$ between $\theta_{i-1}$ and $\theta_i$,
$$ \int_0^{2\pi} h_P \, d\theta = \sum_{i=1}^m \langle v_i, u^\perp(\theta_{i-1}) - u^\perp(\theta_i) \rangle = \sum_{i=1}^m \langle v_{i+1} - v_i, u^\perp(\theta_i) \rangle = \sum_{i=1}^m l_i = \operatorname{per}(P) . $$
In the middle step the term with $u^\perp(\theta_i)$ comes from the indices $i$ and $i + 1$.

*Step 2: the limit.* If $P \subseteq Q$ are convex polygons, then $h_P \le h_Q$ by @prop:cbod-support-rules, so $\operatorname{per}(P) \le \operatorname{per}(Q)$ by Step 1. So the two definitions of the perimeter of a polygon agree, and $\operatorname{per}(K) \le \int_0^{2\pi} h_K \, d\theta$ for each body $K$. By @thm:cbod-polytopes there are convex polygons $P_j \subseteq K$ with $d_H(P_j, K) \to 0$. By @eq:cbod-metric, $h_{P_j} \to h_K$ uniformly, so $\operatorname{per}(K) \ge \int_0^{2\pi} h_{P_j} \, d\theta \to \int_0^{2\pi} h_K \, d\theta$. The last form in @eq:cbod-perimeter is the plane formula for $w(K)$ in @sec:cbod-support.
:::

::: corollary cor:cbod-barbier (Perimeter of a body of constant width) {lean="none: Mathlib has no perimeter of a convex set"}
Each plane body of constant width $w$ has the perimeter $\pi w$.
:::

::: proof
The mean width of the body is $w$, so @eq:cbod-perimeter gives $\operatorname{per}(K) = \pi w$.
:::

::: example ex:cbod-reuleaux-support (The support function of the Reuleaux triangle)
Put the centre of the Reuleaux triangle $R$ of width $1$ at $0$, with the corners $p_k = u(\pi/2 + 2\pi k/3)/\sqrt{3}$ for $k = 1, 2, 3$. Then $R = B(p_1, 1) \cap B(p_2, 1) \cap B(p_3, 1)$ has constant width $1$ (@exr:cbod-reuleaux-polygons with $m = 1$), and
$$ h_R(u) = \begin{cases} \langle p_k, u \rangle & \text{if the angle between } u \text{ and } p_k \text{ is at most } \pi/6, \\ 1 + \langle p_k, u \rangle & \text{if the angle between } u \text{ and } -p_k \text{ is at most } \pi/6. \end{cases} $$
The six arcs of angle $\pi/3$ cover the circle. For the second line, $R \subseteq B(p_k, 1)$ gives $h_R(u) \le 1 + \langle p_k, u \rangle$. Seen from $p_k$, the other two corners lie in the directions $\pm\pi/6$ from $-p_k$, so $p_k + u$ lies on the arc of $R$ about $p_k$, and equality holds. For the first line, $-u$ is within $\pi/6$ of $-p_k$, and $h_R(u) = 1 - h_R(-u) = \langle p_k, u \rangle$, since $R$ has constant width $1$. The integral of $h_R$ over $[0, 2\pi]$ is $\pi$, as @cor:cbod-barbier says. The test `TestReuleauxPerimeter` checks this by numerical integration.
:::

## Complete sets

A set $A \subseteq \mathbb{R}^n$ of diameter $w > 0$ is *complete* if each set $A' \supsetneq A$ has a diameter larger than $w$. Two facts help. For points $x_i, y \in A$ and weights $\lambda_i \ge 0$ with sum $1$, we have $|\sum_i \lambda_i x_i - y| \le \sum_i \lambda_i |x_i - y|$. We use this twice and get $\operatorname{diam} \operatorname{conv} A = \operatorname{diam} A$. Also $\operatorname{diam} \overline{A} = \operatorname{diam} A$.

The proof of the next theorem needs arcs of circles. Let $C$ be a circle with the centre $c$ and the radius $w$ in a plane $E$ of $\mathbb{R}^n$. Let $q \ne q'$ lie on $C$ with $|q - q'| < 2w$. Choose orthonormal vectors $a, b$ parallel to $E$ such that $q = c + wa$ and $q' = c + w(\cos\varphi \, a + \sin\varphi \, b)$ with $0 < \varphi < \pi$. The *short arc* from $q$ to $q'$ is the set of points $c + w(\cos t \, a + \sin t \, b)$ with $0 \le t \le \varphi$.

::: lemma lem:cbod-short-arc (Balls hold short arcs) {lean="none: Mathlib has no arcs of circles"}
Let $q, q'$ and the short arc $\gamma$ be as above. If $x \in \mathbb{R}^n$ has $|x - q| \le w$ and $|x - q'| \le w$, then $\gamma \subseteq B(x, w)$.
:::

::: proof
Put $y(t) = c + w v(t)$ with $v(t) = \cos t \, a + \sin t \, b$. Since $|v(t)| = 1$,
$$ |y(t) - x|^2 = |c - x|^2 + w^2 - 2w \langle x - c, v(t) \rangle . $$
Write $\langle x - c, v(t) \rangle = \rho \cos(t - t_0)$ with $\rho \ge 0$. So $y(t) \in B(x, w)$ if and only if $2w\rho \cos(t - t_0) \ge |c - x|^2$. If $\rho = 0$, then $q = y(0)$ gives $x = c$, and $C \subseteq B(x, w)$. If $\rho > 0$, the condition is $\cos(t - t_0) \ge \kappa$ with $\kappa \ge 0$. We may take $|t_0| \le \pi$. The condition holds at $t = 0$, so $\cos t_0 \ge \kappa \ge 0$ and $|t_0| \le \pi/2$. So $-\pi/2 < \varphi - t_0 < 3\pi/2$. The cosine is negative on $(\pi/2, 3\pi/2)$ and the condition holds at $t = \varphi$, so $\varphi - t_0 \le \pi/2$.

On $[-\pi/2, \pi/2]$ the solutions of $\cos s \ge \kappa$ form an interval, and this interval holds $-t_0$ and $\varphi - t_0$. So it holds $t - t_0$ for all $t \in [0, \varphi]$, and $\gamma \subseteq B(x, w)$.
:::

The proof of part 2 below is drawn in @fig:cbod-arc.

::: figure fig:cbod-arc {fig=g26-cbod-arc width=0.9}
The proof of part 2 of @thm:cbod-complete-width with $w = 1$ and $d = 0.5$. The body lies in the strip, it holds $q$, $p$ and $q'$, and it holds both short arcs from $q$ to $q'$. The lower arc leaves the strip.
:::

::: theorem thm:cbod-complete-width (Constant width and complete sets) {lean="none: Mathlib has no width of a convex body"}
Let $w > 0$.

1. A body of constant width $w$ in $\mathbb{R}^n$ is complete.
2. A complete set of diameter $w$ is a body of constant width $w$.
3. Each set $A \subseteq \mathbb{R}^n$ of diameter $w$ lies in a body of constant width $w$.
:::

::: proof
*Part 1.* Let $K$ have constant width $w$. Then $\operatorname{diam} K = w$ by @eq:cbod-diameter. Let $y \notin K$. By @thm:cvxh-separation there is $u \in S^{n-1}$ with $\langle y, u \rangle > h_K(u)$. For $x \in F(K, -u)$ we get $|y - x| \ge \langle y - x, u \rangle > h_K(u) + h_K(-u) = w$.

*Part 2.* Let $K$ be complete with diameter $w$. The sets $\overline{K}$ and $\operatorname{conv} K$ have the diameter $w$, so they are equal to $K$, and $K$ is a convex body. If $y \in B(x, w)$ for all $x \in K$, then $K \cup \{y\}$ has the diameter $w$. So
$$ K = \bigcap_{x \in K} B(x, w) . $$ {#eq:cbod-ball-intersection}
For $n = 1$, $K$ is an interval of length $w$. Let $n \ge 2$. The width $w_K$ is continuous on $S^{n-1}$, so it has a least value $d$ at some $u$, and $d \le w$ by @eq:cbod-diameter. Suppose that $d < w$.

*The points $p$ and $q$.* We have $h_{dB} \le w_K = h_{K - K}$, so $dB \subseteq K - K$ by @prop:cbod-support-rules. So $du = p - q$ with $p, q \in K$. Then $d = \langle p, u \rangle - \langle q, u \rangle \le h_K(u) + h_K(-u) = d$, so $p \in F(K, u)$ and $q \in F(K, -u)$. We translate $K$ so that $q = 0$. Then $h_K(-u) = 0$ and $h_K(u) = d$, so $K$ lies in the strip $S = \{x : 0 \le \langle x, u \rangle \le d\}$, and $p = du$.

*A partner of $p$.* We show that some $q' \in K$ has $|p - q'| = w$. If not, then $\max_{x \in K} |p - x| = r_0 < w$, since $K$ is compact. Put $y = p + (w - r_0) u$. Each $x \in K$ has $|y - x| \le |p - x| + w - r_0 \le w$, so $y \in K$ by @eq:cbod-ball-intersection. But $\langle y, u \rangle = d + w - r_0 > h_K(u)$, which is false.

*The plane.* If $q' = tu$, then $0 \le t \le d$, since $q' \in S$, and $|p - q'| = d - t < w$. So $u$ and $q'$ are linearly independent, and $E = \operatorname{span}\{u, q'\}$ is the plane through $q = 0$ with the directions $u$ and $q' - q$. Let $s = \langle q', u \rangle \in [0, d]$. From $w^2 = |du - q'|^2 = d^2 - 2ds + |q'|^2$ we get
$$ |q' - wu|^2 = |q'|^2 - 2ws + w^2 = w^2 + (w - d)(w + d - 2s) > w^2 , $$ {#eq:cbod-far}
since $w - d > 0$ and $w + d - 2s \ge w - d > 0$.

*Two arcs in $K$.* Let $r = |q'|$, so $0 < r \le w$. Let $e = q'/r$, and let $f \in E$ be a unit vector orthogonal to $e$. The points $c_\pm = (r/2) e \pm h f$ with $h = \sqrt{w^2 - r^2/4} > 0$ have the distance $w$ from $0$ and from $q'$. Let $\gamma_\pm$ be the short arc from $0$ to $q'$ on the circle in $E$ with the centre $c_\pm$ and the radius $w$. Each $x \in K$ has $|x| \le w$ and $|x - q'| \le w$. So $\gamma_\pm \subseteq B(x, w)$ by @lem:cbod-short-arc, and $\gamma_\pm \subseteq K \subseteq S$ by @eq:cbod-ball-intersection.

*The arcs leave the strip.* In the notation of the lemma, $\gamma_\pm$ is $y(t) = c_\pm + w(-\cos t \, c_\pm / w + \sin t \, \tau)$ for $0 \le t \le \varphi$, with a unit vector $\tau \perp c_\pm$ in $E$, and $\langle q', \tau \rangle = \langle y(\varphi), \tau \rangle = w \sin\varphi > 0$. The unit vectors of $E$ orthogonal to $c_\pm$ are $\pm(he \mp (r/2) f)/w$, so $\tau_\pm = (he \mp (r/2) f)/w$. Since $y(t) \in S$, we have $0 \le \langle y(t), u \rangle / t \to w \langle \tau_\pm, u \rangle$ as $t \downarrow 0$. Write $u = \alpha e + \beta f$ with $\alpha^2 + \beta^2 = 1$. The two inequalities $\langle \tau_\pm, u \rangle \ge 0$ say $h\alpha \ge (r/2)|\beta|$. So $\alpha \ge 0$ and $h^2 \alpha^2 \ge (r^2/4)(1 - \alpha^2)$, that is $w^2 \alpha^2 \ge r^2/4$ and $\alpha \ge r/(2w)$. Then $|q' - wu|^2 = r^2 - 2w\alpha r + w^2 \le w^2$, against @eq:cbod-far. So $d = w$, and $K$ has constant width $w$.

*Part 3.* A body that contains $\operatorname{conv} \overline{A}$ contains $A$, so we may take $A$ to be a convex body. Let $\mathcal{M}$ be the set of convex bodies $M \supseteq A$ with $\operatorname{diam} M = w$.

By @thm:cvxh-jung, $A$ lies in a ball $B(c, R)$ with $R \le w\sqrt{n/(2n + 2)} < w$. Also $w \le 2R$. Let $M_0 = \operatorname{conv}(A \cup B(c, w - R))$. For $a \in A$ and $b \in B(c, w - R)$ we have $|a - b| \le w$, and two points of the ball have a distance at most $2(w - R) \le w$. So $M_0 \in \mathcal{M}$, and $\operatorname{vol}(M_0) > 0$.

Each $M \in \mathcal{M}$ lies in $B(a, w)$ for a fixed $a \in A$. Let $M_j \in \mathcal{M}$ converge to $M$. Each point of $A$ has a distance at most $d_H(M_j, M)$ from $M$, so $A \subseteq M$. Also $|\operatorname{diam} M - \operatorname{diam} M_j| \le 2 d_H(M_j, M)$, so $M \in \mathcal{M}$. By @thm:cbod-blaschke and @prop:cbod-volume the volume has a largest value on $\mathcal{M}$, at some $M^*$ with $\operatorname{vol}(M^*) \ge \operatorname{vol}(M_0) > 0$.

We show that $M^*$ is complete. Let $y \notin M^*$ with $\operatorname{diam}(M^* \cup \{y\}) = w$. Then $M' = \operatorname{conv}(M^* \cup \{y\}) \in \mathcal{M}$. A convex body with no interior point lies in a hyperplane by @prop:cvxh-relative-interior, and it has the volume $0$. So $M^*$ holds a ball $B(z, \varepsilon)$. Choose $\eta > 0$ with $B(y, \eta) \cap M^* = \emptyset$. For small $s > 0$ the ball $(1 - s) y + s B(z, \varepsilon)$ lies in $M'$ and in $B(y, \eta)$. So $\operatorname{vol}(M') > \operatorname{vol}(M^*)$, which is false. By part 2, $M^*$ is a body of constant width $w$, and it contains $A$.
:::

## Sums of many sets

Sums of sets that are not convex are nearly convex. Let $A = \{0, 1\} \subseteq \mathbb{R}$. The sum of $m$ copies of $A$ is $\{0, 1, \dots, m\}$. Divided by $m$, it lies within $1/(2m)$ of each point of $[0, 1] = \operatorname{conv} A$.

::: example ex:cbod-shapley-folkman (The lemma of Shapley and Folkman in the plane)
Let $A_1, \dots, A_m \subseteq \mathbb{R}^2$ be compact sets with diameters at most $D$. The lemma of Shapley and Folkman in the plane says that each $x \in \operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ is a sum $x_1 + \dots + x_m$ with $x_i \in \operatorname{conv} A_i$ for all $i$ and $x_i \in A_i$ for all but at most two $i$. The solution of @exr:cbod-shapley-folkman proves this in $\mathbb{R}^n$, with $n$ in place of two.

Each point of $\operatorname{conv} A_i$ lies within $D$ of each point of $A_i$. We replace the two exceptional $x_i$ by points of $A_i$. So each point of $\operatorname{conv}(A_1 + \dots + A_m) \subseteq \operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ lies within $2D$ of $A_1 + \dots + A_m$. Divided by $m$, the sum lies within $d_H \le 2D/m$ of its hull. The statement in $\mathbb{R}^n$, with at most $n$ exceptional indices, is the **Shapley-Folkman theorem** (@exr:cbod-shapley-folkman).
:::

::: check chk:cbod-width

1. A plane body $K$ has the width $2$ in each direction. Find its perimeter and the body $K - K$.
2. Is the square $[0, 1]^2$ complete? If not, find a larger set with the same diameter.
3. Compute $\int_0^{2\pi} h_K(\theta) \, d\theta$ for $K = [0, 1]^2$, and compare it with the perimeter.
:::
