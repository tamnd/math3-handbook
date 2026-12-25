---
title: The theorem
---

This section proves the theorem that computes the group of a union from the groups of the pieces, and applies it to wedges. The figure eight is the first test, and @fig:svk-cover shows the two open sets that we use for it.

::: figure fig:svk-cover {fig=g5-svk-cover width=0.9}
The figure eight as the union of two open sets. (a) The set $U$ is the left circle with an open arc of the right circle; it retracts onto the left circle. (b) The set $V$ is the right circle with an open arc of the left circle. (c) The intersection $U \cap V$ is a cross of four open arcs at $x_0$, which is contractible.
:::

## The statement

Let $X$ be the union of open sets $U_\alpha$, $\alpha \in A$, each of which contains the basepoint $x_0$. Write $\pi_1(U)$ for $\pi_1(U, x_0)$. The inclusion $U_\alpha \to X$ induces a homomorphism $j_\alpha \colon \pi_1(U_\alpha) \to \pi_1(X)$ (@def:fgrp-induced), and the inclusion $U_\alpha \cap U_\beta \to U_\alpha$ induces $i_{\alpha\beta} \colon \pi_1(U_\alpha \cap U_\beta) \to \pi_1(U_\alpha)$. By @thm:svk-free-product-universal the $j_\alpha$ give one homomorphism
$$ \Phi \colon \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \to \pi_1(X) . $$
For $\omega \in \pi_1(U_\alpha \cap U_\beta)$, the loop that represents $\omega$ gives the same class in $X$ whether we view it in $U_\alpha$ or in $U_\beta$. So $j_\alpha i_{\alpha\beta} = j_\beta i_{\beta\alpha}$, and $\Phi$ kills each element $i_{\alpha\beta}(\omega)\, i_{\beta\alpha}(\omega)^{-1}$.

::: theorem thm:svk-van-kampen (Seifert and van Kampen) {lean="none: Mathlib has no theorem of Seifert and van Kampen"}
Let $X$ be the union of open sets $U_\alpha$ that are path-connected and contain $x_0$.

1. If each $U_\alpha \cap U_\beta$ is path-connected, then $\Phi$ is onto.
2. If also each $U_\alpha \cap U_\beta \cap U_\gamma$ is path-connected, then the kernel of $\Phi$ is the normal closure $N$ of the elements $i_{\alpha\beta}(\omega)\, i_{\beta\alpha}(\omega)^{-1}$ for all $\alpha$, $\beta$ and $\omega \in \pi_1(U_\alpha \cap U_\beta)$. So $\Phi$ induces an isomorphism $\bigl( \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \bigr) / N \cong \pi_1(X)$.

In particular, let $X = U \cup V$ with $U$, $V$ open, and with $U$, $V$ and $U \cap V$ path-connected and containing $x_0$. Then the inclusions induce an isomorphism
$$ \pi_1(U) \ast_{\pi_1(U \cap V)} \pi_1(V) \cong \pi_1(X) . $$
:::

The last sentence is the case of two sets: the triple intersections are $U$, $V$ or $U \cap V$, and the normal closure is the $N$ of @def:svk-amalgam, for the maps $i_{UV}$ and $i_{VU}$. So the **Seifert-van Kampen theorem** says two things. Each element of $\pi_1(X)$ is a product of classes of loops in the pieces. The only relations among such products are the obvious ones, which come from loops in the intersections.

## Onto, by the Lebesgue number

Part 1 says that each loop in $X$ is a product of loops in the pieces. The proof cuts the loop into short pieces, as in @fig:svk-factorization.

::: figure fig:svk-factorization {fig=g5-svk-factorization width=0.9}
A loop $f$ at $x_0$ in $U \cup V$, cut at the points $f(s_1)$, $f(s_2)$ and $f(s_3)$ into four pieces, each in $U$ or in $V$. The dashed paths $g_i$ run in $U \cap V$ from $x_0$ to $f(s_i)$. Each piece, with a dashed path at each end, is a loop at $x_0$ in one set.
:::

::: proof
We prove part 1. Let $f$ be a loop at $x_0$ in $X$. The sets $f^{-1}(U_\alpha)$ form an open cover of the compact interval $I$. By the Lebesgue number lemma (@thm:cpt-lebesgue-number) there is a partition $0 = s_0 < s_1 < \dots < s_m = 1$ such that each $f([s_{i-1}, s_i])$ lies in one set, which we call $U_i$. Let $f_i$ be the path $f$ on $[s_{i-1}, s_i]$, scaled to the domain $I$. Then $f$ is a reparametrization of $f_1 \cdot f_2 \cdots f_m$, so the two loops are homotopic, as in Section 2.2.

