---
title: Separation
---

Take the closed unit disc and the point $z = (3, 4)$ outside it. The point of the disc nearest to $z$ is $p = (\frac35, \frac45)$, on the ray from $0$ to $z$. The line through the midpoint $(\frac95, \frac{12}{5})$ of $p$ and $z$ with the normal $z - p$ is $3x + 4y = 15$. The disc lies in $3x + 4y \le 5$, and $z$ gives $25$. So this line separates the disc from $z$. The same construction works for each closed convex set (@fig:cvxh-separation, left).

::: proposition prop:cvxh-nearest (The nearest point) {lean="none: Mathlib has it as exists_norm_eq_iInf_of_complete_convex with norm_eq_iInf_iff_real_inner_le_zero"}
Let $C \subseteq \mathbb{R}^n$ be closed, convex and nonempty, and let $z \in \mathbb{R}^n$. Then exactly one point $p \in C$ is nearest to $z$. A point $p \in C$ is this point exactly when $\langle z - p, y - p \rangle \le 0$ for all $y \in C$.
:::

::: proof
Fix $y_0 \in C$ and $\rho = \lVert z - y_0 \rVert$. The set of $y \in C$ with $\lVert z - y \rVert \le \rho$ is compact and not empty. By @thm:extreme-value-rn the distance to $z$ has a least value on it, at a point $p$. Points of $C$ outside this set are farther than $\rho$, so $p$ is nearest to $z$ in $C$. For $y \in C$ and $t \in (0, 1]$ the point $p + t(y - p)$ lies in $C$, so
$$0 \le \lVert z - p - t(y - p) \rVert^2 - \lVert z - p \rVert^2 = -2t\langle z - p, y - p \rangle + t^2\lVert y - p \rVert^2.$$
Divide by $t$ and let $t \to 0$: this gives $\langle z - p, y - p \rangle \le 0$. Conversely, let a point $p \in C$ have this property. Then for all $y \in C$
$$\lVert z - y \rVert^2 = \lVert z - p \rVert^2 - 2\langle z - p, y - p \rangle + \lVert y - p \rVert^2 \ge \lVert z - p \rVert^2 + \lVert y - p \rVert^2.$$
So each $y \ne p$ is farther from $z$ than $p$, and the nearest point is unique.
:::

::: figure fig:cvxh-separation {fig=g26-cvxh-separation width=0.9}
Left: a closed convex set $C$, a point $x$ outside it and the nearest point $p$. The line through $p$ perpendicular to $x - p$ supports $C$, and the parallel line through the midpoint of $p$ and $x$ separates $x$ from $C$ strictly. Right: the closed convex sets $\{xy \ge 1, x > 0\}$ and $\{y \le 0\}$ do not meet, but no line separates them strictly.
:::

Let $H = \{x : \langle u, x \rangle = c\}$ with $u \ne 0$ be a hyperplane. It separates two sets $A$ and $B$ if $\langle u, a \rangle \ge c \ge \langle u, b \rangle$ for all $a \in A$ and $b \in B$. It separates them strictly if both inequalities are strict, as in @sec:cvxh-uses. It separates them properly if it separates them and $A \cup B \not\subseteq H$. Exchanging $u$ for $-u$ exchanges the roles of $A$ and $B$.

::: lemma lem:cvxh-point-separation (A point outside the interior) {lean="none: Mathlib has related forms such as geometric_hahn_banach_point_closed"}
Let $C \subseteq \mathbb{R}^n$ be convex, and let $z \notin \operatorname{int} C$. Then there is a vector $u \ne 0$ with $\langle u, x \rangle \ge \langle u, z \rangle$ for all $x \in C$.
:::

::: proof
If $C = \varnothing$, each $u \ne 0$ works. Let $C \ne \varnothing$. By @prop:cvxh-closure the closure $\overline{C}$ is convex, and it is closed.

First let $z \notin \overline{C}$, and let $p$ be the point of $\overline{C}$ nearest to $z$. Put $u = p - z \ne 0$. By @prop:cvxh-nearest, $\langle u, x \rangle \ge \langle u, p \rangle = \langle u, z \rangle + \lVert u \rVert^2$ for all $x \in C$.

