---
title: Dimensions 3 and 4
---

In dimension $3$ a handle decomposition is a picture of curves on a surface. In dimension $4$ it is a picture of a link in space with integers. This section reads homology and the intersection form from such pictures.

## Two handlebodies

The handlebody $V_g$ is a ball with $g$ handles of index $1$ (@ex:hndl-solid). Its boundary is the surface of genus $g$.

::: definition def:hndl-heegaard (Heegaard splitting) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $M$ be a closed connected oriented 3-manifold. A **Heegaard splitting** of $M$ of genus $g$ is a closed surface $\Sigma \subset M$ that divides $M$ into two handlebodies of genus $g$ with the common boundary $\Sigma$.
:::

::: proposition prop:hndl-heegaard (Heegaard splittings exist) {lean="none: Mathlib has no Morse functions"}
Each closed connected oriented 3-manifold has a Heegaard splitting.
:::

::: proof
Take a decomposition with one 0-handle and one 3-handle, ordered by the index (@prop:hndl-one-zero-handle). Let $H_1 = W_{(1)}$, the 0-handle with all $g$ handles of index $1$. It is orientable, since $M$ is. So $H_1 \cong V_g$ by @ex:hndl-solid. Let $H_2$ be the rest, the 2-handles and the 3-handle. In the dual decomposition (@prop:hndl-dual) this is a 0-handle with $g'$ handles of index $1$. So $H_2 \cong V_{g'}$. Both have the same boundary $\Sigma$, and $\chi(\Sigma) = 2 - 2g = 2 - 2g'$. Hence $g = g'$.
:::

Two sets of curves on $\Sigma$ describe the splitting: the belt circles of the 1-handles, which bound discs in $H_1$, and the attaching circles of the 2-handles, which bound discs in $H_2$. For $g = 1$ these are two curves on a torus, as in @fig:hndl-heegaard.

::: figure fig:hndl-heegaard {fig=g9-hndl-heegaard width=0.85}
A splitting of genus $1$. The square is the torus $\Sigma$, with opposite sides identified. The vertical line is the belt circle $B$ of the 1-handle. The other curve is the attaching circle $S$ of the 2-handle for the lens space $L(5, 2)$. The two curves meet in five points.
:::

::: example ex:hndl-genus-one (Genus $1$)
By @ex:tubn-solid-tori two solid tori give $S^3$, $S^2 \times S^1$ or a lens space $L(p, q)$ with $p \geq 2$. For $S^3$ we have $D_2 = (1)$, for $S^2 \times S^1$ we have $D_2 = (0)$, and for $L(p, q)$ we have $D_2 = (p)$, up to signs. This is the number of points of $S \cap B$ in @fig:hndl-heegaard, where all signs are equal. A standard pair of the indices $1$ and $2$ raises the genus of each splitting by $1$ (@prop:hndl-standard-pair).
:::

## Surgery

A handle changes the boundary. It is useful to describe this change without the manifold below.

