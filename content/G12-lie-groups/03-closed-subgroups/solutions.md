---
title: Answers and solutions
---

## Check yourself

::: answer chk:gsub-opening
1. The point $(t, 3t/5)$ is in $\mathbb{Z}^2$ first for $t = 5$. So the line goes $5$ times around in the first direction and $3$ times in the second.
2. $n = 12$, with the height $-0.0294$.
3. It is not closed. Its closure is the circle of all $(t, 0)$.
:::

::: answer chk:gsub-closed
1. In the last step. The elements $\exp(m_kX_k)$ are in $H$, and their limit $\exp(tX)$ is in $H$ because $H$ is closed.
2. $\operatorname{Ad}(s)X = sXs^{-1} = X$ says that $X$ commutes with $\operatorname{diag}(1, 1, 2)$. So $X$ has a $2 \times 2$ block and a $1 \times 1$ block, and the dimension is $5$.
3. By @eq:gsub-slice $H \cap W = \{e\}$, so by translation each point of $H$ has a neighborhood with no other point of $H$. For a compact set $C$ the set $C \cap H$ is compact, since $H$ is closed. Each of its points is open in it, so it is finite.
:::

::: answer chk:gsub-lie-subgroups
1. For example $\{ (t, \sqrt 2 \, t) : |t| < 1/2 \}$. It contains $(0, 0)$, and each open set of $T^2$ about $(0, 0)$ contains returns of the line with $|t| \ge 1$.
2. Yes. It is countable, so as a discrete space it is a manifold of dimension $0$ with a countable base. The inclusion is an immersion, and the Lie algebra is $0$.
3. $F(K)$ is a Lie subgroup, and $K$ has a countable base because finitely many charts cover it. $F(K)$ is compact, so it is closed. By @prop:gsub-embedded-closed it is embedded.
:::

::: answer chk:gsub-quotients
1. A coset consists of all matrices with one determinant. The dimension is $1$, and the group is $\mathbb{R}^\times$, by $\det$ and part 2 of @cor:gsub-quotient-group.
2. $\mathfrak{h} = \mathfrak{g}$, so $G/H$ has the dimension $0$. It is a discrete set of points.
3. The homomorphism $z \mapsto |z|$ from $\mathbb{C}^*$ onto $\mathbb{R}_{>0}$.
:::

::: answer chk:gsub-orbits
1. The stabilizer of $e_1$ consists of the matrices with the first column $e_1$. Its dimension is $2$, and the orbit $\mathbb{R}^2 \setminus \{0\}$ has the dimension $4 - 2 = 2$. The stabilizer of the line consists of the upper triangular matrices. Its dimension is $3$, and the orbit, the projective line, has the dimension $1$.
2. It is $O(n)$, with two components.
3. $16 - 4 - 1 - 1 = 10$.
:::

::: answer chk:gsub-bundles
1. The part $\pi_1(SU(2)) \to \pi_1(SO(3)) \to \pi_0(H) \to \pi_0(SU(2))$ is $1 \to \pi_1(SO(3)) \to \{\pm I\} \to 1$. So $\pi_1(SO(3))$ has two elements.
2. The part $\pi_1(G/H) \to \pi_0(H) \to \pi_0(G)$ has trivial groups at both ends. So $\pi_0(H)$ is trivial.
3. The map $(m, h) \mapsto s(m)h$ is smooth. Its inverse $g \mapsto \big( \pi(g), s(\pi(g))^{-1}g \big)$ is smooth too.
:::

::: answer chk:gsub-pi1
1. The sphere is $S^2$, and @lem:gsub-sphere-maps needs $m \ge 3$. So $\pi_1(SO(2)) \to \pi_1(SO(3))$ is onto but not injective.
2. $\mathbb{Z} \times \mathbb{Z}/2$, by @prop:fgrp-product.
3. $V_2(\mathbb{C}^3) = SU(3)/SU(1) = SU(3)$.
:::

