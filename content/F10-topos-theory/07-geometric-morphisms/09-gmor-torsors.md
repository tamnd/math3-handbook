---
title: Slices, étale morphisms and torsors
---

Two more families of geometric morphisms have a simple description. The maps into a slice $\mathcal{E}/X$ are the global elements of one object. The maps into the topos of $G$-sets are the torsors of $G$. As in Section 7.3, $\mathcal{E}$ and $\mathcal{F}$ are Grothendieck toposes.

## Maps into a slice

Let $X$ be an object of $\mathcal{E}$, and let $\pi_X \colon \mathcal{E}/X \to \mathcal{E}$ be the geometric morphism with $\pi_X^\ast = X^\ast$, $Y \mapsto (X \times Y \to X)$ (@ex:gmor-examples). Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism. A *map over* $\mathcal{E}$ from $f$ to $\pi_X$ is a pair $(g, \gamma)$ of a geometric morphism $g \colon \mathcal{F} \to \mathcal{E}/X$ and an isomorphism $\gamma \colon g^\ast X^\ast \Rightarrow f^\ast$. An arrow $(g, \gamma) \to (g', \gamma')$ is a transformation $\alpha \colon g^\ast \Rightarrow g'^\ast$ with $\gamma' \circ \alpha X^\ast = \gamma$. These form the category $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$.

::: proposition prop:gmor-slice-maps (Maps into a slice) {lean="none: this chapter has no Lean ties"}
The category $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$ is equivalent to the set $\mathcal{F}(1, f^\ast X)$, as a category with only identity arrows.
:::

::: proof
In $\mathcal{E}/X$ the terminal object is $1_X \colon X \to X$, and the diagonal gives a global element $\delta \colon 1_X \to X^\ast X$. Each object $(Y, p)$ is a pullback in $\mathcal{E}/X$:
$$ (Y, p) \cong 1_X \times_{X^\ast X} X^\ast Y , $$ {#eq:gmor-slice-pullback}
along $\delta$ and $1 \times p \colon X \times Y \to X \times X$. Indeed, the pairs $(x, y)$ with $x = p(y)$ form a copy of $Y$.

*From maps to elements.* Send $(g, \gamma)$ to $s = \gamma_X \circ g^\ast(\delta) \colon 1 \to f^\ast X$. Here $g^\ast 1_X = 1$, since $g^\ast$ is lex.

*From elements to maps.* For $s \colon 1 \to f^\ast X$, let $g^\ast(Y, p) = 1 \times_{f^\ast X} f^\ast Y$, the pullback of $f^\ast p$ along $s$. It preserves finite limits, since $f^\ast$ does and limits commute with limits. Colimits in $\mathcal{E}/X$ are formed in $\mathcal{E}$, $f^\ast$ preserves them, and pullback along $s$ preserves them, since it has a right adjoint (@thm:etop-pullback-functor). The slice $\mathcal{E}/X$ is a Grothendieck topos (@thm:gira-slice), so $g^\ast$ has a right adjoint (@cor:gira-adjoint). Also $g^\ast X^\ast Z = 1 \times_{f^\ast X} (f^\ast X \times f^\ast Z) \cong f^\ast Z$, naturally in $Z$, which gives $\gamma$.

*The composites.* Starting from $s$, the map $g^\ast(\delta)$ is the map $1 \to 1 \times_{f^\ast X} (f^\ast X \times f^\ast X) \cong f^\ast X$ with the component $s$, so we get $s$ back. Starting from $(g, \gamma)$, apply the lex $g^\ast$ to @eq:gmor-slice-pullback and use $\gamma$. This gives $g^\ast(Y, p) \cong 1 \times_{f^\ast X} f^\ast Y$, natural in $(Y, p)$ and compatible with $\gamma$.

*Arrows.* Let $\alpha \colon (g, \gamma) \to (g', \gamma')$. Then $\alpha_{1_X}$ is the identity of $1$, and naturality at $\delta$ gives $\gamma'_X g'^\ast(\delta) = \gamma'_X \alpha_{X^\ast X} g^\ast(\delta) = \gamma_X g^\ast(\delta)$. So arrows exist only between objects with the same $s$. On the objects $X^\ast Y$, $\alpha$ is fixed by $\gamma$ and $\gamma'$. By @eq:gmor-slice-pullback and naturality, $\alpha$ is fixed on all objects. So there is at most one arrow. Two objects with the same $s$ are both isomorphic to the object built from $s$, so exactly one arrow joins them.
:::

A geometric morphism $h \colon \mathcal{F} \to \mathcal{E}$ is an **étale geometric morphism** if there are an object $X$ and an equivalence $e \colon \mathcal{F} \to \mathcal{E}/X$ with $\pi_X e \cong h$. For a local homeomorphism $q \colon Y \to Z$ of spaces, $\mathsf{Sh}(Y) \to \mathsf{Sh}(Z)$ is étale, with the sheaf of the sections of $q$ as the object. @ex:gira-double-cover-slice proves this for the double cover of the circle. We do not prove the general case [@maclanemoerdijk1992], and nothing below rests on it. For $\mathcal{F} = \mathsf{Set}$ and a point $p$ of $\mathcal{E}$, the proposition says that the points of $\mathcal{E}/X$ over $p$ are the elements of the stalk $X_p$.

## Torsors

Let $G$ be a group. As in Section 7.6, $\mathsf{PSh}(G)$ is the topos of right $G$-sets. A functor $G \to \mathcal{E}$ is an object $T$ with a *left action*: maps $g \cdot - \colon T \to T$ with $(g h) \cdot t = g \cdot (h \cdot t)$ and $1 \cdot t = t$. Let $\Delta G = \coprod_{g \in G} 1$, the constant sheaf. Since $\coprod_g T \cong \Delta G \times T$ (@lem:gira-sum-pullback), a left action is a map $\Delta G \times T \to T$ with the usual laws.

::: definition def:gmor-torsor (Torsor in a topos) {lean="none: this chapter has no Lean ties"}
A **torsor in a topos** $\mathcal{E}$ for $G$, or a left $G$-torsor, is an object $T$ with a left action of $G$ such that $T \to 1$ is an epi and the map
$$ m \colon \coprod_{g \in G} T \to T \times T , \qquad m \text{ on the summand } g = (1, g \cdot -) , $$
is an isomorphism. With the maps that respect the action, the torsors form a category $\mathsf{Tors}_G(\mathcal{E})$.
:::

So $T$ is locally not empty, and locally two elements differ by exactly one $g$. In $\mathsf{Set}$ a torsor is a nonempty set with a free and transitive action. The *trivial torsor* is $\Delta G$, with $G$ acting on the index. A torsor is trivial exactly when it has a global element (@exr:gmor-torsor-section).

::: theorem thm:gmor-torsors (Torsors classify maps into G-sets) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$ for a small site. Then $\mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(G)) \simeq \mathsf{Tors}_G(\mathcal{E})$.
:::