::: definition def:hndl-surgery (Surgery on a sphere) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $M$ be an $m$-manifold without boundary, $0 \leq \lambda \leq m + 1$, and let $\varphi \colon S^{\lambda-1} \times D^{m-\lambda+1} \to M$ be an embedding. The manifold
$$ M_\varphi = \bigl( M \setminus \varphi(S^{\lambda-1} \times \operatorname{int} D^{m-\lambda+1}) \bigr) \cup_{\varphi} \bigl( D^\lambda \times S^{m-\lambda} \bigr) , $$ {#eq:hndl-surgery}
glued along $S^{\lambda-1} \times S^{m-\lambda}$, comes from $M$ by **surgery on a sphere** of dimension $\lambda - 1$. The **trace of a surgery** is the $(m+1)$-manifold $M \times [0, 1] \cup_\varphi (D^\lambda \times D^{m+1-\lambda})$ with the handle on $M \times 1$.
:::

So a tube goes away, and a tube with the same boundary comes in. For $\lambda = 0$ a new sphere $S^m$ appears beside $M$, and for $\lambda = m + 1$ a sphere $S^m$ disappears. For $m = 2$ and $\lambda = 1$ two discs of a surface are replaced by a tube.

::: proposition prop:hndl-trace (The trace) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $M$ and $M'$ be closed $m$-manifolds.

1. The trace of a surgery from $M$ to $M_\varphi$ has the boundary $M \sqcup M_\varphi$. It has a Morse function with exactly one critical point, of index $\lambda$, that is constant on $M$ and on $M_\varphi$.
2. Surgery on the belt sphere $0 \times S^{m-\lambda} \subset M_\varphi$ with its tube $D^\lambda \times S^{m-\lambda}$ gives $M$ back. Its trace is the trace of the first surgery, turned upside down.
3. There is a compact manifold $W$ with $\partial W \cong M \sqcup M'$ exactly if $M'$ comes from $M$ by finitely many surgeries, up to a diffeomorphism.
4. Let $M$ be oriented. For $\lambda \neq 1$ the trace has an orientation that is the product orientation on $M \times [0, 1]$. For $\lambda = 1$ this is true exactly if $\varphi$ preserves the orientation on one of the two discs $\pm 1 \times D^m$ and reverses it on the other.
:::

::: proof
*Part 1.* The upper boundary is $M_\varphi$ by part 1 of @lem:hndl-side, with the collars at the edge as in @prop:tubn-gluing. The function is that of @prop:hndl-function for one handle.

*Part 2.* By @prop:hndl-dual the trace is also a collar of $M_\varphi$ with a handle of index $m + 1 - \lambda$. Its attaching sphere is the belt sphere, and its attaching map is the inclusion of $D^\lambda \times S^{m-\lambda}$. Part 1 for this handle says that the other end, which is $M$, comes from $M_\varphi$ by this surgery.

*Part 3.* If there are surgeries, put their traces on top of each other (@prop:tubn-gluing). If $W$ is given, take a handle decomposition relative to $M$ (@cor:hndl-existence). By part 1 each handle changes the upper boundary by a surgery. We begin with $M$ and end with $M'$.

*Part 4.* By part 5 of @lem:hndl-side $\varphi$ has to reverse the orientation of the side of the brick. For $\lambda = 0$ there is no side. For $\lambda \geq 2$ the side is connected, and one of the two orientations of the brick is the right one. For $\lambda = 1$ the boundary orientations of the two discs $\pm 1 \times D^m$ are opposite to each other, for both orientations of the brick.
:::

::: example ex:hndl-surgery-sphere (A surgery on the 3-sphere)
Take the trivial knot in $S^3$ with the framing $0$ and $\lambda = 2$. The rest $S^3 \setminus \varphi_0(S^1 \times \operatorname{int} D^2)$ is the solid torus around the circle $z_1 = 0$. By @eq:hndl-unknot-framing its meridians are the parallel knots $\varphi_0(S^1 \times w)$ with $|w| = 1$. The new piece $D^2 \times S^1$ has the meridians $S^1 \times w$, and $\varphi_0$ glues them to these curves. By @ex:tubn-solid-tori the result is $S^2 \times S^1$.
:::

## Framed links

Let $L = K_1 \sqcup \dots \sqcup K_c$ be a link in $S^3$, that is, a disjoint union of knots, each with an orientation. Give each $K_i$ a framing. By @eq:hndl-framing-number the framing is an integer $n_i = \operatorname{lk}(K_i, K_i')$. Attach $c$ handles of index $2$ to $D^4$ along $L$ with these framings, and call the result $W_L$. It is orientable, and we choose the orientation that extends the one of $D^4 \subset \mathbb{C}^2$. It has a decomposition with one 0-handle and $c$ handles of index $2$. So $H_2(W_L) = \mathbb{Z}^c$ with the basis $e_i$ of the oriented cores, and $H_1(W_L) = H_3(W_L) = 0$. The boundary $\partial W_L$ is a closed connected 3-manifold, and it comes from $S^3$ by $c$ surgeries.

The *linking matrix* of the framed link is the symmetric matrix
$$ Q_L = (q_{ij}) , \qquad q_{ij} = \operatorname{lk}(K_i, K_j) \ \text{ for } i \neq j , \qquad q_{ii} = n_i . $$ {#eq:hndl-linking-matrix}
@fig:hndl-link shows an example. Two tools connect it to the intersection form.

::: lemma lem:hndl-seifert (A knot bounds a surface) {lean="none: Mathlib has no regular values of maps between manifolds"}
Each oriented knot $K \subset S^3$ is the oriented boundary of a compact oriented surface $F \subset S^3$. On a small tube of $K$ this surface is an annulus along a parallel knot with the framing number $0$.
:::

::: proof
The knot misses a point of the sphere, so we work in $\mathbb{R}^3$. The integral of @eq:oint-gauss, over the second curve $K$ only, gives a $1$-form $\omega$ on $\mathbb{R}^3 \setminus K$ with $\int_\gamma \omega = \operatorname{lk}(\gamma, K)$ for each closed curve $\gamma$. The linking number is a homotopy invariant, so $\omega$ is closed. All its periods are integers.

*Near the knot.* Take a tube $S^1 \times D^2$ of $K$ with coordinates $(z, y)$ and with a frame of the framing number $0$. The periods of $\omega$ on the curves $S^1 \times w_0$ and $z_0 \times S^1$ are $0$ and $\pm 1$. These two curves generate the first homology of $S^1 \times (D^2 \setminus 0)$. So on this set $\omega = \pm \frac{1}{2\pi} d(\arg y) + dh$ with a smooth function $h$. Let $\rho$ be a smooth function that is $1$ near $K$ and has its support in the tube, and replace $\omega$ by $\omega - d(\rho h)$. The periods stay the same.

*A map to the circle.* Fix a point $x_0$. Since the periods are integers, $g(x) = \int_{x_0}^x \omega$ is a well defined smooth map $\mathbb{R}^3 \setminus K \to \mathbb{R}/\mathbb{Z}$ with $dg = \omega$. For large $|x|$ the form is bounded by a multiple of $|x|^{-2}$. So $g$ has a limit $g_\infty$ at infinity. By @thm:pou-sard there is a regular value $c \neq g_\infty$. Let $F = g^{-1}(c) \cup K$. This set is bounded and closed. Outside $K$ it is an oriented surface without boundary, and near $K$ it is the set where $\arg y$ has a fixed value, together with $K$. So $F$ is a compact oriented surface with the boundary $\pm K$. If the sign is $-1$, change the orientation of $F$.
:::

::: lemma lem:hndl-form-count (The form counts crossings) {lean="none: Mathlib has no intersection numbers of submanifolds"}
Let $W$ be a compact oriented $4k$-manifold, $k \geq 1$, and let $S, T \subset \operatorname{int} W$ be closed oriented submanifolds of dimension $2k$. Let $a, b \in H^{2k}(W, \partial W)$ with $D(a) = [S]$ and $D(b) = [T]$ in $H_{2k}(W)$. Then $Q_W(a, b) = S \cdot T$.
:::

::: proof
Let $X$ be the double of $W$ (@def:tubn-double), closed and oriented such that $i \colon \operatorname{int} W \to X$ preserves the orientation. If $\partial W = \emptyset$, let $X = W$. Extension by zero is a map $e \colon H^{2k}(W, \partial W) \cong H^{2k}_c(\operatorname{int} W) \to H^{2k}(X)$. Its restriction to $\operatorname{int} W$ is $j^*$, and by the naturality of the cap product $D_X(e(b)) = i_* D(b) = [T]$.

Work over $\mathbb{R}$ and use @thm:drc-de-rham. Let $\eta_T$ be the dual form of $T$ in $X$. By @prop:oint-dual-form $\langle \omega, [T] \rangle = \int_X \eta_T \wedge \omega = \langle \omega, D_X[\eta_T] \rangle$ for each closed $2k$-form $\omega$. So $D_X[\eta_T] = [T]$, and by @thm:pdual-closed $[\eta_T] = e(b)$ in $H^{2k}(X; \mathbb{R})$. By part 1 of @prop:hndl-radical and the symmetry of the form
$$ Q_W(a, b) = \langle j^*b, D(a) \rangle = \langle e(b), i_*[S] \rangle = \int_S \eta_T = S \cdot T , $$
where the last step is @thm:oint-intersection-form.
:::

::: proposition prop:hndl-linking-matrix (The linking matrix) {lean="none: Mathlib has no intersection form of a manifold"}
Let $L \subset S^3$ be a framed link with the linking matrix $Q_L$.

1. In the basis $D^{-1}(e_1), \dots, D^{-1}(e_c)$ of $H^2(W_L, \partial W_L)$ the intersection form of $W_L$ has the matrix $Q_L$.
2. $H_1(\partial W_L) \cong \mathbb{Z}^c / Q_L \mathbb{Z}^c$. So this group is finite exactly if $\det Q_L \neq 0$, and then it has $|\det Q_L|$ elements.
3. $\partial W_L$ has the homology of $S^3$ exactly if $\det Q_L = \pm 1$.
:::

::: proof
*Part 1.* Let $\overline{F}_i$ be a compact oriented surface in $S^3$ with the boundary $K_i$ (@lem:hndl-seifert). We build a closed surface $\Sigma_i \subset W_L$ from three pieces. The first is the core of the handle $h_i$. The second is the annulus of the points $rx$ in $D^4$ with $x \in K_i$ and $r_i \leq r \leq 1$. The third is the surface $r_i \overline{F}_i$ in the sphere of radius $r_i < 1$. We round it along the edge $r_iK_i$. Orient $\Sigma_i$ such that it has the orientation of the core on the core. Then it has the class $e_i$ in $H_2(W_L) \cong H_2(W_L, D^4)$. At the boundary of the core the outward vector of the core points into $D^4$. So on the annulus $(-\partial_r, \dot{K}_i)$ is positive. The outward vector of the annulus at its other end is $-\partial_r$, so there $\Sigma_i$ must induce on $r_iK_i$ from the side of $\overline{F}_i$ the opposite of its boundary orientation. Hence $\Sigma_i$ has the opposite orientation of $\overline{F}_i$ on the third piece.

Let $i \neq j$ and choose $r_i < r_j$. The two cores are disjoint, the knots are disjoint, and the surface $r_i \overline{F}_i$ lies deeper than all of $\Sigma_j$. So $\Sigma_i$ and $\Sigma_j$ meet only in the sphere of radius $r_j$, where the annulus over $K_i$ passes through $r_j \overline{F}_j$. We may assume that $K_i$ is transverse to $\overline{F}_j$. At a crossing the sign is that of the basis
$$ \bigl( (-\partial_r, \dot{K}_i), \, -T\overline{F}_j \bigr) \ \sim \ \bigl( \partial_r, \dot{K}_i, T\overline{F}_j \bigr) , $$
where two signs cancel. Since $S^3$ is the boundary of the ball, this is the sign of $(\dot{K}_i, T\overline{F}_j)$ in $S^3$. It is equal to the sign of $(T\overline{F}_j, \dot{K}_i)$, since $\overline{F}_j$ has even dimension. By @prop:oint-linking-bound the sum is $\operatorname{lk}(K_j, K_i)$. So $\Sigma_i \cdot \Sigma_j = q_{ij}$.

For $i = j$ let $\Sigma_i'$ be the surface that we get in the same way from the parallel disc $D^2 \times w_0$ in $h_i$, the parallel knot $K_i'$ and a surface that $K_i'$ bounds. It also has the class $e_i$, since the parallel disc is homotopic to the core in the handle. The same count gives $\Sigma_i \cdot \Sigma_i' = \operatorname{lk}(K_i', K_i) = n_i$. Now use @lem:hndl-form-count.

*Part 2.* Let $W = W_L$. The sequence of the pair contains
$$ H^2(W, \partial W) \xrightarrow{j^*} H^2(W) \to H^2(\partial W) \to H^3(W, \partial W) \cong H_1(W) = 0 . $$ {#eq:hndl-boundary-sequence}
By @thm:coh-uct $H^2(W) = \operatorname{Hom}(H_2(W), \mathbb{Z}) = \mathbb{Z}^c$ with the dual basis of the $e_i$. Since $\langle j^*D^{-1}(e_j), e_i \rangle = Q_W(D^{-1}(e_j), D^{-1}(e_i)) = q_{ij}$, the matrix of $j^*$ is $Q_L$. So $H^2(\partial W) \cong \mathbb{Z}^c / Q_L\mathbb{Z}^c$, and $H^2(\partial W) \cong H_1(\partial W)$ by @thm:pdual-closed. The number of elements comes from the Smith normal form (@thm:fab-smith).

*Part 3.* If $\det Q_L = \pm 1$, then $H_1(\partial W) = 0$. By duality $H_2(\partial W) \cong H^1(\partial W) = \operatorname{Hom}(H_1(\partial W), \mathbb{Z}) = 0$. The other direction is part 2.
:::

::: figure fig:hndl-link {fig=g9-hndl-link width=0.95}
A framed link with three components and its linking matrix. The neighbours in the chain are linked once, and the first and the last knot are not linked.
:::

If $h_i$ slides over $h_j$ with the sign $m$, the basis element $e_i$ of $H_2(W_L)$ is replaced by $e_i + m e_j$. So
$$ Q_L' = P^{\mathsf{T}} Q_L P , \qquad n_i' = n_i + n_j + 2m \operatorname{lk}(K_i, K_j) . $$ {#eq:hndl-slide-form}

## Examples

::: example ex:hndl-framed-unknot (The trivial knot with the framing $n$)
Let $W_n$ be $D^4$ with one 2-handle along $\varphi_n$ of @eq:hndl-unknot-framing. Its form is $(n)$, and $H_1(\partial W_n) = \mathbb{Z}/n$. We can say more: $\partial W_n$ is

- $S^2 \times S^1$ for $n = 0$ and $S^3$ for $n = \pm 1$;
- the lens space $L(|n|, 1)$ for $|n| \geq 2$, with one of its two orientations.

*Proof.* The new boundary consists of $V_1 = D^2 \times S^1$ from the handle, with the coordinates $(x, y)$, and of the solid torus $V_2 = S^3 \setminus \varphi_n(S^1 \times \operatorname{int} D^2)$. In $V_2$ the coordinate of the disc is $z_1$, up to a factor, and the coordinate of the circle is $z_2/|z_2|$. The point $(x, y)$ with $|x| = |y| = 1$ is glued to $\varphi_n(x, y)$, with $z_1$ in the direction $x$ and $z_2$ in the direction $yx^n$. In the angles this is
$$ (\alpha, \beta) \mapsto (\alpha, \ \beta + n\alpha) , \qquad A = \begin{pmatrix} 1 & 0 \\ n & 1 \end{pmatrix} . $$ {#eq:hndl-unknot-gluing}
Now @ex:tubn-solid-tori gives the list, with $c = n$ and $a = 1$. By @eq:tubn-lens-matrix $L(m, r)$ has $a \equiv \pm r$ modulo $m$, so $r = 1$.

*The framing $1$.* By @ex:mrse-cpn $\mathbb{C}P^2$ without an open ball is a ball around $p_0$ with one 2-handle. The core of the handle lies in the complex line $z_2 = 0$ through $p_0$ and $p_1$. This line meets a small sphere around $p_0$ in a circle of the form $\{(z, 0)\}$, so the attaching sphere is the trivial knot. The closed surface $\Sigma_1$ is homologous to the line, and by @ex:oint-projective-plane its self-intersection is $1$ in the complex orientation. So the framing is $1$: $W_1$ is $\mathbb{C}P^2$ without a ball, and $W_{-1}$ is the same manifold with the other orientation.
:::

::: example ex:hndl-hopf-link (The Hopf link with the framings $0$, $0$)
Cut each factor of $S^2 \times S^2$ into two discs, $S^2 = D_- \cup D_+$. This gives four pieces. The piece $D_- \times D_-$ is a ball (@ex:tubn-disc-product). The piece $D_+ \times D_-$ is a 2-handle with the attaching sphere $\partial D_- \times 0$, and $D_- \times D_+$ is one with the attaching sphere $0 \times \partial D_-$. The last piece $D_+ \times D_+$ is a 4-handle. A framed link needs disjoint tubes. So we make the tubes of the two 2-handles a little thinner and give the rest to the 4-handle. Hence $S^2 \times S^2$ without an open ball is $W_L$ for a link $L$ of two trivial knots, the circles $\{(z_1, 0)\}$ and $\{(0, z_2)\}$ in the boundary of $D_- \times D_-$. This is the Hopf link, as in @ex:hndl-unknot-framings.

We read the matrix from surfaces in $W_L$. The sphere $S^2 \times 0$ is the core of the first handle with the disc $D_- \times 0$ of the ball, so it has the class $e_1$. For $w \in \operatorname{int} D_-$, $w \neq 0$, the sphere $S^2 \times w$ has the same class, and it is disjoint from $S^2 \times 0$. So by @lem:hndl-form-count and @prop:hndl-linking-matrix $n_1 = 0$, and $n_2 = 0$ for the same reason. The spheres $S^2 \times 0$ and $0 \times S^2$ meet in one point, transversally. So $q_{12} = \pm 1$, and we orient the second circle such that it is $1$:
$$ Q = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$ {#eq:hndl-hopf-matrix}
The boundary is $S^3$, in agreement with $\det Q = -1$ and part 3. The signature is $0$.
:::

::: example ex:hndl-e8 (Eight knots and the matrix $E_8$)
The graph $E_8$ is a tree with eight vertices: a vertex with three arms of the lengths $1$, $2$ and $4$. Take a trivial knot with the framing $2$ for each vertex. Begin with the middle vertex and go outwards along the arms. The knot of each new vertex is a small circle around the knot of the vertex before it, and the two form a small Hopf link along the edge. So two knots are linked once if their vertices are joined by an edge, and not at all otherwise. Since the graph is a tree, we can orient the knots one after the other such that the linking numbers along the edges are $1$. Then $Q$ has the entry $2$ on the diagonal, $1$ for each edge and $0$ elsewhere.

*The determinant.* Eliminate an arm from its end. The pivots along an arm are $2$, $2 - \frac12 = \frac32$, $2 - \frac23 = \frac43$, $\frac54$, so an arm of length $k$ has the product $k + 1$ and takes $\frac{k}{k+1}$ from the diagonal entry of the middle vertex. The last pivot is
$$ 2 - \tfrac12 - \tfrac23 - \tfrac45 = \tfrac{1}{30} , \qquad \det Q = 2 \cdot 3 \cdot 5 \cdot \tfrac{1}{30} = 1 . $$ {#eq:hndl-e8-determinant}
All pivots are positive. So $Q$ is positive definite, and the 4-manifold $W$ has the signature $8$. By @prop:hndl-linking-matrix the 3-manifold $\partial W$ has the homology of $S^3$. It is not $S^3$: this is the manifold that Poincaré found in 1904, and its fundamental group has $120$ elements [@gompfstipsicz1999]. @exr:hndl-poincare-sphere looks at it. The program of @sec:hndl-computing computes the determinant and the cokernel once more.
:::

## Two theorems about links

Which closed 3-manifolds are boundaries of such a $W_L$? And when do two framed links give the same one?

::: theorem thm:hndl-lickorish-wallace (Lickorish and Wallace) {lean="none: Mathlib has no surgery on manifolds"}
Each closed connected oriented 3-manifold is diffeomorphic to $\partial W_L$ for a framed link $L$ in $S^3$.
:::

We do not prove it [@lickorish1962; @wallace1960]. The proof of Lickorish starts from a Heegaard splitting and writes the gluing map of the surface as a product of twists along curves. Each twist is a surgery on a curve with the framing $\pm 1$. That these twists generate the group of the gluing maps is a theorem on surfaces that this book does not contain.

::: theorem thm:hndl-kirby (Kirby) {lean="none: Mathlib has no surgery on manifolds"}
Let $L$ and $L'$ be framed links in $S^3$. There is an orientation preserving diffeomorphism from $\partial W_L$ to $\partial W_{L'}$ exactly if one link comes from the other by isotopies and finitely many moves of two kinds. The first kind adds or removes a trivial knot with the framing $\pm 1$ that a sphere separates from the rest. The second kind slides one 2-handle over another.
:::

We have seen one direction. A slide does not change $W_L$, up to a diffeomorphism. The first move adds a copy of $W_{\pm 1}$ of @ex:hndl-framed-unknot by a boundary connected sum, and $\partial W_{\pm 1} = S^3$. We do not prove the other direction [@kirby1978]. It needs families of functions in which critical points are born and die, and we have no tools for this.

::: check chk:hndl-low
1. What is the genus of the splitting of $S^3$ that comes from the function with two critical points? And after adding a standard pair of the indices $1$, $2$?
2. Do a surgery on two points of $S^2$. What are the possible results?
3. Compute $H_1(\partial W_L)$ for the Hopf link with the framings $2$ and $3$.
4. The boundary of $W_L$ is $S^2 \times S^1$. What is $\det Q_L$?
5. Slide one component of the Hopf link with the framings $0$, $0$ over the other one. What is the new matrix?
:::
