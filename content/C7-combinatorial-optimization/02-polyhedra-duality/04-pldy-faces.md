---
title: Faces
---

A cube has corners, edges and sides. We can find each of them with a linear function. On the cube $[0, 1]^3$ the function $x_1$ has the largest value 1, and it has this value on a whole side. The function $x_1 + x_2$ is largest on an edge, and $x_1 + x_2 + x_3$ is largest at one corner. This is how we define such parts for every polyhedron.

## Valid inequalities and faces

Recall that a [[polyhedron-convex|polyhedron]] is a set $P = \{x \in \mathbb{R}^n : Ax \le b\}$ with finitely many rows (@def:cvxs-polyhedron). It can be empty and it can be unbounded.

::: definition def:pldy-face (Valid inequality, face)
Let $P$ be a polyhedron in $\mathbb{R}^n$, $c$ a row vector and $\delta$ a number.

1. The inequality $cx \le \delta$ is a **valid inequality** for $P$ if it holds for each $x \in P$.
2. A **face of a polyhedron** $P$ is a set $\{x \in P : cx = \delta\}$, where $cx \le \delta$ is a valid inequality for $P$. We say that the inequality *defines* this face.
:::

::: lean def:pldy-face
:::

The row $c = 0$ is allowed. The inequality $0x \le 0$ defines the face $P$, and $0x \le 1$ defines the empty face. *So $P$ and $\emptyset$ are faces of $P$ in this volume.* The other faces are the *proper* faces. For a nonempty $P$ the inequality can also be too weak: $x_1 \le 5$ is valid for the cube and defines the empty face.

The valid inequalities of a polyhedron are the ones that its rows prove.

::: corollary cor:pldy-valid (All valid inequalities)
Let $P = \{x : Ax \le b\}$ be nonempty. Then $cx \le \delta$ is valid for $P$ if and only if there is $y \ge 0$ with $yA = c$ and $yb \le \delta$.
:::

::: proof
If $y$ is such a vector and $x \in P$, then $cx = yAx \le yb \le \delta$. Conversely, let the inequality be valid. Then $\max \{cx : x \in P\}$ is finite, and the main form of duality (@prop:pldy-duality) gives $y \ge 0$ with $yA = c$ and $yb = \max \{cx : x \in P\} \le \delta$.
:::

::: lean cor:pldy-valid
:::

For an empty $P$ each inequality is valid, and the corollary can fail. For example, no multiple of $0x \le -1$ gives $c = 1$.

## The structure of the faces

Work with the square $[0, 1]^2$ and its rows $x_1 \le 1$, $x_2 \le 1$, $-x_1 \le 0$, $-x_2 \le 0$. Make a set of rows tight, that is, replace $\le$ by $=$. No row gives the square. One row gives a side. The rows 1 and 2 give the corner $(1, 1)$, and the rows 1 and 3 give the empty set. These are all the faces: the square, 4 sides, 4 corners and $\emptyset$. The theorem says that this always works.

For a set $I$ of row numbers, let $A_I x \le b_I$ be the system of these rows. A *minimal face* is a nonempty face that contains no other nonempty face.

::: theorem thm:pldy-faces (Faces of a polyhedron) {lean="none: Mathlib has IsExposed, not the faces of a system of inequalities"}
Let $P = \{x \in \mathbb{R}^n : Ax \le b\}$, where $A$ has $m$ rows.

1. A nonempty set $F$ is a face of $P$ if and only if $F = \{x \in P : A_I x = b_I\}$ for some set $I$ of rows. So $P$ has at most $2^m$ nonempty faces, and each face is a polyhedron.
2. Let $F$ be a face of $P$. The faces of $F$ are exactly the faces of $P$ that are contained in $F$.
3. A nonempty face $F$ is minimal if and only if it is an affine subspace. Then $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$ for some $I$, and $F$ is a translate of $\{x : Ax = 0\}$. So all minimal faces have the dimension $n - \operatorname{rank} A$.
4. Each nonempty face contains a minimal face.
5. A set $\{v\}$ is a face of $P$ if and only if $v$ is a corner (an extreme point) of $P$. If $P$ is not empty, it has a corner if and only if $\operatorname{rank} A = n$.
:::

