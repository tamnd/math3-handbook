---
title: Solutions
---

## Check yourself

::: answer chk:mtor-opening
1. Yes. The turn by $180^\circ$ about an axis perpendicular to $u$ takes $u$ to $-u$. The turn by $\theta$ about $-u$ is the turn by $-\theta$ about $u$.
2. Both angles are $180^\circ$.
3. The two angles can be exchanged, and both signs can be changed at the same time. With their product and the identity these are $4$ changes. @pit:mtor-even shows that one sign cannot change if the other angle is not $0$ or $\pi$.
:::

::: answer chk:mtor-tori
1. For $(e^i, e^{2i})$ we have $x_1 = \frac{1}{2\pi}$ and $x_2 = \frac{2}{2\pi}$. So $2x_1 - x_2 = 0$, and this is not a generator. For $e^i$ the number $x_1 = \frac{1}{2\pi}$ is irrational, so this is a generator.
2. $i\mathfrak{t}$ consists of the $\operatorname{diag}(a, -a)$ with real $a$. $X_*(T)$ consists of those with $a \in \mathbb{Z}$. $X^*(T)$ consists of the $m\theta_1$ with $m \in \mathbb{Z}$, where $\theta_1$ is the function $a$.
3. In a finite group the only torus is $\{e\}$. In a torus $T$ the only maximal torus is $T$.
:::

::: answer chk:mtor-weyl-group
1. Then $T = G = N(T)$, so $W$ is trivial.
2. The maximal torus is $T = SO(2)$. It is normal, so $N(T) = O(2)$ and $W$ has two elements. A reflection acts on $T$ by $t \mapsto t^{-1}$.
3. For example $\begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, with the determinant $1$.
:::

::: answer chk:mtor-conjugacy
1. $2 + 2 = 4$.
2. Let $s$ be this turn. If $q(gT, t) = s$, then $t = g^{-1}sg \in T$ has the order $2$. So $t = s$, and $g$ commutes with $s$. By @ex:mtor-weyl-su2 and @ex:mtor-centralizer-so3 $g \in N(T)$. So there are two preimages, $(T, s)$ and $(nT, s)$. The map $\operatorname{Ad}(s^{-1})$ is $-1$ on $\mathfrak{m}$, which has the dimension $2$. So the determinant is $(-2)^2 = 4$.
3. The scalar matrices are central. Conversely, a central matrix lies in the diagonal torus, so it is $\operatorname{diag}(a, b)$. It also lies in the torus of the unitary matrices with the eigenvectors $(1, 1)$ and $(1, -1)$. Then $(a, b)$ is a multiple of $(1, 1)$, so $a = b$.
:::

::: answer chk:mtor-centralizers
1. A matrix that commutes with $S$ keeps the plane of the first two coordinates and the third axis. So $Z_G(S) = U(2) \times U(1)$, as block matrices.
2. Three numbers of absolute value $1$ with the sum $0$ are $z, z\omega, z\omega^2$. Their product is $z^3 = 1$, so they are $1, \omega, \omega^2$. The angles are $\frac{2\pi}3, 0, -\frac{2\pi}3$. This is the point in the middle of the triangle.
3. Yes, the permutation matrix that exchanges the two basis vectors conjugates one into the other. In a torus conjugation does nothing, so two elements are conjugate only if they are equal.
:::

::: answer chk:mtor-roots
1. $\Phi$ spans $i\mathfrak{t}^*$ exactly if no $H \ne 0$ in $i\mathfrak{t}$ satisfies $\alpha(H) = 0$ for all $\alpha$. By @eq:mtor-root-spaces these $H$ form $i\mathfrak{z}$. By @cor:gliea-center $\mathfrak{z}$ is the Lie algebra of $Z(G)$. It is $0$ exactly if the compact group $Z(G)$ is discrete, which means finite.
2. For $SU(2)$ the function $\theta_1$ is a basis of $X^*(T)$, and $\alpha = 2\theta_1$. For $SO(3)$ the basis $H_1$ of $X_*(T)$ has $\alpha(H_1) = 1$ by @ex:mtor-coroots. So $\alpha$ is a basis of $X^*(T)$.
3. $n_\alpha^2 = \varphi_\alpha(J^2) = \varphi_\alpha(-I)$. This is $-I$ for $U(2)$ and $I$ for $SO(3)$.
:::

