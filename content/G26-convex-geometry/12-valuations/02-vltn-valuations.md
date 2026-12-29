---
title: Valuations
---

Volume is additive: when we join two sets, we add their volumes and subtract the volume of the overlap. This section makes the rule into a definition, shows that the intrinsic volumes obey it, and extends each continuous valuation from convex bodies to finite unions of convex bodies. The extension of the constant $1$ is the Euler characteristic.

## The definition

Let $\mathcal{K}^n$ be the set of convex bodies in $\mathbb{R}^n$, the nonempty compact convex sets, with the Hausdorff distance $d_H$ of Chapter 2.

::: definition def:vltn-valuation (Valuation) {lean="none: Mathlib has valuations on rings only, not on convex bodies"}
A function $\mu: \mathcal{K}^n \to \mathbb{R}$ is a **valuation** if
$$ \mu(K \cup L) + \mu(K \cap L) = \mu(K) + \mu(L) $$ {#eq:vltn-valuation}
for all $K, L \in \mathcal{K}^n$ with $K \cup L \in \mathcal{K}^n$. We put $\mu(\emptyset) = 0$. The valuation is continuous if it is continuous for $d_H$, translation invariant if $\mu(K + t) = \mu(K)$ for all $t$, and motion invariant if $\mu(gK) = \mu(K)$ for all proper rigid motions $g$. It is **simple** if $\mu(K) = 0$ for each $K$ without interior points.
:::

If $K \cup L$ is convex, then $K \cap L \ne \emptyset$, since a convex set is connected and two disjoint compact sets are not. The function $\mu \equiv 1$ is a valuation, and so is the volume.

::: proposition prop:vltn-intrinsic (Intrinsic volumes are valuations) {lean="none: Mathlib has no intrinsic volumes"}
Each intrinsic volume $V_j$, $0 \le j \le n$, is a continuous motion invariant valuation on $\mathcal{K}^n$. The volume $V_n$ is simple.
:::

::: proof
Let $K \cup L$ be convex and $s \ge 0$. Then $(K \cup L) + sB = (K + sB) \cup (L + sB)$. We show $(K \cap L) + sB = (K + sB) \cap (L + sB)$. The left side lies in the right side. Let $x = k + sb = l + sb'$ with $k \in K$, $l \in L$ and $b, b' \in B$. The segment $[k, l]$ lies in $K \cup L$, and its closed parts in $K$ and in $L$ cover it and are not empty, so they meet in a point $z \in K \cap L$. The distance to $x$ is convex on the segment, so $|x - z| \le \max(|x - k|, |x - l|) \le s$. Thus $x \in (K \cap L) + sB$.

Volume obeys @eq:vltn-valuation for all compact sets. So the two Steiner polynomials of @thm:mixv-steiner satisfy the rule for each $s$, and so do their coefficients $\kappa_{n-j} V_j$. Each $V_j$ is a combination of the values $\operatorname{vol}(K + s_i B)$ at $n + 1$ points $s_i$, and these are continuous in $K$ by @prop:cbod-operations and @prop:cbod-volume. Rigid motions keep the volume and map $K + sB$ to $gK + sB$. A body without interior points lies in a hyperplane and has volume $0$.
:::

The diameter is not a valuation (@exr:vltn-diameter), and the number of lattice points in $K$ is a valuation that is not continuous (@exr:vltn-lattice).

## Groemer's extension

Let $\mathcal{U}^n$ be the set of finite unions of convex bodies, with $\emptyset$. For a finite set $I$ of indices we write $K_I = \bigcap_{i \in I} K_i$. We use a fact on decreasing sequences.

::: lemma lem:vltn-decreasing (Decreasing sequences) {lean="none: Mathlib has no Hausdorff limits of convex bodies in this form"}
Let $C_1 \supseteq C_2 \supseteq \dots$ be compact convex sets and $C = \bigcap_k C_k$. If $C \ne \emptyset$, then $C_k \to C$ for $d_H$. If $C = \emptyset$, then $C_k = \emptyset$ for all large $k$.
:::

::: proof
If all $C_k$ are nonempty, a point $x_k \in C_k$ for each $k$ has a convergent subsequence by @thm:bolzano-weierstrass-rn. Its limit lies in each closed set $C_j$, so $C \ne \emptyset$. Now let $C \ne \emptyset$. Since $C \subseteq C_k$, we need $\sup_{x \in C_k} d(x, C) \to 0$. If not, there are $\varepsilon > 0$ and points $x_k \in C_k$, for infinitely many $k$, with $d(x_k, C) \ge \varepsilon$. A limit point $x$ lies in $C$ as above, but $d(x, C) \ge \varepsilon$.
:::

For a hyperplane $H$ let $H^+$ and $H^-$ be its two closed half-spaces. For each convex body $K$ the sets $K \cap H^+$ and $K \cap H^-$ are convex with the union $K$ and the intersection $K \cap H$. So a valuation satisfies
$$ \mu(K) = \mu(K \cap H^+) + \mu(K \cap H^-) - \mu(K \cap H) . $$ {#eq:vltn-cut-rule}
This holds also when $K$ misses $H$, since then one of the two parts is $K$ and the other is empty.

::: lemma lem:vltn-indicator (Relations between indicators) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous valuation on $\mathcal{K}^n$. If $K_1, \dots, K_m \in \mathcal{K}^n$ and real numbers $\alpha_i$ satisfy $\sum_i \alpha_i \mathbf{1}_{K_i} = 0$, then $\sum_i \alpha_i \mu(K_i) = 0$.
:::

::: proof
We use induction on $n$. For $n = 0$ all $K_i$ are the one point of $\mathbb{R}^0$, so $\sum \alpha_i = 0$. Let $n \ge 1$. A rigid motion maps a hyperplane $H$ onto $\mathbb{R}^{n-1}$ and keeps $d_H$, so the lemma holds for bodies in $H$. Suppose that it fails in $\mathbb{R}^n$, and take a family with the least $m$. Scale it so that $\sum_i \alpha_i \mu(K_i) = 1$. A relation $\sum \alpha_i \mathbf{1}_{K_i} = 0$ stays true when we multiply it by the indicator of a set, and empty sets add nothing on either side.

Step 1: let $G = H^-$ be a closed half-space with $K_1$ in its interior. We show that the family $K_i \cap G$ has $m$ nonempty members and $\sum_i \alpha_i \mu(K_i \cap G) = 1$. By @eq:vltn-cut-rule, the number $1$ is the sum over the sets $K_i \cap H^-$, plus the sum over $K_i \cap H^+$, minus the sum over $K_i \cap H$. The last sum is $0$ by the case $n - 1$. Since $K_1 \cap H^+ = \emptyset$, the family $K_i \cap H^+$ has at most $m - 1$ nonempty members, and its sum is $0$ by the choice of $m$. So the sum over $K_i \cap G$ is $1$, and by the choice of $m$ again, none of these $m$ sets is empty. The new family is a counterexample with $m$ members, so we may repeat the step.

Step 2: let $w_1, w_2, \dots$ be dense in $S^{n-1}$, and let $Q_k$ be the intersection of the half-spaces $\langle x, w_i \rangle \le h_{K_1}(w_i) + 1/k$ for $i \le k$. By Step 1, used $k$ times, $\sum_i \alpha_i \mu(K_i \cap Q_k) = 1$ and all $K_i \cap Q_k$ are nonempty. The sets $Q_k$ decrease. If $x \notin K_1$, then $\langle x, u \rangle > h_{K_1}(u)$ for some unit vector $u$ (@thm:cbod-support), and since $h_{K_1}$ is continuous, also for some $w_i$; so $\bigcap_k Q_k = K_1$. By @lem:vltn-decreasing, no $K_i \cap K_1$ is empty and $K_i \cap Q_k \to K_i \cap K_1$. By continuity, $\sum_i \alpha_i \mu(K_i \cap K_1) = 1$.

Step 3: the family $K_i \cap K_1$ is again a counterexample with $m$ nonempty members. Apply Step 2 to it with $K_2$ in place of $K_1$, then with $K_3$, and so on. At the end, $K = K_1 \cap \dots \cap K_m$ is nonempty and $\big( \sum_i \alpha_i \big) \mu(K) = 1$. But at a point $x \in K$ the relation gives $\sum_i \alpha_i \mathbf{1}_{K_i}(x) = \sum_i \alpha_i = 0$. This contradiction proves the lemma.
:::

::: theorem thm:vltn-groemer (Groemer's extension theorem) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous valuation on $\mathcal{K}^n$. Then $\mu$ has exactly one extension to $\mathcal{U}^n$ that satisfies @eq:vltn-valuation for all $K, L \in \mathcal{U}^n$. For $K_1, \dots, K_m \in \mathcal{K}^n$ it is given by the inclusion-exclusion formula
$$ \mu(K_1 \cup \dots \cup K_m) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m\}} (-1)^{|I| - 1} \mu(K_I) . $$ {#eq:vltn-inclusion-exclusion}
:::

::: proof
Let $S$ be the vector space of functions spanned by the indicators $\mathbf{1}_K$, $K \in \mathcal{K}^n$. By @lem:vltn-indicator the map $\varphi(\sum \alpha_i \mathbf{1}_{K_i}) = \sum \alpha_i \mu(K_i)$ is well defined and linear on $S$. Expanding $1 - \prod_i (1 - \mathbf{1}_{K_i})$ shows
$$ \mathbf{1}_{K_1 \cup \dots \cup K_m} = \sum_{\emptyset \ne I} (-1)^{|I| - 1} \mathbf{1}_{K_I} , $$
where the empty $K_I$ give $0$. So $\mathbf{1}_A \in S$ for $A \in \mathcal{U}^n$, and $\mu(A) = \varphi(\mathbf{1}_A)$ is the formula @eq:vltn-inclusion-exclusion. Since $\mathbf{1}_{A \cup B} + \mathbf{1}_{A \cap B} = \mathbf{1}_A + \mathbf{1}_B$, this extension is a valuation on $\mathcal{U}^n$.

Each extension with @eq:vltn-valuation satisfies @eq:vltn-inclusion-exclusion, by induction on $m$: put $A = K_1 \cup \dots \cup K_{m-1}$, use $\mu(A \cup K_m) = \mu(A) + \mu(K_m) - \mu(A \cap K_m)$, and expand $A \cap K_m = \bigcup_{i < m} (K_i \cap K_m)$ by the case $m - 1$. So the extension is unique.
:::

The proof uses the continuity of $\mu$ only along decreasing sequences. Groemer proved that a continuous function on $\mathcal{K}^n$ with $\mu(\emptyset) = 0$ has an additive extension to $\mathcal{U}^n$ exactly when it satisfies @eq:vltn-cut-rule [@groemer1978, Theorem 3]. He also notes that the theorem fails without continuity.

::: proposition prop:vltn-simple-additive (Simple valuations add over cuts) {lean="none: Mathlib has no valuations on convex bodies"}
Let $\mu$ be a continuous simple valuation on $\mathcal{K}^n$, and let $K = K_1 \cup \dots \cup K_m$ be convex bodies such that no two $K_i$ have a common interior point. Then $\mu(K) = \mu(K_1) + \dots + \mu(K_m)$.
:::

::: proof
In @eq:vltn-inclusion-exclusion each $K_I$ with $|I| \ge 2$ is empty or a convex body without interior points, so $\mu(K_I) = 0$.
:::

::: lemma lem:vltn-triangulation (Polytopes are cut into simplices) {lean="none: Mathlib has no triangulations of polytopes"}
Each polytope $P$ in $\mathbb{R}^n$ with interior points has a cut into simplices, the convex hulls of $n + 1$ affinely independent points.
:::

::: proof
We use induction on $n$; for $n = 1$, $P$ is a segment. Let $n \ge 2$ and $z \in \operatorname{int} P$. By induction each facet $F$ has a cut into simplices of dimension $n - 1$ in its affine hull. For such a simplex $S \subseteq F$, the set $\operatorname{conv}(\{z\} \cup S)$ is a simplex, since $z$ is not in the hyperplane of $F$. These simplices cover $P$: for $x \in P$, $x \ne z$, the ray from $z$ through $x$ leaves $P$ at a point $y \in \partial P$, and $y$ lies on a facet by @thm:pltp-facets, so in some $S$, and $x \in [z, y]$. An interior point of $\operatorname{conv}(\{z\} \cup S)$ has the form $z + \lambda (s - z)$ with $0 < \lambda < 1$ and $s$ in the relative interior of $S$, which lies in the relative interior of $F$. All points of the ray before $y$ are interior points of $P$, so $s = y$ is the only boundary point of $P$ on the ray. If the point also lies inside the cone over $S' \subseteq F'$, then $s$ is in the relative interior of $S'$. For $F' = F$ this contradicts the cut of $F$. For $F' \ne F$, the face $F \cap F'$ of $F$ misses the relative interior of $F$ by @prop:pltp-faces, a contradiction.
:::

## The Euler characteristic

::: corollary cor:vltn-euler (The Euler characteristic) {lean="none: Mathlib has no Euler characteristic of unions of convex sets"}
There is exactly one valuation $\chi$ on $\mathcal{U}^n$ with $\chi(K) = 1$ for each convex body $K$ and $\chi(\emptyset) = 0$. For convex bodies $K_1, \dots, K_m$,
$$ \chi(K_1 \cup \dots \cup K_m) = \sum_{\emptyset \ne I, \ K_I \ne \emptyset} (-1)^{|I| - 1} . $$ {#eq:vltn-nerve}
:::

::: proof
Apply @thm:vltn-groemer to the constant valuation $1$.
:::

The number $\chi(A)$ is the **Euler characteristic** of $A$. By @eq:vltn-nerve it does not depend on the space around $A$: a union of convex bodies in a hyperplane has the same $\chi$ in the hyperplane and in $\mathbb{R}^n$. Three discs that meet two by two, with no common point, enclose a hole, and $\chi = 3 - 3 + 0 = 0$, as in @fig:vltn-euler.

::: figure fig:vltn-euler {fig=g26-vltn-euler width=0.85}
(a) Three discs $D_1, D_2, D_3$ that meet two by two, with no point in all three: $\chi = 3 - 3 = 0$. (b) The sweep of @prop:vltn-sweep: the number of pieces of the section by the line $x_2 = t$, and the jumps of this number from $t$ to just above $t$.
:::

::: proposition prop:vltn-sweep (The sweep formula) {lean="none: Mathlib has no Euler characteristic of unions of convex sets"}
Let $A \in \mathcal{U}^n$, $n \ge 1$, let $E_t = \{x : x_n = t\}$ and $f(t) = \chi(A \cap E_t)$. Then $f(t+) = \lim_{s \downarrow t} f(s)$ exists, it differs from $f(t)$ for finitely many $t$, and
$$ \chi(A) = \sum_{t \in \mathbb{R}} \big( f(t) - f(t+) \big) . $$ {#eq:vltn-sweep}
:::

::: proof
Let $A = K_1 \cup \dots \cup K_m$. The sections $K_i \cap E_t$ are convex bodies or empty, and their union is $A \cap E_t$. By @eq:vltn-nerve, $f(t) = \sum_I (-1)^{|I| - 1} g_I(t)$, where $g_I(t) = 1$ if $K_I \cap E_t \ne \emptyset$ and $0$ otherwise. For a nonempty $K_I$ the values of $x_n$ on $K_I$ form an interval $[a, b]$, and $g_I$ is its indicator. Then $g_I(t) - g_I(t+)$ is $1$ for $t = b$ and $0$ for all other $t$. So $f$ is a finite sum of such indicators, and summing over $I$ gives @eq:vltn-sweep.
:::

For a polytope $P$ of dimension $n \ge 1$, the boundary $\partial P$ is the union of the facets, so $\partial P \in \mathcal{U}^n$, and $\chi(\partial P) = 1 - (-1)^n$. For $n = 1$, $\partial P$ is two points. For $n \ge 2$, choose the coordinates so that $x_n$ takes the values $[a, b]$ on $P$. For $a < t < b$ the plane $E_t$ meets the interior of $P$, so $\partial P \cap E_t$ is the boundary of $P \cap E_t$ in $E_t$, and $f(t) = 1 - (-1)^{n-1}$ by induction. At $t = a$ and $t = b$ the section is a face, with $f = 1$. So @eq:vltn-sweep gives $\chi(\partial P) = (1 - (1 - (-1)^{n-1})) + 1 = 1 - (-1)^n$.

This gives a second proof of Euler's relation @thm:fltc-euler. The relative interiors of the faces of $P$ cut $P$ into disjoint parts by @prop:pltp-faces, so $\mathbf{1}_P = \sum_F \mathbf{1}_{\operatorname{relint} F}$. Extend $\chi$ to the linear map $\varphi$ of the proof of @thm:vltn-groemer. A face of dimension $k$ has $\varphi(\mathbf{1}_{\operatorname{relint} F}) = \chi(F) - \chi(\partial F) = (-1)^k$, with $\partial F$ taken in the affine hull of $F$. So $1 = \chi(P) = \sum_{k=0}^n (-1)^k f_k$, where $f_k$ is the number of faces of dimension $k$ and $f_n = 1$.

::: check chk:vltn-valuations

1. Find $\chi$ of the union of the four edges of a square, with @eq:vltn-nerve.
2. Let $\mu(K) = \operatorname{vol}(K)^2$. Is $\mu$ a valuation? Test it with two unit squares with a common edge.
3. In the proof of @lem:vltn-indicator, why can no $K_i \cap Q_k$ become empty?
:::