Next let $\operatorname{int} C = \varnothing$. Then $\dim C < n$, since otherwise $\operatorname{relint} C = \operatorname{int} C$ would not be empty by @prop:cvxh-relative-interior. Write $\operatorname{aff} C = x_0 + W$ with $W \ne \mathbb{R}^n$. By @thm:complement there is a vector $u \ne 0$ in $W^\perp$. Then $\langle u, x \rangle = \langle u, x_0 \rangle$ on $\operatorname{aff} C$, which contains $\overline{C}$ by @prop:cvxh-closure. So if $z \in \overline{C}$, the vector $u$ works.

Last let $z \in \overline{C}$ and $\operatorname{int} C \ne \varnothing$. Then $\operatorname{aff} C = \mathbb{R}^n$, and $\operatorname{int} \overline{C} = \operatorname{int} C$ by @prop:cvxh-closure. So $z \notin \operatorname{int}\overline{C}$, and there are points $z_k \notin \overline{C}$ with $z_k \to z$. The first case gives vectors $u_k$, which we take of length $1$. By @thm:bolzano-weierstrass-rn a subsequence tends to a vector $u$ of length $1$. From $\langle u_k, x \rangle \ge \langle u_k, z_k \rangle$ we get $\langle u, x \rangle \ge \langle u, z \rangle$ in the limit.
:::

::: theorem thm:cvxh-separation (Separation of convex sets) {lean="none: Mathlib has the compact and closed case as geometric_hahn_banach_compact_closed"}
Let $A, B \subseteq \mathbb{R}^n$ be nonempty convex sets.

1. If $A \cap B = \varnothing$, $A$ is closed and $B$ is compact, then a hyperplane separates $A$ and $B$ strictly.
2. If $A \cap B = \varnothing$, then a hyperplane separates $A$ and $B$.
3. If $\operatorname{relint} A \cap \operatorname{relint} B = \varnothing$, then a hyperplane separates $A$ and $B$ properly.

Conversely, if a hyperplane separates $A$ and $B$ properly, then $\operatorname{relint} A \cap \operatorname{relint} B = \varnothing$.
:::

::: proof
For sets $X$ and $Y$ write $X - Y$ for the set of the differences $x - y$. If $X$ and $Y$ are convex, so is $X - Y$.

1. The set $D = A - B$ is convex, and $0 \notin D$. It is closed. Indeed, let $a_k - b_k \to d$. By @def:compact-rn a subsequence of $b_k$ tends to some $b \in B$. Then $a_k \to d + b$ along it, and $d + b \in A$ since $A$ is closed. Let $p$ be the point of $D$ nearest to $0$. By @prop:cvxh-nearest $\langle p, a - b \rangle \ge \lVert p \rVert^2 > 0$ for all $a \in A$ and $b \in B$. The function $\langle p, b \rangle$ has a largest value $\beta$ on $B$ by @thm:extreme-value-rn. With $c = \beta + \lVert p \rVert^2/2$ we get $\langle p, a \rangle > c > \langle p, b \rangle$.
3. Let $A' = \operatorname{relint} A$ and $B' = \operatorname{relint} B$. They are convex by @lem:cvxh-segment, and nonempty by @prop:cvxh-relative-interior. So $D = A' - B'$ is convex, and $0 \notin D$. Let $V$ be the span of $D$. The set $D + V^\perp$ is convex and does not contain $0$: if $d + w = 0$ with $d \in D$ and $w \in V^\perp$, then $d = -w \in V \cap V^\perp = \{0\}$. By @lem:cvxh-point-separation there is $u \ne 0$ with $\langle u, d + w \rangle \ge 0$ for all $d \in D$ and $w \in V^\perp$. Since $w$ may be replaced by $tw$ for all $t \in \mathbb{R}$, we get $\langle u, w \rangle = 0$, so $u \in (V^\perp)^\perp = V$ by @thm:complement. If $\langle u, d \rangle = 0$ for all $d \in D$, then $u \perp V$, so $u = 0$. Hence $\langle u, a \rangle \ge \langle u, b \rangle$ for all $a \in A'$ and $b \in B'$, with a strict inequality for some pair. Choose $c$ with $\inf_{A'} \langle u, a \rangle \ge c \ge \sup_{B'} \langle u, b \rangle$. The inequalities pass to the closures, which contain $A$ and $B$ by @prop:cvxh-closure. The two points of a pair with a strict inequality do not both lie in $H$.
2. Disjoint sets have disjoint relative interiors, so part 3 applies.

