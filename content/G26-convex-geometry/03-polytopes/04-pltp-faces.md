---
title: Faces and facets
---

## Faces of a polytope

::: definition def:pltp-face (Face) {lean="none: Mathlib has IsExposed for exposed sets"}
Let $P \subseteq \mathbb{R}^n$ be a nonempty polytope. For $u \in \mathbb{R}^n$ let $F(P, u) = \{ x \in P : \langle x, u \rangle = h_P(u) \}$. A *face* of $P$ is the empty set or a set $F(P, u)$ with $u \in \mathbb{R}^n$. The faces other than $P$ are *proper*. Let $d = \dim P$. The faces of dimension $0$, $1$, $d - 2$ and $d - 1$ are the *vertices*, *edges*, *ridges* and *facets* of $P$, and $\operatorname{vert} P$ is the set of vertices. The only face of $\varnothing$ is $\varnothing$.
:::

Since $h_P(0) = 0$, we get $F(P, 0) = P$, so $P$ is a face of itself. The empty face has dimension $-1$ (@def:cvxh-affine-hull), and Chapter 4 counts it with $f_{-1} = 1$. For $u \ne 0$ the set $F(P, u)$ is the face of @def:cbod-support-function. So the nonempty faces of $P$ are its exposed faces (@def:cbod-exposed) and $P$ itself.

In this section $P = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ is a nonempty polytope with a fixed list of rows, which exists by @thm:pltp-main. For $x \in P$ the *active set* is $I(x) = \{ i : \langle a_i, x \rangle = b_i \}$. For a set $J$ of rows let $P_J = \{ x \in P : \langle a_i, x \rangle = b_i \text{ for } i \in J \}$, so $P_\varnothing = P$. For the square $[-1, 1]^2$ with the rows $\pm x_1 \le 1$ and $\pm x_2 \le 1$, the corner $(1, 1)$ has two active rows with independent normals, and the point $(1, 0)$ has one.

::: lemma lem:pltp-normal-cone (Normal cones of a polytope) {lean="none: Mathlib has no normal cone of a convex set"}
For $x \in P$, the normal cone of @def:cbod-normal-cone is $N(P, x) = \operatorname{pos}\{ a_i : i \in I(x) \}$.
:::

::: proof
Let $u = \sum_{i \in I(x)} \lambda_i a_i$ with $\lambda_i \ge 0$. For $y \in P$, $\langle y, u \rangle \le \sum_i \lambda_i b_i = \langle x, u \rangle$, so $u \in N(P, x)$. Conversely, let $u \in N(P, x)$ and suppose that $u$ is not in the cone. By @cor:pltp-farkas there is a $y$ with $\langle a_i, y \rangle \le 0$ for $i \in I(x)$ and $\langle u, y \rangle > 0$. The rows outside $I(x)$ hold strictly at $x$, so $x + \varepsilon y \in P$ for a small $\varepsilon > 0$. But $\langle x + \varepsilon y, u \rangle > \langle x, u \rangle = h_P(u)$, which is false.
:::

::: proposition prop:pltp-faces (Faces of a polytope) {lean="none: Mathlib has IsExposed and no face structure of polytopes"}

1. The nonempty faces of $P$ are the nonempty sets $P_J$. So $P$ has finitely many faces.
2. Let $F$ be a nonempty face and $I(F) = \bigcap_{x \in F} I(x)$. Then $F = P_{I(F)}$, $\operatorname{aff} F = \{ y : \langle a_i, y \rangle = b_i \text{ for } i \in I(F) \}$, $\dim F = n - \operatorname{rank}\{ a_i : i \in I(F) \}$, and a point $x \in F$ lies in $\operatorname{relint} F$ if and only if $I(x) = I(F)$.
3. A proper face $F$ misses $\operatorname{relint} P$ and has $\dim F < \dim P$.
4. If $P = \operatorname{conv} X$ with $X$ finite, then each face $F$ is $\operatorname{conv}(X \cap F)$. The vertices of $P$ are its extreme points, they lie in $X$, and $P = \operatorname{conv} \operatorname{vert} P$. A point $x \in P$ is a vertex if and only if the $a_i$ with $i \in I(x)$ span $\mathbb{R}^n$.
5. A face of a face of $P$ is a face of $P$, and the intersection of two faces is a face.
:::

::: proof

