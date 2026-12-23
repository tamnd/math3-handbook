---
title: Solutions
---

## Check yourself

::: answer chk:ccls-opening
1. $SU(2) \times SO(3)$. By the swap of the factors it is isomorphic to $SO(3) \times SU(2)$.
2. $(\tfrac{1}{2}, \tfrac{1}{2})$, or each other point of $(\tfrac{1}{2}, \tfrac{1}{2}) + \mathbb{Z}^2$.
3. It is $(d(\pi), d(0)) = (-1, 1)$. This element becomes $e$ in $SO(3) \times SU(2)$.
:::

::: answer chk:ccls-structure
1. $A = \{I\}$, $\widetilde S = SU(2) \times SU(2)$ and $\Gamma = \{(1, 1), (-1, -1)\}$.
2. The compactness gives finitely many neighborhoods whose images cover $M$. An example is the surface $M = \mathbb{C} \setminus \mathbb{Z}$. A loop is bounded, so it has the winding number $0$ around all but finitely many integers. The winding numbers around the integers give a homomorphism from $\pi_1(M)$ onto the sum of infinitely many copies of $\mathbb{Z}$, which is not finitely generated.
3. It is $p(\widetilde S) = SU(n)$, by @thm:ccls-structure and @ex:ccls-unitary-structure.
:::

::: answer chk:ccls-pi1
1. The roots are $\pm1$ and the coroots are $\pm2$. So $\mathbb{Z}\Phi^\vee = 2\mathbb{Z}$ and $\pi_1(SO(3)) \cong \mathbb{Z}/2$.
2. In $G$ the loop is the image under $\varphi_\alpha$ of a loop in $SU(2)$, which is simply connected. In $T$ the classes of loops correspond to the elements of $X_*(T)$, and $\alpha^\vee \ne 0$.
3. Here $\Phi = \varnothing$. So $Z(G) \cong \operatorname{Hom}(X^*(T), U(1)) \cong T$, and $P^\vee = i\mathfrak{t}$ gives $Z(G) \cong i\mathfrak{t}/X_*(T) \cong T$. Both say that the group is abelian.
:::

::: answer chk:ccls-compact-form
1. We use it twice. An irreducible root system has exactly one highest root $\theta$, and all other roots come from it by subtraction of simple roots. And for simple $L$ and $L'$ the only ideals of $L \oplus L'$ are $0$, $L$, $L'$ and $L \oplus L'$.
2. $ih$, $e - f$ and $i(e + f)$. For example $\sigma(e - f) = -f + e$ and $\sigma(i(e + f)) = -i(-f - e) = i(e + f)$.
3. It is $\dim_{\mathbb{C}}L = 2 + 12 = 14$.
:::

::: answer chk:ccls-root-datum
1. $SU(2)$ has the roots $\pm2$ and the coroots $\pm1$. $SO(3)$ has the roots $\pm1$ and the coroots $\pm2$. So they are dual to each other.
2. $(\mathbb{Z}^r, \varnothing, \mathbb{Z}^r, \varnothing)$.
3. Condition 3, because $2$ is a rational multiple of $1$ and is not $\pm1$. With the coroots $\pm2$ for $\pm1$ and $\pm1$ for $\pm2$ the conditions 1 and 2 hold.
4. $SU(2) \times SU(2)$, by item 1 for each factor.
:::

::: answer chk:ccls-theorem
1. No. A torus is abelian, so its only inner automorphism is the identity. As there are no roots, $\operatorname{Aut}(R)$ is the group $GL(2, \mathbb{Z})$ of all automorphisms of $X^\vee \cong \mathbb{Z}^2$.
2. By the definition of a root datum $\Phi^\vee$ is a subset of the group $X^\vee$.
3. $X = X^\vee = \mathbb{Z}^2$ with the roots $\pm\mathbf{e}_1, \pm\mathbf{e}_2$ and the coroots $\pm2\mathbf{e}_1, \pm2\mathbf{e}_2$. An automorphism that keeps the base $\{\mathbf{e}_1, \mathbf{e}_2\}$ is the identity or the swap. So $\operatorname{Aut}(G)/\operatorname{Inn}(G)$ has the order $2$.
4. Yes. $U(2)$ and $SO(3) \times U(1)$ are an example, by @pit:ccls-coroots-needed. All lattices of the same rank are isomorphic, so the positions of the roots and the coroots matter.
:::

