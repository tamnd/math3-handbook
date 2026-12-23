---
title: Solutions
---

## Check yourself

::: answer chk:hndl-opening
1. The disc with two plain strips side by side has three boundary circles. So we need three lids. The surface is a sphere, with $\chi = 1 - 2 + 3 = 2$.
2. One edge. A thread along it passes all four sides of the strips before it comes back.
3. It is a ball $D^n$ for each $\lambda$, after the corners are rounded. The bricks differ only in the part of the boundary that we glue.
4. Both have one disc and one strip, so $\chi = 1 - 1 = 0$.
:::

::: answer chk:hndl-handles
1. Attaching sphere and belt sphere are $S^0$ and $S^2$ for the index $1$, $S^1$ and $S^1$ for the index $2$, $S^2$ and $S^0$ for the index $3$.
2. That proposition glues along whole boundary components. The two ends of a strip are intervals in the boundary circles, and at the ends of these intervals the result has corners at first.
3. The angle $3\pi/2$: half a turn from the side of $W$ and a quarter turn from the brick.
4. In Step 2 and in Step 3. In Step 2 the field must cross the rounded corner from inside to outside, and for this both $\eta s > 0$ and $\eta t > 0$ are used. In Step 3 a flow line that has left the handle must not come back.
5. Two. By part 3 of @prop:hndl-isotopy the framings correspond to the homotopy classes of maps $S^1 \to \mathrm{O}(1) = \{ \pm 1 \}$. They give the same result, since the reflection $y \mapsto -y$ of $D^1$ extends to the brick.
:::

::: answer chk:hndl-morse
1. On the side $|\mathbf{x}|^2 = \varepsilon$ of the product we have $f = c - \varepsilon + |\mathbf{y}|^2$. This is more than $c - \varepsilon$ for $\mathbf{y} \neq \mathbf{0}$, so only the attaching sphere lies on the level $c - \varepsilon$. With the factor the whole side $|x| = 1$ lies on this level, by @eq:hndl-morse-level.
2. An $n$-handle. A component of the level set that is a small sphere $S^{n-1}$ shrinks to a point and disappears.
3. By the definition it is a product, $W \cong V \times [0, 1]$.
4. Yes. The handles come in the order of the critical values, and two Morse functions can have the critical points in different orders. @thm:hndl-rearrangement puts them in the order of the indices.
:::

::: answer chk:hndl-order
1. In the dimension count. For $\mu = \lambda + 1$ the dimensions of the attaching sphere and the belt sphere add up to $\dim N$. A transverse map does not miss the belt sphere but meets it in finitely many points.
2. The lid becomes a disc, the disc becomes a lid, and the strip becomes a strip. The surface is the same, so the strip has a half turn again. We get a decomposition of the same form.
3. The 1-handle must join the ball to the collar $V \times [0, 1]$, since $W$ is connected. So $V$ is connected, and $W \cong V \times [0, 1]$ by @ex:hndl-ball-pair.
4. No. The function of @prop:hndl-function has a maximum on a closed manifold, so there is at least one 3-handle.
:::

::: answer chk:hndl-complex
1. For each strip with a half turn the lid runs over it twice in the same direction. So $D_1 = 0$ and $D_2 = \begin{pmatrix} 2 \\ 2 \end{pmatrix}$ for suitable orientations. Hence $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$ and $H_2 = 0$.
2. The sign at a crossing needs an orientation of the attaching sphere and one of the normal space of the belt sphere. The orientations of the cores give both of them.
3. The transpose. By @eq:hndl-dual-matrix $D_2^* = (-1)^{\lambda+1} D_2^{\mathsf{T}} = D_2^{\mathsf{T}}$.
4. $H_2(W) = \mathbb{Z}$, and $H_1(W, \partial W) \cong H^3(W) = 0$ by @eq:hndl-duality, since $W$ has no handles of index $3$ and $H_2(W)$ is free.
5. No. Its Euler characteristic is $2 + 3 = 5$, and by @eq:hndl-euler-boundary the Euler characteristic of a boundary is even.
:::

::: answer chk:hndl-slides
1. It is twisted. It runs once through the half turn of $h_j$ in addition to its own way.
2. $D_\lambda' D_{\lambda+1}' = D_\lambda P P^{-1} D_{\lambda+1} = D_\lambda D_{\lambda+1} = 0$.
3. Then $v$ and $w$ in @eq:hndl-finger-chart have at least one coordinate each. We can turn the frame along the arc such that one direction of $v$ and one of $w$ change their signs. The determinant keeps its sign, and the sphere $S_i$ arrives at $B_j$ with the other orientation.
4. $D_1$ gets a new column with zeros, since both ends of the new 1-handle lie on the same component of the 0-handles. $D_2$ gets a new row and a new column, with $\pm 1$ where they meet and $0$ elsewhere. $D_3$ gets a new row, and it is $0$ since $D_2D_3 = 0$.
:::

