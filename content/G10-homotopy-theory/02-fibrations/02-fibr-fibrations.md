---
title: Fibrations
---

A covering lifts homotopies from every space. Section 2.1 lifted paths along the Hopf map, piece by piece, over two open sets where the map looks like a product. This section turns the lifting into a definition, in a strong form for all spaces and in a weak form for cubes. Then it proves that every fibre bundle has the weak form.

## Two kinds of fibration

Let $p \colon E \to B$ be a map. For a homotopy $G \colon Y \times I \to B$ we write $g_t = G(\cdot, t)$. A **lift** of $G$ is a homotopy $\tilde{G} \colon Y \times I \to E$ with $p \circ \tilde{G} = G$. For $b \in B$ the **fibre** over $b$ is $F_b = p^{-1}(b)$.

::: definition def:fibr-hurewicz-fibration (Hurewicz fibration) {lean="none: Mathlib has no homotopy lifting property for a general map"}
Let $p \colon E \to B$ be a map and $Y$ a space. Suppose that for each homotopy $G \colon Y \times I \to B$ and each map $\tilde{g}_0 \colon Y \to E$ with $p \circ \tilde{g}_0 = g_0$ there is a lift $\tilde{G}$ of $G$ with $\tilde{G}(\cdot, 0) = \tilde{g}_0$. Then $p$ has the homotopy lifting property for $Y$. The map $p$ is a **Hurewicz fibration** if it has the homotopy lifting property for every space $Y$.
:::

::: definition def:fibr-serre-fibration (Serre fibration) {lean="none: Mathlib has no Serre fibrations"}
A map $p \colon E \to B$ is a **Serre fibration** if it has the homotopy lifting property for each cube $I^n$, $n \ge 0$. Here $I^0$ is a point.
:::

A Hurewicz fibration is a Serre fibration. The lift need not be unique, and the definitions do not ask for it. The property for $I^0$ says that each path in $B$ lifts to a path from each point over its start. Here are three first examples.

1. The projection $p \colon B \times F \to B$ is a Hurewicz fibration. For $\tilde{g}_0 = (g_0, k)$ the homotopy $\tilde{g}_t = (g_t, k)$ is a lift. Its fibres are the sets $\{ b \} \times F$.
2. A covering map is a Hurewicz fibration. This is @thm:covr-homotopy-lifting, which lifts homotopies from every space, and @exr:fibr-covering asks you to check the details.
3. The map $p \colon [0, 1] \to [0, 1]$ with $p(s) = 0$ for $s \le \frac12$ and $p(s) = 2 s - 1$ for $s \ge \frac12$ is not a Serre fibration. The path $t \mapsto t$ in $B$ has no lift that starts at $0 \in E$. For $t > 0$ a lift must take the value $(1 + t)/2$, the one point over $t$, and these values tend to $\frac12$, not to $0$.

In example 3 the fibres are $[0, \frac12]$ and points. We show in Section 2.5 that the fibres of a Serre fibration over one path component all have the same homotopy groups. So the lifting property is a strong condition.

## Lifting relative to a subspace

A lift is often given on part of the space already. For a pair $(X, A)$, a lift of $G \colon X \times I \to B$ on $X \times 0 \cup A \times I$ is a map defined there whose composite with $p$ is $G$. We want to extend it to a lift on $X \times I$. For the cubes the extension problem has the same shape as the absolute problem, by a homeomorphism of pairs.

Let $Q = [-1, 1]^k \times I$, with the sup norm $\| x \|$ on $\mathbb{R}^k$. Let $Q_0 = [-1, 1]^k \times 0$ be the bottom, $Q_1 = [-1, 1]^k \times 1$ the top, and $S = \{ \| x \| = 1 \} \times I$ the side of $Q$.

::: lemma lem:fibr-cube-pairs (Bottom and open box) {lean="none: Mathlib has no homeomorphism of this pair of cube subsets"}
For each $k \ge 0$ there is a homeomorphism $\Phi \colon Q \to Q$ with $\Phi(Q_0) = Q_0 \cup S$.
:::