::: answer chk:ccls-table
1. Six, one for each divisor $1, 2, 3, 4, 6, 12$ of $12$.
2. $B_6$ and $C_6$, because $6 \cdot 13 = 78$, and $E_6$. For $A_n$ and $D_n$ the dimensions jump over $78$: $63$ and $80$, or $66$ and $91$. Each of the three types has two groups.
3. $SO(4)$ is not simple, because its Lie algebra is $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. $SO(3)$ is simple, with the type $A_1$.
4. $B_1$ is the type $A_1$. And $D_2$ has the roots $\pm\mathbf{e}_1 \pm \mathbf{e}_2$, which split into two orthogonal pairs. So it is $A_1 \times A_1$ and not irreducible.
:::

::: answer chk:ccls-g2
1. $(e_2e_5)e_3 = e_7e_3 = e_4$, by the lines $(2, 5, 7)$ and $(3, 4, 7)$. And $e_2(e_5e_3) = e_2e_6 = -e_4$, by $(3, 6, 5)$ and $(2, 4, 6)$.
2. An automorphism of $\mathbb{H}$ is determined by the images $u, v$ of $i, j$, and $(u, v)$ can be each pair of orthonormal imaginary quaternions. The matrix with the columns $u, v, uv$ is a rotation, and each rotation occurs. So the group is $SO(3)$, which is connected.
3. It fixes $e_1$, so it is a subgroup of $SU(3)$ that acts on $\mathbb{C}^3$. It is the subgroup that fixes one unit vector, so it is $SU(2)$.
4. Two. The fixed vectors of $T$ in $\mathbb{R}^7$ are the multiples of $u$, so the fixed points on $S^6$ are $\pm u$.
:::

::: answer chk:ccls-computing
1. The matrix $(2\ 0)$ has the diagonal entry $2$, so $\pi_1 \cong \mathbb{Z}/2 \times \mathbb{Z}$. The matrix $(1\ 1)$ has the entry $1$, so $Z(G) \cong U(1)$. The root is not a multiple, and the coroot is twice $(1, 0)$. So this is $SO(3) \times U(1)$.
2. There are no rows. So it returns $\pi_1 \cong \mathbb{Z}^r$ and $Z(G) \cong U(1)^r$.
3. The subgroup that fixes $e_1$ and $e_2$ is $SU(2)$, so the dimension is $3$.
:::

## Exercises

::: solution exr:ccls-su6
The center of $SU(6)$ is cyclic of order $6$. It has one subgroup $\Gamma_d$ for each divisor $d$ of $6$, and an automorphism of $SU(6)$ keeps each of them. So there are four groups $SU(6)/\Gamma_d$. By @cor:ccls-semisimple all these groups are compact.

| $d$ | Group | $\pi_1$ | Center |
| --- | --- | --- | --- |
| $1$ | $SU(6)$ | $0$ | $\mathbb{Z}/6$ |
| $2$ | $SU(6)/\{\pm I\}$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ |
| $3$ | $SU(6)/\Gamma_3$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ |
| $6$ | $PSU(6)$ | $\mathbb{Z}/6$ | $0$ |

The centers follow from $|Z(G)| \cdot |\pi_1(G)| = 6$ in @thm:ccls-center.
:::

::: solution exr:ccls-so3-u1
With the coordinates of the two factors $X_*(T) = \mathbb{Z}^2$. The coroots are $(\pm2, 0)$. So the picture shows all points of $\mathbb{Z}^2$, and two arrows from the origin along the first axis, each two steps long. By @thm:ccls-fundamental-group $\pi_1 \cong \mathbb{Z}^2/\mathbb{Z}(2, 0) \cong \mathbb{Z}/2 \times \mathbb{Z}$.
:::

::: solution exr:ccls-spin-centers
$\mathrm{Spin}(5)$ has the type $B_2$ and $\mathrm{Spin}(7)$ has the type $B_3$. So both centers have the order $2$. $\mathrm{Spin}(6) \cong SU(4)$ has the type $A_3$, and its center is cyclic of order $4$. The quotients by the centers are $SO(5)$, $SO(7)$ and $PSU(4)$. The group $SO(6)$ lies between $\mathrm{Spin}(6)$ and $PSU(4)$.
:::

::: solution exr:ccls-octonion-product
We have $1 \cdot e_2 = e_2$, $1 \cdot e_4 = e_4$, $e_1e_2 = e_3$ and $e_1e_4 = e_5$. So the product is $e_2 + e_3 + e_4 + e_5$. The norms are $N(1 + e_1) = 2$ and $N(e_2 + e_4) = 2$, and the norm of the product is $4 = 2 \cdot 2$.
:::

