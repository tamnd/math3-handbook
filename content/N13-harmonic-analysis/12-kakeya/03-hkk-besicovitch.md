---
title: A set of measure 0
---

## The limit of trees

The tree has a positive area and segments only in the directions of one triangle. We now repeat the construction inside smaller and smaller neighborhoods. For this the triangles must not move far.

::: lemma lem:hkk-refine (Trees in a neighborhood) {lean="none: new; Mathlib has no such construction"}
Let $T$ be a triangle, $U \supset T$ an open set and $\varepsilon > 0$. There are finitely many triangles in $U$ with a union of area less than $\varepsilon$ and the following property. Each segment from the vertex of $T$ to a point of its base has a translate that joins the vertex of one of these triangles to a point of its base.
:::

::: proof
Let $d > 0$ be less than the distance from $T$ to the complement of $U$. Divide the base of $T$ into parts of length less than $d$, and join the points of division to the vertex. To each of the triangles that we get, apply @thm:hkk-perron with $\alpha$ and $k$ so that the factor in @eq:hkk-perron is less than $\varepsilon/|T|$. The areas of the trees then have a sum less than $\varepsilon$. A thin triangle moves parallel to the base, and its base stays in a segment of length less than $d$. So it moves by less than $d$ and stays in $U$. Each segment from the vertex of $T$ to the base is in one of the thin triangles, and it moves with it.
:::

::: theorem thm:hkk-besicovitch (Besicovitch) {lean="none: new; Mathlib has no Besicovitch sets"}
There is a compact set of measure $0$ in $\mathbb{R}^2$ that contains a unit segment in every direction.
:::

A limit of trees should be the set. But a limit of segments must stay in the set, and so we take the intersection of closed neighborhoods that shrink.

::: proof
Let $T$ be the triangle with the vertices $(-1, 0)$, $(1, 0)$ and $(0, 1)$. The segments from $(0, 1)$ to the base have a length of at least $1$. Their directions are those that make an angle of at most $\frac\pi4$ with the vertical axis.