::: answer chk:mtor-weyl-roots
1. The mirrors are $\theta_1 = \theta_2$ and $\theta_1 = -\theta_2$. They cut the plane into $4$ chambers. $W$ consists of $e$, the exchange of the angles, the exchange with a change of both signs, and the change of both signs.
2. Three points. The stabilizer consists of $e$ and the exchange of the first two entries.
3. The roots are $\pm2\theta_1$ and $\pm2\theta_2$, with the two circles of $SU(2) \times SU(2)$. So $W$ consists of the $4$ changes of signs of $\theta_1$ and $\theta_2$. The space $i\mathfrak{t}$ is $\mathbb{R}^3$, and a chamber is the product of an open quadrant and a line.
:::

::: answer chk:mtor-classical
1. The roots take $e^{i\theta_1}$, $e^{i\theta_2}$, $e^{i(\theta_1 \pm \theta_2)}$ and their inverses as values. For $R(\pi, 0)$ the second one is $1$, so this element is singular. For $R(\pi, \frac\pi2)$ the values are $-1$, $i$, $-i$, $i$, so it is regular.
2. Here $e^\alpha$ is injective on $T$ by check 2 of Section 8.6. So $U_\alpha = S_\alpha = \{I\}$ and $K_\alpha = G$. The singular set is $\{I\}$.
3. Both have the dimension $10$ and $|W| = 8$. The center is $\{I\}$ for $SO(5)$ and $\{\pm I\}$ for $Sp(2)$.
:::

::: answer chk:mtor-computing
1. $Q(v_1, v_2, v_3) = (v_3, v_1, v_2)$, so $Qx = x$, and $x$ is a line. An eigenvector perpendicular to it is $x' = \frac{1}{\sqrt2}(1, -1, 0)$. Then $Qx' = \frac{1}{\sqrt2}(0, 1, -1)$ and $c = -\frac12$. So $Qx' + \frac12x' = \frac{1}{2\sqrt2}(1, 1, -2)$. Its length is $\frac{\sqrt3}2$, and $y = \frac{1}{\sqrt6}(1, 1, -2)$. The angle is $120^\circ$. The columns $x', y, x$ of $P$ have the determinant $1$.
2. The angles in $[0, 2\pi)$ are $\pi, \pi, 0$ with the sum $2\pi$. So $k = 1$, and the point is $(\pi, 0, -\pi)$. It is the middle point of an edge, where $\theta_3 = \theta_1 - 2\pi$.
3. The null space of $\operatorname{ad} X$ consists of the matrices in $\mathfrak{su}(3)$ with a block of size $2$ and a block of size $1$. It has the dimension $4$ and is not abelian. The check in step 6 finds this. The root $\theta_1 - \theta_2$ is $0$ at $X$.
:::

## Exercises

::: solution exr:mtor-so4
$T$ consists of the $R(\theta_1, \theta_2)$. By @prop:mtor-classical $W$ has $4$ elements. Matrices for them are $I$; the permutation matrix that exchanges $\mathbf{e}_1$ with $\mathbf{e}_3$ and $\mathbf{e}_2$ with $\mathbf{e}_4$; the matrix $\operatorname{diag}(1, -1, 1, -1)$, which changes both signs; and the product of the last two. All have the determinant $1$.
:::

::: solution exr:mtor-seven-cycle
Number the coordinates along the cycle. As in @ex:mtor-shift, the vectors with the coordinates $\cos(2\pi jk/7)$ and $\sin(2\pi jk/7)$ span a plane that is turned by $\frac{2\pi k}7$, for $k = 1, 2, 3$. The vector $(1, \dots, 1)$ is fixed. So the angles are $\frac{360^\circ}7k$ for $k = 1, 2, 3$, which is about $51.4^\circ$, $102.9^\circ$ and $154.3^\circ$.
:::

