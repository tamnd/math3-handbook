---
title: Immersions
---

## Open and closed immersions

An open subset of a scheme is a scheme in one way only. A closed subset is different: over the point $x = 0$ of a line there are the rings $k[x]/(x)$, $k[x]/(x^2)$, $k[x]/(x^3)$ and so on. So a closed part of a scheme needs a sheaf of functions as part of the data.

::: definition def:fpr-immersions (Immersions)
Let $i : Z \to X$ be a morphism of schemes.

1. $i$ is an **open immersion of schemes** if it is an isomorphism of $Z$ onto an open subscheme of $X$.
2. $i$ is a **closed immersion of schemes** if $i(Z)$ is closed in $X$, the map $i : Z \to i(Z)$ is a homeomorphism, and the homomorphism of sheaves $\mathcal{O}_X \to i_*\mathcal{O}_Z$ is surjective.
3. $i$ is an **immersion of schemes** if it is a closed immersion $Z \to U$ followed by an open immersion $U \to X$.

A **closed subscheme** of $X$ is a closed immersion $i : Z \to X$. Two closed immersions $i$ and $i'$ give the same closed subscheme if $i' = i \circ u$ for an isomorphism $u$.
:::

::: lean def:fpr-immersions
:::

A homomorphism of sheaves is surjective when it is surjective on all stalks. Let $i : Z \to i(Z)$ be a homeomorphism onto a closed set. The stalk of $i_*\mathcal{O}_Z$ at $x = i(z)$ is $\mathcal{O}_{Z, z}$, and at a point outside of $i(Z)$ it is $0$. So the third part of condition 2 says that $\mathcal{O}_{X, i(z)} \to \mathcal{O}_{Z, z}$ is surjective for each $z \in Z$. In particular $z$ and $i(z)$ have the same residue field.

The conditions of an open or closed immersion can be tested on the members of an open cover of $X$. If $X = \bigcup_j U_j$ and each $i^{-1}(U_j) \to U_j$ is a closed immersion, then so is $i$. This is true because "closed", "homeomorphism onto the image" and the condition on the stalks are local on $X$.

::: pitfall pit:fpr-surjective-sheaf (Surjective on stalks)
A closed immersion need not be surjective on global functions. Let $Z$ be the union of the two closed points $0$ and $\infty$ of $\mathbb{P}^1_k$, with $\mathcal{O}(Z) = k \times k$. The only global functions on $\mathbb{P}^1_k$ are the constants, so $k \to k \times k$ is not surjective. For an affine $X$ the next theorem excludes this.
:::

## Closed subschemes of an affine scheme

::: theorem thm:fpr-closed-affine (Closed subschemes of an affine scheme) {lean="none: the proof is long and is left to a later pass"}
Let $X = \operatorname{Spec} A$.

1. For each ideal $I$ of $A$ the morphism $\operatorname{Spec} A/I \to X$ is a closed immersion with the image $V(I)$.
2. Let $i : Z \to X$ be a closed immersion. Then $Z$ is affine, and $A \to \Gamma(Z, \mathcal{O}_Z)$ is surjective. With its kernel $I$ we have $Z = \operatorname{Spec} A/I$ as a closed subscheme.
3. So $I \mapsto \operatorname{Spec} A/I$ is a bijection from the ideals of $A$ to the closed subschemes of $X$. The morphism $\operatorname{Spec} A/J \to X$ factors through $\operatorname{Spec} A/I$ exactly when $I \subseteq J$.
:::

The ideal $I = A$ belongs to the empty scheme, and $I = (0)$ belongs to $X$.