::: answer chk:gsub-polar
1. $A^*A = 4I$, so $P = 2I$ and $k = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. In the form $ke^X$ we have $X = (\ln 2)I$.
2. The conditions are the real and the imaginary part of $\det A - 1$, and $\det A^* = \overline{\det A}$. So @thm:gsub-polar applies with $K = SU(n)$, which is simply connected by @thm:gsub-pi1-classical.
3. $K = U(1) \times U(1)$, the diagonal unitary matrices. So $\pi_1(U(1, 1)) \cong \mathbb{Z}^2$.
:::

::: answer chk:gsub-computing
1. $X_iv = e_i \times v$. These vectors span the plane $v^\perp$, so the dimension is $2$.
2. $(A^*)^{-1} = A$, so $X_1 = A$, and the program stops after one step.
3. $X_1 = \frac12(a + 1/a)I$, with the error $\frac12(a + 1/a) - 1 = (a - 1)^2/(2a)$. Here $\tau = |a - 1|/(a + 1)$, and $2\tau^2/(1 - \tau^2) = 2(a - 1)^2/(4a)$, which is the same.
:::

## Exercises

::: solution exr:gsub-slopes
The point $(t, t/2)$ is in $\mathbb{Z}^2$ exactly if $t$ is a multiple of $2$. So the line of slope $1/2$ is a circle of length $\sqrt{4 + 1} = \sqrt 5$, and it is its own closure. The number $\pi$ is not rational, so the heights $n\pi$ modulo $1$ are all different. The argument of @ex:gsub-closures used only this, so the closure of the line of slope $\pi$ is $T^2$.
:::

::: solution exr:gsub-stiefel-dimensions
$\dim O(4) - \dim O(2) = 6 - 1 = 5$ and $\dim U(3) - \dim U(1) = 9 - 1 = 8$. By counting: a real $4 \times 2$ matrix has $8$ entries, and $A^{\mathsf{T}}A = I$ gives $3$ equations for the symmetric matrix $A^{\mathsf{T}}A$. A complex $3 \times 2$ matrix has $12$ real entries. The Hermitian matrix $A^*A$ gives $1 + 1 + 2 = 4$ real equations.
:::

::: solution exr:gsub-su3-so3
$SO(3)$ is closed in $SU(3)$, so $SU(3)/SO(3)$ is a manifold of dimension $8 - 3 = 5$. It is the image of a compact space, so it is compact. The tangent space is $\mathfrak{su}(3)/\mathfrak{so}(3)$. A matrix $X = A + iB$ with $A, B$ real is in $\mathfrak{su}(3)$ exactly if $A$ is skew-symmetric, and $B$ is symmetric with trace $0$. So the tangent space is isomorphic to the space of the real symmetric matrices $B$ with trace $0$.
:::

::: solution exr:gsub-stabilizers-so3
If $Ae_3 = e_3$, then $A$ maps the plane $e_3^\perp$ to itself, and $A = \operatorname{diag}(B, 1)$ with $B \in SO(2)$. The quotient $SO(3)/SO(2)$ is the orbit $S^2$. If $A$ maps the line to itself, then $A = \operatorname{diag}(B, \varepsilon)$ with $\varepsilon = \pm 1$, $B \in O(2)$ and $\det B = \varepsilon$. So the stabilizer is isomorphic to $O(2)$. The quotient is the set of the lines through $0$, the projective plane $\mathbb{R}P^2$.
:::

::: solution exr:gsub-hausdorff
If $H$ is closed, use @thm:gsub-quotient. If $G/H$ is a Hausdorff space, then its point $eH$ is a closed set. The map $\pi$ is continuous, so $H = \pi^{-1}(eH)$ is closed.
:::

::: solution exr:gsub-connected-quotient
Let $H$ and $G/H$ be connected. In the sequence $\pi_0(H) \to \pi_0(G) \to \pi_0(G/H)$ of @thm:gsub-exact-sequence the first and the last set have one element. So each element of $\pi_0(G)$ goes to the base point, and it comes from $\pi_0(H)$. Hence $\pi_0(G)$ has one element. The converse is false for $H$: $\mathbb{Z} \subset \mathbb{R}$ is not connected. For $G/H$ it is true, since $G/H$ is the continuous image of $G$.
:::

