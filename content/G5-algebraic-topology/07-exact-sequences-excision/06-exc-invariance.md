---
title: Local homology and invariance of domain
---

Excision says that the homology of a pair $(X, A)$ does not change when we cut away a set well inside $A$. With $A = X \setminus \{ x \}$, the groups $H_n(X, A)$ see only the space near $x$. They tell an interior point of a manifold from a boundary point, and they give the classical theorems of Jordan and Brouwer on spheres in $S^n$.

## Local homology

::: definition def:exc-local-homology (Local homology) {lean="none: the definition uses relative homology, which Mathlib does not have"}
Let $X$ be a space and $x \in X$. The **local homology groups** of $X$ at $x$ are the groups $H_n(X, X \setminus \{ x \})$, which we write $H_n(X, X - x)$.
:::

Let $X$ be Hausdorff, so that $\{ x \}$ is closed, and let $U$ be an open set that contains $x$. Then $Z = X \setminus U$ is closed, and it lies in the open set $X - x$. So excision (@thm:exc-excision) gives
$$ H_n(U, U - x) \cong H_n(X, X - x) . $$ {#eq:exc-local-excision}
A homeomorphism $f \colon X \to Y$ maps the pair $(X, X - x)$ onto $(Y, Y - f(x))$, so it gives isomorphisms of local homology groups. With @eq:exc-local-excision, the same holds for a homeomorphism between open neighbourhoods of $x$ and of $f(x)$. The two cases in the plane are in @fig:exc-local-homology.

::: figure fig:exc-local-homology {fig=g5-exc-local-homology width=0.85}
Local homology in the plane. (a) At a point $x$ of $\mathbb{R}^2$, a small disc minus $x$ retracts onto a circle round $x$, so $H_2(\mathbb{R}^2, \mathbb{R}^2 - x) \cong \tilde{H}_1(S^1) \cong \mathbb{Z}$. (b) At a point $p$ of the boundary line of the half-plane $\mathbb{H}^2$, a small half-disc minus $p$ retracts onto a half circle, which is contractible. So all local homology groups at $p$ are $0$.
:::

Let $\mathbb{H}^n = \{ y \in \mathbb{R}^n : y_n \ge 0 \}$ be the closed half-space, with the boundary hyperplane $y_n = 0$.

::: proposition prop:exc-manifold-local (Local homology of a manifold) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $X$ be a Hausdorff space, $x \in X$ and $n \ge 1$.

1. If $x$ has an open neighbourhood homeomorphic to $\mathbb{R}^n$, then $H_k(X, X - x)$ is $\mathbb{Z}$ for $k = n$ and $0$ for $k \ne n$.
2. If $x$ has an open neighbourhood $U$ with a homeomorphism $h$ onto an open subset of $\mathbb{H}^n$, and $h(x)$ lies on the hyperplane $y_n = 0$, then $H_k(X, X - x) = 0$ for all $k$.
:::

::: proof
1. By @eq:exc-local-excision we may take $X = \mathbb{R}^n$ and $x = 0$. In the reduced sequence of the pair (@prop:exc-pair-sequence),
$$ \tilde{H}_k(\mathbb{R}^n) \to H_k(\mathbb{R}^n, \mathbb{R}^n - 0) \xrightarrow{\partial} \tilde{H}_{k-1}(\mathbb{R}^n - 0) \to \tilde{H}_{k-1}(\mathbb{R}^n) , $$
the outer groups are $0$, since $\mathbb{R}^n$ is contractible. So $\partial$ is an isomorphism. The space $\mathbb{R}^n - 0$ has the homotopy type of $S^{n-1}$ (@prop:htpy-punctured-space), and @thm:exc-spheres gives the groups.
2. Let $p = h(x)$, and let $\varepsilon > 0$ be so small that the half-ball $B = \{ y \in \mathbb{H}^n : |y - p| < \varepsilon \}$ lies in $h(U)$. By @eq:exc-local-excision twice, $H_k(X, X - x) \cong H_k(B, B - p)$. The set $B$ is convex, so it is contractible. The set $B - p$ is star-shaped about $q = p + \frac{\varepsilon}{2} e_n$. The segment from $y \in B - p$ to $q$ lies in $B$, and its points other than $y$ have a positive last coordinate, so they are not $p$. So $B - p$ is contractible, and the reduced sequence of the pair gives $H_k(B, B - p) = 0$.
:::

An $n$-manifold with boundary is a Hausdorff space $M$ in which each point has an open neighbourhood homeomorphic to an open subset of $\mathbb{H}^n$. A point is an interior point if some such homeomorphism sends it to a point with $y_n > 0$, and a boundary point if some such homeomorphism sends it to a point with $y_n = 0$. G4 Section 1.7 uses the next corollary to define the boundary.

::: corollary cor:exc-boundary (The boundary is well defined) {lean="none: the proof needs local homology, which Mathlib does not have"}
Let $M$ be an $n$-manifold with boundary, $n \ge 1$. No point of $M$ is both an interior point and a boundary point. A homeomorphism of manifolds with boundary sends the boundary points onto the boundary points.
:::

::: proof
At an interior point, a small open ball about the image point lies in $\{ y_n > 0 \}$ and in the open image of the chart. So the point has a neighbourhood homeomorphic to $\mathbb{R}^n$, and its group $H_n(M, M - x)$ is $\mathbb{Z}$ by part 1 of @prop:exc-manifold-local. At a boundary point all local homology groups are $0$ by part 2. Local homology is kept by homeomorphisms, so the second claim follows.
:::

Local homology also sees the vertices of a graph. Let $G$ be a graph and $v$ a vertex with $k \ge 1$ edges, none of them a loop. A small open star $U$ of $v$ is a cone on $k$ points, so it is contractible, and $U - v$ is $k$ disjoint open arcs. The reduced sequence of $(G, G - v)$ gives $H_1(G, G - v) \cong \tilde{H}_0(U - v) \cong \mathbb{Z}^{k-1}$. A point inside an edge has $H_1 \cong \mathbb{Z}$, as for $k = 2$. So a homeomorphism of graphs sends vertices with $k \ne 2$ edges to vertices with the same number of edges.

## Spheres and discs inside a sphere

::: proposition prop:exc-complements (The complement of a disc or a sphere) {lean="none: the proof needs the Mayer-Vietoris sequence, which Mathlib does not have"}
Let $n \ge 1$.

1. For each embedding $h \colon I^k \to S^n$, the set $S^n \setminus h(I^k)$ has $\tilde{H}_i = 0$ for all $i$.
2. For each embedding $h \colon S^k \to S^n$ with $k < n$, the group $\tilde{H}_i(S^n \setminus h(S^k))$ is $\mathbb{Z}$ for $i = n - k - 1$, and $0$ for all other $i$.
:::

::: proof
The image of a compact set is compact and thus closed in $S^n$, so all the complements are open in $S^n$. They are not empty, since $I^k$ and $S^k$ are not homeomorphic to $S^n$: $I^k$ is contractible, and $S^n$ is not (@thm:exc-spheres).

1. Induction on $k$. For $k = 0$, the set $S^n$ minus a point is homeomorphic to $\mathbb{R}^n$ by the stereographic projection, so it is contractible. Let $k \ge 1$, and suppose that a class $\alpha \ne 0$ of $\tilde{H}_i(S^n \setminus h(I^k))$ exists. Let $A$ and $B$ be the complements of $h(I^{k-1} \times [0, \frac{1}{2}])$ and of $h(I^{k-1} \times [\frac{1}{2}, 1])$. Then $A \cap B$ is the complement of $h(I^k)$. The union $A \cup B$ is the complement of the disc $h(I^{k-1} \times \{ \frac{1}{2} \})$, so its reduced groups are $0$ by induction. By the reduced form of @thm:exc-mayer-vietoris, $\Phi$ is an isomorphism, so $\alpha$ is nonzero in at least one of $\tilde{H}_i(A)$ and $\tilde{H}_i(B)$. Repeat with the half interval. We get intervals $J_1 \supset J_2 \supset \cdots$ of lengths $2^{-m}$, such that $\alpha$ is not $0$ in the homology of the complement of $h(I^{k-1} \times J_m)$. Let $\{ t \}$ be the intersection of the intervals. By induction, $\alpha$ is $0$ in the homology of the complement of $h(I^{k-1} \times \{ t \})$. So a cycle $z$ of $\alpha$ is the boundary of a chain $c$ there. The image $C$ of $c$ is compact. The compact sets $h(I^{k-1} \times J_m)$ decrease, and their intersection does not meet $C$. So one of them does not meet $C$, and $\alpha$ is $0$ in the homology of its complement. This is a contradiction.
2. Induction on $k$. For $k = 0$, the set $S^n$ minus two points is homeomorphic to $\mathbb{R}^n$ minus a point, which has the homotopy type of $S^{n-1}$. Let $k \ge 1$, and write $S^k$ as the union of the closed upper and lower hemispheres $D_+$ and $D_-$, two discs that meet in $S^{k-1}$. Let $A = S^n \setminus h(D_+)$ and $B = S^n \setminus h(D_-)$. Then $A \cap B = S^n \setminus h(S^k)$ and $A \cup B = S^n \setminus h(S^{k-1})$. By part 1, $A$ and $B$ have no reduced homology. Also $A \cap B$ is not empty, since $S^k$ is not homeomorphic to $S^n$ by @thm:exc-spheres. So the reduced sequence gives $\tilde{H}_i(A \cap B) \cong \tilde{H}_{i+1}(A \cup B)$, and induction gives the groups.
:::

For $k = 1$ and $n = 3$, the complement of each knot in $S^3$ has the homology of a circle, $\tilde{H}_1 \cong \mathbb{Z}$. So homology does not tell knots apart. The fundamental group of Chapter 3 can tell some knots apart, such as the trefoil from the unknot (@exr:exc-knot-complement).

## The Jordan-Brouwer theorem

::: theorem thm:exc-jordan-brouwer (Jordan-Brouwer separation theorem) {lean="none: the proof needs the Mayer-Vietoris sequence, which Mathlib does not have"}
Let $n \ge 1$, and let $h \colon S^{n-1} \to S^n$ be an embedding, with the image $C$. Then $S^n \setminus C$ has exactly two path components. They are open, and $C$ is the boundary of each of them.
:::

::: proof
By part 2 of @prop:exc-complements with $k = n - 1$, $\tilde{H}_0(S^n \setminus C) \cong \mathbb{Z}$. So $H_0 \cong \mathbb{Z}^2$, and there are two path components $W_1$ and $W_2$ (@thm:shom-h0). The set $S^n \setminus C$ is open in $S^n$, and each point has a small ball about it, which is path-connected. So $W_1$ and $W_2$ are open. The closure of $W_1$ does not meet the open set $W_2$, so the boundary of $W_1$ lies in $C$. Conversely, let $x = h(s) \in C$, and let $N$ be an open neighbourhood of $x$. Choose a small closed disc $D \subseteq S^{n-1}$ about $s$ with $h(D) \subseteq N$. The rest of the sphere, the closure of $S^{n-1} \setminus D$, is a closed disc. So its image does not separate $S^n$, by part 1 of @prop:exc-complements. Take a path $\gamma$ from a point of $W_1$ to a point of $W_2$ that does not meet this image. It must meet $C$, and the first time $t$ where it meets $C$ gives $\gamma(t) \in h(D) \subseteq N$. For $s < t$ near $t$, $\gamma(s)$ lies in $N$ and in $W_1$. So $x$ lies in the closure of $W_1$, and in its boundary. The same holds for $W_2$.
:::

If $C$ misses a point of $S^n$, then removing this point gives $\mathbb{R}^n$. So each embedded sphere $C \subseteq \mathbb{R}^n$ of dimension $n - 1$ has two components in its complement. One of them contains the outside of a large ball, and the other is bounded (@fig:exc-jordan). For $n = 2$ this is the Jordan curve theorem [@jordan1887; @veblen1905]. Alexander proved the theorem in all dimensions with homology, by the method of @prop:exc-complements [@alexander1922]. For $n = 3$ the parts need not be balls: the outside of Alexander's horned sphere is not simply connected.

::: figure fig:exc-jordan {fig=g5-exc-jordan width=0.75}
The Jordan-Brouwer theorem for $n = 2$. A closed curve $C$ without self crossings, drawn on the plane, which is the sphere minus a point. Its complement has two parts: the inside $W_1$, which is bounded, and the outside $W_2$. Each point of $C$ is a limit of points of $W_1$ and of points of $W_2$.
:::

## Invariance of domain

::: theorem thm:exc-invariance-domain (Invariance of domain) {lean="none: Mathlib has no theorem of invariance of domain"}
Let $U \subseteq \mathbb{R}^n$ be open, and let $f \colon U \to \mathbb{R}^n$ be continuous and injective. Then $f(U)$ is open, and $f$ is a homeomorphism of $U$ onto $f(U)$.
:::

This is the **invariance of domain** of Brouwer [@brouwer1912]. G4 Section 2.6 uses it for charts of manifolds.

::: proof
View $\mathbb{R}^n$ as $S^n$ minus a point. Let $x \in U$, let $D \subseteq U$ be a closed ball about $x$, and let $S$ be its boundary sphere. The restrictions of $f$ to $D$ and to $S$ are embeddings, by @thm:tcpt-homeomorphism. By @thm:exc-jordan-brouwer, $S^n \setminus f(S)$ has two path components. It is the disjoint union of $S^n \setminus f(D)$ and $f(D \setminus S)$. The first set is path-connected by part 1 of @prop:exc-complements, since $D$ is homeomorphic to $I^n$. The second is the image of an open ball, so it is path-connected. Each of the two sets lies in one component, and together they fill both. So $f(D \setminus S)$ is a path component, which is open by @thm:exc-jordan-brouwer. It contains $f(x)$ and lies in $f(U)$. So $f(U)$ is open in $\mathbb{R}^n$. The same argument for each open subset of $U$ shows that $f$ maps open sets to open sets. So the inverse of $f$ is continuous.
:::

The two dimensions must agree. The map $t \mapsto (\cos t, \sin t)$ from the open interval $(0, 2 \pi)$ is continuous and injective into $\mathbb{R}^2$, but its image is not open. Invariance of domain gives @cor:exc-invariance-dimension again. Let $g \colon \mathbb{R}^n \to \mathbb{R}^m$ be a homeomorphism with $m < n$. Then $g$ followed by the inclusion of $\mathbb{R}^m$ into $\mathbb{R}^n$ is continuous and injective, but its image lies in a hyperplane and is not open.

::: check chk:exc-invariance
1. What are the local homology groups of $\mathbb{R}$ at a point, and of the closed half line $[0, \infty)$ at $0$?
2. What is the homology of $S^4$ minus an embedded circle?
3. Can a continuous injective map $\mathbb{R}^2 \to \mathbb{R}^2$ have the closed half-plane $\mathbb{H}^2$ as its image?
:::
