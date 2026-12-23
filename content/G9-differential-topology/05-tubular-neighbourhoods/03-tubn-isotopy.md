---
title: Isotopy
---

A closed curve of string lies in water. When you move the string, it takes the water near it along, and far away the water stays at rest. This section proves that every smooth motion of a compact submanifold can be extended in this way to a motion of the whole manifold.

## Two kinds of motion

Let $M$ be a manifold without boundary, and let $S$ be a manifold with or without boundary.

::: definition def:tubn-isotopy (Isotopy of embeddings) {lean="none: Mathlib has smooth embeddings as IsSmoothEmbedding, and no isotopies between them"}
An **isotopy of embeddings** of $S$ in $M$ is a smooth map $F \colon S \times J \to M$, where $J$ is an open interval with $[0, 1] \subseteq J$, such that $F_t = F(\cdot, t)$ is a smooth embedding for each $t \in J$. Then $F_0$ and $F_1$ are *isotopic*. Two submanifolds are *isotopic* if they are the images of isotopic embeddings.
:::

The condition has two parts. Each map $F_t$ is an embedding, and $F$ is smooth in both variables together.

If a map $F$ is given for $t \in [0, 1]$ only and is smooth there, then $F(x, h(t))$ with the step $h$ of @lem:pou-step is an isotopy on $S \times \mathbb{R}$ with the same ends. It is constant in $t$ for $t \leq 0$ and for $t \geq 1$. So two isotopies, from $F_0$ to $F_1$ and from $F_1$ to $F_2$, fit together to one from $F_0$ to $F_2$. Hence to be isotopic is an equivalence relation.

::: definition def:tubn-ambient-isotopy (Ambient isotopy) {lean="none: Mathlib has no isotopies between smooth embeddings"}
An **ambient isotopy** of $M$ is a smooth map $\Phi \colon M \times \mathbb{R} \to M$ such that each $\Phi_t$ is a diffeomorphism of $M$ and $\Phi_0$ is the identity. It has *compact support* if there is a compact $K \subseteq M$ with $\Phi_t(y) = y$ for all $t$ and all $y \notin K$. Then we say that its support lies in $K$.
:::

If $\Phi$ is an ambient isotopy and $S \subseteq M$ is a submanifold, then $\Phi_t|_S$ is an isotopy of embeddings. The question is whether each isotopy has this form. Ambient isotopies compose: with $\Phi$ and $\Psi$, also $\Psi_t \circ \Phi_t$ is one, and it ends at $\Psi_1 \circ \Phi_1$.

## Flows that depend on the time

We find ambient isotopies as flows of fields that change with the time. For later use we allow a boundary.

