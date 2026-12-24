---
title: Solutions
---

## Check yourself

::: answer chk:fuch-tilings
1. All three vertices are at infinity, so the area is $\pi$.
2. The $4g$ equal angles add to $2 \pi$, so each is $\frac{\pi}{2g}$. The area is $(4g - 2) \pi - 2 \pi = 2 \pi (2g - 2)$.
3. Its area would be $2 \pi - 4 \cdot \frac{\pi}{2} = 0$.
:::

::: answer chk:fuch-groups
1. The determinant is $1$ and the trace is $3$, so it is hyperbolic. The fixed points satisfy $z^2 - z - 1 = 0$, so they are $\frac{1 \pm \sqrt{5}}{2}$.
2. Only for $\lambda = 1$. Let $T(z) = z + 1$ and $g(z) = \lambda z$. Then $g^n T g^{-n}$ is $z \mapsto z + \lambda^n$. For $\lambda \neq 1$ these maps tend to the identity as $n \to \infty$ or as $n \to - \infty$, and they are not the identity.
3. The maps $z \mapsto z + \frac{1}{n}$ tend to the identity.
:::

::: answer chk:fuch-dirichlet
1. The images of $i$ are $4^n i$. By symmetry in the circle $|z| = 2$, the bisector of $i$ and $4i$ is this circle. So the domain is $\frac{1}{2} \leq |z| \leq 2$.
2. The reflection in the circle is $z \mapsto 1 + \frac{1}{\bar{z} - 1} = \frac{\bar{z}}{\bar{z} - 1}$. It moves $2i$ to $\frac{4 + 2i}{5}$, and this is the image of $2i$ under $z \mapsto \frac{z}{z + 1}$. It is not needed, since $|z - 1| \geq 1$ for all $z \in F$.
3. $S$ gives $- \frac{5}{2 + i} = -2 + i$, and $T^2$ gives $i$.
:::

::: answer chk:fuch-polygon
1. The angles would add to $2 \pi$, and then the area is $0$. For $m = 2$ the angles add to $\pi$, so each is $\frac{\pi}{4}$, and the area is $\pi$.
2. For all $n \geq 3$. The condition is that the area is positive, that is, $\frac{2 \pi}{n} < \frac{5 \pi}{7}$ (@exr:fuch-regular-polygon).
3. $2 \pi (1 - \frac{1}{2} - \frac{1}{4} - \frac{1}{5}) = \frac{\pi}{10}$.
:::

::: answer chk:fuch-area
1. $2 \pi (0 + 1 - \frac{1}{2}) = \pi$. For $(0; m_1, m_2)$ the formula gives $- 2 \pi (\frac{1}{m_1} + \frac{1}{m_2}) < 0$.
2. All powers $\neq 1$ of the automorphism generate the same group, so this group acts without fixed points. The quotient $X \to Y$ is a covering of degree $p$, and @thm:brc-riemann-hurwitz gives $2 = p (2h - 2)$, where $h$ is the genus of $Y$. So $p (h - 1) = 1$, which is impossible.
3. The index is $168$, so the area is $168 \cdot \frac{\pi}{3} = 56 \pi$.
:::

::: answer chk:fuch-quotients
1. $\mu = 14$ and $\nu_\infty = 2$. In $\mathbb{F}_{13}$ we have $5^2 = -1$, and $x^2 - x + 1 = 0$ has the solutions $4$ and $10$. So $\nu_2 = \nu_3 = 2$, and $g = 1 + \frac{7}{6} - \frac{1}{2} - \frac{2}{3} - 1 = 0$.
2. Each point of $\mathbb{Q} \cup \{ \infty \}$ is an image of $\infty$. The width is $1$, since $T \in \Gamma(1)$.
3. The elements $S$ and $ST$ of order $2$ and $3$ act on the $\mu$ cosets $\Gamma M$ from the right. If $S$ or $ST$ fixes $\Gamma M$, then $\Gamma$ contains the elliptic element $M S M^{-1}$ or $M S T M^{-1}$. So all orbits of $S$ have $2$ elements and all orbits of $ST$ have $3$, and $2 \mid \mu$ and $3 \mid \mu$.
:::