::: solution exr:gsub-complex-structures
Let $J$ be orthogonal with $J^2 = -I$. Then $J^{\mathsf{T}} = J^{-1} = -J$. So $u = Je_1$ is a unit vector with $u \cdot e_1 = 0$, a point of the sphere $S^2$ in $e_1^\perp = \mathbb{R}^3$. $J$ maps the plane $E$ of $e_1$ and $u$ to itself, and so $E^\perp$ to itself. On $E^\perp$ it is a rotation by $90^\circ$ in one of the two directions. The basis $e_1, u, w, Jw$ with $w \in E^\perp$ has the orientation of $\mathbb{R}^4$ for exactly one direction. So for each $u \in S^2$ there is exactly one $J$ with the right orientation.

Let $\mathcal{J}$ be the set of these $J$. The group $SO(3)$ of the rotations of $\mathbb{R}^4$ that fix $e_1$ acts on $\mathcal{J}$ by $AJA^{-1}$, and $J \mapsto Je_1$ satisfies $AJA^{-1}e_1 = A(Je_1)$. Since $SO(3)$ is transitive on $S^2$ and the map is bijective, it is transitive on $\mathcal{J}$. The stabilizers of $J$ and of $Je_1$ are equal. So by @prop:gsub-orbit $\mathcal{J}$ is an embedded submanifold of the space of matrices, as a compact orbit, and $\mathcal{J} \cong SO(3)/SO(2) \cong S^2$. A reflection of $\mathbb{R}^4$ carries $\mathcal{J}$ to the set for the other orientation. The space of all orthogonal $J$ is the union of two disjoint spheres.
:::

::: solution exr:gsub-opq-compact
The group $K = O(p) \times O(q)$ of the matrices $\operatorname{diag}(B, C)$ is a compact subgroup. Let $L \supseteq K$ be a compact subgroup and $A \in L$. $R = \operatorname{diag}(-I_p, I_q) = -I_{p,q}$ is in $K$. From $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$ we get $A^{-1} = I_{p,q}A^{\mathsf{T}}I_{p,q}$. So $B = RA^{-1}RA = A^{\mathsf{T}}A$ is in $L$. It is positive definite. If it had an eigenvalue $\lambda \ne 1$, the powers $B^m \in L$ with $m \in \mathbb{Z}$ would be unbounded. So $A^{\mathsf{T}}A = I$. Then $A$ commutes with $I_{p,q}$, and $A \in K$ as in the proof of @cor:gsub-components.
:::

::: solution exr:gsub-gl-pi1
By @thm:gsub-polar, $GL(n, \mathbb{R}) \cong O(n) \times \mathfrak{p}$, where $\mathfrak{p}$ is the space of the symmetric matrices. The identity component is $SO(n) \times \mathfrak{p}$. By @thm:gsub-pi1-classical its fundamental group is trivial for $n = 1$, $\mathbb{Z}$ for $n = 2$, and $\mathbb{Z}/2$ for $n \ge 3$.
:::

::: solution exr:gsub-frames
$T^1S^2$ is the Stiefel manifold $V_2(\mathbb{R}^3)$, the set of the pairs $(p, v)$ of orthonormal vectors. The group $SO(3)$ acts transitively. If $A$ fixes $p$ and $v$, then it fixes $p \times v$, and $A = I$. So $A \mapsto (Ae_1, Ae_2)$ is a diffeomorphism $SO(3) \to T^1S^2$ by @prop:gsub-orbit.

The map $(p, v) \mapsto p$ is $A \mapsto Ae_1$, a principal bundle with the group $SO(2)$. Let $s$ be a continuous right inverse. Then $(p, h) \mapsto s(p)h$ is a homeomorphism $S^2 \times SO(2) \to SO(3)$, with the inverse $A \mapsto (Ae_1, s(Ae_1)^{-1}A)$. But $\pi_1(S^2 \times SO(2)) \cong \mathbb{Z}$ and $\pi_1(SO(3)) \cong \mathbb{Z}/2$, a contradiction. If a continuous vector field $X$ on $S^2$ had no zero, then $p \mapsto (p, X(p)/|X(p)|)$ would be such a map. So each continuous vector field on $S^2$ has a zero.
:::

