---
title: Solutions
---

## Check yourself

::: answer chk:spcc-opening
1. No. Send $b \mapsto x$, $d \mapsto y$ and $a, c \mapsto 1$ in the free group $F_2$ on $x, y$. The three relations go to $1$, and the word goes to $[x, y] \neq 1$.
2. The letters $a, b$ generate $\mathbb{Z}^2$. They commute, so each element of the subgroup is $a^ib^j$. The map $a \mapsto (1, 0)$, $b \mapsto (0, 1)$, $c, d \mapsto 0$ extends to $A \to \mathbb{Z}^2$, and it sends $a^ib^j$ to $(i, j)$. The letters $a, d$ generate a free group of rank $2$, by the map to $F_2$ in @ex:spcc-two-words.
:::

::: answer chk:spcc-cubes
1. The link of a corner has two vertices and two edges between them. It is not a simplicial complex. The space is a sphere, and it is not nonpositively curved.
2. The link is an octahedron. It has $6$ vertices, one for each oriented edge. Two of them are joined if they are not opposite, which gives $12$ edges. There are $8$ triangles, one for each cube.
:::

::: answer chk:spcc-hyperplanes
1. They are the lines $x = k + \frac12$ and $y = k + \frac12$ with $k \in \mathbb{Z}$. Three lines of the first kind and two of the second kind separate $(0, 0)$ from $(3, -2)$. A shortest edge path has $5$ edges.
2. The first and the third side of the square are opposite, and the directions along the boundary are contrary. So $a$ is parallel to $\bar a$, and the hyperplane dual to $a$ has only one side. It is the middle circle of the strip. The second and fourth side give a hyperplane dual to $b$ and $c$ with two sides, a segment.
:::

::: answer chk:spcc-raag
1. The first and the third are reduced. In $a\,c\,a^{-1}$ the letters $a$ and $c$ are not joined. In $a\,d\,b\,a^{-1}$ the letter $d$ between $a$ and $a^{-1}$ is not joined to $a$. In the second word $b$ is joined to $a$ and $c$, so it is $a\,c$.
2. The cliques have $0$, $1$, $2$, $3$ vertices in $1$, $4$, $4$, $1$ cases. So $\chi(S_\Gamma) = 1 - 4 + 4 - 1 = 0$. The largest $m$ is $3$.
:::

::: answer chk:spcc-special
1. Yes. It is the Salvetti complex of two joined vertices, and $\Gamma$ is this graph. In the torus the hyperplanes of $a$ and $b$ cross.
2. None. There are no squares, so each oriented edge is parallel only to itself. Each edge is its own hyperplane, and none cross. So $A_\Gamma$ is a free group with one generator for each edge.
:::

::: answer chk:spcc-completion
1. $\tau_a = (0\ 1)(4\ 5)$, $\tau_b = (0\ 5)(1\ 4)(2\ 3)$ and $\tau_c = (1\ 2)(3\ 4)$. We have $\tau_a\tau_b = \tau_b\tau_a = (0\ 4)(1\ 5)(2\ 3)$. The permutations $\tau_a$ and $\tau_c$ do not commute: $\tau_c\tau_a(0) = 2$ and $\tau_a\tau_c(0) = 1$. The letters $a$ and $c$ are not joined.
2. A circle with two vertices and two edges. It is the cover of the circle $S_\Gamma$ with two sheets.
:::

::: answer chk:spcc-agol
1. The first one. Kahn and Markovic use the geometry of $\mathbb{H}^3$. The second step uses that a surface separates $\mathbb{H}^3$, so it also needs the first one. The third and fourth step hold for all hyperbolic groups of the kind that they name.
2. By @thm:spcc-agol a subgroup $F$ of finite index is the group of a compact special cube complex. By @cor:spcc-separable $F$ is residually finite. The subgroups of finite index in $F$ also have finite index in $G$, and their intersection is $1$.
:::

