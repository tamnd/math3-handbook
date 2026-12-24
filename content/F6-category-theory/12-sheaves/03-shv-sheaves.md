---
title: Sheaves
---

This section defines sheaves by two conditions on covers, and writes them as one equalizer. It shows that functions with a local condition form sheaves, gives presheaves that fail each condition, and describes the sheaves on discrete, Sierpiński and finite spaces.

## Locality and gluing

A [[open-cover|cover]] of an open set $U$ is a family of open sets $U_i$, indexed by a set $I$, with union $U$. A family of sections $s_i \in F(U_i)$ is compatible when $s_i|_{U_i \cap U_j} = s_j|_{U_i \cap U_j}$ for all $i, j \in I$, as in @eq:shv-compatible.

::: definition def:shv-sheaf (Sheaf)
A presheaf $F$ on a space $X$ is a **sheaf** when for each open set $U$ and each cover of $U$ by open sets $U_i$:

1. (locality) two sections $s, t \in F(U)$ with $s|_{U_i} = t|_{U_i}$ for each $i$ are equal;
2. (gluing) for each compatible family $s_i \in F(U_i)$ there is a section $s \in F(U)$ with $s|_{U_i} = s_i$ for each $i$.

The second condition is the **gluing axiom**. The sheaves on $X$ form the full subcategory $\mathsf{Sh}(X)$ of $\mathsf{PSh}(X)$. A sheaf of abelian groups is a presheaf of abelian groups that is a sheaf of sets.
:::

::: lean def:shv-sheaf
:::

Locality makes the section $s$ of the gluing axiom unique. The empty set has the empty cover, with $I = \varnothing$. It has exactly one family, the empty one, which is compatible. So locality says that $F(\varnothing)$ has at most one element, and gluing says that it has at least one. A sheaf has a one-point set $F(\varnothing)$.

A cover that contains $U$ itself imposes no condition. If $U_k = U$, then $s|_{U_k} = s$, so locality holds. A compatible family glues to $s = s_k$, since $s_k|_{U_i} = s_k|_{U_k \cap U_i} = s_i|_{U_k \cap U_i} = s_i$.

## The equalizer

