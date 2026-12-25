---
title: Solutions
---

## Check yourself

::: answer chk:exot-opening
1. Take an atlas of $M$ and compose each chart with $g^{-1}$. The changes of charts on $S^7$ are $(x_2 g^{-1})(x_1 g^{-1})^{-1} = x_2 x_1^{-1}$. These are the changes of charts of $M$, so they are smooth.
2. None. All three numbers come from the homology and the cup product. Homeomorphic manifolds have the same values.
3. We glue along a homeomorphism of the boundaries. Points inside of $W$ and $D^8$ have neighbourhoods that are open in $\mathbb{R}^8$. At a seam point two half spaces are glued along a homeomorphism of their boundaries. Extend this homeomorphism to one half space as a product. So the point has a neighbourhood that is homeomorphic to an open set of $\mathbb{R}^8$.
:::

::: answer chk:exot-bundles
1. The gluing is $(u, v) \sim (u/|u|^2, \, vu/|u|)$. The conjugate of $vu$ is $\bar{u}\bar{v}$. So $(u, v) \mapsto (\bar{u}, \bar{v})$ in both charts is a diffeomorphism from $M_{0,1}$ to $M_{1,0}$, and $M_{1,0} \cong S^7$ by @ex:exot-hopf.
2. For $h + j = \pm 2$.
3. The degree of $u \mapsto u^{h+j}$ is a degree on the unit sphere. The intersection of the two parts is $|u| = 1$, and there the denominator in @eq:exot-gluing is $1$.
4. Then $u^hvu^j = u^{h+j}v$, and only $h + j$ would count.
:::

::: answer chk:exot-reeb
1. $u' = 2/4 = \frac12$ and $v' = \mathbf{i}$, since $u$ is real and commutes with $v$. So $u'' = \frac12 \mathbf{i}^{-1} = -\frac12\mathbf{i}$. Both real parts are $0$, and $f = 0$ in both formulas.
2. For $h + j = 2$ we get $u'' = u^{h-1}v^{-1}u^{-h}$. Its real part is $\operatorname{Re}(v^{-1}u^{-1})$, and this is not $\operatorname{Re}(v)/|u|$. The powers of $u$ do not cancel. The method must fail, since a Morse function with two critical points would make $M_{h,j}$ a sphere, but $H_3 = \mathbb{Z}/2$.
3. The level $f = 0$. It also contains the fibre $u'' = 0$.
:::

::: answer chk:exot-invariant
1. For $M_{3,-2}$ we have $k = 5$ and $\ell = 24 \equiv 3$. For $M_{4,-3}$ we have $k = 7$ and $\ell = 48 \equiv 6$. Both are exotic.
2. The manifold $N$ must be smooth. Only for a closed smooth manifold do we have the tangent bundle and the equation @eq:exot-signature-theorem with an integer $p_2[N]$.
3. $\sigma = -1$ and $p_1^2 = -36$. So $\ell = -72 + 1 = -71 \equiv -1 \equiv 6$ modulo $7$.
4. The product $p_1 \smile p_1$ lies in $H^8(W)$, and this group is $0$ if $W$ is connected with a boundary. To get a number, $p_1$ must come from $H^4(W, \partial W)$ in exactly one way.
:::

::: answer chk:exot-plumbing
1. The matrix is $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ with determinant $3$. The sequence of the pair shows that $H_3(\partial W)$ is the cokernel, $\mathbb{Z}/3$.
2. A loop that goes through the bundles along the cycle, from square to square, is not contractible. Collapse each bundle to a point of its base and each square to an edge. This gives a map of $W$ to the graph that sends the loop to the cycle.
3. The Euler number of $\varepsilon^4$ is $0$. So the matrix has $0$ on the diagonal. It is even and has the signature $0$, so part 1 fails, and $\ell(\partial W) = 0$, so part 4 fails. Part 2 stays true. Part 3 stays true too, because the determinant of this matrix is $1$ again.
:::

