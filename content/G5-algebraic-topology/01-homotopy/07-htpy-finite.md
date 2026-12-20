---
title: Finite spaces
---

A space with finitely many points seems too small for homotopy theory. A finite set with the discrete topology is a finite set of points, and each map into it from $I$ is constant. But other topologies on a finite set give spaces with the same homotopy theory as the circle and as each finite polyhedron. Here the homotopy type can be decided by a finite computation.

## Finite spaces as orders

::: definition def:htpy-finite-space (Finite space)
A **finite topological space** is a topological space with a finite set of points. For a point $x$ of a finite space $X$, let $U_x$ be the intersection of all open sets that contain $x$. Write $x \le y$ when $x \in U_y$.
:::

There are finitely many open sets, so $U_x$ is open, and it is the smallest open set that contains $x$. The relation $\le$ is reflexive, since $x \in U_x$. It is transitive: if $x \in U_y$ and $y \in U_z$, then $U_y \subseteq U_z$, since $U_z$ is an open set that contains $y$, so $x \in U_z$. A relation that is reflexive and transitive is a *preorder*. So $x \le y$ exactly when $U_x \subseteq U_y$.

A set $U \subseteq X$ is a *down set* when $y \in U$ and $x \le y$ give $x \in U$. The open sets of $X$ are exactly the down sets. An open set $U$ that contains $y$ contains $U_y$, so it is a down set. A down set $U$ is the union of the open sets $U_y$ for $y \in U$, so it is open. Thus the topology gives the preorder, and the preorder gives the topology back. Conversely, for each preorder on a finite set the down sets form a topology, with this preorder as its order. So finite spaces and finite preorders are the same thing.

The space $X$ is $T_0$ (@def:sax-t0) exactly when the preorder is antisymmetric, that is, a [[partial-order|partial order]]. Two points $x$ and $y$ with $x \le y$ and $y \le x$ have $U_x = U_y$, so each open set contains both or neither. So a finite $T_0$ space is a finite partial order, and we draw it by its [[hasse-diagram|Hasse diagram]], with the smaller points lower. The open points are the minimal points, and the closed points are the maximal points. For example, a set of two points $a$ and $b$ with $a < b$ is the space with the open sets $\varnothing$, $\{ a \}$ and $\{ a, b \}$.

::: proposition prop:htpy-finite-continuous (Continuous maps keep the order)
A map $f \colon X \to Y$ of finite spaces is continuous exactly when $x \le y$ gives $f(x) \le f(y)$.
:::

::: proof
Let $f$ be continuous, and let $x \le y$. The set $f^{-1}(U_{f(y)})$ is open and contains $y$, so it contains $U_y$ and $x$. Thus $f(x) \in U_{f(y)}$, that is, $f(x) \le f(y)$. Conversely, let $f$ keep the order, and let $V$ be an open set of $Y$. If $y \in f^{-1}(V)$ and $x \le y$, then $f(x) \le f(y)$ and $f(x) \in V$, since $V$ is a down set. So $f^{-1}(V)$ is a down set, and it is open.
:::

For maps $f, g \colon X \to Y$ into a finite space, write $f \le g$ when $f(x) \le g(x)$ for each $x$.

::: lemma lem:htpy-finite-order-homotopy (Comparable maps are homotopic)
Let $X$ be a space, $Y$ a finite space and $f, g \colon X \to Y$ maps with $f \le g$. Then $f \simeq g$ relative to the set of points where $f$ and $g$ agree.
:::

::: proof
Let $H(x, t) = f(x)$ for $t < 1$ and $H(x, 1) = g(x)$. Let $V$ be open in $Y$. If $g(x) \in V$, then $f(x) \in V$, since $f(x) \le g(x)$ and $V$ is a down set. So $g^{-1}(V) \subseteq f^{-1}(V)$, and
$$ H^{-1}(V) = \bigl( f^{-1}(V) \times [0, 1) \bigr) \cup \bigl( g^{-1}(V) \times I \bigr) , $$
which is open. So $H$ is a homotopy from $f$ to $g$. A point $x$ with $f(x) = g(x)$ has $H(x, t) = f(x)$ for each $t$.
:::