::: proof
1. By part 1 of @prop:aff-closed the map is a homeomorphism onto the closed set $V(I)$. The homomorphism on the stalks at a prime $\mathfrak{p} \in V(I)$ is $A_{\mathfrak{p}} \to A_{\mathfrak{p}}/IA_{\mathfrak{p}}$, which is surjective.
2. Let $B = \Gamma(Z, \mathcal{O}_Z)$, and let $\varphi : A \to B$ be the homomorphism of $i$. We have $i^{-1}(D(g)) = Z_{\varphi(g)}$ for $g \in A$ by @eq:aff-preimage.

   *Affine pieces of the form $Z_{\varphi(g)}$.* Let $x \in X$. We look for $g \in A$ with $x \in D(g)$ and $Z_{\varphi(g)}$ affine. If $x \notin i(Z)$, there is a basic open set $D(g)$ around $x$ that does not meet the closed set $i(Z)$. Then $Z_{\varphi(g)} = \varnothing$, which is the affine scheme of the zero ring. If $x = i(z)$, take an affine open neighbourhood $W$ of $z$ in $Z$. Since $i$ is a homeomorphism onto its image, $i(W) = i(Z) \cap O$ for an open set $O$ of $X$. Take $g$ with $x \in D(g) \subseteq O$. Then $Z_{\varphi(g)} = i^{-1}(D(g)) \subseteq W$. So $Z_{\varphi(g)}$ is the basic open set of the function $\varphi(g)|_W$ in the affine scheme $W$, and it is affine.

   *The scheme $Z$ is affine.* The sets $D(g)$ of the first step cover $X$, and $X$ is quasi-compact (@prop:prsp-quasi-compact). So finitely many of them, $D(g_1), \dots, D(g_n)$, cover $X$. Then $g_1, \dots, g_n$ generate the ideal $A$. The elements $\varphi(g_1), \dots, \varphi(g_n)$ generate the ideal $B$, since $\varphi$ sends an equation $1 = \sum_j c_jg_j$ to such an equation in $B$. The sets $Z_{\varphi(g_j)}$ are affine. By @thm:schm-affine-criterion $Z$ is affine, so $Z = \operatorname{Spec} B$.

   *The homomorphism $\varphi$ is surjective.* By @prop:lclz-exact-local it is enough that $A_{\mathfrak{p}} \to B_{\mathfrak{p}} = B \otimes_A A_{\mathfrak{p}}$ is surjective for each prime $\mathfrak{p}$ of $A$. The primes of $B_{\mathfrak{p}}$ are the primes $\mathfrak{q}'$ of $B$ with $\varphi^{-1}(\mathfrak{q}') \subseteq \mathfrak{p}$. This condition says that $\mathfrak{p}$ lies in the closure of the point $i(\mathfrak{q}')$. If $\mathfrak{p} \notin i(Z)$, there is no such $\mathfrak{q}'$, because $i(Z)$ is closed. So $B_{\mathfrak{p}} = 0$. If $\mathfrak{p} = i(\mathfrak{q})$, then $\mathfrak{q}$ lies in the closure of $\mathfrak{q}'$, because $i$ is a homeomorphism onto $i(Z)$. So $\mathfrak{q}' \subseteq \mathfrak{q}$. Hence $B_{\mathfrak{p}}$ is a local ring in which the elements of $B \setminus \mathfrak{q}$ are units, and $B_{\mathfrak{p}} = B_{\mathfrak{q}}$. The homomorphism $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ is the homomorphism of $i$ on stalks, which is surjective.

   So $\varphi$ gives an isomorphism $A/I \to B$, and $\operatorname{Spec} B \to \operatorname{Spec} A/I$ is an isomorphism over $X$.
3. By part 2 each closed subscheme comes from an ideal. Part 4 of @prop:aff-closed is the statement about factoring. If $I$ and $J$ give the same closed subscheme, then $I \subseteq J$ and $J \subseteq I$.
:::

@fig:fpr-closed shows closed subschemes of one line. For a line over a field $k$ the ideals other than $(0)$ are the ideals $(F)$ with a monic $F$. So the closed subschemes that are not the whole line are the finite sets of closed points with a multiplicity at each point. In several variables there is more: the ideals $(x, y^2)$ and $(x^2, xy, y^2)$ of $k[x, y]$ have the same zero set as $(x, y)$.

::: figure fig:fpr-closed {fig=g13-fpr-closed width=0.95}
Closed subschemes of the line $\operatorname{Spec} k[x]$ and their ideals. A larger ideal gives a smaller subscheme. A disc around a point stands for a multiplicity.
:::

::: corollary cor:fpr-closed-pieces (Closed subschemes on affine pieces) {lean="none: the proof is long and is left to a later pass"}
Let $i : Z \to X$ be a closed immersion and $U = \operatorname{Spec} A$ an affine open set of $X$. Then $i^{-1}(U) = \operatorname{Spec} A/I$ for an ideal $I$ of $A$. In particular $i^{-1}(U)$ is affine. A morphism $g : T \to X$ factors through $i$ in at most one way.
:::

::: proof
The restriction $i^{-1}(U) \to U$ is a closed immersion, and @thm:fpr-closed-affine applies. For the last sentence let $h, h' : T \to Z$ with $i \circ h = i \circ h' = g$. On $g^{-1}(U)$ they are equal by part 3 of @prop:aff-closed, and the sets $g^{-1}(U)$ cover $T$.
:::

## Composition and base change

::: proposition prop:fpr-immersions (Immersions under composition and base change)
1. The composite of two closed immersions is a closed immersion. The base change of a closed immersion is a closed immersion.
2. The same holds for open immersions and for immersions.
3. An open immersion followed by a closed immersion is an immersion.
:::

::: proof
1. *Composition.* For $Z \to Y \to X$ and an affine open set $\operatorname{Spec} A$ of $X$ the preimages in $Y$ and $Z$ are $\operatorname{Spec} A/I$ and $\operatorname{Spec} A/J$ with $I \subseteq J$. So the composite is a closed immersion over the members of an affine cover of $X$.

   *Base change.* Let $i : Z \to X$ be a closed immersion and $g : X' \to X$. Take affine open sets $U = \operatorname{Spec} A$ of $X$ and $U' = \operatorname{Spec} A'$ of $X'$ with $g(U') \subseteq U$. Let $i^{-1}(U) = \operatorname{Spec} A/I$. By @lem:fpr-open and @lem:fpr-affine the preimage of $U'$ in $Z \times_X X'$ is the spectrum of $A/I \otimes_A A' = A'/IA'$. So it is a closed subscheme of $U'$. The sets $U'$ cover $X'$.
2. For open immersions the composition is clear from the definition, and the base change is in @ex:fpr-open-intersection. An immersion $Z \to U \to X$ has the base change $Z' \to g^{-1}(U) \to X'$, a closed immersion followed by an open one. For the composition of immersions we need part 3.
3. Let $V \to Z$ be an open immersion and $Z \to X$ a closed immersion. Since $Z$ has the topology of a subset of $X$, there is an open set $O \subseteq X$ with $V = Z \cap O$. Then $V \to O$ is the base change of $Z \to X$ to $O$, so it is a closed immersion. It is followed by the open immersion $O \to X$.

*Part 2, composition of immersions.* Let $Y \to V \to Z \to U \to X$ be closed, open, closed and open. By part 3 we can replace $V \to Z \to U$ by $V \to O \to U$, closed and then open. Now $Y \to V \to O$ is a closed immersion and $O \to U \to X$ is an open immersion.
:::

::: lean prop:fpr-immersions
:::

The order in the definition of an immersion matters. By part 3 the other order gives immersions too. But not each immersion is an open immersion followed by a closed one. The Stacks project has a counterexample, with a $Z$ that is not reduced in a scheme $X$ that is not Noetherian [@stacksproject2026, Tag 01QW]. In @sec:fpr-reduced we see that the two orders agree when $Z$ is reduced.

## Intersections

::: definition def:fpr-intersection (Intersection of closed subschemes) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $Z$ and $Z'$ be closed subschemes of $X$. Their **scheme-theoretic intersection** is $Z \cap Z' = Z \times_X Z'$.
:::

By @prop:fpr-immersions the morphisms $Z \times_X Z' \to Z' \to X$ make it a closed subscheme of $X$. A morphism to $X$ factors through $Z \cap Z'$ exactly when it factors through $Z$ and through $Z'$. By @prop:fpr-points its underlying set is the intersection of the two sets. On affine pieces it is given by the sum of the two ideals (@exr:fpr-sum-ideals).

::: example ex:fpr-conic-lines (A conic and the lines through a point)
Let $k$ be a field. The conic $Q$ with the equation $x^2 = yz$ and the line $L_c$ with the equation $y = cz$, $c \in k$, are closed subschemes of $\mathbb{P}^2_k$. On each of the three affine pieces one coordinate is $1$, and the equation generates an ideal. On an overlap two such equations differ by a unit, so the ideals agree there. The pieces glue to one closed subscheme, as in the proof of @lem:fpr-ideals in the next section. On the piece $z = 1$ they have the ideals $(y - x^2)$ and $(y - c)$. A point with $z = 0$ on both has $x^2 = 0$ and $y = 0$, so there is none. Hence
$$ Q \cap L_c = \operatorname{Spec} k[x]/(x^2 - c) . $$ {#eq:fpr-conic-line}
All lines $L_c$ go through the point $(1 : 0 : 0)$, which is not on $Q$. For $k = \mathbb{R}$ and $c > 0$ the intersection has two points, for $c < 0$ it is one point with the residue field $\mathbb{C}$. The line $L_0$ is a tangent line, and $Q \cap L_0 = \operatorname{Spec} k[x]/(x^2)$ remembers this (@fig:fpr-nonreduced-intersection). The ring in @eq:fpr-conic-line has dimension $2$ in all cases. This is the number $2 \cdot 1$ of Bézout's theorem, without a special rule for tangents.
:::

::: figure fig:fpr-nonreduced-intersection {fig=g13-fpr-nonreduced-intersection width=0.95}
The conic $y = x^2$ in the piece $z = 1$ with the lines $y = 1$, $y = 0$ and $y = -1$. The intersections are two points, one double point, and one point with the residue field $\mathbb{C}$, which the real picture does not show.
:::

::: check chk:fpr-immersions
1. Which closed subschemes of $\operatorname{Spec}\mathbb{Z}$ have the underlying set $\{(2), (3)\}$?
2. Is $\operatorname{Spec} k[x, 1/x] \to \operatorname{Spec} k[x]$ a closed immersion, an open immersion or neither?
3. Let $i$ be a closed immersion and an open immersion. What can you say about its image?
4. Find the intersection of the curves $y = x^3$ and $y = 0$ in $\mathbb{A}^2_k$. How many points has it, and what is the dimension of its ring over $k$?
:::
