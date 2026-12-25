---
title: Solutions
---

## Check yourself

::: answer chk:hcob-opening
1. The upper boundary after the strip consists of two circles, and the lid closes one of them. This circle runs over the strip once. So $D_2 = (1)$ or $D_2 = (-1)$, by the orientation of the core.
2. The space $S^2 \times D^4$ without a small ball is, relative to its inner boundary, a decomposition with one handle of index $2$. The complex $C$ is $\mathbb{Z}$ in degree $2$ and $0$ elsewhere, so $H_2(W, V) = \mathbb{Z}$.
3. Yes. The exact sequence gives $\chi(W) = \chi(V)$. The groups with coefficients in $\mathbb{Z}/2$ vanish too, and by @thm:hndl-duality so does $H_*(W, V'; \mathbb{Z}/2)$. Hence $\chi(W) = \chi(V')$.
:::

::: answer chk:hcob-statement
1. $W$ is compact, since $V$ is closed. It is simply connected, since it has the homotopy type of $V$, and both ends are copies of $V$. The set $V \times 0$ is a deformation retract, so $H_*(W, V) = 0$. The dimension must be at least $6$, so $\dim V \geq 5$.
2. Yes. It is diffeomorphic to $S^{n-1} \times [\frac12, 1]$ by $x \mapsto (x/|x|, |x|)$, if the ball has the centre $\mathbf{0}$ and the radius $\frac12$. So it is an h-cobordism from $S^{n-1}$ to $S^{n-1}$.
3. The row "connected". If $W$ is an h-cobordism and $V$ has two components, then $W$ has two components too, and $V'$ has one in each of them. So apply the theorem to each component.
:::

::: answer chk:hcob-first
1. The 0-handle is the disc, and its belt sphere is its whole boundary circle. The strip joins this circle to the region on the left. So the attaching sphere of the 1-handle consists of two points, and one of them is the point of the circle where the strip ends.
2. The belt sphere of the 0-handle is the whole sphere $\partial D^n$. The attaching sphere has two points. If one lies on $V$ and one on $\partial D^n$, then the intersection is exactly one point, and points are transverse to an open part of the level.
3. For the graph. Since $S$ is transverse to $B = \{ x = 0 \}$, the projection of $S$ to $x$ is a local diffeomorphism at the common point. So near $B$ the sphere $S$ is the graph of a function of $x$.
4. The theorem needs that $h_\beta$ is attached to $Y \cup h_\alpha$. Since all handles of one index are attached at the same time with disjoint images, we can take any order. The others come later and are carried along by the diffeomorphism.
:::

::: answer chk:hcob-whitney
1. The dimension $5$ is used when the disc becomes an embedding (@prop:trnv-discs). The codimension $3$ of $M$ is $s \geq 3$. It is used when the disc is moved away from $M$, since a disc of dimension $2$ misses a submanifold of codimension at least $3$ in general position.
2. The rank of $\xi$ is $r - 1 = 1$ and that of $\zeta$ is $s - 1 = 2$. So one vector $\mathbf{v}_1$ in a bundle of rank $3$ must be extended from the boundary to the disc.
3. The curve belongs to points with $x \neq 0$. The sheet $N$ has only points with $x = 0$ in these coordinates.
4. The frame $\mathbf{v}$ comes back to $q$ along both sides of the lens. The two versions fit only if they have the same orientation, and @eq:hcob-sign-frame says that this means opposite signs. Without the frame there are no coordinates in which both sheets are straight.
:::