::: proof
For $k = 0$ the side is empty and $\Phi = \mathrm{id}$. Let $k \ge 1$. First define $\varphi$ on the boundary $\partial Q = Q_0 \cup S \cup Q_1$:
$$ \varphi(x, t) = \begin{cases} (x/2, \, 1) & \text{on } Q_1 , \\ ((1 - t/2) x, \, 1) & \text{on } S , \\ (2x, \, 0) & \text{on } Q_0 \text{ with } \| x \| \le \frac12 , \\ (x / \| x \|, \, 2 \| x \| - 1) & \text{on } Q_0 \text{ with } \| x \| \ge \frac12 . \end{cases} $$
The lines agree where two of the sets meet. On $Q_1 \cap S$ both first lines give $(x/2, 1)$. On $S \cap Q_0$, where $\| x \| = 1$ and $t = 0$, the second and fourth lines give $(x, 1)$. At $\| x \| = \frac12$ the last two lines give $(2x, 0)$. So $\varphi$ is continuous by the pasting lemma (@thm:tmap-pasting). It maps $Q_1 \cup S$ onto $Q_1$: the points $(y, 1)$ with $\| y \| \le \frac12$ come from $Q_1$, and those with $\| y \| \ge \frac12$ come from $S$, with $t = 2 - 2 \| y \|$ and $x = y / \| y \|$. It maps $Q_0$ onto $Q_0 \cup S$ in the same way. The two images meet only in $\{ \| y \| = 1 \} \times 1$, which is the image of $S \cap Q_0$. So $\varphi$ is a continuous bijection of $\partial Q$, and a homeomorphism by @thm:tcpt-homeomorphism, with $\varphi(Q_0) = Q_0 \cup S$.

Now let $c = (0, \frac12)$, the centre of $Q$, and let $\mu(v, s) = \max(\| v \|, 2 |s|)$ for $(v, s) \in \mathbb{R}^k \times \mathbb{R}$. A point $z \ne c$ of $Q$ has $0 < \mu(z - c) \le 1$, and $w(z) = c + (z - c)/\mu(z - c)$ is the point where the ray from $c$ through $z$ meets $\partial Q$. Put $\Phi(c) = c$ and
$$ \Phi(z) = c + \mu(z - c) \, \bigl( \varphi(w(z)) - c \bigr) \quad (z \ne c) . $$
This is continuous away from $c$. It is continuous at $c$, since $| \Phi(z) - c | \le 2 \mu(z - c)$ in the sup norm. The same formula with $\varphi^{-1}$ gives the inverse map, so $\Phi$ is a homeomorphism. It agrees with $\varphi$ on $\partial Q$, where $\mu(z - c) = 1$.
:::

Let $\rho \colon [-1, 1]^k \to D^k$ be the radial homeomorphism $\rho(x) = (\| x \| / |x|) \, x$, with $\rho(0) = 0$, where $|x|$ is the Euclidean norm. It maps $\{ \| x \| = 1 \}$ onto $S^{k-1}$. So $(\rho \times \mathrm{id}) \circ \Phi$ is a homeomorphism from $Q$ onto $D^k \times I$ that maps $Q_0$ onto $D^k \times 0 \cup S^{k-1} \times I$.

::: proposition prop:fibr-cw-lifting (Lifting for CW pairs) {lean="none: Mathlib has no Serre fibrations and no CW pairs in this form"}
Let $p \colon E \to B$ be a Serre fibration, and let $(X, A)$ be a CW pair. Let $G \colon X \times I \to B$ be a homotopy, and let $L \colon X \times 0 \cup A \times I \to E$ be a map with $p \circ L = G$ there. Then $L$ extends to a lift $\tilde{G} \colon X \times I \to E$ of $G$. In particular $p$ has the homotopy lifting property for each CW complex.
:::

