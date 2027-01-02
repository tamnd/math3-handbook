---
title: The theorem of Leray and Hirsch
---

The cohomology of a product $B \times F$ is often the tensor product of the cohomology of the factors. A fibre bundle is a product only over small open sets. The theorem of Leray and Hirsch says that the cohomology still splits in the same way. It needs global classes of the total space that restrict to a basis on each fibre. In this section $R$ is a commutative ring with $1$, and cohomology has coefficients in $R$.

Section 1.7 defines a *fibre bundle* with fibre $F$: a map $p \colon E \to B$ such that each point of $B$ has an open neighbourhood $U$ and a homeomorphism $p^{-1}(U) \to U \times F$ over $U$. We need the same notion for pairs.

::: definition def:swhc-pair (Pairs of fibre bundles) {lean="none: Mathlib has FiberBundle, but no singular cohomology for the pairs that this section uses"}
Let $F' \subseteq F$ be an open subset, possibly empty. A *fibre bundle pair* with fibre $(F, F')$ over $B$ is a map $p \colon E \to B$ with an open subset $E' \subseteq E$ and the following property. Each point of $B$ has an open neighbourhood $U$ and a homeomorphism $p^{-1}(U) \to U \times F$ over $U$ that maps $E' \cap p^{-1}(U)$ onto $U \times F'$. For $S \subseteq B$ we write $E_S = p^{-1}(S)$, $E'_S = E' \cap E_S$, and $E_b$ and $E'_b$ for a point $b$.
:::

