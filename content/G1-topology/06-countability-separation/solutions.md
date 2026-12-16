---
title: Solutions
---

## Check yourself

::: answer chk:sax-countability
1. Let $A \subseteq X$ and $x \in A$, and let $B_1, B_2, \dots$ be a neighbourhood basis at $x$ in $X$. The sets $B_n \cap A$ are neighbourhoods of $x$ in $A$. A neighbourhood of $x$ in $A$ contains a set $W \cap A$ with $W$ a neighbourhood of $x$ in $X$, so it contains some $B_n \cap A$.
2. The line $\mathbb{R}$ is second countable, so it is a Lindelöf space. The Sorgenfrey line is a Lindelöf space by @prop:sax-sorgenfrey. An uncountable discrete space is not.
3. Each neighbourhood of $0$ contains an interval $[0, \varepsilon)$, which holds $1/n$ for all large $n$. So $1/n \to 0$. The neighbourhood $[0, 1)$ holds no term $-1/n$, so $-1/n$ does not converge to $0$.
:::

::: answer chk:sax-t-axioms
1. Both are $T_0$ and $T_1$ spaces, since their finite sets are closed. Neither is a Hausdorff space, since two nonempty open sets meet in both. So neither is regular or normal.
2. The closed sets are $\varnothing$, $\{ a \}$, $\{ b, c \}$ and $X$, the same sets as the open sets. If $x \notin C$ with $C$ closed, then $C$ and $X \setminus C$ are disjoint open sets. So yes. The space is not regular, since $\{ b \}$ is not closed and the space is not a $T_1$ space.
3. Let $y \ne x$, and take disjoint open sets $U \ni x$ and $V \ni y$. The closed set $X \setminus V$ contains $U$, so it is a closed neighbourhood of $x$, and it misses $y$.
:::

::: answer chk:sax-normal
1. Let $F$ be closed in a Lindelöf space $X$, and let open sets of $X$ cover $F$. Add $X \setminus F$, take a countable subcover of $X$, and remove $X \setminus F$ from it.
2. Take $F = \{ n : n \ge 2 \}$ and $G = \{ n + 1/n : n \ge 2 \}$. Both are closed, and their distance is $0$. The unions of the intervals of radius $1/(3n)$ about the points $n$ and $n + 1/n$ are disjoint open sets that contain them.
3. A finite union of closed sets is closed, so $U_n'$ is open. The union of all the sets $\overline{V_k}$ need not be closed.
:::

::: answer chk:sax-products
1. The axis $L$ is closed and discrete, so each subset of $L$ is closed, and $\mathbb{Z} \times \{ 0 \}$ is closed and discrete. It is countable, so Jones's lemma gives only $2^{\aleph_0} \le 2^{\aleph_0}$ and rules nothing out. In fact the tangent discs of radius $1/4$ at the even points and at the odd points give disjoint open sets.
2. It is first countable by @prop:sax-products. It is not second countable, since its subspace $\mathbb{R}_{\ell} \times \{ 0 \}$ is a copy of the Sorgenfrey line, which is not.
3. The space $L$ is discrete and uncountable, so the cover by its points has no countable subcover.
:::

::: answer chk:sax-table
1. The uncountable discrete space, the Sorgenfrey line, the Sorgenfrey plane, the Moore plane, $[0, \omega_1)$ and the ordered square.
2. The Sorgenfrey plane, with the antidiagonal, and the Moore plane, with the axis. Neither is normal, by @thm:sax-jones.
3. The Hilbert cube, $[0, \omega_1]$ and the ordered square. All three are normal, by @thm:sax-compact-normal.
:::

## Exercises

