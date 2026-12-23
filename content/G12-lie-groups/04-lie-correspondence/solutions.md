---
title: Answers and solutions
---

## Check yourself

::: answer chk:lcor-opening
1. The quaternion is $\cos(\theta/2) + \sin(\theta/2)\mathbf{n}$. For $\theta = 6\pi$ it is $\cos 3\pi = -1$. An odd number of full turns ends at $-1$.
2. Only the homomorphism $q \mapsto I$. It has the differential $0$, and $SU(2)$ is connected, so there is no other one.
3. For the integers $c$. A homomorphism with this differential takes $e^{ix}$ to $e^{icx}$. For $x = 2\pi$ this gives $e^{2\pi ic} = 1$, so $c \in \mathbb{Z}$. Conversely $z \mapsto z^c$ is a homomorphism for each integer $c$.
:::

::: answer chk:lcor-subgroups
1. The group $SL(n, \mathbb{R})$. It is a connected Lie subgroup (@prop:gliea-connected) with the algebra $\mathfrak{sl}(n, \mathbb{R})$, and by part 2 of @thm:lcor-subgroup there is only one.
2. $H_1 \subseteq H_2$, since $\exp \mathfrak{h}_1 \subseteq \exp \mathfrak{h}_2$. The exponential map of $H_2$ is the restriction of $\exp$. So $H_1$ is also the connected Lie subgroup of $H_2$ with the algebra $\mathfrak{h}_1$.
3. In step 1, where $X * Y$ is a series of brackets of $X$ and $Y$ and so lies in $\mathfrak{h}$. The transition maps and the product use this. Step 4 uses it again for $\operatorname{Ad}(\exp Z)\mathfrak{h} = \mathfrak{h}$.
:::

::: answer chk:lcor-universal-cover
1. The group is $\mathbb{R}^n$ with the projection $\mathbb{R}^n \to \mathbb{R}^n/\mathbb{Z}^n$, and the kernel is $\mathbb{Z}^n$.
2. The group must be connected. The universal cover of G5 exists for path-connected spaces. The proof also uses that the cover is connected each time that it compares two lifts.
3. No. The space has the homotopy type of the figure eight, and the fundamental group of the figure eight is not abelian (@ex:svk-figure-eight). By @prop:lcor-pi1-abelian this cannot happen for a Lie group.
:::

::: answer chk:lcor-integrate
1. Only the trivial one. The differential $\varphi$ satisfies $\varphi([X, Y]) = [\varphi(X), \varphi(Y)] = 0$, because $\mathfrak{h}$ is abelian. Since $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$, we have $\varphi = 0$.
2. Let $G = H = \mathbb{R}/\mathbb{Z}$ and $\varphi(x) = \sqrt2 \, x$. Then $K$ is the line with the slope $\sqrt2$ through $(0, 0)$ on the torus $G \times H$. It is dense and not closed.
3. The left velocity of $\gamma$ is $2\pi i$. So $h^{-1}h' = 2\pi ic$ and $h(t) = e^{2\pi ict}$. The loop $\gamma$ generates $\pi_1(U(1))$. Hence $\varphi$ integrates exactly if $h(1) = e^{2\pi ic} = 1$, that is $c \in \mathbb{Z}$.
:::

::: answer chk:lcor-third
1. The simply connected one is $\mathbb{R}$. Its discrete subgroups are $a\mathbb{Z}$ with $a \ge 0$, and $x \mapsto x/a$ takes $a\mathbb{Z}$ to $\mathbb{Z}$ for $a > 0$. So the groups are $\mathbb{R}$ and $\mathbb{R}/\mathbb{Z} \cong U(1)$.
2. In $[\mathfrak{g}, \mathfrak{g}] \ne \mathfrak{g}$, which gives the ideal $\mathfrak{n}$ of codimension $1$. The ideal is solvable again, so the induction can go on.
3. Yes. The kernel of $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ is the center of the connected group $G$ (@cor:gliea-center). So $\operatorname{Ad}$ is one to one, and $G$ is isomorphic to a Lie subgroup of $GL(\mathfrak{g})$.
:::

