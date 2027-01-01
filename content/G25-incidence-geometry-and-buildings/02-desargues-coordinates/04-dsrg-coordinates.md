---
title: A division ring from a plane
---

The real plane has coordinates because someone chose axes and a unit. But where do the numbers come from, if you have only points and lines? This section finds them in the translations. A translation can be added to another one. A number is what stretches all translations at once and keeps their directions.

Let $l$ be a line of a plane $\Pi$. We think of $l$ as the line at infinity. Let $T$ be the group of all elations with the axis $l$, with the identity. This is the group $E$ of @thm:plax-elation-group. For a point $C$ of $l$ let $T_C = \Gamma(C, l)$. We write $T$ additively: $\tau + \sigma$ is the product $\tau \sigma$, and $0$ is the identity. @fig:dsrg-translation shows a sum of two translations.

::: lemma lem:dsrg-translations (The group of the translations) {lean="none: this library has not stated it yet"}
Let $\Pi$ be $(C, l)$-transitive for each point $C$ of $l$.

1. For any two points $P$ and $P'$ that are not on $l$ there is exactly one $\tau \in T$ with $\tau(P) = P'$.
2. $T$ is abelian. Each $\tau \ne 0$ lies in exactly one of the subgroups $T_C$.
3. If $C \ne C'$, then $T = T_C \oplus T_{C'}$.
:::

::: proof
*Part 1.* For $P = P'$ take $\tau = 0$. Otherwise let $C = PP' \cap l$. The plane is $(C, l)$-transitive, so some $\tau \in T_C$ has $\tau(P) = P'$. Let $\sigma \in T$ also map $P$ to $P'$. Then $\sigma^{-1} \tau$ fixes the points of $l$ and the point $P$. An elation has no fixed point off its axis, by @thm:plax-axis-centre. So $\sigma^{-1} \tau = 1$.

*Part 2.* An elation has exactly one centre, and this is the second claim. Each $T_C$ has an element $\ne 0$, because a line $m \ne l$ through $C$ has two points off $l$. So there are elations with different centres, and $T$ is abelian by @thm:plax-elation-group.