::: answer chk:hcob-second
1. We need $2 \leq \lambda$ and $\lambda + 1 \leq 3$. So only $\lambda = 2$.
2. For $\lambda = n - 2$ the attaching sphere has the codimension $2$ in $N$, and its complement need not be simply connected. For $n = 4$ and $\lambda = 2$ attach a 2-handle to $D^4$ along a trivial circle in $S^3$ with the framing $0$. The new boundary is $S^2 \times S^1$, and its group is $\mathbb{Z}$.
3. For $n = 4$ the levels have the dimension $3$. Homotopic circles need not be isotopic there, since there are knots, so @lem:hcob-circles fails. In Step 2 the dual handles have the indices $2$ and $3$, and a cell of dimension $2$ can change the fundamental group. So $N_2$ need not be simply connected.
4. $c_1$ falls by one and $c_3$ grows by one. The signs of both are $-1$, so the alternating sum does not change.
:::

::: answer chk:hcob-matrix
1. The matrix is $I - 3E_{21}$. The first handle slides three times over the second one, each time with the sign $-1$.
2. Its columns are a basis of the free abelian group $C_{\lambda+1}$. So each vector of the standard basis is an integral combination of them. The coefficients form an integral inverse matrix.
3. The next round does not use the old form. It starts again with the fact that the new complex is exact, chooses new elements $b_\alpha$ and slides again. Only the number of $\lambda$-handles counts, and it falls in each round.
4. In Step 3. There the decomposition is read from $V'$, and @thm:hcob-second-cancellation needs that the lower end is simply connected.
:::

::: answer chk:hcob-spheres
1. The group $H_3(W, V) \cong H_3(M, B) = \mathbb{Z}^2$ is not $0$. So @thm:hcob-h-cobordism does not apply. The simply connected ends are no problem.
2. A linear map that keeps the unit sphere is orthogonal. For such a map the formula $\rho u \mapsto \rho \varphi^{-1}(u)$ is a linear map of the disc, so it is a diffeomorphism.
3. The h-cobordism $W$ has the dimension $\dim V + 1$, and the theorem needs that this is at least $6$.
4. The van Kampen theorem uses the pieces $S^2 \times D^k$ and $S^2 \times S^{k-1}$. For $k \geq 3$ the sphere $S^{k-1}$ is simply connected, so both pieces are. For $k = 2$ the piece $P^\circ \times S^1$ has the additional group $\mathbb{Z}$, and the gluing kills it. So the result is the same, but the argument is longer.
:::

::: answer chk:hcob-limits
1. They all have torsion $0$, so by @thm:hcob-s-cobordism each of them is a cylinder $V \times [0, 1]$. In particular each manifold that is h-cobordant to $V$ is diffeomorphic to $V$.
2. By @lem:hcob-elementary each integral matrix with determinant $\pm 1$ is a product of elementary matrices and of a diagonal matrix with entries $\pm 1$. The latter is a matrix $(\pm 1)$ of size $1$, made larger, conjugated by a matrix that exchanges two coordinates. The group is commutative, so its class is $0$ too.
3. Glue a disc $D^4$ to each end of $W$. The result $\Sigma$ is simply connected and has the homology of $S^4$. By assumption it is diffeomorphic to $S^4$. By @thm:tubn-disc we can move one disc to a hemisphere, and then the other one to a small round disc in the opposite hemisphere. So the complement of the two discs is $S^3 \times [0, 1]$. A diffeomorphism of the end $V$ extends to the cylinder as a product, so we can make it the identity on $V$.
:::

::: answer chk:hcob-computing
1. Subtract column $2$ twice from column $1$: $\begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}$. Subtract column $1$ twice from column $2$: $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$. Subtract column $2$ from column $1$. These are three lines and five slides.
2. A slide does not change the determinant, and one change of orientation changes its sign. So the diagonal has the product $2$, and the identity matrix is out of reach. The cokernel has two elements.
3. No. It proves that a list of slides exists for the matrix. The motion of the handles also needs an arc for each slide, and a Whitney disc for each pair of points that must go. The matrix does not know them.
:::

