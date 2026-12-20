---
title: Nowhere dense and meagre sets
---

There are several ways to say that a set of real numbers is small. A finite set is small, and a countable set is small in the sense of N1, since the reals are uncountable (@thm:reals-uncountable). This chapter uses a third sense, which depends only on the open sets. A set is small in this sense when it is thin near each point: each ball contains a smaller ball that misses the set. A countable union of such thin sets is still small, and the theorem of Baire in the next section says that it cannot fill a complete space.

## Nowhere dense sets

We use the interior and the closure of Chapter 2 (@def:mtop-interior, @def:mtop-closure). A dense set has the whole space as its closure (@def:mtop-dense). The opposite extreme is a set whose closure contains no ball at all.

::: definition def:baire-nowhere-dense (Nowhere dense set)
Let $X$ be a metric space. A set $A \subseteq X$ is a **nowhere dense set** of $X$, or is **nowhere dense** in $X$, when its closure has an empty interior: $\operatorname{int} \overline{A} = \varnothing$.
:::

::: lean def:baire-nowhere-dense
:::

The name says that $A$ is dense in no ball. If $A$ were dense in a ball $B(x, r)$, each point of the ball would lie in $\overline{A}$, and the ball would lie in the interior of $\overline{A}$. The next result gives the form of the definition that the proofs of this chapter use.

::: proposition prop:baire-nowhere-dense-balls (Nowhere dense sets by balls)
Let $A$ and $A'$ be subsets of a metric space $X$.

1. The set $A$ is nowhere dense exactly when each nonempty open set $U$ of $X$ contains a nonempty open set $V$ with $V \cap A = \varnothing$.
2. The set $A$ is nowhere dense exactly when the open set $X \setminus \overline{A}$ is dense in $X$.
3. If $A$ and $A'$ are nowhere dense, then $A \cup A'$ and each subset of $A$ are nowhere dense.
:::

::: proof
1. Let $\operatorname{int} \overline{A} = \varnothing$, and let $U$ be open and nonempty. Then $U \not\subseteq \overline{A}$, since otherwise $U \subseteq \operatorname{int} \overline{A}$. So $V = U \setminus \overline{A}$ is nonempty. It is open, as the intersection of $U$ with the open set $X \setminus \overline{A}$, and it misses $A$. Conversely, let $U = \operatorname{int} \overline{A}$ be nonempty, and let $V \subseteq U$ be open and nonempty. A point $x \in V$ lies in $\overline{A}$, and the open set $V$ contains a ball about $x$, so $V$ meets $A$. So no such $V$ misses $A$.
2. A set $D$ is dense exactly when each nonempty open set meets it. The set $X \setminus \overline{A}$ meets each nonempty open set $U$ exactly when no such $U$ lies in $\overline{A}$, that is, when $\operatorname{int} \overline{A} = \varnothing$.
3. Let $U$ be open and nonempty. By part 1 there is a nonempty open $V \subseteq U$ that misses $A$, and then a nonempty open $V' \subseteq V$ that misses $A'$. So $V'$ misses $A \cup A'$. A subset of $A$ is missed by each set that misses $A$.
:::

::: lean prop:baire-nowhere-dense-balls
:::

By induction, a finite union of nowhere dense sets is nowhere dense. A countable union need not be, as the rationals show below.