For a map $g \colon X \to B$, the *pullback* $g^* E = \{ (x, e) \in X \times E : g(x) = p(e) \}$ with the open subset $g^* E' = g^* E \cap (X \times E')$ is a fibre bundle pair with the same fibre. A trivialization $h$ over $U$ gives the trivialization $(x, e) \mapsto (x, \mathrm{pr}_F h(e))$ over $g^{-1}(U)$. The map $\tilde{g}(x, e) = e$ sends the fibre over $x$ homeomorphically onto the fibre over $g(x)$. For maps $Y \xrightarrow{g'} X \xrightarrow{g} B$ the bundle $g'^* g^* E$ is $(g g')^* E$, up to the homeomorphism $(y, (x, e)) \mapsto (y, e)$ over $Y$, which commutes with the maps to $E$. For a pair $(P, Q)$ we write $(P, Q) \times (F, F') = (P \times F, \, Q \times F \cup P \times F')$.

## Homotopy invariance

The proof of @thm:clsp-homotopy uses linear maps only in a few places. With fibrewise homeomorphisms in their place it proves the same result for fibre bundles.

::: lemma lem:swhc-fibre-homotopy (Homotopy invariance of fibre bundles) {lean="none: Mathlib has FiberBundle and ContinuousMap.Homotopy, but not this theorem"}
Let $(E, E')$ be a fibre bundle pair with fibre $(F, F')$.

1. If $E$ lies over $X \times I$ with $X$ paracompact and Hausdorff, there is a homeomorphism $E \to \pi^* E_{X \times 0}$ over $X \times I$ that maps $E'$ onto $\pi^* E'_{X \times 0}$ and is the identity over $X \times \{ 0 \}$. Here $\pi(x, t) = (x, 0)$.
2. If $g_0, g_1 \colon X \to B$ are homotopic, with $X$ paracompact and Hausdorff, then $g_0^* E$ and $g_1^* E$ are homeomorphic over $X$, by a map that respects the open subsets.
3. If $X$ is paracompact and Hausdorff, $E$ lies over $X$ and $f \colon X \to X$ is homotopic to $\mathrm{id}_X$, then $\tilde{f} \colon (f^* E, f^* E') \to (E, E')$ is a homotopy equivalence of pairs.
4. If $g \colon X \to Y$ is a homotopy equivalence of paracompact Hausdorff spaces and $E$ lies over $Y$, then $\tilde{g} \colon (g^* E, g^* E') \to (E, E')$ induces isomorphisms on homology and on cohomology, with all coefficients.
5. If $E$ lies over a contractible paracompact Hausdorff space $X$, then $(E, E') \cong X \times (F, F')$ over $X$.
:::

::: proof
*Part 1.* Follow the proof of @thm:clsp-homotopy, with trivializations that are homeomorphisms $(E_U, E'_U) \to U \times (F, F')$ over $U$. In step 1 the two trivializations satisfy $h_1 h_2^{-1}(x, c, y) = (x, c, g(x, y))$, where $g \colon X \times F \to F$ is continuous and each $g(x, \cdot)$ is a homeomorphism of $F$ onto $F$ that maps $F'$ onto $F'$. Put $h_2'(e) = (x, t, g(x, y))$ if $h_2(e) = (x, t, y)$. Its inverse is $(x, t, y) \mapsto h_2^{-1}(x, t, g'(x, y))$, where $g'$ is the $F$ part of $h_2 h_1^{-1}$ over $X \times \{ c \}$. So $h_2'$ is a homeomorphism, and the rest of step 1 holds. Steps 2 and 3 use only trivializations. In step 4, define $u_i$ by the same formula. The same formula with $f_i$ and $f_{i-1}$ exchanged gives a continuous inverse, so $u_i$ is a homeomorphism. It maps the open subsets onto each other, since $\Psi$ does. Step 5 needs no change, and step 6 is not used.

*Part 2.* Let $H \colon X \times I \to B$ be a homotopy. Part 1 gives a homeomorphism of pairs $H^* E \cong \pi^* (g_0^* E)$ over $X \times I$. Over $X \times \{ 1 \}$ it is a homeomorphism $g_1^* E \cong g_0^* E$.

*Part 3.* Let $H \colon X \times I \to X$ be a homotopy from $f$ to $\mathrm{id}_X$. Part 1 gives a homeomorphism of pairs $\Theta \colon \pi^* (f^* E) \to H^* E$ over $X \times I$, the identity over $X \times \{ 0 \}$. Here $\pi^* (f^* E) = f^* E \times I$. Let $\tilde{H} \colon H^* E \to E$ be the map of the pullback. Then $\tilde{H} \Theta \colon f^* E \times I \to E$ is a homotopy of maps of pairs. At $t = 0$ it is $\tilde{f}$. At $t = 1$ it is $\Theta_1 \colon f^* E \to H_1^* E = E$, a homeomorphism of pairs. So $\tilde{f}$ is homotopic to a homeomorphism of pairs, and it is a homotopy equivalence of pairs.

*Part 4.* Let $g' \colon Y \to X$ be a homotopy inverse. Put $E_0 = E$, $E_1 = g^* E_0$, $E_2 = g'^* E_1$ and $E_3 = g^* E_2$, with the maps $E_3 \xrightarrow{\alpha} E_2 \xrightarrow{\beta} E_1 \xrightarrow{\kappa} E_0$ of the pullbacks. The composite $\kappa \beta$ is the map $(g g')^* E \to E$, and $g g' \simeq \mathrm{id}_Y$. So $\kappa \beta$ induces isomorphisms by part 3, and so does $\beta \alpha$ in the same way. Then $\beta_*$ is onto and injective, so $\beta_*$ is an isomorphism, and $\kappa_* = (\kappa \beta)_* \beta_*^{-1}$ is one too. The same holds for cohomology. The map $\kappa$ is $\tilde{g}$.

*Part 5.* Let $c$ be a constant map with value $x_0$, homotopic to $\mathrm{id}_X$. By part 2, $E = \mathrm{id}^* E$ is homeomorphic to $c^* E = X \times E_{x_0}$ as pairs over $X$. A trivialization near $x_0$ gives $(E_{x_0}, E'_{x_0}) \cong (F, F')$.
:::

## Two lemmas on homology

::: lemma lem:swhc-compact-support (Homology of an increasing union) {lean="none: the statement uses singular homology, which Mathlib does not have"}
Let $Y_1 \subseteq Y_2 \subseteq \cdots$ be subspaces of $Y$ such that each compact subset of $Y$ lies in some $Y_m$, and let $A \subseteq Y$ with $A_m = A \cap Y_m$. Let $G$ be an abelian group. Each class in $H_i(Y, A; G)$ comes from some $H_i(Y_m, A_m; G)$. A class of $H_i(Y_m, A_m; G)$ that goes to $0$ in $H_i(Y, A; G)$ goes to $0$ in some $H_i(Y_{m'}, A_{m'}; G)$. So if the maps $H_i(Y_m, A_m; G) \to H_i(Y_{m+1}, A_{m+1}; G)$ are isomorphisms for $m \geq m_0$, then $H_i(Y_{m_0}, A_{m_0}; G) \to H_i(Y, A; G)$ is an isomorphism.
:::

::: proof
A chain is a finite sum of singular simplices, and the union of their images is compact. So each chain of $Y$ is a chain of some $Y_m$. A simplex in $A$ and in $Y_m$ lies in $A_m$. Let $z$ be a relative cycle of $(Y, A)$. It is a chain of some $Y_m$, and $\partial z$ is a chain of $A_m$, so $z$ is a relative cycle of $(Y_m, A_m)$. Next let $z$ be a relative cycle of $(Y_m, A_m)$ with $z = \partial c + a$ for chains $c$ of $Y$ and $a$ of $A$. Then $c$ and $a$ are chains of some $Y_{m'}$ with $m' \geq m$, and $z$ is a boundary in $(Y_{m'}, A_{m'})$.
:::

::: lemma lem:swhc-suspension (Suspension of a pair) {lean="none: the statement uses singular homology, which Mathlib does not have"}
Let $(Y, Y')$ be a pair of spaces and $G$ an abelian group. Then $H_i((I, \partial I) \times (Y, Y'); G) \cong H_{i-1}(Y, Y'; G)$ for all $i$. So $H_i((D^n, S^{n-1}) \times (Y, Y'); G) \cong H_{i-n}(Y, Y'; G)$, and this group is $0$ for $i < n$.
:::

::: proof
Omit $G$. Let $X = I \times Y$, $A = \partial I \times Y \cup I \times Y'$ and $C = I \times Y'$. The triple $(X, A, C)$ has the exact sequence $H_i(A, C) \to H_i(X, C) \to H_i(X, A) \to H_{i-1}(A, C) \to H_{i-1}(X, C)$ of @prop:exc-pair-sequence. The projection gives $H_i(X, C) \cong H_i(Y, Y')$, since $I$ is contractible.

Let $Z = [\tfrac13, \tfrac23] \times Y'$. The points of $A$ with $0 < t < 1$ form the set $(0, 1) \times Y'$, which is open in $A$ and lies in $C$. So $Z$ is closed in $A$ and lies in the interior of $C$. By @thm:exc-excision, $H_i(A, C) \cong H_i(A \setminus Z, C \setminus Z)$. The pair $(A \setminus Z, C \setminus Z)$ is the disjoint union of two open pieces, one with $t < \tfrac13$ and one with $t > \tfrac23$. The map $(t, y) \mapsto ((1 - s) t, y)$ deforms the first piece onto $(\{ 0 \} \times Y, \{ 0 \} \times Y')$ inside itself, and the second piece deforms onto $t = 1$ in the same way. So $H_i(A, C) \cong H_i(Y, Y') \oplus H_i(Y, Y')$. The map to $H_i(X, C) \cong H_i(Y, Y')$ is $(u, v) \mapsto u + v$, since both inclusions $y \mapsto (0, y)$ and $y \mapsto (1, y)$ followed by the projection are the identity. It is onto, and its kernel is $\{ (u, -u) \} \cong H_i(Y, Y')$. Exactness now gives $H_i(X, A) \cong H_{i-1}(Y, Y')$.

The pair $(D^n, S^{n-1})$ is homeomorphic to $(I^n, \partial I^n)$, and $(I^n, \partial I^n) \times (Y, Y') = (I, \partial I) \times \big( (I^{n-1}, \partial I^{n-1}) \times (Y, Y') \big)$, since both sides have the subspace $\partial I^n \times Y \cup I^n \times Y'$. Induction over $n$ gives the rest.
:::

## The theorem

::: theorem thm:swhc-leray-hirsch (Leray-Hirsch theorem) {lean="none: Mathlib has FiberBundle, but no singular cohomology or cup product"}
Let $p \colon E \to B$ be a fibre bundle with fibre $F$ over a base $B$. Let $H^*(F; R)$ be a free $R$-module with a finite basis of homogeneous elements. Let $c_1, \dots, c_r \in H^*(E; R)$ be homogeneous of degrees $d_1, \dots, d_r$, and suppose that for each $b \in B$ their restrictions form a basis of $H^*(E_b; R)$. Then for each $i$ the map
$$ \Phi \colon \bigoplus_{j=1}^r H^{i - d_j}(B; R) \to H^i(E; R) , \qquad (b_j) \mapsto \sum_j p^* b_j \cup c_j $$ {#eq:swhc-leray-hirsch}
is an isomorphism. So $H^*(E; R)$ is a free module over $H^*(B; R)$ with the basis $c_1, \dots, c_r$.
:::

The **Leray-Hirsch theorem** is this statement. Here $H^m(B; R) = 0$ for $m < 0$, and $B$ need not be connected. The empty base is allowed, and then both sides are $0$. A base is a space as in @def:clsp-base. The proof uses the CW structure in steps 5 and 6 and the homotopy equivalence in step 7. Chapter 3 needs a form for pairs, with the cup product $H^p(E) \times H^q(E, E') \to H^{p+q}(E, E')$ of G5.

::: proposition prop:swhc-relative (Leray-Hirsch for pairs) {lean="none: Mathlib has FiberBundle, but no relative singular cohomology"}
Let $(E, E')$ be a fibre bundle pair with fibre $(F, F')$ over a base $B$. Let $H^*(F, F'; R)$ be free with a finite homogeneous basis. Let $c_1, \dots, c_r \in H^*(E, E'; R)$ be homogeneous of degrees $d_j$, with restrictions that form a basis of $H^*(E_b, E'_b; R)$ for each $b$. Then $(b_j) \mapsto \sum_j p^* b_j \cup c_j$ is an isomorphism $\bigoplus_j H^{i - d_j}(B; R) \to H^i(E, E'; R)$ for each $i$.
:::

@thm:swhc-leray-hirsch is the case $E' = \emptyset$. Chapter 3 applies the proposition to the disc bundle $D(E)$ with the open subset $D(E)$ minus the zero section. This subset deforms onto the sphere bundle $S(E)$ along the rays, so the result also holds for $(D(E), S(E))$.

::: proof
*Plan.* We call the statement for a subspace $S \subseteq B$, with the bundle $(E_S, E'_S)$ and the classes $c_j$ restricted, the statement $\mathrm{LH}(S)$. We prove it for points, then for disjoint unions, and then cell by cell with exact sequences and the five lemma. Infinite complexes follow by compact supports, and a base by a homotopy equivalence. @fig:swhc-leray shows the two pieces of step 5.

*Notation.* For $S \subseteq B$ write $\Phi_S$ for the map of the statement over $S$. Let $S \subseteq T \subseteq B$ with $S$ open in $T$. Then $E_S$ and $E'_T$ are open in $E_T$. The relative cup product of G5 (@eq:cup-relative) gives $\Phi_{T, S} \colon \bigoplus_j H^{i - d_j}(T, S) \to H^i(E_T, E_S \cup E'_T)$, $(b_j) \mapsto \sum_j p^* b_j \cup c_j$. We write $\mathrm{LH}(T, S)$ if $\Phi_{T, S}$ is an isomorphism for all $i$. All maps between these groups below are restrictions or excisions, and $\Phi$ commutes with them by naturality of the cup product.

*Step 1: contractible pieces.* Let $S$ be contractible, paracompact and Hausdorff, and let $s_0 \in S$. By part 5 of @lem:swhc-fibre-homotopy, $(E_S, E'_S) \cong S \times (F, F')$, so the inclusion $(E_{s_0}, E'_{s_0}) \to (E_S, E'_S)$ induces isomorphisms. Also $H^*(S) = R$ in degree $0$, with the generator $1$. In degree $i$ the source of $\Phi_S$ is the free module on the indices $j$ with $d_j = i$, and $\Phi_S$ sends $(\lambda_j)$ to $\sum \lambda_j c_j$. After restriction to $E_{s_0}$ this is the basis of the fibre. So $\mathrm{LH}(S)$ holds.

*Step 2: disjoint unions.* Let $S$ be the union of disjoint open subsets $S_\lambda$. Each singular simplex lies in one $S_\lambda$, so $C^*(S) = \prod_\lambda C^*(S_\lambda)$ and $H^*(S) = \prod_\lambda H^*(S_\lambda)$. The same holds for $E_S$, with the open subsets $E_{S_\lambda}$, and for pairs. A product of modules commutes with the finite sum over $j$. So $\mathrm{LH}(S)$ holds if $\mathrm{LH}(S_\lambda)$ holds for each $\lambda$, and the same holds for $\mathrm{LH}(T, S)$ with $T = \bigsqcup T_\lambda$ and $S \cap T_\lambda$ open in $T_\lambda$.

*Step 3: exact sequences.* Let $S$ be open in $T$. If two of $\mathrm{LH}(T, S)$, $\mathrm{LH}(T)$ and $\mathrm{LH}(S)$ hold, then the third holds. The base gives the exact sequence of the pair $(T, S)$, summed over $j$ with the shifts $d_j$. The total space gives the exact sequence of the triple $(E_T, E_S \cup E'_T, E'_T)$. Its third term is $H^i(E_S \cup E'_T, E'_T)$. The set $Z = E'_T \setminus E_S$ is closed in $E_S \cup E'_T$ and lies in the open set $E'_T$. So excision (part 3 of @thm:coh-cohomology-axioms) gives $H^i(E_S \cup E'_T, E'_T) \cong H^i(E_S, E'_S)$. The maps $\Phi_{T, S}$, $\Phi_T$ and $\Phi_S$ connect the two sequences. The squares with restrictions commute. For the square with $\delta$, take a cocycle $\beta$ of $S$ and extend it by $0$ to a cochain $\tilde\beta$ of $T$. Also take a cocycle $\gamma$ of $E_T$ that is $0$ on $E'_T$ and represents $c_j$. On the chains that are sums of simplices in $E_S$ or in $E'_T$, the cochain $p^\# \tilde\beta \cup \gamma$ is a cocycle that is $0$ on $E'_T$. By @prop:exc-small-chains these chains compute $H^*(E_S \cup E'_T, E'_T)$, and the cocycle represents $\Phi_S [\beta]$. So $\delta \Phi_S [\beta]$ is the class of $\delta(p^\# \tilde\beta \cup \gamma) = p^\# \delta \tilde\beta \cup \gamma$, by @prop:cup-leibniz and $\delta \gamma = 0$. This class is $\Phi_{T, S}(\delta [\beta])$. Now @prop:exc-five-lemma gives the claim.

*Step 4: homotopy equivalences.* Let $g \colon X \to S$ be a homotopy equivalence of paracompact Hausdorff spaces. The classes $\tilde{g}^* c_j$ restrict to bases on the fibres of $g^* E$. The maps $g^*$ and $\tilde{g}^*$ are isomorphisms, by part 1 of @thm:coh-cohomology-axioms and part 4 of @lem:swhc-fibre-homotopy, and they commute with $\Phi$. So the statement holds over $X$ for $g^* E$ exactly if $\mathrm{LH}(S)$ holds.

*Step 5: finite dimension.* We prove by induction over $n \geq -1$ that the statement holds over each CW complex $X$ of dimension at most $n$. This is for all bundles and classes as in the hypothesis. For $n = -1$ the complex is empty, and for $n = 0$ it is discrete, so steps 1 and 2 apply. Let $n \geq 1$, and let $\Phi_\alpha \colon D^n \to X$ be the characteristic maps of the $n$-cells. Let
$$ U = X^{n-1} \cup \textstyle\bigcup_\alpha \Phi_\alpha(\{ \tfrac12 < |z| \leq 1 \}) , \qquad V = X \setminus X^{n-1} . $$
Both sets are open, since their preimages under all characteristic maps are open. The set $V$ is the disjoint union of the open $n$-cells, and $W = U \cap V$ is the disjoint union of the open annuli $A_\alpha = \Phi_\alpha(\{ \tfrac12 < |z| < 1 \})$.

Each open cell is homeomorphic to an open ball, which is contractible and metric. So $\mathrm{LH}(V)$ holds by steps 1 and 2. The map $z \mapsto \Phi_\alpha(\tfrac34 z)$ is a homotopy equivalence from $S^{n-1}$ to $A_\alpha$, and $S^{n-1}$ is a CW complex of dimension $n - 1$. So $\mathrm{LH}(A_\alpha)$ holds by the induction hypothesis and step 4, and $\mathrm{LH}(W)$ by step 2. Step 3 gives $\mathrm{LH}(V, W)$. The closed set $X^{n-1}$ lies in the open set $U$, and the closed set $E_{X^{n-1}}$ lies in the open set $E_U$. Excision of these sets turns $(X, U)$ into $(V, W)$, and $(E_X, E_U \cup E')$ into $(E_V, E_W \cup E'_V)$. So $\mathrm{LH}(X, U)$ holds.

It remains to prove $\mathrm{LH}(U)$, by step 3. For $m \geq 3$ let $N_m = X^{n-1} \cup \bigcup_\alpha \Phi_\alpha(\{ \tfrac12 + \tfrac1m \leq |z| \leq 1 \})$. It is closed in $X$, and $X$ is paracompact by @prop:clsp-cw-paracompact, so $N_m$ is paracompact. Indeed, for an open cover of $N_m$, extend each set to an open set of $X$, add $X \setminus N_m$, take a locally finite open refinement, and intersect it with $N_m$. Also $N_m$ has the quotient topology of $X^{n-1}$ and the closed annuli. The reason is that a subset of $N_m$ is closed in $X$ exactly if its preimages under all characteristic maps are closed. The maps $\Phi_\alpha(z) \mapsto \Phi_\alpha(((1 - s) + s / |z|) z)$, with the identity on $X^{n-1}$, form a deformation of $N_m$ onto $X^{n-1}$. They are continuous by @lem:htpy-quotient-product. So the inclusion $X^{n-1} \to N_m$ is a homotopy equivalence, and by part 4 of @lem:swhc-fibre-homotopy the inclusion $(E_{X^{n-1}}, E'_{X^{n-1}}) \to (E_{N_m}, E'_{N_m})$ induces isomorphisms on homology with coefficients in $\mathbb{Z}$.

Let $K$ be a compact subset of $E_U$. Then $p(K)$ is compact and closed in $X$, and it meets only finitely many cells by @thm:cw-compact-finite. For each such $n$-cell the compact set $\Phi_\alpha^{-1}(p(K))$ lies in $\{ |z| > \tfrac12 \}$, so it lies in $\{ |z| \geq \tfrac12 + \tfrac1m \}$ for some $m$. So $K$ lies in some $E_{N_m}$. By @lem:swhc-compact-support the inclusion $(E_{X^{n-1}}, E'_{X^{n-1}}) \to (E_U, E'_U)$ induces isomorphisms on homology. The singular chain groups are free, so by @cor:coh-quasi-iso it induces isomorphisms on cohomology with coefficients in $R$. The same holds for $X^{n-1} \to U$ itself. The induction hypothesis gives $\mathrm{LH}(X^{n-1})$, so $\mathrm{LH}(U)$ holds, and step 3 gives $\mathrm{LH}(X)$.

*Step 6: infinite dimension.* Let $X$ be a CW complex, and let $X^m$ be its skeleta. Take $U$ as in step 5 inside $X^{m+1}$, with $m + 1$ in place of $n$. Step 5 showed that $(E_{X^m}, E') \to (E_U, E')$ induces isomorphisms on homology, where $E'$ stands for the part of $E'$ over the same set. By excision $H_i(E_{X^{m+1}}, E_U \cup E') \cong H_i(E_V, E_W \cup E'_V)$. By part 5 of @lem:swhc-fibre-homotopy and step 2 this is a sum of groups $H_i((B^{m+1}, A) \times (F, F'))$, where $B^{m+1}$ is the open ball and $A$ is the open annulus. Excision of $S^m \times F$ turns this group into $H_i((D^{m+1}, D') \times (F, F'))$ with $D' = \{ \tfrac12 < |z| \leq 1 \}$. The inclusion $(D^{m+1}, S^m) \to (D^{m+1}, D')$ is a homotopy equivalence of pairs, with the inverse $\rho(z) = 2z$ for $|z| \leq \tfrac12$ and $\rho(z) = z / |z|$ otherwise, and the homotopies $(1 - s) z + s \rho(z)$. So the group is $H_i((D^{m+1}, S^m) \times (F, F'))$. By @lem:swhc-suspension it is $0$ for $i < m + 1$. Excision of $E' \setminus E_U$, which is closed in $E_U \cup E'$ and lies in the open set $E'$, gives $H_i(E_U \cup E', E') \cong H_i(E_U, E')$ as in step 3. The sequence of the triple $(E_{X^{m+1}}, E_U \cup E', E')$ now shows that $H_i(E_{X^m}, E') \to H_i(E_{X^{m+1}}, E')$ is an isomorphism for $i < m$.

Every compact subset of $E_X$ lies over a compact set of $X$, which lies in some $X^{m'}$ by @thm:cw-compact-finite. So by @lem:swhc-compact-support, $H_i(E_{X^m}, E') \to H_i(E_X, E')$ is an isomorphism for $i < m$. The sequence of @thm:coh-uct is natural, so the five lemma gives isomorphisms $H^i(E_X, E'; R) \to H^i(E_{X^m}, E'; R)$ for $i \leq m - 1$. The base gives the same by part 3 of @lem:cell-skeleta, @thm:coh-uct and the five lemma. Fix $i$ and take $m \geq i + 1$. Then $\Phi_X$ in degree $i$ is $\Phi_{X^m}$ in degree $i$ after these isomorphisms, and $\Phi_{X^m}$ is an isomorphism by step 5.

*Step 7: a base.* There is a homotopy equivalence $h \colon X \to B$ from a CW complex $X$. It is paracompact and Hausdorff by @prop:clsp-cw-paracompact. Step 6 gives the statement over $X$ for $h^* E$, and step 4 gives $\mathrm{LH}(B)$.
:::

::: figure fig:swhc-leray {fig=g11-swhc-leray width=0.97}
(a) A bundle over the disc $X = D^2$, with one cell in each dimension $0$, $1$ and $2$. The fibres are drawn as segments. (b) The two open pieces of step 5. The set $U$ is the boundary circle $X^1$ with an open collar, and it deforms onto $X^1$. The set $V$ is the open disc. They meet in the annulus $W$.
:::

The simplest case is a product. Take $E = X \times F$ and $c_j = \mathrm{pr}_F^* e_j$ for a basis $e_j$ of $H^*(F; R)$. The restriction of $c_j$ to each fibre is $e_j$. This gives a Künneth theorem.

::: corollary cor:swhc-kunneth (Products) {lean="none: Mathlib has no singular cohomology or cross product"}
Let $X$ be a base, and let $H^*(F; R)$ be free with a finite homogeneous basis $e_1, \dots, e_r$. Then each class of $H^*(X \times F; R)$ is $\sum_j \mathrm{pr}_X^* b_j \cup \mathrm{pr}_F^* e_j$ with unique $b_j \in H^*(X; R)$. For a field $R$ and a finite CW complex $F$ the hypothesis holds.
:::

::: proof
@thm:swhc-leray-hirsch applies to the trivial bundle $X \times F$. For a field the module $H^*(F; R)$ is free. It has finite rank, since by @thm:cell-cellular-singular and @thm:coh-uct each group is finite dimensional and it is $0$ above the dimension of $F$.
:::

::: check chk:swhc-leray-hirsch

1. Let $E = S^1 \times S^1 \to S^1$ be the projection, and $R = \mathbb{Z}$. Which classes $c_j$ satisfy the hypothesis? What does the theorem give for $H^1(E; \mathbb{Z})$?
2. Let $E \to S^1$ be the Möbius band with the zero section removed, so the fibre is $\mathbb{R} \setminus 0$. Show that no class of $H^0(E; \mathbb{Z}/2)$ restricts to the class of the fibre that is $1$ on one half and $0$ on the other half. Why does this not contradict the theorem?
3. Where in the proof is it used that the basis of $H^*(F; R)$ is finite?
:::
