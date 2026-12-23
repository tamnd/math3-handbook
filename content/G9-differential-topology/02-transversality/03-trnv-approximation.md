---
title: Continuous maps become smooth
---

A continuous function on the line can be replaced by a smooth one near it: take averages. In a curved manifold $N$ there are no averages, since the sum of two points of $N$ means nothing. The way out is to put $N$ into a Euclidean space, to take averages there, and to push the result back to $N$. The push is a retraction, and this section builds it first.

## Small functions

The proof of @thm:pou-partition-exists works for a manifold $X$ with boundary too: in a chart to the half-space, use the restrictions of bump functions on $\mathbb{R}^m$. So $X$ has smooth partitions of unity, and cut-off functions for closed sets as in @prop:pou-cutoff. The next lemma turns local bounds into one smooth bound.

::: lemma lem:trnv-small-function (One bound from local bounds) {lean="none: Mathlib has the partitions of unity that the proof uses, and no statement in this form"}
Let $(V_i)$ be an open cover of $X$ and let $c_i > 0$ be a number for each $i$. There is a smooth function $\eta \colon X \to (0, \infty)$ such that each $x \in X$ has an index $i$ with $x \in V_i$ and $\eta(x) \leq c_i$.
:::

::: proof
Let $(\psi_i)$ be a smooth partition of unity subordinate to $(V_i)$, and let $\eta = \sum_i c_i \psi_i$. At $x$ only finitely many $\psi_i(x)$ are not $0$, and $\eta(x)$ is an average of their numbers $c_i$. So $\eta(x)$ is at most the largest of these $c_i$, and $x \in V_i$ for this $i$.
:::

## A neighbourhood with a retraction

By @thm:msrd-whitney we may take $N$ to be a submanifold of some $\mathbb{R}^K$ that is a closed subset. In this chapter $|y - y'|$ is the distance in $\mathbb{R}^K$. @fig:trnv-retraction shows the neighbourhood that we want.

::: figure fig:trnv-retraction {fig=g9-trnv-retraction width=0.95}
The submanifold $N$ of the plane with two components, the $x$-axis and the curve $y = 2/x$ for $x > 0$, near the origin and to the right. The shaded neighbourhood $U$ consists of short normal segments. The retraction $\rho$ sends each segment to its point of $N$, here the point $u$ to $\rho(u)$. The two components come near each other at infinity, so the segments must become shorter there.
:::

::: lemma lem:trnv-retraction (A smooth retraction) {lean="none: Mathlib has no tubular neighbourhoods"}
Let $N \subseteq \mathbb{R}^K$ be an embedded submanifold without boundary. There are an open set $U \subseteq \mathbb{R}^K$ with $N \subseteq U$ and a smooth map $\rho \colon U \to N$ with $\rho(y) = y$ for each $y \in N$, and $\rho$ is a submersion.
:::

::: proof
*Plan.* The map $E(y, v) = y + v$ on the normal bundle $NN$ is a local diffeomorphism along the zero section. We find a radius that varies with $y$ and makes $E$ injective. Then $\rho$ is the inverse of $E$, followed by the projection to $N$. For compact $N$ this is @thm:vbd-tubular.

The normal bundle $NN = \{ (y, v) : y \in N, \ v \perp T_yN \}$ is a manifold of dimension $K$ (@prop:vbd-normal-subbundle). At $(y, \mathbf{0})$ the differential of $E$ is the identity on $T_yN$ and on the normal space, so it is an isomorphism. For $y \in N$ and $c > 0$ let $V_c(y)$ be the set of the pairs $(y', v') \in NN$ with $|y' - y| < c$ and $|v'| < c$. By @thm:tgt-inverse-function, $E$ maps $V_c(y)$ diffeomorphically onto an open set for small $c$. Let $R(y)$ be the supremum of all such $c \leq 1$. Then $E$ is a diffeomorphism on $V_{R(y)}(y)$ as well, since this set is the union of the smaller ones.