::: answer chk:hndl-surfaces
1. Follow the edges by the rule of @fig:hndl-surface-edges. There are two boundary circles. So one lid is not enough. With two lids $\chi = 1 - 2 + 2 = 1$, and the surface is $\mathbb{R}P^2$.
2. By @lem:hndl-three-bands each torus counts as two projective planes. So it is $\#^5 \, \mathbb{R}P^2$, with $\chi = -3$.
3. In the case where all strips are plain. If no strip $b$ had its feet on the two different boundary circles of the annulus, then $\partial A$ would have at least two components.
4. No. A slide is a diffeomorphism of the disc with its strips, and the number of boundary circles is an invariant.
:::

::: answer chk:hndl-low
1. The function gives a 0-handle and a 3-handle, so two balls and the genus $0$. A standard pair of the indices $1$ and $2$ gives the genus $1$.
2. Two discs are replaced by a tube. The result is a torus if the tube respects the orientation, and a Klein bottle if it does not.
3. $\det \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix} = 5$, and a matrix with an entry $1$ has a cyclic cokernel. So the group is $\mathbb{Z}/5$.
4. The determinant is $0$, since $H_1(S^2 \times S^1) = \mathbb{Z}$ is infinite.
5. By @eq:hndl-slide-form it is $\begin{pmatrix} \pm 2 & 1 \\ 1 & 0 \end{pmatrix}$. The framing of the component that moves is now $\pm 2$.
:::

::: answer chk:hndl-computing
1. We have $D_2 = 3 \cdot (1, 2)^{\mathsf{T}}$, and $(1, 2)$ is a part of a basis of $\mathbb{Z}^2$. So $H_1 = \mathbb{Z}/3 \oplus \mathbb{Z}$, and $h_1 + 2h_2$ generates the finite part.
2. The row of $g_2$. It becomes row $2$ minus row $1$.
3. We do not know. The entry counts the crossings with signs. There can be three crossings with the signs $+$, $+$, $-$, and a standard pair has only one crossing. Chapter 9 removes the extra crossings, under some conditions.
:::

