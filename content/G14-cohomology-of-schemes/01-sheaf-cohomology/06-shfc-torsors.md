---
title: What an element of the first group is
---

A class in $H^1(X, \mathcal{F})$ was the obstacle to a lifting problem. Now we turn this around. Every class is the obstacle of some problem, and you can see the problem itself as an object over $X$. It is a sheaf that has solutions near every point, any two of which differ by a unique section of $\mathcal{F}$.

## Torsors

::: definition def:shfc-torsor (Torsor) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ be a sheaf of groups on a space $X$, written additively. A **torsor under a sheaf of groups** $\mathcal{F}$, or an $\mathcal{F}$-*torsor*, is a sheaf of sets $\mathcal{T}$ on $X$ with an action $\mathcal{T} \times \mathcal{F} \to \mathcal{T}$, $(t, f) \mapsto t + f$, such that:

1. for each open set $V$ and all $t, t' \in \mathcal{T}(V)$ there is exactly one $f \in \mathcal{F}(V)$ with $t' = t + f$, and we write $f = t' - t$;
2. $X$ has an open cover by sets $U_i$ with $\mathcal{T}(U_i) \neq \varnothing$.

A morphism of $\mathcal{F}$-torsors is a morphism of sheaves $\varphi$ with $\varphi(t + f) = \varphi(t) + f$. The torsor $\mathcal{T} = \mathcal{F}$ with the addition is the *trivial torsor*.
:::

Every morphism $\varphi : \mathcal{T} \to \mathcal{T}'$ of torsors is an isomorphism. For over an open set $V$ with a section $t$ it is the bijection $t + f \mapsto \varphi(t) + f$, and such sets cover $X$. A section $t \in \mathcal{T}(X)$ gives an isomorphism $\mathcal{F} \to \mathcal{T}$, $f \mapsto t + f$. So a torsor is trivial exactly when it has a global section. From now on $\mathcal{F}$ is a sheaf of abelian groups.