::: answer chk:spcc-computing
1. The words are $c$, then $ca$, $cab$, $cb$, $b$, and the empty word. The letter $a^{-1}$ goes back over $b$ and finds $a$. The letter $c^{-1}$ goes back over $b$ and finds $c$.
2. No arrow of $v$ ends at this vertex, so the program follows the arrows from there. There is none, so the last vertex is the first one, and the new arrow is a loop.
:::

## Exercises

::: solution exr:spcc-triangle
For the triangle $A_\Gamma = \mathbb{Z}^3$, and $S_\Gamma$ is the torus $(\mathbb{R}/\mathbb{Z})^3$ made of one $3$-cube. So $\chi(S_\Gamma) = 1 - 3 + 3 - 1 = 0$. For three vertices without edges $A_\Gamma = F_3$, and $S_\Gamma$ consists of three circles with one common point. So $\chi(S_\Gamma) = 1 - 3 = -2$.
:::

::: solution exr:spcc-euler
There are $5$ vertices, $5$ edges and no triangle. So $\chi(S_\Gamma) = 1 - 5 + 5 = 1$. The largest clique has two vertices, so the largest $m$ is $2$ by @prop:spcc-salvetti.
:::

::: solution exr:spcc-reduce
The letter $b$ is joined to $a$ and $c$, so the first word is $a\,c\,a^{-1}c^{-1}$. This is reduced.

In the second word the letters $a$ and $a^{-1}$ have the letter $d$ between them, which is not joined to $a$. The letters $c$ and $c^{-1}$ have the letter $a$ between them. So the word is reduced.

In the third word $c\,b\,c^{-1} = b$ and $a\,b\,a^{-1} = b$. So it is $d\,b\,d^{-1}$, which is reduced.

The third word is conjugate to $b$. In the abelianization $\mathbb{Z}^4$ the first word is $0$ and the second one is $b + d$. A letter has the image $\pm a$, $\pm b$, $\pm c$ or $\pm d$. So the first two are not conjugate to a letter.
:::

::: solution exr:spcc-corner
Three edges meet at the corner, so each link has three vertices. In the solid cube the link is a triangle with its interior. It is flag. In the surface each pair of edges bounds a square, so the link is a triangle without its interior. The three edges are pairwise joined, but they are not the corners of a $2$-simplex. So this link is not flag. The union of the three faces at the corner has the same link there.
:::

::: solution exr:spcc-abelian
If any two vertices are joined, the generators commute, so $A_\Gamma$ is abelian. Let $u \neq v$ be vertices that are not joined. The word $u\,v\,u^{-1}v^{-1}$ is reduced, since no swap is possible. So it is not $1$ by @thm:spcc-normal-form, and $A_\Gamma$ is not abelian.
:::

::: solution exr:spcc-abelianization
A homomorphism from $A_\Gamma$ to an abelian group $B$ is given by any map $V \to B$, since the relations $[u, v]$ hold in $B$ (@thm:pres-dyck). The same is true for homomorphisms $\mathbb{Z}^{|V|} \to B$, given on the standard basis. Take the map $V \to \mathbb{Z}^{|V|}$ to this basis. It gives a surjection $\pi$ from $A_\Gamma$ whose kernel $N$ contains the commutator subgroup. Conversely, the map from the basis to the generators of the abelianization gives an inverse. So the abelianization is $\mathbb{Z}^{|V|}$.

The number $|V|$ is the rank of this group, so it depends only on the group $A_\Gamma$. If $A_\Gamma \neq 1$, there is a vertex $v$. Send $v$ to $1$ and the others to $0$.
:::

::: solution exr:spcc-centre
A vertex that is joined to all others commutes with all generators. So these vertices generate a subgroup of the centre.

Let $g \neq 1$ be central with a reduced word $w$ of length $n$, let $x$ be a letter of $w$ with the vertex $v$, and let $u \neq v$ be a vertex that is not joined to $v$. We look for a contradiction. All letters with vertex $u$ keep their order in swaps, so $w$ cannot start both with $u$ and with $u^{-1}$. Let $y = u$ if $w$ does not start with $u^{-1}$, and $y = u^{-1}$ otherwise. Then $y^nw$ is reduced. If not, take the two letters of @lem:spcc-cancel. Since $w$ and $y^n$ are reduced, the first letter is in $y^n$ and the second one is $y^{-1}$ in $w$. The first one is the last letter of $y^n$, since $y$ is not joined to itself. So $y^{-1}$ can be moved to the front of $w$, and $w$ starts with $y^{-1}$. This was excluded.

