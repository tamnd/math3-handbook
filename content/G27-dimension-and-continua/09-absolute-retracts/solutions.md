---
title: Solutions
---

## Check yourself

::: answer chk:anrs-opening
1. No. The image of a map on $[-1, 1]$ is connected, and it would contain $-1$ and $1$, but $\{ -1, 1 \}$ is not connected. Yes. Let $U = [-1, 0) \cup (0, 1]$ and $F(x) = x / |x|$.
2. Extend $g$ to a map $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and put $F(x) = (\cos 2 \pi G(x), \sin 2 \pi G(x))$.
3. Extend the first coordinate with values in $[0, 1]$ and the second with values in $[-1, 2]$. Each closed interval works by the affine change of variable.
:::

::: answer chk:anrs-definitions
1. Yes. The map $t \mapsto t / (1 - t)$ is a homeomorphism of $[0, 1)$ onto $[0, \infty)$, so it suffices that $[0, \infty)$ is an AE, by the argument of @ex:anrs-two-retractions. A map $f \colon A \to [0, \infty)$ extends to $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and $\max(G, 0)$ extends $f$ with values in $[0, \infty)$. The set $[0, 1)$ is not closed in $\mathbb{R}$, so G5's fact is no contradiction.
2. Let $Y' = \{ p, q \}$ be closed in $X$ and let $\delta = d(p, q) / 2$. The open balls $B(p, \delta)$ and $B(q, \delta)$ are disjoint. Their union $U$ is open, and the map that is $p$ on the first ball and $q$ on the second is continuous, since it is constant on each of two disjoint open sets. It is a retraction of $U$ onto $Y'$. With $X = [0, 1]$ and $Y' = \{ 0, 1 \}$ there is no retraction, since $[0, 1]$ is connected and $Y'$ is not.
3. The set $Y'$ is the set of the points $x$ with $r(x) = x$, and in a Hausdorff space this set is closed (@prop:htpy-retract-closed). So only closed copies can be retracts, and the definition asks only for them.
:::

::: answer chk:anrs-dugundji
1. The values lie in $\operatorname{conv} \{ -1, 1 \} = [-1, 1]$. In this case $a_x$ is $0$ or $1$, so $F(y)$ is a convex combination of $-1$ and $1$.
2. For $A = \emptyset$ the hull $\operatorname{conv} f(A)$ is empty, and no map from a nonempty $X$ takes values in it. The proof also needs points $a_x \in A$.
3. A closed set need not contain a nearest point. For $X = \mathbb{R}^2 \setminus \{ (0, 0) \}$, $A = \{ (t, 0) : t > 0 \} \cap X$ is closed in $X$, and the point $(-1, 0)$ has distance $1$ to $A$ with no point of $A$ at distance $1$.
:::

::: answer chk:anrs-ar-ae
1. Now $j(x)(z) = d(x, z) - d(q, z)$. So $j(p) = (0 - 1, \, 1 - 0) = (-1, 1)$ and $j(q) = (0, 0)$. Their distance is again $1$.
2. No. Take $X = [0, 1]$, $A = \{ 0, 1 \}$ and $f(0) = 0$, $f(1) = 1$. An extension $F \colon [0, 1] \to K$ has a connected image in $\mathbb{R}$ that contains $0$ and $1$. A connected subset of $\mathbb{R}$ is an interval, so the image contains $3/4$. But $3/4 \notin K$. So $f$ has no extension, and $K$ is not an AE, so not an AR.
3. The definition of an ANE asks only for an open set $U$ with $A \subseteq U$ and a map on $U$ that extends $f$. For $A = \emptyset$ the set $U = \emptyset$ and the empty map satisfy this.
:::

::: answer chk:anrs-examples
1. It is an open set of the AR $\mathbb{R}^2$, so it is an ANR (@prop:anrs-permanence). It is not an AR. The map $x \mapsto \tfrac32 x / |x|$ retracts the annulus onto the circle $|x| = 3/2$. If the annulus were an AR, this circle would be an AR by part 2 of @prop:anrs-permanence, against the first worked example of @sec:anrs-examples.
2. The map $r_k$ pushes the points of the open simplex of $\tau_k$ into its boundary. This needs $\sigma_k \subseteq P_{k - 1}$, so the larger simplices that contain $\tau_k$ must be gone already. A decreasing order of dimension makes sure of that.
3. Yes. The circle is an ANR, so the product $S^1 \times S^1$ is an ANR (@prop:anrs-permanence, part 3).
:::

