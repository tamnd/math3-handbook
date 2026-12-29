---
title: Exercises
---

::: exercise exr:gira-kernel-four {level=1}
Let $q \colon \{1, 2, 3, 4\} \to \{a, b\}$ send $1, 2, 3$ to $a$ and $4$ to $b$. List the kernel pair of $q$ as a set of pairs, and check that $q$ is its coequalizer.
:::

::: exercise exr:gira-pointed {level=1}
In the category of pointed sets, the sum of $X$ and $Y$ is the wedge $X \vee Y$, the disjoint union with the two base points identified. Show that the two injections are monos and that their pullback is initial. Then show that sums are not stable: pull back the sum $1 \vee 1$ along a map $X \to 1$.
:::

::: exercise exr:gira-preorder {level=1}
Let $\mathcal{E}$ be a preorder that satisfies (G2) and has a terminal object $1$. Show that the two injections $1 \to 1 \sqcup 1$ are equal, that $1$ is initial, and that each object is initial. Conclude that $\mathcal{E}$ is equivalent to the category with one object and one arrow.
:::

::: exercise exr:gira-zero-object {level=2}
Let $\mathcal{E}$ have a zero object $0$ and stable small sums. Show that each object $A$ is a sum of two copies of itself, with both injections equal to $1_A$. Use the maps $A \to 0 \to A$ to conclude that $A \cong 0$.
:::

::: exercise exr:gira-cring {level=2}
In $\mathsf{CRing}$, the sum of $A$ and $B$ is $A \otimes_{\mathbb{Z}} B$ (@exr:lim-cring-coproduct). Show that the sum of $\mathbb{Q}$ and $\mathbb{Q}$ is $\mathbb{Q}$ with both injections the identity, and that the sum of $\mathbb{Z}/2$ and $\mathbb{Z}/3$ is the zero ring. Which part of @def:gira-disjoint fails in each case?
:::

::: exercise exr:gira-set-op {level=2}
Show that $\mathsf{Set}^{\mathrm{op}}$ is not a Grothendieck topos. Find its initial object, and show that it is not strict.
:::

::: exercise exr:gira-groups {level=2}
Show that each internal equivalence relation $R \subseteq G \times G$ in the category of groups is the kernel pair of the quotient map $G \to G/N$, with $N = \{ g : (g, 1) \in R \}$. Which condition of Giraud fails for groups?
:::

::: exercise exr:gira-graph-generators {level=2}
Decide which of the following sets generate.

1. In the topos of graphs: $\{\mathsf{y}(V)\}$, $\{\mathsf{y}(E)\}$, $\{\mathsf{y}(V), \mathsf{y}(E)\}$, and $\{\mathsf{y}(V) \sqcup \mathsf{y}(E)\}$. Show that no set with one element generates.
2. In the topos of reflexive graphs, presheaves on the category with objects $V$, $E$, arrows $s, t \colon V \to E$ and $r \colon E \to V$ with $r s = r t = 1_V$: the set $\{\mathsf{y}(E)\}$.
3. For a group $G$: the set $\{G\}$ in the topos of $G$-sets.
:::

::: exercise exr:gira-countable {level=2}
Let $\mathcal{E}$ be the category of the countable sets, finite or countably infinite. Show that $\mathcal{E}$ satisfies (G1), (G3), (G4) and (G5), and that (G2) fails.
:::

::: exercise exr:gira-product {level=2}
Let $(\mathcal{C}, J)$ and $(\mathcal{D}, K)$ be small sites. Make the disjoint union $\mathcal{C} \sqcup \mathcal{D}$ a site, and show that its sheaves form the product $\mathsf{Sh}(\mathcal{C}, J) \times \mathsf{Sh}(\mathcal{D}, K)$. Conclude that the product of two Grothendieck toposes is one.
:::

::: exercise exr:gira-arrows {level=2}
Let $\mathcal{E}$ be the category of the maps $A \to B$ of sets, with commutative squares as maps. Show that the objects $\varnothing \to 1$ and $1 \to 1$ generate $\mathcal{E}$. Find the site $\mathcal{C}_{\mathcal{G}}$ and its topology $J_{\mathcal{G}}$, and compare with part 2 of @ex:gira-localic.
:::

::: exercise exr:gira-graph-subterminal {level=2}
Find the subterminal graphs, and show that they form a chain with three elements. Find two different maps of graphs that no map from a subterminal graph separates. Conclude that the topos of graphs is not localic.
:::