::: proof
1. For a set $I$ of rows, let $c$ be the sum of the $a_i$ and $\delta$ the sum of the $b_i$ with $i \in I$. Then $cx \le \delta$ is valid for $P$. Equality holds exactly when each row of $I$ is tight. For $I = \emptyset$ this is $0x \le 0$. Conversely, let $F = \{x \in P : cx = \delta\}$ be a nonempty face. Then $\delta = \max \{cx : x \in P\}$. By duality there is $y \ge 0$ with $yA = c$ and $yb = \delta$. Let $I = \{i : y_i > 0\}$. For $x \in P$ we have
$$ \delta - cx = yb - yAx = \sum_{i \in I} y_i (b_i - a_i x) . $$
Each term is at least 0. So $cx = \delta$ exactly when $a_i x = b_i$ for each $i \in I$.
2. The empty set is a face of both. Let $F = \{x \in P : A_I x = b_I\}$ be nonempty. It is the polyhedron with the rows of $P$ and the rows $-A_I x \le -b_I$. By part 1, a nonempty face of $F$ comes from making some of these rows tight. The new rows are tight already. So we get $\{x \in P : A_{I \cup J} x = b_{I \cup J}\}$ for a set $J$ of rows of $P$, and this is a face of $P$. Conversely, let $G = \{x \in P : cx = \delta\}$ be a face of $P$ with $G \subseteq F$. The inequality is valid for $F$ too, and $G = \{x \in F : cx = \delta\}$.
3. Let $F$ be minimal, and let $I$ be the set of *all* rows that are tight at each point of $F$. By part 1, $F = \{x \in P : A_I x = b_I\}$. Suppose that some $z$ has $A_I z = b_I$ and $z \notin F$. Take $x \in F$ and go from $x$ to $z$. The rows of $I$ stay tight on the way. Since $z \notin P$, there is a last point $x'$ of $P$ on the segment, and there a row $j$ is tight that is violated behind $x'$. So $j \notin I$. Now $\{u \in F : a_j u = b_j\}$ is a face of $P$. It contains $x'$, and it is not all of $F$ since $j \notin I$. This contradicts the choice of $F$. So $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$, an affine subspace.

   Conversely, let the face $F$ be an affine subspace, and let $F' = \{x \in F : cx = \delta\}$ be a nonempty face of $P$ inside $F$, with $cx \le \delta$ on $F$. A linear function that is bounded above on an affine subspace is constant on it. So $F' = F$, and $F$ is minimal.

   For the translates, let $F = \{x : A_I x = b_I\}$ be minimal, $x \in F$, and $A_I u = 0$. Then $x + tu \in F \subseteq P$ for each real $t$. So $a_j x + t\, a_j u \le b_j$ for each row $j$ and all $t$, and this forces $a_j u = 0$. Hence $\{u : A_I u = 0\} = \{u : Au = 0\}$.
4. By part 1 there are finitely many nonempty faces inside $F$, and $F$ is one of them. One that contains no other is minimal.
5. Let $\{v\} = \{x \in P : cx = \delta\}$, and let $v$ be the midpoint of $p, q \in P$. Then $cp \le \delta$ and $cq \le \delta$ have the mean $\delta$, so both are equalities, and $p = q = v$. Conversely, let $v$ be a corner. By @prop:cvxs-extreme-active there are $n$ independent rows $I$ that are tight at $v$. So $\{x \in P : A_I x = b_I\} = \{v\}$ is a face. The last claim follows from parts 3 and 4: a minimal face is a point exactly when $\operatorname{rank} A = n$, and a face with one point is minimal.
:::