::: solution exr:sax-finite-five
1. All four properties hold: the space is discrete, so it is regular and normal.
2. It is not a $T_0$ space. Its closed sets are $\varnothing$ and $X$, so both separations hold, with $\varnothing$ as one of the open sets.
3. It is not a $T_0$ space, since $b$ and $c$ lie in the same open sets. Its closed sets are $\varnothing$, $\{ b, c \}$ and $X$. The point $a$ is not in $\{ b, c \}$, and the only open set that contains $\{ b, c \}$ is $X$, so open sets do not separate $a$ from $\{ b, c \}$. Of two disjoint closed sets one is $\varnothing$, so open sets separate them.
4. It is a $T_0$ space, since $U_a = \{ a \}$, $U_b = \{ a, b \}$ and $U_c = X$ differ. It is not a $T_1$ space. Its closed sets are $\varnothing$, $\{ c \}$, $\{ b, c \}$ and $X$. The only open set about $c$ is $X$, so open sets do not separate $a$ from $\{ c \}$. Of two disjoint closed sets one is $\varnothing$, so open sets separate them.
5. It is not a $T_0$ space. Each open set is closed, so both separations hold, as in the second question of the check of @sec:sax-t-axioms.
:::

::: solution exr:sax-cofinite-meet
Let $U$ and $V$ be nonempty and open. The complement of $U \cap V$ is $(X \setminus U) \cup (X \setminus V)$, a finite set, and $X$ is infinite, so $U \cap V$ is not empty. Finite sets are closed, so $X$ is a $T_1$ space by @prop:sax-t1-closed. Two different points have no disjoint open sets about them, so $X$ is not a Hausdorff space.
:::

::: solution exr:sax-sorgenfrey-sequences
Let $x_n \to x$ in $\mathbb{R}_{\ell}$. Each open interval is open in $\mathbb{R}_{\ell}$, so $x_n \to x$ in $\mathbb{R}$. The set $[x, x + 1)$ is open, so $x_n \ge x$ for all large $n$. Conversely, a neighbourhood of $x$ contains an interval $[x, x + \varepsilon)$, and for all large $n$ we have $|x_n - x| < \varepsilon$ and $x_n \ge x$. The sequence $1/n$ converges to $0$. The sequences $-1/n$ and $(-1)^n/n$ do not, since they have infinitely many negative terms.
:::

::: solution exr:sax-t1-closed-proof
Statement 1 gives 2: for each $y \ne x$ take an open $V_y$ that holds $y$ and not $x$. Then $X \setminus \{ x \}$ is the union of the sets $V_y$, so it is open. Statement 2 gives 3, since a finite union of closed sets is closed. Statement 3 gives 1: for $x \ne y$ the set $X \setminus \{ y \}$ is open, and it holds $x$ and not $y$.
:::

::: solution exr:sax-subspace-regular
The set $\{ x \} \cap A$ is closed in $A$ for each $x \in A$, so $A$ is a $T_1$ space. Let $G$ be closed in $A$ and $x \in A \setminus G$. Then $G = F \cap A$ with $F$ closed in $X$, and $x \notin F$. Take disjoint open sets $U \supseteq F$ and $V \ni x$ of $X$. Then $U \cap A$ and $V \cap A$ are disjoint open sets of $A$, with $G \subseteq U \cap A$ and $x \in V \cap A$.
:::

::: solution exr:sax-second-countable-proof
Let $\mathcal{B}$ be a countable basis. The sets of $\mathcal{B}$ that hold $x$ form a countable neighbourhood basis at $x$, by @def:tsp-basis. Choose a point in each nonempty set of $\mathcal{B}$. These points form a countable set $D$, and each nonempty open set contains a nonempty set of $\mathcal{B}$, so it meets $D$. For the Lindelöf property, let $\mathcal{U}$ be an open cover, and choose sets as in the hint. There are countably many chosen sets. If $x \in U \in \mathcal{U}$, then some $B \in \mathcal{B}$ has $x \in B \subseteq U$, and the set chosen for $B$ holds $x$. So the chosen sets cover $X$.
:::