::: answer chk:fuch-moduli
1. Yes, since $S$ moves $2i$ to $\frac{i}{2}$.
2. There are $6 \cdot 3 - 6 = 12$ real parameters. The surface is cut along $3 \cdot 3 - 3 = 6$ geodesics into $2 \cdot 3 - 2 = 4$ pairs of pants.
:::

## Exercises

::: solution exr:fuch-types-examples
The map $2z$ is hyperbolic with the fixed points $0$ and $\infty$. The map $z + 1$ is parabolic with the fixed point $\infty$. The map $- \frac{1}{z}$ has the trace $0$, so it is elliptic, with the fixed point $i$. The last map has the determinant $1$ and the trace $2$. It is parabolic, and $z = \frac{z}{3z + 1}$ gives $z^2 = 0$, so its fixed point is $0$.
:::

::: solution exr:fuch-area-examples
By @cor:fuch-polygon-area the areas are $\pi (1 - \frac{1}{2} - \frac{1}{3} - \frac{1}{7}) = \frac{\pi}{42}$, then $4 \pi - 6 \cdot \frac{\pi}{2} = \pi$, and $2 \pi - 0 = 2 \pi$.
:::

::: solution exr:fuch-gamma-zero-two
By @prop:fuch-x011 with $p = 2$ the index is $3$. The rows $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ belong to the representatives $1$, $S$, $ST$. The equation $x^2 + 1 = 0$ has the one solution $1$ in $\mathbb{F}_2$, and $x^2 - x + 1 = 0$ has none. So $\nu_2 = 1$, $\nu_3 = 0$, $\nu_\infty = 2$, and the genus is $1 + \frac{3}{12} - \frac{1}{4} - 0 - 1 = 0$.
:::

::: solution exr:fuch-signature-examples
1. The function $u = x^5$ has the degree $5 \cdot 2 = 10$ and is constant on the orbits of the group. So it is the quotient map to $\mathbb{P}^1$. Over $u = 0$ are the two points $(0, \pm i)$ with $e = 5$, over $u = 1$ the five points $(\zeta^k, 0)$ with $e = 2$, and over $u = \infty$ one point with $e = 10$. By $y^2 = u - 1$ there are no other branch points. So the signature is $(0; 2, 5, 10)$, with the area $2 \pi (1 - \frac{1}{2} - \frac{1}{5} - \frac{1}{10}) = \frac{2 \pi}{5}$. The surface has genus $2$ and the area $4 \pi = 10 \cdot \frac{2 \pi}{5}$.
2. The signature has the area $2 \pi (1 - \frac{1}{2} - \frac{1}{3} - \frac{1}{2d}) = 2 \pi \cdot \frac{d - 3}{6d}$. Its product with $6 d^2$ is $2 \pi d (d - 3)$. The curve has the genus $g = \frac{(d - 1)(d - 2)}{2}$, so $2g - 2 = d (d - 3)$, and the areas agree.
:::

::: solution exr:fuch-abelian
Let $\Gamma \neq 1$ be abelian and $h \neq 1$ in $\Gamma$. The proof of @prop:fuch-hurwitz-area finds all elements that commute with $h$, in the three normal forms.

1. If $h$ is elliptic with the fixed point $p$, then $\Gamma$ fixes $p$. So $\Gamma = \Gamma_p$ is finite and cyclic by @thm:fuch-discrete.
2. If $h(z) = z \pm 1$, then $\Gamma$ consists of translations $z \mapsto z + b$. The numbers $b$ form a discrete subgroup of $\mathbb{R}$, so they are the multiples of one number.
3. If $h(z) = \lambda z$, then $\Gamma$ consists of maps $z \mapsto \mu z$ with $\mu > 0$. The numbers $\log \mu$ form a discrete subgroup of $\mathbb{R}$, and again $\Gamma$ is cyclic.

If the torus were hyperbolic, it would be $H/\Gamma$ with a Fuchsian group $\Gamma \cong \pi_1 \cong \mathbb{Z}^2$ (@thm:unfm-quotients). This group is abelian and not cyclic.
:::

