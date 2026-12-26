---
title: Solutions
---

## Check yourself

::: answer chk:cobd-opening
1. One example is a sphere without four open discs, and it is connected. Two cylinders are another example, with two components. A tube sewn into the first surface gives further ones.
2. An interval joins two of the three points. A second interval goes from the third point to the single point. So there are two components, and we may add circles.
3. Its boundary is one circle, not two. So it is a cobordism from $S^1$ to $\emptyset$, without orientation.
:::

::: answer chk:cobd-groups
1. The diffeomorphism preserves the orientation as a map $M \to -M$. So $[M] = [-M] = -[M]$, and $2[M] = 0$.
2. For $x = y$ of odd degree $m$ the sign is $(-1)^{m \cdot m} = -1$. So $x^2 = -x^2$, that is, $2x^2 = 0$.
3. The torus and the Klein bottle have the class $0$. The first class is $[\mathbb{R}P^2]$. The second one is $5[\mathbb{R}P^2] = [\mathbb{R}P^2]$. Neither surface bounds.
:::

::: answer chk:cobd-surgery
1. The Klein bottle. The tube is sewn into the sphere with one end turned around. The result has $\chi = 0$ and no orientation.
2. Three surgeries with $\lambda = 3$, one on each sphere. The cobordism is three balls. Another way joins the spheres first by two surgeries with $\lambda = 1$ and then uses one surgery with $\lambda = 3$. Its cobordism is a ball without two smaller open balls.
3. Here $\lambda = 2$ and $m = 4$, so the right side is $(-1)^2 (1 + 1) = 2$. The left side is $\chi(S^4) - \chi(S^1 \times S^3) = 2 - 0$.
:::

::: answer chk:cobd-framed
1. A constant map with the value $c$ has the empty preimage at each $y \neq c$, and $y$ is a regular value. So the empty set belongs to it. Another one is the circle $(U, u_0)$, whose frame extends over a disc. For this circle $\operatorname{lk}(U, U^+) = 0$.
2. The number is the sum over all pairs: $\operatorname{lk}(K_1, K_1^+) + \operatorname{lk}(K_2, K_2^+) + 2 \operatorname{lk}(K_1, K_2) = -1 - 1 + 2 = 0$. So $f$ is homotopic to a constant map.
3. The vector $\mathbf{x}$ and the tangent vector turn once in the plane, and $\mathbf{e}_3$, $\mathbf{e}_4$ do not move. So $\delta_1 = 1$ and $\delta = 1 + 1 = 0$. The hemisphere $\{ (t, \mathbf{x}) : t^2 + |\mathbf{x}|^2 = 1 , \ t \geq 0 \}$ in $[0, 2] \times \mathbb{R}^4$, with $\mathbf{x}$ in the plane, explains this. Its frame is the vector $(t, \mathbf{x})$ with $\mathbf{e}_3$ and $\mathbf{e}_4$.
:::

::: answer chk:cobd-thom
1. For the trivial bundle $D(E)$ is a cylinder, and both boundary circles go to one point. So the Thom space is a sphere with two points identified. For the Möbius bundle $D(E)$ is a Möbius band with one boundary circle, and the Thom space is $\mathbb{R}P^2$.
2. Yes, if also $N \geq n + k + 1$. The sphere bounds, so $c_M$ has the class $0 \in \mathfrak{N}_n$. The constant map $\infty$ is good with an empty preimage, so it has the same class. The bijection of @thm:cobd-thom makes the two maps homotopic.
3. The condition on $k$ places the cobordism $W$ of dimension $n + 1$ in the dimension $n + k + 1 \geq 2(n + 1) + 1$. For $M$ itself $k \geq n + 1$ is enough. The condition on $N$ is used for the maps $L_x$: the pairs $(x, u)$ form a manifold of dimension $n + k$, and this must be smaller than $N$.
:::

::: answer chk:cobd-numbers
1. $\sigma(M) = \sigma(-M) = -\sigma(M)$, so $\sigma(M) = 0$. Since $\sigma(\mathbb{C}P^2) = 1$, the plane $\mathbb{C}P^2$ has no such diffeomorphism.
2. $\sigma = 1 + 1 - 1 = 1$ and $\chi = 3 + 3 + 3 - 2 - 2 = 5$. Both numbers show that it does not bound with an orientation. Since $\chi$ is odd, it does not bound without one either.
3. In @eq:cobd-stokes, because the integral over $W$ needs an orientation. The example $\mathbb{C}P^2 \sqcup \mathbb{C}P^2$ shows that the condition is necessary. It is the boundary of $[0, 1] \times \mathbb{C}P^2$ with the wrong orientation at one end, and it has the signature $2$.
:::

::: answer chk:cobd-computing
1. The diagonal is $0$. Add the second basis vector to the first one. The matrix becomes $\begin{pmatrix} 2 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$ with the pivot $2$. The rest is $\frac{1}{2} \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$ with the pivot $-\frac{1}{2}$, and then $0$ remains. The signature is $0$. The form is degenerate: $(1, 0, -1)$ is orthogonal to all vectors.
2. $x_8$, $x_6x_2$, $x_4^2$, $x_4x_2^2$ and $x_2^4$. The generator $x_5$ needs a partner of degree $3$, and there is none.
3. Yes. $\mathbb{C}P^1 = S^2$ is the boundary of $D^3$. So the product is the boundary of $D^3 \times \mathbb{C}P^3$.
:::