::: solution exr:ccls-u3-dual
The datum is $X = X^\vee = \mathbb{Z}^3$ with the standard pairing. The roots are the six vectors $\mathbf{e}_j - \mathbf{e}_k$ with $j \ne k$, and each one is its own coroot. The dual datum has the same lattices and the same sets. So the identity of $\mathbb{Z}^3$ is an isomorphism.

@prop:ccls-dual-invariants says that $Z(U(3)) \cong \operatorname{Hom}(\pi_1(U(3)), U(1))$. Indeed $\pi_1(U(3)) \cong \mathbb{Z}$ and $\operatorname{Hom}(\mathbb{Z}, U(1)) \cong U(1)$, and the center consists of the scalars.
:::

::: solution exr:ccls-psu3-dual
Let $\Phi$ be the root system $A_2$ in a plane $E$ with the scalar product for which $(\alpha, \alpha) = 2$ for all roots. We identify $E$ with its dual by this scalar product. Then $\alpha^\vee = 2\alpha/(\alpha, \alpha) = \alpha$. So $\mathbb{Z}\Phi^\vee = \mathbb{Z}\Phi$ and $P^\vee = P$.

$SU(3)$ is simply connected. So its datum is $(P, \Phi, \mathbb{Z}\Phi^\vee, \Phi^\vee) = (P, \Phi, \mathbb{Z}\Phi, \Phi)$. $PSU(3)$ has a trivial center, so its datum is $(\mathbb{Z}\Phi, \Phi, P^\vee, \Phi^\vee) = (\mathbb{Z}\Phi, \Phi, P, \Phi)$. These two are dual to each other.
:::

::: solution exr:ccls-small
A semisimple root system has a dimension $\ell + |\Phi|$ that is a sum of numbers from @prop:ccls-table. The smallest are $3$ for $A_1$, $8$ for $A_2$ and $10$ for $B_2$. So up to dimension $6$ the algebra $\mathfrak{s}$ is $0$, $\mathfrak{su}(2)$ or $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. For $\mathfrak{s} = \mathfrak{su}(2)$ we use @prop:ccls-one-root with $k = \dim G - 3$, and for the third case @prop:ccls-four-groups.

| $\dim G$ | Groups | Number |
| --- | --- | --- |
| $0$ | $\{e\}$ | $1$ |
| $1$ | $U(1)$ | $1$ |
| $2$ | $U(1)^2$ | $1$ |
| $3$ | $U(1)^3$, $SU(2)$, $SO(3)$ | $3$ |
| $4$ | $U(1)^4$, $SU(2) \times U(1)$, $SO(3) \times U(1)$, $U(2)$ | $4$ |
| $5$ | $U(1)^5$, $SU(2) \times U(1)^2$, $SO(3) \times U(1)^2$, $U(2) \times U(1)$ | $4$ |
| $6$ | $U(1)^6$, three groups with $\mathfrak{s} = \mathfrak{su}(2)$ and $k = 3$, and the four of @prop:ccls-four-groups | $8$ |

The simple groups of dimension at most $8$ have the types $A_1$ and $A_2$. They are $SU(2)$, $SO(3)$, $SU(3)$ and $PSU(3)$, because $2$ and $3$ have two divisors each.
:::

::: solution exr:ccls-su2-cubed
A central element is $z = (\pm1, \pm1, \pm1)$, and it generates $\{e, z\}$. An automorphism of $SU(2)^3$ permutes the three factors, because it permutes the three simple ideals. It fixes the element $-1$ of a factor up to this permutation. All permutations occur. So the quotient depends only on the number $m$ of the signs $-1$ in $z$, and different $m$ give groups that are not isomorphic (@cor:lcor-equivalence).

- $m = 0$: $SU(2)^3$.
- $m = 1$: $SO(3) \times SU(2)^2$.
- $m = 2$: $SO(4) \times SU(2)$, because $(SU(2) \times SU(2))/\{\pm(1, 1)\} \cong SO(4)$.
- $m = 3$: $SU(2)^3/\{\pm(1, 1, 1)\}$, which is not a product of smaller groups. In a product of two nontrivial connected groups with this algebra one factor would have the algebra $\mathfrak{su}(2)$. The kernel would be a product of a subgroup of the center of this factor $SU(2)$ and a subgroup of the center of the other two. But $\{e, (-1, -1, -1)\}$ is not such a product.
:::