::: solution exr:fuch-reduce-hand
1. $z = \frac{3 + i}{10}$, so $Sz = - \frac{10}{3 + i} = - (3 - i) = - 3 + i$, and $T^3 S z = i$. So
$$ M = T^3 S = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 3 & -1 \\ 1 & 0 \end{pmatrix} . $$
2. The element of order $2$ that fixes $i$ is $S$. So the answer is
$$ M^{-1} S M = \begin{pmatrix} 0 & 1 \\ -1 & 3 \end{pmatrix} \begin{pmatrix} -1 & 0 \\ 3 & -1 \end{pmatrix} = \begin{pmatrix} 3 & -1 \\ 10 & -3 \end{pmatrix} . $$
Its fixed points satisfy $10 z^2 - 6z + 1 = 0$, so $z = \frac{3 \pm i}{10}$.
:::

::: solution exr:fuch-regular-polygon
1. By @cor:fuch-polygon-area the area is $(n - 2) \pi - n \alpha > 0$, so the condition is necessary. A regular polygon with centre $0$ is bounded by $n$ circles with the centres $c \, e^{2 \pi i k/n}$ and the radius $s = \sqrt{c^2 - 1}$. As in @ex:fuch-octagon, $c \sin \frac{\pi}{n} = s \cos \frac{\alpha}{2}$, so
$$ c^2 = \frac{\cos^2 \frac{\alpha}{2}}{\cos^2 \frac{\alpha}{2} - \sin^2 \frac{\pi}{n}} . $$
Let $0 < \alpha < \frac{(n - 2) \pi}{n}$. Then $\frac{\alpha}{2} < \frac{\pi}{2} - \frac{\pi}{n}$, so $\cos \frac{\alpha}{2} > \sin \frac{\pi}{n}$, and the formula gives $c > 1$. Since $c \sin \frac{\pi}{n} < s$, neighbouring circles meet, and they meet at the angle $\alpha$.
2. With $\frac{\alpha}{2} = \frac{\pi}{n}$ we get $c^2 = \cos^2 \frac{\pi}{4g} / \cos \frac{\pi}{2g}$. The area is $(4g - 2) \pi - 2 \pi = 4 \pi (g - 1)$.
:::

::: solution exr:fuch-prime-level
The equation $x^2 + 1 = 0$ has two solutions in $\mathbb{F}_p$ when $p \equiv 1 \bmod 4$ and none otherwise, since $\mathbb{F}_p^*$ is cyclic of order $p - 1$. The solutions of $x^2 - x + 1 = 0$ are the elements of order $6$. There are two when $p \equiv 1 \bmod 3$ and none otherwise. By @prop:fuch-x011 the genus is $\frac{p + 1}{12} - \frac{\nu_2}{4} - \frac{\nu_3}{3}$. This gives
$$ g = k - 1 , \quad k , \quad k , \quad k + 1 \qquad \text{for } r = 1 , \; 5 , \; 7 , \; 11 . $$
So $g = 0$ exactly for $p = 13$, $5$ and $7$. For $p = 11$ we have $k = 0$, $r = 11$ and $g = 1$.
:::

::: solution exr:fuch-level-two
The index of $\Gamma(2)$ in $\operatorname{PSL}(2, \mathbb{Z})$ is the order $6$ of $\operatorname{SL}_2(\mathbb{F}_2)$, since $- I \equiv I \bmod 2$. A matrix in $\Gamma(2)$ has odd $a$ and $d$, so its trace is even. If it is elliptic, the trace is $0$ and $d = - a$, so $a^2 + bc = -1$. But $a^2 \equiv 1$ and $bc \equiv 0 \bmod 4$, a contradiction. So $\nu_2 = \nu_3 = 0$. The group is normal and contains $T^2$ and not $T$. So all cusps have the width $2$, and there are $\frac{6}{2} = 3$. The genus is $1 + \frac{6}{12} - \frac{3}{2} = 0$.

So $X(2) \cong \mathbb{P}^1$ (@prop:unfm-list). After a Möbius map the cusps are $0$, $1$ and $\infty$, and $H/\Gamma(2) \cong \mathbb{C} \setminus \{ 0, 1 \}$. By part 2 of @thm:fuch-discrete $\Gamma(2)$ acts on $H$ by a covering space action. So $H \to H/\Gamma(2)$ is a covering map, and $H$ is simply connected. The proof of @thm:unfm-picard uses such a map.
:::