*Part 3.* By part 2 the groups $T_C$ and $T_{C'}$ have only $0$ in common. Let $\tau \in T$. Take a point $O$ off $l$, and let $P = \tau(O)$. The lines $OC$ and $PC'$ are different, since a line with $C$ and $C'$ is $l$. Let $Q$ be their common point. It is not on $l$, since otherwise it is $C$ and $C'$. By part 1 there are $\tau_1, \tau_2 \in T$ with $\tau_1(O) = Q$ and $\tau_2(Q) = P$. The first is $0$ or has the centre $OQ \cap l = C$, and the second is $0$ or has the centre $C'$. Now $\tau_2 + \tau_1$ maps $O$ to $P$, so it is $\tau$.
:::

::: figure fig:dsrg-translation {fig=g25-dsrg-translation width=0.7}
Two translations $\tau \in T_C$ and $\sigma \in T_{C'}$, drawn from the point $O$. The line $l$ is at infinity, so the lines through $C$ are parallel, and so are the lines through $C'$. Both orders lead from $O$ to the same point, and $\tau + \sigma$ has a third centre.
:::

An endomorphism of the abelian group $T$ is a map $\kappa$ with $\kappa(\tau + \sigma) = \kappa(\tau) + \kappa(\sigma)$. The endomorphisms form a ring with the product $\kappa \lambda = \kappa \circ \lambda$, by @def:lmod-endomorphism-ring for the ring $\mathbb{Z}$.

::: definition def:dsrg-kernel (Kernel of the translations) {lean="none: Mathlib has no translation groups of a plane; the tie waits for Math3/G25/Ch02DesarguesCoordinates.lean"}
Let $\Pi$ be $(C, l)$-transitive for each point $C$ of $l$. The **kernel of the translation group** $T$ is the set $K$ of all endomorphisms $\kappa$ of $T$ with $\kappa(T_C) \subseteq T_C$ for each point $C$ of $l$.
:::

::: lemma lem:dsrg-kernel (The kernel is a division ring) {lean="none: this library has not stated it yet"}
$K$ is a division ring.
:::

::: proof
Sums, differences and products of elements of $K$ are in $K$, and so is the identity map. So $K$ is a ring with $1 \ne 0$. Let $\kappa \in K$ with $\kappa \ne 0$.

*$\kappa$ is injective.* Suppose that $\kappa(\tau) = 0$ for some $\tau \in T_C$ with $\tau \ne 0$. Let $C' \ne C$ and $\sigma \in T_{C'}$ with $\sigma \ne 0$. Then $\tau + \sigma$ is not $0$ and has a centre $G$. We have $G \ne C'$, since otherwise $\tau \in T_{C'}$. Now $\kappa(\sigma) = \kappa(\tau + \sigma)$ is in $T_{C'}$ and in $T_G$, so it is $0$. So $\kappa$ is $0$ on $T_{C'}$ for each $C' \ne C$. The line $l$ has at least three points, so there are two such points $C'$ and $C''$, and $T = T_{C'} \oplus T_{C''}$. So $\kappa = 0$, which is a contradiction.

*$\kappa$ is onto.* Let $\sigma \in T_C$ with $\sigma \ne 0$. We look for $\tau \in T_C$ with $\kappa(\tau) = \sigma$. Take a point $C' \ne C$ of $l$ and $\rho \in T_{C'}$ with $\rho \ne 0$. Then $\kappa(\rho)$ is in $T_{C'}$, and it is not $0$. So $\kappa(\rho) - \sigma$ is not $0$, and it has a centre $G \ne C$. By @lem:dsrg-translations we can write $\rho = \gamma + \tau$ with $\gamma \in T_G$ and $\tau \in T_C$. Then
$$ \kappa(\gamma) + \kappa(\tau) = \kappa(\rho) = (\kappa(\rho) - \sigma) + \sigma . $$ {#eq:dsrg-onto}
On both sides the first term is in $T_G$ and the second is in $T_C$. The sum $T_G \oplus T_C$ is direct, so $\kappa(\tau) = \sigma$.

So $\kappa$ is bijective. Its inverse is an endomorphism of $T$, and the last step shows that it maps $T_C$ into $T_C$. So $\kappa^{-1} \in K$.
:::

The lemma needs only elations. With homologies we find out how large $K$ is. Let $O$ be a point off $l$, and $\delta \in \Gamma(O, l)$. For $\tau \in T_C$ the collineation $\delta \tau \delta^{-1}$ has the axis $\delta(l) = l$ and the centre $\delta(C) = C$, or it is $1$. So $\tau \mapsto \delta \tau \delta^{-1}$ is an element of $K$. We write it as $\kappa_\delta$.

::: theorem thm:dsrg-coordinates (Coordinates from the theorem of Desargues) {lean="none: this library has not stated it yet"}
1. Let $\Pi$ be $(C, l)$-transitive for each point $C$ of a line $l$, and also $(O, l)$-transitive for one point $O$ that is not on $l$. Let $K$ be the kernel of $T$ and $D = K^{\mathrm{op}}$. Then $\Pi$ is isomorphic to $\mathbf{P}^2(D)$, such that $l$ becomes the line $z = 0$ and $O$ becomes $[0 : 0 : 1]$.
2. A projective plane is Desarguesian if and only if it is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$.
3. If $\mathbf{P}^2(D)$ and $\mathbf{P}^2(D')$ are isomorphic, then $D$ and $D'$ are isomorphic.
:::

Part 2 is the **coordinatization theorem** for Desarguesian planes. The plan:

1. The homologies with centre $O$ show that each $T_C$ has dimension $1$ over $K$. So $T$ has dimension $2$.
2. A point $\tau(O)$ off $l$ becomes the vector $(\tau, 1)$, and a point $C$ of $l$ becomes the subspace $T_C$.
3. A line through $C$ becomes the span of $T_C$ and one vector $(\tau, 1)$.
4. The kernel of $\mathbf{P}^2(D)$ is $D^{\mathrm{op}}$, for each line. This gives $D$ back.

::: proof
*Part 1, the dimensions.* $T$ is a left vector space over $K$ with $\kappa \cdot \tau = \kappa(\tau)$, and each $T_C$ is a subspace. Let $\tau, \tau' \in T_C$ be different from $0$. The points $P = \tau(O)$ and $P' = \tau'(O)$ are on the line $OC$. They are not $O$, and they are not on $l$. So some $\delta \in \Gamma(O, l)$ has $\delta(P) = P'$. Then
$$ \delta \tau \delta^{-1} (O) = \delta \tau (O) = \delta(P) = P' = \tau'(O) . $$ {#eq:dsrg-conjugate}
By part 1 of @lem:dsrg-translations $\delta \tau \delta^{-1} = \tau'$. So $\tau' = \kappa_\delta \tau$. This shows that $T_C$ has dimension $1$ over $K$. By @lem:dsrg-translations $T$ has dimension $2$.

*Part 1, the points.* We read $T$ as a right space over $D = K^{\mathrm{op}}$, with $\tau \lambda = \lambda(\tau)$ for $\lambda \in K$. Let $V = T \oplus D$, a right space over $D$ of dimension $3$. We define a map $f$ from the points of $\Pi$ to the subspaces of dimension $1$ of $V$. For a point $\tau(O)$ off $l$ let $f(\tau(O))$ be the span of $(\tau, 1)$. For a point $C$ of $l$ let $f(C) = T_C \oplus 0$. The map $f$ is a bijection. A subspace of dimension $1$ that is not in $T \oplus 0$ contains exactly one vector $(\tau, 1)$, and each point off $l$ is $\tau(O)$ for exactly one $\tau$. A subspace of dimension $1$ of $T$ is spanned by some $\tau \ne 0$. It is $T_C$ for the centre $C$ of $\tau$, because $T_C$ has dimension $1$.

*Part 1, the lines.* The line $l$ goes to the points of $T \oplus 0$, and this is a subspace of dimension $2$. Let $k \ne l$ be a line, let $C = k \cap l$, and let $\tau(O)$ be another point of $k$. The points of $k$ off $l$ are the points $\rho(\tau(O))$ with $\rho \in T_C$. Their images are the spans of $(\tau + \rho, 1)$. With $T_C \oplus 0$ these are all points of the subspace $U$ of dimension $2$ that $T_C \oplus 0$ and $(\tau, 1)$ span. So $f$ maps $k$ onto a line. Each line comes from some $k$. Indeed, let $U \ne T \oplus 0$ be a subspace of dimension $2$. It meets $T \oplus 0$ in a subspace of dimension $1$, which is some $T_C \oplus 0$. It also contains a vector $(\tau, 1)$. So it is the image of the line through $C$ and $\tau(O)$. So $f$ is an isomorphism from $\Pi$ to the plane of $V$. A basis of $T$ together with $(0, 1)$ is a basis of $V$, and it gives the coordinates of the statement.

*Part 2.* A plane $\mathbf{P}^2(D)$ is Desarguesian by @thm:dsrg-desargues. Conversely, a Desarguesian plane is $(C, l)$-transitive for all $C$ and $l$ by @cor:dsrg-all, so part 1 applies to each choice of $l$ and $O$.

*Part 3.* Let $l$ be the line $z = 0$ of $\mathbf{P}^2(D)$. For $s, t \in D$ the map $[x : y : z] \mapsto [x + sz : y + tz : z]$ is a collineation, since it comes from a linear bijection of $D^3$. It fixes the points of $l$. For $(s, t) \ne (0, 0)$ it has no other fixed point, so it is an elation. It maps $[0 : 0 : 1]$ to $[s : t : 1]$. By part 1 of @lem:dsrg-translations these are all elements of $T$, and $T = D^2$ as a group. The centre of $(s, t)$ is $[s : t : 0]$. So the groups $T_C$ are the subspaces of dimension $1$ of $D^2$.

Let $\kappa$ be in the kernel. It maps $(s, 0)$ to some $(f(s), 0)$ and $(0, t)$ to some $(0, g(t))$. The image of $(s, s)$ is in the span of $(1, 1)$, so $f = g$. The image of $(1, t)$ is $(f(1), f(t))$, and it is in the span of $(1, t)$. So $f(t) = t f(1)$. Let $c = f(1)$. Then $\kappa$ is the map $\kappa_c \colon (s, t) \mapsto (sc, tc)$, and each such map is in the kernel. Since $\kappa_c \kappa_d = \kappa_{dc}$, the kernel is isomorphic to $D^{\mathrm{op}}$.

The kernel is defined by the plane and the line $l$. Each line of $\mathbf{P}^2(D)$ can be mapped to $z = 0$ by a linear bijection of $D^3$, so all lines give isomorphic kernels. An isomorphism from $\mathbf{P}^2(D)$ to $\mathbf{P}^2(D')$ maps a line to a line and one kernel to the other. So $D^{\mathrm{op}} \cong D'^{\mathrm{op}}$, and $D \cong D'$.
:::

The four subgroups $T_C$ over $\mathbb{F}_3$ are the four lines through $0$ in $\mathbb{F}_3^2$. Each has three elements, as in @ex:plax-elation-three. Here $K = \mathbb{F}_3$, and $-1 \in K$ comes from the homology of order $2$.

::: remark rem:dsrg-homologies (Homologies are numbers)
The proof of part 1 shows more. Let $\kappa \in K$ with $\kappa \ne 0$, and let $\tau \ne 0$ in $T$. Some $\delta \in \Gamma(O, l)$ has $\kappa_\delta \tau = \kappa(\tau)$. Then $\kappa - \kappa_\delta$ is an element of $K$ that maps $\tau$ to $0$, so it is $0$. If $\kappa_\delta = 1$, then $\delta \tau (O) = \tau \delta (O) = \tau (O)$ for each $\tau \in T$, so $\delta$ fixes each point off $l$, and $\delta = 1$. So $\delta \mapsto \kappa_\delta$ is an isomorphism from $\Gamma(O, l)$ to the group $K^\times$ of the nonzero elements of $K$. The numbers $\ne 0$ are the homologies with centre $O$ and axis $l$. The group does not know how to add two homologies. The sum comes from $T$.
:::

The hypothesis of part 1 is much weaker than the full theorem of Desargues. It speaks about one axis only, and it already gives all other figures. If you drop the homologies, the lemma on $K$ still holds, but $T$ can have a larger dimension over $K$. Such planes exist. Chapter 6 builds them with $K = \mathbb{F}_3$ and $81$ translations.

::: check chk:dsrg-coordinates
1. Let $\Pi = \mathbf{P}^2(\mathbb{F}_5)$ and let $l$ be any line. How many elements have $T$, $T_C$ and $K$?
2. In the proof of @lem:dsrg-kernel, why must $l$ have three points?
3. Which element of $K$ is $\tau \mapsto \tau + \tau$? When is it $0$?
:::
