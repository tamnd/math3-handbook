---
title: Homotopy and transversality
---

Two curves in the plane may cross at a point, or touch there. A crossing survives a small push of one curve, and a touching does not: a small push either removes the meeting point or splits it into two crossings. Transversality is the general form of a crossing. This section defines it, shows that it gives submanifolds, and uses Sard's theorem to show that almost every member of a family of maps is transverse.

## Smooth homotopies

G1 defined a homotopy as a continuous map $H \colon X \times [0, 1] \to Y$ (@def:fsp-homotopy). For smooth maps we want a smooth homotopy. To stay with manifolds without boundary, we let the time run over all of $\mathbb{R}$.

::: definition def:pou-smooth-homotopy (Smooth homotopy)
Let $F, G \colon M \to N$ be smooth maps. A **smooth homotopy** from $F$ to $G$ is a smooth map $H \colon M \times \mathbb{R} \to N$ with $H(p, 0) = F(p)$ and $H(p, 1) = G(p)$ for all $p \in M$. The maps $F$ and $G$ are **smoothly homotopic** when there is a smooth homotopy from $F$ to $G$. We write $H_t = H(\cdot, t)$.
:::

::: lean def:pou-smooth-homotopy
:::

The values of $H$ for $t$ outside $[0, 1]$ play no role, and we can make them constant. With the step $h$ of @eq:pou-step, the map $\tilde{H}(p, t) = H\big( p, h(3t - 1) \big)$ is again a smooth homotopy from $F$ to $G$. It equals $F$ for $t \le 1/3$ and $G$ for $t \ge 2/3$, so it is stationary near the two ends of $[0, 1]$. With such homotopies, being smoothly homotopic is an equivalence relation (@exr:pou-homotopy-relation): two homotopies that are stationary at the ends can be joined into one smooth map.

Two maps $F, G \colon M \to \mathbb{R}^k$ are smoothly homotopic by $H(p, t) = (1 - t) F(p) + t G(p)$. For maps into a sphere this formula can leave the sphere, and some maps of $S^n$ to itself are not smoothly homotopic. @sec:pou-degree-mod-2 finds an invariant that tells them apart.

## Transverse maps

Let $Z$ be an embedded submanifold of $N$ (@def:sie-embedded-submanifold). For $q \in Z$ the tangent space $T_qZ$ is a subspace of $T_qN$.