## Exercises

::: solution exr:cobd-three-two
A sphere without five open discs has five boundary circles. Call three of them the beginning and two the end, and give the circles the orientations that the definition asks for. In general let $W$ be such a cobordism. Close the five circles with discs. This gives a closed connected oriented surface of some genus $g \geq 0$, so
$$ \chi(W) = 2 - 2g - 5 = -3 - 2g . $$
Each $g \geq 0$ occurs. So the numbers are $-3, -5, -7, \dots$, and the sphere without five discs has $\chi = -3$.
:::

::: solution exr:cobd-zero
(a) $[M] = 1 + 1 + 1 - 1 = 2$ and $[M'] = 2$. So the two are cobordant.

(b) An interval has two ends of opposite signs in $\partial W = M' - M$. If both ends are in $M$, their signs in $M$ are opposite. If one is in $M$ and the other in $M'$, they have the same sign. If both are in $M'$, the signs in $M'$ are opposite. Here $M'$ has only positive points, so no interval has both ends in $M'$. So both points of $M'$ are joined to positive points of $M$, and the remaining positive point of $M$ is joined to the negative one. The numbers are $1$, $2$ and $0$.

(c) Look at the negative point of $M'$. Either it is joined to the negative point of $M$. Then only positive points are left, and the numbers are $0$, $4$ and $0$. Or it is joined to a positive point of $M'$. Then the negative point of $M$ is joined to a positive point of $M$. Two positive points are left on each side, and the numbers are $1$, $2$ and $1$.
:::

::: solution exr:cobd-sphere-two
The ball $D^{n+1}$ is one. For the other one take the closed manifold $S^1 \times S^n$ and remove an open ball. Its boundary is $S^n$, and it is connected and orientable. The ball is contractible. In $S^1 \times S^n$ the circle $S^1 \times \{w\}$ misses a small ball. The projection to $S^1$ maps it with the degree $1$, also after the ball is removed. So the first homology group of the second manifold is not $0$, and the two are not diffeomorphic.

There are infinitely many. Take a closed connected oriented manifold $X_g$, the connected sum of $g$ copies of $S^1 \times S^n$, and remove an open ball. By @prop:tubn-sum-homology the dimension of $H^1(X_g; \mathbb{R})$ is $g$ for $n \geq 2$ and $2g$ for $n = 1$. To take away a ball does not change $H^1$, since the ball glues back a cell of dimension $n + 1$ along a sphere of dimension $n$, and for $n = 1$ this circle is a boundary.
:::

::: solution exr:cobd-sphere-signature
*From the definition.* $H^{2k}(S^{4k}; \mathbb{R}) = 0$ for $k \geq 1$, so the form lives on the zero space and has the signature $0$. For $S^{2k} \times S^{2k}$ let $x$ and $y$ be the classes that come from generators of the two factors. Then $x^2 = y^2 = 0$, and $x \smile y = y \smile x$ is a generator in the top degree. The matrix is $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, up to a sign that depends on the orientation. It has the positive vector $(1, 1)$ and the orthogonal negative vector $(1, -1)$. So $\sigma = 0$.

*From the theorem.* $S^{4k} = \partial D^{4k+1}$ and $S^{2k} \times S^{2k} = \partial(D^{2k+1} \times S^{2k})$. Both bound compact oriented manifolds, so part 2 gives $\sigma = 0$. For the product part 3 also gives it, since $\sigma(S^{2k}) \sigma(S^{2k}) = 0$.
:::

::: solution exr:cobd-one
(a) This is part 2 of @prop:cobd-low. A closed 1-manifold is a finite union of circles, and each circle bounds a disc with the orientation that fits.

(b) Let $W$ be a connected compact surface with two boundary circles. Glue two discs to them. The result $\Sigma$ is a closed connected surface, and $W$ is $\Sigma$ without two open discs. By @cor:tubn-disc-complement, used twice, $W$ depends only on $\Sigma$, up to a diffeomorphism. For the second disc we use it in the interior of $\Sigma$ without the first closed disc. Hence the list is: $\#^g \, T^2$ without two discs for $g \geq 0$, and $\#^h \, \mathbb{R}P^2$ without two discs for $h \geq 1$. The surfaces $\Sigma$ are pairwise not diffeomorphic. The surfaces $W$ are also pairwise not diffeomorphic. A diffeomorphism of $W$ to $W'$ extends to the closed surfaces, since a diffeomorphism of a circle extends to the disc.

$W$ is orientable exactly if $\Sigma$ is, so exactly for the first family. We have $\chi(W) = \chi(\Sigma) - 2$. The largest value of $\chi(\Sigma)$ is $2$, for the sphere. So the cylinder has the largest Euler characteristic, $\chi = 0$. The next one is $\chi = -1$, a Möbius band without an open disc.
:::

::: solution exr:cobd-handlebody
The boundary of $D^3$ is a sphere. A handle of index $1$ takes two open discs out of the boundary surface and puts a tube $D^1 \times S^1$ in. A connected surface without two disjoint discs is connected, and the tube is connected and touches it. So $\partial V_g$ stays connected. $V_g$ is orientable, so its boundary is orientable. For $\chi$ we use @eq:hndl-euler-boundary. The ball has $\chi = 1$, and each handle of index $1$ changes it by $-1$. So $\chi(\partial V_g) = 2\chi(V_g) = 2(1 - g)$.

Let $\Sigma$ be a connected closed oriented surface. By @thm:hndl-surfaces it is determined by its Euler characteristic $2 - 2g$ up to a diffeomorphism. So $\Sigma \cong \partial V_g$. If this diffeomorphism reverses the orientation, use $-V_g$. The same holds for a closed oriented surface with several components: take the disjoint union.
:::

::: solution exr:cobd-rp-odd
(a) On $M \times [-1, 1]$ let $\hat\tau(x, t) = (\tau(x), -t)$. This is a diffeomorphism without fixed points, and $\hat\tau \circ \hat\tau = \mathrm{id}$. Let $W$ be the quotient, in which $(x, t)$ and $\hat\tau(x, t)$ are one point. Each point has a neighbourhood $V$ with $V \cap \hat\tau(V) = \emptyset$, and $V$ is mapped one to one into $W$. So $W$ is a manifold with boundary, and the projection is a covering with two sheets. It is Hausdorff, since two different orbits of two points each have disjoint neighbourhoods. $W$ is compact as the image of a compact space. Its boundary is the quotient of $M \times \{-1, 1\}$. In each orbit there is exactly one point $(x, 1)$. So $\partial W \cong M$.

(b) Let $\tau([z]) = [iz]$ for $z \in \mathbb{C}^k$, $|z| = 1$. It is well defined, since $i(-z) = -(iz)$, and it is a diffeomorphism. We have $\tau(\tau([z])) = [-z] = [z]$. A fixed point would have $iz = z$ or $iz = -z$, and this is impossible for $z \neq 0$. So $\mathbb{R}P^{2k-1}$ bounds.
:::

::: solution exr:cobd-double
The double $D(W)$ is a closed manifold of the odd dimension $\dim M + 1$. So $\chi(D(W)) = 0$ by @prop:pdual-odd-euler. It is the union of two copies of $W$ with the intersection $M$. We make the copies larger by collars. Then the sequence of Mayer and Vietoris (@thm:exc-mayer-vietoris) gives
$$ 0 = \chi(D(W)) = 2\chi(W) - \chi(M) . $$
So $\chi(M) = 2\chi(W)$ is even.
:::

::: solution exr:cobd-sum-signature
(a) By @eq:cobd-sum $[M \mathbin{\#} N] = [M] + [N]$ in $\Omega_{4k}$. By @thm:cobd-signature $\sigma$ is a homomorphism on this group.

(b) Let $M$ be such a manifold. Diagonalize the form: it has $p$ positive and $q$ negative squares, and $p + q = b$ since it is nondegenerate. So $s = p - q$ satisfies $|s| \leq b$, and $b - s = 2q$ is even.

Let now $|s| \leq b$ and $s \equiv b$ modulo $2$. Then $p = (b + s)/2$ and $q = (b - s)/2$ are integers and not negative. For $b = 0$ take $S^4$. Otherwise take the connected sum of $p$ copies of $\mathbb{C}P^2$ and $q$ copies of $-\mathbb{C}P^2$. By @prop:tubn-sum-homology the dimensions of $H^2$ add up to $p + q = b$. By (a) the signature is $p - q = s$.
:::

::: solution exr:cobd-cp-signature
Let $a$ and $b$ be the generators of $H^2$ of the two factors. In $\mathbb{C}P^2 \times \mathbb{C}P^2$ we have $a^3 = b^3 = 0$ and $\langle a^2b^2, [M] \rangle = 1$. The classes $a^2, ab, b^2$ are a basis of $H^4$ by the theorem of Künneth. The products are $a^2 \cdot b^2 = 1$, $ab \cdot ab = 1$, and all others are $0$. The matrices are
$$ \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} \quad \text{and} \quad \begin{pmatrix} 1 \end{pmatrix} . $$
The first one is the orthogonal sum of $(1)$ on $ab$ and of $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ on $a^2, b^2$. So its signature is $1 + 0 = 1$. The second one is the form of $\mathbb{C}P^4$ on $H^4$, which is spanned by $a^2$, and its signature is $1$. Part 3 of @thm:cobd-signature gives $1 \cdot 1 = 1$ for the product, in agreement.

The disjoint union has the signature $1 - 1 = 0$. So the signature does not forbid that it bounds. It does not allow the conclusion that it bounds. In fact it does not bound a compact oriented manifold: by @thm:cobd-ring the classes of $\mathbb{C}P^2 \times \mathbb{C}P^2$ and $\mathbb{C}P^4$ are linearly independent.
:::

::: solution exr:cobd-cube
(a) The preimages of $1$ are $\zeta^j$ for $j = 0, 1, 2$ with $\zeta = e^{2\pi i/3}$. The derivative is the multiplication by $3z^2$. So the frame at $z$ is $(1/(3z^2), \ i/(3z^2))$. At $z = \zeta^j$ we have $\zeta^{-2j} = \zeta^j$, so the first vector is $\frac{1}{3} \zeta^j$. It points away from $0$, and the second vector is the first one turned by $90$ degrees counterclockwise. The three points have the sign $+$, and the degree is $3$. In the drawing the three frames come from each other by a rotation of $120$ degrees.

(b) The cobordism is $W = \{ (s, z) : z^3 = e^{is} \}$. It consists of the three arcs $z = e^{i(s + 2\pi j)/3}$. The arc number $j$ begins at $\zeta^j$ and ends at $\zeta^{j+1}$, with $\zeta^3 = \zeta^0$. So the points change places in a cycle. (To get products near the ends, let $s$ stand still there.) The first frame vector is $\frac{1}{3} z^{-2} = \frac{1}{3} e^{-2i(s + 2\pi j)/3}$. While the point moves by $120$ degrees counterclockwise, the frame turns by $240$ degrees clockwise. Against the direction of the radius this is one full turn clockwise. So at the end the first vector points away from $0$ again, as it must.
:::

::: solution exr:cobd-sphere-bundle
(a) The function $q(v) = |v|^2$ is smooth on the manifold $E$. At $v$ with $|v| = 1$ the derivative in the direction of $v$ in the fibre is $2$. So $1$ is a regular value, and $D(E) = \{ q \leq 1 \}$ is a manifold with the boundary $S(E)$. It is compact, since $B$ is compact and the fibres are closed balls. In detail, a finite number of compact sets cover $B$ such that $E$ is trivial over each of them, and there $D(E)$ is a product up to a homeomorphism.

(b) Take $E = TB$ for a closed manifold $B$. For $B = S^2$ the unit tangent bundle is $SO(3) \cong \mathbb{R}P^3$ by @ex:cobd-rp3.

(c) Let $\tau \colon M \to M$ exchange the two points of each fibre. It is a diffeomorphism without fixed points. Let $E$ be the quotient of $M \times \mathbb{R}$ in which $(x, t)$ and $(\tau(x), -t)$ are one point. Over an open set $V$ of $B$ over which $M$ is trivial we have $M = V \times \{ \pm 1 \}$, and $E$ is $V \times \mathbb{R}$, by the points $(x, 1, t)$. So $E$ is a line bundle over $B$, and $|t|$ is a length. Each vector of length $1$ is the class of $(x, 1)$ for exactly one $x \in M$. So $S(E) \cong M$. The manifold $D(E)$ is $M \times [-1, 1]$ modulo $(x, t) \sim (\tau(x), -t)$. This is the manifold $W$ of @exr:cobd-rp-odd.
:::

::: solution exr:cobd-points
(a) Take $c \colon [0, 1] \to M$ smooth, and constant near $0$ and near $1$. The bundle $c^*TM$ over $[0, 1]$ is trivial. So the basis at $x$ extends to bases $b(t)$ of $T_{c(t)}M$, constant near the ends. Let $W = \{ (t, c(t)) \} \subset [0, 1] \times M$. The tangent line of $W$ contains a vector with the $t$-component $1$. The vectors $b_i(t)$ have the $t$-component $0$, so they are a frame of $W$. So $(W, b)$ is a framed cobordism from $(x, b(0))$ to $(y, b(1))$. Two bases at $y$ with the same orientation are joined by a path of bases, since the matrices with positive determinant are connected. A homotopy of frames is a framed cobordism. So for a given path $c$ the class depends only on the orientation. If there are other framed points, choose $c$ in their complement. This is possible, since $M$ without finitely many points is connected for $n \geq 2$.

(b) Take a chart whose image contains a ball. By (a) we can move the points inside the chart to $(\varepsilon, 0, \dots, 0)$ and $(-\varepsilon, 0, \dots, 0)$, and this does not change the orientation in the chart. In $[0, 1] \times \mathbb{R}^n$ let $A$ be the half circle $t^2 + y_1^2 = \varepsilon^2$, $t \geq 0$, $y_2 = \dots = y_n = 0$. Its frame is $\frac{1}{\varepsilon}(t, y_1, 0, \dots, 0), \mathbf{e}_2, \dots, \mathbf{e}_n$. At the point $y_1 = \varepsilon$ this is $\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_n$. At $y_1 = -\varepsilon$ it is $-\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_n$. The half circle meets the level $t = 0$ at a right angle, and we make it a product there. So it is a framed cobordism from two points with opposite orientations to $\emptyset$. By (a) the bases may be any two with these orientations.

(c) Let $(W, w)$ be a framed cobordism in $[0, 1] \times M$. This manifold is oriented, so the frame gives $W$ an orientation. The sum of the signs of $\partial W$ is $0$ (@eq:oint-sum-zero). At a point with $t = 1$ the sign is the sign $\epsilon$ of the frame, up to a common factor. At a point with $t = 0$ it is $-\epsilon$ with the same factor, since the outward vector is opposite. So both ends have the same sum of signs $d$.

Let $d$ be the sum of the signs of a framed set. If it has two points with opposite signs, move one of them into a chart of the other one by (a). The sign does not change, since $M$ is oriented. Remove both by (b). In the end $|d|$ points of the same sign remain. Two sets of $|d|$ points with the same sign are cobordant by (a), one point after the other. So the classes are $\mathbb{Z}$. For $M = S^n$ @thm:cobd-pontryagin gives a bijection of $\pi_n(S^n)$ with $\mathbb{Z}$. The sum of the signs of the preimages of a regular value is the degree.

(d) A framed cobordism is a compact 1-manifold, so the number of its boundary points is even. So the number of points modulo $2$ is an invariant, and $\emptyset$ and one point are in different classes. Since $M$ is connected and not orientable, there is a loop at $x$ that turns the orientation around. It can avoid finitely many other points. By (a) the point $x$ with a basis $b$ is cobordant to $x$ with a basis of the other orientation. So any two framed points bound together: move one into a chart of the other, change its orientation if necessary, and use (b). Hence each framed set is cobordant to $\emptyset$ or to one point, and all framed points are cobordant.
:::

::: solution exr:cobd-mapping-torus
(a) The boundary of $M \times D^2$ is $(-1)^m M \times S^1$ with $m = \dim M$, as in the proof of @thm:cobd-group. So $M \times S^1$ is the oriented boundary of $(-1)^m (M \times D^2)$.

(b) All cohomology has real coefficients. Write $T = T_\varphi$. It is oriented, since $\varphi$ preserves the orientation. Let $F \subset T$ be the fibre at $t = 0$. Then $H^j(T, F) \cong H^j([0, 1] \times F, \{0, 1\} \times F) \cong H^{j-1}(F)$. The class of $a \in H^{j-1}(F)$ is represented by $\rho'(t) \, dt \wedge \alpha$. Here $\alpha$ is a closed form in the class $a$, and $\rho \colon [0, 1] \to [0, 1]$ is smooth, $0$ near $0$ and $1$ near $1$. The exact sequence of $(T, F)$ is
$$ H^{2k-1}(F) \xrightarrow{\ \psi\ } H^{2k-1}(F) \xrightarrow{\ \Delta\ } H^{2k}(T) \xrightarrow{\ i^*\ } H^{2k}(F) \xrightarrow{\ \psi\ } H^{2k}(F) . $$
The map $\psi$ compares the two ends of $[0, 1] \times F$, so it is $\pm (1 - \varphi^*)$. Let $L$ be the image of $\Delta$.

*$L$ is isotropic.* Two classes of $L$ are represented by $\rho' dt \wedge \alpha$ and $\rho' dt \wedge \alpha'$. The product is $0$ since $dt \wedge dt = 0$.

*$L$ has half the dimension.* By exactness
$$ \dim L = \dim \operatorname{coker}(1 - \varphi^* | H^{2k-1}(F)) , \qquad \dim H^{2k}(T) - \dim L = \dim \ker(1 - \varphi^* | H^{2k}(F)) . $$
The pairing $(a, b) \mapsto \langle a \smile b, [F] \rangle$ of $H^{2k-1}(F)$ with $H^{2k}(F)$ is nondegenerate, and $\varphi^*$ preserves it. Let $\varphi_*$ be the inverse of $\varphi^*$. Then
$$ \langle (a - \varphi^* a) \smile b, [F] \rangle = \langle a \smile (b - \varphi_* b), [F] \rangle . $$
So the classes $b$ that are orthogonal to the image of $1 - \varphi^*$ are the kernel of $1 - \varphi_*$ on $H^{2k}(F)$. This is the same space as the kernel of $1 - \varphi^*$. The dimension of the orthogonal space is the dimension of the cokernel. So the two numbers are equal, and $\dim H^{2k}(T) = 2 \dim L$. By @lem:cobd-half $\sigma(T) = 0$.
:::

::: solution exr:cobd-rp4
(a) Let $M = \partial W$ with the inclusion $i$. Along $M$ we have $TW = \mathbb{R} \oplus TM$ with the outward vector in the first place. So a loop in $M$ turns the orientation of $M$ around exactly if it does this in $W$. This means $w_1(M) = i^* w_1(W)$. The fundamental class $[M]$ modulo $2$ is the boundary of the class of $(W, M)$, so $i_*[M] = 0$. Hence
$$ \langle w_1(M)^n, [M] \rangle = \langle i^* (w_1(W)^n), [M] \rangle = \langle w_1(W)^n, i_*[M] \rangle = 0 . $$
The number is additive for disjoint unions. If $M$ and $M'$ are cobordant, $M \sqcup M'$ bounds, and so the two numbers are equal.

(b) $\mathbb{R}P^4$ is not orientable, so $w_1(\mathbb{R}P^4)$ is not $0$. It is the generator $a$ of $H^1(\mathbb{R}P^4; \mathbb{Z}/2) = \mathbb{Z}/2$. Since $a^4 \neq 0$, the number is $1$. For the product let $a$ and $b$ be the generators from the two factors, with $a^3 = b^3 = 0$. Then $w_1 = a + b$ and
$$ (a + b)^4 = \tbinom{4}{2} a^2b^2 = 6a^2b^2 = 0 \pmod 2 . $$
So the number is $0$. Here we have used the stated rule for the product.

Take the pairs $(\chi \bmod 2, \ w_1^4)$. They are $(1, 1)$ for $\mathbb{R}P^4$ and $(1, 0)$ for $\mathbb{R}P^2 \times \mathbb{R}P^2$. For the disjoint union we get $(0, 1)$ and for $\emptyset$ we get $(0, 0)$. The four pairs are different, so these are four elements of $\mathfrak{N}_4$.
:::

::: solution exr:cobd-arf
We use $\delta$ for circles in $S^{n+2}$, so with $n + 1$ frame vectors. The frame $v$ and the orientation of $S^{n+2}$ orient $S$. So a circle in $S$ has a normal field. Give each circle the direction $\tau$ for which $(v, \nu, \tau)$ is positive. If we replace $\nu$ by $-\nu$, then $\tau$ becomes $-\tau$. The loop $(v, \nu, \tau)$ is changed by a constant rotation, so its class $\delta_j$ does not change. Hence $q(C)$ does not depend on $\nu$.

In part (e) we need $q$ in a slightly more general case. Let $(W, w)$ be a framed 3-manifold in $[0, 1] \times S^{n+2}$. It misses a point of the sphere, so it lies in $[0, 1] \times \mathbb{R}^{n+2} \subset \mathbb{R}^{n+3}$. Let $N \subset W$ be a closed surface with a normal field $o$ in $W$. For a union $C$ of $r$ circles in $N$ let $q_N(C) = \sum_j \delta_j + r$, where $\delta_j \in \pi_1(SO(n+3))$ is the class of the loop $(w, o, \nu, \tau)$. At the end $N = S$ we have $o = \partial_t$, and this vector is constant. So $q_N = q$ there by @lem:cobd-rotations. The proofs of (a) and (b) hold for $q_N$ with the vectors $(w, o)$ in the place of $v$.

(a) We may drop the components of $F$ without boundary. Let $r$ be the number of circles of $C = \partial F$. We use the count in part 2 of the proof of @thm:cobd-hopf-classes, with $F$ in the place of $P$ and the outward field $\nu$ in the place of $o$. The region $F$ has a positive basis $(a_1, a_2)$ of its tangent planes, and the loops of $(v, a_1, a_2)$ on $\partial F$ have the sum $0$. With the numbers $\rho_j$ of turns this gives $\sum \delta_j = \sum \rho_j$ modulo $2$. The zeros on the closed surface $\hat F$ give $r + \sum_j \rho_j = \chi(\hat F)$, and this is even. So $q(C) = \sum_j \delta_j + r = 0$.

(b) *The sum of the loops.* At a crossing let the directions of $C$ and $C'$ be $\tau$ and $\tau'$. They span the tangent plane, so the angle $\theta$ between them is less than $180$ degrees. First make the frame $v$ and the metric constant near the crossing by a homotopy. The smoothing cuts both circles at the crossing. It adds a short path on which the direction turns from $\tau$ to $\tau'$ by $\theta$, and a short path on which it turns from $\tau'$ to $\tau$ by $-\theta$. The two paths of frames are the same path in opposite directions. So in $H_1(SO(n+2)) = \pi_1(SO(n+2))$ the sum of the loops of $C''$ is the sum of the loops of $C$ and $C'$.

*The number of circles.* Do the crossings one after the other. If the two arcs belong to one circle, the smoothing cuts it into two. If they belong to two circles, it joins them to one. Here we use that the directions fit. So the number of circles changes by $\#(C \cap C')$ modulo $2$. Both facts together give the formula for $q(C'')$.

*The function on homology.* Modulo $2$ the class of $C''$ is $[C] + [C']$, since $C''$ differs from $C \cup C'$ by the boundaries of small triangles. The standard circles generate $H_1(S; \mathbb{Z}/2)$, so by smoothing each class is represented by some $C$. Let $C$ and $C'$ represent the same class $x$. Move $C'$ a little so that it is transverse to $C$. This does not change $q(C')$. The number $\#(C \cap C')$ is $x \cdot x = 0$ modulo $2$, since $C$ can be pushed off itself along $\nu$. The smoothing $C''$ has the class $0$. So each closed curve in $S$ that is transverse to $C''$ crosses it an even number of times. Colour the points of each component of $S \setminus C''$ by the parity of the number of crossings on a path from a base point in the same component of $S$. The colour changes at each circle of $C''$. So $C''$ is the boundary of the region $F$ of one colour, and $q(C'') = 0$ by (a). Hence $q(C) + q(C') + 0 = 0$, that is, $q(C) = q(C')$. So $q$ is a function on $H_1(S; \mathbb{Z}/2)$, and the formula for smoothings is the formula of the exercise.

(c) Let $W$ be $[0, 1] \times S$ with a handle $D^2 \times D^1$ of index $2$ attached to the upper end along $C$ with the band given by $\nu$. This is the trace of the surgery.

*$W$ lies in $[0, 1] \times S^{n+2}$.* The projection to $S$ extends to a map $W \to S^{n+2}$, since $S^{n+2}$ is simply connected. Together with a function to $[0, 1]$ that is $0$ and $1$ on the two ends we get a map of $W$ to $[0, 1] \times S^{n+2}$. Since $n + 2 \geq 2 \cdot 2 + 1$, we make it an embedding on the upper boundary, and then a product near the ends. Since $n + 3 \geq 7 = 2 \cdot 3 + 1$, we make it an embedding of $W$ without a change near the ends. This is the method of @prop:trnv-discs, as in the proof of @lem:cobd-one-circle. Here $n \geq 4$ is used.

*The frame extends.* The handle can be shrunk to its core together with the attaching region. So it is enough to extend $v$ from $C$ over the core disc $D$. The normal bundle of $W$ over $D$ is trivial. Let $u$ be a frame of it, and let $\nu$ also be the field on $D$ that is normal to $D$ in $W$ and continues $\nu$ on $C$. On $C$ we have $v = u \cdot g$ for a loop $g$ in $SO(n)$. The frame $(u, \nu)$ of $D$ makes $(C, (u, \nu))$ a framed boundary, so its number $\delta$ is $0$. The number of $(C, (v, \nu))$ is $q(C) = 0$. The two numbers differ by the class of $g$ in $\pi_1(SO(n+1))$. So this class is $0$, and $g$ is trivial in $\pi_1(SO(n))$ by @lem:cobd-rotations. Hence $v$ is homotopic to $u$ on $C$, and it extends over $D$.

So $W$ is a framed cobordism from $S$ to the surface $S'$ after the surgery. Its Euler characteristic is larger by $2$. It is connected, since $S \setminus C$ is connected. So its genus is smaller by $1$.

(d) *Connected.* A handle of index $1$, attached with the fitting orientation, joins two components. The construction of (c) places it, and the frame extends because $SO(n)$ is connected. So let $S$ be connected.

*Genus 0.* Then $S$ is a sphere, and $W = [0, 1] \times S \cup D^3$ can be placed as in (c), since $S^2 \to S^{n+2}$ is homotopic to a constant map. The frame extends over $D^3$ if $\pi_2(SO(n)) = 0$, that is, if each map $S^2 \to SO(n)$ is homotopic to a constant map. For $n = 3$ such a map lifts to $S^3$, the double covering of $SO(3)$. A smooth map $S^2 \to S^3$ misses a point, so it is homotopic to a constant. The step from $n$ to $n + 1$ is the one of @lem:cobd-rotations: the set $Z$ there has codimension $n \geq 3$. So a map $S^2 \to SO(n + 1)$ can be moved off $Z$, and then into $SO(n)$. So a framed sphere is cobordant to $\emptyset$.

*One circle for each class.* Let $x \neq 0$ be a class in $H_1(S; \mathbb{Z}/2)$, and let $C$ represent it with as few circles as possible. If $C$ has two or more circles, there is an arc that joins two different circles and does not meet $C$ in between. Otherwise each component of $S \setminus C$ would touch one circle only, and then $S$ would not be connected. Cut the two circles and join them along the two sides of the arc. The class modulo $2$ stays the same, and there is one circle less. This is a contradiction. So $x$ is represented by one circle, and this circle does not separate $S$, since $x \neq 0$.

*Reduction.* So if $q(x) = 0$ for some $x \neq 0$, part (c) makes the genus smaller by $1$. If the genus is at least $2$ and $q(x) = 1$ for all $x \neq 0$, then $q(e_1 + e_2) = 1 + 1 + 0 = 0$, a contradiction. So we can go on until $S$ is a sphere, and then $\emptyset$, or a torus with $q = 1$ on the three nonzero classes.

*Two such tori are cobordant.* Since $n + 3 \geq 7 > 3 + 3$, we can move two framed cobordisms so that they are disjoint. So the disjoint union of framed surfaces is an addition of the classes. Let $T$ and $T'$ be two framed tori with $q = 1$ on all nonzero classes, and join them to a surface $S$ of genus $2$ with the basis $e, f, e', f'$. For $x = e + e'$ we have $q(x) = 1 + 1 + 0 = 0$. Do the surgery (c) on a circle $C$ in the class $x$. Let $y = f + f'$. Then $q(y) = 0$ and $x \cdot y = 1 + 1 = 0$. So we can represent $y$ by circles that are disjoint from $C$. If they meet $C$, take two crossings that are neighbours on $C$, cut there, and join along the two sides of the arc of $C$ between them. The same is true for $e$, since $x \cdot e = 0$. These circles lie in the new torus $S'$ too, with the same frames. There $e \cdot y = 1$, so $y$ is not $0$ in $S'$, and $q(y) = 0$. By the reduction $S'$ is cobordant to $\emptyset$. So $[T] + [T'] = 0$ for all such $T$ and $T'$. With $T' = T$ this says $2[T] = 0$. Hence $[T'] = [T'] + 2[T] = [T]$. So there are at most two elements.

(e) Let $(W, w)$ be a framed cobordism from $S$ to $S'$. By @cor:mrse-cobordism there is a Morse function $h \colon W \to [0, 1]$ with $S = h^{-1}(0)$ and $S' = h^{-1}(1)$, and with one critical point on each critical level. For a level $c$ that is not critical let $N_c = h^{-1}(c)$ with the normal field $o$ in the direction of growing $h$, and let $q_c = q_{N_c}$ as at the beginning. Between two critical levels the surfaces and circles move without a jump, so the Arf invariant of $q_c$ does not change. Now let $c$ pass one critical level, from $N$ to $N'$.

*Index 0 or 3.* A small sphere appears or disappears. This does not change $H_1$ and $q$.

*Index 1.* Two discs of $N$ are replaced by a tube. The circles outside the discs pass the level without a jump, so $q$ does not change on them. If the discs lie in different components, the old basis circles are a basis of $H_1(N'; \mathbb{Z}/2)$ too. So the invariant is the same. If they lie in the same component, there are two more basis elements. One is the circle $e$ around the tube. We can move it down to the boundary of one of the two discs in $N$, so $q(e) = 0$ by (a). The other one is a class $f$ that passes through the tube once, so $e \cdot f = 1$. Add old basis elements to $f$ so that $f$ is orthogonal to all of them. The new sum of the exercise has one more term $q(e)q(f) = 0$. So the Arf invariant is the same.

*Index 2.* Read the step in the other direction, with $-h$. Then it has index $1$. The field $o$ becomes $-o$. If we also replace $\nu$ by $-\nu$, the frames change by a constant rotation, so $q$ is the same.

So $S$ and $S'$ have the same Arf invariant.

(f) In $\mathbb{R}^3$ let $U$ be the round circle with a frame $u$ of two vectors that makes one more turn than $u_0$. Then $\delta(U, u) = 1$, so $\delta_1 = 0$: the loop $(u, \tau)$ in $SO(3)$ is trivial. In $\mathbb{R}^3 \times \mathbb{R}^3 = \mathbb{R}^6$ take the torus $S = U \times U$ with the frame of the four vectors $u$ of both factors. So $n = 4$. For $n > 4$ add $n - 4$ constant vectors. The circle $e = U \times \{x\}$ has the normal vector $\nu = \tau(x)$ of the second factor. Along $e$ the vectors of the second factor are constant. So the loop $(v, \nu, \tau)$ is the image of $(u, \tau)$ up to a constant rotation, and it is trivial. Hence $q(e) = 0 + 1 = 1$. In the same way $q(f) = 1$ for $f = \{x\} \times U$, and $e \cdot f = 1$. The Arf invariant is $q(e)q(f) = 1$.

By (e) this torus is not cobordant to $\emptyset$. So by (d) there are exactly two classes. The Arf invariant is additive for disjoint unions, and it gives $\pi_{n+2}(S^n) \cong \mathbb{Z}/2$ for $n \geq 4$.
:::

::: solution exr:cobd-even
The program is the test `TestEven` in `examples/G9/cobordism/`.

(a) With at most two summands $\pm E_8$ and one to three copies of the last form, the 1000 matrices have these signatures.

| signature | $-16$ | $-8$ | $0$ | $8$ | $16$ |
|---|---|---|---|---|---|
| number of forms | 77 | 175 | 496 | 170 | 82 |

So the only remainder modulo $8$ is $0$. We know the answer for these forms. A slide does not change the signature, and the signature of the sum is $8$ times the number of copies of $E_8$ minus $8$ times the number of copies of $-E_8$. So the computation tests @alg:cobd-signature. A theorem of arithmetic says that $8$ divides the signature of *each* form with integer entries, even diagonal and determinant $\pm 1$. The experiment does not prove it.

(b) For sums of one to nine copies of $(\pm 1)$ all eight remainders occur in 1000 forms.

| remainder modulo $8$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| number of forms | 173 | 187 | 83 | 98 | 71 | 79 | 110 | 199 |

The difference is the diagonal. These forms have determinant $\pm 1$ too, but they have a vector $x$ with $Q(x, x)$ odd. No change of the basis removes it.
:::

::: solution exr:cobd-lean
A subspace on which $Q(x, x) \neq 0$ for all $x \neq 0$ meets $L$ in $0$ only. So its dimension is at most $2r - r = r$. This holds for $P$ and for $N$, and the two dimensions have the sum $2r$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

theorem half_isotropic {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (B : LinearMap.BilinForm ℝ V)
    (L P N : Submodule ℝ V) (hL : ∀ x ∈ L, ∀ y ∈ L, B x y = 0)
    (hdim : 2 * finrank ℝ L = finrank ℝ V)
    (hP : ∀ x ∈ P, x ≠ 0 → 0 < B x x) (hN : ∀ x ∈ N, x ≠ 0 → B x x < 0)
    (h : IsCompl P N) : finrank ℝ P = finrank ℝ N := by
  have small : ∀ Q : Submodule ℝ V, (∀ x ∈ Q, x ≠ 0 → B x x ≠ 0) →
      finrank ℝ L + finrank ℝ Q ≤ finrank ℝ V := by
    intro Q hQ
    have hd : Disjoint L Q := by
      rw [Submodule.disjoint_def]
      intro x hx hy
      by_contra h0
      exact hQ x hy h0 (hL x hx x hx)
    exact Submodule.finrank_add_finrank_le_of_disjoint hd
  have h1 := small P fun x hx h0 => (hP x hx h0).ne'
  have h2 := small N fun x hx h0 => (hN x hx h0).ne
  have h3 := Submodule.finrank_add_eq_of_isCompl h
  omega
```

The symmetry is not used here. We need it one step earlier: a symmetric form has a basis in which it is diagonal, and this basis gives $P$ and $N$.
:::
