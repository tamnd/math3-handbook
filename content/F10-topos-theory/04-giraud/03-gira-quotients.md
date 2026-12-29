---
title: Equivalence relations and quotients
---

In sets, each surjection $q \colon X \to Q$ is the quotient of $X$ by the relation "same image", and each equivalence relation on $X$ is the relation "same class" of its quotient map. This section states both facts with maps instead of elements and proves them for sheaves.

## Kernel pairs and equivalence relations

::: definition def:gira-equivalence-relation (Equivalence relations and their quotients) {lean="none: Mathlib has effective epimorphisms as CategoryTheory.EffectiveEpi, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with finite limits, and let $X$ be an object of $\mathcal{E}$.

1. The **kernel pair** of a map $f \colon X \to Y$ is the pullback $X \times_Y X$ of $f$ with itself, with its two projections $k_1, k_2 \colon X \times_Y X \to X$.
2. An **internal equivalence relation** on $X$ is a pair of maps $r_1, r_2 \colon R \to X$ with two properties. The map $(r_1, r_2) \colon R \to X \times X$ is a mono. For each object $T$, the set $\{ (r_1 u, r_2 u) : u \colon T \to R \}$ is an equivalence relation on the set $\mathcal{E}(T, X)$.
3. An internal equivalence relation is an **effective equivalence relation** if it has a coequalizer $q \colon X \to Q$ and $(R, r_1, r_2)$ is a kernel pair of $q$.
4. A map $q \colon X \to Q$ is an **effective epimorphism** if it is a coequalizer of its kernel pair.
:::

Since $(r_1, r_2)$ is a mono, $u \mapsto (r_1 u, r_2 u)$ is injective. So the maps $T \to R$ are a relation on the maps $T \to X$, and part 2 asks that this relation be an equivalence relation for each $T$. A kernel pair is an internal equivalence relation. A map $T \to X \times_Y X$ is a pair of maps $u, v \colon T \to X$ with $f u = f v$, and "same composite with $f$" is an equivalence relation. Each effective epimorphism is an epi, since a coequalizer is an epi.

In $\mathsf{Set}$, an internal equivalence relation is an equivalence relation $R \subseteq X \times X$; to see this, take $T = 1$. Its quotient map $q \colon X \to X/R$ has the kernel pair $R$, so $R$ is effective. Each surjection is the quotient by its kernel pair, so it is an effective epi. @fig:gira-kernel-pair shows the kernel pair of a surjection of finite sets.

::: figure fig:gira-kernel-pair {fig=f10-gira-kernel-pair width=0.85}
(a) A surjection $f$ from six points onto three points, with fibers of sizes $3$, $2$ and $1$. (b) The kernel pair as a subset of the $6 \times 6$ grid $X \times X$: one square block for each fiber, with $9 + 4 + 1 = 14$ points. The program computes the kernel pair and checks that it is an equivalence relation whose classes are the fibers.
:::

For presheaves, test with $T = \mathsf{y}(c)$. By the Yoneda lemma (@thm:yon-lemma), a subpresheaf $R \subseteq X \times X$ is an internal equivalence relation exactly when each $R(c)$ is an equivalence relation on $X(c)$.

## A relation in spaces that is not effective

::: example ex:gira-rationals (The rationals acting on the line)
In $\mathsf{Top}$, let $\mathbb{Q}_d$ be the rationals with the discrete topology. Let $R = \mathbb{R} \times \mathbb{Q}_d$ with $r_1(x, s) = x$ and $r_2(x, s) = x + s$. The map $(r_1, r_2)$ is continuous and injective, so it is a mono in $\mathsf{Top}$. A map $T \to R$ is a pair of maps $g \colon T \to \mathbb{R}$ and $s \colon T \to \mathbb{Q}_d$, and $s$ is continuous exactly when it is locally constant. So the relation on $\mathsf{Top}(T, \mathbb{R})$ pairs $g$ with $h$ when $h - g$ is locally constant with rational values. This is an equivalence relation, so $R$ is an internal equivalence relation.

Its coequalizer is the set $\mathbb{R}/\mathbb{Q}$ of the classes $x + \mathbb{Q}$, with the quotient topology. Each class is dense, as @fig:gira-irrational shows. Let $U \subseteq \mathbb{R}$ be a nonempty open set that is a union of classes. Then $U$ contains an interval, and each class meets it. So $U = \mathbb{R}$, and the quotient topology is indiscrete.

The kernel pair of $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Q}$ is the set $K$ of the pairs $(x, y)$ with $y - x \in \mathbb{Q}$, with the topology of a subspace of $\mathbb{R} \times \mathbb{R}$. The map $(r_1, r_2) \colon R \to K$ is a continuous bijection, but not a homeomorphism. The set $\mathbb{R} \times \{0\}$ is open in $R$, and its image is the diagonal of $K$. Each neighborhood of $(0, 0)$ in $K$ contains points $(x, x + s)$ with $s \neq 0$, so the diagonal is not open in $K$. Thus $R$ is not effective.
:::

