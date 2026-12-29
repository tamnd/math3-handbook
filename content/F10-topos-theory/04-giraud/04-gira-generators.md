---
title: A small set that sees everything
---

A category of sheaves is large, but a set of objects in it can tell any two different maps apart. In graphs, the vertex $\mathsf{y}(V)$ and the edge $\mathsf{y}(E)$ do this. Two maps of graphs that agree on each vertex and on each edge are equal. This section makes the idea precise and draws its first consequences.

## Generating sets

::: definition def:gira-generating-set (Generating set of objects) {lean="none: Mathlib has this as CategoryTheory.ObjectProperty.IsSeparating, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category. A set $\mathcal{G}$ of objects of $\mathcal{E}$ is a **generating set of objects** if for each pair of different maps $f, g \colon X \to Y$ there are $A \in \mathcal{G}$ and $a \colon A \to X$ with $f a \neq g a$.
:::

This is the dual of a coseparating set (@def:aft-coseparating), and some books call it a *separating set*. The word "set" matters. The class of all objects always generates, since $f 1_X \neq g 1_X$. A family of maps $a_i \colon A_i \to X$ is *jointly epic* if $f a_i = g a_i$ for all $i$ implies $f = g$. So $\mathcal{G}$ generates exactly when, for each $X$, all the maps into $X$ from objects of $\mathcal{G}$ form a jointly epic family.

Let $\mathcal{E}$ be locally small with small coproducts. For an object $X$, the pairs $(A, a)$ with $A \in \mathcal{G}$ and $a \colon A \to X$ form a set, since $\mathcal{G}$ is a set and each $\mathcal{E}(A, X)$ is a set. Let
$$ \varepsilon_X \colon \coprod_{(A, a)} A \to X $$
be the map that is $a$ on the summand of $(A, a)$. Two maps out of a coproduct are equal exactly when they agree on each summand. So $f \varepsilon_X = g \varepsilon_X$ exactly when $f a = g a$ for each pair $(A, a)$. Thus $\mathcal{G}$ generates exactly when each $\varepsilon_X$ is an epi.

::: example ex:gira-generators (Generators of sheaves and of graphs)
1. In $\mathsf{Sh}(\mathcal{C}, J)$ the sheaves $\mathbf{a} \mathsf{y}(c)$, for the objects $c$ of $\mathcal{C}$, form a generating set. The objects of $\mathcal{C}$ form a set, since the site is small. Let $\varphi, \psi \colon F \to G$ be different maps. Then $\varphi(x) \neq \psi(x)$ for some $x \in F(c)$. The map $\tilde{x} \colon \mathbf{a} \mathsf{y}(c) \to F$ of $x$ has $\varphi \tilde{x} \neq \psi \tilde{x}$, since these maps correspond to the elements $\varphi(x)$ and $\psi(x)$.
2. In $\mathsf{PSh}(\mathbb{G})$, the graphs $\mathsf{y}(V)$ and $\mathsf{y}(E)$ form a generating set, by part 1 for the trivial topology. Neither of them generates on its own, and no single graph generates. @exr:gira-graph-generators asks for the proof.
:::

## Presentations

In a group, a set of generators presents each element as a word, and relations say which words are equal. The next theorem is the same idea for objects. Each object is a quotient of a sum of generators, and the relations are a sum of generators too.

::: theorem thm:gira-generators (Presentations by generators) {lean="none: Mathlib has the epi criterion as CategoryTheory.ObjectProperty.isSeparating_iff_epi, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be locally small and satisfy (G1) to (G4) of Section 4.3, and let $\mathcal{G}$ be a set of objects.

1. If $\mathcal{G}$ generates, then each object $X$ is a coequalizer of two maps $u, v \colon \coprod_j B_j \to \coprod_i A_i$, with all $A_i$ and $B_j$ in $\mathcal{G}$.
2. Conversely, if each object $X$ has an epi $\coprod_i A_i \to X$ from a sum of objects of $\mathcal{G}$, then $\mathcal{G}$ generates.
:::

::: proof
1. The map $\varepsilon_X$ is an epi, so by (G4) it is a coequalizer of its kernel pair $k_1, k_2 \colon K \to \coprod A$, where $\coprod A$ is the domain of $\varepsilon_X$. Apply the same to $K$, and let $e = \varepsilon_K \colon \coprod B \to K$, also an epi. Put $u = k_1 e$ and $v = k_2 e$. A map $h$ out of $\coprod A$ has $h k_1 = h k_2$ exactly when $h k_1 e = h k_2 e$, since $e$ is an epi. So $u$ and $v$ have the same coequalizers as $k_1$ and $k_2$, and $\varepsilon_X$ is one of them.

2. Let $\varepsilon \colon \coprod_i A_i \to X$ be an epi, with the injections $\iota_i$. If $f \neq g \colon X \to Y$, then $f \varepsilon \neq g \varepsilon$, so $f \varepsilon \iota_i \neq g \varepsilon \iota_i$ for some $i$. So $a = \varepsilon \iota_i$ separates $f$ and $g$.
:::

The relations of part 1 need not come from the kernel pair. Any two maps $u, v$ with the right coequalizer will do. For presheaves there is a smaller choice, the colimit over the elements of @thm:kan-density.

::: example ex:gira-graph-presentation (A graph from edges and vertices)
Let $X$ be a graph. Let $A$ be the sum of one copy of $\mathsf{y}(V)$ for each vertex and one copy of $\mathsf{y}(E)$ for each edge. The map $A \to X$ sends each copy to its vertex or edge, and it is surjective at both stages, so it is an epi (@prop:pshf-mono-epi). Let $B$ be the sum of one copy of $\mathsf{y}(V)$ for each pair of an edge $e$ and an end $f \in \{s, t\}$. The map $u$ sends this copy to the vertex $e \cdot f$ of $A$, and $v$ sends it to the end $f$ of the copy of $e$. The coequalizer of $u$ and $v$ glues each edge to its ends, and it is $X$.

For the triangle with three vertices and three edges, $A$ has $3 + 3 \cdot 2 = 9$ vertices and $3$ edges, and $B$ has $6$ vertices and no edge. @fig:gira-presentation shows the pieces and the glue.
:::

::: figure fig:gira-presentation {fig=f10-gira-presentation width=0.95}
(a) The sum $A$: three single vertices and three separate edges, with nine vertices in all. (b) The six relations of $B$, drawn as dashed lines that join an end of an edge to a vertex. (c) The quotient, a triangle with three vertices and three edges. The program builds the presentation, computes the coequalizer with a union of classes, and checks the sizes $(9, 3)$, $(6, 0)$ and $(3, 3)$.
:::

The package `examples/F10/quotients` builds this presentation for each finite presheaf on a finite category. The region below makes the relations. For each element $x \in P(c)$ and each arrow $f \colon d \to c$ other than an identity, it adds one copy of $\mathsf{y}(d)$ to $B$. The map $U$ sends it to the summand of $x \cdot f$ by the identity, and $V$ sends it to the summand of $x$ along $f$.

```go file=examples/F10/quotients/present.go region=relations
var zs []Presheaf
for c := 0; c < C.Objects; c++ {
    for x := 0; x < P.Size[c]; x++ {
        for _, f := range C.Into(c) {
            if f != C.Id[c] {
                zs = append(zs, C.Representable(C.Dom[f]))
                pr.Rels = append(pr.Rels, [3]int{c, x, f})
            }
        }
    }
}
B, jnj := C.Sum(zs)
pr.B = B
pr.U, pr.V = make(Map, C.Objects), make(Map, C.Objects)
for j, r := range pr.Rels {
    c, x, f := r[0], r[1], r[2]
    d := C.Dom[f]
    i, i2 := first[d][P.Act[f][x]], first[c][x]
    for e := 0; e < C.Objects; e++ {
        for k := range jnj[j][e] {
            h := C.nth(d, e, k) // h: e -> d
            pr.U[e] = setAt(pr.U[e], jnj[j][e][k], inj[i][e][k])
            pr.V[e] = setAt(pr.V[e], jnj[j][e][k], inj[i2][e][C.pos(C.Comp[f][h])])
        }
    }
}
```

The tests check, for several graphs and for presheaves on a chain, that the coequalizer of $U$ and $V$ is $P$. For the triangle the example prints `A: [9 3] B: [6 0] quotient: [3 3]`.

## Only a set of subobjects

A generating set also bounds the size of the subobjects and of the quotients of each object.

::: proposition prop:gira-well-powered (Subobjects and quotients form sets) {lean="none: Mathlib has well-powered categories as CategoryTheory.WellPowered, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be locally small and satisfy (G1) to (G4), with a generating set $\mathcal{G}$, and let $X$ be an object.

1. $\mathcal{E}$ is well-powered (@def:aft-well-powered): the subobjects of $X$ are in bijection with a set.
2. The quotients of $X$ are in bijection with a set. Here a quotient is a class of epis $e \colon X \to Q$, where $e$ and $e'$ are equivalent if $e' = w e$ for an isomorphism $w$.
:::

::: proof
1. For a mono $m \colon M \to X$, let $S_m$ be the set of the pairs $(A, a)$ with $A \in \mathcal{G}$ and $a \colon A \to X$ such that $a$ factors through $m$. It is a subset of the set of all pairs $(A, a)$. Let $\varepsilon_m \colon \coprod_{S_m} A \to X$ be the map that is $a$ on the summand of $(A, a)$. Each such $a$ is $m a'$ for one $a'$, since $m$ is a mono, so $\varepsilon_m = m \varepsilon'$ for the map $\varepsilon'$ that is $a'$ on each summand.

   The map $\varepsilon'$ is an epi. Let $b \colon B \to M$ with $B \in \mathcal{G}$. Then $(B, m b) \in S_m$, and $\varepsilon'$ is $b$ on its summand. So if $f \varepsilon' = g \varepsilon'$, then $f b = g b$ for all such $b$, and $f = g$, since $\mathcal{G}$ generates. By (G4), $\varepsilon'$ is an effective epimorphism.

   Now let $n$ be a second mono into $X$ with $S_n = S_m$. Then $\varepsilon_m = m \varepsilon' = n \varepsilon''$, with both $\varepsilon'$ and $\varepsilon''$ effective epimorphisms. Part 2 of @lem:gira-image gives maps $d$ and $d'$ with $n d = m$ and $m d' = n$. So $[m] = [n]$. Thus $[m] \mapsto S_m$ is an injective map from $\operatorname{Sub}(X)$ to the power set of a set. Choose a mono for each set in its image; this uses the axiom of choice. These monos form a set with a member of each subobject.

2. By (G4), an epi $e \colon X \to Q$ is a coequalizer of its kernel pair. The kernel pair is a mono into $X \times X$, so it gives a subobject of $X \times X$. Two epis with the same subobject as kernel pair are coequalizers of the same pair of maps, so they are equivalent. Thus the quotients of $X$ map injectively into $\operatorname{Sub}(X \times X)$, which is a set by part 1.
:::

::: check chk:gira-generators
1. In $\mathsf{Set}$, show that $\{1\}$ is a generating set. Is $\{\varnothing\}$ one?
2. For the graph with one vertex and one loop, how many copies of $\mathsf{y}(V)$ and of $\mathsf{y}(E)$ are in $A$, and how many relations are in $B$, in @ex:gira-graph-presentation?
3. In a poset, viewed as a category, which sets of objects generate?
:::