::: solution exr:mtor-diag-i
$A = d(\frac\pi2)$ and $A^{-1} = d(-\frac\pi2)$. By @eq:mtor-j $g = J$ works. The other solutions are the elements of $JT$, because $T$ is the centralizer of $A$ in $SU(2)$.
:::

::: solution exr:mtor-product-rank
The ranks are $3$, $2$ and $3$, so the rank is $8$. The normalizer of $T_1 \times T_2 \times T_3$ is the product of the normalizers. So $|W| = 3! \cdot 2^2 2! \cdot 2^3 3! = 6 \cdot 8 \cdot 48 = 2304$.
:::

::: solution exr:mtor-independent
Let $\lambda \in X^*(T)$ and $c = e^\lambda(t)$, so $e^\lambda(t^n) = c^n$. For $\lambda = 0$ all means are $1$, and $\int_T 1 = 1$. For $\lambda \ne 0$ we have $c \ne 1$, because the numbers are independent. Then
$$ \Big| \frac1N\sum_{n=1}^N c^n \Big| = \frac1N\Big| \frac{c(c^N - 1)}{c - 1} \Big| \le \frac{2}{N|c - 1|} \to 0 . $$
The integral of $e^\lambda$ is $0$ too: choose $s \in T$ with $e^\lambda(s) \ne 1$. As the measure is invariant, $\int e^\lambda = e^\lambda(s)\int e^\lambda$. So the claim holds for finite sums of the $e^\lambda$, and for their real and imaginary parts.

The real functions among the finite sums of the $e^\lambda$ form an algebra, because $e^\lambda e^\mu = e^{\lambda + \mu}$. It contains the constants and separates points: two different points of $U(1)^r$ differ in one coordinate, and its real or imaginary part is different. By @thm:sw-stone-weierstrass the algebra is dense in the real continuous functions. Let $|f - g| \le \varepsilon$ with $g$ in the algebra. Then the means of $f$ and $g$ differ by at most $\varepsilon$, and so do the integrals. So the means of $f$ are within $3\varepsilon$ of $\int_T f$ for large $N$. For complex $f$ take the two parts.

If the powers of $t$ did not meet a nonempty open set $U$, take a continuous $f \ge 0$ that is $0$ outside $U$ and not $0$. All means are $0$, but $\int_T f > 0$. So the powers are dense.
:::

::: solution exr:mtor-powers
By @cor:mtor-exp-onto $x = \exp X$ with $X \in \mathfrak{g}$. Put $y = \exp(\frac1kX)$. Then $y^k = \exp X = x$.

Let $y \in SL(2, \mathbb{R})$ with $y^2 = \operatorname{diag}(-2, -\frac12)$. Then $y$ commutes with $y^2$, which has two different eigenvalues. So $y$ is diagonal with real entries, and the entries of $y^2$ are not negative. This is a contradiction.
:::

::: solution exr:mtor-abelian-so3
The answer is: the groups $T_u$ of all turns about one axis $u$, and the groups that consist of $I$ and of the turns by $180^\circ$ about three perpendicular axes.

Let $A$ be a maximal abelian subgroup. *Case 1: some $a \in A$ has an angle that is not $0$ or $180^\circ$.* Let $u$ be its axis and $\theta$ its angle, and let $g \in A$. As $g$ commutes with $a$, it keeps the line of the fixed vectors of $a$, so $gu = \pm u$. If $gu = -u$, then $a = gag^{-1}$ is the turn by $\theta$ about $-u$. This is $a^{-1}$, and $a \ne a^{-1}$. So $gu = u$ and $g \in T_u$. Hence $A \subseteq T_u$, and $A = T_u$ because $A$ is maximal.