::: answer chk:lcor-spin
1. The elements are $(i, i)$ and $(-i, -i)$. The map fixes $1$ and $i$. It takes $j$ to $ij\bar i = -iji = -j$, and $k$ to $-k$.
2. No. Both have the algebra $\mathfrak{so}(4)$, and @ex:lcor-so4-groups shows that they are not isomorphic.
3. The two matrices $\operatorname{diag}(e, e^{-1})$ and $-\operatorname{diag}(e, e^{-1})$.
:::

::: answer chk:lcor-not-matrix
1. That it is simply connected. Only for this reason does $\varphi_{\mathbb{C}}$ integrate.
2. Yes. It is $SU(n) \times \mathbb{R}$ by @ex:lcor-un-cover. The pair $(A, t)$ goes to the block matrix with the blocks $A$ and $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$.
3. Yes. The algebra is $\mathfrak{sl}(2, \mathbb{R})$, which consists of matrices.
:::

::: answer chk:lcor-unitary-trick
1. The two steps that go from the algebra to the group: from $\mathfrak{su}(n)$ to $SU(n)$, and from $\mathfrak{sl}(n, \mathbb{C})$ to $SL(n, \mathbb{C})$. The other steps need only that the groups are connected.
2. Yes. Let $F$ be a continuous representation of $U(1)$ with $dF(i) = iB$. Then $e^{2\pi iB} = I$, so $B$ is diagonalizable with integer eigenvalues. So $F$ is a sum of maps $z \mapsto z^k$ with $k \in \mathbb{Z}$, and these extend to $\mathbb{C}^\times$. The extension is unique, because its differential is complex linear. For the algebras the statement is false: $ix \mapsto icx$ integrates only for $c \in \mathbb{Z}$.
3. $V_0$, $V_2$ and $V_4$, of the dimensions $1$, $3$ and $5$.
:::

::: answer chk:lcor-computing
1. At $\cos 540° + \sin 540° \, \mathbf{n} = -1$, since these are three full turns.
2. The vector $(a + d, c - b)$ is $(2, -2)$. So $\theta = -45°$.
3. It is $0$. For a symmetric positive definite $g$ we have $g = R(0)g$, so $\theta = 0$ all the time.
:::

## Exercises

::: solution exr:lcor-so3-groups
The simply connected group is $SU(2)$, and its center is $\{1, -1\}$ (@ex:gliea-center-sun). This group has the two subgroups $\{1\}$ and $\{1, -1\}$. By @cor:lcor-equivalence the groups are $SU(2)$ and $SU(2)/\{1, -1\} \cong SO(3)$. They are not isomorphic, because their fundamental groups have one and two elements.
:::

::: solution exr:lcor-spin4-kernel
Two pairs give the same map exactly if they differ by the factor $(1, 1)$ or $(-1, -1)$. So it is enough to find one pair for each map.

The pair $(1, -1)$ gives $x \mapsto -x$, and so does $(-1, 1)$. Since $\overline{(\bar p)} = p$, the pair $(\bar p, \bar p)$ gives $x \mapsto \bar pxp$, and so does $(-\bar p, -\bar p)$. The pair $(p, q)$ fixes $1$ exactly if $p\bar q = 1$, that is $p = q$.
:::

::: solution exr:lcor-abelian-groups
The simply connected group is $\mathbb{R}^n$ with the addition. It is its own center. A discrete subgroup is $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$ with linearly independent vectors (@lem:gexp-discrete). A linear automorphism of $\mathbb{R}^n$ takes $v_1, \dots, v_k$ to the first $k$ vectors of the standard basis. So by @cor:lcor-equivalence the group is isomorphic to $\mathbb{R}^n/(\mathbb{Z}^k \times \{0\}) = (\mathbb{R}/\mathbb{Z})^k \times \mathbb{R}^{n - k}$, with $0 \le k \le n$. An abelian connected group has an abelian algebra, so these are all.

They are not isomorphic for different $k$, because the fundamental group is $\mathbb{Z}^k$. This is @thm:gexp-abelian again.
:::