::: definition def:pou-transverse (Transverse map)
A smooth map $F \colon M \to N$ is **transverse** to an embedded submanifold $Z \subseteq N$ when
$$ dF_p(T_pM) + T_{F(p)}Z = T_{F(p)}N \qquad \text{for each } p \in F^{-1}(Z) . $$ {#eq:pou-transverse}
We write $F \pitchfork Z$. Two embedded submanifolds $M, Z$ of $N$ are transverse when the inclusion of $M$ is transverse to $Z$, that is, $T_qM + T_qZ = T_qN$ at each $q \in M \cap Z$.
:::

::: lean def:pou-transverse
:::

The condition is about the points of $F^{-1}(Z)$ only. If $F(M)$ misses $Z$, then $F \pitchfork Z$. Three examples show the range of the definition.

1. If $Z = \{ q \}$ is a point, then $T_qZ = 0$, and $F \pitchfork \{ q \}$ means that $dF_p$ is onto at each $p \in F^{-1}(q)$. So $F$ is transverse to $\{ q \}$ exactly when $q$ is a regular value of $F$.
2. If $\dim M + \dim Z < \dim N$, the sum in @eq:pou-transverse has a dimension at most $\dim M + \dim Z$, which is too small. So $F \pitchfork Z$ only when $F(M)$ misses $Z$. Two curves in $\mathbb{R}^3$ are transverse only when they are disjoint.
3. In $\mathbb{R}^2$, let $Z$ be the $x$-axis and $M_c$ the parabola $y = x^2 - c$. For $c > 0$ they meet at $(\pm \sqrt{c}, 0)$, where the tangent line of $M_c$ has the slope $\pm 2\sqrt{c} \ne 0$. So the two lines span $\mathbb{R}^2$, and the meeting is transverse. For $c = 0$ they touch at $\mathbf{0}$ with the same tangent line, and they are not transverse. For $c < 0$ they are disjoint, so they are transverse. @fig:pou-transverse draws the three cases.

::: figure fig:pou-transverse {fig=g4-pou-transverse width=1.0}
The $x$-axis $Z$ and the parabola $M_c$: $y = x^2 - c$. (a) For $c = 0.6$ the two curves cross at two points, transversely, with the tangent lines drawn. (b) For $c = 0$ they touch at $\mathbf{0}$, with one common tangent line: not transverse. (c) For $c = -0.4$ they are disjoint, and so transverse. A small change of $c$ turns case (b) into case (a) or case (c), but it keeps cases (a) and (c).
:::

## The preimage of a submanifold

Chapter 3 proved that the preimage of a regular value is a submanifold (@thm:sie-regular-level-set). By example 1, a regular value is a point to which the map is transverse. The theorem extends from points to submanifolds.

::: proposition prop:pou-transversality (Preimages under transverse maps) {lean="none: the proof needs the theorem on regular level sets, which this library has not stated yet"}
Let $F \colon M \to N$ be smooth and transverse to an embedded submanifold $Z \subseteq N$ of codimension $k$. Then $F^{-1}(Z)$ is an embedded submanifold of $M$ of codimension $k$, or empty. Its tangent space at $p$ is $dF_p^{-1}\big( T_{F(p)}Z \big)$.
:::

::: proof
Let $p \in F^{-1}(Z)$ and $q = F(p)$. By the slice charts of Chapter 3, $Z$ is near $q$ the zero set of a submersion: there is an open $W \ni q$ and a submersion $\Phi \colon W \to \mathbb{R}^k$ with $Z \cap W = \Phi^{-1}(\mathbf{0})$ and $\ker d\Phi_q = T_qZ$. On the open set $F^{-1}(W)$,
$$ F^{-1}(Z) \cap F^{-1}(W) = (\Phi \circ F)^{-1}(\mathbf{0}) . $$
We show that $\mathbf{0}$ is a regular value of $\Phi \circ F$. At a point $p'$ of this set, with $q' = F(p')$, the chain rule gives $d(\Phi \circ F)_{p'} = d\Phi_{q'} \circ dF_{p'}$. The map $d\Phi_{q'}$ is onto and vanishes on $T_{q'}Z$. By @eq:pou-transverse,
$$ d\Phi_{q'}\big( dF_{p'}(T_{p'}M) \big) = d\Phi_{q'}\big( dF_{p'}(T_{p'}M) + T_{q'}Z \big) = d\Phi_{q'}(T_{q'}N) = \mathbb{R}^k . $$
So $F^{-1}(Z) \cap F^{-1}(W)$ is an embedded submanifold of codimension $k$ by @thm:sie-regular-level-set, with the tangent space $\ker d(\Phi \circ F)_p = dF_p^{-1}(\ker d\Phi_q) = dF_p^{-1}(T_qZ)$. Being an embedded submanifold is a local property, so $F^{-1}(Z)$ is one.
:::

Two transverse submanifolds $M, Z \subseteq N$ meet in a submanifold of dimension $\dim M + \dim Z - \dim N$. Two surfaces in $\mathbb{R}^3$ that are transverse meet in curves, and two curves in the plane that are transverse meet in isolated points.

## Transversality is generic

Transversality fails only by accident, and a small change of the map removes the accident. The tool is Sard's theorem, applied to a family of maps.

::: proposition prop:pou-parametric (Transversality in families) {lean="none: the proof needs Sard's theorem for manifolds, which Mathlib does not have"}
Let $S$ be a smooth manifold, the space of parameters, and let $F \colon M \times S \to N$ be smooth and transverse to an embedded submanifold $Z \subseteq N$. Then for all $s \in S$ outside a set of measure zero, the map $F_s = F(\cdot, s) \colon M \to N$ is transverse to $Z$.
:::

::: proof
By @prop:pou-transversality, $W = F^{-1}(Z)$ is an embedded submanifold of $M \times S$. Let $\pi \colon W \to S$ be the projection. By @thm:pou-sard the regular values of $\pi$ are all of $S$ outside a set of measure zero. We show that $F_s \pitchfork Z$ for each regular value $s$ of $\pi$.

Let $p \in F_s^{-1}(Z)$, so $(p, s) \in W$, and let $q = F(p, s)$ and $w \in T_qN$. Since $F \pitchfork Z$, there are $(v, e) \in T_pM \times T_sS$ and $z \in T_qZ$ with $w = dF(v, e) + z$. Since $s$ is regular for $\pi$, there is a vector $(u, e)$ tangent to $W$ at $(p, s)$, and then $dF(u, e) \in T_qZ$ by @prop:pou-transversality. So
$$ w = dF(v - u, 0) + \big( dF(u, e) + z \big) = d(F_s)_p(v - u) + z' , \qquad z' \in T_qZ . $$
This holds for every $w$, so $F_s$ is transverse to $Z$ at $p$.
:::

The proposition applies when $F$ is a submersion, since a submersion is transverse to every submanifold. For any smooth $f \colon M \to \mathbb{R}^k$, the family $F(p, \mathbf{s}) = f(p) + \mathbf{s}$, $\mathbf{s} \in \mathbb{R}^k$, is a submersion. So for each embedded submanifold $Z \subseteq \mathbb{R}^k$, the translate $f + \mathbf{s}$ is transverse to $Z$ for almost every $\mathbf{s}$, and in particular for arbitrarily small $\mathbf{s}$. For the parabola of @fig:pou-transverse, $F(x, c) = (x, x^2 - c)$ is a submersion, and the only bad parameter is $c = 0$.

## Approximation, stated

Continuous maps and continuous homotopies can be replaced by smooth ones. We state the result and refer to Lee for the proof, which glues local approximations with a partition of unity.

::: proposition prop:pou-approximation (Whitney approximation) {lean="none: the proof is long and is left to a later pass"}
Let $M$ and $N$ be smooth manifolds.

1. Each continuous map $F \colon M \to N$ is homotopic to a smooth map.
2. If two smooth maps $M \to N$ are homotopic, then they are smoothly homotopic.
3. Each smooth map $F \colon M \to N$ is smoothly homotopic to a smooth map that is transverse to a given embedded submanifold $Z \subseteq N$.
:::

The proofs are in [@lee2013, Theorems 6.26, 6.29 and 6.36]. For maps into $\mathbb{R}^k$, part 3 is the translation argument above, and in general it uses a neighbourhood of $N$ in some $\mathbb{R}^K$ that retracts smoothly onto $N$. So the homotopy classes of continuous maps are the same as the smooth homotopy classes of smooth maps, and an invariant of smooth homotopy is an invariant of homotopy.

::: check chk:pou-transversality
1. Is the map $\mathbb{R} \to \mathbb{R}^2$, $t \mapsto (t, t^3 - t)$, transverse to the $x$-axis? Is $t \mapsto (t, t^2)$?
2. Let $Z$ be the $z$-axis in $\mathbb{R}^3$. Show that the unit sphere $S^2$ is transverse to $Z$, and find $S^2 \cap Z$.
3. Two planes through $\mathbf{0}$ in $\mathbb{R}^3$: when are they transverse?
:::