*Case 2: all elements of $A$ except $I$ are turns by $180^\circ$.* The group $\{I\}$ is not maximal. Let $a \in A$ be the turn by $180^\circ$ about $u$. The group $\{I, a\}$ lies in $T_u$, so it is not maximal. So $A$ contains a turn $b \ne a$ by $180^\circ$ about an axis $v$. As $b$ keeps the line $\mathbb{R}u$ and $v \ne \pm u$, we have $bu = -u$, so $v$ is perpendicular to $u$. In the basis $u, v, u \times v$ we have $a = \operatorname{diag}(1, -1, -1)$ and $b = \operatorname{diag}(-1, 1, -1)$. A rotation that commutes with $a$ and $b$ keeps all common eigenspaces, the three axes. So it is diagonal with entries $\pm1$, and $A$ is contained in the group of the four such matrices with the determinant $1$. This group is abelian, so $A$ is equal to it.

Both kinds of groups are maximal: for $T_u$ by the argument of case 1, and for the four-group by the last argument of case 2.
:::

::: solution exr:mtor-weyl-even
Let $G = SO(2n + 1)$, let $H = SO(2n)$, and let $T$ be the common maximal torus. An element of the normalizer of $T$ in $G$ keeps the line of the vectors that $T$ fixes, the last axis. So it is a block matrix with $h \in O(2n)$ and an entry $\varepsilon = \det h = \pm1$. It lies in $H$ exactly if $\varepsilon = 1$. For the elements of $T$ this holds, so $\varepsilon$ is a homomorphism from the Weyl group of $G$ to $\{\pm1\}$. The Weyl group of $H$ is its kernel.

An exchange of two coordinate planes is a product of two exchanges of basis vectors, so $\varepsilon = 1$. The change of the sign of one angle is done by a reflection of its plane, so $\varepsilon = -1$. So the kernel consists of the permutations with an even number of changes of signs. Its order is $2^{n-1}n!$.
:::

::: solution exr:mtor-trivial-weyl
Let $G_0$ be the identity component of $G$. It is a compact connected Lie group, and $T \subseteq G_0$ is a maximal torus of it. Its Weyl group is contained in $N(T)/T$, so it is trivial. By part 3 of @thm:mtor-weyl-roots $G_0 = T$. The identity component is a normal subgroup of $G$. So $G = N(G_0) = N(T) = T$.
:::

::: solution exr:mtor-fixed-points
The point $gT$ is fixed exactly if $sgT = gT$ for all $s \in T$. This means $g^{-1}sg \in T$ for all $s$, so $g^{-1}Tg \subseteq T$. Both are tori of the same dimension, so they are equal, and $g \in N(T)$. So the fixed points are the $|W|$ points $nT$. For $SU(2)$ and $S^2$ as in @ex:mtor-degree-two, $T$ turns the sphere about the axis $\mathbf{i}$. The fixed points are $\mathbf{i}$ and $-\mathbf{i}$.
:::

::: solution exr:mtor-order-two
By @cor:mtor-classes we look for the elements of order $2$ in $T$, up to $W$. In $SU(4)$ they are the diagonal matrices with entries $\pm1$ that are not $I$. The determinant is $1$, so the number of the entries $-1$ is $2$ or $4$. $W$ permutes the entries. So there are two classes, the one of $\operatorname{diag}(-1, -1, 1, 1)$ and the one of $-I$.

In $SO(5)$ they are the $R(\theta_1, \theta_2)$ with $\theta_j \in \{0, \pi\}$, not both $0$. The exchange of the angles is in $W$. So there are two classes, the ones of $R(\pi, 0)$ and $R(\pi, \pi)$. They have two and four eigenvalues $-1$.
:::

::: solution exr:mtor-full-rank
Let $T'$ be a maximal torus of $H$. It is a torus in $G$ of the dimension $\operatorname{rank} G$. It lies in a maximal torus of $G$, which has the same dimension, so it is a maximal torus of $G$. By @cor:mtor-center $Z(G) \subseteq T' \subseteq H$. For $G = SU(2)$ and $H = \{I\}$ the center $\{\pm I\}$ is not in $H$.
:::