The point $f(s_i)$ lies in $U_i \cap U_{i+1}$, which is path-connected and contains $x_0$. So for $0 < i < m$ there is a path $g_i$ in $U_i \cap U_{i+1}$ from $x_0$ to $f(s_i)$, as in @fig:svk-factorization. Let $g_0$ and $g_m$ be the constant path at $x_0$. Insert $\bar{g}_i \cdot g_i$, which is homotopic to the constant path, at each point $f(s_i)$:
$$ f \simeq (g_0 \cdot f_1 \cdot \bar{g}_1) \cdot (g_1 \cdot f_2 \cdot \bar{g}_2) \cdots (g_{m-1} \cdot f_m \cdot \bar{g}_m) . $$
The $i$th factor $h_i = g_{i-1} \cdot f_i \cdot \bar{g}_i$ is a loop at $x_0$ in $U_i$. So $[f] = j_{U_1}[h_1] \cdots j_{U_m}[h_m]$ lies in the image of $\Phi$.
:::

## The kernel, by a grid

Part 2 says that each relation among loops in the pieces comes from the intersections. A relation is a homotopy, so the proof cuts a homotopy into small pieces, as part 1 cut a loop. A *factorization* of a class $[f] \in \pi_1(X)$ is a formal product $[h_1] \cdots [h_k]$, where each $h_i$ is a loop at $x_0$ in some $U_{\alpha_i}$, $[h_i] \in \pi_1(U_{\alpha_i})$ is its class there, and $h_1 \cdots h_k \simeq f$ in $X$. So a factorization is a word in the free product whose image under $\Phi$ is $[f]$. Call two factorizations *equivalent* when one passes to the other by a finite sequence of two moves and their inverses:

(a) replace two adjacent terms $[h_i][h_{i+1}]$ with $[h_i \cdot h_{i+1}]$, when both lie in the same $\pi_1(U_\alpha)$;

(b) view a term $[h_i] \in \pi_1(U_\alpha)$ as an element of $\pi_1(U_\beta)$, when the loop $h_i$ lies in $U_\alpha \cap U_\beta$.

Move (a) does not change the element of the free product. Move (b) does not change its image in the quotient $Q = \bigl( \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \bigr) / N$, since it replaces $i_{\alpha\beta}(\omega)$ with $i_{\beta\alpha}(\omega)$, where $\omega$ is the class of $h_i$ in $\pi_1(U_\alpha \cap U_\beta)$. So equivalent factorizations have the same image in $Q$. The heart of the proof is the claim that any two factorizations of one class are equivalent. Part 2 follows from it. If $\Phi(w) = 1$ for a word $w$, then $w$ and the empty word are two factorizations of the trivial class, so they have the same image in $Q$. That is, $w \in N$. The proof of the claim has four steps.

1. Cut the homotopy into small rectangles by the Lebesgue number, each mapped into one set $U_\alpha$. Shift the rows so that each corner lies in at most three rectangles (@fig:svk-homotopy-grid).
2. Join $x_0$ to the image of each corner by a path in the intersection of the sets of the rectangles at that corner.
3. Walk from the bottom edge of the square to the top edge, one rectangle at a time, and attach a factorization to each walk.
4. Check that a step across one rectangle changes the factorization only by the moves, and that the first and last factorizations are equivalent to the two given ones.

::: figure fig:svk-homotopy-grid {fig=g5-svk-homotopy-grid width=0.85}
The square $I \times I$ of a homotopy $F$, cut into rectangles with the rows shifted like bricks, so that each corner lies in at most three rectangles. The first nine rectangles are shaded. The thick path $\gamma_9$ runs from the left edge to the right edge and separates them from the rest. Pushing $\gamma_9$ across the rectangle $R_{10}$ gives $\gamma_{10}$.
:::

::: proof
We prove the claim. Let $[h_1] \cdots [h_k]$ and $[h'_1] \cdots [h'_l]$ be two factorizations of $[f]$. Then there is a homotopy of paths $F \colon I \times I \to X$ from $h_1 \cdots h_k$ to $h'_1 \cdots h'_l$, with $F(0, t) = F(1, t) = x_0$ for all $t$.

