---
title: Solutions
---

## Check yourself

::: answer chk:indd-opening
1. For $a < b$ the boundary of $(a, b)$ in $\mathbb{R}$ is $\{ a, b \}$. Let $a$ and $b$ be irrational and $U = (a, b) \cap \mathbb{Q}$. Its closure in $\mathbb{Q}$ lies in $[a, b] \cap \mathbb{Q}$, which equals $U$, since $a, b \notin \mathbb{Q}$. So $U$ is closed in $\mathbb{Q}$, and its boundary in $\mathbb{Q}$ is $\varnothing$.
2. The set $(-\infty, \sqrt{2}) \cap \mathbb{Q}$ is open in $\mathbb{Q}$. Its complement in $\mathbb{Q}$ is $(\sqrt{2}, \infty) \cap \mathbb{Q}$, which is also open. So it is open and closed, not empty, and not $\mathbb{Q}$.
3. A point of a vertical side has the first coordinate $s$ or $s'$, and a point of a horizontal side has the second coordinate $t$ or $t'$. These numbers are irrational, so the point is not in $\mathbb{Q}^2$.
:::

::: answer chk:indd-definitions
1. The space $\mathbb{Q}$ is metric, so it is regular, and it is not empty. Let $q \in \mathbb{Q}$ and let $V \ni q$ be open. Choose $\varepsilon > 0$ with $(q - \varepsilon, q + \varepsilon) \cap \mathbb{Q} \subseteq V$, and irrational $a, b$ with $q - \varepsilon < a < q < b < q + \varepsilon$. By Question 1 of the first check, $U = (a, b) \cap \mathbb{Q}$ has $\partial U = \varnothing$, so $\operatorname{ind} \partial U = -1$. So $\operatorname{ind} \mathbb{Q} \le 0$, and $\operatorname{ind} \mathbb{Q} = 0$ since $\mathbb{Q} \ne \varnothing$.
2. By the definition, $\operatorname{ind} X \le 0$ when each $x$ and each open $V \ni x$ have an open $U$ with $x \in U \subseteq V$ and $\operatorname{ind} \partial U \le -1$, that is, $\partial U = \varnothing$. For an open $U$, $\partial U = \overline{U} \setminus U$ is empty exactly when $\overline{U} = U$, that is, when $U$ is clopen. So the condition says that the clopen sets that contain $x$ form a neighbourhood base at $x$.
3. The condition $\operatorname{Ind} \partial U \le n - 1$ applies the definition of $\operatorname{Ind}$ to the space $\partial U$. This definition is made only for normal spaces. The set $\partial U$ is closed in $X$, so it is normal, and the recursion makes sense.
:::

::: answer chk:indd-zero-dimensional
1. The cylinders are $[00]$, $[01]$, $[10]$ and $[11]$. The map $h$ sends $[w]$ onto $C \cap [l, l + \frac19]$, where $l = 2 w_0 / 3 + 2 w_1 / 9$. So the intervals are $[0, \frac19]$, $[\frac29, \frac13]$, $[\frac23, \frac79]$ and $[\frac89, 1]$.
2. The space is compact and metric, and $\operatorname{ind} = 0$ by @exr:indd-countable. But each point $1/n$ is isolated: the set $\{ 1/n \}$ is the intersection of the space with the open interval $(\frac{1}{n+1}, \frac{1}{n-1})$, where we read $\frac10$ as $\infty$. So the hypothesis "no isolated points" fails. The space is also countable, and $C$ is not.
3. The point $p^{k-1}$ has $0$ at place $k$, so $q_k = p^{k-1} + e_k$ has $1$ at place $k$ and $\lVert q_k \rVert \ge 1$. So $q_k \notin U$, since $U$ lies in the open unit ball. So $j = k - 1$ has $q_{j+1} \notin U$, and the least such $j$ exists.
:::

::: answer chk:indd-sums
1. Take the singletons $\{ 0 \}$ and $\{ 1/n \}$ for $n \ge 1$. They are countably many, they are closed, and each has $\operatorname{ind} = 0$.
2. Each point $x \in X$ lies in some $F_i$ with $i \ge 1$, and $F_i \subseteq G_i \cup H_i \subseteq U \cup W$.
3. The $x$-axis is homeomorphic to $\mathbb{R}$, so its $\operatorname{ind}$ is $1$, and $\operatorname{ind} \mathbb{Q}^2 = 0$. So the union has $\operatorname{ind} \le 1 + 0 + 1 = 2$. It contains the $x$-axis, so it has $\operatorname{ind} \ge 1$ by @lem:indd-subspace.
:::