Since $g$ is central, $w\,y^n$ is a word of the same element with the same length $2n$. So it is reduced, and $y^nw \sim w\,y^n$ by @thm:spcc-normal-form. No swap exchanges letters with the vertices $u$ and $v$. So the first letter with the vertex $v$ has the same number of letters with the vertex $u$ before it in both words. In $y^nw$ this number is at least $n$. In $w\,y^n$ it is at most $n - 1$, since these letters are in $w$. This is a contradiction. So each letter of $w$ belongs to a vertex that is joined to all others.
:::

::: solution exr:spcc-tree
A tree has no squares. So each edge is parallel only to itself, and its hyperplane consists of the midcubes of this edge. A midcube of $[0, 1]$ is the point $\frac12$.

Let each hyperplane of $X$ be a point. If $X$ had a cube of dimension $n \geq 2$, it would have a square. A midcube of a square is a segment, and its points are different in $X$, except perhaps the two ends. So a hyperplane would contain more than one point. Hence $X$ has dimension at most $1$ and is a graph. A connected graph without a tree structure contains a cycle, which is not trivial in the fundamental group. So the simply connected graph $X$ is a tree.
:::

::: solution exr:spcc-powers
Let $X$ be the graph that consists of a circle with $m$ edges and a circle with $n$ edges, with one common vertex $x$. Give the edges of the first circle the letter $u$ along one direction, and those of the second circle the letter $v$. At each vertex the oriented edges have different letters: at $x$ they are $u, u^{-1}, v, v^{-1}$, and at the other vertices only two of them. The only letters are $u^{\pm1}$ and $v^{\pm1}$, and they are not joined. So the second property of a local isometry is empty, and $X \to S_\Gamma$ is a local isometry.

The group $\pi_1(X, x)$ is free of rank $2$, and its generators go to $u^m$ and $v^n$. The map is injective by @cor:spcc-embedding. So $u^m$ and $v^n$ generate a free group $H$ of rank $2$. It is separable by @cor:spcc-separable.

If $m = n = 1$, then $H = \langle u, v \rangle$. Let $m \geq 2$. After the first letter of $u\,v^k\,u^{-1}$ with $k \neq 0$ the path from $x$ is at a vertex of the first circle that is not $x$, and there no edge has the letter $v^{\pm1}$. So the reduced word $u\,v^k\,u^{-1}$ is not the word of a closed path, and it is not in $H$. Hence the cosets $Huv^k$, $k \in \mathbb{Z}$, are different, and $H$ has infinite index in $\langle u, v \rangle$. For $n \geq 2$ exchange $u$ and $v$. So the index is finite only for $m = n = 1$.
:::

::: solution exr:spcc-free-product
*A graph that is not connected.* Let $\Gamma$ be the union of two graphs $\Gamma_1, \Gamma_2$ that are not empty, without edges between them. The presentation of $A_\Gamma$ is the union of the two presentations. So $A_\Gamma = A_{\Gamma_1} * A_{\Gamma_2}$, and both factors are nontrivial.

*A connected graph.* If $\Gamma$ is empty or has one vertex, $A_\Gamma$ is $1$ or $\mathbb{Z}$. It is abelian, so it is not a free product of two nontrivial groups. Let $\Gamma$ be connected with at least two vertices. We show that $A_\Gamma$ has one end. Suppose this for the moment, and let $A_\Gamma = G_1 * G_2$ with nontrivial factors. Each factor is a quotient of $A_\Gamma$, so it is finitely generated. It has no torsion, so its order is not $2$. By @exr:gend-free-product the group $A_\Gamma$ has infinitely many ends, a contradiction.