::: solution exr:fuch-compact-quotient
As in the proof of @thm:fuch-dirichlet, there is a closed disc $K$ in $H$ whose images cover $H$. Assume that there are $z_n \in H$ and $h_n \neq 1$ in $\Gamma$ with $d(z_n, h_n z_n) \to 0$. Choose $g_n$ with $k_n = g_n z_n \in K$, and put $f_n = g_n h_n g_n^{-1}$. Then $d(k_n, f_n k_n) \to 0$. So for large $n$ the point $f_n k_n$ lies in a larger closed disc $K'$, and $f_n K' \cap K' \neq \varnothing$. By @thm:fuch-discrete only finitely many $f_n$ occur. For a subsequence $f_n = f$ is constant and $k_n \to k \in K$. So $fk = k$ and $f \neq 1$, and $f$ is elliptic, as are the $h_n$ of the subsequence.

1. If $\Gamma$ contains a parabolic element, we may assume that it is $h(z) = z \pm 1$. Put $z_n = in$ and $h_n = h$. By @eq:unfm-cosh $\cosh d(z_n, h z_n) = 1 + \frac{1}{2 n^2}$, so the distances tend to $0$. So $h$ would be elliptic, a contradiction.
2. If there is no such $\delta$, there are $z_n$ and $h_n$ as above, and $\Gamma$ has an elliptic element.
:::

::: solution exr:fuch-prove-dirichlet
The set $D_p$ is the intersection of the sets $\{ d(z, p) \leq d(z, gp) \}$ with $gp \neq p$. They are closed and convex by @lem:fuch-bisector. For $z \in H$ let $gp$ be a point of the orbit that is nearest to $z$. It exists, since the orbit has no limit point in $H$. Then $g^{-1} z \in D_p$.

For $g \in \Gamma_p$ we have $g D_p = D_{gp} = D_p$. Let $z$ be an interior point of $D_p$ that also lies in $g D_p$ with $gp \neq p$. Then $d(z, p) \leq d(z, gp)$ and $d(z, gp) \leq d(z, p)$. So $z$ is on the bisector of $p$ and $gp$, and there are points close to $z$ that are nearer to $gp$. They are not in $D_p$, a contradiction.

The group $\Gamma_p$ is generated by a rotation by $\frac{2 \pi}{m}$. Let $W$ be a closed sector with the vertex $p$ and the angle $\frac{2 \pi}{m}$. Then $D_p \cap W$ is a fundamental domain. Its images under $\Gamma_p$ cover $D_p$, so all images cover $H$. If an interior point of $D_p \cap W$ is an interior point of $g(D_p \cap W)$, then $g \in \Gamma_p$, and the interiors of $W$ and $gW$ meet, so $g = 1$.
:::

::: solution exr:fuch-finite-index
1. The quotient $H/\Gamma'$ is compact, since it is covered by the images of finitely many sets $h_i D$, where $D$ is a compact fundamental domain of $\Gamma$. Its signature is $(g')$. By @thm:fuch-area
$$ 2g' - 2 = n \Big( 2h - 2 + \sum_{i=1}^r \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$
2. By part 1 of @thm:fuch-quotient the map $H \to H/\Gamma$ has the ramification index $m_i$ at an elliptic point of order $m_i$, and $H \to H/\Gamma'$ has the index $1$ everywhere. So $\pi \colon H/\Gamma' \to H/\Gamma$ has the index $m_i$ at each point over the $i$th elliptic point. Its degree is $n$, as in the proof of @thm:fuch-genus-formula. So $m_i$ divides $n$, and there are $\frac{n}{m_i}$ such points. @thm:brc-riemann-hurwitz gives
$$ 2g' - 2 = n (2h - 2) + \sum_{i=1}^r \frac{n}{m_i} (m_i - 1) , $$
the same number. If $\Gamma'$ is normal, the group $\Gamma/\Gamma'$ of order $n$ acts on $H/\Gamma'$, and this is @eq:brc-quotient-rh.
:::

