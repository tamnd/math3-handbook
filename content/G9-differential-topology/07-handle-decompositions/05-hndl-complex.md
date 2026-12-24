---
title: The chain complex
---

Let $W$ be a compact $n$-manifold with $\partial W = V \sqcup V'$, with a decomposition that is ordered as in @thm:hndl-rearrangement. How often does a $(\lambda+1)$-handle run over a $\lambda$-handle? Its attaching sphere $S_\beta$ and the belt sphere $B_\alpha$ lie in $N_\lambda$, and their dimensions $\lambda$ and $n - \lambda - 1$ add up to $\dim N_\lambda$. So we count crossings with signs.

## The boundary operator

Orient the core $D^\lambda$ of each handle, by any choice. This gives two orientations. The attaching sphere is the boundary of the core, and gets the boundary orientation. The normal bundle of the belt sphere $B_\alpha$ in $N_\lambda$ is $T D^\lambda$ along $B_\alpha = 0 \times S^{n-\lambda-1}$, and gets the orientation of the core. So the oriented intersection number $S_\beta \cdot B_\alpha$ of @def:oint-intersection-number is defined, and $W$ need not be orientable.

::: definition def:hndl-complex (Handle chain complex) {lean="none: Mathlib has no handle decompositions"}
The **handle chain complex** of the decomposition consists of the groups and maps
$$ C_\lambda = H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}) , \qquad d \colon H_{\lambda+1}(W_{(\lambda+1)}, W_{(\lambda)}) \xrightarrow{\partial} H_\lambda(W_{(\lambda)}) \to H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}) . $$ {#eq:hndl-complex}
:::

As in @def:cell-cellular-complex we get $d \circ d = 0$, since two maps of one exact sequence follow each other in this composition. To name a basis we choose generators $\iota_\lambda$ of $H_\lambda(D^\lambda, S^{\lambda-1})$, one after the other. Let $\iota_0$ be the point. If $\iota_\lambda$ is chosen, then choose $\iota_{\lambda+1}$ such that $\partial \iota_{\lambda+1}$ gives at each point of $S^\lambda$ the local class that $\iota_\lambda$ gives in a positive chart of the oriented sphere $S^\lambda = \partial D^{\lambda+1}$. For $\lambda = 0$ this means $\partial\iota_1 = [1] - [-1]$. The core of a handle $h_\alpha$ and its orientation define a class $e_\alpha \in C_\lambda$, the image of $\iota_\lambda$. We write $[S_\beta] = \partial e_\beta$ for the class of the attaching sphere.

::: theorem thm:hndl-boundary-operator (The boundary operator) {lean="none: Mathlib has no handle decompositions"}
1. $C_\lambda$ is a free abelian group with the basis $e_\alpha$, one element for each $\lambda$-handle.
2. For each $(\lambda+1)$-handle $h_\beta$
$$ d e_\beta = \sum_{\alpha} (S_\beta \cdot B_\alpha) \, e_\alpha , $$ {#eq:hndl-boundary-operator}
where the sum is over the $\lambda$-handles.
3. $H_k(C) \cong H_k(W, V)$ for all $k$. For each abelian group $G$ the complex $C \otimes G$ has the homology $H_k(W, V; G)$.
:::

::: proof
*Part 1.* By @lem:hndl-core the pair $(W_{(\lambda)}, W_{(\lambda-1)})$ is up to a deformation $W_{(\lambda-1)}$ with one $\lambda$-cell for each $\lambda$-handle. The proof of part 1 of @lem:cell-skeleta uses only this, so $H_k(W_{(\lambda)}, W_{(\lambda-1)})$ is free on the $e_\alpha$ for $k = \lambda$ and $0$ for $k \neq \lambda$.

*Part 2.* For the $\lambda$-handle $h_\alpha$ let
$$ c_\alpha \colon W_{(\lambda)} \to D^\lambda / S^{\lambda-1} , \qquad c_\alpha(x, y) = x \ \text{ on } h_\alpha , $$ {#eq:hndl-collapse}
and let $c_\alpha$ map everything else to the base point $S^{\lambda-1}/S^{\lambda-1}$. This is continuous, since the points of $h_\alpha$ that also lie in another part have $|x| = 1$. The map $c_\alpha$ sends $W_{(\lambda-1)}$ to the base point, $e_\alpha$ to the class of $\iota_\lambda$, and all other $e_{\alpha'}$ to $0$. By definition $d e_\beta$ is the image of $[S_\beta]$. So its coefficient at $e_\alpha$ is the coefficient of $(c_\alpha|_{S_\beta})_* [S_\beta]$ at the class of $\iota_\lambda$.

Let $\lambda \geq 1$. Then $S_\beta$ and $D^\lambda/S^{\lambda-1}$ are spheres of the dimension $\lambda$, and the coefficient is the degree of $c_\alpha|_{S_\beta}$. We may move $S_\beta$ by a small isotopy until it is transverse to $B_\alpha$. This changes neither the degree nor the intersection number. The points of $S_\beta$ over $0 \in D^\lambda$ are the points of $S_\beta \cap B_\alpha$. At such a point $p$ the derivative of $x|_{S_\beta}$ is the map $T_pS_\beta \to T_pN_\lambda \to T_pN_\lambda/T_pB_\alpha = T_0D^\lambda$. By transversality it is an isomorphism. The point has the sign $+1$ in $S_\beta \cdot B_\alpha$ exactly if this isomorphism preserves the orientation. By the choice of the generators the local degree of $c_\alpha|_{S_\beta}$ at $p$ is then $+1$, and in the other case $-1$. By @lem:cell-local-sum the degree is the sum, that is, $S_\beta \cdot B_\alpha$.

Let $\lambda = 0$. Then $B_\alpha$ is the whole boundary sphere of the ball $h_\alpha$, and $[S_\beta] = [\varphi(1, 0)] - [\varphi(-1, 0)]$. So the coefficient is $+1$ if the 1-handle ends at this ball, $-1$ if it starts there, and $0$ if it does both or neither. This is $S_\beta \cdot B_\alpha$, since the points $\pm 1$ of $S^0 = \partial D^1$ have the signs $\pm 1$. Here the core of $h_\alpha$, which is a point, has the sign $+$. With the sign $-$ both $e_\alpha$ and the orientation of the normal space of $B_\alpha$ change, and the formula stays true.

*Part 3.* The set $W_{(-1)} = V \times [0, 1]$ retracts to $V$. From the sequences of the triples $(W_{(\lambda)}, W_{(\lambda-1)}, V)$ and the values in part 1 we get by induction $H_k(W_{(\lambda)}, V) = 0$ for $k > \lambda$, and $H_k(W_{(\lambda)}, V) \cong H_k(W, V)$ for $k < \lambda$. The proof of @thm:cell-cellular-singular uses only these facts. Read it with $(W_{(\lambda)}, V)$ in the place of $X^\lambda$. With coefficients $G$ the groups are $H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}; G) = C_\lambda \otimes G$, and the same proof works.
:::

In dimension $3$ and for $\lambda = 1$ we can draw the numbers $S_\beta \cdot B_\alpha$ as crossings of curves on a surface, as in @fig:hndl-matrix.

::: figure fig:hndl-matrix {fig=g9-hndl-matrix width=0.95}
The surface $N_1$, which bounds a ball with two beams, cut open along the belt circles $B_1$ and $B_2$. The result is a sphere with four holes, two for each belt circle, drawn as a plane. Points with the same number are glued. The attaching circle $S$ of a plate crosses $B_1$ three times, with the signs $+$, $+$, $-$, and $B_2$ once with the sign $-$. So the plate has $d e = e_1 - e_2$.
:::

So the matrix $D_{\lambda+1}$ of $d \colon C_{\lambda+1} \to C_\lambda$ has one row for each $\lambda$-handle and one column for each $(\lambda+1)$-handle, and its entries are the numbers $S_\beta \cdot B_\alpha$. A new orientation of a core changes the sign of a row and of a column in two neighbouring matrices.

::: example ex:hndl-projective-plane (The projective plane)
$\mathbb{R}P^2$ is a disc, a strip with a half turn and a lid. The strip starts and ends at the same disc, so $D_1 = (0)$. The attaching circle of the lid is the edge of the Möbius band. The belt sphere of the strip consists of the two points $(0, 1)$ and $(0, -1)$, with the normal direction $\partial/\partial x$. The edge runs along the side $y = 1$ in the direction of $x$, then along the disc, and because of the half turn it comes back to the end $x = -1$, where it started. So it runs along $y = -1$ also in the direction of $x$. Both points have the sign $+1$, and $D_2 = (2)$. We get $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ and $H_2 = 0$. Modulo $2$ both matrices are $0$, in agreement with @ex:mrse-rpn.

For a plain strip the edge on the side $y = -1$ runs against $x$. So there are two edges and two lids, with $D_2 = \begin{pmatrix} 1 & -1 \end{pmatrix}$, $H_1 = 0$ and $H_2 = \mathbb{Z}$, as for the sphere.
:::

::: example ex:hndl-lens-matrices (Lens spaces)
Let $V_1$ be the solid torus, a 0-handle with one 1-handle. Its belt circle is a meridian $B$ of the torus $\partial V_1$. Let $p \geq 1$ and let $S$ be a curve on this torus that winds $p$ times along the solid torus and $q$ times around the meridian, with $q$ prime to $p$. As a straight curve on the torus it crosses $B$ exactly $p$ times, always in the same direction. Attach a 2-handle along $S$. The boundary of the result is the torus, cut open along $S$ and closed with two discs, and this is a sphere. A 3-handle closes it. The 2-handle and the 3-handle form a second solid torus whose meridian is $S$. So by @ex:tubn-solid-tori the closed manifold is $S^3$ for $p = 1$ and the lens space $L(p, q)$ for $p \geq 2$. The matrices are
$$ D_1 = (0) , \qquad D_2 = (p) , \qquad D_3 = (0) . $$ {#eq:hndl-lens-matrices}
The sphere $S_\beta$ of the 3-handle runs over both sides of the plate, in opposite directions, so $D_3 = 0$. Hence the homology is $\mathbb{Z}$, $\mathbb{Z}/p$, $0$, $\mathbb{Z}$. The matrices do not know $q$.
:::

## Duality from the picture

Turn the decomposition upside down (@prop:hndl-dual). Attaching spheres and belt spheres change their roles. So the numbers $S_\beta \cdot B_\alpha$ are the entries of the dual matrices too, up to signs and with rows and columns exchanged. This is the reason for Poincaré duality, and it gives a proof.

::: theorem thm:hndl-duality (Duality for a cobordism) {lean="none: Mathlib has no Poincaré duality for manifolds"}
Let $W$ be a compact $n$-manifold with $\partial W = V \sqcup V'$. If $W$ is oriented, then
$$ H_k(W, V) \cong H^{n-k}(W, V') , \qquad H^k(W, V) \cong H_{n-k}(W, V') $$ {#eq:hndl-duality}
for all $k$. Without an orientation the same holds with coefficients in $\mathbb{Z}/2$.
:::

::: proof
Let $W$ be oriented. Take an ordered decomposition relative to $V$ with the matrices $D_{\lambda+1}$ in the bases $e_\alpha$. The dual decomposition relative to $V'$ has the cocores of the handles as cores. Orient each cocore such that the orientation of the core, followed by that of the cocore, is the orientation of $W$ on the handle. Let $C^*$ be the chain complex of the dual decomposition and $e_\alpha^*$ its basis. If $h_\alpha$ has the index $\lambda$, then $e_\alpha^*$ lies in $C^*_{n-\lambda}$.

*The signs.* Let $p$ be a crossing of $S_\beta$ and $B_\alpha$ in $N_\lambda$. Let $\mathbf{s}$ be a positive basis of $T_pS_\beta$ and $\mathbf{b}$ a positive basis of $T_pB_\alpha$, where $B_\alpha$ is oriented as the boundary of the cocore. Let $\mathbf{u}$ be a vector that points up, from $W_{(\lambda)}$ into the $(\lambda+1)$-handles. The crossing counts in $D_{\lambda+1}$ with a sign $\varepsilon$ and in the dual matrix with a sign $\varepsilon^*$.

- Look from below, at $h_\alpha$. Along the core $\mathbf{s}$ has the orientation $\varepsilon$. A positive basis of the cocore is $(\mathbf{u}, \mathbf{b})$, since $\mathbf{u}$ points out of $h_\alpha$. So $(\mathbf{s}, \mathbf{u}, \mathbf{b})$ has the orientation $\varepsilon$ in $W$.
- Look from above, at $h_\beta$. The outer direction of its core at $p$ is $-\mathbf{u}$, so $(-\mathbf{u}, \mathbf{s})$ is a positive basis of the core. Along the cocore of $h_\beta$ the basis $\mathbf{b}$ has the orientation $\varepsilon^*$. So $(-\mathbf{u}, \mathbf{s}, \mathbf{b})$ has the orientation $\varepsilon^*$ in $W$.

To bring $\mathbf{u}$ past the $\lambda$ vectors of $\mathbf{s}$ gives the factor $(-1)^\lambda$, and the sign of $\mathbf{u}$ one more. So
$$ \varepsilon^* = (-1)^{\lambda+1} \varepsilon , \qquad D^*_{n-\lambda} = (-1)^{\lambda+1} D_{\lambda+1}^{\mathsf{T}} , $$ {#eq:hndl-dual-matrix}
where $D^*_{n-\lambda}$ is the matrix of $d^* \colon C^*_{n-\lambda} \to C^*_{n-\lambda-1}$.

*The isomorphism.* The cochain complex $\operatorname{Hom}(C, \mathbb{Z})$ has in the degree $\lambda$ the dual basis $e_\alpha^\vee$, and its map $\delta$ from degree $\lambda$ to $\lambda + 1$ has the matrix $D_{\lambda+1}^{\mathsf{T}}$. Define signs by $\theta_0 = 1$ and $\theta_{\lambda+1} = (-1)^{\lambda+1} \theta_\lambda$, and
$$ T \colon \operatorname{Hom}(C_\lambda, \mathbb{Z}) \to C^*_{n-\lambda} , \qquad T(e_\alpha^\vee) = \theta_\lambda \, e_\alpha^* . $$
Then $d^* T = T \delta$ by @eq:hndl-dual-matrix. So $T$ is an isomorphism of complexes, and
$$ H^\lambda(\operatorname{Hom}(C, \mathbb{Z})) \cong H_{n-\lambda}(C^*) \cong H_{n-\lambda}(W, V') . $$
The left group is $H^\lambda(W, V)$. By @thm:coh-uct both are $\operatorname{Hom}(H, \mathbb{Z}) \oplus \operatorname{Ext}(H', \mathbb{Z})$ with $H \cong H_\lambda(W, V)$ and $H' \cong H_{\lambda-1}(W, V)$, by part 3 of @thm:hndl-boundary-operator. This is the second isomorphism of @eq:hndl-duality with $k = \lambda$. The first one is the second one for $V'$ in the place of $V$ and $n - k$ in the place of $k$.

*Modulo $2$.* The same proof works without signs and without orientations. In @thm:coh-uct we replace $\mathbb{Z}$ by the field $\mathbb{Z}/2$: the cohomology of $\operatorname{Hom}(C \otimes \mathbb{Z}/2, \mathbb{Z}/2)$ is the dual space of the homology of $C \otimes \mathbb{Z}/2$, and the same holds for $H^\lambda(W, V; \mathbb{Z}/2)$.
:::

One consequence needs no homology. Take $V = \emptyset$. By @eq:hndl-euler, for the decomposition with $c_\lambda$ handles of index $\lambda$ and for the dual one,
$$ \chi(W) = \sum_\lambda (-1)^\lambda c_\lambda , \qquad \chi(W) = \chi(\partial W) + \sum_\lambda (-1)^{n-\lambda} c_\lambda . $$ {#eq:hndl-euler-boundary}
So $\chi(\partial W) = 2\chi(W)$ for odd $n$. For even $n$ the boundary has odd dimension, and $\chi(\partial W) = 0$ by @prop:pdual-odd-euler. So the Euler characteristic of a boundary is always even, and neither $\mathbb{R}P^2$ nor $\mathbb{C}P^2$ is the boundary of a compact manifold.

## The form of a manifold with boundary

Let $W$ be a compact oriented manifold of dimension $4k$, $k \geq 1$. A closed $W$ has the intersection form of @def:pdual-intersection-form. We need the form also if $W$ has a boundary. A collar gives compact sets $K \subset \operatorname{int} W$ such that $W$ without $K$ is an open collar of $\partial W$. By excision and homotopy $H_m(\operatorname{int} W, \operatorname{int} W \setminus K) \cong H_m(W, \partial W)$, and the same holds for cohomology. So the class $\mu_K$ of the orientation gives a class $[W, \partial W] \in H_{4k}(W, \partial W)$. These sets $K$ are cofinal among the compact sets, so $H^m_c(\operatorname{int} W) \cong H^m(W, \partial W)$, and @thm:pdual-duality says that
$$ D \colon H^m(W, \partial W) \to H_{4k-m}(W) , \qquad D(a) = a \frown [W, \partial W] , $$ {#eq:hndl-lefschetz}
is an isomorphism for each $m$.

::: definition def:hndl-form-boundary (Form and signature with boundary) {lean="none: Mathlib has no fundamental class of a manifold"}
Let $W$ be a compact oriented $4k$-manifold, $k \geq 1$. Its *intersection form* is
$$ Q_W \colon H^{2k}(W, \partial W) \times H^{2k}(W, \partial W) \to \mathbb{Z} , \qquad Q_W(a, b) = \langle a \smile b, [W, \partial W] \rangle . $$ {#eq:hndl-form}
Its *radical* is the set of all $a$ with $Q_W(a, b) = 0$ for all $b$. Over $\mathbb{R}$ the form induces a nondegenerate symmetric form on the quotient by the radical, and the *signature* is the number $\sigma(W) = n_+ - n_-$, where $(n_+, n_-)$ is the signature of this form (@def:form-signature).
:::

::: proposition prop:hndl-radical (When is the form nondegenerate?) {lean="none: Mathlib has no fundamental class of a manifold"}
Let $j^* \colon H^{2k}(W, \partial W) \to H^{2k}(W)$ be the map of the pair, for a compact oriented $4k$-manifold $W$ with $k \geq 1$.

1. $Q_W$ is symmetric, and $Q_W(a, b) = \langle j^*a, D(b) \rangle$. Its radical consists of the $a$ for which $j^*a$ is a torsion element. The rank of $Q_W$ is the rank of $j^*$.
2. If $W$ is closed, or if each component of $\partial W$ has the homology of $S^{4k-1}$, then $Q_W$ is unimodular on $H^{2k}(W, \partial W)$ modulo torsion: its matrix in a basis has determinant $\pm 1$.
:::

::: proof
*Part 1.* Both classes have even degree, so $a \smile b = b \smile a$ (@thm:cup-commutative). By part 2 of @prop:pdual-cap-cup, for the pair, $\langle b \smile a, [W, \partial W] \rangle = \langle j^*a, b \frown [W, \partial W] \rangle$. By @eq:hndl-lefschetz the element $D(b)$ runs through all of $H_{2k}(W)$. So $a$ is in the radical exactly if $j^*a$ has the value $0$ on all of $H_{2k}(W)$. By @thm:coh-uct the classes with this property form $\operatorname{Ext}(H_{2k-1}(W), \mathbb{Z})$, which is the torsion subgroup of $H^{2k}(W)$. The rank of the form is the rank of the group minus the rank of the radical.

*Part 2.* The exact sequence of the pair contains
$$ H^{2k-1}(\partial W) \to H^{2k}(W, \partial W) \xrightarrow{j^*} H^{2k}(W) \to H^{2k}(\partial W) . $$
If $W$ is closed, the outer groups are $0$. Otherwise they are $0$ since $0 < 2k - 1$ and $2k < 4k - 1$. So $j^*$ is an isomorphism. Modulo torsion, evaluation is an isomorphism from $H^{2k}(W)$ to $\operatorname{Hom}(H_{2k}(W), \mathbb{Z})$, and $D$ is one from $H^{2k}(W, \partial W)$ to $H_{2k}(W)$. So $a \mapsto Q_W(a, \cdot)$ is an isomorphism from the group modulo torsion to its dual, and the matrix is invertible over $\mathbb{Z}$.
:::

::: check chk:hndl-complex
1. Compute the homology of the Klein bottle from one disc, two strips with a half turn and one lid.
2. Why is no orientation of $W$ needed in @eq:hndl-boundary-operator?
3. Which matrix has the entries $S_\beta \cdot B_\alpha$ if we look from the top, and what is its sign for $n = 3$ and $\lambda = 1$?
4. A compact oriented 4-manifold $W$ has a 0-handle and one 2-handle. What are $H_2(W)$ and $H_1(W, \partial W)$?
5. Can the boundary of a compact 5-manifold be $S^4 \sqcup \mathbb{C}P^2$?
:::