::: solution exr:gsub-so12
The group preserves $c = x_0^2 - x_1^2 - x_2^2$. By @thm:gsub-polar it is generated by $K = S(O(1) \times O(2))$ and the boosts $e^X$. The matrix $D = \operatorname{diag}(-1, 1, -1)$ is in $SO(1, 2)$. Turns of $(x_1, x_2)$ and boosts move each point to a point with $x_2 = 0$ and then along a hyperbola or a ray of the plane of $x_0, x_1$. So we find these orbits:

| orbit | point | stabilizer |
| --- | --- | --- |
| $\{0\}$ | $0$ | $SO(1, 2)$ |
| $c > 0$, both sheets | $(\sqrt c, 0, 0)$ | $SO(2)$ |
| $c = 0$, the cone without $0$ | $(1, 1, 0)$ | $\mathbb{R}$ |
| $c < 0$, one sheet | $(0, 0, \sqrt{-c})$ | $SO(1, 1)$ |

The matrix $D$ exchanges the two sheets, and the two half cones. A matrix that fixes $(\sqrt c, 0, 0)$ maps the plane $x_0 = 0$ to itself, so it is $\operatorname{diag}(1, B)$ with $B \in SO(2)$. A matrix that fixes $(0, 0, \sqrt{-c})$ is $\operatorname{diag}(B, 1)$ with $B \in SO(1, 1)$. Let $A$ fix $v = (1, 1, 0)$. Then $A$ maps the plane $v^\perp$, spanned by $v$ and $e_2$, to itself, and $Ae_2 = \varepsilon e_2 + sv$ with $\varepsilon = \pm 1$. Let $w = (1, -1, 0)$. The products of $Aw$ with itself, with $v$ and with $Ae_2$ are $0$, $2$ and $0$. For $Aw = \alpha v + \beta w + \gamma e_2$ the second gives $\beta = 1$, the third $\gamma = 2\varepsilon s$, and the first $4\alpha = \gamma^2$. So $\alpha = s^2$, and $\det A = \varepsilon$ gives $\varepsilon = 1$. These matrices form a group isomorphic to $\mathbb{R}$, with the parameter $s$.

The identity component does not exchange the sheets. Its orbits are $\{0\}$, the single sheets for $c > 0$, the two half cones, and the hyperboloids with $c < 0$. For these last ones the stabilizer is the identity component of $SO(1, 1)$, which is isomorphic to $\mathbb{R}$. The other stabilizers in the table lie in the identity component, except for $c = 0$ at the point $0$.
:::

::: solution exr:gsub-sp-u
Let $A \in Sp(2n, \mathbb{R}) \cap O(2n)$. From $A^{\mathsf{T}}J_nA = J_n$ and $A^{\mathsf{T}} = A^{-1}$ we get $J_nA = AJ_n$. Write a vector of $\mathbb{R}^{2n}$ as $(x, y)$, and identify it with $x + iy \in \mathbb{C}^n$. Then $J_n(x, y) = (y, -x)$ is the product by $-i$. So the orthogonal matrices that commute with $J_n$ are the complex linear maps that preserve $|x|^2 + |y|^2$, which is $U(n)$. Conversely each such map satisfies $A^{\mathsf{T}}J_nA = J_n$. The group $Sp(2n, \mathbb{R})$ is given by polynomial equations and is stable under $A \mapsto A^{\mathsf{T}}$. So by @thm:gsub-polar $K = U(n)$ is a maximal compact subgroup, and $Sp(2n, \mathbb{R}) \cong U(n) \times \mathfrak{p}$. Hence it is connected with the fundamental group $\pi_1(U(n)) \cong \mathbb{Z}$. Finally, $\dim \mathfrak{p} = n(2n + 1) - n^2 = n^2 + n$.
:::