::: answer chk:hcob-g28-link
1. A surgery on a sphere of dimension $\lambda - 1$ in a manifold of dimension $m = n - 1$ is what a $\lambda$-handle does to the boundary. The cobordism is its trace. For the last step we need that the trace, after some more surgeries on its interior, satisfies $H_*(W, V) = 0$. Then @thm:hcob-h-cobordism turns homology into a diffeomorphism.
:::

## Exercises

::: solution exr:hcob-count
1. For a complex of free abelian groups of finite rank the alternating sum of the ranks is that of the homology. The complex $C$ has the ranks $c_\lambda$ and the homology $H_*(W, V) = 0$. So the sum is $0$.
2. The complex $0 \to C_4 \to C_3 \to C_2 \to 0$ is exact. So $D_3$ is onto and has the rank $c_2$, and $D_4$ is injective and has the rank $c_4$. In addition $c_3 = c_2 + c_4$.
3. The complex $0 \to C_4 \to C_3 \to 0$ is exact, so $D_4$ is an isomorphism. Hence $c_3 = c_4$ and $\det D_4 = \pm 1$.
:::

::: solution exr:hcob-one-five
1. The handle $h_2$ slides five times over $h_1$ with the sign $-1$. Each slide subtracts column $1$ from column $2$, so the entry $5$ falls to $0$.
2. $P = \begin{pmatrix} 1 & -5 \\ 0 & 1 \end{pmatrix}$ and $P^{-1} = \begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}$. The second one is $D_{\lambda+1}$ itself, as it must be when $D_{\lambda+1} P = I$.
3. Let $\mathbf{x}$ be the column. Since $D_{\lambda+1} D_{\lambda+2} = 0$, we have $D_{\lambda+1}\mathbf{x} = \mathbf{0}$. The matrix $D_{\lambda+1}$ is invertible, so $\mathbf{x} = \mathbf{0}$.
:::

::: solution exr:hcob-dimensions
1. For $r = 1$, $s = 5$ the theorem says nothing. For $r = 2$, $s = 4$ we need condition 2: the complement of the sphere of dimension $4$ is simply connected. For $r = s = 3$ condition 1 is enough: the ambient manifold is simply connected, so each loop $C \cup C'$ is contractible.
2. The level has the dimension $5$. The attaching spheres of the 3-handles have the dimension $2$, and the belt spheres of the 2-handles have the dimension $6 - 2 - 1 = 3$.
3. The level again has the dimension $5$. Now the attaching spheres of the 4-handles have the dimension $3$, and the belt spheres of the 3-handles have the dimension $2$. So $s = 2$, but the theorem needs $s \geq 3$. We can exchange the names of the two spheres. Then $r = 2$ and $s = 3$, and condition 2 asks whether the complement of the attaching sphere is simply connected. This is what we see from $V'$.
:::

::: solution exr:hcob-cylinder-pair
*Indices $0$ and $1$.* Start with a collar of $V$ and a separate disc, the 0-handle. A strip joins the outer edge of the collar to the disc. The belt sphere is the boundary circle of the disc. The attaching sphere consists of the two ends of the core of the strip, one on the collar and one on the disc. The common point is the end on the disc, and $D_1 = (1)$ or $(-1)$.

*Indices $1$ and $2$.* Attach a strip with both feet to the outer edge of the collar, without a twist. The upper boundary now has two circles, a small one inside and a large one outside. The belt sphere consists of the two middle points of the long sides of the strip. A lid on the small circle gives the annulus. The attaching sphere is the small circle, and it contains exactly one of the two points. So $D_2 = (1)$ or $(-1)$.
:::

::: solution exr:hcob-three-slides
1. Let $h_1$ slide over $h_2$ with the sign $+$, then $h_2$ over $h_1$ with the sign $-$, then $h_1$ over $h_2$ with the sign $+$:
$$ \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
2. A slide multiplies the matrix by $I + mE_{ji}$, whose determinant is $1$. So slides keep the determinant, and here it is $-1$. A change of the orientation of the core of $h_1$ gives the matrix of part 1. Then the three slides follow.
3. The basis goes from $(e_1, e_2)$ to $(e_1 + e_2, e_2)$, then to $(e_1 + e_2, -e_1)$, then to $(e_2, -e_1)$. So the three slides exchange the two handles and turn one of them around.
:::