::: answer chk:hndl-g18-link
1. The 4-manifold is the boundary connected sum $W_L \natural W_{L'}$, so the new boundary is $\partial W_L \# \partial W_{L'}$. The linking matrix has the blocks $Q_L$ and $Q_{L'}$ on the diagonal and $0$ elsewhere, since separated knots are not linked.
:::

## Exercises

::: solution exr:hndl-annulus-mobius
1. A disc with one plain strip is an annulus, and a disc with one twisted strip is a Möbius band. We need a 0-handle, and without a second handle we get a disc. So two handles are the least number.
2. Relative to one circle $V$ the annulus is a collar of $V$, and no handle is needed. Let $V$ consist of both circles. By @eq:hndl-euler $0 = c_0 - c_1 + c_2$. The annulus has no boundary component outside of $V$, so a function on it has a maximum inside and $c_2 \geq 1$. Hence $c_1 \geq 1$. One 1-handle and one 2-handle are enough: turn the decomposition of part 1 upside down (@prop:hndl-dual). The strip joins the two collars, and the lid closes the hole.
:::

::: solution exr:hndl-extreme-index
For the index $0$ the attaching sphere is empty and the belt sphere is the whole sphere $S^{n-1}$, the boundary of a new ball. For $n \geq 2$ the upper boundary gets one new component.

For the index $n$ the attaching sphere is $S^{n-1}$ and the belt sphere is empty. The handle covers a whole component of the upper boundary, and this component goes away.

For $n = 1$ the sphere $S^0$ consists of two points, so two components come or go.
:::

::: solution exr:hndl-count
1. A closed manifold of odd dimension has $\chi = 0$ (@prop:pdual-odd-euler). So $1 - 5 + c_2 - 1 = 0$ and $c_2 = 5$.
2. $\chi = 1 + b + 1 = b + 2$. There are no two indices that differ by $1$, so all maps $d$ are $0$. The groups are $\mathbb{Z}$, $0$, $\mathbb{Z}^b$, $0$, $\mathbb{Z}$.
3. By @thm:hndl-boundary-operator $H_\lambda$ is a quotient of a subgroup of $\mathbb{Z}^{c_\lambda}$, so $c_\lambda$ is at least the rank of $H_\lambda$. These ranks are $1$, $2g$, $1$. So there are at least $2g + 2$ handles, and a disc with $2g$ strips and a lid has this number.
:::

::: solution exr:hndl-dual-projective
1. The dual decomposition has one handle of each index again. Its strip has a half turn, since the surface is $\mathbb{R}P^2$. So by @ex:hndl-projective-plane $D_1^* = (0)$ and $D_2^* = (\pm 2)$.
2. With $n = 2$ the formula would give $D_2^* = -D_1^{\mathsf{T}} = (0)$ and $D_1^* = D_2^{\mathsf{T}} = (\pm 2)$. Both are false. The proof of @eq:hndl-dual-matrix orients the core of the dual handle with the help of an orientation of $W$, and $\mathbb{R}P^2$ has none. With coefficients in $\mathbb{Z}/2$ no orientation is needed, and all four matrices are $0$.
:::

::: solution exr:hndl-sphere-product
1. Cut each sphere into two discs, $S^p = D_-^p \cup D_+^p$ and $S^q = D_-^q \cup D_+^q$. The piece $D_-^p \times D_-^q$ is a ball, the 0-handle.

   The piece $D_+^p \times D_-^q$ is a $p$-handle. Its attaching sphere is $\partial D_-^p \times 0$. After this step we have $S^p \times D_-^q$, with the boundary $S^p \times \partial D_-^q$. The piece $D_-^p \times D_+^q$ is a $q$-handle, attached along $D_-^p \times \partial D_+^q$, and its attaching sphere is $0 \times \partial D_-^q$. The last piece $D_+^p \times D_+^q$ is attached along its whole boundary. So it is a $(p+q)$-handle.

   The two attaching spheres lie in $S^{p+q-1} = \partial(D_-^p \times D_-^q)$. They are the spheres $S^{p-1}$ and $S^{q-1}$ in the two factors of $\mathbb{R}^p \times \mathbb{R}^q$. They bound the discs $D_-^p \times 0$ and $0 \times D_-^q$, and these discs meet in one point, transversally. So the two spheres are linked once, like the two circles of the Hopf link for $p = q = 2$.

2. Let $n = p + q$. The manifold $S^p \times S^q$ is closed and orientable. It is also connected, and there is one $n$-handle. So $H_n = \mathbb{Z}$ is the kernel of $D_n$, and $D_n = 0$. For the same reason $D_1 = 0$: there is one 0-handle, and $H_0 = \mathbb{Z}$.

   If $\lambda$ is neither $1$ nor $n$, then $D_\lambda$ can be different from $0$ only for $\{ \lambda - 1, \lambda \} = \{ p, q \}$. Then the belt sphere of the handle of index $\lambda - 1$ and the attaching sphere of the other one do not meet. Let $q = p + 1$, for example. The belt sphere of the $p$-handle lies in $\operatorname{int} D_+^p \times \partial D_-^q$, and the attaching sphere of the $q$-handle lies in $D_-^p \times \partial D_-^q$. For $p = q + 1$ exchange the two factors.

   So the homology is free, with one generator in each of the degrees $0$, $p$, $q$ and $p + q$. For $p = q$ this means $\mathbb{Z}^2$ in the degree $p$.
:::

::: solution exr:hndl-torus-slope
1. Let $S$ be the curve. The numbers $p$ and $q$ are coprime, so $(p, q)$ is a column of a matrix in $\mathrm{GL}_2(\mathbb{Z})$. This matrix gives a diffeomorphism of the torus that maps $S^1 \times 1$ to $S$. So the torus cut along $S$ is an annulus. The 2-handle closes its two ends with two discs, so $\partial W$ is a sphere.
2. $W$ has one 0-handle, one 1-handle and one 2-handle. By @thm:svk-attach-cell $\pi_1(W) = \mathbb{Z}/p$. This is $\mathbb{Z}$ for $p = 0$. The matrices are $D_1 = (0)$ and $D_2 = (p)$. So $H_2(W) = 0$ for $p \geq 1$ and $H_2(W) = \mathbb{Z}$ for $p = 0$.
3. Glue a 3-handle to the sphere $\partial W$. The 2-handle and the 3-handle together form a second solid torus whose meridian is $S$. By @ex:hndl-lens-matrices the closed manifold is $S^3$ for $p = 1$ and the lens space $L(p, q)$ for $p \geq 2$. For $p = 0$ the curve $S$ is a meridian of $V$, and by @ex:tubn-solid-tori we get $S^2 \times S^1$. So $W$ is this manifold without an open ball. For $S^3$ the rest is a ball, by the remark after @cor:tubn-disc-complement.
:::

::: solution exr:hndl-surface-one-disc
Take a decomposition of the surface with discs, strips and lids. Let $\Gamma$ be the graph with one vertex for each disc and one edge for each strip.

*The graph is connected.* Each lid is glued along one circle, so without the lids the surface is still connected. The union of the discs and strips is connected exactly if $\Gamma$ is.

*One step.* If there are two or more discs, then some strip $h$ joins two different discs $D_1$ and $D_2$, since $\Gamma$ is connected. Draw them: $D_1 \cup h \cup D_2$ is again a disc. The ends of all other strips lie on the boundary of this new disc, and the lids stay as they are. We have one disc and one strip less, and the graph is still connected. After finitely many steps there is one disc.

*From above.* Now read the picture upside down. The lids are discs, the strips are strips and the disc is a lid. By the same steps the number of lids goes down to one. Each step removes one lid and one strip, and the number of discs does not change.
:::

::: solution exr:hndl-simply-connected
1. If $\pi_1(\Sigma)$ is trivial, then $H_1(\Sigma) = 0$. Let $\Sigma$ be a disc with $k \geq 1$ strips and one lid. Then $D_1 = 0$, and $D_2$ has one column with $k$ entries. For $k \geq 2$ the group $H_1 = \mathbb{Z}^k / D_2\mathbb{Z}$ is infinite. For $k = 1$ the strip is twisted, since one lid closes the surface. So $H_1 = \mathbb{Z}/2$. Hence $k = 0$, and $\Sigma$ is $S^2$. In the list @eq:hndl-surface-list all other surfaces have $k \geq 1$.
2. By @prop:hndl-one-zero-handle with $V = \emptyset$ and $V' = \partial F$ the surface $F$ has a decomposition with one 0-handle and no 2-handles. Let $c$ be the number of the 1-handles. By @lem:hndl-core $F$ has the homotopy type of a graph with one vertex and $c$ edges, so $\pi_1(F)$ is free with $c$ generators. It is trivial, so $c = 0$. Hence $F$ is a 0-handle, a disc.
:::

::: solution exr:hndl-boundary-sum
Let $X = W \natural W'$. The sets $\operatorname{int} W$ and $\operatorname{int} W'$ are disjoint open sets of $\operatorname{int} X$. Extension by zero of classes with compact support gives maps
$$ e \colon H^{2k}(W, \partial W) \to H^{2k}(X, \partial X) , \qquad e' \colon H^{2k}(W', \partial W') \to H^{2k}(X, \partial X) . $$

*They form a basis.* By the naturality of the cap product $D(e(a)) = i_*D(a)$ with the inclusion $i \colon W \to X$, and the same holds for $e'$. Up to homotopy $X$ is $W$ and $W'$ with an arc that joins them. So $H_{2k}(X) = H_{2k}(W) \oplus H_{2k}(W')$. Since $D$ is an isomorphism for all three manifolds, $e \oplus e'$ is an isomorphism.

*The products.* We have $e(a) \smile e(b) = e(a \smile b)$, and $e$ keeps the value on the class of the orientation. So $Q_X(e(a), e(b)) = Q_W(a, b)$. The classes $e(a)$ and $e'(a')$ have disjoint supports, and their product is $0$. So $Q_X = Q_W \oplus Q_{W'}$. Over $\mathbb{R}$ choose a diagonal matrix for each of the two forms and count the signs: $\sigma(X) = \sigma(W) + \sigma(W')$.

*The link.* Put $L$ and $L'$ into two disjoint balls of $S^3$, with the same framings. The 0-handle is $D^4 = D^4 \natural D^4$, and the handles of $L$ and of $L'$ are attached to different parts. So this link gives $W_L \natural W_{L'}$.
:::

::: solution exr:hndl-free-group
1. By @lem:hndl-core $W$ has the homotopy type of a ball with $g$ arcs. Shrink the ball to a point. We get a wedge of $g$ circles, and its fundamental group is free with $g$ generators (@prop:svk-wedge).
2. The group $\pi_1(T^2 \times [0, 1]) = \mathbb{Z}^2$ is commutative and not cyclic. A free group is commutative only if it has at most one generator, and then it is cyclic. So the thick torus is excluded. For a closed 3-manifold $M$ the group $H_3(M; \mathbb{Z}/2)$ is not $0$. The homotopy type of a graph would give $0$.
:::

::: solution exr:hndl-lens-sum
1. Let $W$ be $L(p, q)$ without an open ball and $W'$ the same for $L(p', q')$. Take their decompositions with the handles of index $0$, $1$, $2$ of @exr:hndl-torus-slope. The sum is $M = W \cup (S^2 \times [0, 1]) \cup W'$.

   Cut the sphere into two discs, $S^2 = D_- \cup D_+$. The piece $D_- \times [0, 1]$ is a 1-handle that joins $W$ and $W'$. The piece $D_+ \times [0, 1]$ is a ball that is attached along its whole boundary, a 3-handle. The two 0-handles and the joining 1-handle form a ball (@ex:hndl-ball-pair). The handles of $W$ and those of $W'$ are attached to different parts of its boundary.

   So we have one 0-handle, two handles of index $1$, two of index $2$ and one 3-handle. The attaching circle of each 2-handle runs only over the 1-handle of its own part. Hence
   $$ D_1 = 0 , \qquad D_2 = \begin{pmatrix} p & 0 \\ 0 & p' \end{pmatrix} , \qquad D_3 = 0 , $$
   where $D_3 = 0$ since $M$ is closed and oriented. The homology is $\mathbb{Z}$, $\mathbb{Z}/p \oplus \mathbb{Z}/p'$, $0$, $\mathbb{Z}$.

2. Let $h_1, h_2$ be the 2-handles and $g_1, g_2$ the 1-handles. One possible list is this one, and `TestSum` in `examples/G9/handles` repeats it:

   | Slide | Times | Matrix after it |
   | --- | --- | --- |
   | $h_2$ over $h_1$ | $1$ | $\begin{pmatrix} 2 & 2 \\ 0 & 3 \end{pmatrix}$ |
   | $g_1$ over $g_2$ | $1$ | $\begin{pmatrix} 2 & 2 \\ -2 & 1 \end{pmatrix}$ |
   | $h_1$ over $h_2$ | $2$ | $\begin{pmatrix} 6 & 2 \\ 0 & 1 \end{pmatrix}$ |
   | $g_2$ over $g_1$ | $2$ | $\begin{pmatrix} 6 & 0 \\ 0 & 1 \end{pmatrix}$ |

   So $H_1(M) = \mathbb{Z}/6$, and $M$ and $L(6, 1)$ have the same homology.

3. No. By @thm:svk-attach-cell $\pi_1(M)$ has two generators $a$, $b$ and the relations $a^2 = b^3 = 1$. The rule $a \mapsto (1\,2)$, $b \mapsto (1\,2\,3)$ defines a homomorphism onto the symmetric group $S_3$. So $\pi_1(M)$ is not commutative, but $\pi_1(L(6, 1)) = \mathbb{Z}/6$ is.
:::

::: solution exr:hndl-heegaard-genus
1. Take the decomposition and the parts $H_1$ and $H_2$ from the proof of @prop:hndl-heegaard, with $g$ handles of index $1$ and $g'$ of index $2$. By @eq:hndl-euler-boundary with $n = 3$
   $$ \chi(\Sigma) = 2\chi(H_1) = 2(1 - g) , \qquad \chi(\Sigma) = 2\chi(H_2) = 2(1 - g') . $$
   So $g = g'$ and $\chi(M) = 1 - g + g' - 1 = 0$. This count uses no orientation.

2. The handlebody $H_2$, seen from $\Sigma$, consists of handles of the indices $2$ and $3$. So $M$ comes from $H_1$ by attaching cells of the dimensions $2$ and $3$, up to homotopy. By @thm:svk-attach-cell and @prop:svk-higher-cells $\pi_1(M)$ is a quotient of $\pi_1(H_1)$, a free group with $g$ generators (@exr:hndl-free-group). So the images of these generators generate $\pi_1(M)$. For $T^3$ the group is $\mathbb{Z}^3$, and its quotient $(\mathbb{Z}/2)^3$ cannot be generated by fewer than three elements.

3. On $T^3 = \mathbb{R}^3/\mathbb{Z}^3$ take $f(x, y, z) = \cos 2\pi x + \cos 2\pi y + \cos 2\pi z$. The critical points have all coordinates in $\{ 0, \frac12 \}$. They are nondegenerate, and the index is the number of the coordinates $0$. So the values are $-3$ for one point of index $0$, $-1$ for three points of index $1$, $1$ for three of index $2$ and $3$ for one of index $3$. By @thm:hndl-morse $\{ f \leq 0 \}$ is a ball with three 1-handles, and it is orientable. So it is $V_3$ by @ex:hndl-solid. The translation by $(\frac12, \frac12, \frac12)$ changes the sign of $f$ and exchanges it with $\{ f \geq 0 \}$. So the surface $f = 0$ gives a splitting of genus $3$.
:::

::: solution exr:hndl-hopf-attaching
1. The small ball is $\{ |z_0|^2 + |z_1|^2 < \delta |z_2|^2 \}$. On $W$ the pair $(z_0, z_1)$ is not $0$. So $([z_0, z_1, z_2], t) \mapsto [z_0, z_1, (1 - t)z_2]$ is a deformation retraction of $W$ onto the line $z_2 = 0$. The 4-handle is the ball with the coordinates $(z_0/z_2, z_1/z_2)$, and its boundary is a sphere $S^3$ around $0$. The retraction sends the point $(z_0, z_1)$ of this sphere to $[z_0, z_1]$.
2. We have $\varphi_1(z, y) = z \cdot (\sqrt{1 - r^2|y|^2}, \, ry)$. So for fixed $y$ the curve is an orbit of the multiplication by the numbers $z \in S^1$, and $h$ has the constant value $[\sqrt{1 - r^2|y|^2}, \, ry]$ on it. The fibres $y = 0$ and $y = 1$ have the linking number $1$ by @ex:hndl-unknot-framings. The ordered pairs of two different points of $\mathbb{C}P^1$ form a connected space. If such a pair moves along a path, the two fibres move without meeting, and the linking number is constant. So all pairs of fibres are linked once.
3. Suppose that $h$ is homotopic to a constant map. Then $h$ extends to a map $D^4 \to \mathbb{C}P^1$. Together with the retraction $W \to \mathbb{C}P^1$ it gives a retraction $r \colon \mathbb{C}P^2 \to \mathbb{C}P^1$. Let $x$ be a generator of $H^2(\mathbb{C}P^2)$ and $x'$ its restriction to $\mathbb{C}P^1$. The restriction $H^2(\mathbb{C}P^2) \to H^2(\mathbb{C}P^1)$ is an isomorphism, since $\mathbb{C}P^2$ has one more cell, of dimension $4$. So $x = r^*x'$ and $x \smile x = r^*(x' \smile x') = 0$, since $H^4(\mathbb{C}P^1) = 0$. But $x \smile x$ generates $H^4(\mathbb{C}P^2)$ (@thm:cup-projective). This is a contradiction.
:::

::: solution exr:hndl-surgery-product
1. The ball $D^{p+q+1}$ is $D^{p+1} \times D^q$ with its corner rounded (@ex:tubn-disc-product). So
   $$ S^{p+q} = (S^p \times D^q) \cup (D^{p+1} \times S^{q-1}) , $$
   and the first piece is the standard tube of $S^p$. The surgery removes it and glues in a second copy of $D^{p+1} \times S^{q-1}$ along $S^p \times S^{q-1}$ by the identity. Two copies of $D^{p+1}$, glued by the identity of $S^p$, are $S^{p+1}$. The result is $S^{p+1} \times S^{q-1}$.
2. The ball $D^{p+1} \times D^q$ gets the handle $D^{p+1} \times D^q$ along $S^p \times D^q$, by the identity. This is $S^{p+1} \times D^q$, and its boundary is the manifold of part 1.
3. Now the point $(x, y)$ of the new piece is glued to $(x, A(x)y)$ in the old one, for $x \in S^p$ and $y \in S^{q-1}$. The projections of the two pieces to $D^{p+1}$ agree on $S^p \times S^{q-1}$, so they give a map to $D^{p+1} \cup D^{p+1} = S^{p+1}$. Extend $A$ to a collar of $S^p$ by $A(x)$ on each radius. Then the two pieces are trivializations over the two discs, and the change between them is $(x, y) \mapsto (x, A(x)y)$. So this is a bundle with the fibre $S^{q-1}$. It is the sphere bundle of the vector bundle over $S^{p+1}$ with the clutching function $A$.
:::

::: solution exr:hndl-unimodular
1. Let $Q$ have $c$ rows. Begin with $c$ trivial knots in disjoint balls. We change $\operatorname{lk}(K_i, K_j)$ by $\pm 1$ without changing the other linking numbers. Take a small circle $\mu$ around $K_i$, with either orientation. It bounds a small disc that meets $K_i$ once and no other knot. Join $K_j$ to $\mu$ by a thin band that misses the rest of the link and respects the orientations. The new knot $K_j'$ is homologous to $K_j + \mu$ in the complement of the other knots. So $\operatorname{lk}(K_i, K_j)$ changes by $\operatorname{lk}(K_i, \mu) = \pm 1$, and $\operatorname{lk}(K_k, K_j)$ stays the same for $k \neq i$. After finitely many steps all linking numbers are right. At last give $K_i$ the framing $q_{ii}$. Each integer is possible by part 3 of @prop:hndl-isotopy.
2. By part 3 of @prop:hndl-linking-matrix the condition is $\det Q = \pm 1$. With two rows
   $$ Q = \begin{pmatrix} a & k \\ k & b \end{pmatrix} , \qquad ab = k^2 + 1 \ \text{ or } \ ab = k^2 - 1 . $$
   So choose an integer $k$, a divisor $a$ of one of the two numbers, positive or negative, and take $b$ as the quotient. For $k = \pm 1$ the second number is $0$. Then one of $a$, $b$ is $0$ and the other one is any integer.
3. The matrix is $\begin{pmatrix} n_1 & 1 \\ 1 & n_2 \end{pmatrix}$. It has an entry $1$, so the first normal form entry is $1$ and the cokernel is cyclic of the order $|n_1n_2 - 1|$. The framings $n_1 = 1$ and $n_2 = m + 1$ give the order $m$, for each $m \geq 1$.
:::

::: solution exr:hndl-poincare-sphere
*The plan.* The arms of the graph lie in tubes around three circles that are parallel to each other. Surgery on the middle knot keeps the product with a circle outside the tubes. Surgery on an arm turns the tube into a new solid torus.

*A tool.* Let $F$ be a compact connected oriented surface with at least two boundary circles, and let $B$ be one of them. Glue a solid torus to $F \times S^1$ along $B \times S^1$ such that its meridian meets each circle $x \times S^1$, $x \in B$, once. Then the result is $\hat{F} \times S^1$ with $\hat{F} = F \cup_B D^2$, by a diffeomorphism that respects the circles $x \times S^1$. For the proof choose the coordinate $\theta$ on $B$ such that the meridian is $s = m\theta$ up to an isotopy, for an integer $m$. Join $B$ to another boundary circle by an arc in $F$. Let $u \colon F \to S^1$ be a smooth map that turns once around the circle across a thin strip along the arc and is constant outside the strip. For a suitable direction of the turn its degree on $B$ is $1$. The diffeomorphism $(x, s) \mapsto (x, s - m u(x))$ of $F \times S^1$, written additively, makes the meridian isotopic to $B \times 0$. Now the solid torus is $D^2 \times S^1$ with the same second factor.

*The middle knot.* Let $K_0$ be the knot of the middle vertex. The rest of a small tube of $K_0$ in $S^3$ is a solid torus $D^2 \times S^1$. Its circles $x \times S^1$ are meridians of $K_0$, and any two of them have the linking number $0$, as the parallel curves of $\varphi_0$ in @ex:hndl-unknot-framings. The three neighbours of $K_0$ in the link are such circles $x_i \times S^1$. The other knots of the arm $i$ lie near the first one. So the whole arm lies in $U_i = E_i \times S^1$, with disjoint discs $E_1, E_2, E_3 \subset D^2$.

The surgery on $K_0$ glues in a solid torus whose meridian is a parallel curve of $K_0$ with the framing $2$. It meets the circle $x \times S^1$ once. By the tool with $F = D^2 \setminus \bigcup \operatorname{int} E_i$ the result is $P \times S^1$, where $P$ is a sphere without three open discs. So $M = (P \times S^1) \cup T_1 \cup T_2 \cup T_3$, where $T_i$ comes from $U_i$ by the surgery on the arm $i$.

1. *$T_i$ is a solid torus.* Let the arm consist of $J_1, \dots, J_k$, where $J_1$ is the core of $U = U_i$. Outside a tube of $J_1$ the solid torus $U$ is $S^1 \times S^1 \times [0, 1]$. The first factor is the meridian $m_1$ of $J_1$. For $k = 1$ this is only a collar, and $T_i$ is the solid torus of the surgery with a collar.

   Let $k \geq 2$. The knot $J_2$ is a meridian of $J_1$, one of the circles of the first factor. Let $U'$ be a tube of it that contains $J_2, \dots, J_k$. The rest of $U'$ in $S^1 \times S^1 \times [0, 1]$ is a sphere without three open discs, times the circle $m_1$. The solid torus of the surgery on $J_1$ has a meridian that runs once along $J_1$. So it meets $m_1$ once. By the tool the result is an annulus times the circle, which is a collar of $\partial U'$. So the surgery on $J_1, \dots, J_k$ in $U$ gives the same as the surgery on $J_2, \dots, J_k$ in $U'$. By induction on $k$ this is a solid torus.

   *The class of $t$.* Let $m_j$ be the meridian of $J_j$, and let $m_0 = t$, the meridian of $K_0$. The homology of $U$ without the knots $J_1, \dots, J_k$ is the homology of the complement of the link $K_0, J_1, \dots, J_k$ in $S^3$. It is free with the basis $m_0, \dots, m_k$, and the coefficients of a curve are its linking numbers with these knots. The surgery on $J_j$ kills the parallel curve of $J_j$ with the framing $2$. So $H_1(T_i)$ has the relations
   $$ m_{j-1} + 2m_j + m_{j+1} = 0 , \qquad 1 \leq j \leq k , \quad m_{k+1} = 0 . $$
   From the last one upwards we get $m_{k-1} = -2m_k$, $m_{k-2} = 3m_k$ and in general $m_{k-i} = (-1)^i (i + 1) m_k$. So $m_k$ generates $H_1(T_i) \cong \mathbb{Z}$, and $t = \pm (k + 1) m_k$. The arms with $k = 1, 2, 4$ give $\pm 2$, $\pm 3$ and $\pm 5$.

2. Let $\gamma$ be an arc in $P$ from the boundary circle of $T_1$ to that of $T_2$, and let $R = \gamma \times [-\delta, \delta]$ be a strip around it in $P$. Divide the circle into two intervals, $S^1 = J \cup J'$. Let
   $$ H_1 = T_1 \cup T_2 \cup (R \times J) . $$
   The last piece is a 1-handle $\gamma \times ([-\delta, \delta] \times J)$ that joins the two solid tori. So $H_1$ is a handlebody of genus $2$ (@ex:hndl-ball-pair and @ex:hndl-solid).

   The rest is $H_2 = \bigl( (P \setminus R) \times S^1 \bigr) \cup T_3 \cup (R \times J')$. If we cut $P$ along $\gamma$, an annulus around the third boundary circle remains. So the first two pieces form $T_3$ with a collar, a solid torus. The piece $R \times J' = [-\delta, \delta] \times (\gamma \times J')$ is attached to it along the two ends $\pm \delta$. This is a 1-handle, and $H_2$ is a handlebody of genus $2$ too. After the edges are rounded, $H_1$ and $H_2$ form a splitting.

3. Let $c_1, c_2, c_3$ be the boundary circles of $P$, joined to a base point and oriented such that $c_1c_2c_3 = 1$. Then $\pi_1(P \times S^1)$ is generated by $c_1$, $c_2$, $c_3$ and $t$, where $t$ commutes with the others. The solid torus $T_i$ adds one relation, its meridian $c_i^{\alpha_i} t^{\beta_i}$. The number $\alpha_i$ is, up to the sign, the intersection number of the meridian with $t$ on the torus. This is the number of times that $t$ runs along $T_i$, so $\alpha_i = \pm 2, \pm 3, \pm 5$. If we also set $t = 1$, we get a quotient of $\pi_1(M)$:
   $$ \langle c_1, c_2, c_3 \mid c_1c_2c_3 = c_1^2 = c_2^3 = c_3^5 = 1 \rangle . $$
   In $A_5$ take $c_1 = (1\,2)(3\,4)$ and $c_2 = (2\,3\,5)$, and read products from left to right. Then $c_1c_2 = (1\,3\,4\,5\,2)$ has the order $5$, and $c_3 = (c_1c_2)^{-1}$ satisfies all relations. The order of the subgroup that they generate is divisible by $2$, $3$ and $5$, so it is $30$ or $60$. A subgroup of order $30$ would be normal, and $A_5$ is simple. So they generate $A_5$.

   Hence $\pi_1(M)$ is not trivial, and $M$ is not homotopy equivalent to $S^3$. By @ex:hndl-e8 it has the homology of $S^3$. That $\pi_1(M)$ has exactly $120$ elements is shown in [@gompfstipsicz1999].
:::

::: solution exr:hndl-random-links
1. The function `RandomLinks` in `examples/G9/handles/links.go` makes the matrices and uses `Smith`. The group is finite if there are four nonzero entries in the normal form, and it is trivial if they are all $1$. The test compares the product of the four entries with the absolute value of `Determinant`, which uses a different method, for $100$ matrices. They agree.
2. The table shows one run with the seed $2026$ and $100$ matrices for each $s$.

   | $s$ | finite | trivial |
   | --- | --- | --- |
   | $1$ | $69$ | $25$ |
   | $3$ | $97$ | $4$ |
   | $100$ | $100$ | $0$ |

   For $s = 1$ there are $3^{10} = 59049$ matrices. The function `AllLinks` goes through all of them. It finds $44868$ finite groups and $16700$ trivial ones, so the exact shares are $0.760$ and $0.283$. The counts $69$ and $25$ are within two standard deviations, which are about $4.3$ and $4.5$.

   For a large $s$ the determinant is an integer of the size $s^4$, and it takes a fixed value such as $0$, $1$ or $-1$ only rarely. So we expect that nearly all groups are finite and that nearly none is trivial.
:::

::: solution exr:hndl-lean-matrices
The first fact uses the inverse matrix, whose entries are integers since the determinant is a unit. For the second one, `step` says that each space has the dimension of the image of its map, plus that of the homology, plus that of the image of the map before it. In the alternating sum the images cancel.

```lean
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Field.Rat
import Mathlib.Tactic.Ring

open Module

example {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ) (h : A.det = 1 ∨ A.det = -1)
    (v : Fin n → ℤ) : ∃ w, A.mulVec w = v := by
  have hu : IsUnit A.det := Int.isUnit_iff.mpr h
  exact ⟨A⁻¹.mulVec v, by
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu, Matrix.one_mulVec]⟩

/-- The dimension of the homology at `B` for `A → B → C`. -/
noncomputable def homologyDim {A B C : Type} [AddCommGroup A] [Module ℚ A]
    [AddCommGroup B] [Module ℚ B] [AddCommGroup C] [Module ℚ C]
    (f : A →ₗ[ℚ] B) (g : B →ₗ[ℚ] C) : ℕ :=
  finrank ℚ (LinearMap.ker g ⧸ (LinearMap.range f).submoduleOf (LinearMap.ker g))

example (C : ℕ → Type) [∀ k, AddCommGroup (C k)] [∀ k, Module ℚ (C k)]
    [∀ k, FiniteDimensional ℚ (C k)] (d : ∀ k, C (k + 1) →ₗ[ℚ] C k)
    (hd : ∀ k, d k ∘ₗ d (k + 1) = 0) (n : ℕ) (h0 : d 0 = 0) (hn : d (n + 1) = 0) :
    ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) := by
  have step : ∀ k, (finrank ℚ (C (k + 1)) : ℤ) = finrank ℚ (LinearMap.range (d k)) +
      homologyDim (d (k + 1)) (d k) + finrank ℚ (LinearMap.range (d (k + 1))) := by
    intro k
    have hle : LinearMap.range (d (k + 1)) ≤ LinearMap.ker (d k) :=
      LinearMap.range_le_ker_iff.mpr (hd k)
    have h1 := LinearMap.finrank_range_add_finrank_ker (d k)
    have h2 := Submodule.finrank_quotient_add_finrank
      ((LinearMap.range (d (k + 1))).submoduleOf (LinearMap.ker (d k)))
    have h3 := (Submodule.submoduleOfEquivOfLe hle).finrank_eq
    unfold homologyDim
    omega
  have sums : ∀ m, ∑ k ∈ Finset.range (m + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (m + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) +
      (-1) ^ m * finrank ℚ (LinearMap.range (d (m + 1))) := by
    intro m
    induction m with
    | zero => simp [step 0, h0]
    | succ m ih =>
      rw [Finset.sum_range_succ, ih, Finset.sum_range_succ _ (m + 1), step (m + 1), pow_succ]
      ring
  rw [sums n, hn]
  simp
```
:::