::: answer chk:exot-group
1. $[\Sigma] = [-\Sigma] = -[\Sigma]$, so $2[\Sigma] = 0$. Then $2\ell(\Sigma) = 0$ in $\mathbb{Z}/7$, and $\ell(\Sigma) = 0$.
2. The arc must have codimension at least $3$ in $W$. Else its complement need not be simply connected. The sphere $S^{n-1}$ must be connected, and @exr:hcob-minus-disc needs $n \geq 3$.
3. $1 + 6 \equiv 0$ modulo $7$. The number $\ell$ does not decide. With @eq:exot-mu-bundle the sum has $28\mu = 1 + 6 = 7 \neq 0$, so it is exotic.
4. Let $\Psi$ extend $\psi$. Map the first disc of $\Sigma_{\varphi\psi}$ to the first disc of $\Sigma_\varphi$ by $\Psi$, and the second disc to the second by the identity. A boundary point $x$ goes to $\psi(x)$, which is identified with $\varphi(\psi(x))$. So the two maps fit, and part 2 of @prop:tubn-isotopic-gluing gives a diffeomorphism.
:::

::: answer chk:exot-table
1. $k = 3$: $2^4 (2^5 - 1) \cdot 2 = 16 \cdot 31 \cdot 2 = 992$.
2. $h(h-1)/2$ is $0, 1, 3, 6$ for $h = 1, 2, 3, 4$. Only $M_{1,0}$.
3. $28\mu = 7 \cdot 6/2 = 21 \neq 0$. So it is exotic, though $\ell$ does not see it.
4. The numbers are $3$ and $1$. So $[M_{3,-2}] = 3[M_{2,-1}]$.
:::

::: answer chk:exot-computing
1. $k = 9$, $p_1^2 = 324$, $\sigma = 1$. So $\ell = 647 \equiv 3$ modulo $7$ and $28\mu = 320/32 = 10$. Indeed $10 \equiv 3$ modulo $7$.
2. $4k^2 - 4 = 4(k-1)(k+1)$, and $k - 1$ and $k + 1$ are two even numbers that follow each other. One of them is divisible by $4$. So the product is divisible by $32$.
3. It is right for $k = 2$ and $k = 4$, where the numerator is $1$. For $k = 3$ he gets $16 \cdot 31 = 496$. The numerator $2$ is missing, and the order is $992$.
:::

::: answer chk:exot-g28-link
1. By @thm:hcob-disc $P \cong D^8$, so $\Sigma \cong S^7$. A surgery inside of $W$ does not change the signature. To see this, glue the same $-W$ to $W$ and to the new manifold. The trace of the surgery is a cobordism between the two closed manifolds. But $\sigma(P) = 0$.
:::

## Exercises

::: solution exr:exot-zero-bundle
For $h = j = 0$ the gluing is $(u, v) \sim (u/|u|^2, v)$. So $M_{0,0} = S^4 \times S^3$. All groups are free, and the theorem of Künneth gives $H_k = \mathbb{Z}$ for $k = 0, 3, 4, 7$ and $0$ for the other $k$. This is @eq:exot-homology with $h + j = 0$, since $\mathbb{Z}/0 = \mathbb{Z}$. The same groups occur exactly for all $M_{h,-h}$.
:::

::: solution exr:exot-seven-values
With $k = 2h - 1$ the numbers $k^2 - 1$ are $0, 8, 24, 48, 80, 120, 168$. Modulo $7$ this is
$$ 0, \ 1, \ 3, \ 6, \ 3, \ 1, \ 0 . $$
So $M_{h,1-h}$ is exotic for $h = 2, 3, 4, 5, 6$. For $h = 1$ it is $S^7$. For $h = 7$ the number $\ell$ gives no answer. In @sec:exot-table we see that $M_{7,-6}$ is exotic too.
:::

::: solution exr:exot-chain-determinant
Let $d_m$ be the determinant. The matrix has $2$ on the diagonal and $1$ beside it. Expand along the last row: $d_m = 2d_{m-1} - d_{m-2}$, with $d_0 = 1$ and $d_1 = 2$. The sequence $m + 1$ satisfies this.

As in the proof of @prop:exot-e8-plumbing, $H^4(\partial W)$ is the cokernel of $J$, whose matrix is the plumbing matrix $A$. By duality $H_3(\partial W) \cong \mathbb{Z}^m / A\mathbb{Z}^m$, a group of order $m + 1$. It is cyclic. For if $a_1, \dots, a_m$ are the classes of the basis, the columns give $2a_1 + a_2 = 0$ and $a_{i-1} + 2a_i + a_{i+1} = 0$. So $a_1$ generates everything. Hence $H_3(\partial W) \cong \mathbb{Z}/(m+1)$, and the boundary is never a homology sphere for $m \geq 1$.
:::