::: solution exr:hcob-other-side
1. By @thm:coh-uct all groups $H^j(W, V)$ are $0$, since all $H_i(W, V)$ are. The duality gives $H_k(W, V') \cong H^{n-k}(W, V) = 0$, with the roles of $V$ and $V'$ exchanged.
2. Let $C$ be the complex of a decomposition relative to $V$. It is exact and consists of free abelian groups of finite rank. So each $C_\lambda$ is $\ker D_\lambda \oplus C_\lambda'$, and $D_\lambda$ maps $C_\lambda'$ isomorphically onto $\ker D_{\lambda-1}$. Here we use that $\ker D_{\lambda-1}$ is free. So in suitable bases each matrix is $\begin{pmatrix} 0 & I \\ 0 & 0 \end{pmatrix}$. The transposed matrices have this form as well, with the blocks in the opposite order, and they form an exact complex. By @eq:hndl-dual-matrix they are the matrices of the dual decomposition up to signs, and signs change neither kernels nor images.
3. In the proposition $W$ is simply connected, so it is orientable by part 4 of @prop:pdual-orientation-cover, applied to the interior. So part 1 shows that condition 2 implies condition 3. Turn $W$ upside down: the same argument with $V$ and $V'$ exchanged gives the other direction.
:::

::: solution exr:hcob-contractible
1. If $\partial M = \emptyset$, then $M$ is a closed connected oriented manifold and $H_n(M) \cong \mathbb{Z}$ (@thm:pdual-closed). But $n \geq 2$, and $M$ has the homology of a point.
2. By @thm:hndl-duality with $V = \emptyset$ and $V' = \partial M$ we have $H_k(M, \partial M) \cong H^{n-k}(M)$. This is $\mathbb{Z}$ for $k = n$ and $0$ for all other $k$. The exact sequence of the pair with reduced groups gives $\tilde{H}_{k}(\partial M) \cong H_{k+1}(M, \partial M)$ for all $k$, since $\tilde{H}_*(M) = 0$. So $\tilde{H}_{n-1}(\partial M) \cong \mathbb{Z}$, and all other reduced groups are $0$. This is the homology of $S^{n-1}$.
3. By part 2 $H_0(\partial M) = \mathbb{Z}$ and $H_1(\partial M) = 0$. So $\partial M$ is one closed oriented surface with the genus $0$, a sphere (@thm:cw-classification).
:::

::: solution exr:hcob-minus-disc
Let $B = f(D^n)$ and let $c$ be its centre. The set $B \setminus c$ can be pushed along the rays to $\partial B$, so $M$ is a deformation retract of $\Sigma \setminus c$. A point has the codimension $n \geq 3$. By part 2 of @prop:trnv-complement $\pi_1(M) \cong \pi_1(\Sigma \setminus c) \cong \pi_1(\Sigma) = 1$, and $M$ is connected.

By excision $H_k(M, \partial M) \cong H_k(\Sigma, B)$. Since $B$ is contractible, this is $\tilde{H}_k(\Sigma)$. So it is $\mathbb{Z}$ for $k = n$ and $0$ for all other $k$. The manifold $M$ is oriented as a part of $\Sigma$. By duality $H^{j}(M) \cong H_{n-j}(M, \partial M)$, and this is $0$ for $j \geq 1$. The groups $H_j(M)$ are finitely generated. By @thm:coh-uct $\operatorname{Hom}(H_j(M), \mathbb{Z}) = 0$ and $\operatorname{Ext}(H_{j}(M), \mathbb{Z}) = 0$ for each $j \geq 1$. The first equation says that $H_j(M)$ is finite, and then the second one that it is $0$.
:::

::: solution exr:hcob-linear-gluing
1. An orthogonal map of $S^{n-1}$ is the restriction of a linear diffeomorphism of $D^n$. So this is a case of part 2.
2. Let $\varphi = \Phi|_{S^{n-1}}$ with a diffeomorphism $\Phi$ of $D^n$. We use part 2 of @prop:tubn-isotopic-gluing with the first gluing map $\varphi$, the second one $\varphi' = \mathrm{id}$, $\alpha = \mathrm{id}$ on the first disc and $\beta = \Phi^{-1}$ on the second one. The condition is $\varphi' \circ \alpha = \beta \circ \varphi$ on the sphere, and both sides are the identity. So $D^n \cup_\varphi D^n \cong D^n \cup_{\mathrm{id}} D^n$. The latter is $S^n$ with its two hemispheres.
3. Let $\psi_t$ be an isotopy from $\mathrm{id}$ to $\psi$ through diffeomorphisms. Then $\varphi \circ \psi_t$ is an isotopy from $\varphi$ to $\varphi\psi$. By part 1 of the same proposition the two manifolds are diffeomorphic.
:::

::: solution exr:hcob-four-handles
*The cobordism.* Take two disjoint closed discs $B_1$ and $B_2$ in $M$, and let $W$ be the rest without their interiors. It is a cobordism from $V = \partial B_1$ to $V' = \partial B_2$, both spheres $S^5$. As in @exr:hcob-minus-disc $W$ is simply connected. Let $M_2 = M \setminus \operatorname{int} B_2$. The group $H_k(M, M_2) \cong H_k(B_2, \partial B_2)$ is $\mathbb{Z}$ for $k = 6$ and $0$ for all other $k$, and $H_6(M) \to H_6(M, M_2)$ is an isomorphism. So $H_k(M_2) \cong H_k(M)$ for $k \leq 5$, and $H_6(M_2) = 0$. By excision $H_k(W, V) \cong H_k(M_2, B_1) = \tilde{H}_k(M_2)$. This is $\mathbb{Z}^2$ for $k = 3$ and $0$ for all other $k$.

*Index $2$.* By @prop:hcob-index-0-1 $W$ has a decomposition with the indices $2$, $3$, $4$ only. Since $H_2(W, V) = 0$, the map $D_3$ is onto. Step 2 of the proof of the h-cobordism theorem uses nothing else for $\lambda = 2 = n - 4$. So it removes all 2-handles, each with a 3-handle.

*Index $4$.* Turn $W$ upside down. The 4-handles are now 2-handles. By @thm:hndl-duality and @thm:coh-uct $H_2(W, V') \cong H^4(W, V) \cong \operatorname{Hom}(H_4(W, V), \mathbb{Z}) \oplus \operatorname{Ext}(H_3(W, V), \mathbb{Z}) = 0$, since $H_3(W, V)$ is free. So the same step removes them. No handles of a new index come in.

*The end.* Only 3-handles are left. All matrices are $0$, so their number is the rank of $H_3(W, V)$, and this is $2$. Now $B_1$ is a 0-handle, and $B_2$, attached at the end along its whole boundary, is a 6-handle. So $M$ has four handles.
:::

::: solution exr:hcob-slice-exterior
Let $D = D^{n+3}$, and let $T \cong \Delta \times D^2$ be the closed tube. The normal bundle of $\Delta$ is trivial, since $\Delta$ is contractible.

1. By excision $H_k(D, X) \cong H_k(T, \Delta \times S^1) \cong H_k(D^2, S^1)$. This is $\mathbb{Z}$ for $k = 2$ and $0$ for all other $k$. Since $D$ is contractible, $\tilde{H}_{k-1}(X) \cong H_k(D, X)$. So $H_1(X) = \mathbb{Z}$, and all higher groups are $0$. The generator is the boundary of the generator of $H_2(D^2, S^1)$: a small circle $x \times S^1$ around $\Delta$.
2. In $S = S^{n+2}$ we get $H_k(S, Y) \cong H_k(K \times D^2, K \times S^1)$. It is $\mathbb{Z}$ for $k = 2$ and for $k = n + 2$, and $0$ for all other $k$, since $K \cong S^n$. (For $k = 2$ and $k = n+2$ the classes are $\text{point} \times D^2$ and $K \times D^2$.) In the sequence of $(S, Y)$ the map $H_{n+2}(S) \to H_{n+2}(S, Y)$ sends the fundamental class to the generator $[K \times D^2]$. So it is an isomorphism. The other groups $\tilde{H}_k(S)$ are $0$. So $\tilde{H}_1(Y) \cong H_2(S, Y) = \mathbb{Z}$, and all other reduced groups are $0$. The generator is a small circle around $K$, and in $X$ it is also a small circle around $\Delta$. So $H_*(Y) \to H_*(X)$ is an isomorphism, and $H_*(X, Y) = 0$.
:::

::: solution exr:hcob-surface-curves
*The circle.* Take a circle $a_1$ in $F_1$ that does not separate $F_1$, and such a circle $a_2$ in $F_2$. Join them by a narrow band that crosses $M$ once. The two circles without the ends of the band, together with the two long sides of the band, form a circle $N$. It meets $M$ in two points, one on each side of the band. Since $M$ is the boundary of $F_1$, its class is $0$, and $I(M, N) = 0$. So the signs are opposite. With suitable orientations $[N] = [a_1] + [a_2]$, since the chain $N - a_1 - a_2$ is the boundary of the band up to sign.

*No isotopy.* Suppose that $\Phi_1(M) \cap N = \emptyset$ for an isotopy $\Phi$ of $F$. Then $N' = \Phi_1^{-1}(N)$ does not meet $M$. It is connected, so it lies in $F_1$ or in $F_2$. Its class is equal to $[N]$, since $\Phi_1$ is homotopic to the identity. But $H_1(F) = H_1(F_1) \oplus H_1(F_2)$, and $[N]$ has the components $[a_1] \neq 0$ and $[a_2] \neq 0$. So $[N]$ lies in none of the two summands. This is a contradiction.

*The hypothesis.* The two points cut $N$ into an arc in $F_1$ and an arc in $F_2$. Close one of them with an arc $C$ of $M$. The loop is homologous to $\pm a_1$ or to $\pm a_2$, since $[M] = 0$. So it is not contractible in $F$, and there is no disc between the arcs.
:::

::: solution exr:hcob-schoenflies
*Two parts.* Let $\tau$ be a short arc that crosses $S$ once, transversally. Suppose that a path in $S^n \setminus S$ joins its two ends. Together they form a loop that meets $S$ in one point. But the loop is contractible in $S^n$, so its intersection number with $S$ modulo $2$ is $0$. This is a contradiction. So the two sides of $S$ near each point belong to different components of $S^n \setminus S$. The normal bundle of $S$ is a line bundle on a simply connected space, so it is trivial, and $S$ has two sides. Each component of the complement has points near $S$. So there are exactly two components. Let $M_1$ and $M_2$ be their closures, compact manifolds with the boundary $S$.

*The groups.* The sphere $S$ is simply connected. By @thm:svk-van-kampen, with small collars, $\pi_1(M_1) * \pi_1(M_2) \cong \pi_1(S^n) = 1$. So both groups are trivial.

*Homology.* The sequence of Mayer and Vietoris has the part
$$ H_{k+1}(S^n) \to H_k(S) \to H_k(M_1) \oplus H_k(M_2) \to H_k(S^n) . $$
For $1 \leq k \leq n - 2$ the second and the fourth group are $0$, so $H_k(M_i) = 0$. For $k = n - 1$ the last group is $0$, so $H_{n-1}(S)$ maps onto the sum. But the fundamental class of $S = \partial M_i$ is the boundary of the fundamental class of $M_i$. So it goes to $0$ in both groups, and $H_{n-1}(M_i) = 0$. Finally $H_n(M_i) = 0$, since $M_i$ has a boundary. So $M_i$ has the homology of a point.

*The end.* $M_i$ and $\partial M_i \cong S^{n-1}$ are simply connected, and $n \geq 6$. By @thm:hcob-disc $M_i \cong D^n$.
:::

::: solution exr:hcob-no-one-handles
1. Take two disjoint discs $B_1$ and $B_2$ in $M$, and let $W$ be the rest without their interiors. As in @exr:hcob-minus-disc $W$ is simply connected. Its ends are spheres of dimension $n - 1 \geq 4$, so they are connected. By @prop:hcob-index-0-1 $W$ has a decomposition with indices between $2$ and $n - 2$. With $B_1$ as 0-handle and $B_2$ as $n$-handle we get one of $M$.
2. The numbers are $c_0 = 1$, $c_2$, $c_3$, $c_5 = 1$. A closed manifold of odd dimension has the Euler characteristic $0$ (@prop:pdual-odd-euler). So $1 + c_2 - c_3 - 1 = 0$, and $c_2 = c_3$. Since $C_1 = 0$, we have $H_2(M) = C_2 / D_3 C_3$. It is the cokernel of the square matrix $D_3$.
3. Up to homotopy $M$ is a point with cells of dimension at least $2$ (@lem:hndl-core). A space that comes from a point by cells of dimension at least $2$ is connected, and its fundamental group is a quotient of the trivial group (@thm:svk-attach-cell, @prop:svk-higher-cells).
:::

::: solution exr:hcob-with-boundary
We say what changes from one step to the next. A *level* is now a compact manifold with the boundary $\partial V$, and nothing happens near this boundary.

*Decomposition.* Take a Morse function $f \colon W \to [0, 1]$ that is $0$ on $V$ and $1$ on $V'$ and that is the second coordinate on $Q$. To get it start with this function near $Q$, extend it, and make it a Morse function by a change away from the boundary. The gradient-like field is tangent to $Q$. So $W$ is $V \times [0, 1]$ with handles that are attached in the interior of the levels, and $Q$ is part of the collar.

*Topology.* The interior of a level is a manifold without boundary with the same fundamental group. So @prop:trnv-complement, @lem:hcob-levels, the Whitney trick and @lem:hcob-circles are used in the interiors. All isotopies have compact support there. The first cancellation theorem changes only a neighbourhood of a ball in the interior.

*Homology.* The matrices compute $H_*(W, V)$ as before. For the dual decomposition the duality reads $H_k(W, V') \cong H^{n-k}(W, V)$ again. The proof with the matrices @eq:hndl-dual-matrix does not change, since all handles lie in the interior. As a check with the general theorem: $V \cup Q$ has $V$ as a deformation retract.

*The end.* The Steps 1 to 4 of the proof of the h-cobordism theorem now give a decomposition without handles. The flow of the field gives a diffeomorphism $W \cong V \times [0, 1]$, and on $Q$ it follows the lines $x \times [0, 1]$. So it extends the given diffeomorphism of $Q$. The boundary $\partial V$ can have any number of components. The proof never uses paths in $\partial V$.

For details see [@kosinski1993, Chapter 8].
:::

::: solution exr:hcob-mazur
1. $S^1 \times D^3$ is a circle up to homotopy. By @lem:hndl-core $M$ is, up to homotopy, this circle with a 2-cell. The attaching map $K \to S^1 \times D^3$ is homotopic to the identity of the circle. So $M$ is homotopy equivalent to $D^2$, and it is contractible. In particular $M$ is orientable. By @exr:hcob-contractible $\partial M$ has the homology of $S^3$.
2. $S^1 \times D^3$ is $D^4$ with a 1-handle, and the belt sphere of the handle is $\mathrm{pt} \times S^2$. The circle $S^1 \times \mathrm{pt}$ meets it in one point, transversally. By @thm:hcob-first-cancellation $M \cong D^4$, whatever the framing is.
3. The circle $K$ of [@mazur1961] runs over the 1-handle three times, twice in one direction and once in the other one, and it is linked with itself. Mazur shows for one framing that the group of $\partial M$ is not trivial. Laudenbach shows more [@laudenbach1979]. If $K$ meets some sphere $\mathrm{pt} \times S^2$ in at most three points and is not isotopic to $S^1 \times \mathrm{pt}$, then the group is not trivial, whatever the framing is. He shows that Mazur's circle is of this kind. We do not repeat these proofs. The boundary of $D^4$ is $S^3$, which is simply connected. A homeomorphism of manifolds maps boundary to boundary (@cor:exc-boundary), so $M$ is not homeomorphic to $D^4$.
4. $M \times [0, 1]$, with smooth corners, is $S^1 \times D^4$ with a 2-handle along $K$, now in the boundary $S^1 \times S^3$ of dimension $4$. By @lem:hcob-circles $K$ is isotopic to $S^1 \times \mathrm{pt}$ in this manifold. As in part 2 the handles cancel, and the result is $D^5$. The dimension of $M \times [0, 1]$ is $5$, so @thm:hcob-disc does not apply. But there is only one pair of handles, and the first cancellation theorem has no condition on the dimension.
:::

::: solution exr:hcob-random-matrices
All 500 matrices reach the identity, and each list passes @alg:hcob-check. The table in @sec:hcob-computing has our values. The mean number of lines grows from $3.5$ for size $2$ to $67.1$ for size $8$, about as fast as $c^2$.

At the start the largest entries have two or three digits. On the way they grow with the size: for size $4$ up to four digits, for size $8$ up to ten. The reason is Step 4. It subtracts a large multiple of column $k$, and the rows below row $k$ get this multiple of the entries of column $k$. Your numbers depend on the random numbers. The size of the entries should be similar.

The function `TestRandom` in `examples/G9/hcobordism` makes this experiment.
:::

::: solution exr:hcob-lean-matrices
The matrix $S$ is a product of three elementary matrices, and $T$ is itself elementary. So the closure contains both generators that Mathlib knows. The equation for $S$ is the list of three slides for the matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. All matrices here have fixed integer entries, so `decide` proves the equations between them.

```lean
import Mathlib.LinearAlgebra.Matrix.FixedDetMatrices

open Matrix ModularGroup Subgroup
open scoped MatrixGroups

def upper (m : ℤ) : SL(2, ℤ) := ⟨!![1, m; 0, 1], by simp [Matrix.det_fin_two]⟩

def lower (m : ℤ) : SL(2, ℤ) := ⟨!![1, 0; m, 1], by simp [Matrix.det_fin_two]⟩

theorem S_eq : S = upper (-1) * lower 1 * upper (-1) := by
  decide

theorem slides_generate :
    closure {upper 1, lower 1} = (⊤ : Subgroup SL(2, ℤ)) := by
  have hU : upper 1 ∈ closure {upper 1, lower 1} := subset_closure (by simp)
  have hL : lower 1 ∈ closure {upper 1, lower 1} := subset_closure (by simp)
  have hi : upper (-1) = (upper 1)⁻¹ := eq_inv_of_mul_eq_one_left (by decide)
  have hT : T = upper 1 := by decide
  rw [eq_top_iff, ← SpecialLinearGroup.SL2Z_generators, closure_le]
  rintro A (rfl | rfl)
  · rw [S_eq, hi]
    exact mul_mem (mul_mem (inv_mem hU) hL) (inv_mem hU)
  · rw [hT]
    exact hU
```
:::