::: lemma lem:htpy-finite-fence (Homotopies of finite spaces are fences)
Let $X$ and $Y$ be finite spaces. Maps $f, g \colon X \to Y$ are homotopic exactly when there are maps $f = f_0, f_1, \dots, f_n = g$ such that $f_{i-1} \le f_i$ or $f_{i-1} \ge f_i$ for each $i$.
:::

::: proof
Such a sequence gives $f \simeq g$ by @lem:htpy-finite-order-homotopy and @thm:htpy-equivalence-relation. Conversely, let $H$ be a homotopy from $f$ to $g$, and let $t \in I$. For each $x$ the set $H^{-1}(U_{H(x, t)})$ is open in $X \times I$ and contains $(x, t)$. So it contains a set $U_x \times J$ with $J$ an open interval about $t$, since $U_x$ is the smallest open set about $x$. There are finitely many points $x$, so one open interval $J_t$ about $t$ serves for all of them. For $s \in J_t$ we have $H(x, s) \in U_{H(x, t)}$, that is, $H_s \le H_t$. The sets $J_t$ cover $I$, so by @thm:cpt-lebesgue-number there are points $0 = s_0 < s_1 < \dots < s_m = 1$ such that each $[s_{i-1}, s_i]$ lies in one interval $J_{t_i}$. Then $H_{s_{i-1}} \le H_{t_i} \ge H_{s_i}$ for each $i$, and the sequence $H_{s_0}, H_{t_1}, H_{s_1}, \dots, H_{s_m}$ goes from $f$ to $g$.
:::

## Beat points

From here on all finite spaces are $T_0$, so they are partial orders. Let $\hat{U}_x = \{ y : y < x \}$ and $\hat{F}_x = \{ y : y > x \}$.

::: definition def:htpy-beat-point (Beat point)
A point $x$ of a finite $T_0$ space is a **down beat point** when $\hat{U}_x$ has a [[greatest-element|greatest element]], and an **up beat point** when $\hat{F}_x$ has a least element. A **beat point** is a down beat point or an up beat point.
:::

In the Hasse diagram, $x$ is a down beat point when exactly one edge goes down from $x$, and an up beat point when exactly one edge goes up from $x$.

::: proposition prop:htpy-beat-point-removal (Removing a beat point)
Let $x$ be a beat point of a finite $T_0$ space $X$. Then $X \setminus \{ x \}$ is a deformation retract of $X$.
:::

::: proof
Let $x$ be a down beat point, and let $y$ be the greatest element of $\hat{U}_x$. Define $r \colon X \to X \setminus \{ x \}$ by $r(x) = y$ and $r(z) = z$ for $z \ne x$. The map $r$ keeps the order. If $z < x$, then $z \le y = r(x)$. If $x < z$, then $r(x) = y < x < z$. The other pairs do not involve $x$. So $r$ is a retraction by @prop:htpy-finite-continuous. Let $i$ be the inclusion. Then $i r \le \mathrm{id}_X$, and the two maps agree on $X \setminus \{ x \}$. So @lem:htpy-finite-order-homotopy gives a homotopy from $i r$ to $\mathrm{id}_X$ relative to $X \setminus \{ x \}$, and its reverse is a deformation retraction. For an up beat point, $r(x)$ is the least element of $\hat{F}_x$, and $i r \ge \mathrm{id}_X$.
:::

::: definition def:htpy-minimal-space (Minimal finite space)
A **minimal finite space** is a finite $T_0$ space with no beat points. A *core* of a finite $T_0$ space $X$ is a minimal finite space that we get from $X$ by the removal of beat points, one at a time.
:::

Each finite $T_0$ space has a core: remove beat points as long as there is one. The process stops, since each step removes a point. By @prop:htpy-beat-point-removal and @lem:htpy-deformation-equivalence, $X$ has the homotopy type of each of its cores.

## The theorem of Stong

::: lemma lem:htpy-minimal-identity (Maps near the identity)
Let $X$ be a minimal finite space, and let $f \colon X \to X$ be a map with $f \le \mathrm{id}_X$ or $f \ge \mathrm{id}_X$. Then $f = \mathrm{id}_X$.
:::

