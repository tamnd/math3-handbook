---
title: Blocks and primitive groups
---

Color the corners $0, 1, \dots, 5$ of a hexagon red and blue in turn. Each of the 12 symmetries of the hexagon keeps the colors or exchanges them. Now join opposite corners by a line instead. Each symmetry permutes the three lines. So $D_6$ respects two divisions of the six corners, into two triangles and into three pairs. @fig:prim-blocks shows them.

::: figure fig:prim-blocks {fig=a15-prim-blocks width=0.9}
The two block systems of $D_6$ on the corners of a hexagon. Left: three blocks with two opposite corners each. Right: two blocks with three corners each, one with filled and one with open points.
:::

The division into $\{0, 1\}, \{2, 3\}, \{4, 5\}$ is different. The rotation by 60 degrees sends $\{0, 1\}$ to $\{1, 2\}$, which overlaps two of the parts. The next definition separates the two cases by looking at a single part.

## Blocks

::: definition def:prim-block (Block, block system) {lean="none: Mathlib has both notions, and no tie of this book points to them yet"}
Let $G$ act transitively on $X$. A **block of imprimitivity**, or *block*, is a nonempty subset $B$ of $X$ such that for each $g \in G$ either $gB = B$ or $gB \cap B = \varnothing$. The sets with one point and the set $X$ are the *trivial* blocks. A **block system** is a partition of $X$ whose parts are permuted by $G$.
:::

The two notions fit together. If $B$ is a block, then its images $gB$ form a block system: two images $gB$ and $hB$ with a common point satisfy $h^{-1}gB \cap B \ne \varnothing$, so $gB = hB$. The images cover $X$, as $G$ is transitive. Conversely, each part of a block system is a block, because an element $g$ sends a part to a part, and two parts are equal or disjoint. All images of $B$ have the same number of points. So $|B|$ divides $|X|$, and the number of blocks is $|X|/|B|$.

This count settles many cases at once. A transitive group of prime degree has no blocks except the trivial ones.

## Blocks and subgroups

The blocks that contain a fixed point $x$ can be read from the subgroups of $G$. The setwise stabilizer $G_{\{B\}}$ is the link.

::: theorem thm:prim-blocks (Blocks and the subgroups above a stabilizer) {lean="none: Mathlib has this as an order isomorphism, and the tie is not made yet"}
Let $G$ act transitively on $X$, and let $x \in X$. The map $B \mapsto G_{\{B\}}$ is a bijection from the set of the blocks that contain $x$ to the set of the subgroups $H$ with $G_x \le H \le G$. Its inverse sends $H$ to the orbit $Hx$. If $B$ belongs to $H$, then $|B| = |H : G_x|$. A block $B$ lies in a block $B'$ if and only if $G_{\{B\}} \le G_{\{B'\}}$.
:::

::: proof
Let $B$ be a block with $x \in B$, and let $H = G_{\{B\}}$. If $g \in G_x$, then $x$ lies in $gB$ and in $B$. So $gB = B$ and $g \in H$. This shows $G_x \le H$. Next we show $Hx = B$. The inclusion $Hx \subseteq B$ holds since $hx \in hB = B$ for $h \in H$. Let $y \in B$, and choose $g \in G$ with $gx = y$. Then $y \in gB \cap B$, so $gB = B$, $g \in H$ and $y \in Hx$.

Conversely, let $G_x \le H \le G$ and $B = Hx$. Suppose that $gB$ and $B$ have a common point $ghx = h'x$ with $h, h' \in H$. Then $h'^{-1}gh$ fixes $x$, so it lies in $G_x \le H$, and $g \in H$. Therefore $gB = gHx = Hx = B$. So $B$ is a block. We have also shown that $gB = B$ implies $g \in H$, and hence $G_{\{B\}} = H$.

Thus the two maps are inverse to each other. The orbit-stabilizer theorem for $H$ on $B = Hx$ gives $|B| = |H : G_x|$. If $H \le H'$, then $Hx \subseteq H'x$. If $B \subseteq B'$ are blocks that contain $x$ and $gB = B$, then $gB'$ and $B'$ have the point $gx \in B$ in common, so $gB' = B'$.
:::

::: example ex:prim-hexagon-lattice (The blocks of the hexagon)
In $D_6$ let $\rho$ be the rotation $t \mapsto t + 1$ and $\sigma$ the reflection $t \mapsto -t$. The stabilizer of 0 is $\langle \sigma \rangle$. A subgroup that contains $\sigma$ has the form $\langle \rho^d, \sigma \rangle$ with $d$ a divisor of 6, because its rotations form a cyclic group. So there are four of them, and they give the four blocks that contain the corner 0:
$$
\begin{array}{lcccc} \text{subgroup} & \langle \sigma \rangle & \langle \rho^3, \sigma \rangle & \langle \rho^2, \sigma \rangle & D_6 \\ \text{order} & 2 & 4 & 6 & 12 \\ \text{block} & \{0\} & \{0, 3\} & \{0, 2, 4\} & X \end{array}
$$
@fig:prim-lattice shows the subgroups beside the blocks. The hexagon has no other block systems than the two of @fig:prim-blocks and the two trivial ones.
:::

::: figure fig:prim-lattice {fig=a15-prim-lattice width=0.9}
Left: the subgroups of $D_6$ that contain the stabilizer $\langle \sigma \rangle$ of the corner 0. A line joins a subgroup to a larger one above it, and the number at a line is the index. Right: the corresponding blocks that contain the corner 0, with the same lines for inclusion. The number at a line is the quotient of the sizes.
:::