::: solution exr:ccls-outer-sun
By @cor:ccls-automorphisms we look for the $f \in \operatorname{Aut}(R)$ that keep the base. Such an $f$ gives a symmetry of the Dynkin diagram $A_{n-1}$. The simple roots span $X \otimes \mathbb{R}$, so the symmetry determines $f$. The other way round, a symmetry gives a linear map that permutes the roots and keeps the integers $\beta(\alpha^\vee)$. So it keeps $P$, and $X^*(T) = P$ for $SU(n)$. So the group is the group of the symmetries of the diagram. For $n \ge 3$ this is a line with $n - 1 \ge 2$ vertices, and its only symmetry except the identity is the reflection. So the order is $2$.

The map $x \mapsto \bar x$ takes the central element $\zeta I$ with $\zeta = e^{2\pi i/n}$ to $\bar\zeta I$. For $n \ge 3$ we have $\bar\zeta \ne \zeta$. An inner automorphism fixes the center, so complex conjugation is not inner.

For $n = 2$ the diagram has one vertex, and all automorphisms are inner. Here $\bar x = JxJ^{-1}$ with the matrix $J$ of @eq:mtor-j.
:::

::: solution exr:ccls-not-a-group
If $N(x) = N(y) = 1$, then $N(xy) = 1$ by @lem:ccls-octonion-rules. For $N(x) = 1$ we have $\bar xx = x\bar x = 1$, and $\bar x(xy) = y$, $(yx)\bar x = y$. So $\bar x$ is an inverse on both sides. By @pit:ccls-not-associative $(e_1e_2)e_4 = e_7$ and $e_1(e_2e_4) = -e_7$. So the associative law fails for unit octonions, and they are not a group.

Suppose that a Lie group $G$ is homeomorphic to $S^7$. Then it is compact, connected and simply connected, and its dimension is $7$. So it is semisimple by @cor:ccls-semisimple. The dimension of a semisimple group is a sum of dimensions from @prop:ccls-table. These are $3$, $8$ and numbers from $10$ on. No sum of them is $7$. This is a contradiction.
:::

::: solution exr:ccls-spin7-s7
*Part 1.* Let $u, w \in S^6$ be orthogonal. By @lem:ccls-octonion-rules $L_u$ is orthogonal, $L_u^2 = -1$ and $L_uL_w = -L_wL_u$. So $L_uL_wL_u^{-1} = -L_w$, and $L_uL_uL_u^{-1} = L_u$. As $r_uw = w$ and $r_uu = -u$, this is the formula for these two cases. Both sides are linear in $w \in \mathbb{R}^7$, so it holds for all $w$.

