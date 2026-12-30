---
title: Shellable complexes
---

The count $\tilde{\chi}$ of a complex is a sum with signs, and the terms can cancel in many ways. A shelling puts the facets in an order in which almost all of this cancellation happens inside each new facet. What is left is one term for each facet of a special kind, and all these terms have the same sign.

In this section all complexes are pure (@sec:ocx-complexes gives the words). Björner and Wachs later extended shellings to complexes that are not pure [@wachs2007, Theorem 3.1.3]; the notes give a short account.

::: definition def:ocx-shellable (Shellable complex) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $\Delta$ be a pure complex with the facets $F_1, \dots, F_m$, in this order. The order is a *shelling* if for all $i < j$ there is an $l < j$ with
$$ |F_l \cap F_j| = |F_j| - 1 \quad\text{and}\quad F_i \cap F_j \subseteq F_l \cap F_j . $$
A **shellable complex** is a pure complex that has a shelling.
:::

In words: when $F_j$ is added, it meets the earlier facets in faces of $F_j$ with one vertex less, and in faces of these faces. So each new facet is glued on along a part of its boundary that is pure of dimension one less.

Let $F_1, \dots, F_m$ be a shelling. The *restriction* of $F_j$ is the set
$$ R_j = \{ v \in F_j : F_j \setminus \{v\} \subseteq F_l \text{ for some } l < j \} . $$
So $R_1 = \varnothing$. We call $F_j$ a *closing facet* if $R_j = F_j$. A closing facet meets the earlier facets in all of its boundary.

::: lemma lem:ocx-new-faces (The new faces) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $F_1, \dots, F_m$ be a shelling, and let $G \subseteq F_j$. Then $G$ lies in no facet $F_i$ with $i < j$ if and only if $R_j \subseteq G$.
:::

::: proof
Let $G \subseteq F_i$ for some $i < j$. Then $G \subseteq F_i \cap F_j$. Take $l$ as in @def:ocx-shellable. Then $F_l \cap F_j = F_j \setminus \{v\}$ for one vertex $v$ of $F_j$, so $v \in R_j$. Also $G \subseteq F_l \cap F_j$, so $v \notin G$, and $R_j \not\subseteq G$.

Conversely, let $R_j \not\subseteq G$, and take $v \in R_j \setminus G$. Then $G \subseteq F_j \setminus \{v\}$, and $F_j \setminus \{v\} \subseteq F_l$ for some $l < j$, by the definition of $R_j$.
:::

So the faces that appear first with $F_j$ are the sets $G$ with $R_j \subseteq G \subseteq F_j$. They form an interval of the Boolean lattice of subsets of $F_j$.

::: proposition prop:ocx-shelling-euler (The count of a shellable complex) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $F_1, \dots, F_m$ be a shelling of a pure complex $\Delta$ of dimension $d$. Then
$$ \tilde{\chi}(\Delta) = (-1)^d \cdot \#\{ j : R_j = F_j \} . $$
:::

::: proof
Each face of $\Delta$ appears first with exactly one facet $F_j$. By @lem:ocx-new-faces, the faces that appear first with $F_j$ add
$$ \sum_{R_j \subseteq G \subseteq F_j} (-1)^{|G| - 1} $$
to $\tilde{\chi}(\Delta)$. Put $G = R_j \cup H$ with $H \subseteq F_j \setminus R_j$. If $F_j \setminus R_j$ is not empty, the sum is $\pm \sum_H (-1)^{|H|} = 0$, as for a simplex in @sec:ocx-complexes. If $R_j = F_j$, the sum has the one term $(-1)^{|F_j| - 1} = (-1)^d$, since $\Delta$ is pure.
:::

Two special cases show that the formula holds also at the edges.

- The complex $\{\varnothing\}$ has the one facet $\varnothing$ and the dimension $d = -1$. Its restriction is $R_1 = \varnothing = F_1$, so the facet is closing, and the formula gives $(-1)^{-1} \cdot 1 = -1$.
- A complex of $k \ge 1$ points has $d = 0$, and each order is a shelling, with $l = 1$ in the definition. For $j \ge 2$ we have $F_j \setminus \{v\} = \varnothing \subseteq F_1$, so $F_j$ is closing, and $F_1$ is not. The formula gives $k - 1$.

::: corollary cor:ocx-shelling-sign (A sign test) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
If $\Delta$ is shellable of dimension $d$, then $(-1)^d \tilde{\chi}(\Delta) \ge 0$. If $P$ is a bounded poset of length $n \ge 1$ and $\Delta(\overline{P})$ is shellable, then $(-1)^n \mu(\hat{0}, \hat{1}) \ge 0$.
:::