1. Let $F = F(P, u)$ be nonempty and $x \in F$. Then $u \in N(P, x)$, so by @lem:pltp-normal-cone $u = \sum_{i \in J} \lambda_i a_i$ with $J \subseteq I(x)$ and all $\lambda_i > 0$. For $y \in P$, $\langle y, u \rangle \le \sum_{i \in J} \lambda_i b_i = h_P(u)$, with equality if and only if $y \in P_J$. So $F = P_J$. Conversely, let $P_J \ne \varnothing$ and $u = \sum_{i \in J} a_i$. For $y \in P$, $\langle y, u \rangle \le \sum_{i \in J} b_i$, with equality exactly on $P_J$. So $F(P, u) = P_J$.
2. By part 1, $F = P_J$ for some $J \subseteq I(F)$, so $P_{I(F)} \subseteq F \subseteq P_{I(F)}$. For each row $j \notin I(F)$ choose $x_j \in F$ with $\langle a_j, x_j \rangle < b_j$, and let $x_0$ be the mean of these points, or any point of $F$ if there are none. Then $I(x_0) = I(F)$. Let $E$ be the affine subspace on the right. Near $x_0$ each point of $E$ satisfies the rows outside $I(F)$, so a ball about $x_0$ in $E$ lies in $F$. Hence $\operatorname{aff} F = E$, and @thm:rank-nullity gives the dimension. The same argument works at each $x \in F$ with $I(x) = I(F)$, so $x \in \operatorname{relint} F$. Now let $x \in \operatorname{relint} F$ and $j \in I(x)$. If some $y \in F$ had $\langle a_j, y \rangle < b_j$, then $x + \varepsilon(x - y) \in F$ for a small $\varepsilon > 0$, and this point breaks row $j$. So $j \in I(F)$.
3. Let $F = F(P, u) \ne P$, so the function $\langle \cdot, u \rangle$ is not constant on $P$. If $x \in F \cap \operatorname{relint} P$, take $y \in P$ with $\langle y, u \rangle < \langle x, u \rangle$. Then $x + \varepsilon(x - y) \in P$ for a small $\varepsilon > 0$, and its value is above $h_P(u)$. For the dimension, $\operatorname{aff} F$ lies in $\operatorname{aff} P \cap \{ \langle \cdot, u \rangle = h_P(u) \}$, a proper affine subspace of $\operatorname{aff} P$.
4. Let $F = F(P, u)$ and $x = \sum_j \lambda_j x_j \in F$ with $x_j \in X$ and $\lambda_j > 0$. Each $\langle x_j, u \rangle \le h_P(u)$, and the mean is $h_P(u)$, so each $x_j \in F$. So $F = \operatorname{conv}(X \cap F)$. Let $\{v\} = F(P, u)$ be a vertex. If $v = (y + z)/2$ with $y, z \in P$, then $y, z \in F(P, u)$, so $y = z = v$, and $v$ is extreme. Also $\{v\} = \operatorname{conv}(X \cap \{v\})$, so $v \in X$. Conversely, let $x$ be an extreme point, $J = I(x)$, and $E = \{ y : \langle a_i, y \rangle = b_i \text{ for } i \in J \}$. As in part 2, the points of $E$ near $x$ lie in $P$. If $w \ne 0$ is a direction of $E$, then $x \pm \varepsilon w \in P$ for a small $\varepsilon > 0$, which is false. So $E = \{x\}$, and $P_J = \{x\}$ is a vertex. Now @thm:cvxh-minkowski gives $P = \operatorname{conv} \operatorname{vert} P$. The rank test follows from part 2.
5. Let $F = P_J$ be a nonempty face and $G$ a face of $F$. The polytope $F$ has the rows $\langle a_i, x \rangle \le b_i$ for all $i$ and $-\langle a_j, x \rangle \le -b_j$ for $j \in J$. The new rows hold with equality on all of $F$. So part 1, applied to $F$, gives $G = \varnothing$ or $G = P_{J \cup K}$ for a set $K$ of rows of $P$, and this is a face of $P$. Finally, $P_J \cap P_K = P_{J \cup K}$.
:::

Part 5 fails for convex bodies. In @ex:cbod-stadium, $F(F(K, e_2), e_1) = \{(1, 1)\}$ is a face of a face of the stadium $K$, but it is not an exposed face of $K$. For a polytope each face of a face is a face, so it is an exposed face or the polytope itself.

## Facets

In the square, the row $x_1 + x_2 \le 2$ is redundant. It holds with equality only at the corner $(1, 1)$, so it does not give a facet. The theorem says that the facets give the shortest list of rows.

