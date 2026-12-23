---
title: Solutions
---

## Check yourself

::: answer chk:tubn-opening
1. None. The torus is orientable, so each closed curve in it is two-sided.
2. The strip is a Möbius band, since $C \cdot C = 1$ for a line in $\mathbb{R}P^2$. The rest is a disc. The part of $S^2$ outside a strip round the equator consists of two caps, and the antipodal map exchanges them.
3. An annulus gives two pieces. The Möbius band gives one piece: the vectors $v \neq 0$ of $\nu_C$ form a connected set, because $v$ becomes $-v$ after one round.
:::

::: answer chk:tubn-tubes
1. Twice. In Step 3 it bounds the distance of $z$ and $z'$ if $E(z, v) = E(z', v')$, and so both pairs lie in one set on which $E$ is injective. For property 2 it keeps the points $z_j$ bounded. A bound for $|v|$ bounds the distance from $z + v$ to $z$. But $E(z, v)$ is $\rho(z + v)$, and the retraction $\rho$ moves the point once more, by an unknown distance.
2. Take $e((x, 0), v) = (x, v)$ for a vertical vector $v$. The image is $(0, 1) \times \mathbb{R}$, and the closed tube $(0, 1) \times [-c, c]$ is not closed in $\mathbb{R}^2$. The limit points with $x = 0$ or $x = 1$ are missing.
3. $f(z, w) = w$, with the regular value $1$.
4. No. The gradient of the function would be a normal field without zeros, so the normal bundle would be trivial. But it is the Möbius band.
:::

