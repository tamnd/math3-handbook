---
title: Spreads
---

Section 6.3 described translation planes by a product. This section gives a second description, without coordinates: by a set of subspaces of a vector space. For spreads over a field it is Theorem 3.1 in Moorhouse's notes [@moorhouse2007]. The notes of this chapter say where it comes from. It shows at once that a finite translation plane has the order of a prime power, and it is the tool of Section 6.5.

Chapter 3 defined spreads of a vector space (@def:vebl-spread), and Section 3.7 said that they give planes. Here we keep that promise. We need a little more than a partition of the nonzero vectors, since the space may be infinite.

::: theorem thm:ndpl-spread (Spreads and translation planes) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Let $K$ be a division ring and $V \ne 0$ a left vector space over $K$. Let $\Sigma$ be a set of at least three subspaces of $V$ such that $V = S \oplus S'$ for any two different $S, S' \in \Sigma$, and each vector of $V$ lies in some member of $\Sigma$.

1. The vectors of $V$ as points and the cosets $v + S$ with $v \in V$ and $S \in \Sigma$ as lines form an affine plane $A(\Sigma)$. Its extended plane $\Pi(\Sigma)$ is a translation plane with respect to its line at infinity $l_\infty$. The translations are the maps $\tau_u \colon v \mapsto v + u$. The map $u \mapsto \tau_u$ is an isomorphism from $(V, +)$ onto the translation group $T$, and it maps each $S \in \Sigma$ onto one of the groups $T_C$. For each $\lambda \in K$ the map $\tau_u \mapsto \tau_{\lambda u}$ lies in the kernel of $T$.
2. Let $\Pi$ be a translation plane with respect to a line $l$, with the translation group $T$ and its kernel $K$. Then $T$ is a left vector space over $K$, the groups $T_C$ for the points $C$ of $l$ form a set $\Sigma$ with the properties above, and $\Pi$ is isomorphic to $\Pi(\Sigma)$.
:::

The plan of the proof:

1. Each nonzero vector lies in exactly one member of $\Sigma$.
2. This gives the line through two points, and the direct sum gives the parallels.
3. The maps $\tau_u$ fix the classes of parallels, and those with $u \in S$ fix each line $v + S$.
4. For part 2, the map $\tau \mapsto \tau(O)$ carries the cosets of the groups $T_C$ onto the lines.

::: proof
*Part 1, the members.* Let $S \ne S'$ be members of $\Sigma$. The sum $S + S'$ is direct, so $S \cap S' = 0$. So each nonzero vector lies in exactly one member of $\Sigma$. No member is $0$: if $S = 0$, then for two other members $S'$ and $S''$ we get $S' = V = S''$ from $V = S \oplus S'$ and $V = S \oplus S''$. This is false, since $S' \cap S'' = 0$ and $V \ne 0$.

*Part 1, the affine plane.* Let $u \ne v$ be vectors. The vector $v - u$ lies in exactly one member $S$, and then $u$ and $v$ both lie on the line $u + S$. Let $u$ and $v$ lie on a line $w + S'$. This coset is then $u + S'$, and $v - u \in S'$, so $S' = S$. So two points lie on exactly one line.

Two lines $u + S$ and $w + S$ with the same member $S$ are equal or disjoint, since they are cosets of one subgroup. Two lines $u + S$ and $w + S'$ with $S \ne S'$ meet. Indeed $V = S \oplus S'$, so $w - u = s - s'$ with $s \in S$ and $s' \in S'$, and then $u + s = w + s'$ lies on both. So two lines are parallel, that is, equal or disjoint, exactly when they are cosets of the same member. Let $u$ be a point that is not on the line $w + S$. Then $u + S$ is a line through $u$ that misses $w + S$, and it is the only one.