::: proof
Let $f \le \mathrm{id}_X$. We show $f(x) = x$ by induction on the number of points of $U_x$. Assume that $f(z) = z$ for each $z < x$. If $f(x) \ne x$, then $f(x) < x$, so $f(x) \in \hat{U}_x$. For each $z \in \hat{U}_x$ we have $z = f(z) \le f(x)$. So $f(x)$ is the greatest element of $\hat{U}_x$, and $x$ is a down beat point. This is not possible, so $f(x) = x$. The case $f \ge \mathrm{id}_X$ is the same with the order reversed.
:::

::: theorem thm:htpy-stong (Stong)
Two minimal finite spaces have the same homotopy type exactly when they are homeomorphic. So two finite $T_0$ spaces have the same homotopy type exactly when their cores are homeomorphic.
:::

The proof has three steps.

1. Write the two homotopies of a homotopy equivalence as fences, by @lem:htpy-finite-fence.
2. Walk along each fence from the identity end, with @lem:htpy-minimal-identity at each step.
3. Pass from minimal spaces to cores by @prop:htpy-beat-point-removal.

::: proof
Step 1. Let $X$ and $Y$ be minimal, and let $f \colon X \to Y$ and $g \colon Y \to X$ be maps with $g f \simeq \mathrm{id}_X$ and $f g \simeq \mathrm{id}_Y$. By @lem:htpy-finite-fence there are maps $g f = h_0, h_1, \dots, h_n = \mathrm{id}_X$ with $h_{i-1}$ and $h_i$ comparable for each $i$.

Step 2. The map $h_{n-1}$ is comparable with $\mathrm{id}_X$, so $h_{n-1} = \mathrm{id}_X$ by @lem:htpy-minimal-identity. Then $h_{n-2}$ is comparable with $\mathrm{id}_X$, so $h_{n-2} = \mathrm{id}_X$. Going down the fence, $g f = h_0 = \mathrm{id}_X$. In the same way $f g = \mathrm{id}_Y$. So $f$ is a continuous bijection with the continuous inverse $g$, a homeomorphism.

Step 3. Let $X_c$ and $Y_c$ be cores of finite $T_0$ spaces $X$ and $Y$. Then $X \simeq X_c$ and $Y \simeq Y_c$. If $X \simeq Y$, then $X_c \simeq Y_c$, and the cores are homeomorphic by step 2. Conversely, if $X_c \cong Y_c$, then $X \simeq X_c \simeq Y_c \simeq Y$.
:::

::: corollary cor:htpy-core-unique (The core is unique)
All cores of a finite $T_0$ space are homeomorphic. A finite $T_0$ space is contractible exactly when its core is one point.
:::

::: proof
Two cores of $X$ have the same homotopy type as $X$, so they are homeomorphic by @thm:htpy-stong. One point is a minimal finite space. If $X$ is contractible, then its core has the homotopy type of a point, so it is a point by @thm:htpy-stong.
:::

## The four point circle

Let $S$ be the space of four points $a$, $b$, $c$ and $d$, with $a < c$, $a < d$, $b < c$ and $b < d$. Its open sets are the down sets, so $a$ and $b$ are open points, and $c$ and $d$ are closed points (@fig:htpy-finite). The set $\hat{U}_c = \{ a, b \}$ has no greatest element, and $\hat{F}_a = \{ c, d \}$ has no least element. The same holds for $d$ and $b$. So $S$ has no beat point, and it is a minimal finite space with four points. By @cor:htpy-core-unique, $S$ is not contractible.

The space $S$ looks like a circle made of two open arcs $a$ and $b$ and two closed points $c$ and $d$, each closed point at the end of both arcs. Section 7.5 computes its homology, which is that of $S^1$. McCord's theorem (@exr:htpy-mccord) gives the reason: there is a map $S^1 \to S$ that induces isomorphisms on the fundamental group and on homology. But $S^1$ and $S$ do not have the same homotopy type. The space $S$ is connected, so the image of a map $S \to S^1$ is a finite connected subset of a Hausdorff space, which is one point. So each map $S \to S^1$ is constant, and a homotopy equivalence would make $\mathrm{id}_{S^1}$ nullhomotopic. Chapter 2 shows that it is not.

::: figure fig:htpy-finite {fig=g5-htpy-finite width=0.9}
Finite spaces as Hasse diagrams. (a) A space of five points: the point $e$ above $c$ is added to the four point circle. Exactly one edge goes down from $e$, so $e$ is a down beat point, and exactly one edge goes up from $c$, so $c$ is an up beat point. (b) The removal of $e$, a deformation retraction onto four points. (c) The four point circle $S$, which has no beat point, drawn as a circle: the open points $a$ and $b$ are two open arcs, and the closed points $c$ and $d$ join their ends.
:::