::: proof
By @thm:gmor-diaconescu and @thm:gmor-filtering, the left side is equivalent to the filtering functors $G \to \mathcal{E}$ and their transformations. A transformation of functors $G \to \mathcal{E}$ is a map that respects the action. We show that $A$ with $A(\ast) = T$ is filtering exactly when $T$ is a torsor.

(F1) says that $T \to 1$ is an epi.

(F2) asks that the maps $(u \cdot -, u' \cdot -) \colon T \to T \times T$ are jointly epic. Each is $(1, u' u^{-1} \cdot -)$ composed with the isomorphism $u \cdot -$. So (F2) says that the maps $(1, g \cdot -)$ are jointly epic, that is, $m$ is an epi.

(F3) holds for $g = g'$, since $h = 1$ is allowed and $A(1)$ is the identity of the equalizer $T$. For $g \neq g'$ there is no $h$ with $g h = g' h$, so (F3) asks that the empty family is jointly epic onto $\operatorname{Eq}(g \cdot -, g' \cdot -)$. So this equalizer is $0$. Now sums in $\mathcal{E}$ are disjoint and pullbacks distribute over them (@lem:gira-sum-pullback). So the kernel pair of $m$ is the sum over the pairs $(g, g')$ of the pullbacks of the summands. The pullback for $(g, g')$ is $\operatorname{Eq}(g \cdot -, g' \cdot -)$, which is $T$ when $g = g'$. So $m$ is a mono exactly when these equalizers are $0$ for $g \neq g'$, that is, exactly when (F3) holds. A map of sheaves that is a mono and an epi is an isomorphism (@cor:shfs-balanced).
:::

For $\mathcal{E} = \mathsf{Set}$ we find again the one point of $\mathsf{PSh}(G)$ from Section 7.6. For the trivial group, $\mathsf{PSh}(1) \simeq \mathsf{Set}$, and a torsor is an object $T$ with $T \to 1$ an epi and $T \to T \times T$ an isomorphism, that is, $T \cong 1$. So each topos has exactly one map to $\mathsf{Set}$, as @prop:gmor-to-sets says.

::: example ex:gmor-circle-torsors (Torsors on the circle)
Let $G = \mathbb{Z}/2$ and $\mathcal{E} = \mathsf{Sh}(S^1)$. Let $F$ be the sheaf of sections of the double cover $p(w) = w^2$ of @ex:gira-double-cover-slice, with the action $s \mapsto -s$. On an open arc $U \neq S^1$ the cover is trivial, so $F$ restricted to $U$ is the trivial torsor, and $m$ is a bijection on the sections over each open $V \subseteq U$. The arcs cover $S^1$. For each open $V$, the sections of both sides of $m$ over $V$ are the matching families on the sets $V \cap U$, so $m$ is a bijection over $V$. Thus $m$ is an isomorphism, and $F \to 1$ is an epi. Thus $F$ is a torsor. It has no global element, since a continuous square root of $w$ on the whole circle does not exist. So $F$ is not trivial, and $\mathsf{Sh}(S^1)$ has at least two maps to $\mathsf{PSh}(\mathbb{Z}/2)$ that are not isomorphic. @fig:gmor-torsor draws this torsor. For a general $G$ the torsors on the circle correspond to the conjugacy classes of $G$ (@exr:gmor-circle-conjugacy).
:::

::: figure fig:gmor-torsor {fig=f10-gmor-torsor width=0.9}
The nontrivial torsor for $\mathbb{Z}/2$ on the circle. The double cover $w \mapsto w^2$ is drawn as a closed curve that runs twice around the circle. Over each short arc there are two sections, swapped by the action. Going once around the circle swaps them, so no global section exists. The program follows a square root of $e^{i\theta}$ while $\theta$ runs once around the circle and checks that it ends at the other root.
:::

::: check chk:gmor-torsors
Let $G = \mathbb{Z}/2$ and $\mathcal{E} = \mathsf{Set}/\{a, b\}$. Describe a torsor as a pair of sets with actions. How many maps $\mathcal{E} \to \mathsf{PSh}(G)$ are there up to isomorphism?
:::
