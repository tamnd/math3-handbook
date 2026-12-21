---
title: Gluing spaces
---

To glue two spaces we first put them side by side. The disjoint union $X \sqcup Y$ is the union of a copy of $X$ and a copy of $Y$ that do not meet. It has the final topology of the two inclusions, so a set $W$ is open exactly when $W \cap X$ is open in $X$ and $W \cap Y$ is open in $Y$. Both copies are open in $X \sqcup Y$, and a map out of $X \sqcup Y$ is continuous exactly when its restrictions to $X$ and to $Y$ are. Then we glue with a quotient.

::: definition def:spq-wedge (Wedge sum)
Let $X$ and $Y$ be spaces with chosen points $x_0 \in X$ and $y_0 \in Y$. The **wedge sum** $X \vee Y$ is the quotient of $X \sqcup Y$ that glues $x_0$ to $y_0$ and nothing else.
:::

::: lean def:spq-wedge
:::

The wedge $S^1 \vee S^1$ is the figure eight of @fig:spq-wedge (a). In the plane, the circles of radius $1$ about $(-1, 0)$ and $(1, 0)$ meet only at the origin, and their union is a copy of $S^1 \vee S^1$. The map from $S^1 \sqcup S^1$ onto it is continuous and closed, since the disjoint union of two compact sets is compact. A wedge of $n$ circles is a bouquet of $n$ loops at one point. The general gluing attaches one space to another along a map.

::: definition def:spq-adjunction (Adjunction space)
Let $X$ and $Y$ be spaces, let $A \subseteq X$ be closed, and let $f \colon A \to Y$ be continuous. The **adjunction space** $X \cup_f Y$ is the quotient of $X \sqcup Y$ by the smallest equivalence relation in which $a \sim f(a)$ for each $a \in A$.
:::

::: lean def:spq-adjunction
:::

The classes are the sets $\{ y \} \cup f^{-1}(y)$ for $y \in Y$, and the single points of $X \setminus A$. Two cases are already known. If $A = \{ x_0 \}$ and $f(x_0) = y_0$, the adjunction space is the wedge $X \vee Y$. If $Y$ is a single point, it is the collapsed space $X/A$. Since $A$ is closed, the map from $Y$ into $X \cup_f Y$ is an embedding, which we do not prove here. So $Y$ sits inside the new space, and $X \setminus A$ is glued to it along its edge. For example, attaching the disc $D^2$ to the circle along the map $z \mapsto z^2$ of its boundary, in complex notation, gives the projective plane of @sec:spq-quotients.

Two more gluings give new spaces from one space $X$. The cone on $X$ is
$$ C X = (X \times [0, 1]) / (X \times \{ 1 \}) , $$
which joins each point of $X$ to one new point, the apex. The suspension $S X$ is $X \times [-1, 1]$ with $X \times \{ 1 \}$ collapsed to one point and $X \times \{ -1 \}$ collapsed to another. The cone on the circle is a disc, and the suspension of the circle is a sphere (@exr:spq-cone-suspension).

::: figure fig:spq-wedge {fig=g1-spq-wedge width=0.95}
(a) The wedge $S^1 \vee S^1$: two circles glued at the point $x_0$. (b) The cone on a circle: each circle $S^1 \times \{ t \}$ shrinks as $t$ grows, and the top circle is collapsed to the apex.
:::

Gluing can make points that we cannot separate. Take two copies of the line, $X = \mathbb{R} \times \{ 1, 2 \}$, and glue $(x, 1)$ to $(x, 2)$ for each $x \ne 0$. The quotient $L$ is the line with two origins of @fig:spq-two-origins. Write $q$ for the quotient map, and $0_1$ and $0_2$ for the classes of $(0, 1)$ and $(0, 2)$.

::: proposition prop:spq-two-origins (The line with two origins)
In the line with two origins $L$, each point has an open neighbourhood homeomorphic to $\mathbb{R}$. Each neighbourhood of $0_1$ meets each neighbourhood of $0_2$, and the sequence $q(1/n, 1)$ converges to both $0_1$ and $0_2$.
:::

::: proof
For a set $U \subseteq X$, the union of the classes that meet $U$ is $U \cup s(U')$, where $s$ exchanges $(x, 1)$ and $(x, 2)$ and $U'$ is $U$ without its points with $x = 0$. If $U$ is open, $U'$ and $s(U')$ are open, so $q(U)$ is open, and $q$ is an open map. The map $q$ is injective on the open set $\mathbb{R} \times \{ 1 \}$, so it maps that set homeomorphically onto the open set $q(\mathbb{R} \times \{ 1 \})$, which holds each point except $0_2$. The same holds for the second copy and $0_2$.

A neighbourhood of $0_1$ holds a set $q((-\varepsilon, \varepsilon) \times \{ 1 \})$, and a neighbourhood of $0_2$ holds a set $q((-\delta, \delta) \times \{ 2 \})$. Both hold $q(x, 1) = q(x, 2)$ for small $x \ne 0$. For the same reason $q(1/n, 1)$ lies in each such set from some $n$ on.
:::

::: figure fig:spq-two-origins {fig=g1-spq-two-origins width=0.95}
(a) Two lines, glued at each point except $0$; the dotted links join the glued points. (b) The quotient is a line with a doubled origin. The points $1/n$ come close to both $0_1$ and $0_2$.
:::

So $L$ looks like the line near each point, but its two origins have no disjoint neighbourhoods, and a sequence in it has two limits. This cannot happen in a metric space. Chapter 5 names the spaces in which two points always have disjoint neighbourhoods, and the line with two origins shows that a quotient of such a space need not be one.

::: check chk:spq-gluing
1. Is the wedge $[0, 1] \vee [0, 1]$, with base points $0$ and $0$, homeomorphic to $[-1, 1]$? With base points $1$ and $0$?
2. Describe the cone on a set of two points with the discrete topology.
3. Show that $\{ 0_1 \}$ is closed in the line with two origins.
:::
