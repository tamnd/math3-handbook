---
title: Toposes from frames
---

A space gives a frame of open sets, and a frame $L$ gives the topos $\mathsf{Sh}(L, J)$ for the join topology of @prop:gtop-join-topology. Which toposes come from frames? Giraud's theorem answers with a generating set of a special kind.

An object $U$ of $\mathcal{E}$ is *subterminal* if the map $U \to 1$ is a mono. Then there is at most one map from each object into $U$. The subterminal objects up to isomorphism are the elements of $\operatorname{Sub}(1)$.

::: definition def:gira-localic (Localic topos) {lean="none: this chapter has no Lean ties"}
A Grothendieck topos is **localic** if it is equivalent to $\mathsf{Sh}(L, J)$ for a frame $L$ with its join topology.
:::

::: theorem thm:gira-localic (Localic toposes) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a Grothendieck topos.

1. $\operatorname{Sub}(1)$ is a frame. The join of a family is the image of the sum of its members, and the meet of two members is their pullback.
2. $\mathcal{E}$ is localic exactly when the subterminal objects generate $\mathcal{E}$. Then $\mathcal{E} \simeq \mathsf{Sh}(\operatorname{Sub}(1), J)$ with the join topology.
:::

::: proof
1. By @prop:gira-well-powered, $\operatorname{Sub}(1)$ is a set, and we choose a subterminal object in each class. Let $(V_i)$ be a family of subterminal objects. By @lem:gira-image, the map $\coprod_i V_i \to 1$ factors as an epi followed by a mono $V \to 1$, and $V$ is the least subobject of $1$ through which each $V_i$ factors. So $V = \bigvee_i V_i$, and $\operatorname{Sub}(1)$ is a complete lattice. The pullback $U \times V$ of two subobjects of $1$ is their meet. For distributivity, pull back the epi $\coprod_i V_i \to V$ along the mono $U \times V \to V$. The pullback of $V_i$ is $U \times V_i$, by the pasting law (@prop:lim-pasting). By (G2) and (G4), the result is an epi $\coprod_i (U \times V_i) \to U \times V$. So $U \wedge \bigvee_i V_i = \bigvee_i (U \wedge V_i)$, and $\operatorname{Sub}(1)$ is a frame.

2. Let the subterminal objects generate, and let $\mathcal{G}$ be the chosen subterminal objects. Between two of them there is at most one map, and a map $U \to V$ exists exactly when $U \le V$. So $\mathcal{C}_{\mathcal{G}}$ is the poset $\operatorname{Sub}(1)$. A family $(V_i \to U)$ is jointly epic exactly when $\coprod_i V_i \to U$ is an epi. By @lem:gira-image this holds exactly when the image is $U$, that is, when $\bigvee_i V_i = U$. So $J_{\mathcal{G}}$ is the join topology, and @thm:gira-giraud gives $\mathcal{E} \simeq \mathsf{Sh}(\operatorname{Sub}(1), J)$.

   Conversely, let $\mathcal{E} \simeq \mathsf{Sh}(L, J)$ with the join topology. The top element $\top$ is terminal in $L$, so $\mathsf{y}(\top)$ is terminal in $\mathsf{PSh}(L)$. Each $\mathsf{y}(a)$ is a subobject of $\mathsf{y}(\top)$, since $\mathsf{y}(a)(b)$ has one element if $b \le a$ and is empty if not. The sheaves $\mathbf{a}\,\mathsf{y}(a)$ generate (@ex:gira-generators). They are subterminal, since $\mathbf{a}$ preserves finite limits (@thm:shfs-sheafification) and so keeps monos and the terminal object. An equivalence keeps subterminal objects and generating sets.
:::

The argument of the converse uses no frame laws. For each poset $P$ with a topology $J$, the sheaves $\mathbf{a}\,\mathsf{y}(p)$ are subterminal and generate. So $\mathsf{Sh}(P, J)$ is localic, and by part 2 it is equivalent to the sheaves on the frame $\operatorname{Sub}(1)$, which can differ from $P$.

::: example ex:gira-localic (Localic and not localic)
1. *A set.* Let $I$ be a set. The slice $\mathsf{Set}/I$ is equivalent to $\mathsf{Set}^I$, the families of sets. Its subterminal objects are the subsets of $I$, and the one point subsets generate. It is the topos of sheaves on the discrete space $I$.
2. *Sierpiński space.* Let $S = \{0, 1\}$ with the open sets $\varnothing$, $\{1\}$ and $S$. A sheaf $F$ has $F(\varnothing) = 1$, and the sheaf condition gives no other constraint. So a sheaf is a map of sets $F(S) \to F(\{1\})$, and $\mathsf{Sh}(S)$ is the category of the maps of sets.
3. *A group.* Let $G$ be a nontrivial group, and let $\mathcal{E}$ be the topos of the sets with a left action of $G$. A subterminal $G$-set is empty or a point. The identity of $G$ and the map $x \mapsto xg$ for some $g \ne 1$ are two different $G$-maps $G \to G$. A point has no map to $G$, so the only map from a subterminal object into $G$ is the map from $\varnothing$, and it does not separate the two. So $\mathcal{E}$ is not localic.
4. *Graphs.* The topos of graphs is not localic (@exr:gira-graph-subterminal).
:::

In part 3 the generators $\{G\}$ have many maps between them, and the site is not a poset. This is the first sign that a topos is more than a space.

A continuous map $X \to Y$ gives a map of frames $\mathsf{Open}(Y) \to \mathsf{Open}(X)$. For frames $L$ and $M$, the maps of frames $M \to L$ correspond to the geometric morphisms $\mathsf{Sh}(L) \to \mathsf{Sh}(M)$, up to isomorphism. Chapter 7 defines geometric morphisms, and Section 7.5 proves this statement. So the localic toposes with their geometric morphisms carry the same information as the locales of Chapter 2 with their maps. Locales sit inside toposes as spaces sit inside locales.

::: check chk:gira-localic
1. In the topos of sheaves on a space $X$, what are the subterminal objects, and what is $\operatorname{Sub}(1)$?
2. In part 2 of @ex:gira-localic, list the subterminal sheaves as maps of sets.
3. Let $P$ be the poset $\{a, b, c\}$ with $a < c$ and $b < c$, with the trivial topology. List the elements of $\operatorname{Sub}(1)$ in $\mathsf{PSh}(P)$.
:::
