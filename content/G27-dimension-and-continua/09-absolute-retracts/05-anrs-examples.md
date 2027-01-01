---
title: Examples and permanence
---

The theorem of @sec:anrs-ar-ae lets us test the two classes by extensions. This gives rules that build new ANRs from old ones, and the main examples.

::: proposition prop:anrs-permanence (Permanence) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. Let $Y$ be an ANR, let $O \subseteq Y$ be open and let $R \subseteq O$ be a retract of $O$. Then $R$ is an ANR. In particular each open set of an ANR is an ANR.
2. A retract of an AR is an AR.
3. If $Y_1$ and $Y_2$ are ANRs, then $Y_1 \times Y_2$ is an ANR. If $Y_1$ and $Y_2$ are ARs, then $Y_1 \times Y_2$ is an AR.
:::

::: proof
We use @thm:anrs-ar-ae in each part. Let $A \subseteq X$ be closed.

*Part 1.* Let $\rho \colon O \to R$ be a retraction and $f \colon A \to R$ a map. Then $f$ extends to $F \colon U \to Y$ on an open set $U \supseteq A$. The set $U' = F^{-1}(O)$ is open in $X$ and contains $A$, and $\rho \circ F$ extends $f$ over $U'$. For an open set $O$ take $R = O$ and $\rho$ the identity.

*Part 2.* Take $O = Y$ in part 1. Now $U = X$, so $U' = X$.

*Part 3.* The product of two metrizable spaces is metrizable, with the maximum of the two metrics. A map $f \colon A \to Y_1 \times Y_2$ has coordinates $f_1$, $f_2$. Extend $f_i$ to $F_i$ on an open set $U_i \supseteq A$. Then $(F_1, F_2)$ extends $f$ over $U_1 \cap U_2$. For ARs take $U_1 = U_2 = X$.
:::

A finite polyhedron is a space homeomorphic to $|K|$ for a finite simplicial complex $K$ (@def:shom-simplicial-complex) on a finite set $S$. Here $|K|$ is the set of the points $t \in [0, 1]^S$ with $\sum_s t_s = 1$ whose support $\{ s : t_s > 0 \}$ is a simplex of $K$, with the topology of $\mathbb{R}^S$. For finite $K$ this is the topology of @def:pcpt-space. The Hilbert cube is $Q = [0, 1]^{\mathbb{N}}$ with the product topology. It is compact (@thm:tych-tychonoff) and metrizable (@cor:metz-separable).