::: answer chk:indd-separation
1. Take $L = \varnothing$, with $U = (-\infty, \frac{\sqrt{2}}{2}) \cap \mathbb{Q}$ and $W = (\frac{\sqrt{2}}{2}, \infty) \cap \mathbb{Q}$. These sets are open in $\mathbb{Q}$ and disjoint, and they cover $\mathbb{Q}$, since $\frac{\sqrt{2}}{2}$ is irrational. Also $0 \in U$ and $1 \in W$. The empty set has $\operatorname{ind} = -1$.
2. Each $L_i$ with $i \le k$ misses $Z_i$. So $L_1 \cap \dots \cap L_k$ misses $Z_1 \cup \dots \cup Z_k$. The sets $Z_1, \dots, Z_{n+1}$ cover $X$, so the complement of $Z_1 \cup \dots \cup Z_k$ lies in $Z_{k+1} \cup \dots \cup Z_{n+1}$.
3. Take $L_1 = \{ \frac12 \}$, with $U = (-\infty, \frac12) \ni 0$ and $W = (\frac12, \infty) \ni 2$. Take $L_2 = \{ \frac52 \}$, with $U = (-\infty, \frac52) \ni 1$ and $W = (\frac52, \infty) \ni 3$. Then $L_1 \cap L_2 = \varnothing$, as @prop:indd-partitions with $n = 1$ and $k = 2$ promises.
:::

::: answer chk:indd-coincidence
1. Section 5.1 shows $\operatorname{ind} \mathbb{Q}^2 = 0$ with squares whose corners have irrational coordinates. The space $\mathbb{Q}^2$ is separable metric, so $\dim \mathbb{Q}^2 = 0$ by @thm:indd-coincidence, or already by @prop:indd-zero.
2. The set $\{ f \le 0 \}$ is closed, since $f$ is continuous, and it contains $U_f$. So $\overline{U_f} \subseteq \{ f \le 0 \}$. Since $f = 1$ on $B = X \setminus V$, the set $\{ f \le 0 \}$ misses $B$, so it lies in $V$.
3. It uses $\dim X \le n$ in the step "Changing the metric". There the finite cover of $X$ by balls of radius $2^{-k}$ gets a finite open refinement $\mathcal{V}_k$ of order at most $n$. The cover $(\operatorname{Ex}(V_i))_i$ of $\widetilde{X}$ then has order at most $n$ too.
:::

::: answer chk:indd-examples
1. We have $\varphi(c, t) = (1 - t)(c, 0) + t (\frac12, 1)$, since the second coordinate is $(1 - t) \cdot 0 + t \cdot 1 = t$. This is a convex combination of $(c, 0)$ and $v$ with the weights $1 - t$ and $t$ in $[0, 1]$, so it lies on the segment.
2. The set $U$ is clopen in $C$, so the closure of $U \times J$ in $C \times [0, 1)$ is $U \times \overline{J}$, with the closure of $J$ in $[0, 1)$. So the boundary is $U \times (\overline{J} \setminus J)$. The set $\overline{J} \setminus J$ consists of the ends of $J$ that lie in $[0, 1)$ and not in $J$, and there are at most two of them.
3. Its complement is $(-\infty, 0) \cup [1, \infty)$. This set is the union of the half-open intervals $[-m, 0)$ and $[1, m)$ for $m \ge 2$, so it is open in $\mathbb{R}_{\ell}$.
:::

::: answer chk:indd-differ
1. For a separable metric space, $\operatorname{ind} X = \operatorname{Ind} X$ by @lem:indd-ind-eq-ind. Roy's space is metric and has $\operatorname{ind} = 0$ and $\operatorname{Ind} = 1$, so it cannot be separable.
2. @prop:indd-ind-le-ind gives $\operatorname{ind} X \le \operatorname{Ind} X = 0$. The space is not empty, since $\operatorname{Ind} X \ne -1$, so $\operatorname{ind} X = 0$.
:::

::: answer chk:indd-next
1. The square $I^2$ contains the segment $I \times \{ 0 \}$, which is homeomorphic to $I$. By @ex:indd-point-interval, $\operatorname{ind} I = 1$, so $\operatorname{ind} I^2 \ge 1$ by @lem:indd-subspace.
:::

## Exercises

::: solution exr:indd-countable
Let $x \in X$. The map $y \mapsto d(x, y)$ sends the countable set $X$ onto the set $D_x$ of the distances from $x$, so $D_x$ is countable. Let $V \ni x$ be open, and choose $\varepsilon > 0$ with $B(x, \varepsilon) \subseteq V$. The interval $(0, \varepsilon)$ is uncountable, so it contains some $r \notin D_x$.