::: solution exr:sax-rr-not-first
Suppose that $B_1, B_2, \dots$ is a neighbourhood basis at the zero function. Each $B_n$ contains a basic set that restricts the values at the points of a finite set $J_n \subseteq \mathbb{R}$ and no others. The union of the sets $J_n$ is countable, so there is a $t \in \mathbb{R}$ outside all of them. The neighbourhood $\{ f : |f(t)| < 1 \}$ contains no $B_n$: the function that is $5$ at $t$ and $0$ elsewhere lies in each $B_n$ and not in this neighbourhood. A metric space is first countable, so $\mathbb{R}^{\mathbb{R}}$ is not metrizable.
:::

::: solution exr:sax-closed-subspace-normal
Let $A$ be closed in a normal space $X$. It is a $T_1$ space. A closed set of $A$ is closed in $X$, since $A$ is closed. So two disjoint closed sets of $A$ lie in disjoint open sets $U$ and $V$ of $X$, and then in the disjoint open sets $U \cap A$ and $V \cap A$ of $A$. In the Moore plane, a basic set at a point with $y > 0$ is an open disc, and a basic set at a point of the axis meets the half plane $y > 0$ in an open disc. So the subspace $y > 0$ has the usual topology of the open half plane. It is a metric space, so it is normal by @thm:sax-metric-normal.
:::

::: solution exr:sax-k-line-row
The space is $T_0$, $T_1$ and Hausdorff, and not regular or normal (@ex:sax-k-line). The open intervals with rational ends, with and without the points of $K$, form a countable basis. So it is second countable, and by @thm:sax-second-countable it is first countable, separable and Lindelöf. It is not compact, since the intervals $(-n, n)$ cover it and no finite number of them do. The row agrees with @thm:sax-lindelof-normal: a Lindelöf space that is not normal cannot be regular.
:::

::: solution exr:sax-classify-compute
1. From the folder `examples`, the command `FINITETOP_CSV=1 go test -run TestClassifyTable -v ./G1/finitetop` prints the counts for $n \le 5$. The row for $n = 4$ is $355$ topologies, $219$ of type $T_0$, $1$ of type $T_1$, $15$ that separate points from closed sets and $255$ that separate closed sets.
2. Suppose that the space separates points from closed sets. Let $y \in U_x$, and suppose that $x \notin U_y$. The closure of $\{ x \}$ is the set of the points $z$ with $x \in U_z$, so $y$ is not in it. Then $U_y$ misses the union of the sets $U_z$ with $z$ in the closure, and this union contains $U_x \ni y$, which is not possible. So $y \in U_x$ gives $x \in U_y$. This relation is reflexive and transitive, and now symmetric, so its classes $U_x$ form a partition. Conversely, if the sets $U_x$ form a partition, then each open set is a union of blocks, its complement is too, and so each closed set $C$ is open. Then $C$ and $X \setminus C$ separate $C$ from each point outside it. The Bell numbers count the partitions of $n$ points: $1, 2, 5, 15, 52$.
:::

::: solution exr:sax-lean
```lean
example {X : Type*} [TopologicalSpace X] [T1Space X] (s : Set X) (hs : s.Finite) :
    IsClosed s :=
  hs.isClosed

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] [NormalSpace Y]
    (f : X → Y) (hf : Topology.IsClosedEmbedding f) : NormalSpace X :=
  hf.normalSpace
```
:::

::: solution exr:sax-well-ordered-1c
Let $\alpha < \omega_1$. If $\alpha = 0$ or $\alpha$ is a successor $\beta + 1$, then $\{ \alpha \}$ is open, and it is a neighbourhood basis by itself. Let $\alpha$ be a limit ordinal. It is countable, so its elements form a sequence $\beta_1, \beta_2, \dots$. Put $\alpha_n$ for the largest of $\beta_1, \dots, \beta_n$. A neighbourhood of $\alpha$ contains an interval $(\beta, \alpha]$ with $\beta < \alpha$, and $\beta = \beta_k \le \alpha_k$ for some $k$. So the open sets $(\alpha_n, \alpha]$ form a countable neighbourhood basis at $\alpha$. At $\omega_1$, suppose that $W_1, W_2, \dots$ is a neighbourhood basis. Each $W_n$ contains an interval $(\gamma_n, \omega_1]$ with $\gamma_n < \omega_1$, and the supremum $\gamma$ of the countable ordinals $\gamma_n$ is countable. The neighbourhood $(\gamma + 1, \omega_1]$ contains no $W_n$, since $\gamma + 1 \in W_n$.
:::