::: solution exr:lcor-not-product
Take $K = \{(q, q) : q \in SU(2)\}$. It is closed, since it is the set where the two coordinates are equal. It is connected as the image of $SU(2)$. If $K = H_1 \times H_2$, then $H_1$ and $H_2$ are the images of $K$ under the two projections, so both are $SU(2)$. But $(1, -1) \notin K$. The Lie algebra is $\{(X, X) : X \in \mathfrak{su}(2)\}$.
:::

::: solution exr:lcor-so3-su2
Let $F \colon SO(3) \to SU(2)$ be a homomorphism. The kernel of $dF_I$ is an ideal of $\mathfrak{so}(3)$, which is simple. If it is all of $\mathfrak{so}(3)$, then $dF_I = 0$ and $F$ is trivial, since $SO(3)$ is connected.

Suppose that the kernel is $0$. Then $dF_I$ is bijective, because both dimensions are $3$. The group $SU(2)$ is simply connected, so $F$ is an isomorphism by @lem:lcor-covering-hom. This is false, since $\pi_1(SO(3))$ has two elements.
:::

::: solution exr:lcor-heisenberg-groups
The manifold of $\mathrm{Heis}$ is $\mathbb{R}^3$, so $\mathrm{Heis}$ is the simply connected group. By @eq:gliea-heisenberg the elements $(x, y, z)$ and $(x', y', z')$ commute exactly if $xy' = x'y$. So the center is $\{(0, 0, z)\} \cong \mathbb{R}$. Its discrete subgroups are $\{0\}$ and $\Gamma_c = \{(0, 0, cm) : m \in \mathbb{Z}\}$ with $c > 0$ (@lem:gexp-discrete).

For $s \ne 0$ the map $(x, y, z) \mapsto (x, sy, sz)$ is an automorphism of $\mathrm{Heis}$, because $s(z + z' + xy') = sz + sz' + x(sy')$. For $s = 1/c$ it takes $\Gamma_c$ to $\Gamma_1$. So by @cor:lcor-equivalence there are two groups up to isomorphism, $\mathrm{Heis}$ and $\mathrm{Heis}/\Gamma_1$. Their fundamental groups are the trivial group and $\mathbb{Z}$.
:::