::: answer chk:anrs-borsuk
1. Let $F \colon X \to Y$ extend $f$ and let $h \colon A \times I \to Y$ be a homotopy from $f$ to $f'$. @thm:anrs-homotopy-extension gives $H$ with $H(\cdot, 0) = F$ and $H = h$ on $A \times I$. Then $H(\cdot, 1)$ extends $f'$.
2. The map $G$ is defined only on $U$. For $x \notin N$ the points $(x, s)$ with $s > 0$ need not lie in $U$, but $(x, 0)$ lies in $Z \subseteq U$.
3. Any $\varepsilon \le 2$ works. If $|f(t) - g(t)| < 2$, then the two points are not antipodal, so the segment between them misses $0$, and $H(t, s) = \frac{(1 - s) f(t) + s g(t)}{|(1 - s) f(t) + s g(t)|}$ is a homotopy. This is @exr:anrs-close-sphere for $n = 1$.
:::

::: answer chk:anrs-domination
1. Yes. The proof needs $\tilde\psi(t) \in B_C(z, \eta)$, and it gets $\lVert \tilde\psi(t) - z \rVert < \delta$. Any $\delta \le \eta$ gives this. The factor $\frac12$ only leaves room to spare.
2. The space $\mathbb{R}$ is an AR by part 1 of @thm:anrs-polyhedra, and the map $x \mapsto x + 1$ has no fixed point.
3. The proposition does not apply. The comb space is not an ANR (@sec:anrs-examples), so it is not an AR, and the proposition says nothing about its maps.
:::

::: answer chk:anrs-earring
1. The map $\rho_n \circ \ell_S$ runs $\gamma_k$ on $J_k$ for the $k \in S$ with $k \le n$ and is constant elsewhere. By @lem:fgrp-reparametrize its class is the product of these $a_k$ in increasing order of $k$. For example, for the odd numbers and $n = 4$ it is $a_1 a_3$.
2. It moves on $J_2 = [\tfrac12, \tfrac34]$, where it runs once round $C_2$. Its class is the class of $\gamma_2$, by @lem:fgrp-reparametrize.
3. Yes. Each $C_n \setminus \{ 0 \}$ is open in $W \setminus \{ 0 \}$, since its complement there is the closed set of the other circles minus $0$. So $W \setminus \{ 0 \}$ is the disjoint union of the open arcs $C_n \setminus \{ 0 \}$, each homeomorphic to $\mathbb{R}$. It is homeomorphic to the set of the lines $\{ n \} \times \mathbb{R}$, $n \ge 1$, in $\mathbb{R}^2$. The map $(x, y) \mapsto (n, y)$ on the strip $|x - n| < \tfrac13$ retracts the union of these open strips onto it, so it is an ANR by @prop:anrs-permanence.
:::

::: answer chk:anrs-next
1. The interval $[0, 1]$. It is an AR by @thm:anrs-polyhedra, and the point $\tfrac12$ disconnects it. No point disconnects $Q$. Let $q \in Q$ and $x, y \in Q \setminus \{ q \}$. The space $Q$ is convex in $\mathbb{R}^{\mathbb{N}}$, and segments in it are paths. If $q$ is not on the segment $[x, y]$, this segment joins $x$ to $y$. Otherwise take $z \in Q$ off the line through $x$ and $y$. That line meets the lines through $x, z$ and through $z, y$ only at $x$ and at $y$, so the path along $[x, z]$ and $[z, y]$ misses $q$.
2. A compact metrizable space $Y$ is second countable, so it embeds in $Q$ (@cor:metz-separable). The image is compact, hence closed, and the definition of an AR gives a retraction of $Q$ onto it.
:::

## Exercises