Step 1. The sets $F^{-1}(U_\alpha)$ form an open cover of the compact square. Let $\delta > 0$ be a Lebesgue number of this cover (@thm:cpt-lebesgue-number), so that each subset of diameter less than $\delta$ maps into one set. Take partitions $0 = s_0 < \dots < s_m = 1$ and $0 = t_0 < \dots < t_n = 1$ with steps less than $\delta / 4$, with $n$ odd, and with the breakpoints of the two products among the $s_i$. In the rows $2, 4, \dots, n - 1$ move each inner vertical edge to the right by less than a quarter of the smallest step, as in @fig:svk-homotopy-grid. The bottom and top rows do not move. Each rectangle now has diameter less than $\delta$, so it maps into one set, and each corner lies in at most three rectangles. Number the rectangles $R_1, \dots, R_{mn}$ row by row, from left to right in each row, starting at the bottom. Let $U_r$ be a set that contains $F(R_r)$.

Step 2. Call the corners of the rectangles vertices. For each vertex $v$ with $F(v) = x_0$ let $g_v$ be the constant path. For each other vertex $v$ pick a path $g_v$ from $x_0$ to $F(v)$ that lies in the intersection of the sets $U_r$ of the rectangles that contain $v$. That intersection has at most three sets, so it is path-connected. For a vertex $v$ on the bottom edge we ask more. It lies in one or two rectangles and in the domain of one factor $h_i$, and we take $g_v$ in the intersection of their sets and $U_{\alpha_i}$. This is an intersection of at most three sets, so the path exists. We do the same for the top edge and the factors $h'_i$.

Step 3. For $0 \le r \le mn$ let $\gamma_r$ be the path along the edges of the rectangles from the left edge of the square to the right edge that separates $R_1, \dots, R_r$ from the other rectangles. So $\gamma_0$ is the bottom edge and $\gamma_{mn}$ is the top edge. The map $F$ sends the left and right edges to $x_0$, so $F \gamma_r$ is a loop at $x_0$. It runs along a sequence of edges of rectangles. At each vertex $v$ on the way, insert $\bar{g}_v \cdot g_v$. This writes $F \gamma_r$, up to homotopy, as a product of loops $g_v \cdot F e \cdot \bar{g}_w$, one for each edge $e$ from $v$ to $w$. Each such loop lies in the set of each rectangle that has $e$ as an edge, by the choice of the paths $g$. Pick one of these sets for each edge. This gives a factorization of $[F \gamma_r]$. Also $[F \gamma_r] = [f]$. In the convex square, $\gamma_r$ is homotopic rel ends to the path that runs down the left edge, along $\gamma_0$, and up the right edge. The map $F$ sends the two vertical segments to $x_0$, so $F \gamma_r \simeq F \gamma_0 = h_1 \cdots h_k \simeq f$. A different choice of sets gives an equivalent factorization, by move (b).

Step 4. The paths $\gamma_r$ and $\gamma_{r+1}$ agree except along the edges of $R_{r+1}$. Use $U_{r+1}$ as the set for each edge of $\gamma_r$ and of $\gamma_{r+1}$ in $R_{r+1}$. By move (a), the terms of these edges combine into one term for each path. The two combined loops are homotopic in $U_{r+1}$, by $F$ restricted to $R_{r+1}$, so the two terms are equal in $\pi_1(U_{r+1})$. Hence the factorizations of $\gamma_r$ and $\gamma_{r+1}$ are equivalent.

On the bottom edge the vertices in the domain of $h_i$ have their paths in $U_{\alpha_i}$. So the terms of the edges in that domain lie in $U_{\alpha_i}$, and move (b) views them there. By move (a) they combine to the class of $g_v \cdot h_i \cdot \bar{g}_w$, where $v$ and $w$ are the ends of the domain of $h_i$. These are breakpoints, so $F(v) = F(w) = x_0$ and $g_v$, $g_w$ are constant. So the factorization of $\gamma_0$ is equivalent to $[h_1] \cdots [h_k]$. In the same way the factorization of $\gamma_{mn}$ is equivalent to $[h'_1] \cdots [h'_l]$. By step 4, all the factorizations in between are equivalent, and the claim follows.
:::

## Wedges

The first use is the wedge of spaces (@def:spq-wedge). Let $X_\alpha$ be spaces with points $x_\alpha$, and suppose that each $x_\alpha$ has an open neighbourhood $W_\alpha$ in $X_\alpha$ with a deformation retraction onto $x_\alpha$. For example, an open arc of a circle round a point, or an open ball in a sphere, has this property.