::: answer chk:tubn-isotopy
1. The velocity is the constant vector $y - x$, and it is given on the track, the segment of the points $(x + t(y - x), t)$ in $\mathbb{R}^n \times \mathbb{R}$. The theorem extends it to a field with compact support.
2. The velocity is a function on the track in $M \times J$. There the two points are $(F_0(x), 0)$ and $(F_1(x'), 1)$, and they are different.
3. No. By @thm:tubn-isotopy-extension an isotopy gives an ambient isotopy $\Phi$. The map $\Phi_t$ carries one pair to the other, and the linking number is a homotopy invariant of the map that defines it (@def:oint-linking-number). Along the isotopy the two circles stay disjoint, so the number stays $1$.
4. The middle of the knotted part belongs to the parameter $u = \frac1t$. The derivative of $k(u - \frac1t) + (\frac1t, 0, 0)$ with respect to $t$ is $\frac{1}{t^2} (k'(u - \frac1t) - \mathbf{e}_1)$. At this parameter it is $\frac{1}{t^2} (k'(0) - \mathbf{e}_1)$.
:::

::: answer chk:tubn-uniqueness
1. $f_t(z, y) = (z + t^2y^2, \ \frac1t(ty + zt^2y^2)) = (z + t^2y^2, \ y + tzy^2)$, and $f_0(z, y) = (z, y)$.
2. The map $e_1^{-1} \circ e_0$ makes sense only where $e_0$ takes values in the image of $e_1$. This holds near $S$ and not on all of $\nu_S$. Step 1 shrinks $e_0$ into this region.
3. The bundle $\nu_S$ is the vector space $T_pM$. The corollary says that two closed discs around $p$ that come from tubes differ by an ambient isotopy that fixes $p$.
4. In Step 1, one number $r$ must work for all $z \in S$. At the end the isotopy extension theorem needs that $\overline{D}_c\nu_S$ is compact.
:::

::: answer chk:tubn-gluing
1. For example $\kappa(y, s) = (1 - \frac{s}{2})y$ for $y \in S^{n-1}$ and $0 \leq s < 1$. Its image is the set $|x| > \frac12$. A height function is $b(x) = 1 - |x|^2$, since $db(-y) = 2$ at $y \in S^{n-1}$.
2. The first is the torus, the second the Klein bottle. Give $[0, 1] \times S^1$ the product orientation. The direction $\partial/\partial s$ points outward at $s = 1$ and inward at $s = 0$, so the two circles have opposite boundary orientations. The map $(1, w) \mapsto (0, w)$ reverses them, so it respects the rule of part 4 of @prop:tubn-gluing. The second map does not.
3. Here $c = 2$ and $a = 7 \equiv 1$ modulo $2$. So $M_A \cong L(2, 1) = \mathbb{R}P^3$.
4. It uses part 2 of @thm:tubn-collar, which needs a compact boundary.
:::

::: answer chk:tubn-discs
1. In Step 1. The equivalence classes are unions of components. If $M$ has several components, the centres of the two discs can lie in different ones, and no ambient isotopy moves one to the other.
2. There is none from $f$ to $f_1$, since an ambient isotopy preserves the orientation and $R$ reverses it. The images are the same set $D^2$, so for the images the constant isotopy works.
3. The diagonal matrix with the entries $1, 1, 1, -1$.
4. By @cor:tubn-disc-complement we may remove the unit ball. The rest is $\{ |x| \geq 1 \} \cong S^{n-1} \times [0, \infty)$. Two copies of it, glued by a diffeomorphism $\varphi$ of $S^{n-1}$, give $S^{n-1} \times \mathbb{R}$. To see this, use the identity on the first copy and $\varphi^{-1} \times \mathrm{id}$ on the second one.
:::

::: answer chk:tubn-corners
1. For the square the sides are $\{0, 1\} \times [0, 1]$ and $[0, 1] \times \{0, 1\}$, and $C$ consists of the four corners. For the cylinder they are $S^1 \times [0, 1]$ and $D^2 \times \{0, 1\}$, and $C = S^1 \times \{0, 1\}$.
2. $q(1, 1) = (0, \sqrt2)$ and $q(3, 4) = \frac15(-7, 24)$. The length of $q(s, t)$ is $\sqrt{s^2 + t^2}$, the same as before.
3. The image is the straight line $b = 0$. The map $q^{-1}$ takes this line to a curve that turns by a right angle. If $q^{-1}$ were smooth at $\mathbf{0}$, then $a \mapsto q^{-1}(a, 0)$ would have one derivative at $a = 0$. But the two one-sided derivatives are $(0, -1)$ and $(1, 0)$.
4. The function $u$ is zero for $s = 0$ and all $t$, so $\partial u/\partial t = 0$ at $(y, 0, 0)$. In the same way $\partial v/\partial s = 0$, since $v = 0$ for $t = 0$.
:::

::: answer chk:tubn-ehresmann
1. The lift of the fields. If $p|_{\partial E}$ is critical at $x$, no vector tangent to $\partial E$ at $x$ lies over some $\partial_i$. A field that is not tangent to $\partial E$ has flow lines that leave $E$.
2. No. The sphere is simply connected, so a map $f \colon S^2 \to \mathbb{R}/\mathbb{Z}$ lifts to $\tilde{f} \colon S^2 \to \mathbb{R}$ (@cor:covr-simply-connected-lift). The lift has a maximum, and there $d\tilde{f} = 0$, so $df = 0$.
3. All fibres are diffeomorphic, so each of them has one point, and $p$ is bijective. Since the dimensions agree, each $dp$ is an isomorphism, and the inverse of $p$ is smooth.
:::

::: answer chk:tubn-computing
1. Let the centre be $\mathbf{0}$. For $x, y$ on the sphere $|y - x|^2 = 2r^2 - 2\langle x, y \rangle$. The normal part of $y - x$ has the length $|\langle y - x, x/r \rangle| = (r^2 - \langle x, y \rangle)/r$. So $\varrho(x, y) = r$ for all pairs, and the reach is $r$.
2. It is $\frac12$. The curvature gives $1$. The shortest bottleneck is the gap between the circles, of length $1$.
3. The reach is at most $0.7$. There is no lower bound: between two sample points the curve can have a sharp bend or come close to itself.
4. The curvature. Its maximum is $a/b^2$ at the ends of the long axis, and $1/\kappa = b^2/a < b$. The short axis gives $\beta/2 = b$.
:::

## Exercises

::: solution exr:tubn-circle-tube
Let the centre of $S$ be $\mathbf{0}$. For $z \in S$ let $n = z/r$, and let $\mathbf{e}$ be a unit vector orthogonal to $P$.

1. The normal vectors at $z$ are $an$ with $a \in \mathbb{R}$, and $E(z, an) = (r + a)n$. For $|a| < r$ the number $r + a$ is positive, so the point $y = (r + a)n$ determines $n = y/|y|$ and $a = |y| - r$. If $c > r$, the vector $-rn$ is allowed at each $z$, and all these vectors go to $\mathbf{0}$. So $E$ is injective exactly for $c \leq r$. For $c = r$ the image is $\{ y \in P : 0 < |y| < 2r \}$, a disc without its centre.
2. The normal vectors are $an + b\mathbf{e}$, and $E(z, an + b\mathbf{e}) = (r + a)n + b\mathbf{e}$. If $a^2 + b^2 < r^2$, then $r + a > 0$, and the point determines $n$, $a$ and $b$ as before. For $c > r$ the point $\mathbf{0}$ has many preimages again. So the largest $c$ is $r$ too. The image is the set of the points at distance less than $r$ from $S$. It is an open solid torus whose hole is closed: it does not meet the axis $\mathbb{R}\mathbf{e}$, and only the point $\mathbf{0}$ of the axis is a limit point of it.
3. In $P$ the centre and the points with $|y| \geq 2r$. In $\mathbb{R}^3$ all points whose distance from $S$ is at least $r$.
:::

::: solution exr:tubn-pullback-normal
1. Let $k$ be the codimension of $Z$. By @thm:trnv-preimage-boundary $S$ is a submanifold of codimension $k$, and $T_zS$ is the preimage of $T_{f(z)}Z$ under $df_z$. For $v \in \nu_S$ at $z$ let $b_z(v)$ be the normal part of $df_z(v)$ in $T_{f(z)}N$, with respect to $T_{f(z)}Z$. If $b_z(v) = \mathbf{0}$, then $df_z(v) \in T_{f(z)}Z$, so $v \in T_zS$. Since $v$ is normal to $S$, it is $\mathbf{0}$. Both normal spaces have the dimension $k$, so $b_z$ is an isomorphism. The map $(z, v) \mapsto (z, b_z(v))$ is smooth, so it is an isomorphism from $\nu_S$ to the pullback of $\nu_Z$ (@lem:vbd-fibrewise-iso).
2. Take $Z = \{c\}$. The bundle $\nu_Z$ is the vector space $T_cN$ over one point, and its pullback is $S \times T_cN$.
3. The tangent plane of $S^2$ at $z \in C$ is the space orthogonal to $z$. The differential of $g|_{S^2}$ at $z$ is the product with $\operatorname{grad} g(z)$ on this plane. It is not $0$, since $\operatorname{grad} g(z)$ is not a multiple of $z$. So near $C$ the curve is a regular level set of $g|_{S^2}$, and part 2 applies. For each closed curve in $S^2$ the claim is @prop:mint-one-sided, because $S^2$ is orientable: the curve is two-sided, and a line bundle with a section without zeros is trivial.
:::

::: solution exr:tubn-klein-annulus
The maps of @ex:tubn-klein-curves generate the group of the maps
$$ g(x, y) = (x + k, \ (-1)^k y + l) , \qquad k, l \in \mathbb{Z} , $$ {#eq:tubn-klein-group}
and $\mathbb{R}^2 \to K$ is a covering. Let $\gamma \colon \mathbb{R} \to K$ be a parametrization of $C$ with period $1$ that is injective on $[0, 1)$ and has $\gamma'(t) \neq \mathbf{0}$, and let $\gamma(0) \notin A$. This is possible, since $C \cap A$ is finite. Let $\tilde{\gamma} = (x(t), y(t))$ be a lift. Then $\tilde{\gamma}(t + 1) = g(\tilde{\gamma}(t))$ for all $t$, with one map $g$ of the group.

*The strip.* Let $J$ be the rotation of $\mathbb{R}^2$ by a right angle, and let $n(t) = J\tilde{\gamma}'(t)$. This is a normal vector of the lifted curve. The linear part of $g$ is the matrix $G = \operatorname{diag}(1, (-1)^k)$, and $JG = (-1)^kGJ$. So $n(t + 1) = JG\tilde{\gamma}'(t) = (-1)^k G n(t)$. If $k$ is even, $n$ gives a normal field of $C$ without zeros, and the strip is an annulus. If $k$ is odd, each normal field of $C$ has the form $\mu(t)n(t)$ with $\mu(t + 1) = -\mu(t)$. So $\mu$ has a zero, the normal bundle is not trivial, and the strip is a Möbius band.

*The crossings.* The common points of $C$ and $A$ belong to the $t \in (0, 1)$ with $x(t) \in \mathbb{Z}$. At these $t$ we have $x'(t) \neq 0$, since the curves are transverse. So the integer part of $x(t)$ changes by $1$ or $-1$ there, and nowhere else. From $t = 0$ to $t = 1$ it changes by $k$ altogether. So the number of common points has the parity of $k$.

*The four curves.* The images of $y = 0$ and $y = \frac12$ meet $A$ once, and their strips are Möbius bands. The image of $y = \frac14$ meets $A$ twice, in $(0, \frac14)$ and in the image of $(1, \frac14)$, which is $(0, -\frac14)$. Its strip is an annulus. The fourth curve is $A$ itself. It is not transverse to $A$, but it is the limit of the curves $x = s$ for $s \to 0$. They do not meet $A$, so their strips are annuli, and so is the strip of $A$ by @prop:tubn-framed, with $g = x$.
:::

::: solution exr:tubn-move-point
1. The segment from $p$ to $q$ is a compact subset of the convex set $B$. Let $\lambda \colon \mathbb{R}^n \to [0, 1]$ be smooth with compact support in $B$ and $\lambda = 1$ on the segment. The flow of the field $V(y) = \lambda(y)(q - p)$ is an ambient isotopy with support in $B$, by @lem:tubn-time-flow. The curve $p + t(q - p)$ solves the equation for $0 \leq t \leq 1$, so $\Phi_1(p) = q$.
2. By the mean value theorem $|\lambda(y) - \lambda(y')| \cdot |q - p| \leq c|y - y'|$. So $|\Phi_t(y) - \Phi_t(y')| \geq (1 - c)|y - y'|$, and $\Phi_t$ is injective. In the same way $|d\Phi_t(w)| \geq (1 - c)|w|$, so the differential is invertible, and the image of $\Phi_t$ is open. The image is closed too, since $\Phi_t$ is the identity outside a compact set. So $\Phi_t$ is onto $\mathbb{R}^n$, and it is a diffeomorphism by the inverse function theorem. Also $\Phi_0 = \mathrm{id}$, because $h(0) = 0$, and $\Phi_1(p) = p + (q - p) = q$.
3. Let $d = |q - p| < R$, and choose $c$ with $d/R < c < 1$. Then $c/d > 1/R$. So there is a smooth function $\beta$ on $\mathbb{R}$ with values in $[0, c/d]$, with compact support in $(0, R)$ and with the integral $1$. Put $\lambda(y) = 1 - \int_0^{|y - p|} \beta(s) \, ds$. It is $1$ near $p$ and $0$ near the boundary of $B$ and outside $B$. Its gradient has the length $\beta(|y - p|) \leq c/d$.
:::

::: solution exr:tubn-double-mobius
1. Define two maps from $X$ to $K$ by
$$ i_1(x, v) = \bigl[ x, \tfrac{v}{4} \bigr] , \qquad i_2(x, v) = \bigl[ x, \tfrac12 - \tfrac{v}{4} \bigr] . $$ {#eq:tubn-double-klein}
They are well defined. For the first one, $(x + 1, -\frac v4)$ is equivalent to $(x, \frac v4)$. For the second one, $(x + 1, \frac12 + \frac v4)$ is equivalent to $(x, -\frac12 - \frac v4)$ and to $(x, \frac12 - \frac v4)$. A point of $K$ has a representative with $-\frac14 \leq y < \frac34$, and $|y| \leq \frac14$ and $\frac14 \leq y \leq \frac34$ are the images of $i_1$ and $i_2$. The maps $i_1$ and $i_2$ are embeddings onto two closed regions with a common boundary, the image of $y = \pm \frac14$. For $v = 1$ both maps give $y = \frac14$. For $v = -1$ they give $y = -\frac14$ and $y = \frac34$, which are equivalent. So $i_1 = i_2$ on $\partial X$, and together they give a homeomorphism $D(X) \to K$. Take the collar $v = \pm(1 - s)$ of $X$. In the chart $y$ of $K$ the bicollar near $y = \frac14$ is $y = \frac14 + \frac s4$, and near $y = -\frac14$ it is $y = -\frac14 - \frac s4$. So the homeomorphism is a diffeomorphism. The cores are the images of $y = 0$ and $y = \frac12$. The seam is the image of $y = \frac14$, one closed curve of length $2$.
2. Let $W$ be the Möbius band without an open disc. Its Euler characteristic is $0 - 1 = -1$, and that of a circle is $0$. By @thm:exc-mayer-vietoris $\chi(D(W)) = 2 \cdot (-1) - 0 = -2$. The surface $D(W)$ is compact, connected and without boundary, and it contains a Möbius band. It is not orientable, and by @cor:cw-distinct-surfaces it is homeomorphic to the surface $N_4$, a sum of four projective planes. It is also the Klein bottle of part 1 with two discs removed and the two boundary circles glued to each other.
:::

::: solution exr:tubn-double-bounds
1. Let $\chi \colon [0, 1) \to [0, 1]$ be smooth with $\chi(s) = 1$ for $s \leq \frac13$ and $\chi(s) = 0$ for $s \geq \frac23$. Put $b(\kappa(y, s)) = \chi(s)s + 1 - \chi(s)$, and $b = 1$ outside the image of $\partial X \times [0, \frac23]$. This image is compact, so it is closed, and $b$ is smooth. It is positive outside $\partial X$, and it is $s$ for $s \leq \frac13$.
2. The set $X'$ is closed in $X \times \mathbb{R}$ and bounded in the second factor, so it is compact. Let $(x, s) \in X'$. If $x \notin \partial X$, then $X \times \mathbb{R}$ is a manifold without boundary near $(x, s)$. The function $f = b(x) - s^2$ has $0$ as a regular value there: at a zero $s^2 = b(x) > 0$, so $\partial f/\partial s = -2s \neq 0$. So $X' = \{ f \geq 0 \}$ is a manifold with boundary $f = 0$ near $(x, s)$. If $x = y \in \partial X$, then $s = 0$. Near $(y, 0)$ the set $X'$ is $\{ (\kappa(y', \sigma), s) : \sigma \geq s^2 \}$. The condition $\sigma \geq 0$ follows from $\sigma \geq s^2$. So $(y', s, \sigma - s^2)$ are coordinates in $\partial X \times \mathbb{R} \times [0, \infty)$, and $X'$ is a manifold with boundary $\sigma = s^2$ there.
3. Let $g \colon [0, \frac13) \to [0, \frac13)$ be smooth with $g(t) = t^2$ near $0$, $g(t) = t$ for $t \geq \frac14$, and $g'(t) > 0$ for $t > 0$. For example $g = \mu t^2 + (1 - \mu)t$ with a smooth $\mu$ that falls from $1$ to $0$. Then $g' = 2\mu t + (1 - \mu) + \mu'(t^2 - t)$, and no term is negative. Write a point of $D(X)$ near the seam as $(y, t)$ with $|t| < \frac13$ in the bicollar @eq:tubn-bicollar with $t = -s$, so that $t \geq 0$ is the first copy. Let
$$ \Theta(y, t) = \Bigl( \kappa(y, g(|t|)), \ \operatorname{sign}(t) \sqrt{g(|t|)} \Bigr) , $$ {#eq:tubn-double-boundary}
and $\Theta(x) = (x, \pm\sqrt{b(x)})$ at the other points, with $+$ on the first copy. For $|t| \geq \frac14$ both rules agree. The map is a bijection onto the set $s^2 = b(x)$. Where $b > 0$ it is a diffeomorphism, since the root is smooth and $g' > 0$. Near the seam it is $(y, t) \mapsto (\kappa(y, t^2), t)$, and $(y, s)$ are coordinates on $\partial X'$ there. So $\Theta$ is a diffeomorphism.
4. We have $S^n = D(D^n)$ for $n \geq 1$, the torus is the double of the annulus, and the Klein bottle is the double of the Möbius band (@exr:tubn-double-mobius).
:::

::: solution exr:tubn-hopf-boundary
*Preparation.* Let $\kappa$ be a collar of $\partial X$. Near $\partial X$ the field has a component along $\partial/\partial s$, and at $s = 0$ it is negative. Since $\partial X$ is compact, this component is negative for $s \leq \varepsilon$, with some $\varepsilon > 0$. Let $\chi(s)$ be $1$ for $s \leq \varepsilon/3$ and $0$ for $s \geq 2\varepsilon/3$. Replace $V$ by $(1 - \chi)V - \chi \, \partial/\partial s$ there. The component along $\partial/\partial s$ stays negative, so there are no new zeros, and the old zeros have their old indices. So we may suppose that $V = -\partial/\partial s$ near $\partial X$.

1. The space $D(X)$ is a compact manifold, and $X$ is a retract of it by folding. So the homology of $X$ is a summand of the homology of $D(X)$, and all Betti numbers are finite. The two copies of $X$ are deformation retracts of open neighbourhoods, which we get from the bicollar, and their intersection is $\partial X$. By @thm:exc-mayer-vietoris the alternating sum of the ranks is $\chi(\partial X) - 2\chi(X) + \chi(D(X)) = 0$.
2. In the bicollar @eq:tubn-bicollar the first copy is $s \leq 0$, and there $V$ is $+\partial/\partial s$ in the coordinate of the bicollar. On the second copy take $-V$, which is $+\partial/\partial s$ too. The two fields fit together to a continuous field on $D(X)$. A zero $p$ of $V$ gives two zeros, with the indices $\operatorname{ind}_p(V)$ and $\operatorname{ind}_p(-V) = (-1)^n \operatorname{ind}_p(V)$, since the antipodal map of $S^{n-1}$ has the degree $(-1)^n$. By @thm:oint-poincare-hopf and part 1
$$ (1 + (-1)^n) \sum_p \operatorname{ind}_p(V) = 2\chi(X) - \chi(\partial X) . $$ {#eq:tubn-hopf-double}
For even $n$ the manifold $\partial X$ has odd dimension and no boundary. So $\chi(\partial X) = 0$ by @prop:pdual-odd-euler, and the claim follows. (If $\partial X = \emptyset$, use @thm:oint-poincare-hopf itself.)
3. Let $n$ be odd. The manifold $X'$ of @exr:tubn-double-bounds has the even dimension $n + 1$. Let $U(x, s) = (V(x), cs)$ with $c > 0$.

*$U$ points outward.* We have $X' = \{ s^2 - b(x) \leq 0 \}$, so we must show that the derivative of $s^2 - b$ in the direction $U$ is positive where $s^2 = b(x)$. It is $2cs^2 - db(V) = 2c \, b(x) - db(V(x))$. Near $\partial X$ we have $db(V) = -1$, so it is at least $1$. On the rest of $X$ the function $b$ has a positive minimum and $db(V)$ is bounded, so it is positive for large $c$.

*The zeros.* They are the points $(p, 0)$ with $V(p) = \mathbf{0}$. We show that $\operatorname{ind}_{(p, 0)}(U) = \operatorname{ind}_p(V)$. In a chart let $B' \subset \mathbb{R}^{n+1}$ be a closed ball around $(p, 0)$ without another zero, and $B = B' \cap \mathbb{R}^n$. As in the proof of @lem:oint-index-diffeo, there is a smooth $G$ near $B$, as close to $V$ as we like, whose zeros $p_i$ in $B$ are nondegenerate. Then $\operatorname{ind}_p(V)$ is the sum of the signs of $\det dG_{p_i}$. If $G$ is close enough to $V$, the homotopy from $(V, cs)$ to $(G, cs)$ has no zero on $\partial B'$. The zeros of $(G, cs)$ in $B'$ are the points $(p_i, 0)$, and the determinant there is $c \det dG_{p_i}$. So @lem:oint-direction gives the same sum.

*The end.* By part 2 for $X'$ the sum of the indices is $\chi(X')$. The maps $(x, s) \mapsto (x, (1 - t)s)$ stay in $X'$ and contract it to $X \times \{0\}$. So $\chi(X') = \chi(X)$.

4. On $D^n$ the field $V(x) = x$ points outward, and its only zero has the index $1 = \chi(D^n)$. If $V$ points inward, then $-V$ points outward, and $\sum_p \operatorname{ind}_p(V) = (-1)^n \chi(X)$.
:::

::: solution exr:tubn-euler-sum
1. Let $M^\circ$ be $M$ without the open disc. The manifold $M$ is the union of $M^\circ$ and a closed disc, and they meet in $S^{n-1}$. By @thm:exc-mayer-vietoris $\chi(M) = \chi(M^\circ) + 1 - \chi(S^{n-1})$, and the same holds for $N$. The sum $M \# N$ is the union of $M^\circ$ and $N^\circ$, which meet in $S^{n-1}$. So
$$ \chi(M \# N) = \chi(M^\circ) + \chi(N^\circ) - \chi(S^{n-1}) = \chi(M) + \chi(N) - 2 + \chi(S^{n-1}) . $$ {#eq:tubn-euler-sum}
Finally $\chi(S^{n-1}) + \chi(S^n) = 2$, since one of the two numbers is $2$ and the other one is $0$.
2. For $k$ copies of $\mathbb{R}P^2$ we get $k - 2(k - 1) = 2 - k$. For $k$ copies of $\mathbb{C}P^2$ we get $3k - 2(k - 1) = k + 2$.
3. In dimension $4$ a sum with $\mathbb{C}P^2$ raises $\chi$ by $1$, and a sum with $S^1 \times S^3$ lowers it by $2$, since $\chi(S^1 \times S^3) = 0$. Start with $S^4$, where $\chi = 2$. With $j$ copies of $\mathbb{C}P^2$ and $l$ copies of $S^1 \times S^3$ the number is $2 + j - 2l$. For $m \geq 2$ take $l = 0$ and $j = m - 2$. For $m < 2$ take $j \in \{0, 1\}$ with $j \equiv m$ modulo $2$, and $l = (2 + j - m)/2$.
:::

::: solution exr:tubn-collar-field
1. Cover $X$ by charts $U_i$ with a subordinate partition of unity $(\psi_i)$. In a chart to a half-space that meets $\partial X$ let $V_i = \partial/\partial x_n$, and in the other charts let $V_i = \mathbf{0}$. Put $V = \sum_i \psi_i V_i$. At a point of $\partial X$ a vector points inward exactly if its last component is positive, in each chart. A convex combination of such vectors is such a vector. So $V$ points inward along $\partial X$.
2. Let $y \in \partial X$. In a chart around $y$ extend $V$ to a smooth field on an open subset of $\mathbb{R}^n$. Its flow $\theta_s(x)$ is defined and smooth for $x$ near $y$ and $|s| < \varepsilon_y$, by @thm:vff-fundamental-flows. If we make $\varepsilon_y$ and the neighbourhood small, the last component of $V$ is positive at all points $\theta_s(x)$. So for $x \in \partial X$ the last coordinate of $\theta_s(x)$ is positive for $s > 0$ and negative for $s < 0$. In particular $\theta_s(x) \in X$ for $s \geq 0$. Integral curves of $V$ in $X$ with the same start agree, so the local maps fit together. Finitely many of the neighbourhoods cover $\partial X$, and $\varepsilon$ is the smallest of their numbers $\varepsilon_y$.
3. The differential of $\theta$ at $(y, 0)$ is the identity on $T_y\partial X$, and it sends $\partial/\partial s$ to the inward vector $V(y)$. So it is an isomorphism. By the inverse function theorem the extended map is a diffeomorphism between neighbourhoods of $(y, 0)$ and of $y$ in $\mathbb{R}^n$. By part 2 it sends $s \geq 0$ to $X$ and $s < 0$ to the outside. So near $(y, 0)$ the map $\theta \colon \partial X \times [0, \varepsilon) \to X$ is a diffeomorphism onto an open subset of $X$.

Suppose that $\theta$ is not injective on $\partial X \times [0, \varepsilon')$ for any $\varepsilon' > 0$. Then there are points $(y_j, s_j) \neq (y_j', s_j')$ with the same image and with $s_j, s_j' \to 0$. After the choice of a subsequence $y_j \to y$ and $y_j' \to y'$. In the limit $y = y'$. So for large $j$ both points lie in a neighbourhood of $(y, 0)$ where $\theta$ is injective, a contradiction. So for a small $\varepsilon'$ the map $\theta$ is an injective local diffeomorphism on $\partial X \times [0, \varepsilon')$, and $\kappa(y, s) = \theta_{\varepsilon's}(y)$ is a collar.
:::

::: solution exr:tubn-proper-diffeo
1. For $n = 0$ there is nothing to show. For $n \geq 1$, by @thm:tubn-ehresmann $p$ is onto, and it is a covering with finitely many sheets. The space $\mathbb{R}^n$ is connected and simply connected, so the identity of the base has a lift $\sigma \colon \mathbb{R}^n \to \mathbb{R}^n$ with $p \circ \sigma = \mathrm{id}$ through any point $x$ (@cor:covr-simply-connected-lift). Then $\sigma \circ p$ and $\mathrm{id}$ are two lifts of $p$ that agree at $x$, so they are equal. Hence $p$ is bijective. Each $dp$ is an isomorphism, so $p$ is a diffeomorphism.
2. Suppose that $p \colon \mathbb{R}^n \to \mathbb{R}^m$ is a proper submersion with $n > m \geq 1$. The fibre $F = p^{-1}(\mathbf{0})$ is a compact manifold without boundary of dimension $n - m \geq 1$, and it is not empty. The map $H(x, t) = (1 - t)x$ contracts $F$ in $\mathbb{R}^n$, and the image of $F \times [0, 1]$ is compact. So $p \circ H$ takes its values in a cube $Q = (-R, R)^m$. The proof of @thm:tubn-ehresmann works for this cube, since the base is one chart: take $\chi = 1$ on $Q$. So there is a diffeomorphism $\Psi \colon F \times Q \to p^{-1}(Q)$ with $\Psi(x, \mathbf{0}) = x$. Let $\operatorname{pr}$ be the projection from $F \times Q$ to $F$. The maps $\operatorname{pr} \circ \Psi^{-1} \circ H_t$ are a homotopy from the identity of $F$ to a constant map. So $F$ is contractible. By @prop:mint-contractible this is impossible for a compact manifold of positive dimension without boundary.
3. The map $(x, y) \mapsto (e^x \cos y, e^x \sin y)$ has the determinant $e^{2x} \neq 0$, and $(0, 0)$ and $(0, 2\pi)$ have the same image. It is not proper.
:::

::: solution exr:tubn-two-discs
1. Lift $\varphi$ to a smooth function $g$ with $\varphi(e^{i\theta}) = e^{ig(\theta)}$. Then $g' \neq 0$ everywhere, and $g(\theta + 2\pi) = g(\theta) + 2\pi d$ with an integer $d$. Since $g$ is monotone, $d \neq 0$. If $|d| \geq 2$, then $g$ takes the value $g(0) + 2\pi$ or $g(0) - 2\pi$ at a point of $(0, 2\pi)$, and $\varphi$ is not injective. So $d = \pm 1$, and $g'$ has the sign of $d$. Let $g_t(\theta) = (1 - t)g(\theta) + t \, d\theta$. Its derivative has the sign of $d$, and $g_t(\theta + 2\pi) = g_t(\theta) + 2\pi d$. So $g_t$ maps an interval of length $2\pi$ bijectively to such an interval, and it gives a diffeomorphism $\varphi_t$ of $S^1$. We have $\varphi_0 = \varphi$, and $\varphi_1$ is $w \mapsto w$ or $w \mapsto \bar{w}$.
2. By part 1 and @prop:tubn-isotopic-gluing we may suppose that the gluing map is the identity or the reflection. The reflection extends to $D^2$. So part 2 of that proposition, with $\alpha = \mathrm{id}$ and $\beta$ the reflection, says that both cases give the same manifold. For the identity it is $D(D^2) = S^2$.
3. Let $\varphi_1$ be the end of the isotopy of part 1. It extends to an isometry $L$ of $D^2$. The maps $\varphi_t \circ \varphi_1^{-1}$ lead from $\varphi \circ \varphi_1^{-1}$ to the identity. As in @eq:tubn-collar-twist, a collar of $S^1$ in $D^2$ gives a diffeomorphism $\Psi$ of $D^2$ that is $\varphi \circ \varphi_1^{-1}$ on $S^1$ and the identity inside. Then $\Psi \circ L$ extends $\varphi$.
:::

::: solution exr:tubn-one-form
1. Fix $x_0 \in M$, and let $f(x)$ be the class of $\int_{x_0}^x \alpha$ modulo $\mathbb{Z}$, along any path. Two paths differ by a closed curve, so $f$ is well defined. Near each point $\alpha = dg$ with a smooth function $g$, and $f$ is $g$ plus a constant. So $f$ is smooth and $f^*(dt) = \alpha$. Since $\alpha$ has no zeros, $f$ is a submersion. The manifold $M$ is compact, so $f$ is a fibration by @thm:tubn-ehresmann.
2. If all integrals were $0$, then $\alpha = dg$ on $M$ with a function $g$, and at a maximum of $g$ the form would be zero. So the group is $d\mathbb{Z}$ with $d \geq 1$.

*Case $d = 1$.* Choose a metric on $M$. The vector field $V$ that belongs to $\alpha$, divided by $|\alpha|^2$, has $\alpha(V) = 1$. Its flow $\theta_s$ exists for all times, and $f(\theta_s(x)) = f(x) + s$. Let $x$ and $x'$ be points of one fibre, and let $\gamma$ be a path in $M$ from $x$ to $x'$. The number $\int_\gamma \alpha$ is an integer $k$, because $f(x) = f(x')$. There is a closed curve with the integral $-k$, and with a path to $x'$ and back it starts at $x'$. Add it to $\gamma$. So we may suppose that $\int_\gamma \alpha = 0$. Let $a(t)$ be the integral of $\alpha$ over $\gamma$ from $0$ to $t$. The path $t \mapsto \theta_{-a(t)}(\gamma(t))$ stays in the fibre, since $f(\gamma(t)) = f(x) + a(t)$. It goes from $x$ to $x'$, since $a(0) = a(1) = 0$. So the fibre is connected.

*General case.* The form $\alpha/d$ gives a map $f_1$ with connected fibres, and $f = m \circ f_1$ with $m(t) = d \cdot t$ on $\mathbb{R}/\mathbb{Z}$. Each point has $d$ preimages under $m$. So a fibre of $f$ is the union of $d$ fibres of $f_1$, which are closed, disjoint and connected.
3. Here $f(x, y) = 2x + 4y$ modulo $1$. A loop of the class $(p, q)$ has the integral $2p + 4q$, so $d = 2$, and $f_1(x, y) = x + 2y$. The fibre of $f$ over $c$ consists of the two closed curves $x + 2y = \frac c2$ and $x + 2y = \frac{c + 1}{2}$ modulo $1$. Both are straight and go in the direction $(-2, 1)$.
:::

::: solution exr:tubn-homology-spheres
1. For a compact connected oriented $n$-manifold the groups $H_0$ and $H_n$ are $\mathbb{Z}$. For $0 < k < n$ @thm:pdual-closed gives $H_k \cong H^{n-k}$. So by @prop:tubn-sum-homology $H_k(M \# N) \cong H_k(M) \oplus H_k(N)$ for $0 < k < n$. The sum is $0$ exactly if both terms are $0$.
2. Let $M^\circ$ be $M$ without the open disc. It is a deformation retract of $M$ without a point, so $\pi_1(M^\circ) \cong \pi_1(M)$ by @prop:trnv-complement, since the codimension of a point is $n \geq 3$. The same holds for $N$. Thicken $M^\circ$ and $N^\circ$ in $M \# N$ to open sets with the bicollar. Their intersection is $S^{n-1} \times (-1, 1)$, which is simply connected for $n \geq 3$. So @thm:svk-van-kampen gives the free product.
3. Let $P_k$ be the connected sum of $k$ copies of $P$. By part 1 it is a homology sphere, and by part 2 its group is the free product of $k$ copies of $G$. A homomorphism from this product to $G$ is a $k$-tuple of homomorphisms $G \to G$. So their number is $h^k$, where $h$ is the number of homomorphisms $G \to G$. It is finite, since $G$ is finite, and $h \geq 2$, because the identity and the trivial homomorphism are different. So the groups $\pi_1(P_k)$ for $k = 1, 2, 3, \dots$ are not isomorphic to each other, and no two of the manifolds $P_k$ are homeomorphic.
:::

::: solution exr:tubn-mapping-tori
1. Let $I$ be an open interval of length at most $1$, and let $U$ be its image in $\mathbb{R}/\mathbb{Z}$. Each orbit over $U$ has exactly one point in $M \times I$. So $M \times I \to p^{-1}(U)$ is a bijection, where $p([x, s]) = s$ modulo $1$, and it is a homeomorphism, since the maps of the group are. For two intervals the change from one description to the other is $(x, s) \mapsto (f^k(x), s - k)$ on each part of the intersection, which is smooth. Three such intervals cover the circle, so $T_f$ is second countable. Two points over different points of the circle have disjoint neighbourhoods, and two points over $U$ too. So $T_f$ is a manifold, and the maps $M \times I \to p^{-1}(U)$ show that $p$ is a bundle with the fibre $M$.
2. Let $f_t$ be the isotopy from $f_0 = f$ to $f_1 = g$, constant for $t \leq 0$ and for $t \geq 1$. For $0 \leq s \leq 1$ let $\psi_s = g^{-1} \circ f_{2 - 3s}$. It is the identity for $s \leq \frac13$ and $g^{-1} \circ f$ for $s \geq \frac23$. Extend this family to all $s \in \mathbb{R}$ by
$$ \psi_s = g^{-1} \circ \psi_{s-1} \circ f . $$ {#eq:tubn-equivariant}
For $s = 1$ the rule gives $g^{-1} \circ f$, which agrees with the first definition. The family is constant near each integer, so it is smooth in $(x, s)$. Let $\Psi(x, s) = (\psi_s(x), s)$ on $M \times \mathbb{R}$. It is a bijection with an invertible differential, so it is a diffeomorphism. By @eq:tubn-equivariant $\psi_{s-1}(f(x)) = g(\psi_s(x))$. So $\Psi$ sends the pair $(f(x), s - 1)$ to $(g(\psi_s(x)), s - 1)$, and it carries the orbits of $f$ to the orbits of $g$. It gives a diffeomorphism $T_f \to T_g$.
3. By @exr:tubn-two-discs we need the identity and the reflection only. The identity gives the torus. For the reflection write $w = e^{2\pi iy}$. The points $(y, s)$, $(y + 1, s)$ and $(-y, s - 1)$ are identified, and this is the Klein bottle of @ex:tubn-klein-curves with $x = s$.
4. The manifold $E$ is compact, since $p$ is proper. As in the proof of @thm:tubn-ehresmann there is a field $V$ on $E$ with $dp(V) = \partial/\partial t$. Its flow satisfies $p(\theta_s(x)) = p(x) + s$. Let $F = p^{-1}(0)$. All fibres are diffeomorphic, so $F \cong M$. The map $f = \theta_1|_F$ is a diffeomorphism of $F$. The map $F \times \mathbb{R} \to E$, $(x, s) \mapsto \theta_s(x)$, is onto, because $e = \theta_s(\theta_{-s}(e))$ for $s$ in the class $p(e)$. Its differential is an isomorphism, since $V$ is not tangent to the fibres. If $\theta_s(x) = \theta_{s'}(x')$, then $s' = s - k$ with $k \in \mathbb{Z}$, and $x' = \theta_k(x) = f^k(x)$. So it induces a diffeomorphism $T_f \to E$.
:::

::: solution exr:tubn-rn-isotopic
1. The maps $f - tf(\mathbf{0})$ are an isotopy to a diffeomorphism that fixes $\mathbf{0}$, so let $f(\mathbf{0}) = \mathbf{0}$. For $0 < t \leq 1$ let $f_t(x) = \frac1t f(tx)$, a diffeomorphism of $\mathbb{R}^n$. By the fundamental theorem of calculus $f(x) = B(x)x$ with a smooth matrix $B(x)$ and $B(\mathbf{0}) = df_{\mathbf{0}}$. So $f_t(x) = B(tx)x$, which is smooth in $(x, t)$ also at $t = 0$, and $f_0$ is the linear map $df_{\mathbf{0}}$. Its determinant is positive. @lem:tubn-gl gives a smooth path of invertible matrices from it to $I$. Join the three pieces with the step function $h$.
2. If an isotopy has compact support, its end is the identity outside a compact set. But the translation has no fixed point. For the ball $B$ let $\lambda$ be a smooth function with compact support that is $1$ on a ball that contains $B$ and $B + \mathbf{e}_1$. This larger ball is convex. So the flow of the field $\lambda\mathbf{e}_1$ moves $x \in B$ to $x + t\mathbf{e}_1$ for $0 \leq t \leq 1$.
3. Let $\overline{B}$ be the closed ball. By part 1 there is an isotopy $f_t$ from the identity to $f$ through diffeomorphisms. Its restriction to $\overline{B}$ is an isotopy of embeddings of the compact manifold $\overline{B}$ in $\mathbb{R}^n$, from the inclusion to $f|_{\overline{B}}$. By @thm:tubn-isotopy-extension there is an ambient isotopy $\Phi$ with compact support and $\Phi_1(x) = f(x)$ for all $x \in \overline{B}$.
:::

::: solution exr:tubn-tischler
*1 gives 2.* Let $f \colon M \to \mathbb{R}/\mathbb{Z}$ be a submersion and $\alpha = f^*(dt)$. This form is closed, since $dt$ is closed, and it has no zeros, since $df_x$ is onto for each $x$.

*2 gives 1.* Let $\alpha$ be closed without zeros. The homology of the compact manifold $M$ is finitely generated, as G5 says in @sec:pdual-consequences. So $H_1(M)$ is the sum of a finite group and a free group with a basis $a_1, \dots, a_b$. By @thm:shom-hurewicz each $a_i$ is the class of a closed curve $c_i$, and we can choose it smooth. By @thm:drc-de-rham there are closed $1$-forms $\beta_1, \dots, \beta_b$ with $\int_{c_i} \beta_j = 1$ for $i = j$ and $0$ for $i \neq j$. For real numbers $\varepsilon_j$ the form
$$ \alpha' = \alpha + \sum_{j=1}^b \varepsilon_j \beta_j $$ {#eq:tubn-rational-form}
is closed, and $\int_{c_i} \alpha' = \int_{c_i} \alpha + \varepsilon_i$. Choose a metric. Since $M$ is compact, $|\alpha|$ has a positive minimum, and the $|\beta_j|$ are bounded. So for small $\varepsilon_j$ the form $\alpha'$ has no zeros. The rational numbers are dense, so we can choose small $\varepsilon_i$ such that all the numbers $\int_{c_i} \alpha'$ are rational.

Let $q \geq 1$ be a common denominator. The integral of the closed form $q\alpha'$ over a closed curve depends only on the class of the curve in $H_1(M)$, and it is a homomorphism. It is $0$ on classes of finite order and an integer on each $a_i$. So all integrals of $q\alpha'$ over closed curves are integers, and @exr:tubn-one-form gives a fibration $M \to \mathbb{R}/\mathbb{Z}$.
:::

::: solution exr:tubn-reach-curves
1. The program in `examples/G9/tubes` prints the following values, here with six digits.

| curve | output | $1/\kappa$ |
| --- | --- | --- |
| ellipse $(1, 1)$ | $1.000000$ | $1$ |
| ellipse $(2, 1)$ | $0.500004$ | $0.5$ |
| ellipse $(3, 1)$ | $0.333340$ | $0.333333$ |
| ellipse $(3, 2)$ | $1.333337$ | $1.333333$ |
| $r = 1 + 0.1 \cos 3t$ | $0.605001$ | $0.605$ |
| $r = 1 + 0.3 \cos 2t$ | $0.676001$ | $0.676$ |
| $r = 1 + 0.2 \cos 5t$ | $0.152405$ | $0.152381$ |
| knot $(2, 3)$ | $0.831642$ | $1.430293$ |
| knot $(2, 5)$ | $0.564406$ | $1.208041$ |
| knot $(3, 5)$ | $0.534271$ | $1.380513$ |

A bottleneck decides for the three knots: the output is much smaller than $1/\kappa$, and the program names two points that are far apart on the curve. For the circle both numbers are $1$. For the other six curves the curvature decides, and the best pair consists of neighbours.

2. For a curve $r(t)$ in polar coordinates $\kappa = |r^2 + 2r'^2 - rr''| / (r^2 + r'^2)^{3/2}$. At $t = 0$ we have $r = 1 + a$, $r' = 0$ and $r'' = -ak^2$. At $t = \pi/k$ we have $r = 1 - a$, $r' = 0$ and $r'' = ak^2$. So the values are
$$ \frac{1 + a + ak^2}{(1 + a)^2} \quad \text{and} \quad \frac{|1 - a - ak^2|}{(1 - a)^2} . $$ {#eq:tubn-flower-curvature}
The curve is symmetric to the axes at these two angles. So the curvature is an even function of the distance of $t$ from these parameters, and its derivative is $0$ there. For $(0.1, 3)$ the values are $2/1.21$ and $0$. The larger one gives $1/\kappa = 0.605$. For $(0.3, 2)$ they are $2.5/1.69$ and $0.5/0.49$, so $1/\kappa = 0.676$. For $(0.2, 5)$ they are $6.2/1.44$ and $4.2/0.64$. Here the second one is larger, and $1/\kappa = 0.152381$: the curve bends most where it is dented inward. All three numbers agree with the table.

3. The outputs are $0.536708$ for $20$ points, $0.500370$ for $200$ points and $0.500004$ for $2000$ points. By @eq:tubn-ellipse-pair the error is $\frac34(1 - \cos\theta) \approx \frac38\theta^2$ with $\theta = 2\pi/m$ for $m$ points. So ten times as many points make the error about $100$ times smaller.
:::

::: solution exr:tubn-lean-flow
A solution that starts at the point $\Phi(a, b, x)$ at the time $b$ is the solution through $x$ at the time $a$, by uniqueness. So $\Phi(b, a, \cdot)$ and $\Phi(a, b, \cdot)$ are inverse to each other.

```lean
import Mathlib.Analysis.ODE.ExistUnique

open scoped NNReal

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {K : ℝ≥0}
    {V : ℝ → E → E} (hV : ∀ t, LipschitzWith K (V t)) {Φ : ℝ → ℝ → E → E}
    (start : ∀ a x, Φ a a x = x)
    (flow : ∀ a x t, HasDerivAt (fun s => Φ a s x) (V t (Φ a t x)) t) (t : ℝ) :
    Function.Bijective (Φ 0 t) := by
  have back : ∀ a b x, Φ b a (Φ a b x) = x := by
    intro a b x
    have h : (fun s => Φ b s (Φ a b x)) = fun s => Φ a s x :=
      ODE_solution_unique_univ (s := fun _ => Set.univ) (t₀ := b)
        (fun s => (hV s).lipschitzOnWith)
        (fun s => ⟨flow b (Φ a b x) s, Set.mem_univ _⟩)
        (fun s => ⟨flow a x s, Set.mem_univ _⟩)
        (start b (Φ a b x))
    have h' := congrFun h a
    simpa [start] using h'
  exact Function.bijective_iff_has_inverse.mpr ⟨Φ t 0, back 0 t, back t 0⟩
```

The proof needs no compact support. Its hypothesis is a solution for all times, and the Lipschitz constant gives uniqueness.
:::