::: solution exr:anrs-cells
The sets $[0, 1]^n$ and $\mathbb{R}^n$ are nonempty and convex in the normed space $\mathbb{R}^n$, so they are ARs by part 1 of @thm:anrs-polyhedra. A space homeomorphic to an AR is an AR (@sec:anrs-definitions).
:::

::: solution exr:anrs-spheres
The set $\mathbb{R}^{n + 1} \setminus \{ 0 \}$ is open in the AR $\mathbb{R}^{n + 1}$, and $x \mapsto x / |x|$ retracts it onto $S^n$. So $S^n$ is an ANR by part 1 of @prop:anrs-permanence. The sphere $S^n$ is a closed set of the metrizable space $D^{n + 1}$, and it is not a retract of $D^{n + 1}$ by part 1 of @cor:exc-brouwer. So $S^n$ is not an AR.
:::

::: solution exr:anrs-finite-sets
Let $Y$ be finite. Its metric is discrete, so each map into $Y$ is continuous when its fibres are open. Let $A \subseteq X$ be closed and $f \colon A \to Y$ a map. If $A = \emptyset$, take $U = \emptyset$. Otherwise the fibres $A_y = f^{-1}(y)$ for $y \in f(A)$ are finitely many disjoint nonempty closed sets of $X$. Let $U_y$ be the set of the $x$ with $d(x, A_y) < d(x, A \setminus A_y)$, and $U_y = X$ if $A = A_y$. Each $U_y$ is open and contains $A_y$, since $A \setminus A_y$ is closed. If $x \in U_y \cap U_z$ with $y \ne z$ in $f(A)$, then $d(x, A_y) < d(x, A_z) < d(x, A_y)$, since $A_z \subseteq A \setminus A_y$ and $A_y \subseteq A \setminus A_z$. So the sets $U_y$ are disjoint, and the map that is $y$ on $U_y$ extends $f$ to the open set $U = \bigcup_{y \in f(A)} U_y$. So $Y$ is an ANE, hence an ANR.

A one point space is an AR (@ex:anrs-two-retractions). The empty space is not an AR. If $Y$ has two points $p \ne q$, let $f(0) = p$ and $f(1) = q$ on $A = \{ 0, 1 \} \subseteq [0, 1]$. An extension would have a connected image with two points in a discrete space, which is not possible. So $Y$ is not an AE, hence not an AR.
:::

::: solution exr:anrs-close-sphere
Let $h(t, s) = (1 - s) f(t) + s g(t)$. If $h(t, s) = 0$, then $(1 - s) f(t) = - s g(t)$, and the norms give $1 - s = s$. So $s = \tfrac12$ and $f(t) = - g(t)$, which makes $|f(t) - g(t)| = 2$. So $h$ never takes the value $0$, and $H = h / |h|$ is a homotopy in $S^n$ from $f$ to $g$.
:::

::: solution exr:anrs-contractible
Let $Y$ be an AR. It is not empty, so fix $y_0 \in Y$. By @thm:anrs-ar-ae we may take $Y$ as a closed set of a convex set $C$ of a normed space. Then there is a retraction $r \colon C \to Y$. The map $H(y, s) = r((1 - s) y + s y_0)$ is a homotopy from $\mathrm{id}_Y$ to the constant map $y_0$.
:::

::: solution exr:anrs-contractible-anr
Let $Y$ be a contractible ANR, and let $K \colon Y \times I \to Y$ be a homotopy from $\mathrm{id}_Y$ to a constant map $c$. We show that $Y$ is an AE. Let $A \subseteq X$ be closed and let $f \colon A \to Y$ be a map. Then $h(a, s) = K(f(a), 1 - s)$ is a homotopy from the constant map $c$ to $f$. The constant map $X \to Y$ with value $c$ extends its start $h(\cdot, 0)$. By @thm:anrs-homotopy-extension there is $H \colon X \times I \to Y$ with $H = h$ on $A \times I$, and $H(\cdot, 1)$ extends $f$. So $Y$ is an AE, and an AR by @thm:anrs-ar-ae.
:::

