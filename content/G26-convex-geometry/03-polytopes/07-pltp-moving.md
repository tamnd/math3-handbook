---
title: Moving the facets
---

## Small moves

The pyramid $P = \{ z \ge 0, \ \pm x + z \le 1, \ \pm y + z \le 1 \}$ in $\mathbb{R}^3$ has the f-vector $(5, 8, 5)$, and its apex $(0, 0, 1)$ lies in four facets. So $P$ is not simple. Change the row $x + z \le 1$ to $x + z \le 3/5$. Now the apex splits into the edge from $(-1/5, -1/5, 4/5)$ to $(-1/5, 1/5, 4/5)$, and the f-vector is $(6, 9, 5)$ (@fig:pltp-moving). If we change the same row to $x + z \le 7/5$, the top becomes the edge from $(0, 0, 1)$ to $(2/5, 0, 1)$, which points in another direction. Our program finds both f-vectors. So for a polytope that is not simple, the shape after a small move depends on the move. This section shows that a simple polytope keeps its fan, and that a small move in a general direction makes any polytope simple.

::: figure fig:pltp-moving {fig=g26-pltp-moving}
(a) The pyramid over the square $[-1, 1]^2$ with the apex $(0, 0, 1)$ in four facets. (b) The polytope after the row $x + z \le 1$ becomes $x + z \le 3/5$: the apex is replaced by a short edge, drawn thick, and each vertex lies in three facets.
:::