::: proof
*A single cell.* First let $X = D^k$ and $A = S^{k-1}$, with $S^{-1} = \emptyset$. Let $\Theta = (\rho \times \mathrm{id}) \circ \Phi$ be the homeomorphism above, so $\Theta$ maps the bottom $Q_0$ onto $D^k \times 0 \cup S^{k-1} \times I$. The homotopy $G \circ \Theta$ on $Q = [-1, 1]^k \times I$ has the lift $L \circ \Theta$ on $Q_0$. Since $[-1, 1]^k$ is homeomorphic to $I^k$, the Serre property gives a lift $K$ of $G \circ \Theta$ on $Q$ with $K = L \circ \Theta$ on $Q_0$. Then $K \circ \Theta^{-1}$ is the lift that we want.

*The skeleta.* Let $X_k = X^k \cup A$, a subcomplex of $X$. We build lifts $\tilde{G}_k$ on $X \times 0 \cup X_k \times I$ that extend $L$ and each other. On $X_{-1} = A$ take $L$. Let $k \ge 0$ and let $\alpha$ be a $k$-cell of $X$ that is not in $A$, with the characteristic map $\Phi_\alpha \colon D^k \to X$. The map $(y, t) \mapsto \tilde{G}_{k-1}(\Phi_\alpha(y), t)$ on $D^k \times 0 \cup S^{k-1} \times I$ is a lift of $G \circ (\Phi_\alpha \times \mathrm{id})$ there. By the first step it extends to a lift $K_\alpha$ on $D^k \times I$. Put $\tilde{G}_k(\Phi_\alpha(y), t) = K_\alpha(y, t)$ for $y$ in the interior of $D^k$, and $\tilde{G}_k = \tilde{G}_{k-1}$ on $X \times 0 \cup X_{k-1} \times I$. The two rules agree on $X \times 0$, and $\tilde{G}_k \circ (\Phi_\alpha \times \mathrm{id}) = K_\alpha$ on all of $D^k \times I$.

The map $\tilde{G}_k$ is continuous on $X_k \times I$, by the argument of the proof of @thm:cw-hep: the quotient map $X_{k-1} \sqcup \bigsqcup_\alpha D^k_\alpha \to X_k$ stays a quotient map after the product with $I$ (@lem:htpy-quotient-product). It agrees with the given map on $X \times 0$. The lifts $\tilde{G}_k$ agree with each other, so they define $\tilde{G}$ on $X \times I$. For each cell $\alpha$ the map $\tilde{G} \circ (\Phi_\alpha \times \mathrm{id})$ is continuous, so $\tilde{G}$ is continuous by part 3 of @lem:cw-topology and @lem:htpy-quotient-product, as at the end of the proof of @thm:cw-hep. For $A = \emptyset$ we get the last sentence.
:::

For $(X, A) = (I^n, \partial I^n)$ the proposition gives lifts of homotopies of cubes that are prescribed on the sides $\partial I^n \times I$. Section 2.3 uses this form all the time.

## Fibre bundles

A product $B \times F \to B$ is the simplest fibration. A fibre bundle is a map that looks like a product near each point of the base.

::: definition def:fibr-fibre-bundle (Fibre bundle) {lean="none: Mathlib has FiberBundle, a class with chosen trivializations, and this chapter does not tie to it"}
Let $F$ be a space. A map $p \colon E \to B$ is a **fibre bundle** with fibre $F$ if each point of $B$ has an open neighbourhood $U$ and a homeomorphism $h \colon p^{-1}(U) \to U \times F$ with $\mathrm{pr}_1 \circ h = p$ on $p^{-1}(U)$. Such an $h$ is a local trivialization over $U$. We write $F \to E \to B$ for a bundle with fibre $F$.
:::

Each fibre $p^{-1}(b)$ is homeomorphic to $F$, by $h$. A covering map whose fibres all have the same number of points is a fibre bundle with a discrete fibre. Indeed, for an evenly covered $U$, $p^{-1}(U)$ is a disjoint union of open sets that $p$ maps homeomorphically onto $U$. There is one such set for each point of a fibre. The Hopf map is a fibre bundle with fibre $S^1$. Over the set $U_1$ of Section 2.1 the map $h(e) = (\eta(e), \, e / \sigma_1(\eta(e)))$ is a local trivialization, where the quotient is the complex number $\lambda$ with $e = \lambda \, \sigma_1(\eta(e))$. Section 2.4 gives the details for all Hopf bundles.