*Lifts form a torsor.* Let $0 \to \mathcal{F} \to \mathcal{G} \xrightarrow{p} \mathcal{H} \to 0$ be exact and $s \in \mathcal{H}(X)$. The sheaf of the lifts of $s$ is
$$ \mathcal{T}_s(V) = \{ g \in \mathcal{G}(V) : p(g) = s|_V \} . $$ {#eq:shfc-lifts}
Lifts exist near every point, and two lifts over $V$ differ by a unique section of $\mathcal{F}$. So $\mathcal{T}_s$ is an $\mathcal{F}$-torsor, and it is trivial exactly when $s$ lifts to $\mathcal{G}(X)$.

*Torsors and cocycles.* Let $\mathcal{T}$ be a torsor with sections $t_i \in \mathcal{T}(U_i)$ for an open cover $\mathcal{U} = (U_i)$. The differences
$$ c_{ij} = t_j - t_i \in \mathcal{F}(U_i \cap U_j) , \qquad c_{ij} + c_{jk} = c_{ik} , $$ {#eq:shfc-torsor-cocycle}
form a cocycle of the [[cech-complex-cover|Čech complex]] of $\mathcal{U}$ (A10, Chapter 10). They are drawn in @fig:shfc-torsor. Other sections $t_i + b_i$ give the cocycle $c_{ij} + b_j - b_i$. So the class of $(c_{ij})$ in $\check{H}^1(\mathcal{U}, \mathcal{F})$ depends only on $\mathcal{T}$.

::: figure fig:shfc-torsor {fig=g14-shfc-torsor width=0.95}
Left: three open sets that cover a ring, and a solution $t_i$ on each. On each overlap two solutions differ by a section $c_{ij}$ of $\mathcal{F}$. Right: the torsor of two curves with two common points, for the group $\mathbb{Z}/2$. Over each curve there are two copies. They are glued in the same order at $P$ and crossed at $Q$. Only the dots are common points: the other crossings come from the drawing.
:::

::: theorem thm:shfc-torsors (Torsors and the first cohomology group) {lean="none: the statement uses torsors under a sheaf of groups, which this library has not stated yet"}
Let $\mathcal{F}$ be a sheaf of abelian groups on a space $X$.

1. There is exactly one bijection $\mathcal{T} \mapsto c(\mathcal{T})$ from the isomorphism classes of $\mathcal{F}$-torsors to $H^1(X, \mathcal{F})$ with this property: for every short exact sequence $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$ and every $s \in \mathcal{H}(X)$ we have $c(\mathcal{T}_s) = \delta(s)$. The trivial torsor has the class $0$.
2. Let $\mathcal{U} = (U_i)$ be an open cover. The map that sends $\mathcal{T}$ to the class of the cocycle @eq:shfc-torsor-cocycle is a bijection from the isomorphism classes of the torsors with $\mathcal{T}(U_i) \neq \varnothing$ for all $i$ to $\check{H}^1(\mathcal{U}, \mathcal{F})$. If $\mathcal{T}$, $\mathcal{T}'$ and $\mathcal{T}''$ have the cocycles $c$, $c'$ and $c + c'$, then $c(\mathcal{T}'') = c(\mathcal{T}) + c(\mathcal{T}')$.
:::

::: proof

1. Let $\mathcal{I} = \mathcal{C}^0(\mathcal{F})$ be the flasque sheaf of @prop:shfc-godement and $p : \mathcal{I} \to \mathcal{Q} = \mathcal{I}/\mathcal{F}$. Since $H^1(X, \mathcal{I}) = 0$, the connecting map $\delta_{\mathcal{I}}$ gives an isomorphism of $\mathcal{Q}(X)/p(\mathcal{I}(X))$ with $H^1(X, \mathcal{F})$.

   *Each torsor is a $\mathcal{T}_q$.* Let $\mathcal{T}$ be a torsor. Each stalk $\mathcal{T}_x$ is nonempty by condition 2, and we choose an element $\tau_x$ in it. For $t \in \mathcal{T}(V)$ let $\varphi(t) = (t_x - \tau_x)_{x \in V} \in \mathcal{I}(V)$. Then $\varphi(t + f) = \varphi(t) + f$. So $p(\varphi(t))$ does not depend on the section $t$. These elements on the sets $U_i$ agree on the overlaps, and they glue to a section $q \in \mathcal{Q}(X)$. Now $\varphi$ is a morphism of torsors $\mathcal{T} \to \mathcal{T}_q$, so it is an isomorphism.

   *When $\mathcal{T}_q \cong \mathcal{T}_{q'}$.* If $q' = q + p(a)$ with $a \in \mathcal{I}(X)$, then $g \mapsto g + a$ is an isomorphism. Conversely let $\psi : \mathcal{T}_q \to \mathcal{T}_{q'}$ be an isomorphism. The section $\psi(g) - g$ of $\mathcal{I}$ does not depend on $g$, so these sections glue to an $a \in \mathcal{I}(X)$ with $p(a) = q' - q$.

   So $c(\mathcal{T}_q) = \delta_{\mathcal{I}}(q)$ defines a bijection, and it is the only one with the property for the sequence of $\mathcal{I}$.

   *Other sequences.* Let $\mathcal{T} = \mathcal{T}_s$ for a sequence with $\mathcal{G}$ and $\mathcal{H}$, and let $\varphi : \mathcal{T}_s \to \mathcal{I}$ and $q$ be as above. Embed $\mathcal{F}$ in $\mathcal{I} \oplus \mathcal{G}$ by $f \mapsto (f, f)$, with the quotient $\mathcal{E}$. The local sections $(\varphi(g), g)$ for $g \in \mathcal{T}_s(V)$ have the same image in $\mathcal{E}$, so they give a section $e \in \mathcal{E}(X)$. The two projections of $\mathcal{I} \oplus \mathcal{G}$ are the identity on $\mathcal{F}$, and they send $e$ to $q$ and to $s$. Connecting maps are natural, so $\delta(s) = \delta(e) = \delta_{\mathcal{I}}(q) = c(\mathcal{T}_s)$.
2. Let $\mathcal{T}$ and $\mathcal{T}'$ have sections $t_i$ and $t'_i$ over the $U_i$. If their classes are equal, we can change the $t'_i$ so that the cocycles are equal. Then the isomorphisms $t_i + f \mapsto t'_i + f$ over the $U_i$ agree on the overlaps, and $\mathcal{T} \cong \mathcal{T}'$. Now let $(c_{ij})$ be a cocycle. Put
$$ \mathcal{T}(V) = \Bigl\{ (f_i) \in \prod_i \mathcal{F}(U_i \cap V) : f_i - f_j = c_{ij} \ \text{ on } U_i \cap U_j \cap V \Bigr\} , $$ {#eq:shfc-glued-torsor}
   where $f \in \mathcal{F}(V)$ acts by addition to all $f_i$. This is a sheaf with condition 1. Over $U_k$ it has the section $t_k = (c_{ik})_i$, since $c_{ik} - c_{jk} = c_{ij}$. The difference $t_k - t_l$ is $c_{ik} - c_{il} = c_{lk}$ in every place $i$, so the cocycle of $\mathcal{T}$ is $(c_{ij})$.

   For the sum write $\mathcal{T} \cong \mathcal{T}_q$ and $\mathcal{T}' \cong \mathcal{T}_{q'}$. The sections are lifts $g_i$ and $g'_i$ of $q$ and $q'$. Then the $g_i + g'_i$ are lifts of $q + q'$, and $\mathcal{T}_{q + q'}$ has the cocycle $c + c'$. So $c(\mathcal{T}'') = \delta_{\mathcal{I}}(q + q')$, which is the sum of the two classes.
:::

There is no sign in $c(\mathcal{T}_s) = \delta(s)$, where $\delta$ is the connecting map of A10 (@thm:drvf-long-exact). The convention that goes with it is $c_{ij} = t_j - t_i$. In Section 1.1 the lifts were $f_0 = 1$ and $f_1 = 0$, and we took $f_1 - f_0$.

::: example ex:shfc-two-curves (Two curves with two common points)
Let $X = C_1 \cup C_2$ with irreducible closed curves $C_1$ and $C_2$ that meet in exactly two closed points $P$ and $Q$. An example is a line and a conic in the plane. Let $A = \mathbb{Z}/2$. On irreducible spaces the constant sheaf $A$ is flasque. So the sequence of @prop:drvf-mayer-vietoris-closed is
$$ 0 \to H^0(X, A) \to A \oplus A \xrightarrow{\ (a, b) \mapsto (a - b,\ a - b)\ } A \oplus A \to H^1(X, A) \to 0 . $$ {#eq:shfc-two-curves}
Hence $H^1(X, \mathbb{Z}/2) = \mathbb{Z}/2$, and there is one torsor that is not trivial. Take the cover by $U_1 = X \setminus \{Q\}$ and $U_2 = X \setminus \{P\}$. The overlap $X \setminus \{P, Q\}$ is the disjoint union of an open part of $C_1$ and an open part of $C_2$. Let $c_{12}$ be $0$ on the first part and $1$ on the second. The sets $U_1$ and $U_2$ are connected, so a coboundary $b_2 - b_1$ is constant on the overlap, and $c_{12}$ is no coboundary. The torsor is the sheaf of the sections of a ring of four curves over $X$, which is drawn in @fig:shfc-torsor. A walk along $C_1$ from $P$ to $Q$ and back along $C_2$ leads from one copy to the other.
:::

::: example ex:shfc-no-torsor (Too few local solutions)
Let $X$ be a normal integral curve over a field of characteristic other than $2$, with the function field $K$. Let $f$ be a unit on $X$ that is no square in $K$, such as $f = t$ on $\operatorname{Spec} k[t, t^{-1}]$. Let $\mathcal{S}(V)$ be the set of the $s \in \mathcal{O}_X(V)$ with $s^2 = f$. The group $\{1, -1\}$ acts on $\mathcal{S}$, and condition 1 of a torsor holds. But for $V \neq \varnothing$ we have $\mathcal{O}_X(V) \subseteq K$, so $\mathcal{S}(V) = \varnothing$. Condition 2 fails, and $\mathcal{S}$ is no torsor. This fits with $H^1(X, \mathbb{Z}/2) = 0$ on the irreducible space $X$. Open sets of the Zariski topology are too large for square roots.
:::

## Extensions

For $\mathcal{O}_X$-modules there is a second picture of the same group.

::: proposition prop:shfc-ext-one (Extensions of the structure sheaf) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $(X, \mathcal{O}_X)$ be a ringed space and $\mathcal{F}$ an $\mathcal{O}_X$-module.

1. There are natural isomorphisms $\operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{O}_X, \mathcal{F}) \cong H^i(X, \mathcal{F})$ for all $i \geq 0$.
2. The map that sends an extension $\xi : 0 \to \mathcal{F} \to \mathcal{E} \to \mathcal{O}_X \to 0$ to $\delta_\xi(1) \in H^1(X, \mathcal{F})$ is a bijection from the equivalence classes of extensions to $H^1(X, \mathcal{F})$. The split extensions go to $0$.
:::

::: proof

1. Both sides are the right derived functors of $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{O}_X, -) = \Gamma(X, -)$ on $\mathsf{Mod}(\mathcal{O}_X)$ (@def:exto-ext, @thm:shfc-compare).
2. Embed $\mathcal{F}$ in an injective sheaf of modules $\mathcal{I}$ with the quotient $p : \mathcal{I} \to \mathcal{Q}$. Each class in $H^1(X, \mathcal{F})$ is $\delta_{\mathcal{I}}(q)$ for some $q \in \mathcal{Q}(X)$. For such a $q$ let
$$ \mathcal{E}_q = \{ (y, a) \in \mathcal{I} \oplus \mathcal{O}_X : p(y) = aq \} . $$ {#eq:shfc-pullback}
   With $f \mapsto (f, 0)$ and $(y, a) \mapsto a$ it is an extension of $\mathcal{O}_X$ by $\mathcal{F}$, and it maps to the sequence of $\mathcal{I}$. So its class is $\delta_{\mathcal{I}}(q)$, and the map is onto. Conversely let $\xi$ be an extension. Since $\mathcal{I}$ is injective, $\mathcal{F} \to \mathcal{I}$ extends to $u : \mathcal{E} \to \mathcal{I}$. It induces $\mathcal{O}_X \to \mathcal{Q}$, $1 \mapsto q$, and $\delta_\xi(1) = \delta_{\mathcal{I}}(q)$. The map $e \mapsto (u(e), \bar{e})$, with the image $\bar{e}$ of $e$ in $\mathcal{O}_X$, is an equivalence of $\mathcal{E}$ with $\mathcal{E}_q$. Let $\xi'$ have the same class, with $u'$ and $q'$. Then $q' = q + p(b)$ for some $b \in \mathcal{I}(X)$. Replace $u$ by $u + \bar{e}\,b$. Now $q$ becomes $q'$, and both extensions are equivalent to $\mathcal{E}_{q'}$. The class is $0$ exactly for the extensions that are equivalent to $\mathcal{E}_0 = \mathcal{F} \oplus \mathcal{O}_X$.
:::

The sections of $\mathcal{E}$ with the image $1$ in $\mathcal{O}_X$ form the torsor of the same class. So a torsor under a module is the "part over $1$" of an extension.

## Line bundles

Let $\mathcal{O}_X^\times$ be the sheaf of the units of $\mathcal{O}_X$, with multiplication. An invertible sheaf $\mathcal{L}$ gives the $\mathcal{O}_X^\times$-torsor $\mathcal{B}_{\mathcal{L}}$ whose sections over $V$ are the bases of $\mathcal{L}|_V$. A basis times a unit is a basis, two bases differ by a unique unit, and bases exist locally.

::: corollary cor:shfc-picard (Line bundles as classes) {lean="none: the statement uses torsors under a sheaf of groups, which this library has not stated yet"}
Let $X$ be a scheme. The map $\mathcal{L} \mapsto c(\mathcal{B}_{\mathcal{L}})$ is an isomorphism of groups $\operatorname{Pic} X \cong H^1(X, \mathcal{O}_X^\times)$.
:::

::: proof
Bases $e_i$ of $\mathcal{L}$ over a cover $(U_i)$ give the cocycle $c_{ij} = e_j/e_i$. These are the transition functions $g_{ij}$ of @eq:lbd-cocycle, with $e_j = g_{ij}e_i$. By @prop:lbd-transition every cocycle of units comes from an invertible sheaf, two invertible sheaves are isomorphic exactly when their cocycles differ by a coboundary, and tensor products give products of cocycles. Two torsors, or two invertible sheaves, are trivial on a common cover. So the claim follows from @thm:shfc-torsors.
:::

The corollary lets us compare the [[picard-group-of-scheme|Picard groups]] of a scheme and of a thickening with a long exact sequence.

::: proposition prop:shfc-thickening-picard (Line bundles on a thickening) {lean="none: the statement uses the cohomology of the sheaf of units, which this library has not stated yet"}
Let $X$ be a scheme, $\mathcal{I}$ a quasi-coherent sheaf of ideals with $\mathcal{I}^2 = 0$, and $X_0$ the closed subscheme of $\mathcal{I}$. There is an exact sequence
$$ \Gamma(X, \mathcal{O}_X)^\times \to \Gamma(X_0, \mathcal{O}_{X_0})^\times \xrightarrow{\ \delta\ } H^1(X, \mathcal{I}) \to \operatorname{Pic} X \to \operatorname{Pic} X_0 \xrightarrow{\ \delta\ } H^2(X, \mathcal{I}) , $$ {#eq:shfc-thickening-picard}
where $\operatorname{Pic} X \to \operatorname{Pic} X_0$ is $\mathcal{L} \mapsto \mathcal{L}|_{X_0}$. So the kernel of $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$ is the group of the units on $X_0$ modulo those that lift to $X$.
:::

::: proof
The spaces of $X$ and $X_0$ are equal. We show that the sequence of sheaves of abelian groups
$$ 0 \to \mathcal{I} \xrightarrow{\ a \mapsto 1 + a\ } \mathcal{O}_X^\times \to \mathcal{O}_{X_0}^\times \to 1 $$ {#eq:shfc-units}
is exact. For $a, b \in \mathcal{I}(V)$ we have $ab = 0$. So $(1 + a)(1 + b) = 1 + a + b$, and $1 + a$ is a unit with the inverse $1 - a$. The first map is an injective homomorphism, and its image is the kernel of the second. Let $V = \operatorname{Spec} A$ be affine with $\mathcal{I} = \widetilde{I}$, and let $\bar{u}$ be a unit of $A/I$ with the inverse $\bar{v}$. Lifts $u, v \in A$ satisfy $uv = 1 + a$ with $a \in I$. This is a unit, so $u$ is a unit, and the second map is onto.

Now take the long exact sequence and use @cor:shfc-picard for $X$ and $X_0$. Bases of $\mathcal{L}$ restrict to bases of $\mathcal{L}|_{X_0}$, so the map of the groups $H^1$ is the restriction of line bundles.
:::

For example let $X$ be $\mathbb{P}^1_k$ with the sheaf of rings $\mathcal{O} \oplus \mathcal{O}(-2)\varepsilon$ of Section 1.3, so $\mathcal{I} = \mathcal{O}(-2)\varepsilon$. The units on $X_0 = \mathbb{P}^1_k$ are the constants $k^\times$, and they lift. The group $H^2(X, \mathcal{I})$ is $0$ by @thm:shfc-vanishing. With @cor:lbd-pic-pn we get
$$ 0 \to H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) \to \operatorname{Pic} X \to \mathbb{Z} \to 0 . $$ {#eq:shfc-picard-ribbon}
The group on the left is not $0$. So $X$ has line bundles that are not trivial and become trivial on $\mathbb{P}^1_k$.

::: check chk:shfc-torsors

1. Let $\mathcal{T}$ have the cocycle $(c_{ij})$. Which torsor has the cocycle $(-c_{ij})$?
2. Let $X$ be irreducible and $A$ an abelian group. Show from the definition that each torsor under the constant sheaf $\underline{A}$ is trivial.
3. In @eq:shfc-thickening-picard let $X$ be affine. Why is the map on the units onto? What follows for the map $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$?
4. Give the extension of $\mathcal{O}$ by $\mathcal{O}(-2)$ on $\mathbb{P}^1_k$ whose class is $\delta(1)$ for the sequence @eq:shfc-two-points and the section $(1, 0)$ of $\mathcal{O}_Z$. Describe its sections over an open set $V$ as pairs of functions.
:::