::: solution exr:anrs-cantor-cone
The cone $CK$ is contractible by @prop:htpy-cone-contractible. It is compact and metrizable, for example as the set of the points $((1 - t) k, t)$ in $\mathbb{R}^2$, by the argument of part 4 of @thm:anrs-polyhedra. Let $q \colon K \times I \to CK$ be the quotient map. On $K \times [0, 1)$ it is a homeomorphism onto the open set $CK \setminus \{ o \}$, since it is a bijection that sends open sets to open sets there.

Fix $k \in K$ and let $U = q(K \times (\tfrac14, \tfrac34))$, an open set that contains $x = q(k, \tfrac12)$. A path in $U$ is $q$ of a path in $K \times (\tfrac14, \tfrac34)$, and its first coordinate is a path in $K$. The Cantor set has no nonconstant paths, since its connected subsets are points. So two points of $U$ with different first coordinates are not joined by a path in $U$.

Let $V \subseteq U$ be a neighbourhood of $x$. It contains a point $q(k', \tfrac12)$ with $k' \ne k$, since $k$ is not an isolated point of $K$. A homotopy in $U$ from the inclusion of $V$ to a constant map would give a path in $U$ from $x$ to $q(k', \tfrac12)$. So $CK$ is not locally contractible, and it is not an ANR by @prop:anrs-locally-contractible.
:::

::: solution exr:anrs-nonconvex
If $F \colon D^2 \to S^1$ extends the identity, then $F$ is a retraction of $D^2$ onto $S^1$, which @cor:fgrp-no-retraction rules out. If $F \colon D^2 \to \mathbb{R}^2$ extends the identity and misses $0$, then $F / |F|$ is such a retraction. So each extension takes the value $0$, which is not in $f(A) = S^1$. Dugundji's extension takes its values in $\operatorname{conv} S^1 = D^2$, as it must.
:::

::: solution exr:anrs-sine
Let $S = G \cup J$ as in @prop:mcon-sine-curve, and suppose that $S$ is an ANR. By @prop:anrs-locally-contractible with $U = S$, the point $(0, 0)$ has a neighbourhood $V$ with a homotopy in $S$ from the inclusion of $V$ to a constant map $p$. The set $V$ holds $(0, 0) \in J$ and points $(x, \sin(1/x))$ of $G$ with small $x$, since $(1 / (k \pi), 0) \to (0, 0)$. The homotopy gives paths in $S$ from both points to $p$, hence a path in $S$ from a point of $J$ to a point of $G$. @prop:mcon-sine-curve says that there is none.
:::

::: solution exr:anrs-graphs
Let $X$ be a finite topological graph with the set $X^0$ of vertices and the set $E$ of edges. Subdivide each edge into three edges. Precisely, let $S$ be $X^0$ together with two new points $p_e$ and $q_e$ for each edge $e$. If $e$ runs from $v$ to $w$, let $\{ v, p_e \}$, $\{ p_e, q_e \}$ and $\{ q_e, w \}$ be simplices of $K$. With the one point sets this gives a finite simplicial complex $K$ on $S$, also when $v = w$ or when two edges have the same ends. Let $h_e \colon I_e \to |K|$ run linearly from $v$ to $p_e$ on $[0, \tfrac13]$, from $p_e$ to $q_e$ on $[\tfrac13, \tfrac23]$ and from $q_e$ to $w$ on $[\tfrac23, 1]$. The maps $h_e$ and the inclusion of $X^0$ agree with the gluing, so they give a continuous map $h \colon X \to |K|$. It is a bijection: it maps $X^0$ onto the vertices in $X^0$, and the inner points of $I_e$ one to one onto $p_e$, $q_e$ and the inner points of the three segments of $e$. The space $X$ is compact, as a quotient of the disjoint union of finitely many points and intervals, and $|K| \subseteq \mathbb{R}^S$ is Hausdorff. So $h$ is a homeomorphism (@thm:tcpt-homeomorphism), $X$ is a finite polyhedron, and $X$ is an ANR by part 3 of @thm:anrs-polyhedra.

A finite tree is contractible (@lem:htpy-tree), so it is an AR by @exr:anrs-contractible-anr. If a connected finite topological graph is not a tree, some edge lies outside a maximal tree, and its fundamental group is free of rank at least $1$ (@thm:svk-graph-free). So it is not contractible (@cor:fgrp-contractible), and it is not an AR by @exr:anrs-contractible.
:::

::: solution exr:anrs-path-components
Let $Y$ be an ANR, $y \in U$ with $U$ open, and let $P$ be the set of the points of $U$ that are joined to $y$ by a path in $U$. For $p \in P$, @prop:anrs-locally-contractible gives a neighbourhood $V_p \subseteq U$ of $p$ and a homotopy in $U$ from its inclusion to a constant map $c$. Each $v \in V_p$ is joined in $U$ to $c$, and so is $p$, so $V_p \subseteq P$. Thus $P$ is an open path-connected neighbourhood of $y$ in $U$, and $Y$ is locally path-connected.

For $U = Y$ this shows that the path components of $Y$ are open. They are disjoint and cover $Y$. If $Y$ is compact, finitely many of them cover $Y$, so there are finitely many. Each is open, so it is an ANR by part 1 of @prop:anrs-permanence.
:::

::: solution exr:anrs-earring-words
The tests pass and print nothing; a short loop over `CommutatorLoopImage(n)` with `String` gives the words. For $n = 2, 3, 4$ they are $a_1 a_2 a_1^{-1} a_2^{-1}$, $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_3^{-1}$ and $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_4 a_3^{-1} a_4^{-1}$.

We prove by induction on $n \ge 2$ that the reduced form $w_n$ of $[a_1, a_2] \cdots [a_{n - 1}, a_n]$ is
$$ w_n = a_1 a_2 a_1^{-1} \, (a_3 a_2^{-1}) (a_4 a_3^{-1}) \cdots (a_n a_{n - 1}^{-1}) \, a_n^{-1} , $$
a word of length $3 + 2(n - 2) + 1 = 2n$. For $n = 2$ this is $[a_1, a_2]$. Each two adjacent letters have different indices, so $w_n$ is reduced. Now $w_{n + 1}$ is the reduced form of $w_n a_n a_{n + 1} a_n^{-1} a_{n + 1}^{-1}$. The last letter $a_n^{-1}$ of $w_n$ cancels $a_n$, and the letter before it is $a_{n - 1}^{-1}$, with an index different from $n + 1$. So no more cancels, and $w_{n + 1}$ is $w_n$ with its last letter replaced by $a_{n + 1} a_n^{-1} a_{n + 1}^{-1}$. This is the formula for $n + 1$.
:::

::: solution exr:anrs-circle-power
The space $T = (S^1)^{\mathbb{N}}$ is compact by @thm:tych-tychonoff and metrizable, as a countable product of metrizable spaces. Let $e$ be the point with all coordinates $(1, 0)$, and let $V$ be a neighbourhood of $e$. It contains a basic open set that restricts only the coordinates $k < m$ for some $m$. So $V$ holds the circle $T_m$ of the points with coordinate $m$ free and all other coordinates $(1, 0)$. Suppose that $H \colon V \times I \to T$ is a homotopy from the inclusion to a constant map. With the projection $p_m$ onto coordinate $m$, the map $(z, s) \mapsto p_m(H(z, s))$ on $T_m \times I$ is a homotopy from a homeomorphism $T_m \to S^1$ to a constant map. So the identity of $S^1$ is nullhomotopic, and by @prop:htpy-nullhomotopic-extends it extends to a retraction $D^2 \to S^1$, against @cor:fgrp-no-retraction. So $T$ is not locally contractible at $e$, and it is not an ANR. Compare part 3 of @prop:anrs-permanence: finite products of ANRs are ANRs.
:::

::: solution exr:anrs-homology
For $Y = \emptyset$ all groups are $0$. Otherwise @thm:anrs-domination gives a finite complex $K$ and maps $\varphi \colon Y \to |K|$, $\psi \colon |K| \to Y$ with $\psi \circ \varphi \simeq \mathrm{id}_Y$. By @lem:shom-functor and @thm:shom-homotopy-invariance, $\psi_* \circ \varphi_* = \mathrm{id}$ on $H_q(Y)$, so $\psi_* \colon H_q(|K|) \to H_q(Y)$ is onto. Order the vertices of $K$. By @thm:shom-simplicial-singular, $H_q(|K|)$ is the homology of the simplicial chains, which are free abelian of finite rank. A subgroup of a finitely generated abelian group is finitely generated, and so is a quotient. So $H_q(|K|)$ and its image $H_q(Y)$ are finitely generated.
:::

::: solution exr:anrs-locally-convex
Let $(X, d)$, $A$ and $f \colon A \to E$ be as in @thm:anrs-dugundji, with a locally convex space $E$. If $A = X$, take $F = f$. Otherwise keep the balls $B_x$, the partition of unity $(\varphi_x)_{x \in X \setminus A}$ and the points $a_x$ of the proof of @thm:anrs-dugundji. These depend only on $X$ and $A$. Put $F(y) = f(y)$ for $y \in A$ and $F(y) = \sum_{x \notin A} \varphi_x(y) \, f(a_x)$ for $y \notin A$. For each $y \notin A$ only finitely many terms are not zero, so the sum is a finite sum in $E$.

*The values.* A convex set holds each convex combination of finitely many of its points, by induction on their number. For $y \notin A$ the coefficients $\varphi_x(y)$ are $\ge 0$ and add up to $1$. So $F(y)$ is a convex combination of points of $f(A)$, and $F(X) \subseteq \operatorname{conv} f(A)$.

*Continuity on $X \setminus A$.* Let $y_0 \notin A$. It has an open neighbourhood $N \subseteq X \setminus A$ on which only finitely many functions $\varphi_{x_1}, \dots, \varphi_{x_k}$ are not zero. On $N$ we have $F = \sum_{i = 1}^k \varphi_{x_i} \, f(a_{x_i})$. The map $y \mapsto \varphi_{x_i}(y) \, f(a_{x_i})$ is the map $y \mapsto (\varphi_{x_i}(y), f(a_{x_i}))$ into $\mathbb{R} \times E$ followed by the scalar multiplication, so it is continuous. Addition $E \times E \to E$ is continuous, so by induction on $k$ the finite sum is continuous on $N$. The set $N$ is open in $X$, since $X \setminus A$ is open. So $F$ is continuous at $y_0$.

*Continuity on $A$.* Let $a \in A$, and let $O$ be a neighbourhood of $F(a) = f(a)$ in $E$. Choose a convex neighbourhood $O' \subseteq O$ of $f(a)$. Since $f$ is continuous at $a$, there is $\delta > 0$ with $f(b) \in O'$ for all $b \in A$ with $d(b, a) < \delta$. Let $y \in X$ with $d(y, a) < \delta / 6$. If $y \in A$, then $F(y) = f(y) \in O'$, since $d(y, a) < \delta$. If $y \notin A$, let $x$ be a point with $\varphi_x(y) > 0$. The estimate in the proof of @thm:anrs-dugundji uses only the metric of $X$, and it gives $d(a_x, a) < 6 d(y, a) < \delta$, so $f(a_x) \in O'$. Thus $F(y)$ is a convex combination of finitely many points of the convex set $O'$, and $F(y) \in O'$. So $F$ maps the ball $B(a, \delta / 6)$ into $O$, and $F$ is continuous at $a$.

So $F$ is a map, $F = f$ on $A$ and $F(X) \subseteq \operatorname{conv} f(A)$. The proof does not use that $E$ is Hausdorff. Dugundji proves the theorem in this form [@dugundji1951, Theorem 4.1].
:::

::: solution exr:anrs-lean
```lean
import Mathlib

example (p : Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1) :
    ∃ r : C(Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1,
      Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1),
      (∀ x, r x = p) ∧ r p = p :=
  ⟨ContinuousMap.const _ p, fun _ => rfl, rfl⟩
```

The constant map `ContinuousMap.const _ p` sends each point to `p`, so both conditions hold by `rfl`. We have not run this proof.
:::