::: example ex:fibr-klein (The Klein bottle over the circle)
Let $K = (I \times S^1) / \sim$ with $(0, z) \sim (1, \bar{z})$, and let $p[s, z] = e^{2 \pi i s}$. Then $p$ is a fibre bundle with fibre $S^1$, and $K$ is not homeomorphic to $S^1 \times S^1$.

Over $U = S^1 \setminus \{ 1 \}$ the map $[s, z] \mapsto (e^{2 \pi i s}, z)$ is a local trivialization, since $p^{-1}(U)$ is the image of $(0, 1) \times S^1$. Over $V = S^1 \setminus \{ -1 \}$ let $h[s, z] = (e^{2 \pi i s}, z)$ for $s < \frac12$ and $h[s, z] = (e^{2 \pi i s}, \bar{z})$ for $s > \frac12$. The points $[0, z]$ and $[1, \bar{z}]$ are equal, and both rules give $(1, z)$. So $h$ is well defined, and it is a homeomorphism $p^{-1}(V) \to V \times S^1$.

Write $S^1$ as $I$ with its ends glued, by $u \mapsto e^{2 \pi i u}$. Then $K$ is the square $I \times I$ with $(s, 0) \sim (s, 1)$ and $(0, u) \sim (1, 1 - u)$. Let $b$ be the bottom edge and $a$ the right edge, both read in the direction of increasing coordinate. Read around the boundary, the edge word is $b a b^{-1} a$, a cyclic shift of the word $a b a b^{-1}$ of part 3 of @prop:svk-surfaces. So $\pi_1(K) \cong \langle a, b \mid a b a b^{-1} \rangle$. This group maps onto the symmetric group $S_3$ by $a \mapsto (1 \, 2 \, 3)$ and $b \mapsto (1 \, 2)$, since $b a b^{-1} = a^{-1}$ in $S_3$. So $\pi_1(K)$ is not abelian, while $\pi_1(S^1 \times S^1) \cong \mathbb{Z}^2$ by @prop:hhgp-product.
:::

::: theorem thm:fibr-bundle-serre (Fibre bundles are Serre fibrations) {lean="none: Mathlib has fibre bundles but no Serre fibrations"}
A fibre bundle $p \colon E \to B$ is a Serre fibration. So it has the homotopy lifting property for all CW pairs, in the form of @prop:fibr-cw-lifting.
:::

::: proof
The proof follows Hatcher [@hatcher2002, Proposition 4.48]. Let $G \colon I^n \times I \to B$ be a homotopy, and let $\tilde{g}_0$ be a lift of $g_0$.

*Small boxes.* The sets $G^{-1}(U)$, for the open sets $U$ with a local trivialization, cover the compact metric space $I^n \times I$. By the Lebesgue number lemma there is an $N \ge 1$ such that $G$ maps each box of side $1/N$ in $I^n \times I$ into one such $U$. Cut $I^n$ into the cubes $C$ of side $1/N$ with corners in $\frac1N \mathbb{Z}^n$, and let $t_j = j/N$. The faces of the cubes $C$, of all dimensions, cover $I^n$. Each face $\sigma$ of dimension $k$ is a cube, and its boundary $\partial \sigma$ is a union of faces of dimension $k - 1$.

*The induction.* Suppose that $\tilde{G}$ is a lift on $I^n \times [0, t_j]$, with $\tilde{G} = \tilde{g}_0$ at $t = 0$. We extend it over $I^n \times [t_j, t_{j+1}]$, face by face, in the order of the dimension. Let $\sigma$ be a face of dimension $k$, and suppose that $\tilde{G}$ is already a lift on $\sigma \times t_j \cup \partial \sigma \times [t_j, t_{j+1}]$. Let $U$ and $h$ be a trivialization with $G(\sigma \times [t_j, t_{j+1}]) \subseteq U$. On the given set, $h \circ \tilde{G} = (G, \, \psi)$ for a map $\psi$ into $F$. The pair $(\sigma \times [t_j, t_{j+1}], \, \sigma \times t_j \cup \partial \sigma \times [t_j, t_{j+1}])$ is homeomorphic to $(D^k \times I, \, D^k \times 0 \cup S^{k-1} \times I)$, after a change of scale and the radial map $\rho$. So @thm:htpy-disc-hep gives a retraction $r$ of $\sigma \times [t_j, t_{j+1}]$ onto the given set. For $k = 0$, $r$ maps the segment to its lower end. Put $\tilde{G} = h^{-1} \circ (G, \, \psi \circ r)$ on $\sigma \times [t_j, t_{j+1}]$. Then $p \circ \tilde{G} = \mathrm{pr}_1 \circ h \circ \tilde{G} = G$, and the new map agrees with the old one where both are defined, since $r$ fixes the given set.