@fig:pldy-faces shows the faces of three polyhedra.

::: figure fig:pldy-faces {fig=c7-pldy-faces width=0.95}
Left: a pyramid with a square base. It has 5 corners, 8 edges and 5 sides. Four sides meet at the top. Middle: an unbounded polyhedron in the plane with 2 corners, 3 edges, and itself as the last face. Two of the edges are rays. Right: the strip $0 \le x_1 \le 1$ in the plane has no corner. Its minimal faces are the two dashed lines.
:::

::: example ex:pldy-pyramid (The faces of a pyramid)
The pyramid of @fig:pldy-faces is the set of the $x \in \mathbb{R}^3$ with
$$ -x_3 \le 0, \qquad x_1 + x_3 \le 1, \quad -x_1 + x_3 \le 1, \quad x_2 + x_3 \le 1, \quad -x_2 + x_3 \le 1 . $$
The base is the square with the corners $(\pm 1, \pm 1, 0)$, and the top is $(0, 0, 1)$. The program below tries all $2^5 = 32$ sets of rows. It finds these nonempty faces.

| dimension | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| faces | 5 | 8 | 5 | 1 |

With the empty face there are 20 faces. At a corner of the base three rows are tight. At the top the four rows 2, 3, 4, 5 are tight. Different sets of rows give the top: the sets $\{2, 3\}$ and $\{4, 5\}$, the four sets of three of these rows, and all four of them. These are 7 of the 32 sets. In the words of C4, the top is a degenerate corner.
:::

```go file=examples/C7/polyhedra/faces.go region=faces
for set := 0; set < 1<<len(rows); set++ {
    var f Face
    var points [][]*big.Rat
    for k, v := range corners { // the corners on which all rows of the set are tight
        on := true
        for i, r := range rows {
            on = on && (set>>i&1 == 0 || Dot(r.A, v).Cmp(r.B) == 0)
        }
        if on {
            f.Corners, points = append(f.Corners, k), append(points, v)
        }
    }
    if len(points) == 0 || seen[fmt.Sprint(f.Corners)] {
        continue // the empty face, or a face that another set of rows gave
    }
    seen[fmt.Sprint(f.Corners)] = true
    f.Dim = Dim(points)
    out = append(out, f)
}
```

The program stores a face by the list of its corners. This is correct for a polytope, because a face of a polytope is a polytope with corners that are corners of $P$, by parts 2 and 5. It looks at $2^m$ sets, so it is a tool for about 20 rows.

## The optimal face

::: corollary cor:pldy-optimal-face (The optimal points form a face) {lean="none: a short consequence of the theorem"}
Let $P$ be a polyhedron, and let $\delta = \max \{cx : x \in P\}$ be finite. Then the maximum is attained, the optimal points form a nonempty face of $P$, and there is a minimal face on which each point is optimal.
:::

::: proof
The maximum is attained by @prop:pldy-duality. The inequality $cx \le \delta$ is valid, and it defines the set of the optimal points. By part 4 of @thm:pldy-faces this face contains a minimal face.
:::

For a polytope this says that some corner is optimal. We need the version for all polyhedra because many polyhedra of this volume are unbounded. For example, if all costs are nonnegative and we minimize, we can add to each feasible point all vectors with nonnegative coordinates. The minimum does not change, and the larger polyhedron often has a shorter description.

::: check chk:pldy-faces
1. Give a valid inequality for the strip $0 \le x_1 \le 1$ in $\mathbb{R}^2$ that defines the face $x_1 = 1$. Which rows $c$ have a finite maximum on the strip?
2. How many faces has the cube $[0, 1]^3$, with $\emptyset$ and the cube itself? Which sets of rows give the empty face?
3. The set $\{x \in \mathbb{R}^n : Ax = b\}$ is a polyhedron. Which are its faces, if it is not empty?
:::