If $|y - y'| < R(y)$, then $V_c(y') \subseteq V_{R(y)}(y)$ for $c = R(y) - |y - y'|$. So $R(y') \geq R(y) - |y - y'|$. This holds also if $|y - y'| \geq R(y)$. Hence $|R(y) - R(y')| \leq |y - y'|$, and $R$ is continuous.

Let $D = \{ (y, v) \in NN : |v| < R(y)/2 \}$, an open set that contains the zero section. We show that $E$ is injective on $D$. Let $y + v = y' + v'$ with both pairs in $D$, and let $R(y') \leq R(y)$. Then $|y - y'| = |v' - v| < R(y)$, so both pairs lie in $V_{R(y)}(y)$, where $E$ is injective. So $(y, v) = (y', v')$. Hence $E$ maps $D$ diffeomorphically onto an open set $U \supseteq N$. Put $\rho = \pi \circ (E|_D)^{-1}$ with $\pi(y, v) = y$. This map is smooth, it is a submersion since $\pi$ is one, and $\rho(y) = \pi(y, \mathbf{0}) = y$.
:::

If $N$ is compact, one radius serves all points. In general no constant radius works, as @fig:trnv-retraction shows.

## The approximation theorem

::: lemma lem:trnv-euclidean (Approximation in a Euclidean space) {lean="none: Mathlib has it as Continuous.exists_contMDiff_approx_and_eqOn"}
Let $A \subseteq X$ be closed, let $f \colon X \to \mathbb{R}^K$ be continuous, and smooth on an open set $O \supseteq A$. Let $\delta \colon X \to (0, \infty)$ be continuous. There is a smooth $g \colon X \to \mathbb{R}^K$ with $|g(x) - f(x)| < \delta(x)$ for all $x$, and $g = f$ on a neighbourhood of $A$.
:::

::: proof
Choose an open $O'$ with $A \subseteq O' \subseteq \overline{O'} \subseteq O$. Each point $x_0 \in X \setminus \overline{O'}$ has an open neighbourhood $V_{x_0} \subseteq X \setminus \overline{O'}$ on which $|f(x_0) - f(x)| < \delta(x)$, since both sides are continuous in $x$. The sets $O$ and $V_{x_0}$ cover $X$. Let $\psi_O$ and $\psi_{x_0}$ be a subordinate smooth partition of unity and
$$ g = \psi_O \, f + \sum_{x_0} \psi_{x_0} \, f(x_0) . $$
This map is smooth, since the support of $\psi_O$ lies in $O$, where $f$ is smooth. On $O'$ all $\psi_{x_0}$ are $0$, so $g = f$ there. At each $x$ we have $|g(x) - f(x)| \leq \sum \psi_{x_0}(x) \, |f(x_0) - f(x)|$. This is less than $\delta(x)$, since every term with $\psi_{x_0}(x) \neq 0$ has $x \in V_{x_0}$.
:::

With the retraction this gives the **Whitney approximation theorem** for maps into a manifold.

::: theorem thm:trnv-whitney-approximation (Whitney approximation theorem) {lean="none: Mathlib has the theorem for maps into a vector space, which is the lemma above, and not for a manifold as the target"}
Let $X$ be a manifold with or without boundary, let $N \subseteq \mathbb{R}^K$ be a submanifold without boundary, closed as a subset, and let $A \subseteq X$ be a closed set, possibly empty. Let $f \colon X \to N$ be continuous, and smooth on a neighbourhood of $A$, and let $\delta \colon X \to (0, \infty)$ be continuous. Then there are a smooth map $g \colon X \to N$ and a homotopy $H \colon X \times [0, 1] \to N$ from $f$ to $g$ such that

1. $|H(x, t) - f(x)| < \delta(x)$ for all $x$ and $t$;
2. $H(x, t) = f(x)$ for all $t$ and all $x$ in a neighbourhood of $A$, so also $g = f$ there.
:::

::: proof
Let $\rho \colon U \to N$ be the retraction of @lem:trnv-retraction. The set
$$ O = \{ (x, u) \in X \times U : |\rho(u) - f(x)| < \delta(x) \} $$ {#eq:trnv-good-pairs}
is open in $X \times \mathbb{R}^K$ and contains $(x, f(x))$ for each $x$. So each $x_0$ has an open neighbourhood $V$ and a $c > 0$ such that $(x, u) \in O$ whenever $x \in V$ and $|u - f(x)| \leq c$. By @lem:trnv-small-function there is a smooth $\eta \colon X \to (0, \infty)$ such that
$$ (x, u) \in O \qquad \text{whenever } |u - f(x)| \leq \eta(x) . $$ {#eq:trnv-eta}
By @lem:trnv-euclidean there is a smooth $g_0 \colon X \to \mathbb{R}^K$ with $|g_0 - f| < \eta$ and $g_0 = f$ near $A$. The point $(1 - t) f(x) + t g_0(x)$ has a distance of less than $\eta(x)$ from $f(x)$, so we can define
$$ H(x, t) = \rho\bigl( (1 - t) f(x) + t \, g_0(x) \bigr) , \qquad g = \rho \circ g_0 . $$ {#eq:trnv-straight-homotopy}
This $H$ is continuous, $H(x, 0) = \rho(f(x)) = f(x)$, and $g$ is smooth. Statement 1 is the definition of $O$. Near $A$ we have $g_0 = f$, so $H(x, t) = \rho(f(x)) = f(x)$.
:::

The set $A$ is the part of $X$ where we do not want a change. It is not enough that $f$ is smooth as a map on $A$: the function $f(x) = |x|$ on $\mathbb{R}$ is constant on $A = \{0\}$, and no smooth $g$ agrees with $f$ near $0$.

For manifolds with boundary, a smooth homotopy of maps $X \to N$ is a smooth map $H \colon X \times \mathbb{R} \to N$, as in @def:pou-smooth-homotopy. The product $X \times [0, 1]$ has corners on $\partial X \times \{0, 1\}$, and $X \times \mathbb{R}$ has none: it is a manifold with boundary $\partial X \times \mathbb{R}$.

::: corollary cor:trnv-smooth-homotopy (Homotopic smooth maps are smoothly homotopic) {lean="none: Mathlib has no smooth homotopies between maps of manifolds"}
Let $f_0, f_1 \colon X \to N$ be smooth and homotopic. Then there is a smooth map $G \colon X \times \mathbb{R} \to N$ with $G(x, t) = f_0(x)$ for $t \leq 0$ and $G(x, t) = f_1(x)$ for $t \geq 1$. If the homotopy is constant in $t$ at each point of a neighbourhood of a closed set $A \subseteq X$, then $G$ can be chosen to be constant in $t$ near $A$.
:::

::: proof
Let $H \colon X \times [0, 1] \to N$ be a homotopy from $f_0$ to $f_1$, and let $h$ be the smooth step of @lem:pou-step. The map $H'(x, t) = H(x, h(3t - 1))$ on $X \times \mathbb{R}$ is continuous. It equals $f_0(x)$ for $t \leq 1/3$ and $f_1(x)$ for $t \geq 2/3$. So it is smooth on an open set that contains the closed set $X \times \bigl( (-\infty, 0] \cup [1, \infty) \bigr)$. If $H$ is constant in $t$ on an open set $V \supseteq A$, choose a closed neighbourhood $A'$ of $A$ with $A' \subseteq V$. Then $H'(x, t) = f_0(x)$ on $V \times \mathbb{R}$, so $H'$ is smooth near $A' \times \mathbb{R}$ too. Apply @thm:trnv-whitney-approximation to the manifold $X \times \mathbb{R}$, the map $H'$ and the union of the closed sets. The new map is $G$. It equals $H'$ on $A' \times \mathbb{R}$, so it is constant in $t$ there.
:::

So the smooth homotopy classes of smooth maps $X \to N$ are the same as the homotopy classes of continuous maps. This and @thm:trnv-homotopy below prove what G4 stated in @prop:pou-approximation.

## A tube around a compact submanifold

A retraction also gives neighbourhoods inside a manifold. Let $Z$ be a submanifold of $M \subseteq \mathbb{R}^K$. Its normal bundle in $M$ is
$$ \nu_Z = \{ (z, v) : z \in Z, \ v \in T_zM, \ v \perp T_zZ \} . $$ {#eq:trnv-normal}
It is a vector bundle over $Z$ whose rank is the codimension of $Z$ in $M$, and it is isomorphic to the quotient of $TM|_Z$ by $TZ$. For $c > 0$ let $D_c\nu_Z$ be the set of the pairs with $|v| < c$.

::: lemma lem:trnv-injective-near (Injective near a compact set) {lean="none: a combination of compactness facts of Mathlib, not a single statement"}
Let $E \colon P \to M$ be a continuous map of manifolds that is injective on a compact set $C \subseteq P$. If each point of $C$ has a neighbourhood on which $E$ is injective, then $E$ is injective on a neighbourhood of $C$.
:::

::: proof
Let $C_1 \supseteq C_2 \supseteq \dots$ be compact neighbourhoods of $C$ whose intersection is $C$. If the claim is false, then for each $j$ there are $p_j \neq q_j$ in $C_j$ with $E(p_j) = E(q_j)$. After passing to a subsequence, $p_j \to p$ and $q_j \to q$, and both limits lie in $C$. By continuity $E(p) = E(q)$, so $p = q$. For large $j$ the points $p_j$ and $q_j$ lie in the neighbourhood of $p$ on which $E$ is injective, which is a contradiction.
:::

::: lemma lem:trnv-compact-tube (The tube of a compact submanifold) {lean="none: Mathlib has no tubular neighbourhoods"}
Let $Z$ be a compact submanifold of $M$, both without boundary. For small $c > 0$ there is a diffeomorphism $e$ from $D_c\nu_Z$ onto an open neighbourhood of $Z$ in $M$ with $e(z, \mathbf{0}) = z$ for all $z \in Z$. For $v \in \nu_Z$ over $z$, the derivative of $t \mapsto e(z, tv)$ at $t = 0$ is $v$.
:::

::: proof
Let $M \subseteq \mathbb{R}^K$ be closed as a subset, with the retraction $\rho \colon U \to M$ of @lem:trnv-retraction. Since $Z$ is compact, $z + v \in U$ for all $(z, v) \in \nu_Z$ with $|v|$ small, and we put $e(z, v) = \rho(z + v)$. Since $\rho$ is the identity on $M$, the map $d\rho_z$ is the identity on $T_zM$. So $de$ at $(z, \mathbf{0})$ is the identity on $T_zZ$ and on the normal vectors. These span $T_zM$, and the dimensions agree, so $de$ is an isomorphism there. By the inverse function theorem $e$ is a local diffeomorphism at each point of the zero section, which is compact, and $e$ is injective on it. By @lem:trnv-injective-near $e$ is injective on a neighbourhood of the zero section, and on a smaller one it is also a local diffeomorphism. This neighbourhood contains $D_c\nu_Z$ for some $c > 0$, by compactness. An injective local diffeomorphism is a diffeomorphism onto an open set.
:::

Chapter 5 proves this for each submanifold that is a closed subset, and it proves that the tube is unique up to an isotopy.

::: check chk:trnv-approximation
1. For $N = S^{n-1} \subset \mathbb{R}^n$, what are the normal segments, the largest possible $U$ and the map $\rho$?
2. Where does the proof of @cor:trnv-smooth-homotopy use the step function $h$?
3. The map $E \colon \mathbb{R} \to S^1$, $E(t) = (\cos t, \sin t)$, is injective near each point. On which compact intervals $C$ does @lem:trnv-injective-near apply?
:::