::: example ex:baire-nowhere-dense (Nowhere dense sets)
1. In $\mathbb{R}$ the set $\mathbb{Z}$ is closed, and it contains no interval. So it is nowhere dense. The same holds for each finite set.
2. A line in $\mathbb{R}^2$ is closed and contains no disc, so it is nowhere dense in $\mathbb{R}^2$. In $\mathbb{R}$ itself the whole line is not nowhere dense, so the notion depends on the space.
3. The set $A = \{ 1/n : n \ge 1 \}$ is not closed in $\mathbb{R}$, and $\overline{A} = A \cup \{0\}$. This closure contains no interval, so $A$ is nowhere dense.
4. The Cantor set $C$ is nowhere dense in $\mathbb{R}$. It is closed, and it lies in the set $C_n$ of @def:cpt-cantor-set, a union of $2^n$ intervals of length $3^{-n}$. So $C$ contains no interval of length more than $3^{-n}$ for any $n$, that is, no interval at all.
5. The set $\mathbb{Q}$ has an empty interior in $\mathbb{R}$, but it is not nowhere dense, since $\overline{\mathbb{Q}} = \mathbb{R}$. An empty interior is not enough: the closure must have an empty interior.
6. A single point $\{x\}$ of a metric space is closed, and its interior is $\{x\}$ or $\varnothing$. So $\{x\}$ is nowhere dense exactly when $x$ is not an isolated point of the space (@def:mtop-isolated-point).
:::

In @fig:baire-cantor-nowhere-dense the ball $B(\tfrac14, 0.06)$ about the point $\tfrac14 = 0.0202\ldots_3$ of the Cantor set contains the gap $(\tfrac{7}{27}, \tfrac{8}{27})$, an open interval that misses $C$. This is part 1 of @prop:baire-nowhere-dense-balls at work. Each ball about each point of $C$ contains such a gap.

::: figure fig:baire-cantor-nowhere-dense {fig=n3-baire-cantor-nowhere-dense width=0.8}
Top: the fifth stage of the Cantor set on $[0, 1]$, and the ball $B(\tfrac14, 0.06)$ about the point $\tfrac14$ of the set (light). Bottom: the window $[0.17, 0.33]$, enlarged. The gap $(\tfrac{7}{27}, \tfrac{8}{27})$ of the third stage (dark) lies inside the ball and misses the Cantor set.
:::

## Meagre sets and residual sets

The rationals are a countable union of points, and each point is nowhere dense in $\mathbb{R}$. Baire called a countable union of nowhere dense sets a set of the first category. The modern name is shorter.

::: definition def:baire-meagre (Meagre set)
Let $X$ be a metric space. A set $M \subseteq X$ is a **meagre set** of $X$, or is **meagre** in $X$, when it is a countable union $M = \bigcup_{n \ge 1} A_n$ of nowhere dense sets $A_n$ of $X$.
:::

::: lean def:baire-meagre
:::

A subset of a meagre set is meagre, by part 3 of @prop:baire-nowhere-dense-balls. A countable union of meagre sets is meagre, since a countable union of countable families is a countable family.

::: example ex:baire-meagre (Meagre sets)
1. Each countable subset of $\mathbb{R}$ is meagre in $\mathbb{R}$, since each point is nowhere dense. In particular $\mathbb{Q}$ is meagre in $\mathbb{R}$, and so is the set of the algebraic numbers.
2. The Cantor set is meagre in $\mathbb{R}$, as a nowhere dense set, though it is uncountable (@thm:cpt-cantor-set). So a meagre set need not be countable.
3. The set $\mathbb{Q}$ is meagre in itself. Each point $q$ is nowhere dense in $\mathbb{Q}$, since each ball of $\mathbb{Q}$ about $q$ contains other rationals.
4. The set $\mathbb{Z}$ is not meagre in itself. Each point of $\mathbb{Z}$ is isolated, so each nonempty subset $A$ of $\mathbb{Z}$ contains an open set $\{n\}$, and $A$ is not nowhere dense. The only nowhere dense subset of $\mathbb{Z}$ is $\varnothing$.
:::

The complement of a small set is a large set.

::: definition def:baire-residual (Residual set)
Let $X$ be a metric space. A set $R \subseteq X$ is a **residual set** of $X$, or is residual in $X$, when its complement $X \setminus R$ is meagre in $X$.
:::

::: lean def:baire-residual
:::

Some books call a residual set comeagre. The irrationals form a residual set of $\mathbb{R}$, since their complement $\mathbb{Q}$ is meagre. A countable intersection of residual sets is residual, and a set that contains a residual set is residual. Residual sets have a description by dense open sets.

