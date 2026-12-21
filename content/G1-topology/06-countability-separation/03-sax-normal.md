---
title: Normal spaces
---

Normal spaces carry the theorems of Chapter 7. The Urysohn lemma builds a continuous function that is $0$ on one closed set and $1$ on another, and the Tietze theorem extends continuous functions from closed sets. So we want many examples of normal spaces. This section gives four large classes.

::: theorem thm:sax-compact-normal (Compact Hausdorff spaces)
A compact Hausdorff space is normal.
:::

::: proof
A Hausdorff space is a $T_1$ space. Let $F$ and $G$ be disjoint closed sets. Both are compact by @thm:tcpt-closed-subset. For each $y \in G$, @thm:tcpt-compact-closed gives disjoint open sets $U_y \supseteq F$ and $V_y \ni y$. Finitely many sets $V_{y_1}, \dots, V_{y_k}$ cover $G$. Put $U = U_{y_1} \cap \dots \cap U_{y_k}$ and $V = V_{y_1} \cup \dots \cup V_{y_k}$. Then $U \supseteq F$ and $V \supseteq G$ are open, and they do not meet, since $V_{y_i}$ misses $U_{y_i}$.
:::

::: lean thm:sax-compact-normal
:::

The proof uses compactness twice: once inside @thm:tcpt-compact-closed for the points of $F$, and once here for the points of $G$. A Lindelöf space gives countable covers in place of finite ones. Countable unions of open sets are open, and countable intersections need not be, so the proof needs a new step.

::: theorem thm:sax-lindelof-normal (Regular Lindelöf spaces)
A regular Lindelöf space is normal.
:::

::: proof
Let $F$ and $G$ be disjoint closed sets of $X$. For each $x \in F$, @prop:sax-regular-nbhd gives an open $U \ni x$ with $\overline{U}$ disjoint from $G$. These sets and $X \setminus F$ form an open cover of $X$, so countably many of them, $U_1, U_2, \dots$, cover $F$. In the same way, open sets $V_1, V_2, \dots$ cover $G$, and each $\overline{V_n}$ misses $F$. Put
$$U_n' = U_n \setminus (\overline{V_1} \cup \dots \cup \overline{V_n}), \qquad V_n' = V_n \setminus (\overline{U_1} \cup \dots \cup \overline{U_n}).$$
These sets are open. The union $U'$ of the sets $U_n'$ contains $F$, since no $\overline{V_k}$ meets $F$, and in the same way the union $V'$ of the sets $V_m'$ contains $G$. Suppose that a point $z$ lies in $U_n'$ and in $V_m'$, say with $n \le m$. Then $z \in U_n \subseteq \overline{U_n}$, and $\overline{U_n}$ is removed from $V_m'$, which is not possible. The case $m \le n$ is the same. So $U'$ and $V'$ are disjoint.
:::

::: lean thm:sax-lindelof-normal
:::

By @prop:sax-sorgenfrey and @thm:sax-second-countable, the Sorgenfrey line and each second countable regular space are Lindelöf spaces. The Sorgenfrey line is regular: a basic set $[a, b)$ is closed, since its complement is the union of the open sets $(-\infty, a)$ and $[b, \infty)$, so @prop:sax-regular-nbhd holds with $V = \overline{V} = [x, b)$. So the Sorgenfrey line is normal.

::: theorem thm:sax-metric-normal (Metric spaces)
A metric space is normal.
:::

::: proof
A metric space is a Hausdorff space, so it is a $T_1$ space. By part 3 of @cor:mcont-closed-sets, disjoint closed sets lie in disjoint open sets.
:::

::: lean thm:sax-metric-normal
:::

The proof in N3 uses the open sets $\{ x : d(x, F) < d(x, G) \}$ and $\{ x : d(x, G) < d(x, F) \}$. The last class has no metric. A well-ordered set has the order topology of @def:tsp-order-topology, as $[0, \omega_1)$ does.

::: proposition prop:sax-well-ordered-normal (Well-ordered sets)
A well-ordered set with its order topology is normal.
:::

::: proof
For $a < b$ we write $(a, b]$ for the set of the points $z$ with $a < z \le b$. It is open: it equals $(a, b^+)$, where $b^+$ is the least point above $b$, or the open ray of the points above $a$ when $b$ is the largest point. An order topology is a Hausdorff space, so $X$ is a $T_1$ space.

Let $F$ and $G$ be disjoint closed sets. Let $a \in F$. If $a$ is the least point of $X$, put $U_a = \{ a \}$, which is open. If not, the open set $X \setminus G$ holds $a$, so it contains an interval $(y_a, a]$ with $y_a < a$, and we put $U_a = (y_a, a]$. In the same way, for $b \in G$ put $V_b = \{ b \}$ or $V_b = (z_b, b]$, a set that misses $F$. Let $U$ be the union of the sets $U_a$ and $V$ the union of the sets $V_b$.

Suppose that a point $c$ lies in $U_a$ and in $V_b$. Then $a \ne b$; say $a < b$. Then $c \le a < b$, so $b$ is not the least point, and $z_b < c$. So $a \in (z_b, b]$, but this set misses $F$. The case $b < a$ is the same with $F$ and $G$ exchanged. So $U$ and $V$ are disjoint open sets that contain $F$ and $G$.
:::

::: lean prop:sax-well-ordered-normal
:::

So $[0, \omega_1)$ and $[0, \omega_1]$ are normal. For $[0, \omega_1]$ this also follows from @thm:sax-compact-normal, since it is compact. The space $[0, \omega_1)$ is not compact and not Lindelöf: the sets $[0, \alpha)$ with $\alpha < \omega_1$ cover it, and a countable family of them has a countable supremum $\gamma$, so it misses $\gamma$. It has no metric, since by @prop:tcpt-omega-one it is sequentially compact and not compact.

::: check chk:sax-normal
1. Show that a closed subset of a Lindelöf space is a Lindelöf space.
2. Give two disjoint closed sets of $\mathbb{R}$ whose distance is $0$, and two disjoint open sets that contain them.
3. In the proof of @thm:sax-lindelof-normal, why do we remove $\overline{V_1} \cup \dots \cup \overline{V_n}$ from $U_n$, and not the union of all the sets $\overline{V_k}$?
:::