::: solution exr:gsub-lagrangian
On a Lagrangian subspace $L$ the form $v^*w$ is real. So an orthonormal basis of the real space $L$ is an orthonormal basis of $\mathbb{C}^n$ over $\mathbb{C}$, and there is a $g \in U(n)$ with $L = g\mathbb{R}^n$. Conversely each $g\mathbb{R}^n$ is Lagrangian. So $U(n)$ acts transitively. A unitary matrix that maps $\mathbb{R}^n$ to itself is real, so the stabilizer of $\mathbb{R}^n$ is $O(n)$, and $\Lambda(n) = U(n)/O(n)$.

$SU(n)$ is simply connected and $SO(n)$ is connected. By the exact sequence $\pi_1(SU(n)) \to \pi_1(SU(n)/SO(n)) \to \pi_0(SO(n))$ the space $SU(n)/SO(n)$ is simply connected.

For $h \in O(n)$ we have $(\det h)^2 = 1$. So $d(gO(n)) = (\det g)^2$ is a well defined smooth map $d \colon \Lambda(n) \to U(1)$. The path $\operatorname{diag}(e^{i\pi t}, 1, \dots, 1)$ with $0 \le t \le 1$ ends in $O(n)$. It gives a loop in $\Lambda(n)$ with $d = e^{2\pi it}$. So $d_* \colon \pi_1(\Lambda(n)) \to \mathbb{Z}$ is onto.

It is injective. Let $\gamma$ be a loop at the base point with $d_*[\gamma] = 0$, and let $g$ be a lift of $\gamma$ to $U(n)$ with $g(0) = I$. Then $(\det g(t))^2 = e^{i\varphi(t)}$ with a continuous $\varphi$ and $\varphi(0) = \varphi(1) = 0$. Since $\det g(0) = 1$, we have $\det g(t) = e^{i\varphi(t)/2}$. Put $g_s(t) = g(t)\operatorname{diag}(e^{-is\varphi(t)/2}, 1, \dots, 1)$. The cosets of $g_s(t)$ form a homotopy of loops from $\gamma$ to the loop of $g_1$, and $g_1(t) \in SU(n)$ with $g_1(1) = g(1) \in SO(n)$. So $\gamma$ is homotopic to the image of a loop of $SU(n)/SO(n)$, and this loop can be shrunk. Hence $\pi_1(\Lambda(n)) \cong \mathbb{Z}$.
:::

::: solution exr:gsub-transitive-subgroup
$L$ is a closed subgroup, so it is a Lie group, and it acts smoothly on $G/H$. For $g \in G$ there is an $l \in L \cap gH$, and then $l \cdot eH = gH$. So the action is transitive. The stabilizer of $eH$ in $L$ is $L \cap H$. By part 3 of @prop:gsub-orbit, $L/(L \cap H) \to G/H$ is a diffeomorphism. This proof did not use that $G$ is compact.

Take the spheres of @eq:gsub-stiefel, with $H$ the stabilizer of a unit vector $e$. A subgroup $L$ meets each coset of $H$ exactly if it is transitive on the sphere.

1. $G = SO(2n)$ and $L = SU(n)$ for $n \ge 2$: $S^{2n-1} = SO(2n)/SO(2n - 1) = SU(n)/SU(n - 1)$.
2. $G = SO(4n)$ and $L = Sp(n)$ for $n \ge 1$: $S^{4n-1} = SO(4n)/SO(4n - 1) = Sp(n)/Sp(n - 1)$.
3. $G = SU(2n)$ and $L = Sp(n)$ for $n \ge 2$: $S^{4n-1} = SU(2n)/SU(2n - 1) = Sp(n)/Sp(n - 1)$.
:::

::: solution exr:gsub-sphere-groups
1\. $SO(n)$ is transitive on $S^{n-1}$ for $n \ge 2$, with the stabilizer $SO(n - 1)$. $SO(1)$ is trivial and $S^0$ has two points. $SU(n)$ is transitive on $S^{2n-1}$ for $n \ge 2$, with the stabilizer $SU(n - 1)$. $SU(1)$ is trivial, and $S^1$ is not a point. $Sp(n)$ is transitive on $S^{4n-1}$ for all $n \ge 1$, with the stabilizer $Sp(n - 1)$. The proof that the actions are transitive is in @sec:gsub-orbits: complete $v$ to an orthonormal basis, and change the last vector if the determinant must be $1$.