Take two members $S \ne S'$ and nonzero vectors $s \in S$ and $s' \in S'$. The points $0$, $s$ and $s'$ are not on one line, since the line through $0$ and $s$ is $S$ and $s' \notin S$. So $A(\Sigma)$ is an affine plane. By @thm:rpp-affine-completion its extended plane $\Pi(\Sigma)$ is a projective plane. The points at infinity are the classes of parallel lines, so they correspond to the members of $\Sigma$. We write $C_S$ for the point at infinity of the lines $v + S$.

*Part 1, the translations.* Let $u \in V$. The map $\tau_u$ maps the line $v + S$ onto the line $v + u + S$, which is in the same class. So it is a collineation of $A(\Sigma)$ that maps each class of parallel lines onto itself, and it extends to a collineation of $\Pi(\Sigma)$ that fixes each point of $l_\infty$.

Let $S \in \Sigma$ and $u \in S$. Then $v + u + S = v + S$, so $\tau_u$ fixes each line through $C_S$, and $\tau_u \in \Gamma(C_S, l_\infty)$. Let $m \ne l_\infty$ be a line through $C_S$, and let $P$, $P'$ be points of $m$ off $l_\infty$. Then $m = P + S$ and $P' - P \in S$, so $\tau_{P' - P}$ maps $P$ to $P'$. So $\Pi(\Sigma)$ is $(C_S, l_\infty)$-transitive for each member $S$, and it is a translation plane with respect to $l_\infty$.

Each $\tau_u$ is a translation, and $\tau_u(0) = u$. By @lem:dsrg-translations exactly one translation maps $0$ to $u$, so the translations are exactly the maps $\tau_u$. We have $\tau_u \tau_w = \tau_{u + w}$, and this composition is the sum $\tau_u + \tau_w$ in the notation of Chapter 2. So $u \mapsto \tau_u$ is an isomorphism of groups. If $\tau_u \in T_{C_S}$, then $\tau_u$ fixes the line $S$ through $0$ and $C_S$, so $u = \tau_u(0) \in S$. With the last paragraph, $u \mapsto \tau_u$ maps $S$ onto $T_{C_S}$.

Let $\lambda \in K$. The map $u \mapsto \lambda u$ is an endomorphism of $(V, +)$, and it maps each member $S$ into $S$, since $S$ is a subspace. So $\tau_u \mapsto \tau_{\lambda u}$ is an endomorphism of $T$ that maps each group $T_C$ into itself. By @def:dsrg-kernel it lies in the kernel.

*Part 2, the vector space.* By @lem:dsrg-kernel the kernel $K$ is a division ring, and by @lem:dsrg-translations the group $T$ is abelian. We put $\kappa \tau = \kappa(\tau)$. The laws of a left vector space are the rules for endomorphisms: $\kappa(\tau + \sigma) = \kappa(\tau) + \kappa(\sigma)$, $(\kappa + \lambda)(\tau) = \kappa(\tau) + \lambda(\tau)$, $(\kappa \lambda)(\tau) = \kappa(\lambda(\tau))$ and $1(\tau) = \tau$. Each $T_C$ is a subgroup with $\kappa(T_C) \subseteq T_C$, so it is a subspace. The line $l$ has at least three points. By @lem:dsrg-translations $T = T_C \oplus T_{C'}$ for $C \ne C'$, and each $\tau \ne 0$ lies in some $T_C$. Also $T_C \ne 0$ by the transitivity, so the groups $T_C$ are different for different $C$. So $\Sigma = \{ T_C : C \in l \}$ has the properties of the statement.

*Part 2, the isomorphism.* Fix a point $O$ off $l$, and let $f(\tau) = \tau(O)$. By @lem:dsrg-translations, $f$ is a bijection from $T$ onto the points off $l$. Let $\sigma \in T$ and $C \in l$, and let $k$ be the line through $\sigma(O)$ and $C$. The translations in $T_C$ fix $k$. They are transitive on the points of $k$ off $l$, by the $(C, l)$-transitivity, since none of these points is $C$. So
$$ f(\sigma + T_C) = \{ \rho(\sigma(O)) : \rho \in T_C \} $$ {#eq:ndpl-coset}
is the set of the points of $k$ off $l$. Each line $k \ne l$ arises in this way: let $C$ be its point on $l$, and $\sigma(O)$ another point of it. So $f$ maps the lines of $A(\Sigma)$ onto the lines $k \ne l$ of $\Pi$, cut down to the points off $l$. By part 2 of @thm:rpp-affine-completion these form an affine plane whose extended plane is isomorphic to $\Pi$. So $f$ is an isomorphism of affine planes, and it extends to an isomorphism from $\Pi(\Sigma)$ onto $\Pi$.
:::

In this chapter we call such a set $\Sigma$ a spread of $V$ over $K$. If $V$ has the finite dimension $2d$ and the members have dimension $d$, this is the same as a $d$-spread of @def:vebl-spread. Indeed, two members of a $d$-spread meet in $0$, and their dimensions add up to $2d$, so their sum is $V$. So each spread of Chapter 3 of this form gives a translation plane. In the other direction, if $V$ has finite dimension, then $V = S \oplus S''$ and $V = S' \oplus S''$ show that all members have the same dimension $d$, and $\dim V = 2d$.

A quasifield gives a spread. Let $Q$ be a quasifield and $V = Q \times Q$. Let $S_m = \{ (x, m \circ x) : x \in Q \}$ for $m \in Q$, and $S_\infty = \{ (0, y) : y \in Q \}$. By the left distributive law each $S_m$ is a subgroup. The line $[m, b]$ of $\Pi(Q)$ is the coset $(0, b) + S_m$, and the line $[c]$ is $(c, 0) + S_\infty$. So the affine part of $\Pi(Q)$ is the plane of the cosets of these subgroups. By the proof of @thm:ndpl-quasifield the translations with the centre $(m)$ are the maps $\tau_{u, m \circ u}$, and those with the centre $(\infty)$ are the maps $\tau_{0, v}$. So the isomorphism $(u, v) \mapsto \tau_{u, v}$ maps $S_m$ onto $T_{(m)}$ and $S_\infty$ onto $T_{(\infty)}$.

::: figure fig:ndpl-spread {fig=g25-ndpl-spread width=0.85}
The spread of $\mathbb{F}_2^4$ from @ex:vebl-f4-spread. The $16$ vectors are the numbers $0$ to $15$. Left: the five members, one colour each, all through $0$. Right: the four cosets of the member $\{0, 7, 9, 14\}$, which are four parallel lines of the plane of order $4$.
:::

For example, take the spread of @ex:vebl-f4-spread. Its five members are the sets $\{0\} \cup \{1, 2, 3\}$, $\{0\} \cup \{4, 8, 12\}$ and so on, and the sum of two vectors is the sum of binary digits without a carry. The plane $A(\Sigma)$ has $16$ points and $20$ lines of $4$ points each. The line through $1$ and $6$ is found as follows. The sum $1 + 6 = 7$ lies in the member $\{0, 7, 9, 14\}$, so the line is $1 + \{0, 7, 9, 14\} = \{1, 6, 8, 15\}$. @fig:ndpl-spread shows the members and one class of parallels.

## The order of a finite translation plane

::: corollary cor:ndpl-order (The order of a finite translation plane) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a finite translation plane with respect to a line $l$. Then its kernel $K$ is a finite field with $q$ elements for a prime power $q$, and each group $T_C$ has the same dimension $d$ over $K$. The order of $\Pi$ is $q^d$, and $T$ has $q^{2d}$ elements. In particular the order of $\Pi$ is a power of a prime.
:::

::: proof
The kernel is a finite division ring by @lem:dsrg-kernel, so it is a field by @thm:csa-little-wedderburn. A finite field has a prime characteristic $p$, and it is a vector space over its prime field $\mathbb{F}_p$, so it has $q = p^e$ elements for some $e \ge 1$. By part 2 of @thm:ndpl-spread, $\Pi$ is isomorphic to $\Pi(\Sigma)$ with $\Sigma = \{ T_C : C \in l \}$. The space $T$ has finite dimension, so all $T_C$ have the same dimension $d$ and $T$ has the dimension $2d$, as we saw above. A line of $A(\Sigma)$ is a coset of some $T_C$, so it has $q^d$ points. So the affine plane has the order $q^d$, and by @thm:rpp-affine-completion so has $\Pi$.
:::

So no plane of order $6$, $10$, $12$, $14$ or $15$ is a translation plane. For the order $12$ this is a real piece of information. In 2027 it is not known whether a plane of order $12$ exists (@sec:rpp-axioms). But if one exists, no line of it is a translation line.

## The kernel and the figure of Desargues

The kernel can be computed from a quasifield. Let $Q$ be a quasifield and let $\varphi$ be an element of the kernel of $\Pi(Q)$. By the isomorphism above we may read $\varphi$ as an endomorphism of $(Q \times Q, +)$ that maps each $S_m$ and $S_\infty$ into itself. It maps $S_0 = Q \times 0$ and $S_\infty = 0 \times Q$ into themselves, so $\varphi(x, y) = (f(x), g(y))$ for two additive maps $f$ and $g$. It maps $S_1 = \{ (x, x) \}$ into itself, so $f = g$. It maps $S_m$ into itself, so $f(m \circ x) = m \circ f(x)$ for all $m$ and $x$. With $x = 1$ this gives $f(m) = m \circ k$, where $k = f(1)$. So $\varphi(x, y) = (x \circ k, y \circ k)$, where $k$ lies in the set
$$ K(Q) = \{ k \in Q : (x + y) \circ k = x \circ k + y \circ k \text{ and } (m \circ x) \circ k = m \circ (x \circ k) \text{ for all } x, y, m \} . $$ {#eq:ndpl-kernel-q}
Conversely, for each $k \in K(Q)$ the map $(x, y) \mapsto (x \circ k, y \circ k)$ is additive and maps each $S_m$ and $S_\infty$ into itself. So the kernel of $\Pi(Q)$ is the set of these maps, one for each $k \in K(Q)$.

For a division ring $D$ we get $K(D) = D$, as in part 3 of @thm:dsrg-coordinates. For the near-field of Section 6.1 we get $K(Q) = \mathbb{F}_3$. For $k \in \mathbb{F}_3$ we have $x \circ k = x k$ for each $x$, since $k^3 = k$, so both laws of @eq:ndpl-kernel-q hold. For $k \notin \mathbb{F}_3$ we have $k^3 \ne k$. Take $x = 1$ and $y = 1 + i$, so that $x + y = 2 + i$ is not a square. Then $(x + y) \circ k = (2 + i) k^3$, but $x \circ k + y \circ k = k + (1 + i) k^3$, and these differ since $k^3 \ne k$.

::: proposition prop:ndpl-kernel (Desarguesian translation planes) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a translation plane with respect to a line $l$, with the kernel $K$. Then $\Pi$ is Desarguesian if and only if each group $T_C$, for $C$ on $l$, has dimension $1$ over $K$. Also, let $\Sigma$ be a spread of $V$ over a division ring $K_0$. If the members of $\Sigma$ have dimension $1$ over $K_0$, then $\Pi(\Sigma)$ is Desarguesian.
:::

::: proof
*Dimension $1$ gives Desargues.* Let each $T_C$ have dimension $1$ over $K$. Fix a point $O$ off $l$. For $\kappa \in K$ with $\kappa \ne 0$ let $h_\kappa$ map the point $\tau(O)$ to $\kappa(\tau)(O)$, and fix each point of $l$. The element $\kappa$ is a bijection of $T$ by @lem:dsrg-kernel, and $\kappa$ and $\kappa^{-1}$ map $T_C$ into $T_C$, so $\kappa(T_C) = T_C$. By @eq:ndpl-coset the points of the line through $\sigma(O)$ and $C$, off $l$, are the points $(\rho + \sigma)(O)$ with $\rho \in T_C$. Their images are the points $(\kappa(\rho) + \kappa(\sigma))(O)$, and these are the points of the line through $\kappa(\sigma)(O)$ and $C$, off $l$. So $h_\kappa$ is a collineation. It fixes $O$, and it maps the line $OC$ onto itself, so $h_\kappa \in \Gamma(O, l)$. Let $\rho(O)$ and $\rho'(O)$ be two points of $OC$ other than $O$ and $C$. Then $\rho$ and $\rho'$ are nonzero elements of $T_C$. This space has dimension $1$, so $\rho' = \kappa(\rho)$ for some $\kappa \ne 0$ in $K$, and $h_\kappa(\rho(O)) = \rho'(O)$. So $\Pi$ is $(O, l)$-transitive. By part 1 of @thm:dsrg-coordinates it is isomorphic to a plane $\mathbf{P}^2(D)$, and it is Desarguesian by @thm:dsrg-desargues.

*Desargues gives dimension $1$.* Let $\Pi$ be Desarguesian. By @cor:dsrg-all it is $(O, l)$-transitive for a point $O$ off $l$. Let $C \in l$, and let $\rho, \rho' \in T_C$ be nonzero. The points $\rho(O)$ and $\rho'(O)$ lie on the line $OC$, and they are not $O$ and not $C$. So some $\delta \in \Gamma(O, l)$ maps $\rho(O)$ to $\rho'(O)$. For $\sigma \in T$ let $\kappa(\sigma) = \delta \sigma \delta^{-1}$. This collineation fixes each point of $l$, since $\delta$ and $\sigma$ do. Let $\sigma \in T_{C'}$. If $m$ is a line through $C'$, then $\delta^{-1}(m)$ is a line through $\delta^{-1}(C') = C'$, so $\sigma$ fixes it, and $\kappa(\sigma)$ fixes $m$. So $\kappa(\sigma) \in T_{C'}$. Also $\kappa(\sigma \sigma') = \kappa(\sigma) \kappa(\sigma')$. So $\kappa$ is an element of the kernel. Now $\kappa(\rho)(O) = \delta \rho(O) = \rho'(O)$, since $\delta^{-1}$ fixes $O$. By @lem:dsrg-translations $\kappa(\rho) = \rho'$. So $T_C = K \rho$ has dimension $1$.

*The last statement.* By part 1 of @thm:ndpl-spread each $\lambda \in K_0$ gives an element of the kernel $K$, and we identify $T$ with $V$. Let $S = K_0 s$ be a member. Then $K_0 s \subseteq K s \subseteq S$, so $S = K s$ has dimension $1$ over $K$.
:::

The two kernels in the statement must be kept apart. The dimension of the members over a smaller division ring decides nothing. In the spread of @fig:ndpl-spread the members have dimension $2$ over $\mathbb{F}_2$. But this spread comes from the field $\mathbb{F}_4$: its members are the lines through $0$ of $\mathbb{F}_4^2$. The maps $v \mapsto \omega v$ of $\mathbb{F}_4^2$ map each member into itself, so the full kernel contains $\mathbb{F}_4$, and over $\mathbb{F}_4$ the members have dimension $1$. So the plane of order $4$ is Desarguesian. In the same way the members $y = m x$ of the spread of a field $\mathbb{F}_{q^2}$ have dimension $2$ over $\mathbb{F}_q$.

For the near-field of order $9$ the full kernel is $\mathbb{F}_3$, and the members $S_m$ have $9$ elements, so they have dimension $2$ over it. By @prop:ndpl-kernel the plane of Section 6.1 is not Desarguesian. This is the third proof of this fact.

::: check chk:ndpl-spreads
1. In the plane of @fig:ndpl-spread, find the line through $2$ that is parallel to the line $\{1, 6, 8, 15\}$. Which line passes through $3$ and $12$?
2. Let $V = S \oplus S'$ and $V = S \cup S'$. Show that $S = 0$ or $S' = 0$. Why does @thm:ndpl-spread ask for three members?
3. In the near-field of order nine, find $x$ and $y$ with $(x + y) \circ i \ne x \circ i + y \circ i$.
:::