::: proof
The first claim is @prop:ocx-shelling-euler. For the second, the facets of $\Delta(\overline{P})$ are the maximal chains of $\overline{P}$. A longest chain of $P$ gives one with $n - 1$ elements. A shellable complex is pure, so all facets have $n - 1$ elements, and $\Delta(\overline{P})$ has dimension $n - 2$. Then @thm:ocx-hall gives $(-1)^n \mu(\hat{0}, \hat{1}) = (-1)^{n-2} \tilde{\chi}(\Delta(\overline{P})) \ge 0$.
:::

For example, two disjoint segments form a pure complex of dimension $1$ with $\tilde{\chi} = -1 + 4 - 2 = 1$. Then $(-1)^1 \cdot 1 < 0$, so this complex is not shellable. The test is one way only. Two disjoint triangles, with their insides, give $\tilde{\chi} = -1 + 6 - 6 + 2 = 1 \ge 0$. But they are not shellable: the second facet meets the first only in $\varnothing$, and the definition asks for sides of the triangle there.

::: example ex:ocx-octahedron (A shelling of the octahedron)
The boundary of the octahedron has the vertices $N$ and $S$ (the two poles) and $1, 2, 3, 4$ around the equator. Its eight facets are $N12$, $N23$, $N34$, $N41$, $S12$, $S23$, $S34$, $S41$, where $N12$ means $\{N, 1, 2\}$. Take them in this order. The restrictions are
$$ \varnothing,\ \{3\},\ \{4\},\ \{1, 4\},\ \{S\},\ \{S, 3\},\ \{S, 4\},\ \{S, 1, 4\} . $$
For example, $N41 \setminus \{1\} = N4$ lies in $N34$, and $N41 \setminus \{4\} = N1$ lies in $N12$, but no earlier facet contains $41$. The last facet is the only closing facet, so $\tilde{\chi} = (-1)^2 \cdot 1 = 1$. The direct count agrees: $-1 + 6 - 12 + 8 = 1$. @fig:ocx-shelling numbers the facets in a flat drawing.
:::

::: figure fig:ocx-shelling {fig=d13-ocx-shelling width=0.6}
A flat drawing of the boundary of the octahedron. The triangle marked $F_j$ is the facet in place $j$ of the shelling of @ex:ocx-octahedron. The region outside the outer triangle is the facet $F_8 = S41$, the only closing facet.
:::

The program checks a proposed order with the definition, computes the restrictions, and counts the closing facets.

```go file=examples/D13/ordercomplex/shelling.go region=shelling
// IsShelling reports whether the order fs of the facets of a pure complex is a shelling: for all i < j there is an
// l < j such that F_l and F_j share all but one vertex of F_j, and F_l meets F_j in a superset of F_i meets F_j.
func IsShelling(fs []uint64) bool {
    for j := range fs {
        for i := range j {
            ok := false
            for l := range j {
                m := fs[l] & fs[j]
                if bits.OnesCount64(m) == bits.OnesCount64(fs[j])-1 && fs[i]&fs[j]&^m == 0 {
                    ok = true
                    break
                }
            }
            if !ok {
                return false
            }
        }
    }
    return true
}

// Restriction returns the vertices v of F_j such that F_j without v lies in an earlier facet.
func Restriction(fs []uint64, j int) uint64 {
    var r uint64
    for v := range 64 {
        if fs[j]>>uint(v)&1 == 0 {
            continue
        }
        g := fs[j] &^ (1 << uint(v))
        for l := range j {
            if g&^fs[l] == 0 {
                r |= 1 << uint(v)
                break
            }
        }
    }
    return r
}

// Closing counts the facets F_j whose restriction is all of F_j. For the complex whose only face is the empty
// set, its one facet is closing.
func Closing(fs []uint64) int {
    n := 0
    for j := range fs {
        if Restriction(fs, j) == fs[j] {
            n++
        }
    }
    return n
}
```

The program also searches for shellings. It finds none for the two disjoint triangles, and on random pure complexes it checks @lem:ocx-new-faces and @prop:ocx-shelling-euler.

::: check chk:ocx-shellable

1. Is the order $N12$, $S34$, $N23$, $\dots$ of the octahedron facets the start of a shelling?
2. Find the restrictions of the order $12$, $23$, $34$, $41$ of the four segments of a square.
3. Let $\Delta$ be shellable of dimension $1$. Explain why its graph of vertices and segments is connected.
:::