::: solution exr:fuch-prime-principal
An elliptic element of $\operatorname{PSL}(2, \mathbb{Z})$ has the trace $0$ or $\pm 1$. A matrix $M \equiv \pm I \bmod p$ has the trace $\pm 2 \bmod p$. Since $p \geq 5$ divides none of $1, 2, 3$, these do not agree, and $\nu_2 = \nu_3 = 0$. The group is normal and contains $T^h$ exactly for $p \mid h$. So all cusps have the width $p$, and $\nu_\infty = \frac{\mu}{p} = \frac{p^2 - 1}{2}$ with $\mu = \frac{p (p^2 - 1)}{2}$ from @ex:fuch-modular-groups. So
$$ g = 1 + \frac{p (p^2 - 1)}{24} - \frac{p^2 - 1}{4} = 1 + \frac{(p^2 - 1)(p - 6)}{24} . $$
The genus is $0$ for $p = 5$, $3$ for $p = 7$ and $26$ for $p = 11$.
:::

::: solution exr:fuch-second-area
1. The signature is $(g; m_1, \dots, m_r)$ with $m_1 \leq \dots \leq m_r$. Put $a = \frac{A}{2 \pi} = 2g - 2 + \sum (1 - \frac{1}{m_i}) > 0$. If $g \geq 1$ or $r \geq 5$, then $a \geq \frac{1}{2}$. Let $g = 0$. If $r = 4$, the $m_i$ are not all $2$, so $a \geq - 2 + \frac{3}{2} + \frac{2}{3} = \frac{1}{6}$. For $r \leq 2$ there is no signature. Let $r = 3$. If $m_1 \geq 3$, they are not all $3$, so $a \geq 1 - \frac{2}{3} - \frac{1}{4} = \frac{1}{12}$. If $m_1 = m_2 = 2$, the number is $- \frac{1}{m_3} < 0$, so this does not occur. If $m_1 = 2$ and $m_2 \geq 5$, then $a \geq 1 - \frac{1}{2} - \frac{2}{5} = \frac{1}{10}$. If $m_1 = 2$ and $m_2 = 4$, then $m_3 \geq 5$ and $a \geq \frac{1}{4} - \frac{1}{5} = \frac{1}{20}$. If $m_1 = 2$ and $m_2 = 3$, then $a = \frac{1}{6} - \frac{1}{m_3}$ and $m_3 \geq 7$. This is $\frac{1}{42}$ for $7$, $\frac{1}{24}$ for $8$, and at least $\frac{1}{18}$ for $m_3 \geq 9$. So the least values are $\frac{1}{42}$ and $\frac{1}{24}$, that is, the areas $\frac{\pi}{21}$ and $\frac{\pi}{12}$, only for $(0; 2, 3, 7)$ and $(0; 2, 3, 8)$. Both occur by @prop:fuch-triangle-groups.
2. In the proof of @prop:fuch-hurwitz-area $\operatorname{Aut}(X) = N/\Gamma$, where $H/N$ is compact. By @thm:fuch-area the area of $N$ is $\frac{4 \pi (g - 1)}{|\operatorname{Aut}(X)|} < \frac{4 \pi (g - 1)}{48 (g - 1)} = \frac{\pi}{12}$. So it is $\frac{\pi}{21}$, and $|\operatorname{Aut}(X)| = 84 (g - 1)$.
:::