The ball $B(x, r)$ is open. Its closure lies in the closed set $\{ y : d(x, y) \le r \}$. No $y \in X$ has $d(x, y) = r$, so this set equals $B(x, r)$. So $B(x, r)$ is closed, and its boundary is empty. Thus each point has arbitrarily small clopen neighbourhoods. A metric space is regular, so $\operatorname{ind} X \le 0$ by Question 2 of the check of Section 5.2.
:::

::: solution exr:indd-rational-plane
Let $a \in \mathbb{Q}^n$ and $V \ni a$ open in $\mathbb{Q}^n$. Choose $\varepsilon > 0$ such that $V$ contains the points of $\mathbb{Q}^n$ in $\prod_i (a_i - \varepsilon, a_i + \varepsilon)$. Choose irrational numbers $s_i, s_i'$ with $a_i - \varepsilon < s_i < a_i < s_i' < a_i + \varepsilon$. Put $U = \mathbb{Q}^n \cap \prod_i (s_i, s_i')$.

The set $U$ is open in $\mathbb{Q}^n$ and $a \in U \subseteq V$. Its closure in $\mathbb{Q}^n$ lies in $\mathbb{Q}^n \cap \prod_i [s_i, s_i']$. A point of $\mathbb{Q}^n$ has no coordinate equal to an $s_i$ or an $s_i'$, so this set equals $U$. So $U$ is clopen in $\mathbb{Q}^n$. Thus the clopen sets form a base, and $\operatorname{ind} \mathbb{Q}^n \le 0$. The space is not empty, so $\operatorname{ind} \mathbb{Q}^n = 0$.

For $\mathbb{P}^n$ the same argument works with rational $s_i, s_i'$, since a point of $\mathbb{P}^n$ has no rational coordinate. The space $\mathbb{P}^n$ is not empty, so $\operatorname{ind} \mathbb{P}^n = 0$.
:::

::: solution exr:indd-open-union
By @lem:indd-subspace, $\operatorname{ind} X_i \le \operatorname{ind} X$ for $i = 1, 2$. For the other inequality let $n = \max(\operatorname{ind} X_1, \operatorname{ind} X_2)$, and let $n$ be finite. If $n = -1$, both sets are empty and so is $X$. Let $n \ge 0$.

Let $x \in X$ and $V \ni x$ open in $X$, and say $x \in X_1$. The set $V \cap X_1$ is open in $X_1$, so there is an open set $U$ of $X_1$ with $x \in U \subseteq V \cap X_1$ and $\operatorname{ind} \partial_{X_1} U \le n - 1$. Since $X_1$ is open in $X$, the set $U$ is open in $X$. The set $X_1 = X \setminus X_2$ is also closed in $X$, so the closure of $U$ in $X$ lies in $X_1$ and equals the closure of $U$ in $X_1$. So $\partial U = \partial_{X_1} U$, and $\operatorname{ind} \partial U \le n - 1$. So $\operatorname{ind} X \le n$.
:::

::: solution exr:indd-ind-closed
A closed set of a normal space is normal, so $\operatorname{Ind} F$ is defined. We prove by induction on $n \ge -1$: if $X$ is normal with $\operatorname{Ind} X \le n$, then each closed $F \subseteq X$ has $\operatorname{Ind} F \le n$. For $n = -1$, $X$ is empty, and so is $F$.

Let $n \ge 0$, and assume the claim for $n - 1$. Let $A'$ be closed in $F$ and $V'$ open in $F$ with $A' \subseteq V'$. Since $F$ is closed in $X$, $A'$ is closed in $X$. Write $V' = V'' \cap F$ with $V''$ open in $X$, and put $V = V'' \cup (X \setminus F)$. It is open in $X$, it contains $A'$, and $V \cap F = V'$. So there is an open $U$ of $X$ with $A' \subseteq U \subseteq V$ and $\operatorname{Ind} \partial U \le n - 1$.

Put $U' = U \cap F$. It is open in $F$, and $A' \subseteq U' \subseteq V \cap F = V'$. As in the proof of @lem:indd-subspace, $\partial_F U' \subseteq \partial U \cap F$. The set $\partial_F U'$ is closed in $F$, so it is closed in $X$ and in $\partial U$. The space $\partial U$ is normal, since it is closed in $X$, and $\operatorname{Ind} \partial U \le n - 1$. The induction hypothesis for $\partial U$ and its closed set $\partial_F U'$ gives $\operatorname{Ind} \partial_F U' \le n - 1$. So $\operatorname{Ind} F \le n$.
:::

::: solution exr:indd-irrationals-nn
1. For $k \in \mathbb{Z}$ put $a_k = 2^k / (2^k + 1)$. These numbers are rational. They increase with $k$, since $t \mapsto t / (t + 1)$ increases on $(0, \infty)$, and $a_k \to 0$ as $k \to -\infty$ and $a_k \to 1$ as $k \to \infty$. Let $f$ be the map with $f(x) = a_k + (x - k)(a_{k+1} - a_k)$ for $x \in [k, k + 1]$. The two formulas agree at the integers, so $f$ is continuous. It increases strictly, and $f([k, k+1]) = [a_k, a_{k+1}]$, so $f$ is a bijection of $\mathbb{R}$ onto $(0, 1)$. On $[a_k, a_{k+1}]$ the inverse is $y \mapsto k + (y - a_k)/(a_{k+1} - a_k)$, which is continuous. All the numbers in these formulas are rational, so $f$ maps rationals to rationals and $f^{-1}$ does too. So $f(\mathbb{Q}) = \mathbb{Q} \cap (0, 1)$.
2. The map $f$ is a bijection, so it maps the complement $\mathbb{P}$ of $\mathbb{Q}$ onto the complement $\mathbb{P} \cap (0, 1)$ of $\mathbb{Q} \cap (0, 1)$ in $(0, 1)$. Its restriction is a homeomorphism of $\mathbb{P}$ onto $\mathbb{P} \cap (0, 1)$. By @thm:cplt-nn-irrationals, $\mathbb{P} \cap (0, 1)$ is homeomorphic to $\mathcal{N}$, so $\mathbb{P}$ is too.
3. The product topology has the base of the sets $\prod_i U_i$ with $U_i \subseteq \mathbb{N}$ and $U_i = \mathbb{N}$ for all but finitely many $i$. Each $U_i$ is open, since $\mathbb{N}$ is discrete. A cylinder $N_s$ with $s$ of length $k$ is such a set, with $U_i = \{ s_i \}$ for $i < k$, so it is open. Its complement is the union of the cylinders $N_t$ with $t \ne s$ of length $k$, so it is closed. Let $x \in \prod_i U_i$, and let $k$ exceed each $i$ with $U_i \ne \mathbb{N}$. Then $x \in N_{x_0 \cdots x_{k-1}} \subseteq \prod_i U_i$. So the cylinders form a base of clopen sets. The space $\mathcal{N}$ is metrizable by @thm:metz-countable-product, so it is regular, and $\operatorname{ind} \mathcal{N} = 0$ since $\mathcal{N} \ne \varnothing$.
:::

::: solution exr:indd-cantor-square-brouwer
The space $C \times C$ is not empty. It is compact as a product of two compact spaces (@thm:cpt-countable-product), and it is metric with the metric $\max(\lvert x - x' \rvert, \lvert y - y' \rvert)$.

Clopen base. The clopen sets of $C$ form a base, since $\operatorname{ind} C = 0$. So the sets $U \times V$ with $U$ and $V$ clopen in $C$ form a base of $C \times C$. Such a set is open. Its complement is $((C \setminus U) \times C) \cup (C \times (C \setminus V))$, which is open. So it is clopen, and $\operatorname{ind} (C \times C) \le 0$.

No isolated points. A nonempty open set of $C \times C$ contains a nonempty set $U \times V$ with $U, V$ open in $C$. The point $c$ of $U$ is not isolated in $C$, so $U$ has a second point $c'$. For $b \in V$, the points $(c, b)$ and $(c', b)$ are distinct and lie in $U \times V$. So no point of $C \times C$ is isolated.

By @prop:indd-cantor-unique, $C \times C$ is homeomorphic to $C$.
:::

::: solution exr:indd-rn-pieces
1. A point $x \in Z_k$ has exactly $k$ rational coordinates. If $x_i = q_i$ is rational for each $i \in S$, and $\lvert S \rvert = k$, then the coordinates $x_j$ with $j \notin S$ are irrational. Conversely, a point with $x_S = q$ and $x_j \in \mathbb{P}$ for $j \notin S$ lies in $Z_k$. So $Z_{S, q} = \{ x \in \mathbb{R}^n : x_S = q, \ x_j \in \mathbb{P} \text{ for } j \notin S \}$. The set $Z_{S, q} = Z_k \cap \{ x : x_i = q_i \text{ for } i \in S \}$ is the intersection of $Z_k$ with a closed set of $\mathbb{R}^n$, so it is closed in $Z_k$. The projection onto the coordinates outside $S$ maps $Z_{S, q}$ onto $\mathbb{P}^{n-k}$. It is continuous, and its inverse inserts the coordinates $q_i$ at the places $i \in S$, which is also continuous. So $Z_{S, q}$ is homeomorphic to $\mathbb{P}^{n-k}$. For $k = n$ this is a single point.
2. Each $x \in Z_k$ lies in $Z_{S, q}$ for $S$ the set of its rational coordinates and $q = x_S$. There are finitely many $S$ and countably many $q \in \mathbb{Q}^S$, so $Z_k$ is a countable union of the closed sets $Z_{S, q}$. Each has $\operatorname{ind} \le 0$, by @exr:indd-rational-plane for $k < n$, and since it is a point for $k = n$. By @thm:indd-sum, $\operatorname{ind} Z_k \le 0$. Then $\mathbb{R}^n = Z_0 \cup Z_1 \cup \dots \cup Z_n$, and @thm:indd-decomposition, part 2, gives $\operatorname{ind} \mathbb{R}^n \le n$.
:::

::: solution exr:indd-two-pieces
The line is the union $\mathbb{R} = \mathbb{Q} \cup \mathbb{P}$. Here $\operatorname{ind} \mathbb{Q} = 0$ and $\operatorname{ind} \mathbb{P} = 0$ by @exr:indd-rational-plane with $n = 1$. Also $\operatorname{ind} \mathbb{R} \le 1$ by @ex:indd-cubes. If $\operatorname{ind} \mathbb{R} \le 0$, then a clopen set $U$ with $0 \in U \subseteq (-1, 1)$ would be nonempty and not $\mathbb{R}$, which is false since $\mathbb{R}$ is connected. So $\operatorname{ind} \mathbb{R} = 1$.

Suppose that $\mathbb{R} = \bigcup_i F_i$ with countably many closed sets $F_i$ with $\operatorname{ind} F_i \le 0$. Then @thm:indd-sum with $n = 0$ gives $\operatorname{ind} \mathbb{R} \le 0$, which is false. So no such union exists.

In the first union the pieces $\mathbb{Q}$ and $\mathbb{P}$ are not closed in $\mathbb{R}$, since each is dense and is not all of $\mathbb{R}$. The argument above also shows that $\mathbb{P}$ is not a countable union of closed sets of $\mathbb{R}$. Indeed, such sets would have $\operatorname{ind} \le 0$ by @lem:indd-subspace, and with the countably many closed points of $\mathbb{Q}$ they would cover $\mathbb{R}$.
:::

::: solution exr:indd-exactly-one
1. Let $x + y = r$ with $r$ rational. If $x$ is rational, then $y = r - x$ is rational, and the point has two rational coordinates. If $x$ is irrational, then $y = r - x$ is irrational, and the point has none. So the line contains no point of $Z_1$. The same argument works for $x - y = r$, with $y = x - r$.
2. The space $Z_1$ is metric, so it is regular. Let $p = (a, b) \in Z_1$ and $\varepsilon > 0$. Choose rational numbers $r_1 < a + b < r_2$ and $r_3 < a - b < r_4$ with $r_2 - r_1 < \varepsilon$ and $r_4 - r_3 < \varepsilon$. Let $Q$ be the open rectangle, turned through $45^\circ$, of the points $(x, y)$ with $r_1 < x + y < r_2$ and $r_3 < x - y < r_4$. For $(x, y) \in Q$,
$$ \lvert x - a \rvert \le \tfrac12 \big( \lvert (x + y) - (a + b) \rvert + \lvert (x - y) - (a - b) \rvert \big) < \varepsilon , $$
and in the same way $\lvert y - b \rvert < \varepsilon$. So $Q$ lies in the open square with centre $p$ and side $2\varepsilon$. Put $U = Q \cap Z_1$. It is open in $Z_1$ and contains $p$. Its closure in $Z_1$ lies in $\overline{Q} \cap Z_1$, and $\overline{Q} \setminus Q$ lies on the four lines $x + y = r_1, r_2$ and $x - y = r_3, r_4$. By part 1 these lines miss $Z_1$, so $\overline{Q} \cap Z_1 = U$ and $U$ is clopen in $Z_1$. So $\operatorname{ind} Z_1 \le 0$.
3. Let $Z_2 = \mathbb{Q}^2$. Then $Z_1 \cup Z_2$ is the set of the points with at least one rational coordinate. Section 5.1 shows $\operatorname{ind} Z_2 \le 0$, and part 2 gives $\operatorname{ind} Z_1 \le 0$. So $\operatorname{ind} (Z_1 \cup Z_2) \le 1$ by @lem:indd-addition with $n = 1$. The set contains the $x$-axis, which is homeomorphic to $\mathbb{R}$, and $\operatorname{ind} \mathbb{R} = 1$. So $\operatorname{ind} (Z_1 \cup Z_2) \ge 1$ by @lem:indd-subspace, and $\operatorname{ind} (Z_1 \cup Z_2) = 1$.
:::

::: solution exr:indd-erdos-clopen
Let $U$ be a nonempty clopen set of $E$, and suppose that it is bounded. Take $x \in U$. Then $U$ lies in a ball $B(x, R_0)$, and we choose a rational $R \ge R_0$. Define $T(z) = (z - x)/R$.

The map $T$ maps $E$ onto $E$: the coordinates of $x$ and the number $1/R$ are rational, so $T(z)$ has rational coordinates when $z$ has, and $T^{-1}(w) = R w + x$ has the same property. Both $T$ and $T^{-1}$ are continuous, since $\lVert T(z) - T(z') \rVert = \lVert z - z' \rVert / R$. So $T$ is a homeomorphism of $E$ onto $E$.

So $T(U)$ is clopen in $E$, and $0 = T(x) \in T(U)$. For $z \in U$, $\lVert T(z) \rVert = \lVert z - x \rVert / R < R_0 / R \le 1$. So $T(U)$ lies in the open unit ball. The last part of the proof of @prop:indd-erdos shows that no clopen set of $E$ has these two properties. This is a contradiction, so $U$ is unbounded.
:::

::: solution exr:indd-cantor-compute
1. `Cover(6)` lists the $2^6 = 64$ words of length $6$. For each word $w$, $h$ maps $[w]$ onto $C \cap [l, l + 3^{-6}]$, with $l = \sum_{k < 6} 2 w_k 3^{-(k+1)}$. So there are $64$ intervals of length $3^{-6}$, and their total length is $64/729 = (2/3)^6$. Each $a$ lies in exactly one cylinder of length $6$, so the sets $C \cap$ `Interval(w)` are disjoint and cover $C$. They are clopen in $C$, since the cylinders are clopen and $h$ is a homeomorphism.
2. For $w = 010011$ the left end is $2 (3^{-2} + 3^{-5} + 3^{-6}) = 2 \cdot 85 / 729 = 170/729$, so `Interval(w)` is $[\frac{170}{729}, \frac{171}{729}]$. The even letters $w_0 w_2 w_4$ give $001$ and the odd letters $w_1 w_3 w_5$ give $101$. Their intervals are $[\frac{2}{27}, \frac{3}{27}]$ and $[\frac{20}{27}, \frac{21}{27}]$, since $2 \cdot 3^{-3} = \frac{2}{27}$ and $2 (3^{-1} + 3^{-3}) = \frac{20}{27}$. A sequence $a$ lies in $[w]$ exactly when its even part lies in $[001]$ and its odd part lies in $[101]$. So $\alpha([w]) = [001] \times [101]$. Under $h$ and $h \times h$, the map $\alpha$ sends $C \cap [\frac{170}{729}, \frac{171}{729}]$ onto $(C \cap [\frac{2}{27}, \frac{3}{27}]) \times (C \cap [\frac{20}{27}, \frac{21}{27}])$.
3. As in part 2, $\alpha([w]) = [x] \times [y]$ for each $w$ of length $12$, where $(x, y)$ = `Split(w)`. The test shows that `Split` is injective on the $4096$ words of length $12$. There are $64 \cdot 64 = 4096$ pairs of words of length $6$, so `Split` is a bijection onto these pairs. So $\alpha$ maps the $4096$ cylinders of level $12$ one to one onto the $4096$ products of cylinders of level $6$.
:::

::: solution exr:indd-cantor-products
The space $C^{\mathbb{N}}$. It is not empty, and it is compact by @thm:cpt-countable-product and metrizable by @thm:metz-countable-product. The basic open sets are the products $\prod_i U_i$ with $U_i$ open in $C$, and $U_i = C$ for all but finitely many $i$. Since the clopen sets of $C$ form a base, the products with clopen $U_i$ form a base too. Such a product is the intersection of finitely many sets $p_i^{-1}(U_i)$, where $p_i$ is the projection. Each $p_i^{-1}(U_i)$ is clopen, since $p_i$ is continuous. So $C^{\mathbb{N}}$ has a base of clopen sets, and $\operatorname{ind} C^{\mathbb{N}} \le 0$. A nonempty basic set leaves some coordinate $j$ free, with $U_j = C$. Changing the point at the coordinate $j$ gives a second point in the set. So no point is isolated, and @prop:indd-cantor-unique gives $C^{\mathbb{N}} \cong C$.

The space $\{ 0, 1, 2 \}^{\mathbb{N}}$. Here $\{ 0, 1, 2 \}$ is discrete, so the product is compact and metrizable by the same two results. The cylinders, the sets of the sequences that begin with a given finite word, form a base. A cylinder is open, and its complement is a finite union of cylinders of the same length, so it is clopen. Each cylinder of a word $u$ contains the three cylinders of the words $u0$, $u1$ and $u2$, so it has more than one point, and no point is isolated. By @prop:indd-cantor-unique, $\{ 0, 1, 2 \}^{\mathbb{N}} \cong C$.
:::

::: solution exr:indd-erdos-square
Write $\iota(x, y) = (x_1, y_1, x_2, y_2, \dots)$ for $x, y \in \ell^2$. Then $\lVert \iota(x, y) \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$, so $\iota(x, y) \in \ell^2$. Each $z \in \ell^2$ is $\iota(x, y)$ for exactly one pair, with $x_i = z_{2i-1}$ and $y_i = z_{2i}$. So $\iota$ is a bijection of $\ell^2 \times \ell^2$ onto $\ell^2$. All coordinates of $\iota(x, y)$ are rational exactly when all coordinates of $x$ and of $y$ are. So $\iota$ maps $E \times E$ onto $E$.

On $E \times E$ use the metric $\rho((x, y), (x', y')) = (\lVert x - x' \rVert^2 + \lVert y - y' \rVert^2)^{1/2}$. It lies between the maximum of the two distances and $\sqrt{2}$ times this maximum, so it gives the product topology. Since $\iota$ is linear,
$$ \lVert \iota(x, y) - \iota(x', y') \rVert = \lVert \iota(x - x', y - y') \rVert = \rho((x, y), (x', y')) . $$
So $\iota$ is an isometry of $(E \times E, \rho)$ onto $E$, and it is a homeomorphism.

Homeomorphic spaces have the same $\operatorname{ind}$, so $\operatorname{ind} (E \times E) = \operatorname{ind} E = 1$ by @prop:indd-erdos. Each factor has $\operatorname{ind} = 1$, and the product also has $\operatorname{ind} = 1 < 1 + 1$.
:::

::: solution exr:indd-fan-vertex
Write $S_c$ for the segment from $(c, 0)$ to $v$, for $c \in C$.

1. Each $S_c$ is connected, as a continuous image of $[0, 1]$, and each contains $v$. A union of connected sets with a common point is connected. So $F$ is connected.

2. The space $F$ is metric, so it is regular. First let $p \in F$ with $p \ne v$, and $V \ni p$ open in $F$. Put $r = \lvert p - v \rvert / 2$. The set $F \setminus \{ v \}$ is open in $F$, and $\operatorname{ind} (F \setminus \{ v \}) \le 1$ by @ex:indd-fan. So there is a set $U$, open in $F \setminus \{ v \}$ and so in $F$, with $p \in U \subseteq V \cap B(p, r)$ and $\operatorname{ind} \partial_{F \setminus \{ v \}} U \le 0$. The closure of $U$ in $F$ lies in the closed ball of radius $r$ around $p$, which misses $v$. So it equals the closure of $U$ in $F \setminus \{ v \}$, and $\partial U = \partial_{F \setminus \{ v \}} U$ has $\operatorname{ind} \le 0$.

   Now let $p = v$, and $V \ni v$ open in $F$. For $0 < s < 1$ put $U_s = \{ (x, y) \in F : y > 1 - s \}$. It is open in $F$ and contains $v$. A point of $U_s$ is $\varphi(c, t)$ or $v$, with $t > 1 - s$, and $\lvert \varphi(c, t) - v \rvert = (1 - t) \lvert (c - \frac12, -1) \rvert < 2 s$. So $U_s \subseteq V$ for small $s$. The closure of $U_s$ lies in $\{ y \ge 1 - s \}$, so $\partial U_s \subseteq F \cap \{ y = 1 - s \}$. This set is $\varphi(C \times \{ 1 - s \})$, the image of $C$ under the injective affine map $c \mapsto (s c + (1 - s)/2, 1 - s)$, so it is homeomorphic to $C$. So $\operatorname{ind} \partial U_s \le 0$ by @lem:indd-subspace.

   So $\operatorname{ind} F \le 1$. If $\operatorname{ind} F \le 0$, then $v$ would have a clopen neighbourhood inside $B(v, \frac12)$. It would not be empty and not $F$, since $(0, 0) \in F$ is at distance more than $1$ from $v$. This is false, since $F$ is connected. So $\operatorname{ind} F = 1$.

3. Let $U$ be open with $v \in U$ and $\operatorname{diam} U < \frac12$. For each $c \in C$, $\lvert (c, 0) - v \rvert \ge 1$, so $(c, 0) \notin U$. Suppose that $S_c$ misses $\partial U$. Then $S_c \cap \overline{U} = S_c \cap U$, so this set is open and closed in $S_c$. It contains $v$ and not $(c, 0)$, which is false, since $S_c$ is connected. So each $S_c$ meets $\partial U$. The point $v$ lies in the open set $U$, so $v \notin \partial U$. Two distinct segments meet only at $v$, so the segments $S_c$ meet $\partial U$ in disjoint nonempty sets. There are uncountably many $c \in C$, so $\partial U$ is uncountable.
:::

::: solution exr:indd-compact-zero
If $\operatorname{ind} X \le 0$, then $X$ is totally disconnected. Let $K \subseteq X$ be connected with two points $x \ne y$. There is a clopen $U$ with $x \in U \subseteq X \setminus \{ y \}$. Then $U \cap K$ is clopen in $K$, it contains $x$, and it misses $y$. This is false, since $K$ is connected. So each component of $X$ is a single point.

Conversely, let $X$ be totally disconnected. Fix $p \in X$, and let $Q$ be the intersection of all the clopen sets that contain $p$. It is closed and contains $p$.

$Q$ is connected. Let $Q = Q_1 \cup Q_2$ with $Q_1, Q_2$ disjoint and closed in $Q$, and $p \in Q_1$. Since $Q$ is closed, $Q_1$ and $Q_2$ are closed in $X$. The space $X$ is metric, so it is normal, and there are disjoint open sets $G_1 \supseteq Q_1$ and $G_2 \supseteq Q_2$. The set $X \setminus (G_1 \cup G_2)$ is closed, so it is compact. It misses $Q$, so the open sets $X \setminus K$, for the clopen sets $K \ni p$, cover it. Take finitely many of them, $X \setminus K_1, \dots, X \setminus K_m$, that cover it. Then $K = K_1 \cap \dots \cap K_m$ is clopen, $p \in K$, and $K \subseteq G_1 \cup G_2$.

The set $K \cap G_1$ is open. It equals $K \setminus G_2$, since $K \subseteq G_1 \cup G_2$ and $G_1 \cap G_2 = \varnothing$, so it is also closed. It is clopen and contains $p$, so $Q \subseteq K \cap G_1$. Then $Q_2 \subseteq G_1 \cap G_2 = \varnothing$. So $Q$ is connected. It lies in the component of $p$, which is $\{ p \}$. So $Q = \{ p \}$.

A clopen set around $p$. Let $V \ni p$ be open, and put $B = X \setminus V$. For each $q \in B$ we have $q \notin Q$, so some clopen $K_q$ contains $p$ and not $q$. Then $X \setminus K_q$ is clopen, contains $q$ and misses $p$. The closed set $B$ is compact, so finitely many sets $X \setminus K_{q_1}, \dots, X \setminus K_{q_r}$ cover it. Their union $W$ is clopen, contains $B$ and misses $p$. So $U = X \setminus W$ is clopen and $p \in U \subseteq V$. A metric space is regular, so $\operatorname{ind} X \le 0$ by Question 2 of the check of Section 5.2.
:::

::: solution exr:indd-lean-discrete
Mathlib states that a space is a `ZeroDimensionalSpace` exactly when its clopen sets form a topological basis, as `zeroDimensionalSpace_iff_isTopologicalBasis_isClopen`. In a discrete space the singletons form a basis, `isTopologicalBasis_singletons`, and each set is clopen, `isClopen_discrete`. A family of clopen sets that contains a basis and consists of open sets is a basis, by `IsTopologicalBasis.of_isOpen_of_subset`.

```lean
import Mathlib

example (X : Type*) [TopologicalSpace X] [DiscreteTopology X] :
    ZeroDimensionalSpace X := by
  rw [zeroDimensionalSpace_iff_isTopologicalBasis_isClopen]
  exact (isTopologicalBasis_singletons X).of_isOpen_of_subset
    (fun s hs => hs.isOpen) (by rintro _ ⟨x, rfl⟩; exact isClopen_discrete _)
```
:::