Let $h \in O(8)$ commute with all $L_w$, and let $a = h(1)$. Then $h(w) = hL_w1 = L_wh(1) = wa$ for imaginary $w$. This holds also for $w = 1$, so $h(x) = xa$ for all $x$. From $h(ww') = w\,h(w')$ we get $(ww')a = w(w'a)$ for all imaginary $w, w'$. Write $a = r + sb$ with real $r, s$ and an imaginary unit $b$. If $s \ne 0$, then $(ww')b = w(w'b)$ for all imaginary $w, w'$. By @lem:ccls-basic-triples some automorphism takes $b$ to $e_4$, so also $(ww')e_4 = w(w'e_4)$ for all $w, w'$. This is false for $w = e_1$ and $w' = e_2$. So $s = 0$ and $h = r$, and $r = \pm1$ because $h$ is orthogonal.

*Part 2.* Let $D = \{L_uL_v : u, v \in S^6\}$. It is compact and connected, it contains $L_uL_{-u} = 1$ and $L_uL_u = -1$, and $D^{-1} = D$ and $-D = D$. By part 1
$$ (L_uL_v)L_w(L_uL_v)^{-1} = L_{r_ur_vw} . $$
So each $h \in H$ has a rotation $\rho(h) \in SO(7)$ with $hL_wh^{-1} = L_{\rho(h)w}$, and $\rho \colon H \to SO(7)$ is a homomorphism. Each rotation of $\mathbb{R}^7$ is a product of at most three pairs of reflections. So $\rho(D \cdot D \cdot D) = SO(7)$. The kernel of $\rho$ is $\{\pm1\}$ by part 1. So $H = \pm D \cdot D \cdot D = D \cdot D \cdot D$, and $H$ is compact and connected. By @thm:gsub-closed-subgroup $H$ is a Lie group, and $\rho$ is a covering map with two sheets. As $\pi_1(SO(7))$ has the order $2$, a connected covering with two sheets is the universal one. So $H \cong \mathrm{Spin}(7)$.

Let $h \in H$ with $h(1) = 1$. Then $h(w) = hL_w1 = L_{\rho(h)w}h(1) = \rho(h)w$ for imaginary $w$. So $h(wx) = hL_wx = L_{\rho(h)w}h(x) = h(w)h(x)$ for all $x$, and $h$ is an automorphism of $\mathbb{O}$. Now let $g \in \operatorname{Aut}(\mathbb{O})$. The group is connected, so $g$ acts on $\mathbb{R}^7$ with the determinant $1$. There is an $h \in H$ with $\rho(h)w = g(w)$ for imaginary $w$. As $gL_wg^{-1} = L_{g(w)}$, the map $h^{-1}g$ commutes with all $L_w$. So $g = \pm h \in H$. So the subgroup that fixes $1$ is $\operatorname{Aut}(\mathbb{O}) = G_2$.

The orbit of $1$ is diffeomorphic to $H/G_2$ (@prop:gsub-orbit). Its dimension is $21 - 14 = 7$. So it is open in $S^7$, and it is compact. As $S^7$ is connected, the orbit is $S^7$.
:::

::: solution exr:ccls-trivial-center
Let $Z(G) = \{e\}$. Then $G$ is semisimple by @cor:ccls-semisimple, and $X^*(T) = \mathbb{Z}\Phi$ by @thm:ccls-classification. Let $\Phi_1, \dots, \Phi_m$ be the irreducible parts of $\Phi$. Let $G_j = S_j/Z(S_j)$, where $S_j$ is the simply connected group of $\Phi_j$. Then $G_j$ is a simple compact Lie group, and its character lattice is $\mathbb{Z}\Phi_j$. The product $G_1 \times \dots \times G_m$ has the root system $\Phi$ and the character lattice $\bigoplus_j\mathbb{Z}\Phi_j = \mathbb{Z}\Phi$. The coroots are determined by the roots, because the group is semisimple. So the root data are isomorphic, and $G \cong G_1 \times \dots \times G_m$ by @cor:ccls-isomorphic.
:::

::: solution exr:ccls-weights
Let $G$ be simply connected, and let $\lambda \in P$ be dominant. There is an irreducible module of finite dimension of $\mathfrak{g}_{\mathbb{C}}$ with the highest weight $\lambda$ (@cor:hwm-finite-classification). By @thm:lcor-integrate it is the derivative of a representation of $G$. This one is irreducible, because $G$ is connected and so the invariant subspaces are the same.

Now let each dominant weight of $P$ occur. Then each fundamental weight $\omega_i$ is a weight of a representation of $G$. So $e^{\omega_i}$ is a homomorphism $T \to U(1)$, and $\omega_i \in X^*(T)$. The $\omega_i$ are a basis of $P$, so $P \subseteq X^*(T)$. With @lem:ccls-center-bound we get $X^*(T) = P$. As $G$ is semisimple, it is simply connected by @cor:ccls-simply-connected.
:::

::: solution exr:ccls-aut-group
An automorphism $\phi$ of the connected group $G$ is determined by its derivative. So $\operatorname{Aut}(G)$ is a subgroup of $\operatorname{Aut}(\mathfrak{g})$.

*$\operatorname{Aut}(\mathfrak{g})$.* This is a closed subgroup of $GL(\mathfrak{g})$. It keeps the Killing form, which is negative definite. So it is compact. Its Lie algebra consists of the derivations of $\mathfrak{g}$, and these are the maps $\operatorname{ad}X$ (@thm:kill-derivations-inner). So its identity component is the connected group with the Lie algebra $\operatorname{ad}\mathfrak{g}$. This is $\operatorname{Ad}(G) \cong G/Z(G)$. As the group is compact, it has finitely many components.

*$\operatorname{Aut}(G)$.* Let $q \colon \widetilde G \to G$ be the universal covering. Each $\psi \in \operatorname{Aut}(\mathfrak{g})$ is the derivative of an automorphism $\Psi$ of $\widetilde G$, and $\psi$ belongs to $\operatorname{Aut}(G)$ exactly if $\Psi(\ker q) = \ker q$. The group $\operatorname{Aut}(\mathfrak{g})$ permutes the elements of the finite group $Z(\widetilde G)$ in this way. The elements of $\operatorname{Ad}(G)$ give inner automorphisms, which fix the center. So $\operatorname{Aut}(G)$ contains the identity component $\operatorname{Ad}(G)$, and it is a union of finitely many of its cosets. So it is closed, compact, and has the identity component $\operatorname{Ad}(G) \cong G/Z(G)$.

For the torus $U(1)^r$ the group is $GL(r, \mathbb{Z})$, which is discrete. For $r \ge 2$ it is infinite. So it has infinitely many components, and the statement is false. For $r = 1$ the group is $\{\pm1\}$, and the statement is true.
:::

::: solution exr:ccls-commuting
The plan is this. We write $x = \exp(2\pi iH)$ and translate the elements of $Z_G(x) \cap N(T)$ into affine maps that fix $H$. We show that such maps are products of reflections, and that each reflection comes from the identity component of $Z_G(x)$. If $G$ is trivial, there is nothing to show.

*The affine group.* Let $T$ be a maximal torus that contains $x$, let $V = i\mathfrak{t}$ with a scalar product that $W$ keeps, and let $x = \exp(2\pi iH)$ with $H \in V$. For $\alpha \in \Phi$ and $k \in \mathbb{Z}$ let $s_{\alpha,k}v = v - (\alpha(v) - k)\alpha^\vee$. This is the orthogonal reflection in the hyperplane $M_{\alpha,k} = \{v : \alpha(v) = k\}$, which we call a wall. Let $\mathcal{A}$ be the group of the maps $v \mapsto wv + c$ with $w \in W$ and $c \in \mathbb{Z}\Phi^\vee$. As $s_{\alpha,k}s_{\alpha,0}$ is the translation by $k\alpha^\vee$, the group $\mathcal{A}$ is generated by the $s_{\alpha,k}$. It permutes the walls, because $\alpha(\beta^\vee) \in \mathbb{Z}$ for all roots. Each bounded set meets only finitely many walls. The connected components of the complement of all walls are called alcoves. $\mathcal{A}$ permutes them.

*A wall between two points.* Suppose that the segment from $p$ to $q$ crosses the wall of a reflection $s$, and neither point is on it. Then $|sq - p| < |q - p|$, because $sq$ is on the same side as $p$. Let $C$ be an alcove, and let $\mathcal{A}'$ be the group that the reflections in the walls of $C$ generate. Let $C'$ be another alcove, $p \in C$ and $q \in C'$. The orbit $\mathcal{A}'q$ is discrete, so it has a point $aq$ with the smallest distance to $p$. If $aq \notin C$, then a wall of $C$ separates $p$ and $aq$, and the reflection in it gives a smaller distance. So $aC' = C$, and $\mathcal{A}'$ is transitive on the alcoves. Each wall is a wall of some alcove $aC$ with $a \in \mathcal{A}'$, so its reflection is $as a^{-1}$ with a reflection $s$ in a wall of $C$. So $\mathcal{A}' = \mathcal{A}$.

*An element of $\mathcal{A}$ that keeps an alcove is $1$.* Let $b \ne 1$ with $bC = C$. Write $b = s_1 \cdots s_m$ with reflections $s_i$ in walls $M_i$ of $C$ and with the smallest possible $m$. In the list $C, s_1C, s_1s_2C, \dots, bC = C$ the alcoves number $i$ and $i + 1$ are separated by one wall, $s_1 \cdots s_{i-1}M_i$. The first one is $M_1$. As the list returns to $C$, it crosses $M_1$ again. So $s_1 \cdots s_{i-1}M_i = M_1$ for some $i \ge 2$. For the reflections this means $(s_1 \cdots s_{i-1})s_i(s_1 \cdots s_{i-1})^{-1} = s_1$. So $s_1 \cdots s_i = s_1(s_1 \cdots s_{i-1}) = s_2 \cdots s_{i-1}$, and $b$ is a product of $m - 2$ reflections. This is a contradiction.

*The maps that fix $H$.* Let $a \in \mathcal{A}$ with $aH = H$. We claim that $a$ is a product of reflections $s_{\alpha,k}$ with $\alpha(H) = k$. Let $B$ be a small ball around $H$ that meets only walls through $H$, and let $C$ be an alcove with $H$ in its closure. Then $aC$ also has $H$ in its closure. Take $p \in C \cap B$ and $q \in aC \cap B$. The group generated by the reflections in the walls through $H$ keeps $B$. As above we find an element $a'$ of it such that no wall through $H$ separates $p$ and $a'q$. Then no wall at all separates them, so $a'aC = C$ and $a'a = 1$. This proves the claim.

*$Z_G(x)$ is connected.* Let $K$ be its identity component, and let $g \in Z_G(x)$. The tori $T$ and $gTg^{-1}$ are maximal tori of $K$, so $cgTg^{-1}c^{-1} = T$ for some $c \in K$. So we can suppose that $g \in N(T)$. Let $w \in W$ be the class of $g$. From $gxg^{-1} = x$ we get $H - wH \in X_*(T)$, and $X_*(T) = \mathbb{Z}\Phi^\vee$ because $G$ is simply connected. So $v \mapsto wv + (H - wH)$ is an element of $\mathcal{A}$ that fixes $H$. By the claim $w$ is a product of reflections $s_\alpha$ with $\alpha(H) \in \mathbb{Z}$. For such an $\alpha$ we have $e^\alpha(x) = 1$, so $x$ commutes with $\mathfrak{g}_{\pm\alpha}$, and $\varphi_\alpha(SU(2)) \subseteq K$. So $n_\alpha \in K$ represents $s_\alpha$. So $w$ has a representative in $K$, and $g \in KT = K$.

*The torus.* $y$ lies in the compact connected group $K = Z_G(x)$. So $y$ lies in a maximal torus $S$ of $K$. The element $x$ is in the center of $K$, so $x \in S$ by @cor:mtor-center. And $S$ lies in a maximal torus of $G$.

*$SO(3)$.* The statement is false there. The matrices $\operatorname{diag}(1, -1, -1)$ and $\operatorname{diag}(-1, -1, 1)$ commute. A maximal torus is a circle and has only one element of order $2$, so it cannot contain both.
:::

::: solution exr:ccls-triality
*The automorphism.* Let $G = \mathrm{Spin}(8)$ and $L = \mathfrak{g}_{\mathbb{C}}$, with the conjugation $\sigma$. Let $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ be a base, where $\alpha_2$ is the center of the Dynkin diagram $D_4$. As in the proof of @thm:ccls-uniqueness choose $e_i \in \mathfrak{g}_{\alpha_i}$ and $f_i = -\sigma e_i$ with $[e_i, f_i] = \alpha_i^\vee$. The permutation $\pi$ with $1 \mapsto 3 \mapsto 4 \mapsto 1$ and $2 \mapsto 2$ is a symmetry of the diagram. By @thm:ccls-isomorphism there is an automorphism $\tau$ of $L$ with $\tau e_i = e_{\pi(i)}$ and $\tau f_i = f_{\pi(i)}$. The maps $\tau^3$ and $\sigma\tau\sigma^{-1}\tau^{-1}$ fix all $e_i$ and $f_i$. So $\tau^3 = 1$, and $\tau$ commutes with $\sigma$ and maps $\mathfrak{g}$ to itself. As $G$ is simply connected, $\tau$ is the derivative of an automorphism of $G$ of order $3$, which we also call $\tau$.

*The fixed algebra.* Let $\mathfrak{k} = \{X \in \mathfrak{g} : \tau X = X\}$. The $12$ positive roots are $\alpha_2$, the three $\alpha_i$, the three $\alpha_2 + \alpha_i$, the three $\alpha_2 + \alpha_i + \alpha_j$, $\beta = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4$ and $\beta + \alpha_2$, with different $i, j \in \{1, 3, 4\}$. So $\tau$ has three fixed positive roots and three orbits of length $3$. For an orbit of length $3$ the fixed vectors in the sum of the three root spaces have the dimension $1$.

For the fixed roots $\tau$ is the identity on the root space. For $\alpha_2$ this holds because $\tau e_2 = e_2$. Let $y = [e_1, [e_3, [e_4, e_2]]]$. It is not $0$, because $\alpha_2 + \alpha_4$, $\alpha_2 + \alpha_4 + \alpha_3$ and $\beta$ are roots. The maps $\operatorname{ad}e_1$, $\operatorname{ad}e_3$ and $\operatorname{ad}e_4$ commute with each other, so $\tau y = y$. And $[e_2, y] \ne 0$ is fixed too. For the negative roots we apply $\sigma$.

On $i\mathfrak{t}$ the fixed vectors are the combinations of $\alpha_2^\vee$ and $\alpha_1^\vee + \alpha_3^\vee + \alpha_4^\vee$. So $\dim\mathfrak{k} = 2 + 2 \cdot (3 + 3) = 14$.

*The type.* Let $K_0$ be the identity component of the fixed group $K$. Its Lie algebra is $\mathfrak{k}$. Let $R \in i\mathfrak{t}$ be the element with $\alpha_i(R) = 1$ for all $i$. It is fixed by $\tau$, and no root is $0$ at $R$. So the centralizer of $R$ in $\mathfrak{g}$ is $\mathfrak{t}$, and in $\mathfrak{k}$ it is the space $\mathfrak{t}^\tau$ of the fixed elements of $\mathfrak{t}$. So $\mathfrak{t}^\tau$ is a maximal abelian subalgebra of $\mathfrak{k}$, and $K_0$ has the rank $2$ and $14 - 2 = 12$ roots. If the roots spanned only a line, there would be at most two. So they form a root system of rank $2$ with $12$ roots, and its type is $G_2$ (@thm:rsys-rank-two). A compact connected group of this type is unique, because $\mathbb{Z}\Phi = P$. So $K_0 \cong G_2$.

*$K$ is connected.* Let $S$ be the maximal torus of $K_0$ with the Lie algebra $\mathfrak{t}^\tau$, and let $g \in K$. After a multiplication with an element of $K_0$ we have $gSg^{-1} = S$. The conjugation with $g$ permutes the roots of $K_0$ and is linear. It keeps the root system $G_2$, so it keeps angles, and it permutes the six short roots, which form a regular hexagon. So it is one of the at most $12$ symmetries of this hexagon. The Weyl group of $G_2$ has the order $12$, so it contains all of them. So after a second multiplication with an element of $K_0$ the element $g$ commutes with $S$. As $R \in i\mathfrak{t}^\tau$, the centralizer $Z_G(S)$ has the Lie algebra $\mathfrak{t}$. It is connected (@thm:mtor-centralizer), so it is $T$, and $g$ is a fixed element of $T$.

By @lem:ccls-simply-connected-lattice the coroots $\alpha_1^\vee, \dots, \alpha_4^\vee$ are a basis of $X_*(T)$. So $T \cong U(1)^4$, and $\tau$ permutes the coordinates by $\pi$. The fixed elements are the $(t_1, t_2, t_1, t_1)$. They form a connected group with the Lie algebra $\mathfrak{t}^\tau$, so it is $S$. So $g \in S \subseteq K_0$, and $K = K_0 \cong G_2$.
:::

::: solution exr:ccls-lattices
The test `TestBetween` of `examples/G12/rootdata` does this with the function `Between`. It works in the basis of the simple coroots, and finds all lattices between the rows of the Cartan matrix and $\mathbb{Z}^\ell$.

| Type | $\pi_1$ | Center | Number of lattices |
| --- | --- | --- | --- |
| $A_5$ | $0$ | $\mathbb{Z}/6$ | $1$ |
| $A_5$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ | $1$ |
| $A_5$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ | $1$ |
| $A_5$ | $\mathbb{Z}/6$ | $0$ | $1$ |
| $D_4$ | $0$ | $(\mathbb{Z}/2)^2$ | $1$ |
| $D_4$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $3$ |
| $D_4$ | $(\mathbb{Z}/2)^2$ | $0$ | $1$ |
| $D_5$ | $0$ | $\mathbb{Z}/4$ | $1$ |
| $D_5$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $1$ |
| $D_5$ | $\mathbb{Z}/4$ | $0$ | $1$ |

For $D_4$ the three lattices in the middle all belong to $SO(8)$, by @ex:ccls-so8. In each line $|\pi_1| \cdot |Z|$ is the determinant of the Cartan matrix, so $6$, $4$ and $4$.
:::

::: solution exr:ccls-lean
For quaternions $a$ and $b$ we have $\overline{ab} = \bar b\bar a$. So $|ab|^2 = ab\,\bar b\bar a = a|b|^2\bar a = |a|^2|b|^2$, because the real number $|b|^2$ commutes with $a$. For $a = a_1 + a_2i + a_3j + a_4k$ with integers $a_n$ the number $|a|^2$ is $a_1^2 + a_2^2 + a_3^2 + a_4^2$. If $b$ has integer coordinates too, then so has $ab$. So the product of the two sums is the sum of the squares of the four coordinates of $ab$.

In Lean we write the norm as a sum of four squares, and `ring` checks the identity of polynomials.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

example (a b : ℍ[ℝ]) : normSq (a * b) = normSq a * normSq b := by
  simp only [normSq_def', re_mul, imI_mul, imJ_mul, imK_mul]
  ring
```

Mathlib defines `normSq` as a multiplicative map, so `map_mul normSq a b` is also a proof.
:::