::: proposition prop:svk-wedge (The group of a wedge) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
Let each $X_\alpha$ be path-connected, with a neighbourhood $W_\alpha$ of $x_\alpha$ as above. Then the inclusions $X_\alpha \to \bigvee_\beta X_\beta$ induce an isomorphism
$$ \mathop{\ast}_{\alpha} \pi_1(X_\alpha, x_\alpha) \cong \pi_1 \Bigl( \bigvee_\beta X_\beta, x_0 \Bigr) , $$
where $x_0$ is the point of the wedge that comes from the $x_\alpha$.
:::

::: proof
Let $U_\alpha$ be the image in the wedge of $X_\alpha$ and of the $W_\beta$ for $\beta \neq \alpha$. Its preimage in the disjoint union is $X_\alpha \sqcup \bigsqcup_{\beta \neq \alpha} W_\beta$, which is open, so $U_\alpha$ is open. The deformation retractions of the $W_\beta$, with the identity on $X_\alpha$, form a homotopy on the disjoint union that respects the gluing. The restriction of a quotient map to an open saturated set is a quotient map onto its image, as in @ex:htpy-punctured-torus. So by @cor:htpy-quotient-homotopy the homotopy passes to the wedge, as a deformation retraction of $U_\alpha$ onto $X_\alpha$. So $U_\alpha$ is path-connected, and the inclusion induces an isomorphism $\pi_1(X_\alpha) \cong \pi_1(U_\alpha)$ (@lem:htpy-deformation-equivalence, @thm:fgrp-homotopy-invariance). For $\alpha \neq \beta$ the intersection $U_\alpha \cap U_\beta$, and each triple intersection of distinct sets, is the wedge of the $W_\gamma$. It retracts onto $x_0$ in the same way, so it is path-connected with the trivial group. Now @thm:svk-van-kampen applies, and $N$ is trivial.
:::

The wedge of circles indexed by a set $J$ has the open arcs round the basepoint as the neighbourhoods $W_j$. Each circle has the group $\mathbb{Z}$, generated by the loop that runs once round (@thm:fgrp-circle). By @ex:svk-free-group, the free product of copies of $\mathbb{Z}$ is a free group.

::: example ex:svk-figure-eight (The figure eight)
The group $\pi_1(S^1 \vee S^1, x_0)$ is the free group on $[a]$ and $[b]$. The reduced words $a b$ and $b a$ differ, so $[a][b] \neq [b][a]$, and the loops $a \cdot b$ and $b \cdot a$ of @fig:svk-opening are not homotopic. This answers the question of @sec:svk-examples. The proof of @prop:svk-wedge uses the sets $U$ and $V$ of @fig:svk-cover. The theta graph $\Theta$ and the torus minus a point have the homotopy type of the figure eight (@prop:htpy-theta, @ex:htpy-punctured-torus), so they have the same group $F_2$ (@thm:fgrp-homotopy-invariance). The plane minus the points $p = (-1, 0)$ and $q = (1, 0)$ is the union of $U = \{ x < \tfrac12 \} \setminus \{ p \}$ and $V = \{ x > -\tfrac12 \} \setminus \{ q \}$. Each is a convex set minus one point, and it retracts along the rays from that point onto a small circle round it, so its group is $\mathbb{Z}$. The intersection is a strip, which is convex. So the case of two sets gives the group $\mathbb{Z} \ast \mathbb{Z} = F_2$ again. F6 Section 5.3 stated this result for the figure eight.
:::

More generally, the wedge of $n$ circles has the group $F_n$. Since $F_n$ has the abelianization $\mathbb{Z}^n$, the wedges of $n$ circles for different $n$ have different homotopy types.

The hypotheses of the theorem are needed. The circle is the union of two open arcs $U$ and $V$, each contractible, whose intersection has two path components. If the theorem applied, $\pi_1(S^1)$ would be trivial, but it is $\mathbb{Z}$. @exr:svk-arcs-circle looks at this case, and the link section at the end of the chapter explains how to repair it with more basepoints.

::: check chk:svk-theorem
1. Let $X = S^2$ be the union of $U = S^2 \setminus \{ N \}$ and $V = S^2 \setminus \{ S \}$, where $N$ and $S$ are the poles. What does @thm:svk-van-kampen give for $\pi_1(S^2)$?
2. Let $X = S^1 \vee S^1 \vee S^1$ with the loops $a$, $b$, $c$. Is the loop $a \cdot b \cdot \bar{a} \cdot \bar{b} \cdot c$ nullhomotopic?
3. In the proof of part 1, why can the path $g_i$ not be taken in $U_i$ only?
:::
