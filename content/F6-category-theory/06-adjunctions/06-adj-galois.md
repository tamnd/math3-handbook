---
title: Galois connections
---

The adjunctions between posets are the simplest adjunctions, and they are older than category theory. In a poset there is at most one morphism between two objects, so the naturality in @def:adj-adjunction holds by itself, and the triangle identities hold too. An adjunction between posets is a condition on two monotone maps, with no further data.

::: definition def:adj-galois (Galois connection)
Let $P$ and $Q$ be [[partial-order|posets]]. A **Galois connection** between $P$ and $Q$ is a pair of monotone maps $f \colon P \to Q$ and $g \colon Q \to P$ such that
$$ f(x) \le y \iff x \le g(y) $$ {#eq:adj-galois}
for all $x \in P$ and $y \in Q$. We call $f$ the lower adjoint and $g$ the upper adjoint. Some books use maps $f$ and $g$ that reverse the order, with $y \le f(x) \iff x \le g(y)$. Such a pair is a Galois connection between $P$ and the opposite poset $Q^{\mathrm{op}}$.
:::

::: lean def:adj-galois
:::

A Galois connection is an adjunction $f \dashv g$ between the categories of $P$ and $Q$. The unit says $x \le g(f(x))$, and the counit says $f(g(y)) \le y$. Here are three instances.

1. *Floor and ceiling.* Let $i \colon \mathbb{Z} \to \mathbb{R}$ be the inclusion. For $n \in \mathbb{Z}$ and $r \in \mathbb{R}$, $n \le r$ exactly when $n \le \lfloor r \rfloor$, and $r \le n$ exactly when $\lceil r \rceil \le n$. So $\lceil - \rceil \dashv i \dashv \lfloor - \rfloor$.
2. *Images.* For a map of sets $f \colon X \to Y$, $f_\ast \dashv f^\ast \dashv \forall_f$, as in @sec:adj-gallery.
3. *Closure.* Let $X$ be a topological space, let $\mathcal{F}$ be the poset of its closed sets and let $j \colon \mathcal{F} \to \mathcal{P}(X)$ be the inclusion. For a subset $A$ and a closed set $C$, $\overline{A} \subseteq C$ exactly when $A \subseteq C$, since $\overline{A}$ is the least closed set that contains $A$. So the closure is left adjoint to $j$.

Two classical connections reverse the order. Let $k$ be a field. For a set $S$ of polynomials in $k[x_1, \dots, x_n]$, let $V(S) \subseteq k^n$ be the set of their common zeros, and for a set $A \subseteq k^n$, let $I(A)$ be the set of the polynomials that vanish on $A$. Then $A \subseteq V(S)$ exactly when $S \subseteq I(A)$. Both conditions say that each polynomial of $S$ vanishes at each point of $A$. In the same way, let $L/K$ be a field extension, $E$ an intermediate field and $H$ a group of automorphisms of $L$ over $K$. Then $E$ is contained in the fixed field of $H$ exactly when each element of $H$ fixes $E$. This is the connection of Galois theory, which A5 studies, and it gave the notion its name.

## Closed elements

::: proposition prop:adj-galois-closure (Closed elements of a Galois connection)
Let $f \colon P \to Q$ and $g \colon Q \to P$ be a Galois connection, and let $c = g \circ f$.

1. $f \circ g \circ f = f$ and $g \circ f \circ g = g$.
2. $c$ is monotone, $x \le c(x)$ and $c(c(x)) = c(x)$ for each $x$.
3. The elements $x$ with $c(x) = x$ are exactly the elements $g(y)$. The elements $y$ with $f(g(y)) = y$ are exactly the elements $f(x)$. The maps $f$ and $g$ restrict to inverse order isomorphisms between these two sets.
4. $g(y)$ is the greatest $x$ with $f(x) \le y$, and $f(x)$ is the least $y$ with $x \le g(y)$. So each of $f$ and $g$ determines the other.
:::

::: proof
1. The unit at $g(y)$ gives $g(y) \le g(f(g(y)))$. The counit gives $f(g(y)) \le y$, and $g$ is monotone, so $g(f(g(y))) \le g(y)$. Hence $g \circ f \circ g = g$. In the same way, $f(x) \le f(g(f(x)))$ since $f$ is monotone and $x \le g(f(x))$, and $f(g(f(x))) \le f(x)$ by the counit at $f(x)$.
2. $c$ is a composite of monotone maps, $x \le c(x)$ is the unit, and $c(c(x)) = g(f(g(f(x)))) = g(f(x))$ by part 1.
3. If $c(x) = x$, then $x = g(f(x))$ is in the image of $g$. Conversely $c(g(y)) = g(y)$ by part 1. The second statement is the same with $f$ and $g$ exchanged. For a closed $x$, $g(f(x)) = x$, and for $y = f(x')$, $f(g(y)) = y$. So $f$ and $g$ are inverse bijections between the two sets, and both are monotone.
4. By @eq:adj-galois, the set of the $x$ with $f(x) \le y$ is the set of the $x$ with $x \le g(y)$, and its greatest element is $g(y)$. The second statement is the same.
:::

::: lean prop:adj-galois-closure
:::

By part 4, a monotone map has at most one upper adjoint and at most one lower adjoint, which is @thm:adj-unique for posets. In a poset a limit is a greatest lower bound and a colimit is a least upper bound. So @thm:adj-preserves-limits says that a lower adjoint preserves all least upper bounds that exist, and an upper adjoint preserves all greatest lower bounds. For example, $f^\ast$ preserves unions and intersections, since it has adjoints on both sides, while $f_\ast$ preserves unions but need not preserve intersections. For complete lattices the converse holds, with no size condition.

::: proposition prop:adj-galois-meets (Adjoints between complete lattices)
Let $P$ and $Q$ be complete lattices, and let $g \colon Q \to P$ be a monotone map that preserves all greatest lower bounds. Then $g$ has the lower adjoint
$$ f(x) = \bigwedge \{ y \in Q : x \le g(y) \} . $$
:::

::: proof
Let $T_x = \{ y : x \le g(y) \}$. Since $g$ preserves greatest lower bounds, $g(f(x)) = \bigwedge_{y \in T_x} g(y)$, and $x$ is a lower bound of these elements, so $x \le g(f(x))$. If $f(x) \le y$, then $x \le g(f(x)) \le g(y)$. If $x \le g(y)$, then $y \in T_x$, so $f(x) \le y$. The map $f$ is monotone, since $x \le x'$ gives $T_{x'} \subseteq T_x$.
:::

::: lean prop:adj-galois-meets
:::

The closure of a space is an instance. The closed sets of $X$ form a complete lattice, the inclusion $j$ preserves intersections, and the formula gives $\overline{A}$ as the intersection of the closed sets that contain $A$. @prop:adj-galois-closure then gives two of the Kuratowski axioms of G1, @thm:tsp-closure-axioms, namely $A \subseteq \overline{A}$ and $\overline{\overline{A}} = \overline{A}$, and also $\overline{A} \subseteq \overline{B}$ for $A \subseteq B$. The other two axioms hold because $\varnothing$ is closed and a union of two closed sets is closed. The closed elements of $\mathcal{P}(X)$ are the closed sets. @fig:adj-closure shows this for a space with three points.

::: figure fig:adj-closure {fig=f6-adj-closure width=0.85}
The Kuratowski closure of the subsets of a $3$-point space, as a closure operator. The space $X = \{1, 2, 3\}$ has the open sets $\varnothing$, $\{1\}$, $\{1, 2\}$ and $X$, so its closed sets are $X$, $\{2, 3\}$, $\{3\}$ and $\varnothing$. Left: the subsets of $X$ by their Hasse diagram, with the closed sets marked. Right: each subset $A$, on the left, has an arrow to its closure $\operatorname{cl}(A)$, on the right. The closure is the left adjoint of the inclusion of the closed sets into all subsets: $\operatorname{cl}(A) \subseteq C$ exactly when $A \subseteq C$, for each closed $C$. The program computes $\operatorname{cl}(A)$ as the least closed set that contains $A$, checks the adjunction for all pairs, and checks that $\operatorname{cl}$ is monotone, extensive and idempotent, with $\operatorname{cl}(\varnothing) = \varnothing$ and $\operatorname{cl}(A \cup B) = \operatorname{cl}(A) \cup \operatorname{cl}(B)$.
:::

For the images of a map $f \colon X \to Y$, the closed subsets of $X$ are the sets $f^{-1}(B)$, the unions of whole fibres. The closed subsets of $Y$ are the sets $f(A)$, the subsets of the image of $f$. Part 3 of @prop:adj-galois-closure says that these two families correspond, and @fig:adj-galois shows them for a map from three points to three points. In Galois theory, part 3 is the first half of the main theorem: the closed subgroups correspond to the closed intermediate fields. The second half says that for a finite Galois extension every subgroup and every intermediate field is closed.

::: figure fig:adj-galois {fig=f6-adj-galois width=0.85}
A Galois connection between two finite posets, with the closed elements marked. The map $f \colon \{1, 2, 3\} \to \{a, b, c\}$ with $f(1) = f(2) = a$ and $f(3) = b$ gives the direct image $f_\ast$ from the subsets of $\{1, 2, 3\}$ to the subsets of $\{a, b, c\}$, and the inverse image $f^\ast$ back. Each power set is drawn by its Hasse diagram, with the inclusions going up. $f_\ast$ is left adjoint to $f^\ast$. The marked sets on the left are the $A$ with $f^\ast f_\ast (A) = A$, and the marked sets on the right are the $B$ with $f_\ast f^\ast (B) = B$. The program checks that $f_\ast(A) \subseteq B$ exactly when $A \subseteq f^\ast(B)$, for all $64$ pairs, and that each side has $4$ marked sets. It also checks that $f_\ast$ is a bijection from the marked sets on the left to those on the right, with inverse $f^\ast$.
:::

## Computing adjoints of monotone maps

Part 4 of @prop:adj-galois-closure is an algorithm. For finite posets, the package `galois` stores a poset by its order relation, a table `Leq` of booleans, and a monotone map by the list of its values. The function `LeftAdjoint` looks for the least element of each set $\{ y : x \le G(y) \}$, and `RightAdjoint` for the greatest element of each set $\{ x : F(x) \le y \}$.

::: algorithm alg:adj-galois (Lower adjoint of a monotone map between finite posets)
1. for each $x \in P$
2. | let $\ell$ be the first element of $T_x = \{ y \in Q : x \le G(y) \}$, and for each later $y \in T_x$ with $y \le \ell$, put $\ell = y$; if $T_x$ is empty, stop: there is no lower adjoint
3. | if some $y \in T_x$ has $\ell \not\le y$, stop: $T_x$ has no least element and there is no lower adjoint
4. | put $F(x) = \ell$
5. check @eq:adj-galois for all $x$ and $y$; if it fails, $G$ is not monotone and there is no lower adjoint
:::

::: lean alg:adj-galois
:::

Step 2 runs through $Q$ once and keeps a candidate. If $T_x$ has a least element, the candidate becomes this element when the loop meets it, and then stays. Step 3 checks that the candidate is below all of $T_x$. Each step takes $O(|Q|)$ comparisons per $x$, and step 5 takes $O(|P| \, |Q|)$, so the whole algorithm takes $O(|P| \, |Q|)$ time. Here is the loop.

```go file=examples/F6/galois/galois.go region=left
for x := 0; x < P.N; x++ {
    least := -1
    for y := 0; y < Q.N; y++ {
        if !P.Leq[x][G[y]] {
            continue // y is not in the set {y : x ≤ G(y)}
        }
        if least == -1 || Q.Leq[y][least] {
            least = y
        }
    }
    if least == -1 {
        return nil, false // the set is empty
    }
    for y := 0; y < Q.N; y++ {
        if P.Leq[x][G[y]] && !Q.Leq[least][y] {
            return nil, false // the set has no least element
        }
    }
    F[x] = least
}
if !IsGalois(P, Q, F, G) {
    return nil, false // G is not monotone
}
```

The function `Closure` returns the closure operator $c = G \circ F$ and the list of its closed elements.

```go file=examples/F6/galois/galois.go region=closure
c = make([]int, len(F))
for x := range F {
    c[x] = G[F[x]]
    if c[x] == x {
        closed = append(closed, x)
    }
}
```

The tests check the three instances of this section. `TestFloor` takes the integers from $-5$ to $5$ and the quarters $k/4$ from $-5$ to $5$, as two chains. It finds the floor as the upper adjoint and the ceiling as the lower adjoint of the inclusion. `TestImages` takes $300$ random maps between sets with at most $4$ elements, and finds $f_\ast$ and $\forall_f$ as the two adjoints of $f^\ast$. `TestKuratowski` takes each of the $29$ topologies on $3$ points, finds the closure as the lower adjoint of the inclusion of the closed sets, and checks the Kuratowski axioms. `TestFixedPoints` checks part 3 of @prop:adj-galois-closure for random maps. `TestNoAdjoint` checks that on the chain $0 < 1 < 2$ the constant map $1$ has neither adjoint, since it does not keep the least or the greatest element.

::: check chk:adj-galois
1. Let $m \colon \mathbb{Z} \to \mathbb{Z}$ be multiplication by $3$. Find the upper adjoint of $m$, and decide whether $m$ has a lower adjoint.
2. On the chain $0 < 1 < 2$, which monotone maps $\{0, 1, 2\} \to \{0, 1, 2\}$ have an upper adjoint? Use the dual of @prop:adj-galois-meets.
3. For $f$ as in @fig:adj-galois, list the closed subsets of $\{1, 2, 3\}$ and of $\{a, b, c\}$, and check that $f_\ast$ does not preserve the intersection of $\{1\}$ and $\{2\}$.
:::