::: solution exr:sax-moore-regular
The topology of $\Gamma$ is finer than the usual topology of the closed half plane: the half disc of radius $r$ about $(x, 0)$ contains the basic set of radius $r/2$ at $(x, 0)$. So $\Gamma$ is a Hausdorff space, and the closure of a set in $\Gamma$ lies in its usual closure. We use @prop:sax-regular-nbhd. At a point $p$ with $y > 0$, let the disc $B(p, s)$ lie in $y > 0$. The closure of $B(p, s/2)$ lies in the closed disc of radius $s/2$, which lies in $B(p, s)$. At $(x, 0)$, let $N_r$ be the basic set of radius $r$. The closure of $N_{r/2}$ lies in the closed disc $E$ of radius $r/2$ about $(x, r/2)$. For $p \in E$ we have $|p - (x, r)| \le |p - (x, r/2)| + r/2 \le r$, with equality only at $p = (x, 0)$. So $E \subseteq N_r$.
:::

::: solution exr:sax-lindelof-compact-product
Let $\mathcal{U}$ be an open cover of $X \times K$. For each $x \in X$ the set $\{ x \} \times K$ is compact, so finitely many sets of $\mathcal{U}$ cover it. Their union is open, and by the tube lemma it contains a set $W_x \times K$ with $W_x$ open and $x \in W_x$. The sets $W_x$ cover $X$, so countably many of them, $W_{x_1}, W_{x_2}, \dots$, cover $X$. For each $k$ take the finitely many sets of $\mathcal{U}$ chosen for $x_k$. These countably many sets cover $X \times K$. The Sorgenfrey line is not compact, so the result says nothing about the Sorgenfrey plane.
:::

::: solution exr:sax-jones
In his paper the lemma serves to show that, under this assumption, a separable normal space with a countable family of open covers that shrink to the points is metrizable. Let $D$ be an uncountable closed discrete subset of a separable normal space. Take $D' \subseteq D$ with $|D'| = \aleph_1$. Each subset of $D$ is closed, since $D$ is closed and discrete, so $D'$ is closed and discrete. @thm:sax-jones gives $2^{\aleph_1} \le 2^{\aleph_0}$, against the assumption. The proof uses that $D$ is closed when it says that $A$ and $D \setminus A$ are closed in $X$.
:::

::: solution exr:sax-sorgenfrey
The sets $A$ and $B$ are closed, since $L$ is closed and discrete. Each real number lies in $\mathbb{Q}$ or in some $K_n$. Suppose that no closure $\overline{K_n}$ contains an open interval. Then the sets $\mathbb{R} \setminus \overline{K_n}$ and $\mathbb{R} \setminus \{ q \}$ with $q \in \mathbb{Q}$ are countably many dense open sets, and by @thm:baire-category their intersection is not empty. A point of it lies in no $K_n$ and not in $\mathbb{Q}$, which is not possible. So some $K_n$ is dense in an open interval $I$. Take a rational $q \in I$. Then $(q, -q) \in U$, so $U$ contains a square $[q, q + \varepsilon) \times [-q, -q + \varepsilon)$ with $\varepsilon \le 1/n$. Take $x \in K_n$ with $q - \varepsilon < x < q$. Then the point $(q, -x)$ lies in this square and in the square $[x, x + 1/n) \times [-x, -x + 1/n) \subseteq V$. So $U$ and $V$ meet, which is not possible.
:::