::: theorem thm:anrs-polyhedra (The main examples) {lean="none: Mathlib has no absolute retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. Each nonempty convex set of a normed space is an AR.
2. The Hilbert cube $Q$ is an AR.
3. Each finite polyhedron is an ANR.
4. If $Z$ is a nonempty compact ANR, then the cone $CZ$ (@prop:htpy-cone-contractible) is an AR.
:::

::: proof
*Part 1.* @sec:anrs-dugundji shows that such a set is an AE, and @thm:anrs-ar-ae makes it an AR.

*Part 2.* Let $f \colon A \to Q$ be a map with coordinates $f_n \colon A \to [0, 1]$ for $n \in \mathbb{N}$. By the Tietze theorem (@thm:ury-tietze, after the change of variable $u \mapsto 2u - 1$) each $f_n$ extends to $F_n \colon X \to [0, 1]$. A map into a product is continuous when its coordinates are, so $F = (F_n)$ extends $f$. So $Q$ is an AE, hence an AR.

*Part 3.* Let $K$ be a finite complex on $S$. If $S = \emptyset$, then $|K| = \emptyset$ is an ANR. Otherwise let $\Delta$ be the complex of all nonempty subsets of $S$. Then $|\Delta|$ is convex in $\mathbb{R}^S$, so it is an AR by part 1. By @prop:anrs-permanence it is enough to retract an open set of $|\Delta|$ onto $|K|$.

List the simplices of $\Delta$ that are not in $K$ as $\tau_1, \dots, \tau_m$, with dimensions in decreasing order. Each one point set is in $K$, so each $\tau_k$ has dimension $n_k \ge 1$. Let $P_k$ be the set of the points of $|\Delta|$ whose support is none of $\tau_1, \dots, \tau_k$. So $P_0 = |\Delta|$ and $P_m = |K|$.

A set that contains $\tau_k$ is not in $K$, since $K$ contains the faces of its simplices. So it is $\tau_k$ or comes before $\tau_k$ in the list. Hence each $P_k$ is $|L_k|$ for a complex $L_k$, and it is closed in $|\Delta|$. The closed simplex $\sigma_k$ of the points with support in $\tau_k$ lies in $P_{k - 1}$, and $\sigma_k \cap P_k$ is its boundary $\partial \sigma_k$, the points with some $t_s = 0$ for $s \in \tau_k$.

Let $b_k$ be the barycentre of $\sigma_k$, with all its $n_k + 1$ coordinates equal to $1 / (n_k + 1)$. For $t \in \sigma_k \setminus \{ b_k \}$ let $\mu(t) = \min_{s \in \tau_k} t_s$. Then $\mu(t) < 1 / (n_k + 1)$, and we put
$$ p_k(t)_s = \frac{t_s - \mu(t)}{1 - (n_k + 1) \mu(t)} \qquad (s \in \tau_k) . $$
The coordinates of $p_k(t)$ are at least $0$ and add up to $1$, and one of them is $0$. So $p_k$ maps $\sigma_k \setminus \{ b_k \}$ continuously into $\partial \sigma_k$, and $p_k(t) = t$ on $\partial \sigma_k$, where $\mu(t) = 0$. Let $r_k \colon P_{k - 1} \setminus \{ b_k \} \to P_k$ be $p_k$ on $\sigma_k \setminus \{ b_k \}$ and the identity on $P_k$. The two closed pieces meet in $\partial \sigma_k$, where the two maps agree, so $r_k$ is continuous (@thm:tmap-pasting).

Put $V_m = |K|$ and $V_{k - 1} = r_k^{-1}(V_k)$. By induction $V_k$ is open in $P_k$ and contains $|K|$. So $V_{k - 1}$ is open in $P_{k - 1} \setminus \{ b_k \}$, which is open in $P_{k - 1}$. Then $V_0$ is open in $|\Delta|$, and $r_m \circ \dots \circ r_1$ retracts $V_0$ onto $|K|$.

*Part 4.* Let $j \colon Z \to \ell^\infty(Z)$ be the embedding of @thm:anrs-ar-ae, let $E = \ell^\infty(Z) \times \mathbb{R}$ with the norm $\max(\lVert u \rVert, |s|)$, and let $c(z, t) = ((1 - t) \, j(z), t)$ for $(z, t) \in Z \times I$. The map $c$ is continuous, and $c(z, t) = c(z', t')$ exactly when $(z, t) = (z', t')$ or $t = t' = 1$. So $c$ gives a continuous bijection from $CZ$ onto $K' = c(Z \times I)$. The space $CZ$ is compact and $K'$ is Hausdorff, so this is a homeomorphism (@thm:tcpt-homeomorphism). We show that $K'$ is an AE. Let $o = (0, 1)$ be the apex and $D = \max(1, \sup_z \lVert j(z) \rVert)$, which is finite since $Z$ is compact.

Let $f \colon A \to K'$ be a map. Its second coordinate $\tau \colon A \to I$ is continuous, and $B = \tau^{-1}(1) = f^{-1}(o)$ is closed in $X$. On $A \setminus B$ the formula $f(a) = ((1 - \tau(a)) \, j(g(a)), \tau(a))$ defines a map $g \colon A \setminus B \to Z$, since $j^{-1}$ is continuous on $j(Z)$. The set $A \setminus B$ is closed in the open set $X \setminus B$. Since $Z$ is an ANE, $g$ extends to $G \colon V \to Z$ on an open set $V \subseteq X \setminus B$ with $A \setminus B \subseteq V$.

Let $\tau'$ be $\tau$ on $A$ and $1$ on $X \setminus V$. The two closed sets meet in $A \setminus V \subseteq B$, where $\tau = 1$. So $\tau'$ is continuous, and the Tietze theorem extends it to $T \colon X \to I$. Put $F(x) = ((1 - T(x)) \, j(G(x)), T(x))$ for $x \in V$ and $F(x) = o$ for $x \notin V$. Then $F = f$ on $A$, since $T = 1$ on $B$. The map $F$ is continuous on the open set $V$. For each $y$ we have $\lVert F(y) - o \rVert \le (1 - T(y)) D$. So at a point $x \notin V$, where $T(x) = 1$, the map $F$ is continuous too.
:::

Part 4 needs compactness twice, for the homeomorphism and for $D$. It also needs $Z$ to be an ANR: the cone over the Cantor set is not an ANR (@exr:anrs-cantor-cone). The cone over $S^n$ is the ball $D^{n + 1}$, an AR by part 1 as well.

::: proposition prop:anrs-locally-contractible (ANRs are locally contractible) {lean="none: Mathlib defines LocallyContractibleSpace but has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Let $Y$ be an ANR, let $y \in Y$ and let $U$ be a neighbourhood of $y$. Then $y$ has a neighbourhood $V \subseteq U$ such that the inclusion $V \to U$ is homotopic to a constant map.
:::

A space with the property of the proposition at each point is a **locally contractible space**.

::: proof
By @thm:anrs-ar-ae we may take $Y \subseteq W \subseteq C$, where $C$ is a convex set of a normed space, $W$ is open in $C$ and $r \colon W \to Y$ is a retraction. The set $r^{-1}(\operatorname{int} U)$ is open in $C$ and contains $y$. So it contains the ball $B_C(y, \varepsilon)$ of $C$ for some $\varepsilon > 0$. This ball is convex. Let $V = B_C(y, \varepsilon) \cap Y$ and $H(v, s) = r((1 - s) v + s y)$ for $v \in V$ and $s \in I$. Then $H$ is a homotopy in $U$ from the inclusion of $V$ to the constant map $y$.
:::

Here are the worked examples of the section.

1. The circle $S^1$ is an ANR. The map $x \mapsto x / |x|$ retracts the open set $\mathbb{R}^2 \setminus \{ 0 \}$ of the AR $\mathbb{R}^2$ onto $S^1$ (@prop:anrs-permanence). It is not an AR, since the closed copy $S^1 \subseteq D^2$ is not a retract of $D^2$ (@cor:fgrp-no-retraction). In the same way each sphere $S^n$ is an ANR.
2. The comb space of @prop:htpy-comb-no-retraction is the union of $[0, 1] \times \{ 0 \}$ and the teeth $\{ x \} \times [0, 1]$ for $x = 0$ and $x = 1/n$, $n \ge 1$ (@fig:anrs-comb). It is contractible. It is not an ANR, since it is not locally contractible at $c = (0, 1)$. Let $U$ be the set of points of the comb space with second coordinate above $\tfrac12$, and let $V \subseteq U$ be a neighbourhood of $c$. Then $V$ holds a point $x_n = (1/n, 1)$. A homotopy in $U$ from the inclusion of $V$ to a constant map $q$ gives paths in $U$ from $x_n$ to $q$ and from $c$ to $q$. But the proof of @prop:htpy-comb-no-retraction shows that no path in $U$ joins $x_n$ to $c$.

::: figure fig:anrs-comb {fig=g27-anrs-comb width=0.75}
The comb space with the teeth at $x = 0$ and $x = 1/n$ for $n = 1, \dots, 12$. The band $U$ of the points with $y > 1/2$ is shaded. Each small neighbourhood $V$ of $(0, 1)$ (circle) meets tooth tops that are open and closed in $U$.
:::

Two theorems that we do not prove extend the list. Borsuk proved for compact metric spaces that the union of two closed ANRs is an ANR when their intersection is an ANR, as Hanner recalls [@hanner1951, proof of Theorem 3.3]. Hanner proved for separable metric spaces that a space is an ANR when each of its points has a neighbourhood that is an ANR [@hanner1951, Theorem 3.2]. Hanner works with separable spaces $X$ in the definition. For separable $Y$ the set $\operatorname{conv} j(Y)$ is separable, so the proof of @thm:anrs-ar-ae shows that his ANRs are ours. Granting Hanner's theorem, each separable metrizable manifold, and in particular each compact manifold, is an ANR, since $\mathbb{R}^n$ is an AR. We do not prove this here.

::: check chk:anrs-examples
1. Is the open annulus $\{ x \in \mathbb{R}^2 : 1 < |x| < 2 \}$ an ANR? Is it an AR?
2. Why does part 3 of the proof list the simplices $\tau_k$ in decreasing order of dimension?
3. Is the torus $S^1 \times S^1$ an ANR?
:::