In this section $P = \{ x : \langle u_i, x \rangle \le h_i, \ i = 1, \dots, m \}$ is a polytope with interior points, with one row for each facet. For $t \in \mathbb{R}^m$ let $P(t) = \{ x : \langle u_i, x \rangle \le h_i + t_i \}$, and let $I_t(x)$ be the active set of $x$ in $P(t)$. Write $C_P(u) = N(P, F(P, u))$ for the least cone of $\mathcal{N}(P)$ that contains $u$. Since $F(P, u) = \operatorname{conv}\{ v \in \operatorname{vert} P : u \in N(P, v) \}$, the definition @eq:pltp-normal-cone-face gives
$$ C_P(u) = \bigcap \{ N(P, v) : v \in \operatorname{vert} P, \ u \in N(P, v) \} . $$ {#eq:pltp-least-cone}

::: lemma lem:pltp-moving (Small moves refine the fan) {lean="none: Mathlib has no normal fan"}
There is a $\delta > 0$ such that for all $t$ with $|t_i| < \delta$ for all $i$:

1. $P(t)$ is a polytope with interior points;
2. for each vertex $w$ of $P(t)$ there is a vertex $v$ of $P$ with $I_t(w) \subseteq I(v)$, and then $N(P(t), w) \subseteq N(P, v)$;
3. $C_{P(t)}(u) \subseteq C_P(u)$ for all $u \in \mathbb{R}^n$.
:::

::: proof

1. Let $x_0 \in \operatorname{int} P$. All rows hold strictly at $x_0$, so they do so in $P(t)$ for small $t$. Suppose that $P(t)$ is not bounded, with points $x_k$ and $|x_k| \to \infty$. A subsequence of $x_k / |x_k|$ tends to a unit vector $y$, and $\langle u_i, y \rangle \le 0$ for all $i$. Then $x_0 + s y \in P$ for all $s \ge 0$, which is false.
2. For a set $J$ of $n$ rows with independent $u_j$, let $x_J(t)$ solve $\langle u_j, x \rangle = h_j + t_j$, $j \in J$. It depends continuously on $t$ by @cor:cramer. There are finitely many $J$. So for small $t$, a row that fails strictly at $x_J(0)$ fails at $x_J(t)$, and a row that holds strictly at $x_J(0)$ holds strictly at $x_J(t)$. Now let $w$ be a vertex of $P(t)$. By the rank test, $I_t(w)$ contains such a set $J$, and $w = x_J(t)$. So $v = x_J(0)$ lies in $P$, $J \subseteq I(v)$, so $v$ is a vertex, and $I_t(w) \subseteq I(v)$. The cones follow by @lem:pltp-normal-cone.
3. Let $v$ be a vertex of $P$ and $u \in \operatorname{int} N(P, v)$. If $v' \in F(P, u)$ and $v' \ne v$, then $u + s(v' - v) \in N(P, v)$ for a small $s > 0$, so $\langle v - v', u \rangle \ge s |v' - v|^2 > 0$, which is false. So $F(P, u) = \{v\}$. The cones $N(P(t), w)$ cover $\mathbb{R}^n$ by @prop:pltp-fan, so $u \in N(P(t), w)$ for some $w$, and by part 2 $u \in N(P, v')$ with $v' \in F(P, u)$. So $v' = v$. Thus the union of the closed cones $N(P(t), w)$ that lie in $N(P, v)$ contains $\operatorname{int} N(P, v)$, and so it is $N(P, v)$. Now let $u \in N(P, v)$. Then $u \in N(P(t), w) \subseteq N(P, v)$ for some $w$, and $C_{P(t)}(u) \subseteq N(P(t), w)$ by @eq:pltp-least-cone. This holds for each $v$ with $u \in N(P, v)$, so @eq:pltp-least-cone for $P$ gives the claim.
:::

In part 3 we used that $N(P, v)$ is the closure of its interior. It has dimension $n$ by @prop:pltp-fan, part 3, so it has interior points (@prop:cvxh-relative-interior). If $u_0$ is interior with $B(u_0, r) \subseteq N(P, v)$ and $u \in N(P, v)$, then $(1 - s)u + s B(u_0, r) \subseteq N(P, v)$ for $0 < s \le 1$, so $u$ is a limit of interior points.

::: proposition prop:pltp-simple-stable (Simple polytopes keep their fan) {lean="none: Mathlib has no normal fan"}
Let $P$ be simple. There is a $\delta > 0$ such that for $|t_i| < \delta$ the polytope $P(t)$ is simple, $\mathcal{N}(P(t)) = \mathcal{N}(P)$, and each row $i$ gives a facet of $P(t)$ with the outer normal $u_i$.
:::

::: proof
Take $\delta$ as in @lem:pltp-moving, so $P(t)$ stays bounded. At a vertex $v$ of $P$ exactly $n$ rows are active, so for small $t$ the point $x_{I(v)}(t)$ satisfies all rows and is a vertex of $P(t)$. By the lemma each vertex $w$ of $P(t)$ has $I_t(w) \subseteq I(v)$ for a vertex $v$, and $I_t(w)$ has at least $n$ rows, so $I_t(w) = I(v)$ and $N(P(t), w) = N(P, v)$. So the cones of the vertices agree, and @eq:pltp-least-cone gives $C_{P(t)}(u) = C_P(u)$ for all $u$. Since each nonempty face is some $F(P, u)$, the fans are equal. By @lem:pltp-simple-fan, $P(t)$ is simple. The ray $\operatorname{pos}\{u_i\}$ is a cone of the fan, so it is $N(P(t), G)$ for a face $G$ of dimension $n - 1$ by @prop:pltp-fan, part 3. Then $G = F(P(t), u_i)$, and by @thm:pltp-facets, part 2, its row has a normal parallel to $u_i$. Different rows of $P$ have normals that are not parallel, so this row is row $i$.
:::

## A common perturbation

::: theorem thm:pltp-common-perturbation (Common perturbation) {lean="none: Mathlib has no normal fan"}
Let $P_1, \dots, P_k$ be nonempty polytopes in $\mathbb{R}^n$. There is a simple polytope $Q$ with interior points such that for each $\varepsilon > 0$ the polytopes $P_1 + \varepsilon Q, \dots, P_k + \varepsilon Q$ are simple and strongly isomorphic to $Q$. Also $d_H(P_i + \varepsilon Q, P_i) \le \varepsilon \max_{|u| = 1} |h_Q(u)|$, which tends to $0$ as $\varepsilon \to 0$.
:::

::: proof

1. Let $P = P_1 + \dots + P_k$, and add a simplex with interior points if $P$ has none.
2. Then $C_P(u) \subseteq C_{P_i}(u)$ for all $i$ and $u$, by @prop:pltp-sum.
3. Move the facet numbers of $P$ along a general curve; this gives a simple $Q$ with $C_Q \subseteq C_P$.
4. Then $P_i + \varepsilon Q$ has the fan of $Q$, by @prop:pltp-sum.

*Step 1 and step 2.* The sum $P$ is a polytope (@cor:pltp-operations). If $\operatorname{int} P = \varnothing$, let $S$ be a simplex with interior points and replace $P$ by $P + S$. A sum with a set that has interior points has interior points. By @prop:pltp-sum, part 3, applied $k - 1$ or $k$ times, $C_P(u)$ is the meet of the cones $C_{P_i}(u)$ and perhaps $C_S(u)$, so $C_P(u) \subseteq C_{P_i}(u)$.

*Step 3.* Write $P$ with its facet rows and use $P(t)$ as above with $t(s) = (s, s^2, \dots, s^m)$. Suppose that a vertex $w$ of $P(t(s))$ has $n + 1$ active rows $J \cup \{i\}$, with $J$ as in the proof of @lem:pltp-moving. Then $w = x_J(t(s))$ and
$$ \langle u_i, x_J(t(s)) \rangle - h_i - s^i = 0 . $$ {#eq:pltp-general}
By @cor:cramer, $x_J(t)$ is affine in $t$ and does not involve $t_i$, since $i \notin J$. So the left side of @eq:pltp-general is a polynomial in $s$ whose coefficient of $s^i$ is $-1$, and it has finitely many roots. There are finitely many pairs $(J, i)$. So we can choose $s > 0$ below the $\delta$ of @lem:pltp-moving with no root. Let $Q = P(t(s))$. Each vertex of $Q$ has exactly $n$ active rows, and each facet comes from a row (@thm:pltp-facets), so each vertex lies in at most $n$ facets. By the rank test it lies in at least $n$, so $Q$ is simple. By @lem:pltp-moving, $Q$ has interior points and $C_Q(u) \subseteq C_P(u)$.

*Step 4.* Let $\varepsilon > 0$. The fan of $\varepsilon Q$ is the fan of $Q$. By @prop:pltp-sum, part 3, and step 2, $C_{P_i + \varepsilon Q}(u) = C_{P_i}(u) \cap C_Q(u) = C_Q(u)$. So $\mathcal{N}(P_i + \varepsilon Q) = \mathcal{N}(Q)$, and this fan is simplicial by @lem:pltp-simple-fan. The polytope $P_i + \varepsilon Q$ has interior points, so it is simple by the same lemma. By @prop:pltp-strong-fan it is strongly isomorphic to $Q$. Finally, @prop:cbod-support-rules gives $h_{P_i + \varepsilon Q} - h_{P_i} = \varepsilon h_Q$, and @prop:cbod-metric gives the bound on $d_H$.
:::

The same $Q$ works for all $\varepsilon > 0$ at once, because the fan of $P_i + \varepsilon Q$ does not depend on $\varepsilon$. Chapter 7 uses this to pass from simple polytopes to all polytopes.

::: check chk:pltp-moving

1. Why is the square pyramid not simple, and what does the rank test say at its apex?
2. Let $P = [-1, 1]^2$ with the rows $\pm x_1 \le 1$, $\pm x_2 \le 1$. For which $t \in \mathbb{R}^4$ is $P(t)$ a rectangle with the same fan?
3. In step 3, why can the polynomial of @eq:pltp-general not be $0$ for all $s$?
:::