Two faces of dimension $k$ meet in faces of lower dimension, where $\tilde{G}$ was defined before. So the new pieces fit together. The map on $I^n \times [0, t_{j+1}]$ is continuous by the pasting lemma for finitely many closed sets (@thm:tmap-pasting). After $j = N - 1$ we have the lift on $I^n \times I$. The last sentence is @prop:fibr-cw-lifting.
:::

A bundle over a paracompact base is even a Hurewicz fibration. Hatcher states this after his Proposition 4.48 and names a theorem of Huebsch and Hurewicz for it [@hatcher2002, Section 4.2]. This volume does not prove it, and no proof in it uses it.

## Pullbacks

Let $p \colon E \to B$ be a map and $f \colon A \to B$ a map. The pullback is
$$ f^* E = \{ (a, e) \in A \times E : f(a) = p(e) \} , \qquad p'(a, e) = a . $$
The fibre of $p'$ over $a$ is $\{ a \} \times p^{-1}(f(a))$, a copy of the fibre of $p$ over $f(a)$. The second projection $\bar{f}(a, e) = e$ satisfies $p \circ \bar{f} = f \circ p'$.

::: proposition prop:fibr-pullback (Pullbacks) {lean="none: Mathlib has pullbacks of bundles, but no Serre or Hurewicz fibrations"}
Let $p \colon E \to B$ and $f \colon A \to B$ be maps.

1. If $p$ is a Hurewicz fibration, then so is $p' \colon f^* E \to A$. If $p$ is a Serre fibration, then so is $p'$.
2. If $p$ is a fibre bundle with fibre $F$, then so is $p'$.
:::

::: proof
1. Let $G \colon Y \times I \to A$ be a homotopy and $\tilde{g}_0 = (g_0, k_0)$ a lift of $g_0$, so $p \circ k_0 = f \circ g_0$. The homotopy $f \circ G$ in $B$ starts at $p \circ k_0$. Lift it to $K \colon Y \times I \to E$ with $K(\cdot, 0) = k_0$. Then $p \circ K = f \circ G$, so $\tilde{G} = (G, K)$ maps into $f^* E$, and it is a lift of $G$ that starts at $\tilde{g}_0$. For a Serre fibration take $Y = I^n$.
2. Let $h \colon p^{-1}(U) \to U \times F$ be a local trivialization, and let $V = f^{-1}(U)$. Then $p'^{-1}(V) = \{ (a, e) : a \in V \}$, and $(a, e) \mapsto (a, \mathrm{pr}_2 h(e))$ maps it to $V \times F$. Its inverse is $(a, y) \mapsto (a, h^{-1}(f(a), y))$. Both maps are continuous, so this is a local trivialization over $V$.
:::

For an inclusion $A \subseteq B$ the pullback is the restriction $p^{-1}(A) \to A$. So the restriction of a fibration to any subspace of the base is a fibration of the same kind.

::: check chk:fibr-fibrations
1. Show that the composite of the projection $B \times F \to B$ with a homeomorphism $E \to B \times F$ is a Hurewicz fibration.
2. In the proof of @thm:fibr-bundle-serre take $n = 1$ and $N = 2$. List the faces $\sigma$ in the order in which the lift over $I \times [0, \frac12]$ is built.
3. Let $f \colon A \to B$ be constant with the value $b$. Show that $f^* E$ is homeomorphic to $A \times p^{-1}(b)$.
:::