::: solution exr:lcor-derivation
Let $\alpha_t(x, y, z) = (e^tx, e^{-t}y, z)$. It is a homomorphism, because $(e^tx)(e^{-t}y') = xy'$, and $\alpha_{-t}$ is its inverse. Its differential at $e$ has the matrix $\operatorname{diag}(e^t, e^{-t}, 1) = e^{tD}$. Since $\mathrm{Heis}$ is connected, there is no other automorphism with this differential.

In $\mathrm{Heis} \rtimes \mathbb{R}$ let $(h, s)$ be in the center. It commutes with $(e, s')$ exactly if $\alpha_{s'}(h) = h$. For all $s'$ this gives $h = (0, 0, z)$. Then $h$ is central in $\mathrm{Heis}$, and $(h, s)$ commutes with $(h', 0)$ exactly if $\alpha_s(h') = h'$. For all $h'$ this gives $s = 0$. So the center is $\{((0, 0, z), 0) : z \in \mathbb{R}\} \cong \mathbb{R}$.
:::

::: solution exr:lcor-light-cone
1\. A matrix $X$ with $X^* = X$, $\det X = 0$ and $\operatorname{tr} X > 0$ has the eigenvalues $0$ and $\lambda = \operatorname{tr} X > 0$. Let $u$ be a unit eigenvector for $\lambda$. Then $X = \lambda uu^* = vv^*$ with $v = \sqrt\lambda \, u$. Conversely $vv^*$ has the rank $1$ and the trace $|v|^2 > 0$. If $vv^* = ww^*$, then the images are equal, so $w = cv$, and $|c|^2vv^* = vv^*$ gives $|c| = 1$. Conversely $w = cv$ with $|c| = 1$ gives $ww^* = vv^*$.

2\. A light line contains exactly one of $X$ and $-X$ with positive trace, since the trace of $X \ne 0$ is its nonzero eigenvalue. So the light lines correspond to the complex lines $\mathbb{C}v$ in $\mathbb{C}^2$, and these to the numbers $\zeta = v_1/v_2$. We have $A(vv^*)A^* = (Av)(Av)^*$. So for $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ the action is
$$ \zeta \mapsto \frac{a\zeta + b}{c\zeta + d} , \qquad \infty \mapsto \frac{a}{c} , $$
where a fraction with the denominator $0$ is $\infty$.

3\. An element $A$ of the kernel fixes each light line, so it maps each complex line in $\mathbb{C}^2$ to itself. Hence $A = cI$, and $c^2 = \det A = 1$. Both $I$ and $-I$ are in the kernel.
:::

::: solution exr:lcor-wedge
1\. Elements of degree $2$ satisfy $\omega \wedge \eta = \eta \wedge \omega$, so $B$ is symmetric. Let $e_{ij} = e_i \wedge e_j$. Then
$$ B(e_{12}, e_{34}) = 1 , \quad B(e_{13}, e_{24}) = -1 , \quad B(e_{14}, e_{23}) = 1 , $$
and all other products of two different basis elements, and all $B(e_{ij}, e_{ij})$, are $0$. So $B$ is nondegenerate. A matrix $A$ acts on $\Lambda^4\mathbb{C}^4$ by $\det A$. So $B(A\omega, A\eta) = \det A \cdot B(\omega, \eta)$, and $SL(4, \mathbb{C})$ keeps $B$.

2\. On the real space $\Lambda^2\mathbb{R}^4$ each of the three pairs spans a plane on which $B$ has one plus sign and one minus sign: take $e_{12} \pm e_{34}$, and so on. So $B$ has the signature $(3, 3)$. The group $SL(4, \mathbb{R})$ is connected, so it maps into $SO(3, 3)_0$. If $A$ acts as the identity, then $(Au) \wedge (Av) = u \wedge v$ for all $u$ and $v$. So $A$ maps each plane to itself, and each line as an intersection of two planes. Hence $A = cI$, and $c^2 = 1$. So the kernel is $\{I, -I\}$, and the differential is one to one (@prop:gliea-constant-rank). Both dimensions are $15$. By @lem:lcor-covering-hom the map is onto.
:::

::: solution exr:lcor-un-characters
The algebra $\mathfrak{u}(1)$ is abelian, so $\varphi$ is $0$ on all brackets. We show that $\varphi$ is $0$ on $\mathfrak{su}(n)$. For $n = 1$ this algebra is $0$. For $n \ge 2$ the algebra $\mathfrak{sl}(n, \mathbb{C})$ is semisimple (@ex:kill-semisimple), so it is spanned by its brackets (@cor:kill-ideals). It is $\mathfrak{su}(n) + i \, \mathfrak{su}(n)$ (@eq:gliea-skew-hermitian), and its brackets lie in the sum of $[\mathfrak{su}(n), \mathfrak{su}(n)]$ and $i[\mathfrak{su}(n), \mathfrak{su}(n)]$. So $\mathfrak{su}(n) = [\mathfrak{su}(n), \mathfrak{su}(n)]$, and $\varphi$ is $0$ there. The trace maps $\mathfrak{u}(n)$ onto $i\mathbb{R}$ with the kernel $\mathfrak{su}(n)$. Hence $\varphi = c \operatorname{tr}$ with $c \in \mathbb{R}$, and each such map is a homomorphism.

The loop $\gamma(t) = \operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$ is $\exp(tX)$ with $X = \operatorname{diag}(2\pi i, 0, \dots, 0)$. If $F$ is a homomorphism with the differential $\varphi$, then $F(\gamma(t)) = e^{t\varphi(X)} = e^{2\pi ict}$. For $t = 1$ we get $e^{2\pi ic} = 1$. So $\varphi$ integrates on the loop exactly if $c \in \mathbb{Z}$, and this is necessary. It is sufficient too: for $c \in \mathbb{Z}$ the homomorphism $F(A) = (\det A)^c$ has the differential $c \operatorname{tr}$. So the homomorphisms $U(n) \to U(1)$ are the powers $\det^c$ with $c \in \mathbb{Z}$.
:::

::: solution exr:lcor-su2-gl2r
Let $F$ be a continuous homomorphism. It is smooth (@thm:gexp-continuous-smooth). Let $\varphi \colon \mathfrak{su}(2) \to \mathfrak{gl}(2, \mathbb{R})$ be its differential. Since $\mathfrak{su}(2)$ is simple, it is spanned by brackets, and $\ker \varphi$ is $0$ or all of $\mathfrak{su}(2)$. The trace of a commutator is $0$, so the image of $\varphi$ lies in $\mathfrak{sl}(2, \mathbb{R})$. If $\ker \varphi = 0$, then $\varphi$ is an isomorphism from $\mathfrak{su}(2)$ to $\mathfrak{sl}(2, \mathbb{R})$, because both dimensions are $3$. This contradicts @prop:gliea-two-real-forms. So $\varphi = 0$, and $F$ is trivial because $SU(2)$ is connected.
:::

::: solution exr:lcor-center-sl2
Identify the algebra of $\widetilde G$ with $\mathfrak{sl}(2, \mathbb{R})$ by $dp$. Then $\operatorname{Ad}(x) = \operatorname{Ad}(p(x))$ for $x \in \widetilde G$, because $p \circ C_x = C_{p(x)} \circ p$. The center of a connected group is the kernel of $\operatorname{Ad}$ (@cor:gliea-center). So $Z(\widetilde G) = p^{-1}(Z(SL(2, \mathbb{R})))$. A matrix that commutes with all of $SL(2, \mathbb{R})$ commutes with $\operatorname{diag}(2, \frac12)$ and with $R(\pi/2)$. So it is $cI$, and $c^2 = 1$. Hence $Z(\widetilde G) = p^{-1}(\{I, -I\})$.

Let $r \colon \mathbb{R} \to \widetilde G$ be the lift of $\theta \mapsto R(\theta)$ with $r(0) = \tilde e$. It is a homomorphism, the integral of the same map of algebras. By Section 4.7 the kernel of $p$ is infinite cyclic with the generator $r(2\pi)$. Since $p(r(\pi)) = -I$, the set $p^{-1}(-I)$ is $r(\pi)\ker p$. So $Z(\widetilde G) = \ker p \cup r(\pi)\ker p$, and $r(\pi)^2 = r(2\pi)$. Hence $r(\pi)$ generates $Z(\widetilde G)$. It has infinite order, because its square has. The subgroup $\ker p$ consists of the even powers, so its index is $2$.
:::

::: solution exr:lcor-automorphisms
*The group $\operatorname{Aut}(\mathfrak{g})$.* It is the set of the $a \in GL(\mathfrak{g})$ with $a[X, Y] = [aX, aY]$ for all $X$ and $Y$, so it is a closed subgroup. By @thm:gsub-closed-subgroup it is a Lie group, and its algebra consists of the $D \in \mathfrak{gl}(\mathfrak{g})$ with $e^{tD} \in \operatorname{Aut}(\mathfrak{g})$ for all $t$. If $D$ is such a map, then the derivative of $e^{tD}[X, Y] = [e^{tD}X, e^{tD}Y]$ at $t = 0$ shows that $D$ is a derivation. Conversely, for a derivation $D$ each $e^{tD}$ is an automorphism, by step 1 of the proof of @lem:lcor-semidirect. So the algebra is $\operatorname{Der}(\mathfrak{g})$.

*The group $\operatorname{Aut}(G)$.* By part 3 of @cor:lcor-equivalence the map $f \mapsto df_e$ is an isomorphism of groups from $\operatorname{Aut}(G)$ to $\operatorname{Aut}(\mathfrak{g})$. We give $\operatorname{Aut}(G)$ the smooth structure for which it is an isomorphism of Lie groups. Then $df_e$ is a smooth function of $f$. Step 3 of the proof of @lem:lcor-semidirect, with $\operatorname{Aut}(G)$ in the place of $H$ and $G$ in the place of $N$, shows that $(f, g) \mapsto f(g)$ is smooth. That step uses only that $a_h$ is a smooth function of $h$ and that $N$ is connected.
:::

::: solution exr:lcor-ideal-closed
The quotient $\mathfrak{g}/\mathfrak{n}$ is a Lie algebra. By @thm:lcor-lie-third there is a simply connected group $Q$ with this algebra. By @thm:lcor-integrate the projection $\mathfrak{g} \to \mathfrak{g}/\mathfrak{n}$ integrates to a homomorphism $F \colon G \to Q$. The kernel of $F$ is a closed normal subgroup with the algebra $\mathfrak{n}$ (@prop:gliea-constant-rank). Let $N$ be the identity component of $\ker F$. It is closed in $\ker F$ and so in $G$. It is a connected Lie subgroup of $G$ with the algebra $\mathfrak{n}$. So it is the subgroup of @thm:lcor-subgroup. Conjugation by $g \in G$ is a homeomorphism of $\ker F$ that fixes $e$, so it maps $N$ to itself, and $N$ is normal.

In the torus $\mathbb{R}^2/\mathbb{Z}^2$ each subspace of the algebra is an ideal. The line $\mathbb{R}(1, \sqrt2)$ gives a dense subgroup, which is not closed.
:::

::: solution exr:lcor-heisenberg-not-matrix
The group $\mathrm{Heis}$ is a group of matrices by @eq:gliea-heisenberg. As in @exr:lcor-heisenberg-groups let $\Gamma = \{(0, 0, cm) : m \in \mathbb{Z}\}$ with $c > 0$. We show that a continuous homomorphism $F \colon \mathrm{Heis}/\Gamma \to GL(n, \mathbb{C})$ is not one to one.

By @thm:gexp-continuous-smooth it is smooth. Let $X$, $Y$, $Z$ be the images under $dF$ of the basis $x, y, z$ of the algebra with $[x, y] = z$. Then $Z = XY - YX$, and $Z$ commutes with $X$ and $Y$.

*The matrix $Z$ is nilpotent.* Let $\lambda$ be an eigenvalue of $Z$, and let $W = \ker(Z - \lambda I)^n$, of dimension $d \ge 1$. Since $X$ and $Y$ commute with $Z$, they map $W$ to itself. So the trace of $Z$ on $W$ is the trace of a commutator, which is $0$. It is also $d\lambda$. Hence $\lambda = 0$.

*The matrix $Z$ is $0$.* The element $\exp(cz) = (0, 0, c)$ lies in $\Gamma$, so $e^{cZ} = I$. With the nilpotent matrix $M = cZ$ this says
$$ 0 = e^M - I = M\big( I + \tfrac12M + \tfrac16M^2 + \dots \big) . $$
The factor in brackets is $I$ plus a nilpotent matrix, so it is invertible. Hence $M = 0$ and $Z = 0$.

So $F$ takes the class of $(0, 0, t) = \exp(tz)$ to $e^{tZ} = I$ for each $t$. For $0 < t < c$ this class is not the neutral element, and $F$ is not one to one.
:::

::: solution exr:lcor-solvable-subgroups
We use induction on $\dim G$. For dimension $0$ there is nothing to prove. Let $\dim G \ge 1$, let $\mathfrak{h}$ be a subalgebra of $\mathfrak{g}$, and let $H$ be its connected Lie subgroup.

*The group $G$.* As in case 2 of the proof of @thm:lcor-lie-third, let $\mathfrak{n}$ be an ideal of codimension $1$ that contains $[\mathfrak{g}, \mathfrak{g}]$. Let $N$ be the simply connected group with the algebra $\mathfrak{n}$. The simply connected group is unique, so we can take $G = N \rtimes \mathbb{R}$. The set $N = \{(n, 0)\}$ is closed in $G$, and its algebra is solvable.

*Case 1: $\mathfrak{h} \subseteq \mathfrak{n}$.* Then $H$ is a connected Lie subgroup of $N$. By induction it is closed in $N$ and simply connected.

*Case 2: $\mathfrak{h}$ is not in $\mathfrak{n}$.* Choose $y \in \mathfrak{h}$ whose component in $\mathbb{R}$ is $1$, and let $\mathfrak{h}' = \mathfrak{h} \cap \mathfrak{n}$. Then $\mathfrak{h} = \mathfrak{h}' \oplus \mathbb{R}y$, and $\mathfrak{h}'$ is an ideal of $\mathfrak{h}$. Let $H'$ be the connected Lie subgroup of $N$ with the algebra $\mathfrak{h}'$. By induction it is closed in $N$ and simply connected. In particular it is an embedded submanifold (@prop:gsub-embedded-closed).

The projection $G \to \mathbb{R}$ is a homomorphism, so $\exp ty = (c(t), t)$ with a smooth curve $c$ in $N$. The map
$$ \Psi \colon N \times \mathbb{R} \to G , \qquad \Psi(n, t) = n \exp ty = (n \, c(t), \, t) $$
is a diffeomorphism, with the inverse $(n, t) \mapsto (n \, c(t)^{-1}, t)$. So $H'' = \Psi(H' \times \mathbb{R})$ is closed in $G$ and diffeomorphic to $H' \times \mathbb{R}$. It is connected and simply connected.

The set $H''$ is a subgroup: $\operatorname{Ad}(\exp ty) = e^{t \operatorname{ad} y}$ maps the ideal $\mathfrak{h}'$ of $\mathfrak{h}$ to itself, so $\exp ty$ normalizes $H'$. The Lie algebra of the closed subgroup $H''$ contains $\mathfrak{h}'$ and $y$, and its dimension is $\dim \mathfrak{h}' + 1 = \dim \mathfrak{h}$. So it is $\mathfrak{h}$, and $H'' = H$ by @thm:lcor-subgroup.
:::

::: solution exr:lcor-ten-paths
The program gives
$$ 0, \; -2, \; -6, \; -12, \; -20, \; -30, \; -42, \; -56, \; -72, \; -90 , $$
with $4000$ equal steps for each path. These numbers are $j - j^2$. Indeed the first factor runs $j$ times around in the positive sense. The second factor can be deformed to $R(-2\pi j^2t)$, and it has the winding number $-j^2$. By @eq:lcor-winding-sum the winding number of the product is $j - j^2$.

With $100$ equal steps the algorithm gives $10$ for $\gamma_{10}$. In one step the second factor makes exactly one full turn, so at all sample points it is $I$. The algorithm sees only the path $R(20\pi t)$. The angle changes by more than $\pi$ in a step, so the input is not allowed. The test `TestTenPaths` has both results.
:::

::: solution exr:lcor-lean-kernel
Let $q = a + bi + cj + dk$ with $a^2 + b^2 + c^2 + d^2 = 1$. The coefficient of $i$ in $qi\bar q$ is $a^2 + b^2 - c^2 - d^2$, and it is $1$ by hypothesis. So $c = d = 0$. The coefficient of $j$ in $qj\bar q$ is $a^2 - b^2 + c^2 - d^2 = 1$, so $b = 0$. Then $a^2 = 1$.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Data.Real.Basic

open Quaternion

theorem kernel_conj (q : ℍ[ℝ]) (hq : normSq q = 1)
    (h : ∀ x : ℍ[ℝ], q * x * star q = x) : q = 1 ∨ q = -1 := by
  have h1 := congrArg QuaternionAlgebra.imI (h ⟨0, 1, 0, 0⟩)
  have h2 := congrArg QuaternionAlgebra.imJ (h ⟨0, 0, 1, 0⟩)
  rw [normSq_def'] at hq
  simp at h1 h2
  have hb : q.imI ^ 2 = 0 := by nlinarith [sq_nonneg q.imI, sq_nonneg q.imK]
  have hc : q.imJ ^ 2 = 0 := by nlinarith [sq_nonneg q.imJ, sq_nonneg q.imK]
  have hd : q.imK ^ 2 = 0 := by nlinarith [sq_nonneg q.imJ, sq_nonneg q.imK]
  have ha : (q.re - 1) * (q.re + 1) = 0 := by nlinarith
  have hb' := pow_eq_zero_iff two_ne_zero |>.1 hb
  have hc' := pow_eq_zero_iff two_ne_zero |>.1 hc
  have hd' := pow_eq_zero_iff two_ne_zero |>.1 hd
  rcases mul_eq_zero.1 ha with h3 | h3
  · left
    have h4 : q.re = 1 := by linarith
    ext <;> simp [h4, hb', hc', hd']
  · right
    have h4 : q.re = -1 := by linarith
    ext <;> simp [h4, hb', hc', hd']
```
:::