::: exercise exr:gira-slice-epi {level=2}
Let $\mathcal{E}$ have finite products, and let $X$ be an object. Show that a map $h$ of $\mathcal{E}/X$ is an epi of $\mathcal{E}/X$ exactly when it is an epi of $\mathcal{E}$. For one direction, compare two maps $u, v \colon B \to Y$ through the maps $(u, p)$ and $(v, p)$ from $B$ to $Y \times X$, where $p \colon B \to X$ is the structure map.
:::

::: exercise exr:gira-colimit-generators {level=3}
Let $\mathcal{E}$ be a Grothendieck topos with a generating set $\mathcal{G}$, and let $X$ be an object. Take the category of pairs $(c, x)$ with $c \in \mathcal{G}$ and $x \colon c \to X$. An arrow $(d, y) \to (c, x)$ is an arrow $k \colon d \to c$ with $x k = y$. Let $D$ be the diagram on this category that sends $(c, x)$ to $c$. Show that the maps $x$ form a colimit cocone of $D$ with vertex $X$. Use @lem:gira-restricted-yoneda.
:::

::: exercise exr:gira-chaus-pretopos {level=3}
Show that $\mathsf{CHaus}$ is a pretopos (@def:gira-pretopos). Use that an epi of compact Hausdorff spaces is onto. Use also that the quotient of a compact Hausdorff space by a closed equivalence relation is compact Hausdorff.
:::

::: exercise exr:gira-limits-direct {level=3}
Let $\mathcal{E}$ satisfy (G1) to (G5), and let $f, g \colon X \to Y$. Build a coequalizer of $f$ and $g$ without @thm:gira-giraud, in four steps.

1. Let $R_0$ be the image (@lem:gira-image) of the map $X \sqcup X \sqcup Y \to Y \times Y$ that is $(f, g)$, $(g, f)$ and the diagonal on the three summands.
2. Let $R_{n+1}$ be the image of $R_n \times_Y R_n \to Y \times Y$, the composite of $R_n$ with itself.
3. Let $R$ be the image of $\coprod_n R_n \to Y \times Y$. Show that $R$ is an internal equivalence relation. Use (G4) to compare $R \times_Y R$ with the pieces $R_n \times_Y R_m$.
4. Show that the quotient of $R$ given by (G3) is a coequalizer of $f$ and $g$.
:::

::: exercise exr:gira-adjoint-sheaf {level=4 source=artingrothendieckverdier1972}
This exercise proves @cor:gira-adjoint without the special adjoint functor theorem, by the route of SGA 4, Exposé IV, 1.4 and 1.5. Let $\mathcal{E}$ be a Grothendieck topos with a generating set $\mathcal{G}$, let $\mathcal{D}$ be locally small, and let $F \colon \mathcal{E} \to \mathcal{D}$ preserve small colimits.

1. Let $S$ be a sieve on $c$ in $\mathcal{C}_{\mathcal{G}}$ that is jointly epic. Show that $c$ is the colimit of the domains of the arrows of $S$, over $S$ as a category. Cover the pullbacks $\operatorname{dom} f \times_c \operatorname{dom} g$ by generators.
2. For an object $D$ of $\mathcal{D}$, show that $c \mapsto \mathcal{D}(F c, D)$ is a sheaf on $(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$.
3. Use @thm:gira-giraud to find an object $G D$ with $\mathcal{E}(c, G D) \cong \mathcal{D}(F c, D)$, naturally in $c \in \mathcal{G}$. Use @exr:gira-colimit-generators to extend this to $\mathcal{E}(X, G D) \cong \mathcal{D}(F X, D)$ for each object $X$. Show that the bijection is natural in $X$, and conclude with the dual of @thm:adj-universal-arrows.
:::

::: exercise exr:gira-lean-disjoint {level=2 lean=true}
In Lean with Mathlib, prove that each coproduct of a family of types is disjoint, as an instance of `CategoryTheory.Limits.CoproductDisjoint`. Use `Cofan.inj_injective_of_isColimit` and `Cofan.eq_of_inj_apply_eq_of_isColimit` from the file `Limits/Types/Coproducts`.
:::

## Talk about it

1. *Teach it.* Explain to a friend why abelian groups are not a topos. Start with the diagonal of $\mathbb{Z} \oplus \mathbb{Z}$, and say which of the two tests of Section 4.1 it fails.
2. Giraud's conditions ask for sums and quotients, but not for coequalizers of arbitrary pairs. Why is this a sensible choice? Discuss with @exr:gira-limits-direct.
3. A topos with a generating set of subterminal objects is a locale in disguise (Section 4.8). What does a topos with only one generator, such as the topos of the $G$-sets, have that a space does not?
4. Project: extend the package `examples/F10/quotients` to compute the sum of two finite graphs and the pullback of a sum along a map. Check on small examples that sums of graphs are disjoint and stable, as @prop:gira-sums says.