2\. Let $E$ be the real space of the matrices $M = \begin{pmatrix} x & y \\ \bar y & -x \end{pmatrix}$ with $x \in \mathbb{R}$ and $y \in \mathbb{H}$, of dimension $5$. Then $M^2 = (x^2 + |y|^2)I$. For a unit vector $v = (a, b) \in \mathbb{H}^2$ the matrix
$$ 2vv^* - I = \begin{pmatrix} |a|^2 - |b|^2 & 2a\bar b \\ 2b\bar a & |b|^2 - |a|^2 \end{pmatrix} $$
is in $E$ with $x^2 + |y|^2 = (|a|^2 + |b|^2)^2 = 1$. Each unit vector $(x, y)$ of $E$ arises in this way. For $x \ne -1$ take $a = \sqrt{(1 + x)/2}$ and $b = \bar y/(2a)$, and for $x = -1$ take $a = 0$ and $b = 1$. For $g \in Sp(2)$ we have $g(2vv^* - I)g^* = 2(gv)(gv)^* - I$. So $Sp(2)$ acts on the unit sphere $S^4$ of $E$, and transitively because it is transitive on the unit vectors $v$. The stabilizer of $2e_1e_1^* - I = \operatorname{diag}(1, -1)$ consists of the $g$ that commute with this matrix, the diagonal matrices. It is $Sp(1) \times Sp(1)$, and $10 - 6 = 4$.

3\. $G/H \cong S^m$ by @prop:gsub-orbit. For $m \ge 3$ the group $\pi_1(S^m)$ is trivial, and each map $S^2 \to S^m$ is homotopic to a constant map (@lem:gsub-sphere-maps). So @thm:gsub-exact-sequence gives the exact sequences
$$ 1 \to \pi_1(H) \to \pi_1(G) \to 1 , \qquad 1 \to \pi_0(H) \to \pi_0(G) = 1 . $$
Hence $H$ is connected with $\pi_1(H) \cong \pi_1(G)$. Let $G = T^n = \mathbb{R}^n/\mathbb{Z}^n$. Let $\mathfrak{h} \subseteq \mathbb{R}^n$ be the Lie algebra of $H$. The map $\exp \colon \mathfrak{h} \to H$ is a homomorphism and is onto by @thm:gexp-abelian. So $H \cong \mathfrak{h}/\Lambda$ with $\Lambda = \mathfrak{h} \cap \mathbb{Z}^n$. The space $\mathfrak{h}$ is simply connected. So the exact sequence of $\mathfrak{h} \to \mathfrak{h}/\Lambda$ gives $\Lambda \cong \pi_1(H) \cong \pi_1(T^n) \cong \mathbb{Z}^n$. Then $\Lambda \subseteq \mathbb{Z}^n$ has $n$ elements that are independent over $\mathbb{Z}$. They are also independent over $\mathbb{R}$, because their determinant is not $0$. So $\mathfrak{h} = \mathbb{R}^n$ and $H = G$, so $G/H$ is a point and not $S^m$.
:::

::: solution exr:gsub-arcwise
Call a curve $c$ as in the exercise an $H$-curve, and let $\mathfrak{h}$ be the set of all $c'(0)$.

*$\mathfrak{h}$ is a subalgebra.* If $c, d$ are $H$-curves, then so is $c(t)d(t)$, with the derivative $c'(0) + d'(0)$ at $0$. The curve $c(t)^{-1}$ gives $-c'(0)$. For $\lambda > 0$ let $\varphi \colon [0, 1] \to [0, 1]$ be smooth with $\varphi(t) = \lambda t$ near $0$. Then $c(\varphi(t))$ gives $\lambda c'(0)$. So $\mathfrak{h}$ is a vector space. For $h \in H$ the curve $hd(t)h^{-1}$ gives $\operatorname{Ad}(h)\mathfrak{h} \subseteq \mathfrak{h}$. So $\operatorname{Ad}(c(s))d'(0)$ is a curve in $\mathfrak{h}$. Its derivative at $s = 0$ is $[c'(0), d'(0)]$ by @thm:gliea-ad, so this is in $\mathfrak{h}$.