::: solution exr:exot-standard-classes
$h(h-1)/2 \equiv 0$ modulo $28$ means that $56 = 8 \cdot 7$ divides $h(h - 1)$. The numbers $h$ and $h - 1$ have no common divisor. So $8$ divides one of them, and $7$ divides one of them. This gives four cases modulo $56$:

- $h \equiv 0$ modulo $8$ and modulo $7$: $h \equiv 0$;
- $h \equiv 1$ modulo $8$ and modulo $7$: $h \equiv 1$;
- $h \equiv 0$ modulo $8$ and $h \equiv 1$ modulo $7$: $h \equiv 8$;
- $h \equiv 1$ modulo $8$ and $h \equiv 0$ modulo $7$: $h \equiv 49$.

By @thm:exot-eells-kuiper the smallest $h > 1$ is $8$. So $M_{8,-7}$ is diffeomorphic to $S^7$, although the bundle is not isomorphic to that of $M_{1,0}$: here $p_1 = \pm 30\iota$.
:::

::: solution exr:exot-mirror-bundle
1. Conjugation is multiplicative up to the order, $\overline{xy} = \bar{y}\bar{x}$, but we conjugate only $u$. For $u \neq 0$ we have $\bar{u} = |u|^2u^{-1}$. So $\bar{u}^{-h} = |u|^{-2h}u^h$, and
$$ \frac{\bar{u}^{-h} \, v \, \bar{u}^{-j}}{|u|^{-h-j}} = \frac{u^h v u^j}{|u|^{h+j}} = v' . $$
The left side is the second coordinate of the image in $M_{-h,-j}$. The first one is $\bar{u}/|u|^2 = \overline{u'}$. So the map is $(u', v') \mapsto (\overline{u'}, v')$ in the second chart, and it is smooth there. It is its own inverse. Conjugation of $\mathbb{R}^4$ changes the sign of three coordinates. So the map $(u, v) \mapsto (\bar{u}, v)$ reverses the orientation of the first chart, and hence of the connected manifold.
2. The conjugate of $v' = u^hvu^j/|u|^{h+j}$ is $\bar{u}^j\bar{v}\bar{u}^h/|u|^{h+j} = u^{-j}\bar{v}u^{-h}/|u|^{-h-j}$. So the target is $M_{-j,-h}$, and the map is $(u', v') \mapsto (u', \overline{v'})$ in the second chart. On $S^3$ the map $v \mapsto \bar{v}$ has the degree $-1$. So the orientation is reversed again.
3. Compose the two maps. First $M_{h,j} \to M_{-h,-j}$, then part 2 with the numbers $-h$ and $-j$ gives $M_{-h,-j} \to M_{j,h}$. The composition preserves the orientation, and for $j = 1 - h$ this is the claim. The number $k = h - j$ becomes $-k$, and $k^2 - 1$ does not change. This agrees with part 1 of @thm:exot-milnor-invariant.
:::

::: solution exr:exot-euler-number
All $c_i$ are real, so all factors commute with each other and with $u$.

1. The section is $v' = u^h s(u) u^j/|u|^e = s(u)u^e/|u|^e$. For $u = u'/|u'|^2$ we have $\bar{u} = (u')^{-1}$, so $\bar{u} - c_i = (u')^{-1}(1 - c_iu')$, and $u^e = |u'|^{-2e}(u')^e$. We also have $|u|^{-e} = |u'|^e$ and $(1 + |u|^2)^{-e/2} = |u'|^e(1 + |u'|^2)^{-e/2}$. All powers of $u'$ and $|u'|$ cancel, and
$$ v' = \frac{(1 - c_1u') \cdots (1 - c_eu')}{(1 + |u'|^2)^{e/2}} . $$
This is smooth for all $u'$, and for $u' = 0$ it is $1$.
2. In $\mathbb{H}$ a product is $0$ only if one factor is $0$. So the zeros are $u = c_1, \dots, c_e$. The derivative at $c_i$ is $w \mapsto r\bar{w}$, where $r \neq 0$ is a real number: the product of all $c_i - c_l$ with $l \neq i$, divided by a positive number. As a map of $\mathbb{R}^4$ it has the determinant $-r^4 < 0$. So all zeros are nondegenerate with the sign $-1$. By @eq:oint-euler-zeros the Euler number is $-e$, if $S^4$ has the orientation of the coordinate $u$ and the fibre that of $v$. The map $u \mapsto u/|u|^2$ reverses the orientation of $\mathbb{R}^4$. So for the orientation of $S^4$ by $u'$ the Euler number is $+(h + j)$.
3. For $e = -m < 0$ take $v = (u - c_1) \cdots (u - c_m)/(1 + |u|^2)^{m/2}$. The same computation, with $u^{-1} = \overline{u'}$, gives $v' = (1 - c_1\overline{u'}) \cdots (1 - c_m\overline{u'})/(1 + |u'|^2)^{m/2}$. The derivatives at the zeros are $w \mapsto rw$ with the determinant $r^4 > 0$. So the Euler number is $m = -e$ for the orientation by $u$, as before. For $e = 0$ the section $v = 1$, $v' = 1$ has no zeros.
:::

::: solution exr:exot-tree-boundary
*The pieces.* Let $S(E_i)$ be the bundle of unit spheres of the $i$-th bundle. It is the union of two copies of $D^m \times S^{m-1}$ with the intersection $S^{m-1} \times S^{m-1}$. For $m \geq 3$ the two parts are simply connected and the intersection is path connected. So $S(E_i)$ is simply connected. Let the vertex have $d$ edges, and let $B_i$ be $S(E_i)$ without the open parts over the $d$ discs. The part over a disc shrinks to the fibre over its centre. So $B_i$ is, up to homotopy, $S(E_i)$ without $d$ fibres. A fibre has the codimension $m \geq 3$. By part 2 of @prop:trnv-complement $B_i$ is simply connected.

*The union.* The boundary $\partial W$ is the union of all $B_i$. For each edge two pieces are glued along the set over the boundary of the disc, which is $S^{m-1} \times S^{m-1}$. This set is path connected. Add the pieces in the order of the tree. Each new piece meets the union of the earlier ones in exactly one such set. By @thm:svk-van-kampen, with collars, each step gives a simply connected space.

*The case $m = 2$.* The parts $D^2 \times S^1$ are not simply connected. A fibre has the codimension $2$ only. For one vertex with $TS^2$ the boundary is the set of all unit vectors tangent to $S^2$. This is $SO(3)$, and its fundamental group has two elements (@thm:lgp-su2-so3).
:::

::: solution exr:exot-times-line
$\Sigma$ is homeomorphic to $S^7$, so the products are homeomorphic. Let $F \colon \Sigma \times \mathbb{R} \to S^7 \times \mathbb{R}$ be a diffeomorphism.

*The piece.* The set $\Sigma_0 = F(\Sigma \times 0)$ is compact. Choose $a$ such that it lies in $S^7 \times (-a, a)$. The complement of $\Sigma_0$ has the two components $F(\Sigma \times (0, \infty))$ and $F(\Sigma \times (-\infty, 0))$. The connected sets $S^7 \times [a, \infty)$ and $S^7 \times (-\infty, -a]$ do not meet $\Sigma_0$. So each lies in one component. If both were in the same one, then the closure of the other one would be a closed subset of $S^7 \times [-a, a]$ and compact. But $\Sigma \times [0, \infty)$ is not compact. After a change of the sign in $\mathbb{R}$ let $S^7 \times [a, \infty) \subset F(\Sigma \times (0, \infty))$. Put
$$ U = F(\Sigma \times [0, \infty)) , \qquad W = U \cap \bigl( S^7 \times (-\infty, a] \bigr) . $$
$W$ is a closed subset of $S^7 \times [-a, a]$. So it is a compact manifold with the boundary $\Sigma_0 \sqcup (S^7 \times a)$.

*It is an h-cobordism.* $U$ is the union of $W$ and $S^7 \times [a, \infty)$. Push the second part to $S^7 \times a$. So $W$ is a deformation retract of $U$. The inclusion $\Sigma_0 \to U$ is a homotopy equivalence, and so is $\Sigma_0 \to W$. Hence $W$ is simply connected and $H_*(W, \Sigma_0) = 0$. By @prop:hcob-homology-form $W$ is an h-cobordism.

*The end.* By part 1 of @cor:hcob-diffeomorphic $\Sigma \cong \Sigma_0 \cong S^7$. This is a contradiction.
:::

::: solution exr:exot-codimension-one
*From 1 to 3.* $S^n$ is the equator of $S^{n+1}$.

*From 3 to 2.* Let $\Sigma \subset S^{n+1}$ be the submanifold. The first two steps in the solution of @exr:hcob-schoenflies use only that the hypersurface is simply connected. So $\Sigma$ cuts $S^{n+1}$ into two parts, and their closures $P$ and $P'$ are compact and simply connected with the boundary $\Sigma$. The third step uses only that the hypersurface has the homology of $S^n$. So $P$ has the homology of a point.

*From 2 to 1.* Let $\Sigma = \partial P$. Then $P$ has the dimension $n + 1 \geq 6$, and $P$ and $\partial P$ are simply connected. By @thm:hcob-disc $P \cong D^{n+1}$. So $\Sigma \cong S^n$.

A hypersurface in $\mathbb{R}^{n+1}$ is also one in $S^{n+1} = \mathbb{R}^{n+1} \cup \{\infty\}$. So no exotic sphere is one.
:::

::: solution exr:exot-other-functions
1. By @eq:exot-gluing with $h + j = -1$ we have $u' = u/|u|^2$ and $v' = |u| \, u^hvu^j$. So
$$ u'' = v'u' = \frac{u^h v u^{j+1}}{|u|} = \frac{u^h v u^{-h}}{|u|} . $$
Hence $\operatorname{Re}(u'') = \operatorname{Re}(v)/|u|$ and $|u''| = 1/|u|$. As in @eq:exot-function-second $f = \operatorname{Re}(u'')/\sqrt{1 + |u''|^2}$. The map $(u', v') \mapsto (v'u', v')$ is a diffeomorphism of $\mathbb{H} \times S^3$ with the inverse $(u'', v') \mapsto ((v')^{-1}u'', v')$. So $f$ is smooth in the second chart. By @eq:exot-no-critical it has no critical points there. In the first chart the function is the same as in @thm:exot-topological-sphere. So the critical points are $(0, 1)$ with the value $1$ and the index $7$, and $(0, -1)$ with the value $-1$ and the index $0$.
2. Solve @eq:exot-gluing for $u$ and $v$. We get $u = u'/|u'|^2$, and
$$ v = |u|^{h+j}u^{-h}v'u^{-j} = \frac{(u')^{-h}v'(u')^{-j}}{|u'|^{-h-j}} . $$
So if we exchange the names of the two charts, $M_{h,j}$ becomes $M_{-h,-j}$. For $h + j = 1$ the new numbers have the sum $-1$, and $g$ is the function of part 1. Its critical points are $u' = 0$, $v' = \pm 1$. They are nondegenerate with the indices $7$ and $0$. On $S^7 = M_{1,0}$ this is the function $\operatorname{Re}(a)$, and $f$ is $\operatorname{Re}(b)$.
:::

::: solution exr:exot-e8-minors
1. Begin at the end of the arm with $q$ vertices, go to the middle vertex and then along the arm with two vertices. This is a chain of $q + 3$ vertices, and the middle vertex has the number $q + 1$. The single vertex is the last one. By @exr:exot-chain-determinant the first $q + 3$ minors are $2, 3, \dots, q + 4$. For the last one expand along the last row, which has the entry $1$ in the column $q + 1$ and $2$ at the end:
$$ \det A_q = 2(q + 4) - \det C . $$
Here $C$ is the matrix of the chain without its vertex $q + 1$. It falls into two chains with $q$ and with $2$ vertices. So $\det C = 3(q + 1)$, and $\det A_q = 2q + 8 - 3q - 3 = 5 - q$.
2. For $q = 4$ the minors are $2, 3, 4, 5, 6, 7, 8, 1$. All are positive, so the matrix is positive definite by the criterion of the principal minors, and the signature is $8$.
3. For $q = 6$ there are ten vertices. The minors are $2, 3, \dots, 10, -1$. The first nine show that the form is positive definite on a subspace of dimension $9$. The determinant is negative, so there is one negative direction. The signature is $9 - 1 = 8$. The determinant is $-1$, so the proof of @prop:exot-e8-plumbing goes through: the boundary $\Sigma$ is a homotopy sphere, $p_1 = 0$ and $\ell = -8 \equiv 6$. Also $28\mu(\Sigma) = -4 \cdot 8/32 = -1$, the number of $\Sigma_E$. By @thm:exot-eells-kuiper $\Sigma \cong \Sigma_E$ with the orientation preserved.
:::

::: solution exr:exot-seven-classes
1. Let $\Sigma_r$ be the connected sum of $r$ copies of $M_{2,-1}$, for $r = 0, 1, \dots, 6$, with $\Sigma_0 = S^7$. By @thm:exot-milnor-invariant $\ell(\Sigma_r) = r$ in $\mathbb{Z}/7$. So the seven numbers are different, and no diffeomorphism that preserves the orientation exists between two of them.
2. Take $\Sigma_0, \Sigma_1, \Sigma_2, \Sigma_3$. A diffeomorphism between $\Sigma_r$ and $\Sigma_s$ gives $r \equiv s$ or $r \equiv -s$ modulo $7$. For different $r$ and $s$ between $0$ and $3$ this is impossible, since $0 < r + s < 7$. All four are homotopy spheres, so by @thm:hcob-poincare they are homeomorphic to $S^7$. Carry their atlases to $S^7$ by homeomorphisms.
:::

::: solution exr:exot-minus-point
Let $f \colon D^n \to \Sigma$ be an embedding with $f(\mathbf{0}) = p$. Choose a diffeomorphism $\alpha \colon (0, 1] \to (\frac12, 1]$ that is the identity near $1$. The map $f(\rho u) \mapsto f(\alpha(\rho)u)$ for $0 < \rho \leq 1$, and the identity outside of $f(D^n)$, is a diffeomorphism from $\Sigma \setminus \{p\}$ to $\Sigma \setminus f(\frac12D^n)$. The second set is the inside of the compact manifold $\Sigma \setminus f(\frac12 \operatorname{int} D^n)$. By part 1 of @thm:hcob-poincare this manifold is diffeomorphic to $D^n$. A diffeomorphism maps the inside to the inside. So $\Sigma \setminus \{p\} \cong \operatorname{int} D^n \cong \mathbb{R}^n$.

Exotic is only the way in which the point $p$ is added. A chart around $p$ says which functions on $\mathbb{R}^7$ are smooth at infinity. For $S^7$ these are the functions that are smooth in $x/|x|^2$. For an exotic sphere they are other functions, and no diffeomorphism of $\mathbb{R}^7$ changes the one kind into the other.
:::

::: solution exr:exot-mapping-class
1. By part 1 of @prop:exot-twisted $\Sigma_\varphi$ is homeomorphic to $S^7$, so it is an oriented homotopy sphere. Let $\varphi_0$ and $\varphi_1$ be isotopic. By part 1 of @prop:tubn-isotopic-gluing there is a diffeomorphism from $\Sigma_{\varphi_0}$ to $\Sigma_{\varphi_1}$ that is the identity on the first disc. So it preserves the orientation.
2. Let $r$ be a reflection of $D^7$. Let $f$ be the inclusion of the second disc in $\Sigma_\varphi$ after $r$. The second disc has the orientation of $-D^7$, so $f$ preserves the orientation. Let $g$ be the inclusion of the first disc in $\Sigma_\psi$ after $r$. It reverses the orientation. We compute $\Sigma_\varphi \# \Sigma_\psi$ with $f$ and $g$. The first disc of $\Sigma_\varphi$ and the second disc of $\Sigma_\psi$ are left. A boundary point $x$ of the first disc is the point $\varphi(x)$ of the second disc of $\Sigma_\varphi$, which is $f(r\varphi(x))$. The gluing map $g \circ f^{-1}$ sends it to $g(r\varphi(x))$, the point $\varphi(x)$ of the first disc of $\Sigma_\psi$. This is the point $\psi(\varphi(x))$ of the second disc. So the result is $D^7 \cup_{\psi\varphi} (-D^7) = \Sigma_{\psi\varphi}$. Since $\Theta_7$ is commutative, $[\Sigma_{\psi\varphi}] = [\Sigma_\varphi] + [\Sigma_\psi]$ shows that the map is a homomorphism.
3. It is onto by part 3 of @prop:exot-twisted. By part 2 of this proposition and part 3 of @thm:exot-group the kernel consists of the classes of all $\varphi$ that extend to a diffeomorphism of $D^7$. So $\Theta_7$ is the group of all diffeomorphisms of $S^6$ that preserve the orientation modulo those that extend to $D^7$.
:::

::: solution exr:exot-brieskorn
This is a theorem of Brieskorn [@brieskorn1966]. We show the first step, cite two facts, and do the count.

*The link is a manifold.* Let $f = \sum z_i^{a_i}$. The gradient of $f$ has the entries $a_iz_i^{a_i - 1}$, so $0$ is a regular value of $f$ away from the origin. Let $m$ be the least common multiple of the $a_i$. For $t > 0$ the map $z_i \mapsto t^{m/a_i}z_i$ multiplies $f$ by $t^m$. So it maps the set $f = 0$ to itself. The norm grows with $t$, and its derivative is not $0$. So the sphere $|z| = 1$ meets $f = 0$ transversally, and the link is a closed manifold of dimension $7$.

*Two facts.* For small $\delta \neq 0$ the set $F = \{ f = \delta, |z| \leq 1 \}$ is a compact parallelizable 3-connected 8-manifold, and its boundary is diffeomorphic to the link. Brieskorn shows that for these exponents the link is a homotopy sphere. He also computes the signature: up to a common sign $\sigma(F) = n_+ - n_-$. Here $n_+$ is the number of all $(i_1, \dots, i_5)$ with $0 < i_l < a_l$ whose sum $s = \sum i_l/a_l$ lies between $0$ and $1$ modulo $2$, and $n_-$ is the number with $s$ between $1$ and $2$ modulo $2$.

*The count.* Let $a = (6r - 1, 3, 2, 2, 2)$. Then $s = \frac32 + \frac{i}{3} + x$ with $i \in \{1, 2\}$ and $x = \frac{l}{6r - 1}$, $0 < l < 6r - 1$. For $i = 1$ the number $s$ lies between $0$ and $1$ modulo $2$ exactly if $x > \frac16$. This means $l \geq r$, and there are $5r - 1$ such $l$. For $i = 2$ the condition is $x < \frac56$, and by $x \mapsto 1 - x$ we get $5r - 1$ again. So $n_+ = 10r - 2$. There are $2(6r - 2)$ terms, and $n_- = 2r - 2$. Hence $\sigma(F) = \pm 8r$.

*The class.* $F$ is parallelizable, so $p_1 = 0$. By @eq:exot-eells-kuiper $28\mu = \mp 4 \cdot 8r/32 = \mp r$. For $r = 1, \dots, 28$ these are all numbers modulo $28$. By @thm:exot-eells-kuiper the links represent all elements of $\Theta_7$. For $r = 28$ we get the standard sphere.
:::

::: solution exr:exot-gromoll-meyer
This is a theorem of Gromoll and Meyer [@gromollmeyer1974]. We show that the quotient is a manifold and describe the rest.

*The action is free.* Let $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Then $q \cdot A = \begin{pmatrix} qa\bar{q} & qb \\ qc\bar{q} & qd \end{pmatrix}$. The columns of $A$ have the length $1$, so $b$ and $d$ are not both $0$. If $q \cdot A = A$, then $qb = b$ and $qd = d$, and so $q = 1$. The group $S^3$ is compact. So the quotient $\Sigma$ is a smooth manifold of dimension $\dim Sp(2) - 3 = 10 - 3 = 7$.

*The curvature.* $Sp(2)$ is a compact group with a metric that is invariant from both sides. Its sectional curvature is $\frac14|[X, Y]|^2 \geq 0$ for orthonormal $X$ and $Y$. The group $S^3$ acts by isometries. So the quotient has a metric for which the projection preserves the lengths of vectors perpendicular to the orbits. By a formula of O'Neill the curvature of the quotient is at least that of the corresponding plane above. So it is nowhere negative.

*Which manifold?* In the paper $\Sigma$ is identified with one of Milnor's bundles over $S^4$ whose number $\ell$ is not $0$. Then @thm:exot-seven-spheres shows that it is exotic. This part we do not prove.
:::

::: solution exr:exot-boundary-orders
We call `BoundaryOrders(25)`, since $4 \cdot 25 - 1 = 99$. The list has $24$ entries. The first nine are in the table of @sec:exot-computing. Some of the others are:

| $k$ | dimension | order of $bP_{4k}$ | digits |
| --- | ------- | ------------------------------------ | ----- |
| 11 | 43 | 341653284209033216 | 18 |
| 12 | 47 | 8316321134799694594048 | 22 |
| 13 | 51 | 740764429532373450752 | 21 |
| 24 | 95 | 55552840215877228416487781563639526990270253279022678016 | 56 |
| 25 | 99 | 6275595633711632555934157060425864943527467403792351232 | 55 |

So the order in dimension $99$ has $55$ digits. The orders do not increase with $k$: the order in dimension $95$ is larger.

*One prime.* Write the order as $2^{2k-2} \cdot (2^{2k-1} - 1) \cdot c$, where $c$ is the numerator. The factor $2^{2k-1} - 1$ is odd and greater than $1$. So the order is a power of $2$ times one prime exactly if $2^{2k-1} - 1$ is a prime and $c$ is a power of $2$. For $2k - 1 \leq 49$ the number $2^{2k-1} - 1$ is prime exactly for $2k - 1 = 3, 5, 7, 13, 17, 19, 31$, that is, for $k = 2, 3, 4, 7, 9, 10, 16$. The numerators for these $k$ are
$$ 1, \ 2, \ 1, \ 2, \ 87734, \ 174611, \ 7709321041217 . $$
The last three are not powers of $2$. So the answer is $k = 2, 3, 4, 7$, and the orders are $4 \cdot 7$, $32 \cdot 31$, $64 \cdot 127$ and $8192 \cdot 8191$. The program finds the same list when it divides each order by its power of $2$ and tests the rest with `ProbablyPrime`. For a number that is not prime this test can fail with a small probability only.
:::

::: solution exr:exot-lean-values
The number $(k^2 - 1) \bmod 7$ depends only on $k \bmod 7$. So the infinite set becomes the list of the seven remainders. The tactic `omega` proves that one of them occurs, and `simp` computes each case.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic

theorem milnor_values (k : ℤ) (_hk : Odd k) :
    (k ^ 2 - 1) % 7 = 0 ∨ (k ^ 2 - 1) % 7 = 1 ∨
      (k ^ 2 - 1) % 7 = 3 ∨ (k ^ 2 - 1) % 7 = 6 := by
  have h : k % 7 = 0 ∨ k % 7 = 1 ∨ k % 7 = 2 ∨ k % 7 = 3 ∨
      k % 7 = 4 ∨ k % 7 = 5 ∨ k % 7 = 6 := by omega
  rcases h with h | h | h | h | h | h | h <;>
    simp [pow_two, Int.sub_emod, Int.mul_emod, h]

theorem all_values : ∀ r ∈ ({0, 1, 3, 6} : Finset ℤ),
    ∃ k : ℤ, Odd k ∧ (k ^ 2 - 1) % 7 = r := by
  intro r hr
  simp only [Finset.mem_insert, Finset.mem_singleton] at hr
  rcases hr with rfl | rfl | rfl | rfl
  · exact ⟨1, ⟨0, by norm_num⟩, by norm_num⟩
  · exact ⟨3, ⟨1, by norm_num⟩, by norm_num⟩
  · exact ⟨5, ⟨2, by norm_num⟩, by norm_num⟩
  · exact ⟨7, ⟨3, by norm_num⟩, by norm_num⟩

theorem plumbing_does_not_close (p₂ : ℤ) : 45 * 8 ≠ 7 * p₂ := by
  omega

#check @CartanMatrix.E₈_det
```

The hypothesis that $k$ is odd is not used, so its name begins with the sign `_`. This is no accident: $k$ and $k + 7$ have the same remainder modulo $7$, and one of them is odd. The second theorem shows that all four values occur, for $k = 1, 3, 5, 7$. The third one says that $p_2 = 45 \cdot 8/7$ is no integer. This is the last step for the plumbing.

The determinant of the plumbing matrix is also in Mathlib. The line `#check @CartanMatrix.E₈_det` prints a theorem: the determinant of the Cartan matrix of $E_8$ is $1$. That matrix has $-1$ for each edge in the place of our $1$. Colour the vertices of the tree with two colours such that each edge has both. Change the sign of all rows and columns of one colour. Then each edge entry changes its sign once, the diagonal stays, and the determinant is the same.
:::