For the converse, let $H$ separate $A$ and $B$ properly, and suppose $z \in \operatorname{relint} A \cap \operatorname{relint} B$. Then $\langle u, z \rangle = c$. Let $a \in A$. For small $\varepsilon > 0$ the point $z - \varepsilon(a - z)$ lies in $A$, so $c - \varepsilon(\langle u, a \rangle - c) \ge c$. Thus $\langle u, a \rangle \le c$, and so $a \in H$. In the same way $B \subseteq H$, against properness.
:::

Part 3 allows that $A$ and $B$ lie in one hyperplane $H_0$. Then $H_0$ does not separate them properly, but another hyperplane may. The segments $[0, 1] \times \{0\}$ and $[1, 2] \times \{0\}$ lie on the $x$-axis, and the line $x = 1$ separates them properly.

In part 1 the word "compact" is needed (@fig:cvxh-separation, right). The sets $A = \{(x, y) : x > 0, xy \ge 1\}$ and $B = \{(x, y) : y \le 0\}$ are closed, convex and disjoint. A line that separates them strictly contains no point of $B$, so it is parallel to the $x$-axis, say $y = c$. Since $B$ contains points with large $-y$, the set $B$ lies in $y < c$, and $c > 0$. But the point $(k, 1/k) \in A$ has $1/k < c$ for large $k$. The axis $y = 0$ separates the sets, not strictly.

::: corollary cor:cvxh-halfspaces (Closed convex sets are intersections of half-spaces) {lean="none: Mathlib does not state it in this form"}
A closed convex set $C \subseteq \mathbb{R}^n$ is the intersection of the closed half-spaces that contain it.
:::

::: proof
For $C = \mathbb{R}^n$ the intersection is empty, and we read it as $\mathbb{R}^n$. For $C = \varnothing$ the two half-spaces $x_1 \ge 1$ and $x_1 \le 0$ have an empty intersection. Otherwise let $z \notin C$. Part 1 of @thm:cvxh-separation with $A = C$ and $B = \{z\}$ gives a closed half-space that contains $C$ and misses $z$.
:::

A supporting hyperplane of a set $C$ at a point $z$ is a hyperplane through $z$ with $C$ on one of its closed sides.

::: theorem thm:cvxh-support (Supporting hyperplanes) {lean="none: Mathlib does not state it in this form"}
Let $C \subseteq \mathbb{R}^n$ be convex and $z \in C$.

1. If $z \notin \operatorname{int} C$, then $C$ has a supporting hyperplane at $z$.
2. If $z \notin \operatorname{relint} C$, then $C$ has a supporting hyperplane at $z$ that does not contain $C$.
:::

::: proof
Part 1 is @lem:cvxh-point-separation with the hyperplane $\{x : \langle u, x \rangle = \langle u, z \rangle\}$. For part 2, the sets $\{z\}$ and $C$ have disjoint relative interiors, since $\operatorname{relint}\{z\} = \{z\}$. By part 3 of @thm:cvxh-separation a hyperplane $H = \{\langle u, x \rangle = c\}$ has $\langle u, z \rangle \le c \le \langle u, x \rangle$ for $x \in C$, and $\{z\} \cup C \not\subseteq H$. Since $z \in C$, we get $\langle u, z \rangle = c$. So $H$ supports $C$ at $z$ and does not contain $C$.
:::

If $C$ has no interior points, part 1 says little: a hyperplane that contains $\operatorname{aff} C$ supports $C$ at each point. Part 2 is the useful form. It works at the points of $C \setminus \operatorname{relint} C$, the relative boundary that lies in $C$.

::: check chk:cvxh-separation
1. Find the points of the square $[0, 1]^2$ nearest to $(3, 0.5)$ and to $(2, 3)$.
2. For which $c$ does the line $x + y = c$ separate the closed unit disc and the point $(2, 2)$ strictly?
3. Can a line separate the segments $[0, 2] \times \{0\}$ and $[1, 3] \times \{0\}$ properly?
:::