By @prop:lgp-subalgebra, which Chapter 4 proves in full, there is a connected Lie subgroup $H'$ of $G$ with the Lie algebra $\mathfrak{h}$. We show that $H = H'$.

*$H \subseteq H'$.* Let $c$ be an $H$-curve. For $t < 1$ the curve $s \mapsto c(t)^{-1}c(t + s)$ has values in $H$ and starts at $e$. After a change of the parameter as above, it is an $H$-curve. So the vector $X(t) = d(L_{c(t)^{-1}})c'(t)$ is in $\mathfrak{h}$. For $t = 1$ this holds by continuity. Consider the equation $u'(t) = d(L_{u(t)})X(t)$ with $u(0) = e$ in the Lie group $H'$. Its solutions exist for times that do not depend on the starting point, because left translations carry solutions to solutions, and $[0, 1]$ is compact. So $u$ exists on $[0, 1]$. In $G$ the curves $u$ and $c$ solve the same equation with the same start, so $c = u$ by part 3 of @lem:gexp-left-velocity. Hence $c(1) \in H'$, and $c$ is smooth as a curve in $H'$.

*$H' \subseteq H$.* Choose $H$-curves $c_1, \dots, c_k$ such that the $c_i'(0)$ form a basis of $\mathfrak{h}$. By the last step they are smooth curves in $H'$. We extend them to smooth curves in $H'$ on some interval $(-\varepsilon, 1]$. The map $(t_1, \dots, t_k) \mapsto c_1(t_1) \cdots c_k(t_k)$ into $H'$ has an invertible differential at $0$. So near $0$ it is a diffeomorphism onto an open set of $H'$. The image of the points with all $t_i > 0$ is a nonempty open subset of $H'$, and it lies in $H$. So $H$ is a subgroup of $H'$ with an interior point. By translation $H$ is open in $H'$. Since $H'$ is connected, $H = H'$ by @prop:gliea-components.

If the curves are only continuous, the proof is different. The notes name it.
:::

::: solution exr:gsub-cubic-orbits
The Lie algebra acts by the operators $x_j\partial_i$ with $i \ne j$ and $x\partial_x - y\partial_y$, $y\partial_y - z\partial_z$, up to sign. The function `FormOrbitDimension` of `examples/G12/subgroups` builds these eight $10 \times 10$ matrices and calls `OrbitDimension`.

| form | curve | dimension |
| --- | --- | --- |
| $0$ | the whole plane | $0$ |
| $x^3$ | a triple line | $3$ |
| $x^2y$ | a double line and a line | $5$ |
| $x^3 + y^3$ | lines through one point, two of them complex | $6$ |
| $xyz$ | a triangle | $6$ |
| $x(x^2 + yz)$ | a conic and a line across | $7$ |
| $y(x^2 - yz)$ | a conic and a tangent | $7$ |
| $y^2z - x^3 - x^2z$ | a cubic with a double point | $8$ |
| $y^2z - x^3$ | a cubic with a cusp | $8$ |
| $x^3 + y^3 + z^3$ | a smooth cubic | $8$ |

The dimension of an orbit is at most $\dim SL(3, \mathbb{R}) = 8$. So no orbit is open in the space of dimension $10$.
:::

::: solution exr:gsub-lean
Each point $g$ outside $H$ has the neighborhood $\{ x : g^{-1}x \in H \}$. If such an $x$ were in $H$, then $g = x(g^{-1}x)^{-1}$ would be in $H$.

```lean
import Mathlib.Topology.Algebra.Group.Basic

example {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    (H : Subgroup G) (h : IsOpen (H : Set G)) : IsClosed (H : Set G) := by
  rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
  intro g hg
  have h1 : (fun x => g⁻¹ * x) ⁻¹' (H : Set G) ∈ nhds g :=
    (h.preimage (by fun_prop)).mem_nhds (by simp [H.one_mem])
  filter_upwards [h1] with x hx hxH
  exact hg (by simpa using H.mul_mem hxH (H.inv_mem hx))
```
:::
