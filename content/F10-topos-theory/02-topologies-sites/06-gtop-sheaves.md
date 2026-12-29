---
title: Sheaves on a site
---

A topology says which sieves cover. A sheaf is a presheaf that glues along each covering sieve. This section gives the definition, shows that a basis is enough to test it, and computes the sheaves on several small sites.

## The definition

::: definition def:gtop-sheaf (Separated presheaf, sheaf) {lean="none: Mathlib has sheaves of types for a topology as CategoryTheory.Presieve.IsSheaf, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site and $P$ a presheaf on $\mathcal{C}$. Let $S$ be a sieve on $c$. Then $P$ is *separated for* $S$ if each matching family for $P$ on $S$ (@def:gtop-matching) has at most one amalgamation. It is a *sheaf for* $S$ if each has exactly one. A **separated presheaf** for $J$ is separated for each covering sieve, and a *sheaf* for $J$ is a sheaf for each covering sieve. The sheaves form the full subcategory $\mathsf{Sh}(\mathcal{C}, J)$ of $\mathsf{PSh}(\mathcal{C})$.
:::

Chapter 3 calls a category that is equivalent to some $\mathsf{Sh}(\mathcal{C}, J)$ a Grothendieck topos. By @prop:gtop-matching-map, $P$ is a sheaf for $S$ if and only if each map of presheaves $S \to P$ extends in exactly one way to $\mathsf{y}(c)$. The maximal sieve gives no condition, since each family on $\top_c$ has the one amalgamation $x_{1_c}$.

## Families instead of sieves

Let $F = (f_i \colon c_i \to c)_{i \in I}$ be a family of arrows. A *matching family on* $F$ is a family $(x_i)$ with $x_i \in P(c_i)$ such that $x_i \cdot g = x_j \cdot h$ whenever $f_i g = f_j h$. An amalgamation is an $x \in P(c)$ with $x \cdot f_i = x_i$ for each $i$.

These families are the matching families on $\langle F \rangle$, with the same amalgamations. A family $(x_f)$ on $\langle F \rangle$ gives $x_i = x_{f_i}$. Conversely, $(x_i)$ gives $x_{f_i g} = x_i \cdot g$, and the condition says that this does not depend on how we write $f_i g$. An element $x$ has $x \cdot f_i = x_i$ for each $i$ if and only if $x \cdot (f_i g) = x_i \cdot g$ for each $i$ and $g$.

::: proposition prop:gtop-sheaf-basis (A basis is enough) {lean="none: Mathlib has this fact as CategoryTheory.Presieve.isSheaf_pretopology, for categories with pullbacks, and this chapter has no Lean ties"}
Let $K$ be a basis that generates $J$ (@prop:gtop-basis). A presheaf $P$ is a sheaf for $J$ if and only if each matching family on each $F \in K(c)$ has exactly one amalgamation.
:::

::: proof
The sieve $\langle F \rangle$ covers, so a sheaf for $J$ satisfies the condition. Conversely, let $S \in J(c)$ contain $F = (f_i)_i \in K(c)$, and let $(x_f)_{f \in S}$ be a matching family. The elements $x_{f_i}$ form a matching family on $F$, since $f_i g = f_j h$ gives $x_{f_i} \cdot g = x_{f_i g} = x_{f_j h} = x_{f_j} \cdot h$.

Two amalgamations of $(x_f)$ are amalgamations of $(x_{f_i})$, so they are equal. Let $x$ be the amalgamation of $(x_{f_i})$, and let $f \colon d \to c$ be in $S$. Axiom 2 of @def:gtop-pretopology gives $(h_k)_k \in K(d)$ with $f h_k = f_{i} u_k$ for some $i$ and $u_k$, which depend on $k$. Then
$$ (x \cdot f) \cdot h_k = x \cdot (f_i u_k) = x_{f_i} \cdot u_k = x_{f h_k} = x_f \cdot h_k . $$
So $x \cdot f$ and $x_f$ are amalgamations of one matching family on $(h_k)_k$, and $x \cdot f = x_f$. Thus $x$ amalgamates $(x_f)$.
:::

For $\mathsf{Open}(X)$ with the basis of open covers, $f_i g = f_j h$ means that the domain of $g$ lies in $U_i \cap U_j$. So a matching family on a cover is a family of sections that agree on each $U_i \cap U_j$, as in @fig:gtop-matching. The proposition says that the sheaves for the open cover topology are the sheaves of @def:shv-sheaf.

::: figure fig:gtop-matching {fig=f10-gtop-matching width=0.95}
A matching family of continuous functions $s_1$, $s_2$, $s_3$ on the intervals $U_1 = (0, 1.8)$, $U_2 = (1.2, 3)$ and $U_3 = (2.4, 4)$, and its amalgamation $s$ on $U = (0, 4)$. The overlaps are shaded. The program checks that the three functions agree on the overlaps.
:::

## Computations

::: example ex:gtop-sheaf-small (Sheaves on small sites)
1. *The trivial topology.* Only maximal sieves cover, so each presheaf is a sheaf, and $\mathsf{Sh}(\mathcal{C}, J) = \mathsf{PSh}(\mathcal{C})$.
2. *The empty sieve.* The empty family is the only matching family on $\varnothing$, and each $x \in P(c)$ amalgamates it. So if $\varnothing$ covers $c$, a sheaf has exactly one element at $c$. If all sieves cover, the sheaves are the presheaves with one element at each stage.
3. *A group.* The atomic topology on a group is the trivial one by @ex:gtop-atomic, so each $G$-set is a sheaf.
4. *An idempotent.* Give $\{1, e\}$ with $ee = e$ the atomic topology, in which $\{e\}$ and the maximal sieve cover. A matching family on it is an $x_e$ with $x_e \cdot e = x_{ee} = x_e$, and an amalgamation is an $x$ with $x \cdot e = x_e$. For each $x$, both $x$ and $x \cdot e$ amalgamate the family $x \cdot e$. So a sheaf has $x \cdot e = x$ for each $x$, and conversely such a set is a sheaf. The sheaves are the sets on which $e$ acts as the identity.
:::

The category $\mathbb{G}$ of graphs has the objects $V$ and $E$ and the arrows $s, t \colon V \to E$. The sieves on $V$ are $\varnothing$ and $\top_V$. The sieves on $E$ are $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ and $\top_E$. A matching family on $\{s, t\}$ is a pair of vertices with no condition, since the only arrow into $V$ is $1_V$. Its amalgamation is an edge from the first vertex to the second. A search over all choices, with the program below, finds exactly four topologies.

| Topology | Covering sieves besides $\top$ | Sheaves |
|---|---|---|
| 1 | none | all graphs |
| 2 | $\{s, t\}$ on $E$ | exactly one edge from each vertex to each vertex |
| 3 | $\varnothing$ on $V$ | graphs with one vertex |
| 4 | all sieves | the graph with one vertex and one edge |

For topology 2, the separated presheaves are the graphs with at most one edge from each vertex to each vertex. These are the relations on a set.

::: example ex:gtop-fininj-sheaves (Sheaves on finite sets with injections)
Give $\mathsf{FinInj}$ itself the atomic topology. The empty set is initial, so the condition on squares holds with $b = \varnothing$. Let $\iota_c \colon \varnothing \to c$ be the empty map. Each nonempty sieve on $c$ contains an $f \colon d \to c$, so it contains $f \iota_d = \iota_c$. The only arrow into $\varnothing$ is $1_\varnothing$, so $\{\iota_c\}$ is a sieve. A matching family on it is any $y \in P(\varnothing)$, and an amalgamation is an $x \in P(c)$ with $x \cdot \iota_c = y$. So a sheaf has each map $x \mapsto x \cdot \iota_c$ bijective.

Conversely, let each of these maps be bijective. For $f \colon d \to c$ we have $x \cdot \iota_c = (x \cdot f) \cdot \iota_d$, so $P$ is isomorphic to the presheaf with the value $P(\varnothing)$ at each stage and identities as maps. On a nonempty sieve $S$, a matching family for this constant presheaf has $x_f = x_{f \iota_d} = x_{\iota_c}$ for each $f$, so it has exactly one amalgamation. Thus the sheaves are the presheaves isomorphic to constant ones, and $P \mapsto P(\varnothing)$ is an equivalence of $\mathsf{Sh}(\mathsf{FinInj}, J)$ with $\mathsf{Set}$. No representable presheaf is a sheaf: $\mathsf{y}(c)$ has one element at $\varnothing$ and none at a stage with more elements than $c$.
:::

The function `Glue` tests the sheaf condition on a finite category. It runs through all families on a sieve, keeps the matching ones, and counts their amalgamations. The tests apply it to each row of the table, on all graphs with at most two vertices and three edges. They also apply it to the idempotent acting on at most three points, and to the injections between sets with at most two elements.

```go file=examples/F10/sites/sheaf.go region=sheaf
// Glue tests P against the sieve S on c. It runs through all families
// (x_f) with x_f in P(Dom[f]) for f in S, keeps the matching ones, with
// x_f·g = x_{fg}, and counts the elements x of P(c) with x·f = x_f for each
// f in S. P is separated for S when each count is at most 1, and a sheaf
// for S when each count is exactly 1.
func (C *Cat) Glue(P Presheaf, c int, S Sieve) (separated, sheaf bool) {
    fs := S.Members()
    x := make(map[int]int, len(fs))
    separated, sheaf = true, true
    var walk func(i int)
    walk = func(i int) {
        if i == len(fs) {
            for _, f := range fs {
                for _, g := range C.Into(C.Dom[f]) {
                    if P.Act[g][x[f]] != x[C.Comp[f][g]] {
                        return // not matching
                    }
                }
            }
            n := 0
            for y := 0; y < P.Size[c]; y++ {
                ok := true
                for _, f := range fs {
                    if P.Act[f][y] != x[f] {
                        ok = false
                        break
                    }
                }
                if ok {
                    n++
                }
            }
            separated = separated && n <= 1
            sheaf = sheaf && n == 1
            return
        }
        f := fs[i]
        for v := 0; v < P.Size[C.Dom[f]]; v++ {
            x[f] = v
            walk(i + 1)
        }
    }
    walk(0)
    return separated, sheaf
}

// IsSheaf reports whether P is a sheaf for each covering sieve of J.
func (C *Cat) IsSheaf(P Presheaf, J Topology) bool {
    for c := range J {
        for S := range J[c] {
            if _, ok := C.Glue(P, c, S); !ok {
                return false
            }
        }
    }
    return true
}
```

::: check chk:gtop-sheaves
1. On the chain $[2]$, let $i \colon 0 \to 1$, and let the covering sieves be the two maximal sieves and the sieve $\{i\}$ on $1$. Which presheaves are sheaves?
2. Is the presheaf $\mathsf{y}(E)$ on $\mathbb{G}$ a sheaf for topology 2 of the table? Is it separated?
3. Why does the proof of @prop:gtop-sheaf-basis need the uniqueness of amalgamations on $(h_k)_k$?
:::