::: lemma lem:tubn-time-flow (Fields with compact support) {lean="none: Mathlib has local flows of time dependent fields on vector spaces, and no global statement for manifolds"}
Let $X$ be a manifold with or without boundary, and let $K \subseteq X$ be compact. For each $t \in \mathbb{R}$ let $V_t$ be a vector field on $X$ that is zero outside $K$ and tangent to $\partial X$ at the points of $\partial X$, and let $V_t(x)$ be smooth in $(x, t)$. Then there is a unique map $\Phi \colon X \times \mathbb{R} \to X$ with
$$ \Phi_0(x) = x , \qquad \frac{\partial}{\partial t} \Phi_t(x) = V_t(\Phi_t(x)) . $$ {#eq:tubn-time-flow}
It is smooth, each $\Phi_t$ is a diffeomorphism of $X$ that maps $\partial X$ onto $\partial X$, and $\Phi_t(x) = x$ for $x \notin K$.
:::

::: proof
On $Y = X \times \mathbb{R}$ consider the field $(V_t(x), \partial/\partial t)$, which does not change with the time and is tangent to $\partial Y = \partial X \times \mathbb{R}$.

*Local curves.* At a point of $Y$ outside of $\partial Y$ there are integral curves for a short time, and they depend smoothly on the starting point (@thm:vff-fundamental-flows). At a point of $\partial Y$ take a chart to a half-space, and extend the field smoothly to an open set of $\mathbb{R}^{n + 1}$. The extended field is tangent to the boundary of the half-space, so it has integral curves inside this boundary. Integral curves are unique. So a curve that starts in the open half-space does not reach the boundary, and a curve that starts in the boundary stays there. Hence the curves of the extended field that start in the half-space stay in it for a short time, and they are smooth in the starting point.

*All times.* Let $T > 0$. As in @lem:vff-uniform-time, the compact set $K \times [-T, T]$ has an $\varepsilon > 0$ such that the curve through each of its points exists for $|s| < \varepsilon$. For $x \notin K$ the curve through $(x, t)$ is $(x, t + s)$ for all $s$. So every point of $X \times [-T, T]$ has a curve for $|s| < \varepsilon$. A maximal curve has the time as its second component. If it had a finite end, choose $T$ larger than the absolute value of the time there. A point of the curve less than $\varepsilon$ before the end gives a longer curve, a contradiction. So the curves exist for all times, and the flow $\theta_s$ on $Y$ is smooth as a composite of flows for short times.

Now $\theta_t(x, 0) = (\Phi_t(x), t)$ defines $\Phi$, and @eq:tubn-time-flow is the equation of the integral curves. The inverse of $\Phi_t$ is the first component of $x \mapsto \theta_{-t}(x, t)$, which is smooth. Curves that start in $\partial Y$ stay in $\partial Y$, for positive and negative times.
:::

Each ambient isotopy with compact support arises in this way, from the field $V_t(y) = \frac{\partial}{\partial t}\Phi_t(x)$ with $x = \Phi_t^{-1}(y)$.

## The extension theorem

An isotopy $F$ of $S$ gives a velocity $\partial F/\partial t$ at the points of the moving submanifold, and nowhere else. The *track* of $F$ is the image of $\widehat{F}(x, t) = (F(x, t), t)$ in $M \times J$. In the track the submanifolds of different times are disjoint, although in $M$ they may meet. So the velocity is a well defined function on the track. We extend it.

::: lemma lem:tubn-extend (Extending functions from an injective immersion) {lean="none: Mathlib has the partitions of unity that the proof uses, and no statement in this form"}
Let $P$ be a manifold with or without boundary, $Q$ a manifold without boundary, $i \colon P \to Q$ an injective immersion, and $C \subseteq P$ a compact set. Let $g \colon P \to \mathbb{R}^K$ be smooth. There is a smooth $G \colon Q \to \mathbb{R}^K$ with compact support and $G(i(p)) = g(p)$ for all $p \in C$.
:::

::: proof
Let $p \in C$. Take a chart around $p$, with values in a half-space if $p \in \partial P$. In it the maps $i$ and $g$ extend smoothly to an open set of $\mathbb{R}^m$, and the extended $i$ is still an immersion near $p$. By @cor:sie-local-forms there is a smooth map $r$ from an open neighbourhood $Q'$ of $i(p)$ to this open set with $r(i(p')) = p'$ for all $p'$ in a neighbourhood $P_p$ of $p$ in $P$. Let $G_p = g \circ r$ on $Q'$. Since $i$ is injective, the compact set $i(C \setminus P_p)$ does not contain $i(p)$. So $Q_p = Q' \setminus i(C \setminus P_p)$ is an open neighbourhood of $i(p)$, and $G_p(i(p')) = g(p')$ for all $p' \in C$ with $i(p') \in Q_p$.