::: proposition prop:baire-residual-dense-open (Residual sets by dense open sets)
A set $R$ of a metric space $X$ is residual exactly when it contains the intersection $\bigcap_{n} U_n$ of countably many dense open sets $U_n$ of $X$.
:::

::: proof
Let $X \setminus R = \bigcup_n A_n$ with each $A_n$ nowhere dense. The sets $U_n = X \setminus \overline{A_n}$ are open and dense by part 2 of @prop:baire-nowhere-dense-balls, and
$$ \bigcap_n U_n = X \setminus \bigcup_n \overline{A_n} \subseteq X \setminus \bigcup_n A_n = R . $$
Conversely, let $\bigcap_n U_n \subseteq R$ with each $U_n$ open and dense. The set $F_n = X \setminus U_n$ is closed. A nonempty open set inside $F_n$ would miss the dense set $U_n$, so $F_n$ has an empty interior, and it is nowhere dense, as its own closure. Then $X \setminus R \subseteq \bigcup_n F_n$, a meagre set, so $X \setminus R$ is meagre.
:::

::: lean prop:baire-residual-dense-open
:::

## G-delta and F-sigma sets

The intersections in @prop:baire-residual-dense-open have a name. A union of open sets is open, and a finite intersection of open sets is open, but a countable intersection need not be: the intervals $(-\tfrac1n, \tfrac1n)$ have the intersection $\{0\}$.

::: definition def:baire-g-delta (G-delta set)
A set of a metric space $X$ is a **G-delta set**, written $G_\delta$, when it is the intersection of countably many open sets of $X$.
:::

::: lean def:baire-g-delta
:::

::: definition def:baire-f-sigma (F-sigma set)
A set of a metric space $X$ is an **F-sigma set**, written $F_\sigma$, when it is the union of countably many closed sets of $X$.
:::

::: lean def:baire-f-sigma
:::

The letters come from Hausdorff. The letter $G$ stands for the German Gebiet, an open region, and $\delta$ for Durchschnitt, an intersection. The letter $F$ stands for the French fermé, closed, and $\sigma$ for Summe, a union. By the rules of de Morgan, a set is $G_\delta$ exactly when its complement is $F_\sigma$.

::: example ex:baire-g-delta (G-delta and F-sigma sets)
1. Each open set is $G_\delta$, and each closed set is $F_\sigma$.
2. Each closed set $A$ of a metric space is $G_\delta$, since $A = \bigcap_n \{ x : d(x, A) < 1/n \}$ by part 2 of @cor:mcont-closed-sets. So each open set is $F_\sigma$.
3. The interval $[0, 1)$ is both: $[0, 1) = \bigcap_n (-\tfrac1n, 1) = \bigcup_n [0, 1 - \tfrac1n]$.
4. The set $\mathbb{Q}$ is $F_\sigma$ in $\mathbb{R}$, as the union of the closed sets $\{q\}$. So the irrationals form a $G_\delta$ set, the intersection of the open sets $\mathbb{R} \setminus \{q\}$ over $q \in \mathbb{Q}$.
:::

A dense $G_\delta$ set $G = \bigcap_n U_n$ is residual in each metric space. Each $U_n$ contains $G$, so it is dense, and @prop:baire-residual-dense-open applies. The proof in @sec:baire-first-uses that $\mathbb{Q}$ is not a $G_\delta$ set of $\mathbb{R}$ needs the theorem of the next section.

::: check chk:baire-meagre
1. Is the set $\{ m + 1/n : m \in \mathbb{Z}, \ n \ge 1 \}$ nowhere dense in $\mathbb{R}$?
2. Is the $x$-axis nowhere dense in $\mathbb{R}^2$? Is it meagre in $\mathbb{R}^2$?
3. Write the open interval $(0, 1)$ as an $F_\sigma$ set, and the closed interval $[0, 1]$ as a $G_\delta$ set.
:::