We construct finite unions $F_0, F_1, \dots$ of triangles and bounded open sets $U_0, U_1, \dots$ with
$$ F_i \subset U_i , \qquad \overline{U_{i+1}} \subset U_i , \qquad |\overline{U_i}| \le 2^{-i} \quad (i \ge 1) . $$ {#eq:hkk-nested}
Let $F_0 = T$, and let $U_0$ be a bounded open set that contains $T$. If $F_i$ and $U_i$ are known, apply @lem:hkk-refine to each triangle of $F_i$ in $U_i$. The union $F_{i+1}$ of all new triangles can have an area less than $2^{-i-1}$. It is a compact subset of $U_i$. The closed $\eta$-neighborhoods of $F_{i+1}$ decrease to $F_{i+1}$ for $\eta \to 0$, and so do their areas. So for a small $\eta$ the open $\eta$-neighborhood $U_{i+1}$ has the properties @eq:hkk-nested.

Let $K_1 = \bigcap_i \overline{U_i}$. This set is compact, and its area is $0$. Let $I$ be a segment from the vertex of $T$ to the base. By the property in @lem:hkk-refine and induction, $F_i$ contains a translate $I + v_i$. The vectors $v_i$ are bounded, because $U_0$ is bounded. So a subsequence converges to a vector $v$. For each $m$ and all $i \ge m$ we have $I + v_i \subset U_i \subset \overline{U_m}$. As $\overline{U_m}$ is closed, $I + v \subset \overline{U_m}$. Hence $I + v \subset K_1$.

So $K_1$ contains a unit segment in every direction with an angle of at most $\frac\pi4$ to the vertical axis. The rotation of $K_1$ by $\frac\pi2$ has the other directions, and the union of both sets has all of them.
:::

The set $B \times [0, 1]$ with this set $B$ is a Besicovitch set in $\mathbb{R}^3$ (@exr:hkk-product), and in the same way there is one in each $\mathbb{R}^n$ with $n \ge 2$.

::: pitfall
The proof does not say that the needle can turn in $K_1$. The segments of two directions near each other can be far apart, because the thin triangles have moved. To turn the needle we need paths between them.
:::

## The needle turns

In the thin triangle $T_j$ the needle can turn around the vertex, from one side of $T_j$ to the other. The next thin triangle begins with the same direction at another place. So we need a way between two parallel segments that costs little area.

::: lemma lem:hkk-pal (Joins of Pál) {lean="none: new; Mathlib has no such construction"}
Let $I$ and $I'$ be parallel unit segments in the plane and $\eta > 0$. There is a compact set of area less than $\eta$ in which a needle can move continuously from $I$ to $I'$.
:::

::: proof
If $I$ and $I'$ are on one line, the needle moves along it, and the area is $0$. Otherwise let $h$ be the distance of the two parallel lines, and let $0 < \varphi < \min(\eta, \frac\pi2)$. Take a line that crosses the first line at a point $A$ and the second line at a point $A'$, with the angle $\varphi$. The needle moves on the first line until one end is at $A$. It turns by $\varphi$ around $A$ and moves along the third line until the same end is at $A'$. It turns back by $\varphi$ around $A'$, and moves on the second line to $I'$. The segments have the area $0$. The two sectors of radius $1$ have the area $\frac\varphi2$ each (@fig:hkk-pal).
:::

::: figure fig:hkk-pal {fig=n13-hkk-pal width=0.9}
A join of Pál with $\varphi = 12^\circ$ between two needles on parallel lines. The area of the two sectors is $\varphi = 0.209$. A smaller angle needs a longer way between the lines, but less area.
:::

::: theorem thm:hkk-needle (The needle in a small area) {lean="none: new; Mathlib has no such construction"}
For each $\varepsilon > 0$ there is a compact set of area less than $\varepsilon$ in which a unit needle can move continuously so that at the end its two ends have changed places.
:::

::: proof
Let $T$ be the triangle of the proof of @thm:hkk-besicovitch. It has the height $1$ and a right angle at the vertex. By @thm:hkk-perron there is a tree $T_1, \dots, T_N$ of $T$ with $N = 2^k$ and an area less than $\frac\varepsilon4$. The sector of radius $1$ of $T_j$ at the vertex $V_j$ lies in $T_j$, because the height of $T_j$ is $1$. So the needle can turn in $T_j$ from the left side to the right side, with one end at $V_j$.

The right side of $T_j$ and the left side of $T_{j+1}$ are translates of one segment of $T$. So by @lem:hkk-pal a needle can move from the right side of $T_j$ to the left side of $T_{j+1}$ in a set of area less than $\frac{\varepsilon}{4N}$. With $N - 1$ such joins the needle turns by $\frac\pi2$, in a set $K_1$ of area less than $\frac\varepsilon2$.

Let $K_2$ be the rotation of $K_1$ by $\frac\pi2$. The last position in $K_1$ is parallel to the first position in $K_2$, and the end at the vertex of $T_N$ corresponds to the end at the first vertex. So one join leads from $K_1$ to $K_2$. After $K_2$ the needle has turned by $\pi$. A last join brings it to the line of its first position, with its ends exchanged. Both joins can have an area so small that the total area is less than $\varepsilon$.
:::

There is no needle set of measure $0$ of this kind (@exr:hkk-pal). The needle must sweep out some area when it turns, and only the infimum is $0$.

::: check chk:hkk-besicovitch
1. Where does the proof of @thm:hkk-besicovitch use that the $\overline{U_i}$ are closed and nested?
2. Why does @lem:hkk-refine first divide $T$ into triangles with short bases?
3. How long is the way along the third line in a join with $h = 1$ and $\varphi = 0.001$?
4. Is the set $K_1$ of the first proof connected if all $F_i$ are connected?
:::