::: solution exr:fuch-klein-modular
1. Since $\Gamma(7)$ is normal, each element of $\operatorname{PSL}(2, \mathbb{Z})$ permutes the orbits of $\Gamma(7)$, and this is holomorphic in the charts. So $G$ acts on $X = X(7)$. The action is not trivial, since $X(7) \to X(1)$ has the degree $168$. Since $G$ is simple, only $1$ acts as the identity. Let $X$ be hyperelliptic, with a function $f$ of degree $2$, and let $J \neq 1$ be the automorphism that exchanges the two points of each fibre of $f$. For $h \in \operatorname{Aut}(X)$ the function $f \circ h$ is a Möbius map of $f$ by @prop:acrv-hyperelliptic-canonical. So $h$ permutes the fibres of $f$ and commutes with $J$. If $J \in G$, then $G$ has a centre $\neq 1$ and is not simple. If $J \notin G$, then $G$ and $J$ generate a group of order $336$. This is more than $84 \cdot 2 = 168$. Both are impossible. So $X$ is not hyperelliptic. The group acts on the space $\Omega(X)$ of dimension $3$, and so on the coordinates of the canonical map.
2. We have
$$ B A B^{-1} = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 5 & 0 \\ 0 & 3 \end{pmatrix} = \begin{pmatrix} 15 & 9 \\ 0 & 15 \end{pmatrix} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = A^2 . $$
The same holds for the linear maps. Also $A^7 = 1$, and $3^3 = 27 = -1$, so $B^3 = 1$ in $G$. Since $A \neq 1$ as a linear map and $A^7 = 1$, it is diagonalizable with an eigenvalue $\zeta \neq 1$, $\zeta^7 = 1$. Let $x$ be an eigenvector, $y = Bx$ and $z = By$, so $Bz = x$. From $A^2 B x = B A x = \zeta B x$ we get $A y = \zeta^4 y$, since $A$ is a power of $A^2$, $A = (A^2)^4$. In the same way $A z = \zeta^{16} z = \zeta^2 z$. The three eigenvalues are different, so $x, y, z$ is a basis.
3. For $h \in G$ the form $F \circ h$ vanishes on $X$ too, so $F \circ h = \chi(h) F$ with a homomorphism $\chi \colon G \to \mathbb{C}^*$. Since $G$ is simple and not abelian, $\chi = 1$. So $F$ is invariant under $A$ and $B$. The map $A$ multiplies $x^a y^b z^c$ by $\zeta^{a + 4b + 2c}$. The $15$ monomials of degree $4$ form five orbits under $B$. For the representatives $x^4$, $x^3 y$, $x^3 z$, $x^2 y^2$, $x^2 y z$ the exponent is $4$, $7$, $5$, $10$, $8$, and $B$ multiplies it by a unit modulo $7$. So only $x^3 y$, $y^3 z$, $z^3 x$ are invariant under $A$. By the invariance under $B$ they have the same coefficient. So $F = c \, (x^3 y + y^3 z + z^3 x)$, and $X(7)$ is the Klein quartic.
:::

::: solution exr:fuch-pants
1. Let the geodesic be the imaginary axis and the segment go from $i$ to $e^t i$. The perpendicular at $i$ is the unit circle. The geodesic $L$ is orthogonal to it at the distance $a > 0$ from $i$ to the right. Two different perpendiculars of one geodesic do not meet, since a triangle with two right angles has no positive area. So $L$ does not meet the axis. The inversion $z \mapsto 1/\bar{z}$ keeps $L$, so $L$ has the ends $e^{-r}$ and $e^r$ with some $r > 0$. In the same way $M$ has the ends $e^{t - r'}$ and $e^{t + r'}$. Let $t > t_0 = r + r'$. The map $w(z) = \frac{z - e^r}{z - e^{-r}}$ moves $L$ to the imaginary axis and $M$ to a half circle with ends $0 < u < v$. The circle $|w| = \sqrt{uv}$ is orthogonal to both. It cuts $M$ at a point with the angle $\varphi$ to $\mathbb{R}$, where $\cos \varphi = \frac{2 \sqrt{uv}}{u + v}$. The length of the common perpendicular is
$$ \delta(t) = \int_\varphi^{\pi/2} \frac{d \theta}{\sin \theta} = \operatorname{artanh} \frac{2 \sqrt{uv}}{u + v} . $$
It is continuous in $t$. For $t \to t_0$ we have $u \to 0$, and $v$ has a positive limit, so $\delta \to 0$. For $t \to \infty$ both $u$ and $v$ tend to $1$, so $\delta \to \infty$. So $\delta(t) = c$ for some $t$.

   This common perpendicular $N$ does not meet the other two perpendiculars, since each of them is orthogonal to $L$ or to $M$ as $N$ is, and different from it. One end of $N$ lies between the ends of $M$. So $N$ lies outside of the unit circle, and in the same way inside of $|z| = e^t$. So the six geodesics bound a hexagon with right angles.