*One end.* Let $C$ be the Cayley graph of $A_\Gamma$ for the generators $V$, and let $K$ be a finite set of vertices. For $g \in A_\Gamma$ and an edge $uv$ of $\Gamma$ let $P = g\langle u, v \rangle$. By @cor:spcc-subgroups the vertices of $P$ and the edges with the letters $u, v$ between them form a grid $\mathbb{Z}^2$. All but finitely many vertices of $P$ lie in one connected part of $P \setminus K$, since outside of a large square the grid is connected. So there is one component $E(P)$ of $C \setminus K$ that contains all but finitely many vertices of $P$.

Let $uv$ and $vz$ be edges of $\Gamma$. The sets $g\langle u, v \rangle$ and $g\langle v, z \rangle$ have the infinite set $g\langle v \rangle$ in common. So their components are the same. The graph $\Gamma$ is connected, so for fixed $g$ all edges give the same component $E(g)$. Each vertex $u$ lies in an edge $uv$, and $g\langle u, v \rangle = gu\langle u, v \rangle$. So $E(g) = E(gu)$, and hence $E(g) = E$ is the same for all $g$.

Let $D$ be an infinite component of $C \setminus K$, and fix an edge $uv$. If some $g \in D$ has $g\langle u, v \rangle \cap K = \emptyset$, then the whole grid $g\langle u, v \rangle$ lies in one component, so $g \in E$ and $D = E$. Otherwise each $g \in D$ lies in one of the finitely many sets $k\langle u, v \rangle$ with $k \in K$. One of these contains infinitely many vertices of $D$, and all but finitely many of its vertices lie in $E$. So again $D = E$. Hence $C \setminus K$ has exactly one infinite component for each $K$, and $A_\Gamma$ has one end.
:::

::: solution exr:spcc-retract
Let $g \notin H$. Since $\rho(g) \in H$, we have $\rho(g) \neq g$. So $g^{-1}\rho(g) \neq 1$, and there is a homomorphism $q$ from $G$ to a finite group $Q$ with $q(g) \neq q(\rho(g))$. Let
$$ \varphi \colon G \to Q \times Q , \qquad \varphi(x) = (q(x), q(\rho(x))) . $$
For $h \in H$ both entries are equal. For $g$ they are different, so $\varphi(g) \notin \varphi(H)$. The preimage of $\varphi(H)$ is a subgroup of finite index that contains $H$ and not $g$.

For a full subgraph $\Delta$ let $\rho(v) = v$ for the vertices $v$ of $\Delta$, and $\rho(v) = 1$ for the others. Each relation $[u, v]$ goes to $1$ or to a relation of $A_\Delta$, since $\Delta$ is full. So $\rho$ extends to a homomorphism $A_\Gamma \to A_\Delta \leq A_\Gamma$ that fixes $A_\Delta$. The group $A_\Gamma$ is residually finite by @cor:spcc-separable. So $A_\Delta$ is separable.
:::

::: solution exr:spcc-coxeter
*The larger group.* For $v \in V$ let $\alpha_v$ be the map $V \to A_\Gamma$ with $\alpha_v(v) = v^{-1}$ and $\alpha_v(u) = u$ for $u \neq v$. If $v$ and $u$ commute, so do $v^{-1}$ and $u$. So $\alpha_v$ extends to a homomorphism $A_\Gamma \to A_\Gamma$. We have $\alpha_v^2 = \operatorname{id}$ and $\alpha_u\alpha_v = \alpha_v\alpha_u$, as one checks on the generators. So the group $E = (\mathbb{Z}/2)^V$ with the generators $\varepsilon_v$ acts on $A_\Gamma$, and we have the semidirect product $G = A_\Gamma \rtimes E$ with $\varepsilon_vg\varepsilon_v^{-1} = \alpha_v(g)$. The subgroup $A_\Gamma$ has the index $2^{|V|}$ in $G$. We show that $G$ is a right-angled Coxeter group.

*The Coxeter group.* Let $W$ have the generators $r_v, s_v$ for $v \in V$ with $r_v^2 = s_v^2 = 1$ and these commuting pairs:

- $r_u$ and $r_v$ for all $u \neq v$;
- $r_u$ and $s_v$ for all $u \neq v$;
- $s_u$ and $s_v$ if $u$ and $v$ are joined.

*A map $f \colon W \to G$.* Let $f(r_v) = \varepsilon_v$ and $f(s_v) = \varepsilon_vv$. We check the relations. First, $(\varepsilon_vv)^2 = \varepsilon_vv\varepsilon_v \cdot v = v^{-1}v = 1$. For $u \neq v$ the element $\varepsilon_u$ commutes with $\varepsilon_v$ and with $v$, so with $\varepsilon_vv$. If $u$ and $v$ are joined, then $\varepsilon_uu\,\varepsilon_vv = \varepsilon_u\varepsilon_v\,uv = \varepsilon_v\varepsilon_u\,vu = \varepsilon_vv\,\varepsilon_uu$.

*A map $h \colon G \to W$.* Let $h(\varepsilon_v) = r_v$ and $h(v) = r_vs_v$. The $r_v$ have order $2$ and commute. If $u$ and $v$ are joined, each of $r_u, s_u$ commutes with each of $r_v, s_v$, so $r_us_u$ and $r_vs_v$ commute. The action is respected too: $r_v(r_vs_v)r_v = s_vr_v = (r_vs_v)^{-1}$, and $r_u$ commutes with $r_vs_v$ for $u \neq v$. So $h$ is a homomorphism.

*They are inverse.* We have $f(h(\varepsilon_v)) = \varepsilon_v$ and $f(h(v)) = \varepsilon_v\varepsilon_vv = v$. Also $h(f(r_v)) = r_v$ and $h(f(s_v)) = r_vr_vs_v = s_v$. So $G \cong W$, and $A_\Gamma$ is the subgroup of $W$ generated by the elements $r_vs_v$. Its index is $2^{|V|}$.

Davis and Januszkiewicz use the same group $W$ and the same elements $r_vs_v$. They prove the claim with the cube complexes of both groups.
:::

::: solution exr:spcc-least-index
A subgroup of index $n$ is the stabilizer of a point in an action on $n$ points. So the program goes through all pairs of permutations $\tau_a, \tau_b$ of $n = 2, 3, 4$ points and looks for a pair with $\tau_a^2(0) = 0$ and $\tau_b(0) = 0$ for which $w$ moves $0$. This is the function `LeastIndex` in `examples/G17/cubes/complete.go`, and `TestLeastIndex` counts the results.

There are $4 + 12 + 36 + 108 + 324 = 484$ reduced words with $1$ to $5$ letters, and $78$ of them are in $H$.

| Smallest index | Number of words | Examples |
|---|---|---|
| $2$ | $238$ | $a$, $ab$, $a^3$ |
| $3$ | $128$ | $aba^{-1}$, $abab$ |
| $4$ | $40$ | $ab^2a$, $ab^2a^{-1}$ |

The index is $2$ exactly for the words with an odd number of letters $a^{\pm1}$. For a subgroup of index $2$ is normal, so it is the kernel of a map to $\mathbb{Z}/2$ with $b \mapsto 0$, and then $a \mapsto 1$. For $ab^2a^{-1}$ with three points $0, 1, 2$ and $\tau_b(0) = 0$ the square of $\tau_b$ is the identity. So $w$ fixes $0$, and we need four points.
:::

::: solution exr:spcc-lean-extend
The map $f$ gives a bijection from the part to its image. Both have the same number of elements, so their complements do too, and `Equiv.extendSubtype` chooses a bijection between the complements.

```lean
import Mathlib

example {α : Type*} [Finite α] (p : α → Prop) (f : {x // p x} → α)
    (hf : Function.Injective f) : ∃ σ : Equiv.Perm α, ∀ x : {x // p x}, σ x = f x := by
  classical
  have := Fintype.ofFinite α
  let e : {x // p x} ≃ {y // y ∈ Set.range f} := Equiv.ofInjective f hf
  exact ⟨e.extendSubtype, fun x => e.extendSubtype_apply_of_mem x x.2⟩
```
:::