The sets $Q_p$ and $Q \setminus i(C)$ cover $Q$. With a subordinate partition of unity $(\psi_p)$, $\psi$ put $G = \sum_p \psi_p G_p$. At a point $i(p')$ with $p' \in C$ all functions $G_p$ that occur have the value $g(p')$, and $\psi = 0$. So $G(i(p')) = g(p')$. Multiply $G$ by a smooth function with compact support that is $1$ on $i(C)$.
:::

::: theorem thm:tubn-isotopy-extension (Isotopy extension theorem) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $M$ be a manifold without boundary, $S$ a compact manifold with or without boundary, of any dimension up to $\dim M$, and $F \colon S \times J \to M$ an isotopy of embeddings.

1. There is an ambient isotopy $\Phi$ of $M$ with compact support such that $\Phi_t \circ F_0 = F_t$ for all $t \in [0, 1]$.
2. If $U \subseteq M$ is open and $F_t(S) \subseteq U$ for all $t \in [0, 1]$, then the support of $\Phi$ can be chosen in $U$.
3. Let $A \subseteq M$ be closed and $O \supseteq A$ open. Suppose that for each $x \in S$ either $F_t(x)$ is the same point for all $t \in J$, or $F_t(x) \notin O$ for all $t \in J$. Then $\Phi$ can be chosen with $\Phi_t(y) = y$ for all $t$ and all $y$ in a neighbourhood of $A$.
:::

This is the **isotopy extension theorem**. @fig:tubn-isotopy shows a closed curve that moves, and the field that we build.

::: figure fig:tubn-isotopy {fig=g9-tubn-isotopy width=1.0}
An isotopy of a circle in the plane. (a) The positions $F_t(S)$ for five values of $t$. (b) At one time the curve has the velocity $\partial F/\partial t$ along itself. (c) The field $V_t$ extends this velocity. It is zero outside the dashed curve, and its flow carries the whole plane along.
:::

::: proof
*Part 1.* Let $M \subseteq \mathbb{R}^K$. The map $\widehat{F}(x, t) = (F(x, t), t)$ from $S \times J$ to $M \times J$ is injective. It is an immersion: a vector $(u, a)$ in the kernel of its differential has $a = 0$, then $d(F_t)(u) = \mathbf{0}$, so $u = \mathbf{0}$. Apply @lem:tubn-extend to $\widehat{F}$, the compact set $S \times [0, 1]$ and the function $\partial F/\partial t$ with values in $\mathbb{R}^K$. We get a smooth $G \colon M \times J \to \mathbb{R}^K$ with compact support, and we extend it by $\mathbf{0}$ to $M \times \mathbb{R}$. Let $V_t(y)$ be the orthogonal projection of $G(y, t)$ to $T_yM$. This is a smooth field that is zero outside $K \times \mathbb{R}$ for a compact $K \subseteq M$, and
$$ V_t(F_t(x)) = \frac{\partial F}{\partial t}(x, t) \qquad \text{for } x \in S , \ 0 \leq t \leq 1 , $$ {#eq:tubn-track-field}
since this velocity is a tangent vector of $M$ already. Let $\Phi$ be the flow of @lem:tubn-time-flow. For $x \in S$ the curves $\Phi_t(F_0(x))$ and $F_t(x)$ both solve @eq:tubn-time-flow for $0 \leq t \leq 1$, with the same start. So they are equal.

*Part 2.* The set of the $t \in J$ with $F_t(S) \subseteq U$ is open, since $S$ is compact. So $F$ is an isotopy in the manifold $U$ after $J$ is made smaller. Part 1 in $U$ gives an ambient isotopy of $U$ with compact support, and we extend it by the identity.

*Part 3.* Choose a smooth $\chi \colon M \to [0, 1]$ that is $0$ in a neighbourhood of $A$ and $1$ outside $O$. The field $\chi V_t$ still satisfies @eq:tubn-track-field. If $F_t(x) \notin O$, then $\chi = 1$ there, and if $F_t(x)$ does not move, then both sides are $\mathbf{0}$. The flow of $\chi V_t$ is constant where $\chi = 0$.
:::

The theorem includes the case $\dim S = \dim M$, for example a closed ball that moves in $M$. Parts 2 and 3 can be used together. If $M$ is the inside of a manifold $X$ with boundary, then $\Phi$ extends to $X$ by the identity.

::: corollary cor:tubn-complements (Complements) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $S_0$ and $S_1$ be isotopic compact submanifolds of $M$, with or without boundary. There is a diffeomorphism of $M$ with compact support that maps $S_0$ onto $S_1$. In particular $M \setminus S_0$ and $M \setminus S_1$ are diffeomorphic.
:::

So an invariant of the complement, for example its [[fundamental-group|fundamental group]], can prove that two submanifolds are not isotopic.

::: example ex:tubn-two-knots (The circle and the trefoil)
The complement of a round circle in $\mathbb{R}^3$ has the group $\mathbb{Z}$ (@prop:svk-circle-complement). The complement of a trefoil has the group $\langle x, y \mid x^2 = y^3 \rangle$ (@prop:svk-trefoil), which is not abelian (@ex:svk-amalgam-23). So no isotopy leads from the circle to the trefoil. Both curves are images of $S^1$, and the two embeddings are homotopic, since every map to $\mathbb{R}^3$ is homotopic to a constant map.
:::

## Two ways to cheat

Both hypotheses are necessary: $S$ is compact, and $F$ is smooth in both variables. For the examples we need a *long knot*, a smooth embedding $k \colon \mathbb{R} \to \mathbb{R}^3$ with $k(u) = (u, 0, 0)$ for $|u| \geq 1$ and $|k(u)| \leq 1$ for $|u| \leq 1$, whose complement has the group of the trefoil.

Such a $k$ exists. Take a trefoil in $\mathbb{R}^3$, and replace a short arc around one of its points $p$ by a piece of the tangent line there. If the arc is short enough, this changes the curve and its derivative by little, and by @thm:trnv-stability all curves on the straight way from the old to the new one are embeddings. So the new curve is isotopic to the trefoil, and its complement in $S^3 = \mathbb{R}^3 \cup \{\infty\}$ has the same group. The inversion $x \mapsto p + (x - p)/|x - p|^2$ is a diffeomorphism of $S^3$ that exchanges $p$ and $\infty$. It sends the curve to a curve through $\infty$ that is a straight line outside a ball. After a similarity and a new parameter this is $k$ in $\mathbb{R}^3$, and
$$ \mathbb{R}^3 \setminus k(\mathbb{R}) = S^3 \setminus (k(\mathbb{R}) \cup \{\infty\}) . $$ {#eq:tubn-long-knot}

::: example ex:tubn-long-knot (A knot that runs away)
For $t > 0$ let $F_t(u) = k(u - \tfrac1t) + (\tfrac1t, 0, 0)$, and let $F_t(u) = (u, 0, 0)$ for $t \leq 0$. For $t > 0$ the image is the long knot, with its knotted part around the point $(\tfrac1t, 0, 0)$. Near a point $(u_0, 0) \in \mathbb{R} \times \mathbb{R}$ the knotted part is far away for small $t$: if $|u| \leq |u_0| + 1$ and $\tfrac1t > |u_0| + 2$, then $F_t(u) = (u, 0, 0)$. So $F$ is smooth on $\mathbb{R} \times \mathbb{R}$, and each $F_t$ is an embedding with a closed image. This is an isotopy from the straight line to the long knot.

The complement of the line has the group $\mathbb{Z}$, since $\mathbb{R}^3$ without the $x$-axis is the product of a line and a plane without a point. The complement of $k(\mathbb{R})$ has a group that is not abelian. So no diffeomorphism of $\mathbb{R}^3$ maps one image onto the other, and no ambient isotopy carries $F_0$ to $F_1$. The theorem does not apply, since $S = \mathbb{R}$ is not compact. The velocity of the points of the track grows without a bound as $t \to 0$.
:::

::: example ex:tubn-pulled-knot (A knot that is pulled tight)
Now let $G_t(u) = t \, k(u/t)$ for $0 < t \leq 1$, and let $G_0(u) = (u, 0, 0)$. The knotted part lies in the ball of radius $t$ around $\mathbf{0}$, as in @fig:tubn-shrink. Since $|G_t(u) - (u, 0, 0)| \leq 2t$, the map $G$ is continuous on $\mathbb{R} \times [0, 1]$. Each $G_t$ is a smooth embedding. Outside the unit ball nothing moves, so we can add the point $\infty$ and get a family of embeddings of the circle in $S^3$. At $t = 1$ it is a trefoil, and at $t = 0$ it is a great circle. No diffeomorphism of $S^3$ maps one to the other, since the groups of the complements differ.

So a continuous family of smooth embeddings of a compact $S$ need not be an isotopy. What fails is the smoothness of $G$ in both variables at $(0, 0)$. The derivative $\partial G_t/\partial u = k'(u/t)$ takes for each $t > 0$ every value that $k'$ has. So it has no limit at $(0, 0)$.
:::

::: figure fig:tubn-shrink {fig=g9-tubn-shrink width=1.0}
A knot is pulled into a point. The curve $G_t$ is a scaled copy of the long knot, for $t = 1$, $t = 1/2$, $t = 1/4$ and $t = 0$. Each curve is smooth, and the straight line at the end is smooth too. The circle has the radius $t$.
:::

In dimension $2$ the picture hides this. A curve in the plane that shrinks its wiggle in the same way ends as a line too, but there the two curves are isotopic by another motion.

::: check chk:tubn-isotopy
1. Let $F_t(x) = x + t(y - x)$ move a point $x$ of $\mathbb{R}^n$ to $y$. Which field on $\mathbb{R}^n$ does part 1 of @thm:tubn-isotopy-extension extend, and from where?
2. Why can the points $F_0(x)$ and $F_1(x')$ be equal for $x \neq x'$ without a contradiction to the uniqueness of the velocity?
3. Two disjoint circles in $\mathbb{R}^3$ have the linking number $1$. Another pair has the linking number $0$. Is there an isotopy of $S^1 \sqcup S^1$ from one pair to the other?
4. In @ex:tubn-long-knot, what is the velocity $\partial F/\partial t$ at the point in the middle of the knotted part?
:::