::: solution exr:mtor-hunt
*Part 1.* Let $T = \exp\mathfrak{t}$ (@prop:mtor-maximal), and let $H_0 \in \mathfrak{t}$ be such that $\exp H_0$ is a topological generator of $T$. If $[H_0, Y] = 0$, then $\operatorname{Ad}(\exp H_0)Y = Y$. So $\operatorname{Ad}(s)Y = Y$ for all $s \in T$, and $Y$ commutes with $\mathfrak{t}$. As $\mathfrak{t}$ is maximal, $Y \in \mathfrak{t}$.

*Part 2.* Use a scalar product that $\operatorname{Ad}(G)$ keeps. The orbit is compact, so a nearest point $X'$ exists. All points of the orbit have the same length, so $\langle X', H_0 \rangle$ is the largest value of $\langle \cdot, H_0 \rangle$ on the orbit. For $Y \in \mathfrak{g}$ the function $s \mapsto \langle \operatorname{Ad}(\exp sY)X', H_0 \rangle$ has a maximum at $s = 0$. So its derivative there is $0$:
$$ 0 = \langle [Y, X'], H_0 \rangle = -\langle [X', Y], H_0 \rangle = \langle Y, [X', H_0] \rangle . $$
This holds for all $Y$, so $[X', H_0] = 0$. By part 1 $X' \in \mathfrak{t}$.

*Part 3.* Let $H'_0 \in \mathfrak{t}'$ be as in part 1 for $\mathfrak{t}'$. By part 2 some $g \in G$ has $\operatorname{Ad}(g)H'_0 \in \mathfrak{t}$. So each element of $\mathfrak{t}$ commutes with $\operatorname{Ad}(g)H'_0$. The elements that commute with it form $\operatorname{Ad}(g)\mathfrak{t}'$. Hence $\mathfrak{t} \subseteq \operatorname{Ad}(g)\mathfrak{t}'$. The space on the right is abelian and $\mathfrak{t}$ is maximal, so they are equal. With $\exp$ we get the same for the maximal tori.

This proof uses no degree. It does not show that each element of $G$ lies in a torus. For this one needs in addition that $\exp$ is onto.
:::

::: solution exr:mtor-generator-fixed
*Part 1.* The point $gT$ is fixed exactly if $g^{-1}tg \in T$. Then all powers of $t$, and so the group $T$, lie in $gTg^{-1}$. So $g \in N(T)$, and the fixed points are the $|W|$ points $nT$. The curve $n\exp(sX)T$ with $X \in \mathfrak{m}$ goes to
$$ tn\exp(sX)T = nt'\exp(sX)T = n\exp\big( s\operatorname{Ad}(t')X \big)T , \qquad t' = n^{-1}tn . $$
So $df_t = \operatorname{Ad}(t')|_{\mathfrak{m}}$ in this identification. As $t'$ is a topological generator of $T$, the eigenvalues are nonreal and come in pairs $\mu, \bar\mu$, as in the proof of @thm:mtor-conjugacy. So $\det(1 - df_t) = \prod|1 - \mu|^2 > 0$.

*Part 2.* If $x = hyh^{-1}$, then $gT \mapsto hgT$ maps the fixed points of $f_y$ to those of $f_x$. So we can assume $x \in T$. The point $gT$ is fixed exactly if $x \in gTg^{-1}$. If $x$ is regular, this means $gTg^{-1} = T$, and there are $|W|$ fixed points. If $x$ is singular, the identity component $K$ of $Z_G(x)$ is larger than $T$ (@lem:mtor-regular). For $k \in K$ we have $xkT = kxT = kT$. So all points of $K/T$ are fixed. This is a manifold of positive dimension, so there are infinitely many.
:::

::: solution exr:mtor-commutator
*No fixed vector.* The center is finite, so $\mathfrak{z} = 0$ and the roots span $i\mathfrak{t}^*$. Hence $\alpha_1, \dots, \alpha_\ell$ is a basis of $i\mathfrak{t}^*$, and the coroots $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ are a basis of $i\mathfrak{t}$, because $\alpha_j^\vee$ is a multiple of $H_{\alpha_j}$. Let $wH = H$. As $s_{\alpha_1}$ is its own inverse, $s_{\alpha_2} \cdots s_{\alpha_\ell}H = s_{\alpha_1}H$. Subtract $H$ from both sides. By @eq:mtor-coroot the left side becomes a combination of $\alpha_2^\vee, \dots, \alpha_\ell^\vee$, and the right side becomes $-\alpha_1(H)\alpha_1^\vee$. The coroots are independent, so $\alpha_1(H) = 0$ and $s_{\alpha_2} \cdots s_{\alpha_\ell}H = H$. We repeat this and get $\alpha_j(H) = 0$ for all $j$. So $H = 0$.

*Commutators.* So the linear map $w - 1$ is invertible on $i\mathfrak{t}$, and also on $\mathfrak{t}$. Let $t = \exp Z$ with $Z \in \mathfrak{t}$. There is a $Y \in \mathfrak{t}$ with $wY - Y = Z$. Let $w = nT$. Then
$$ t = \exp(wY)\exp(-Y) = n\exp(Y)n^{-1}\exp(Y)^{-1} . $$
So each element of $T$ is a commutator. A conjugate of a commutator is a commutator, and by @thm:mtor-conjugacy the conjugates of $T$ fill $G$.
:::

::: solution exr:mtor-maximal-rank
Let $H$ be such a subgroup. A maximal torus of $H$ is a maximal torus of $G$, as in @exr:mtor-full-rank. After a conjugation it is the torus $T$ of @ex:mtor-classical-tori. The complexified Lie algebra of $H$ contains $\mathfrak{t}_{\mathbb{C}}$, and $\operatorname{Ad}(T)$ keeps it. So it is the sum of $\mathfrak{t}_{\mathbb{C}}$ and of the $\mathfrak{g}_\alpha$ for $\alpha$ in a set $\Psi \subseteq \Phi$. It is invariant under $\sigma$, so $\Psi = -\Psi$. If $\alpha, \beta \in \Psi$ and $\alpha + \beta \in \Phi$, then $\alpha + \beta \in \Psi$, because $[\mathfrak{g}_\alpha, \mathfrak{g}_\beta] = \mathfrak{g}_{\alpha + \beta}$ (@prop:rtsp-string, @prop:mtor-roots-a9). The connected group $H$ is determined by its Lie algebra, and so by $\Psi$.

*$SU(n)$.* Write $j \sim k$ if $j = k$ or $\theta_j - \theta_k \in \Psi$. By the two properties of $\Psi$ this is an equivalence relation. After a permutation of the coordinates the classes are intervals of the lengths $n_1, \dots, n_m$. So the Lie algebra of $H$ consists of the matrices in $\mathfrak{su}(n)$ with blocks of these sizes. The group $S(U(n_1) \times \dots \times U(n_m))$ of the block matrices with the determinant $1$ has this Lie algebra. It is connected, because each of its elements is conjugate in it to an element of $T$. So $H$ is this group. For $m = 1$ it is $SU(n)$, and for $m = n$ it is $T$.

*$Sp(2)$.* The roots are the short ones $\pm\theta_1 \pm \theta_2$ and the long ones $\pm2\theta_1$, $\pm2\theta_2$. First let $\Psi$ have no short root. Then $\Psi$ is empty, or it has one pair of long roots, or both pairs. We can exchange the angles, so in the second case it is $\pm2\theta_1$. Now let $\Psi$ have a short root. After a change of the sign of $\theta_2$, if necessary, it is $\pm(\theta_1 - \theta_2)$. If $\Psi$ contains also $\theta_1 + \theta_2$, then the sums and differences $2\theta_1$ and $2\theta_2$ are in $\Psi$, so $\Psi = \Phi$. If it contains $2\theta_2$ or $2\theta_1$, then it contains $(\theta_1 - \theta_2) + 2\theta_2 = 2\theta_1 - (\theta_1 - \theta_2) = \theta_1 + \theta_2$, and again $\Psi = \Phi$. So up to conjugation there are at most five groups, and all of them exist:

| $\Psi$ | $H$ | $\dim H$ |
| --- | --- | --- |
| empty | $T = U(1) \times U(1)$ | $2$ |
| $\pm2\theta_1$ | $Sp(1) \times U(1)$ | $4$ |
| $\pm2\theta_1, \pm2\theta_2$ | $Sp(1) \times Sp(1)$ | $6$ |
| $\pm(\theta_1 - \theta_2)$ | $U(2)$, the matrices with complex entries | $4$ |
| $\Phi$ | $Sp(2)$ | $10$ |

The two groups of dimension $4$ are not isomorphic. The center of $Sp(1) \times U(1)$ is $\{\pm1\} \times U(1)$, which is not connected, and the center of $U(2)$ is a circle.
:::

::: solution exr:mtor-random-angles
The test `TestRandomAngles` of `examples/G12/tori` does this with `haar.RandomOrthogonal` and `TorusForm`. For one fixed seed the mean angles are $151.76^\circ$ and $68.89^\circ$. As a check of the program we use the trace $1 + 2\cos\theta_1 + 2\cos\theta_2$. Its mean is $-0.0013$, and the mean of its square is $0.9982$. By the theory of Chapter 7 the exact values are $0$ and $1$, because $\mathbb{C}^5$ is an irreducible representation.

There are few points near the edges $\theta_2 = 0$ and $\theta_1 = \theta_2$. Only $33$ of the $10{,}000$ points have $\theta_2 < 10^\circ$ or $\theta_1 - \theta_2 < 10^\circ$. This strip has the part $1 - (\frac89)^2 \approx 21.0\,\%$ of the area of the triangle. On these two edges $e^{\theta_2}$ or $e^{\theta_1 - \theta_2}$ is $1$, so their points are the singular classes. By @prop:mtor-singular-codimension the singular set has codimension $3$ in $G$. So we expect that the elements at a distance below $\varepsilon$ from it have a measure of the order $\varepsilon^3$, and not $\varepsilon$.

The third edge $\theta_1 = \pi$ is not of this kind. There $e^{\theta_1} = -1$, and the inner points of the edge are regular. Points come close to it. Chapter 9 finds the exact density. It is a constant times $(\cos\theta_1 - \cos\theta_2)^2(1 - \cos\theta_1)(1 - \cos\theta_2)$.
:::

::: solution exr:mtor-lean
Let $t = gsg^{-1}$, and let $C$ be the centralizer of $s$ in $G$. As $P$ is abelian and contains $s$ and $t$, both $P$ and $g^{-1}Pg$ lie in $C$. They are Sylow subgroups of $G$, so they are Sylow subgroups of $C$. By Sylow's theorem in $C$ there is an $h \in C$ with $h(g^{-1}Pg)h^{-1} = P$. Put $n = gh^{-1}$. Then $nPn^{-1} = P$ and $nsn^{-1} = gsg^{-1} = t$. In @prop:mtor-conjugate-in-t the maximal tori take the place of the Sylow subgroups, and @thm:mtor-conjugacy the place of Sylow's theorem.

Mathlib has this result as a lemma, for $g^{-1}sg$ in the place of $gsg^{-1}$.

```lean
import Mathlib.GroupTheory.Transfer

example {G : Type*} [Group G] [Finite G] {p : ℕ} [Fact p.Prime] (P : Sylow p G)
    (hP : ∀ a ∈ P, ∀ b ∈ P, a * b = b * a) (s t g : G) (hs : s ∈ P) (ht : t ∈ P)
    (h : t = g * s * g⁻¹) :
    ∃ n ∈ Subgroup.normalizer (P : Set G), t = n * s * n⁻¹ := by
  have hC : IsMulCommutative (P : Subgroup G) :=
    ⟨⟨fun a b => Subtype.ext (hP a a.2 b b.2)⟩⟩
  obtain ⟨n, hn, e⟩ := P.conj_eq_normalizer_conj_of_mem s g⁻¹ hs (by simpa [← h] using ht)
  exact ⟨n⁻¹, inv_mem hn, by simpa [h] using e⟩
```
:::