::: figure fig:gira-irrational {fig=f10-gira-irrational width=0.95}
The line from $0$ to $2$ with points of two classes of $\mathbb{R}/\mathbb{Q}$. The class of $0$ is shown by the rationals with denominator at most $12$. The class of $\sqrt{2}$ is marked and shown by the points $\sqrt{2} + s$ for the same rationals $s$. Both classes meet each interval of the line. The program checks that each of the eight intervals of length $1/4$ in $[0, 2]$ contains points of both classes.
:::

## Sheaves are exact

::: theorem thm:gira-exactness (Quotients of sheaves) {lean="none: Mathlib has related facts on effective epimorphisms in the folder Sites/Coherent, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site.

1. Each internal equivalence relation in $\mathsf{Sh}(\mathcal{C}, J)$ is effective.
2. Each epi of sheaves is an effective epimorphism.
3. The pullback of an epi of sheaves along any map of sheaves is an epi, so it is an effective epimorphism.
:::

::: proof
1. Let $r_1, r_2 \colon R \to F$ be an internal equivalence relation. By @thm:shfs-epi the mono $(r_1, r_2)$ is injective at each stage, so we may take $R$ to be a subsheaf of $F \times F$. Maps $\mathbf{a} \mathsf{y}(c) \to F$ correspond to elements of $F(c)$, by the Yoneda lemma and the adjunction of @thm:shfs-sheafification. With $T = \mathbf{a} \mathsf{y}(c)$, part 2 of @def:gira-equivalence-relation says that $R(c)$ is an equivalence relation on $F(c)$.

   Let $P(c) = F(c)/R(c)$, with the restriction of classes. It is well defined, since $R$ is a subpresheaf. The map $p \colon F \to P$ is a coequalizer of $r_1$ and $r_2$ in $\mathsf{PSh}(\mathcal{C})$, since colimits of presheaves are formed at each stage. By part 2 of @prop:shfs-limits-colimits, $q = \eta p \colon F \to \mathbf{a} P$ is a coequalizer in sheaves.

   Now we find the kernel pair of $q$. Let $x, x' \in F(c)$. By @lem:shfs-unit-local, $\eta p(x) = \eta p(x')$ implies that $p(x)$ and $p(x')$ agree on a covering sieve. Conversely, if they do, then so do $\eta p(x)$ and $\eta p(x')$, which are then equal since $\mathbf{a} P$ is separated. So $q(x) = q(x')$ exactly when the sieve $\{ f \colon (x \cdot f, x' \cdot f) \in R \}$ covers $c$. The subsheaf $R$ of $F \times F$ is closed by @lem:shfs-closed-sub, so this holds exactly when $(x, x') \in R(c)$. Pullbacks of sheaves are formed at each stage (@prop:shfs-limits-colimits), so the kernel pair of $q$ is $R$.

2. Let $\varphi \colon F \to G$ be an epi. Its kernel pair $K$ is the subsheaf of the pairs $(x, x')$ with $\varphi(x) = \varphi(x')$. By the proof of part 1, its coequalizer is $\eta p \colon F \to \mathbf{a}(F/K)$. The presheaf $F/K$ is isomorphic to the image $\varphi(F) \subseteq G$ at each stage, and $\varphi$ is $p$ followed by the inclusion $i \colon \varphi(F) \to G$. This inclusion is injective, and it is locally surjective since $\varphi$ is (@thm:shfs-epi). By @prop:shfs-local-iso, $\mathbf{a} i$ is an isomorphism. So the map $\mathbf{a}(\varphi(F)) \to G$ induced by $i$ is an isomorphism, and $\varphi$ is the coequalizer $\eta p$ followed by it. Thus $\varphi$ is a coequalizer of $K$.

3. Let $\varphi \colon F \to G$ be an epi, let $u \colon H \to G$ be a map, and let $\pi \colon H \times_G F \to H$ be the projection. Let $z \in H(c)$. The sieve $S$ of the $f$ with $u(z) \cdot f \in \varphi(F)$ covers $c$, since $\varphi$ is locally surjective. For $f \in S$, write $u(z) \cdot f = \varphi(x)$. Then $(z \cdot f, x)$ lies in the pullback, which is formed at each stage, so $z \cdot f$ lies in the image of $\pi$. Thus $\pi$ is locally surjective, so it is an epi by @thm:shfs-epi, and an effective epimorphism by part 2.
:::

## Images

In sets, each map is a surjection onto its image followed by an inclusion. The same holds under the conditions of @thm:gira-exactness, with no elements.

::: lemma lem:gira-image (Images) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with finite limits in which each internal equivalence relation is effective and the pullback of an epi is an epi.

1. Each map $f \colon X \to Y$ is $f = m q$ with $q$ an effective epimorphism and $m$ a mono.
2. Let $e \colon A \to B$ be an effective epimorphism and $m \colon C \to D$ a mono, with $m u = v e$ for maps $u \colon A \to C$ and $v \colon B \to D$. Then there is exactly one $d \colon B \to C$ with $d e = u$ and $m d = v$.
3. The mono $m$ of part 1 is the least subobject of $Y$ through which $f$ factors. If $\mathcal{E}$ satisfies (G4) below, then a map that is a mono and an epi is an isomorphism.
:::

::: proof
1. Let $k_1, k_2$ be the kernel pair of $f$. It is an internal equivalence relation, so it has a coequalizer $q \colon X \to I$, and it is the kernel pair of $q$. Since $f k_1 = f k_2$, we get $f = m q$ for one $m \colon I \to Y$. Let $p_1, p_2 \colon I \times_Y I \to I$ be the kernel pair of $m$. The map $q \times q \colon X \times_Y X \to I \times_Y I$ is the composite of $q \times 1 \colon X \times_Y X \to I \times_Y X$ and $1 \times q \colon I \times_Y X \to I \times_Y I$. By @prop:lim-pasting, each of the two is a pullback of $q$, so each is an epi, and so is $q \times q$. Now $p_1 (q \times q) = q k_1 = q k_2 = p_2 (q \times q)$. So $p_1 = p_2$, and $m$ is a mono. The map $q$ is an effective epimorphism, since it is a coequalizer of its kernel pair $k_1, k_2$.

2. Let $k_1, k_2$ be the kernel pair of $e$. Then $m u k_1 = v e k_1 = v e k_2 = m u k_2$, so $u k_1 = u k_2$, since $m$ is a mono. As $e$ is a coequalizer of $k_1$ and $k_2$, there is exactly one $d$ with $d e = u$. Then $m d e = m u = v e$, so $m d = v$, since $e$ is an epi.

3. Let $f = n g$ with a mono $n$. Apply part 2 to $n g = m q$, with $e = q$. It gives $d$ with $n d = m$, so $[m] \le [n]$ in $\operatorname{Sub}(Y)$ (@def:aft-subobject). Now let $f$ be a mono and an epi, and let (G4) hold. Then $f$ is a coequalizer of its kernel pair. The kernel pair of a mono is the pair $1_X, 1_X$, and its coequalizer is $1_X$. So $f$ is an isomorphism.
:::

We call $m$ the *image* of $f$. In sheaves it is the closure of the image at each stage, as in @prop:shfs-subsheaves.

## Two arcs over a circle

Let $X = S^1$ in $\mathbb{C}$. For open $U \subseteq X$ let $F(U)$ be the set of the continuous maps $s \colon U \to S^1$ with $s(z)^2 = z$. This is the sheaf of the sections of the double cover $w \mapsto w^2$ of the circle. On $\mathsf{Open}(X)$ each representable presheaf $\mathsf{y}(U)$ is a sheaf, since $V \le U$ is a property of $V$ that holds on a union when it holds on each member.

::: example ex:gira-double-cover (A double cover as a quotient)
Let $U_1 = X \setminus \{-1\}$ and $U_2 = X \setminus \{1\}$. On $U_1$ write $z = e^{it}$ with $t \in (-\pi, \pi)$, and on $U_2$ with $t \in (0, 2 \pi)$. Each $U_i$ has the two sections $s_i^{\pm}(e^{it}) = \pm e^{it/2}$ of $F$. The overlap $U_1 \cap U_2$ is the union of the upper half $V_+$ and the lower half $V_-$. On $V_+$ the two values of $t$ agree, so $s_1^+ = s_2^+$. On $V_-$ the value of $t$ on $U_2$ is $2\pi$ more than on $U_1$, and $e^{i \pi} = -1$. So $s_2^+ = s_1^-$ on $V_-$.

The four sections give a map $\sigma \colon A = \mathsf{y}(U_1) \sqcup \mathsf{y}(U_1) \sqcup \mathsf{y}(U_2) \sqcup \mathsf{y}(U_2) \to F$. Each section of $F$ on an open set $V$ is $\pm e^{it/2}$ near each point of $V$ in one of the two charts, so $\sigma$ is locally surjective. It is an epi by @thm:shfs-epi, so $F$ is the coequalizer of the kernel pair of $\sigma$ by @thm:gira-exactness. By @lem:gira-sum-pullback, this kernel pair is a sum over the sixteen pairs of summands. The part for two sections $s$ and $s'$ is the sheaf $\mathsf{y}(W)$, with $W$ the open set on which $s = s'$. So $F$ is two copies of each arc, glued as the same copy over $V_+$ and with the copies swapped over $V_-$ (@fig:gira-descent).

This gluing has no global section. A section on $X$ is $s_1^{\varepsilon}$ on $U_1$ and $s_2^{\delta}$ on $U_2$. Then $\varepsilon = \delta$ by $V_+$, and $\varepsilon = -\delta$ by $V_-$. If we glue the same copies over $V_-$ too, the quotient is $1 \sqcup 1$, with two sections on $X$.
:::

::: figure fig:gira-descent {fig=f10-gira-descent width=0.95}
(a) The circle with the two arcs $U_1$ and $U_2$, drawn apart, and their overlap $V_+ \cup V_-$. (b) Two copies of each arc, joined as the same copy over $V_+$ and with the copies swapped over $V_-$. The program computes the four sections $\pm e^{it/2}$ and checks at sample points that they agree as drawn on $V_+$ and on $V_-$.
:::

The example is a case of *descent*. Let $q \colon A \to B$ be a surjection of sets with the kernel pair $K$. A set $Z$ over $B$ gives the set $A \times_B Z$ over $A$. Its two pullbacks to $K$ are both $K \times_B Z$, so they come with a bijection between them, and this bijection is compatible on the triples of $A \times_B A \times_B A$. Conversely, a set over $A$ with such a compatible bijection is the pullback of exactly one set over $B$, up to isomorphism. So a set over a quotient is a set over the cover with gluing data. In a Grothendieck topos the same holds for each epi. The reason is that equivalence relations are effective and that their quotients are stable under pullback. We do not give the proof here. The volume G13 develops descent for modules.

## Four conditions

The facts so far say that a category of sheaves is locally small and satisfies the following four conditions.

- (G1) $\mathcal{E}$ has finite limits.
- (G2) $\mathcal{E}$ has disjoint and stable small coproducts (@def:gira-disjoint).
- (G3) Each internal equivalence relation in $\mathcal{E}$ is effective.
- (G4) Each epi in $\mathcal{E}$ is an effective epimorphism, and the pullback of an epi along any map is an epi.

For $\mathsf{Sh}(\mathcal{C}, J)$ with $\mathcal{C}$ small, (G1) holds by @prop:shfs-limits-colimits. A map of sheaves is a family of functions indexed by the set of the objects of $\mathcal{C}$. So the maps $F \to G$ form a set, and the category is locally small. Conditions (G2) to (G4) are @prop:gira-sums and @thm:gira-exactness. Each condition is a property of the category up to equivalence, so each Grothendieck topos is locally small and satisfies all four. Under (G3) and (G4), the quotient of an equivalence relation stays a quotient after a pullback. Its quotient map is an epi, so its pullback is an epi, and an effective one.

::: check chk:gira-quotients
1. Find the kernel pair of the map $\{1, 2, 3\} \to \{a, b\}$ with $1, 2 \mapsto a$ and $3 \mapsto b$, as a set of pairs.
2. In $\mathsf{Set}$, is the relation $\{ (x, y) : x \le y \}$ on $\{1, 2\}$ an internal equivalence relation?
3. In @ex:gira-rationals, replace $\mathbb{Q}_d$ by $\mathbb{Z}_d$. Is the new relation effective? Use the circle $\mathbb{R}/\mathbb{Z}$.
4. In @ex:gira-double-cover, which open set $W$ belongs to the pair $(s_1^+, s_2^-)$?
:::