2. Take the hexagon and its mirror image, and glue them along the three sides that are not $a, b, c$. At each of the six corners two right angles make a straight angle. So the boundary consists of three closed geodesics with the lengths $2a, 2b, 2c$. Glue two such pairs of pants along curves of the same length. Round each point the pieces form a disc of $H$: two half discs at a side, or four right angles or two right angles and a half disc at a corner. The changes of these charts are isometries of $H$ that preserve the orientation, so they are holomorphic. So the result $X$ is a compact Riemann surface with a metric $m$, which is $m_H$ in the charts. Glue without a twist, so that corners meet corners. There are $6$ vertices, $12$ edges and $4$ faces. So $2 - 2g = -2$ and $g = 2$.

   The metric $m$ is the hyperbolic metric $m_X = \lambda |dz|$ of $X$. Write $m = e^u m_X$. Both have the curvature $-1$, so $\Delta u = \lambda^2 (e^{2u} - 1)$ by @eq:unfm-curvature. At a maximum of $u$ we have $\Delta u \leq 0$, so $u \leq 0$ there, and at a minimum $u \geq 0$. So $u = 0$.
3. Let $X = H/\Gamma$. A closed geodesic of length $l$ of $X$ lifts to a geodesic of $H$, on which some $g \in \Gamma$ acts as a translation by $l$. So $g$ is conjugate to $z \mapsto e^l z$, and $|\operatorname{tr} g| = 2 \cosh \frac{l}{2}$. Since $\Gamma$ is countable, only countably many lengths occur on $X$. Biholomorphic surfaces have the same lengths, by @thm:unfm-quotients. If there were only countably many surfaces of genus $2$ up to biholomorphic maps, only countably many lengths would occur on all of them. But by part 2 each number $2a > 0$ occurs.
:::

::: solution exr:fuch-compute
1. The genus is $0$ for $N = 1$ to $10$, $12$, $13$, $16$, $18$, $25$. It is $1$ for $11$, $14$, $15$, $17$, $19$, $20$, $21$, $24$, $27$, $32$, $36$, $49$. It is $2$ for $22$, $23$, $26$, $28$, $29$, $31$, $37$, $50$. It is $3$ for $30$, $33$, $34$, $35$, $39$, $40$, $41$, $43$, $45$, $48$. It is $4$ for $38$, $44$, $47$, and $5$ for $42$, $46$.
2. The test `TestGenusFormulas` of the package makes this comparison for $N \leq 100$, and all numbers agree. For example, $N = 50 = 2 \cdot 25$ gives $\mu = 50 \cdot \frac{3}{2} \cdot \frac{6}{5} = 90$. The solutions of $x^2 = -1$ are $7$ and $43$, so $\nu_2 = 2$. Modulo $2$ there is no solution of $x^2 - x + 1 = 0$, so $\nu_3 = 0$. The divisors $1, 2, 5, 10, 25, 50$ give $\nu_\infty = 1 + 1 + 4 + 4 + 1 + 1 = 12$. The genus is $1 + \frac{90}{12} - \frac{2}{4} - 6 = 2$.
:::

::: solution exr:fuch-lean
If $|x| \leq \frac{1}{2}$ and $x^2 + y^2 \geq 1$, then $y^2 \geq 1 - x^2 \geq \frac{3}{4}$. The two conditions are the two parts of `ModularGroup.fd`.

```lean
import Mathlib.NumberTheory.Modular

open scoped MatrixGroups
open UpperHalfPlane

example (z : ℍ) : ∃ g : SL(2, ℤ), g • z ∈ ModularGroup.fd := by
  exact ModularGroup.exists_smul_mem_fd z

example (z : ℍ) (hz : z ∈ ModularGroup.fd) : 3 / 4 ≤ z.im ^ 2 := by
  have h1 : 1 ≤ Complex.normSq (z : ℂ) := hz.1
  have h2 : |z.re| ≤ 1 / 2 := hz.2
  have h3 := abs_le.mp h2
  rw [Complex.normSq_apply] at h1
  simp only [UpperHalfPlane.coe_re, UpperHalfPlane.coe_im] at h1
  nlinarith [h3.1, h3.2]
```
:::