To find facets we may assume that $\dim P = n$. Indeed, an affine bijection from $\operatorname{aff} P$ onto $\mathbb{R}^d$ carries $P$ to a polytope with interior points. A linear function on $\mathbb{R}^n$ becomes an affine function on $\mathbb{R}^d$, and each affine function on $\mathbb{R}^d$ comes from a linear function on $\mathbb{R}^n$ plus a constant. So the faces and their dimensions correspond.

::: theorem thm:pltp-facets (Facets) {lean="none: Mathlib has no facets of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$ and $A = \operatorname{aff} P$. For each facet $F$ choose $u_F$ with $F = F(P, u_F)$.

1. $P = A \cap \{ x : \langle x, u_F \rangle \le h_P(u_F) \text{ for each facet } F \}$.
2. Let $P = A \cap \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$. Then each facet $F$ is $P_{\{i\}}$ for some $i$, so $m$ is at least the number of facets. If $d = n$, then this row $i$ is a positive multiple of the row $\langle x, u_F \rangle \le h_P(u_F)$.
3. Each proper face is the intersection of the facets that contain it.
:::

::: proof
By the remark above we may assume $d = n$, so $A = \mathbb{R}^n$. We may also drop the rows with $a_i = 0$, since $P \ne \varnothing$ makes them hold everywhere.

*Part 2.* Let $F$ be a facet. By @prop:pltp-faces, part 2, $F = P_{I(F)}$ and the $a_i$ with $i \in I(F)$ span a line. Take $i \in I(F)$. Then $P_{\{i\}}$ is a face that contains $F$. It is proper, since $a_i \ne 0$ and $P$ has interior points, so $\dim P_{\{i\}} \le n - 1$ by part 3 of @prop:pltp-faces. If $F = F(P, u)$, then also $F = F(P_{\{i\}}, u)$, so $F$ is a face of $P_{\{i\}}$. Part 3 again shows that $F = P_{\{i\}}$, since $\dim F = n - 1$. The hyperplane $\langle a_i, x \rangle = b_i$ contains $\operatorname{aff} F$, which has dimension $n - 1$, so it is $\operatorname{aff} F$. Of the two closed half-spaces of this hyperplane, only one holds $P$, and the rows $i$ and $\langle x, u_F \rangle \le h_P(u_F)$ both describe it.

*Part 1.* Drop rows from the list, one at a time, as long as the set stays $P$. In the final list, let $k$ be a row. Some $y$ satisfies all other rows but not row $k$. Take $x_0 \in \operatorname{int} P$ (@prop:cvxh-relative-interior). All rows hold strictly at $x_0$, and the other rows hold at $y$. So they hold strictly on the segment from $x_0$ to $y$, except perhaps at $y$, and row $k$ changes from strict to false. Hence some point $z$ of the segment has $I(z) = \{k\}$. Then $I(P_{\{k\}}) = \{k\}$, and by @prop:pltp-faces, part 2, the face $P_{\{k\}}$ has dimension $n - 1$. So it is a facet $F$. By part 2, row $k$ is a positive multiple of the row of $F$. So the set on the right in part 1 lies in $P$, and it contains $P$.

*Part 3.* Use the list of facet rows from part 1, one row for each facet. A nonempty proper face $F$ is $P_{I(F)}$ with $I(F) \ne \varnothing$, since $F \ne P$. So $F$ is the intersection of the facets $P_{\{i\}}$ with $i \in I(F)$, and these are the facets that contain $F$. For $F = \varnothing$, suppose that a point $v$ lies in all facets. Then $P \subseteq v + C$ with $C = \{ y : \langle y, u_F \rangle \le 0 \text{ for all } F \}$. If $y \in C$ and $y \ne 0$, then $v + t y \in P$ for all $t \ge 0$, and $P$ is not bounded. So $C = \{0\}$ and $P = \{v\}$, which is false for $d \ge 1$.
:::

If $d < n$, the list in part 1 is the least one inside $A$, but each row may be changed by a linear function that is constant on $A$. In $\mathbb{R}^n$ one also needs the equations of $A$.

::: check chk:pltp-faces

1. Find all faces of the triangle $\operatorname{conv}\{0, e_1, e_2\}$ and their active sets for the rows $-x_1 \le 0$, $-x_2 \le 0$, $x_1 + x_2 \le 1$.
2. Is the point $(1, 0, 0)$ a vertex of the cube $[-1, 1]^3$? Use the rank test.
3. Find the normal cone of the cube $[-1, 1]^3$ at $(1, 1, 1)$.
:::
