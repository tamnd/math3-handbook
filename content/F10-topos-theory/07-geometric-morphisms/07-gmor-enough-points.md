---
title: Enough points
---

A sheaf on a space is known when its stalks and germs are known. A map of sheaves is an isomorphism when it is one on each stalk. This section asks which toposes have this property, finds a test for it on a site, and gives a topos that has no point at all.

::: definition def:gmor-enough-points (Enough points) {lean="none: this chapter has no Lean ties"}
A class $\mathcal{P}$ of points of a topos $\mathcal{E}$ *separates maps* if two maps $f, g \colon X \to Y$ with $p^\ast f = p^\ast g$ for all $p \in \mathcal{P}$ are equal. The topos $\mathcal{E}$ has **enough points** if the class of all its points separates maps.
:::

A separating class also detects isomorphisms. Let $f$ be a map such that each $p^\ast f$ is a bijection, and let $k_1, k_2$ be the kernel pair of $f$. Each $p^\ast$ preserves pullbacks, so $p^\ast k_1, p^\ast k_2$ is the kernel pair of $p^\ast f$, and $p^\ast k_1 = p^\ast k_2$. So $k_1 = k_2$, and $f$ is a mono. Thus it is enough to treat monos. Let $m \colon X \to Y$ be a mono such that each $p^\ast m$ is a bijection, and let $u, v \colon Y \to Y \sqcup_X Y$ be the two maps into the pushout of $m$ along itself. The functor $p^\ast$ preserves pushouts, and the pushout of a bijection along itself has equal maps, so $p^\ast u = p^\ast v$. So $u = v$, and then $m$ is an epi. In a topos of sheaves a mono that is an epi is an isomorphism (@cor:shfs-balanced).

## A test on the site