Fix a cover of $U$ by open sets $U_i$. Let $e$ restrict a section to each $U_i$, and let $p$ and $q$ restrict the $i$-th and the $j$-th entry of a family to $U_i \cap U_j$:
$$ F(U) \xrightarrow{e} \prod_{i \in I} F(U_i) \rightrightarrows \prod_{(i, j) \in I \times I} F(U_i \cap U_j) , \qquad p((s_k)_k)_{ij} = s_i|_{U_i \cap U_j} , \quad q((s_k)_k)_{ij} = s_j|_{U_i \cap U_j} . $$ {#eq:shv-equalizer}

::: theorem thm:shv-equalizer (The sheaf condition as an equalizer)
A presheaf $F$ on $X$ is a sheaf exactly when, for each cover of each open set, the map $e$ of @eq:shv-equalizer is an equalizer of $p$ and $q$ (@def:lim-equalizer).
:::

::: proof
By @eq:shv-restriction, $p(e(s))_{ij} = (s|_{U_i})|_{U_i \cap U_j} = s|_{U_i \cap U_j} = q(e(s))_{ij}$, so $p \circ e = q \circ e$. By @prop:lim-set, an equalizer of $p$ and $q$ in $\mathsf{Set}$ is the inclusion of the set of the families $t$ with $p(t) = q(t)$, the compatible families. So $e$ is an equalizer exactly when it is a bijection onto this set. It is injective exactly when locality holds for the cover, and its image is the set of the compatible families exactly when gluing holds.
:::

::: lean thm:shv-equalizer
:::

@fig:shv-equalizer draws the equalizer, and tests it for one cover on the span space.

::: figure fig:shv-equalizer {fig=f6-shv-equalizer width=0.95}
The sheaf condition as an equalizer. Left: for a cover of $U$ by open sets $U_i$, the map $e \colon F(U) \to \prod F(U_i)$ restricts a section to each $U_i$. The two maps $p, q \colon \prod F(U_i) \rightrightarrows \prod F(U_i \cap U_j)$ restrict the $i$-th and the $j$-th entry to $U_i \cap U_j$. $F$ is a sheaf when $e$ is an equalizer of $p$ and $q$ for each cover. Right: the cover of $\{a, b\}$ by $\{a\}$ and $\{b\}$ in the span space. Since $\{a\} \cap \{b\} = \varnothing$, all $4$ pairs are compatible. For the presheaf $F$ of open subsets, $e$ is a bijection onto them. For the constant presheaf $P$ with the value $\{0, 1\}$, $e$ hits only the $2$ pairs $(0, 0)$ and $(1, 1)$.
:::

The forgetful functor from abelian groups to sets is a right adjoint, so it preserves equalizers (@thm:adj-preserves-limits), and a bijective homomorphism is an isomorphism. So a presheaf of abelian groups is a sheaf exactly when the diagrams @eq:shv-equalizer are equalizers of abelian groups.

## Sheaves of functions

::: proposition prop:shv-continuous (Sheaves of maps and of sections)
Let $X$ and $Y$ be spaces. The presheaf $C(-, Y)$ of continuous maps on $X$ is a sheaf. For a continuous map $p \colon E \to X$, the presheaf $\Gamma(-, p)$ of the sections of $p$ is a sheaf. The presheaf $D$ of differentiable functions on $\mathbb{R}$ is a sheaf.
:::

::: proof
Two maps on $U$ that agree on each $U_i$ agree at each point of $U$, so locality holds. For a compatible family of continuous maps $s_i \colon U_i \to Y$, let $s(x) = s_i(x)$ for any $i$ with $x \in U_i$. Compatibility makes this independent of $i$. For an open set $W \subseteq Y$, the preimage $s^{-1}(W)$ is the union of the open sets $s_i^{-1}(W)$, so $s$ is continuous (@def:mcont-continuous). If each $s_i$ is a section of $p$, then $p(s(x)) = p(s_i(x)) = x$, so $s$ is a section. If each $s_i$ is differentiable, then $s$ agrees with $s_i$ on the open set $U_i$ around $x$, so $s$ is differentiable at $x$ with $s'(x) = s_i'(x)$.
:::

::: lean prop:shv-continuous
:::

The presheaf $O$ of open subsets is isomorphic to $C(-, S)$, so it is a sheaf. The same proof works for each class of functions that is cut out by a local condition: smooth functions, holomorphic functions on open sets of $\mathbb{C}$, and solutions of a differential equation.

::: example ex:shv-non-sheaves (Presheaves that are not sheaves)
1. *Bounded functions.* Locality holds for the presheaf $B$ of bounded continuous functions on $\mathbb{R}$, since its sections are functions. Gluing fails for the cover of $\mathbb{R}$ by the intervals $(n - 1, n + 1)$ of @fig:shv-opening.
2. *Constants.* Let $|A| \ge 2$. On $\mathbb{R}$, cover $U = (0, 1) \cup (2, 3)$ by its two intervals, and pick sections $a \ne b$ in $P_A$ over them. The family is compatible, since the overlap is empty and $P_A(\varnothing)$ is a point. No element of $P_A(U) = A$ restricts to both, so gluing fails. On the span space, the cover of $\{a, b\}$ by $\{a\}$ and $\{b\}$ fails in the same way, as in @fig:shv-equalizer.
3. *Too many sections.* On the discrete space $\{p, q\}$, let $F(\{p, q\}) = \{0, 1\}$ and let $F$ be a point on the other open sets. Gluing holds, but locality fails for the cover by $\{p\}$ and $\{q\}$, since $0$ and $1$ have the same restrictions.
:::

If $P_A(\varnothing)$ were $A$ with $|A| \ne 1$, the empty cover by itself would make $P_A$ fail to be a sheaf. Whether $P_A$ is a sheaf with a point at $\varnothing$ depends on the connected open sets.

::: proposition prop:shv-constant-connected (When the constant presheaf is a sheaf) {lean="none: the gluing of compatible constant families over a connected open set by a clopen argument and the converse with two disjoint open sets, with the constant presheaf as a functor on open sets, take over 150 lines"}
Let $|A| \ge 2$. The constant presheaf $P_A$ on $X$ is a sheaf exactly when each nonempty open set of $X$ is [[top-connected-space|connected]].
:::

::: proof
Suppose that each nonempty open set is connected, and let $(a_i)$ be a compatible family for a cover of $U \ne \varnothing$. Call $i$ and $j$ linked when $U_i \cap U_j \ne \varnothing$, so that $a_i = a_j$, and join linked indices into classes. The union of the $U_i$ in one class and the union of the $U_i$ in all the other classes are open and disjoint, so $U$ connected gives one class of nonempty sets $U_i$. So all the $a_i$ with $U_i \ne \varnothing$ are equal to one $a \in A$, which glues them. Locality holds, since $P_A(U) \to P_A(U_i)$ is the identity for $U_i \ne \varnothing$. Conversely, if $U = V \cup W$ with $V$ and $W$ open, disjoint and nonempty, then two elements $a \ne b$ over $V$ and $W$ form a compatible family that does not glue.
:::

## Sheaves on small spaces

On a discrete space the sheaf condition reduces everything to the points.

::: proposition prop:shv-discrete (Sheaves on a discrete space) {lean="none: the equivalence between sheaves on a discrete space and families of sets, with the product formula from unique gluing, is long"}
Let $X$ be a discrete space. Restriction to the one-point sets gives an equivalence from $\mathsf{Sh}(X)$ to the category $\mathsf{Set}^X$ of the families of sets $(A_x)_{x \in X}$, and a sheaf has $F(U) \cong \prod_{x \in U} F(\{x\})$.
:::

::: proof
Cover $U$ by its points. Distinct points have empty intersections, and $F(\varnothing)$ is a point, so each family is compatible. The sheaf condition for this cover says that $F(U) \to \prod_{x \in U} F(\{x\})$ is a bijection. A morphism $\varphi$ of sheaves is fixed by its components $\varphi_{\{x\}}$, by naturality and locality, and any family of maps $A_x \to B_x$ gives a morphism $\prod_{x \in U} A_x \to \prod_{x \in U} B_x$. Conversely, the presheaf $U \mapsto \prod_{x \in U} A_x$ with the projections as restriction maps is a sheaf: a family over a cover is compatible exactly when it agrees at the points of the overlaps.
:::

On the Sierpiński space, the point $0$ lies only in the open set $S$, so each cover of $S$ contains $S$. Each cover of $\{1\}$ contains $\{1\}$. A cover that contains the whole set imposes no condition, so only the empty cover of $\varnothing$ counts.

::: proposition prop:shv-sierpinski (Sheaves on the Sierpiński space) {lean="none: the sheaf condition on the Sierpiński space and the equivalence with the category of arrows between sets are long"}
A presheaf $F$ on the Sierpiński space $S$ is a sheaf exactly when $F(\varnothing)$ is a point. So a sheaf on $S$ is a map of sets $F(S) \to F(\{1\})$, and $\mathsf{Sh}(S)$ is equivalent to the category of the maps of sets, with commutative squares as morphisms.
:::

The program confirms this. It lists the $36$ presheaves on $S$ whose sets have $1$ or $2$ elements, and finds $8$ sheaves among them, the presheaves with a one-point set $F(\varnothing)$.

On a finite space, each point $x$ has the smallest open set $U_x$, and each open set $U$ is covered by the sets $U_x$ with $x \in U$. The sheaf condition for this cover already fixes $F(U)$.

::: proposition prop:shv-finite (Sheaves on a finite space) {lean="none: sheaves on a finite space are functors on the least open sets of the points, and both directions and the extension are long"}
Let $X$ be a finite space and $F$ a sheaf on $X$. For each open set $U$, the map $s \mapsto (s|_{U_x})_{x \in U}$ is a bijection from $F(U)$ onto the set of the families $(s_x)_{x \in U}$ with $s_x \in F(U_x)$ and $s_x|_{U_y} = s_y$ for all $y \in U_x$. Each functor on the sets $U_x$ with their inclusions extends in this way to a sheaf.
:::

::: proof
By the sheaf condition, $F(U)$ is in bijection with the compatible families for the cover by the sets $U_x$. If $y \in U_x$, then $U_y \subseteq U_x$, so compatibility at $U_x \cap U_y = U_y$ gives $s_x|_{U_y} = s_y$. Conversely, if the family satisfies this condition, then $U_x \cap U_y$ is covered by the sets $U_z \subseteq U_x \cap U_y$. There $s_x|_{U_z} = s_z = s_y|_{U_z}$, so locality gives compatibility on $U_x \cap U_y$. For the second claim, define $F(U)$ as the set of these families, with restriction by forgetting entries. Families over a cover that agree on overlaps agree at each point, so they glue to one family. On $U_x$ a family is fixed by its entry at $x$, so the new sheaf has the given values on the sets $U_x$.
:::

So $F(U)$ is the limit of the sets $F(U_x)$ over $x \in U$. The sheaf is the right Kan extension (@def:kan-right) of its values on the sets $U_x$ along their inclusion into $\mathsf{Open}(X)^{\mathrm{op}}$.

::: example ex:shv-span (Sheaves on the span space)
On the span space, $U_a = \{a\}$, $U_b = \{b\}$ and $U_c = X$. By @prop:shv-finite, a sheaf is given by the two restriction maps $F(\{a\}) \leftarrow F(X) \to F(\{b\})$, a span of sets, and $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$. The presheaf $O$ of @fig:shv-presheaf has $|O(\{a, b\})| = 4 = 2 \cdot 2$. The program lists the $904$ presheaves whose sets have $1$ or $2$ elements, and $26$ of them are sheaves.
:::

## Checking the sheaf condition

On a finite space a program can test every cover. The function `Covers` lists the sets of open subsets of $U$ with union $U$, and the function `Families` lists the compatible families of a cover by choosing one entry at a time.

::: algorithm alg:shv-check (Check the sheaf condition on a finite space)
1. for each open set $U$ and each cover of $U$ by open sets $U_1, \dots, U_k$
2. | for each $s \in F(U)$, compute the family $(s|_{U_1}, \dots, s|_{U_k})$
3. | if two sections give the same family, report that locality fails
4. | list the compatible families, choosing $s_i \in F(U_i)$ to agree with $s_1, \dots, s_{i-1}$ on the overlaps
5. | if there are more compatible families than sections, report that gluing fails
6. report that $F$ is a sheaf
:::

::: lean alg:shv-check
:::

```go file=examples/F6/sheaf/sheaf.go region=check
seen := map[string]bool{}
for x := 0; x < p.Size[p.Index(u)]; x++ {
    key := make([]int, len(cover))
    for i, v := range cover {
        key[i] = p.Restrict(u, v, x)
    }
    if seen[fmt.Sprint(key)] {
        ok, why = false, fmt.Sprintf("locality fails for the cover %b of %b", cover, u)
        return false
    }
    seen[fmt.Sprint(key)] = true
}
if fams := p.Families(cover); len(fams) != len(seen) {
    ok, why = false, fmt.Sprintf("gluing fails for the cover %b of %b", cover, u)
    return false
}
```

The families of line 2 are compatible, by the proof of @thm:shv-equalizer. So when they are distinct and as many as the compatible families, $e$ is a bijection onto the compatible families. An open set with $m$ open subsets has at most $2^m$ covers, and the span space has $32$ covers in all. By @prop:shv-finite, the covers by the sets $U_x$ would suffice for a sheaf, but the program tests all covers, as the definition asks.

The program also checks @prop:shv-constant-connected on all $29$ topologies on $3$ points. The constant presheaf with the value $\{0, 1\}$ is a sheaf on $16$ of them, exactly those on which each nonempty open set is connected.

::: check chk:shv-sheaves
1. Is the presheaf of constant functions $\mathbb{R} \to \mathbb{R}$ on $\mathbb{R}$, with a point over $\varnothing$, a sheaf on the space $\mathbb{R}$?
2. On the Sierpiński space, is $F(S) = \{0, 1\}$, $F(\{1\}) = \{0\}$ and $F(\varnothing) = \{0\}$ a sheaf?
3. On the span space, how many elements does $F(\{a, b\})$ have for a sheaf with $|F(\{a\})| = 2$ and $|F(\{b\})| = 3$?
:::