## Primitive groups

::: definition def:prim-primitive (Primitive group) {lean="none: Mathlib has primitive actions, and the tie is not made yet"}
Let $G$ act transitively on a set $X$ with $|X| \ge 2$. The action is *primitive* if it has only the trivial blocks, and *imprimitive* otherwise. A **primitive permutation group** is a subgroup of $\operatorname{Sym}(X)$ whose action on $X$ is primitive.
:::

The word primitive is used only for transitive actions. A group that acts on two points and fixes both has no block that we could forbid, and we do not call it primitive.

::: corollary cor:prim-maximal (Maximal stabilizers) {lean="none: Mathlib has this for its primitive actions, and the tie is not made yet"}
Let $G$ act transitively on $X$ with $|X| \ge 2$. The action is primitive if and only if $G_x$ is a maximal subgroup of $G$.
:::

::: proof
By @thm:prim-blocks the blocks that contain $x$ correspond to the subgroups between $G_x$ and $G$. The block $\{x\}$ belongs to $G_x$, and $X$ belongs to $G$. So $\{x\}$ and $X$ are the only blocks with the point $x$ if and only if no subgroup lies strictly between. Each block has an image that contains $x$, so the point $x$ decides for all blocks.
:::

So to classify primitive actions is to classify maximal subgroups. This is the reason why primitive groups matter for the structure of any finite group. In the lattice of @fig:prim-lattice the subgroup $\langle \sigma \rangle$ has two steps above it. A primitive action has one step.

::: proposition prop:prim-two-transitive (Two sources of primitive groups) {lean="none: Mathlib has the first part, and the tie is not made yet"}
1. A 2-transitive action on at least two points is primitive.
2. A transitive action on a prime number of points is primitive.
:::

::: proof
For 1, let $B$ be a block with two different points $x$ and $y$, and let $z$ be a third point. There is a $g \in G$ with $gx = x$ and $gy = z$. Then $x \in gB \cap B$, so $gB = B$ and $z \in B$. Hence $B = X$. For 2, the size of a block divides the prime $|X|$.
:::

The converse of part 1 fails. The dihedral group $D_5$ is primitive on the five corners of a pentagon, by part 2. But it cannot send two neighbors to two corners that are not neighbors.

We saw by hand in Section 1.1 that the group of the two shuffles $r$ and $s$ is 2-transitive. So it is primitive. The group of the two perfect shuffles has the blocks $\{t, 11 - t\}$ and is imprimitive.

## Normal subgroups

The orbits of a subgroup $H$ of $G$ need not be blocks. In $D_6$ the reflection $\sigma$ has the orbits $\{0\}, \{1, 5\}, \{2, 4\}, \{3\}$. They do not even have the same size. For a normal subgroup this cannot happen.

::: theorem thm:prim-normal-transitive (Orbits of a normal subgroup) {lean="none: Mathlib has the first part for blocks, and the tie is not made yet"}
Let $G$ act transitively on $X$, and let $N$ be a normal subgroup of $G$. Then the orbits of $N$ form a block system. If $G$ is a primitive permutation group and $N \ne 1$, then $N$ is transitive on $X$.
:::

::: proof
For $g \in G$ and $x \in X$ we have $g(Nx) = (gNg^{-1})gx = N(gx)$. So $g$ sends an orbit of $N$ to an orbit of $N$, and the orbits form a block system. Let $G$ be primitive. Then either each orbit of $N$ has one point, or $X$ is an orbit. In the first case each element of $N$ fixes every point, and $N = 1$, because $G$ is a subgroup of $\operatorname{Sym}(X)$.
:::

This theorem is the main tool of the chapter. It says that a primitive group has no small normal subgroups: by @lem:prim-transitive each normal subgroup $N \ne 1$ satisfies $G = NG_x$, and its order is a multiple of $|X|$.

::: pitfall pit:prim-quasiprimitive (The converse is false)
It can happen that every normal subgroup other than 1 is transitive and the group is still imprimitive. Let $A_5$ act on the cosets of a subgroup $H$ of order 5. The degree is 12, and the action is faithful since $A_5$ is simple. The only normal subgroup other than 1 is $A_5$ itself, which is transitive. But $H$ lies in a dihedral subgroup of order 10, so $H$ is not maximal and there are blocks with two points. You can see this action on the twelve corners of an icosahedron, and the blocks are the six pairs of opposite corners.
:::

The smallest case of the theorem is a regular group.

::: corollary cor:prim-regular-primitive (Regular and primitive) {lean="none: a short consequence that no later library uses"}
A regular action of $G \ne 1$ is primitive if and only if $|G|$ is a prime.
:::

::: proof
The stabilizer is $1$. It is maximal if and only if $G$ has no subgroup other than $1$ and $G$. Then $G$ is generated by any element $a \ne 1$, and a cyclic group without other subgroups has prime order. Conversely, a group of prime order has no other subgroups.
:::

::: check chk:prim-blocks
1. The group $D_4$ acts on the corners $0, 1, 2, 3$ of a square. Find all blocks that contain 0, and the subgroups that belong to them.
2. A transitive group on 12 points has a block with 3 points and a block with 4 points, and both contain the point $x$. Show that their intersection is a block. How many points does it have?
3. Let $N \ne 1$ be a normal subgroup of a primitive group of degree 10. Which orders between 1 and 40 are possible for $N$ by @thm:prim-normal-transitive?
:::