Let $(\mathcal{C}, J)$ be a small site and $\mathcal{E} = \mathsf{Sh}(\mathcal{C}, J)$. For a point $p$, let $A_p = p^\ast \mathbf{a} \mathsf{y}$, the continuous flat functor of $p$ (@thm:gmor-continuous). The composite of $p$ with the inclusion into presheaves has the inverse image $p^\ast \mathbf{a}$. So $p^\ast \mathbf{a} P \cong P \otimes_{\mathcal{C}} A_p$ for each presheaf $P$, by @thm:gmor-diaconescu. For a sieve $S$ on $c$, the map $S \otimes A_p \to \mathsf{y}(c) \otimes A_p = A_p(c)$ is injective, since $p^\ast \mathbf{a}$ preserves monos. By @eq:gmor-tensor-relation its image is
$$ S_p = \bigcup_{f \colon d \to c, \ f \in S} A_p(f)\bigl(A_p(d)\bigr) \subseteq A_p(c) . $$ {#eq:gmor-sieve-stalk}
So $p^\ast \mathbf{a}(S \to \mathsf{y}(c))$ is a bijection exactly when $S_p = A_p(c)$. Continuity of $A_p$ says that $S_p = A_p(c)$ when $S$ covers.

::: proposition prop:gmor-enough-points (A test for enough points) {lean="none: this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a small site and $\mathcal{P}$ a class of points of $\mathsf{Sh}(\mathcal{C}, J)$. The following are equivalent.

1. $\mathcal{P}$ separates maps.
2. For each object $c$ and each sieve $S$ on $c$, $S \in J(c)$ if and only if $S_p = A_p(c)$ for all $p \in \mathcal{P}$.
:::

::: proof
*1 implies 2.* One direction of 2 is continuity. Let $S$ be a sieve with $S_p = A_p(c)$ for all $p \in \mathcal{P}$, and let $m = \mathbf{a}(S \to \mathsf{y}(c))$. It is a mono, since $\mathbf{a}$ preserves monos, and each $p^\ast m$ is a bijection. By the remark after the definition, $m$ is an isomorphism. So $S \in J(c)$ (@prop:shfs-local-iso).

*2 implies 1.* Let $f, g \colon X \to Y$ be maps of sheaves with $p^\ast f = p^\ast g$ for all $p \in \mathcal{P}$. Let $x \in X(c)$, and let $S$ be the sieve of the $h \colon d \to c$ with $f(x \cdot h) = g(x \cdot h)$. As a presheaf, $S$ is the pullback along $\hat{x} \colon \mathsf{y}(c) \to X$ of the equalizer $Q \to X$ of $f$ and $g$. The functor $p^\ast \mathbf{a}$ preserves pullbacks and equalizers, and $\mathbf{a} X \cong X$. So $p^\ast \mathbf{a} Q$ is the equalizer of $p^\ast f = p^\ast g$, which is all of $p^\ast X$, and its pullback $p^\ast \mathbf{a}(S \to \mathsf{y}(c))$ is a bijection. Thus $S_p = A_p(c)$ for each $p$, and $S \in J(c)$ by 2. Now $f(x) \cdot h = g(x) \cdot h$ for all $h \in S$, and $Y$ is a sheaf, so $f(x) = g(x)$.
:::

::: corollary cor:gmor-set-of-points (A set of points is enough) {lean="none: this chapter has no Lean ties"}
If $\mathsf{Sh}(\mathcal{C}, J)$ has enough points, then a set of points separates maps.
:::

::: proof
The pairs $(c, S)$ with $S$ a sieve on $c$ and $S \notin J(c)$ form a set, since $\mathcal{C}$ is small. By the proposition for the class of all points, each pair has a point $p$ with $S_p \neq A_p(c)$. By @thm:gmor-continuous, points are given by continuous flat functors $\mathcal{C} \to \mathsf{Set}$. For each pair, the functors whose points have this property form a nonempty class, and its members of least rank form a set. With the axiom of choice, choose one member of this set for each pair, and take its point. The set of these points satisfies condition 2, so it separates maps.
:::

The test is easy to run on two sites.

1. *A site that is not subcanonical.* On $\mathbb{G}$, let the sieves $\{s, t\}$ on $E$ and the maximal sieves cover. A sheaf $X$ has $X(E) \to X(V) \times X(V)$, $e \mapsto (e \cdot s, e \cdot t)$, bijective: each ordered pair of vertices has exactly one edge. So $X \mapsto X(V)$ is an equivalence of the sheaves with $\mathsf{Set}$, and $\mathsf{y}(E)$, with one edge and two vertices, is not a sheaf. Of the two points of the graphs, $\mathbb{G}(V, -)$ is continuous: the images of $\{1_V\}$ under $s$ and $t$ fill $\mathbb{G}(V, E) = \{s, t\}$. The point $\mathbb{G}(E, -)$ fails, since $\mathbb{G}(E, V) = \varnothing$ gives $S_p = \varnothing$. Condition 2 holds for the one point $\operatorname{ev}_V$: the empty sieve on $V$ gives $S_p = \varnothing \neq \{1_V\}$, and the empty sieve and the sieves $\{s\}$ and $\{t\}$ on $E$ give $S_p \neq \{s, t\}$.
2. *The empty sieve.* If the empty sieve covers $c$, then $A_p(c) = \varnothing$ for each point. For a space, $c = \varnothing$ has the empty cover, and each stalk of $\mathsf{y}(\varnothing)$ is empty. Conversely, condition 2 says that $c$ has the empty cover when $A_p(c) = \varnothing$ for all $p \in \mathcal{P}$.

For a space $X$, the stalks at the points of $X$ separate maps. Let $f_x = g_x$ for all $x$, and let $s \in F(U)$. Each $x \in U$ has an open $W \ni x$ with $f(s)|_W = g(s)|_W$, since the germs agree. These $W$ cover $U$, so $f(s) = g(s)$. So $\mathsf{Sh}(X)$ has enough points. For a presheaf topos the points $\operatorname{ev}_c$ separate maps, since maps of presheaves are equal when they are equal at each stage.

## A topos with no point

::: proposition prop:gmor-no-points (A topos without points) {lean="none: this chapter has no Lean ties"}
Let $B$ be a complete Boolean algebra, with the join topology. If $\mathsf{Sh}(B)$ has a point, then $B$ has an atom. So $\mathsf{Sh}(B)$ has no point when $B$ has no atom, and also when $B$ is trivial.
:::

::: proof
As $\mathsf{Set} \simeq \mathsf{Sh}(\{0, 1\})$, a point gives a map of frames $\varphi \colon B \to \{0, 1\}$ (@prop:gmor-frames). Let $F = \{ b : \varphi(b) = 1 \}$ and $a = \bigwedge F$. For $b \in F$, $\varphi(b) \wedge \varphi(\neg b) = \varphi(0) = 0$, so $\varphi(\neg b) = 0$. Now $\neg a = \bigvee_{b \in F} \neg b$ in a complete Boolean algebra, and $\varphi$ preserves joins, so $\varphi(\neg a) = 0$. From $\varphi(a) \vee \varphi(\neg a) = \varphi(1) = 1$ we get $\varphi(a) = 1$. So $a \in F$ and $a \neq 0$.

Let $0 \leq b \leq a$. If $\varphi(b) = 1$, then $b \in F$, so $a \leq b$ and $b = a$. If $\varphi(b) = 0$, then $a = b \vee (a \wedge \neg b)$ gives $\varphi(a \wedge \neg b) = 1$. So $a \leq a \wedge \neg b \leq \neg b$, and $b \leq a \wedge \neg a = 0$. Thus $a$ is an atom. If $B$ is trivial, then $0 = 1$, and $\varphi(0) = 0 \neq 1 = \varphi(1)$ is impossible.
:::

Let $B$ be the regular open sets of $\mathbb{R}$, the frame of @ex:gtop-pointless. It is a complete Boolean algebra (@prop:gtop-regular-elements). Its meets are intersections, but its joins are not unions: $(0, 1) \vee (1, 2) = \operatorname{int}\overline{(0, 1) \cup (1, 2)} = (0, 2)$. It has no atom, as @ex:gtop-pointless shows by halving intervals. @fig:gmor-atomless draws both facts. So $\mathsf{Sh}(B)$ has no point. It is not trivial: the subterminal objects $\mathsf{y}(0)$ and $\mathsf{y}(1)$ differ. So its points do not separate the inclusion $\mathsf{y}(0) \to \mathsf{y}(1)$ from an isomorphism, and $\mathsf{Sh}(B)$ does not have enough points. Barr's theorem in the notes explains why such toposes still behave well [@barr1974].

::: figure fig:gmor-atomless {fig=f10-gmor-atomless width=0.9}
Regular open sets of the line. Top: the join of $(0, 1)$ and $(1, 2)$ in the Boolean algebra is $(0, 2)$, since the closure of the union contains $1$. Bottom: the intervals $(0, 1) \supset (0, 1/2) \supset (0, 1/4) \supset \cdots$ are nonzero and get smaller, so no regular open set is an atom. A point would give a smallest member of a filter, and none exists. The program computes the interior of the closure for unions of intervals with rational ends and checks both rows.
:::

::: check chk:gmor-enough-points
Let $P = \{0, 1\}$ with $0 \leq 1$, so that $\mathsf{PSh}(P)$ is the topos of maps of sets. Its points are $\operatorname{ev}_0$ and $\operatorname{ev}_1$. Use condition 2 to show that the sieve $\{0\}$ on $1$ does not cover in the trivial topology.
:::