In @fig:htpy-finite (a), both $e$ and $c$ are beat points. The removal of $e$ gives $S$. The removal of $c$ gives the points $a$, $b$, $d$ and $e$, with $a, b < d$ and $a, b < e$, since $a < c < e$ in $X$. This is again a copy of $S$, as @cor:htpy-core-unique says.

## Computing cores

::: algorithm alg:htpy-core (The core of a finite space)
1. input: a finite $T_0$ space $X$, as a partial order on $\{ 0, 1, \dots, n - 1 \}$
2. find a point $x$ such that $\hat{U}_x$ has a greatest element or $\hat{F}_x$ has a least element
3. if there is no such point, return $X$
4. remove $x$ from $X$ and go to step 2
:::

The function `Core` of the Go package `finitespace` follows the algorithm. It takes the beat point of least index, or of greatest index on request, so that one can test that the result does not depend on the choice.

```go file=examples/G5/finitespace/finitespace.go region=core
for {
    x := -1
    for y := 0; y < p.Len(); y++ {
        if _, ok := p.Beat(y); ok {
            x = y
            if !last {
                break
            }
        }
    }
    if x < 0 {
        return p, removed // no beat point: p is minimal
    }
    removed = append(removed, p.Names[x])
    p = p.Remove(x) // a strong deformation retract of p
}
```

Each round tests at most $n$ points and removes one, and each test looks only at the points below and above one point. So the time is bounded by a polynomial in $n$.

Finite spaces come from simplicial complexes, which Chapter 4 treats. A simplicial complex on the vertices $0, 1, \dots, m$ is a set $K$ of nonempty subsets, its faces, such that each nonempty subset of a face is a face. Its *face space* $\mathcal{X}(K)$ is the set of faces, ordered by inclusion.

::: algorithm alg:htpy-face-poset (The face space of a simplicial complex)
1. input: the maximal faces $\sigma_1, \dots, \sigma_k$ of a simplicial complex $K$
2. for each $\sigma_j$, list the nonempty subsets of $\sigma_j$, and keep each subset once
3. sort the faces by size and then by name
4. return the faces, with $\tau \le \sigma$ when $\tau \subseteq \sigma$
:::

The function `FacePoset` follows the algorithm, with the subsets of $\sigma_j$ listed by bit masks.

```go file=examples/G5/finitespace/finitespace.go region=faceposet
for _, s := range maximal {
    k := len(s)
    for mask := 1; mask < 1<<k; mask++ { // the nonempty subsets of s
        var f []int
        for i := 0; i < k; i++ {
            if mask>>i&1 == 1 {
                f = append(f, s[i])
            }
        }
        sort.Ints(f)
        seen[name(f)] = f
    }
}
faces := make([][]int, 0, len(seen))
for _, f := range seen {
    faces = append(faces, f)
}
sort.Slice(faces, func(i, j int) bool { // by dimension, then by name
    if len(faces[i]) != len(faces[j]) {
        return len(faces[i]) < len(faces[j])
    }
    return name(faces[i]) < name(faces[j])
})
```

::: example ex:htpy-triangle-core (The triangle)
The triangle with the vertices $0$, $1$ and $2$ has $7$ faces: three vertices, three edges and the face $012$. Its face space has the greatest element $012$, so each edge is an up beat point. The program removes the faces in the order $01$, $0$, $1$, $02$, $2$, $12$ and leaves the core $\{ 012 \}$. After $01$ is removed, the vertex $0$ lies below $02$ and $012$ only, and $02 < 012$, so $0$ is an up beat point. So the face space of the triangle is contractible.
:::

The boundary of the triangle has the $6$ faces other than $012$. Its face space has no beat point, so it is its own core (@exr:htpy-triangle-boundary-core). It has $6$ points and $S$ has $4$, so by @thm:htpy-stong the two spaces do not have the same homotopy type, although both are models of the circle.

::: check chk:htpy-finite
1. List the open sets of the four point circle $S$.
2. Is a finite space with a greatest element contractible? Give the reason.
3. In the face space of the triangle, which points are beat points before any removal?
:::
