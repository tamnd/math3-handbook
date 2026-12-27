---
title: Linear actions
---

A linear symplectic action has a moment map that is quadratic, and there is one formula for all of them. We compute it for the unitary group, for the torus and for projective space.

::: proposition prop:momt-linear (Linear actions) {lean="none: Mathlib has no moment maps"}
Let the matrix Lie group $G \subseteq \operatorname{Sp}(2n)$ act on $(\mathbb{R}^{2n}, \omega_0)$ by $g \cdot z = gz$. Then
$$ \langle\mu(z), \xi\rangle = \tfrac12\omega_0(\xi z, z) , \qquad \xi \in \mathfrak{g} \subseteq \mathfrak{sp}(2n) , $$ {#eq:momt-linear}
is an equivariant moment map. It is the only one with $\mu(0) = 0$.
:::

::: proof
For matrices $\xi_M(z) = \xi z$. The derivative of $\mu_\xi$ at $z$ in the direction $v$ is $\frac12\omega_0(\xi v, z) + \frac12\omega_0(\xi z, v)$. For $\xi \in \mathfrak{sp}(2n)$ we have $\omega_0(\xi v, z) = -\omega_0(v, \xi z) = \omega_0(\xi z, v)$. So the derivative is $\omega_0(\xi z, v)$, as @eq:momt-moment-map asks. For $g \in G$
$$ \mu_\xi(gz) = \tfrac12\omega_0(\xi gz, gz) = \tfrac12\omega_0(g^{-1}\xi gz, z) = \mu_{\operatorname{Ad}_{g^{-1}}\xi}(z) . $$
Two moment maps on $\mathbb{R}^{2n}$ differ by a constant.
:::

If $G$ acts by a homomorphism $\rho \colon G \to \operatorname{Sp}(2n)$, the same formula holds with $d\rho_e(\xi)$ in the place of $\xi$.

## The unitary group

The group $U(n)$ lies in $\operatorname{Sp}(2n)$ (@prop:slin-unitary). Its Lie algebra $\mathfrak{u}(n)$ is the space of the matrices with $\xi^* = -\xi$. For a [[self-adjoint-operator|Hermitian matrix]] $A$ and $\xi \in \mathfrak{u}(n)$ the number $\operatorname{tr}(A\xi)$ is purely imaginary. We fix the pairing
$$ \langle A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(A\xi) . $$ {#eq:momt-pairing}
If $\langle A, \xi\rangle = 0$ for $\xi = iA$, then $\operatorname{tr}(A^2) = 0$ and $A = 0$. Both spaces have the real dimension $n^2$. So the pairing identifies $\mathfrak{u}(n)^*$ with the space of the Hermitian $n \times n$ matrices. We keep this pairing in the whole chapter. Another factor would change the areas in @sec:momt-unitary-orbits.

::: example ex:momt-unitary (The matrix of a vector)
By @eq:slin-hermitian $\omega_0(v, w)$ is minus the imaginary part of $\sum_j v_j\bar w_j$. For $v = \xi z$ and $w = z$ this sum is the imaginary number $z^*\xi z = \operatorname{tr}(zz^*\xi)$. So $\frac12\omega_0(\xi z, z) = \frac{i}{2}\operatorname{tr}(zz^*\xi)$, and
$$ \mu(z) = zz^* , \qquad (zz^*)_{jk} = z_j\bar z_k , $$ {#eq:momt-unitary}
is the moment map of $U(n)$ on $\mathbb{C}^n$. If $U(n)$ acts on the $n \times k$ matrices $Z$ by $gZ$, add over the $k$ columns: the moment map is $ZZ^*$. The group $U(k)$ acts on the same matrices from the left by $g \cdot Z = Zg^{-1}$, and the field of $\xi$ is $-Z\xi$. Since $\operatorname{tr}(Z\xi Z^*) = \operatorname{tr}(Z^*Z\xi)$, this moment map is $-Z^*Z$. The minus sign comes from $g^{-1}$.
:::

::: example ex:momt-torus (The torus and the orthant)
Let $t \in T^n$ act on $\mathbb{C}^n$ by $(t \cdot z)_j = e^{-2\pi it_j}z_j$. The element $\tau \in \mathbb{R}^n$ of the Lie algebra acts as the diagonal matrix with the entries $-2\pi i\tau_j$. By @eq:momt-unitary $\mu_\tau(z) = \frac{i}{2}\sum_j(-2\pi i\tau_j)\lvert z_j\rvert^2$. So
$$ \mu(z) = \bigl( \pi\lvert z_1\rvert^2, \dots, \pi\lvert z_n\rvert^2 \bigr) . $$ {#eq:momt-torus}
Each component is the area of a disc. The image is the closed orthant of the points $a$ with all $a_j \ge 0$. The preimage of $a$ is the set of the $z$ with $\pi\lvert z_j\rvert^2 = a_j$ for all $j$. It is one orbit, and it is a torus whose dimension is the number of the coordinates $a_j$ that are not $0$.
:::

@fig:momt-orthant shows the case $n = 2$. The torus over a point inside becomes a circle when the point reaches an edge, and it becomes a point at the corner.

::: figure fig:momt-orthant {fig=g16-momt-orthant width=0.9}
(a) The image of $\mathbb{C}^2$ under $\mu(z) = (\pi\lvert z_1\rvert^2, \pi\lvert z_2\rvert^2)$ with three points: one inside, one on an edge, and the corner. (b) The preimages of the three points: a torus, a circle and a single point.
:::

::: example ex:momt-hopf (The Hopf map)
The group $SU(2)$ acts on $\mathbb{C}^2$. Its Lie algebra is the part of $\mathfrak{u}(2)$ with trace $0$. A multiple of $I$ pairs to $0$ with it, so $\mathfrak{su}(2)^*$ is the space of the Hermitian matrices with trace $0$. The moment map is the part of $zz^*$ with trace $0$,
$$ zz^* - \tfrac12\lvert z\rvert^2I = \frac12\begin{pmatrix} \lvert z_1\rvert^2 - \lvert z_2\rvert^2 & 2z_1\bar z_2 \\ 2\bar z_1z_2 & \lvert z_2\rvert^2 - \lvert z_1\rvert^2 \end{pmatrix} . $$ {#eq:momt-hopf}
The entries in the first row are the two parts of the Hopf map $(2z_1\bar z_2, \lvert z_1\rvert^2 - \lvert z_2\rvert^2)$ of @prop:sie-hopf-map, up to the factor $\frac12$. So on the unit sphere $S^3$ the moment map of $SU(2)$ is the Hopf map, up to this factor.
:::

## Projective space

The form $\omega_{\mathrm{FS}}$ on $\mathbb{C}P^n$ comes from $\omega_0$ on the unit sphere of $\mathbb{C}^{n+1}$ (@prop:darb-fubini-study). The moment map comes from there too.

::: proposition prop:momt-projective (The unitary group on projective space) {lean="none: Mathlib has no Fubini-Study form"}
The group $U(n + 1)$ acts on $(\mathbb{C}P^n, \omega_{\mathrm{FS}})$ with the equivariant moment map
$$ \mu([z]) = \frac{zz^*}{\lvert z\rvert^2} . $$ {#eq:momt-projective}
:::

::: proof
Let $\iota \colon S \to \mathbb{C}^{n+1}$ be the inclusion of the unit sphere and $\pi \colon S \to \mathbb{C}P^n$ the projection, so $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$. Unitary maps keep $\omega_{\mathrm{FS}}$. Let $\xi \in \mathfrak{u}(n + 1)$, $F(z) = \frac{i}{2}\operatorname{tr}(zz^*\xi)$ and $f([z]) = F(z)$ for $z \in S$. The function $f$ is well defined and smooth, since $F$ does not change if we multiply $z$ by $e^{it}$. The field $z \mapsto \xi z$ is tangent to $S$, and $d\pi$ takes it to the field $\xi_{\mathbb{C}P^n}$. By @prop:momt-linear $\omega_0(\xi z, \cdot) = dF$, so
$$ \pi^*\bigl( \omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^n}, \cdot) \bigr) = \iota^*\bigl( \omega_0(\xi z, \cdot) \bigr) = d(F \circ \iota) = \pi^*df . $$
The maps $d\pi$ are onto, so $\omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^n}, \cdot) = df$. The map $\mu$ is equivariant because $(gz)(gz)^* = g(zz^*)g^{-1}$, as in @prop:momt-linear.
:::

::: example ex:momt-cpn-simplex (The simplex of projective space)
The diagonal matrices in $U(n + 1)$ are a torus of dimension $n + 1$, but its elements $cI$ act on $\mathbb{C}P^n$ as the identity. We take the torus $T^n$ that turns the last $n$ coordinates, $t \cdot [z_0 : z_1 : \dots : z_n] = [z_0 : e^{-2\pi it_1}z_1 : \dots : e^{-2\pi it_n}z_n]$. As in @ex:momt-torus its moment map is
$$ \mu([z]) = \frac{\pi}{\lvert z\rvert^2}\bigl( \lvert z_1\rvert^2, \dots, \lvert z_n\rvert^2 \bigr) . $$ {#eq:momt-simplex}
The image is the simplex of the points $a$ with $a_j \ge 0$ and $a_1 + \dots + a_n \le \pi$. For $n = 1$ it is the interval $[0, \pi]$, and its length is the area $\pi$ of the line $\mathbb{C}P^1$, as in @ex:momt-sphere.
:::

For $n = 2$ the image is a triangle (@fig:momt-simplex). Its corners are the images of the three fixed points $[1:0:0]$, $[0:1:0]$ and $[0:0:1]$. Its edges are the images of the three lines on which one coordinate is $0$. The area of the triangle is $\frac{\pi^2}{2}$, and this is also the volume of $\mathbb{C}P^2$ (@exr:darb-volume-cpn).

::: figure fig:momt-simplex {fig=g16-momt-simplex width=0.6}
The image of $\mathbb{C}P^2$ under the moment map of $T^2$. Over a point inside lies a torus, over a point of an open edge a circle, and over a corner one fixed point.
:::

::: check chk:momt-linear
1. Let $S^1 = \mathbb{R}/\mathbb{Z}$ act on $\mathbb{C}$ by $t \cdot z = e^{2\pi ikt}z$ with an integer $k$. What is the moment map with $\mu(0) = 0$?
2. Which points of $\mathbb{C}P^2$ lie over the middle point of the edge $a_1 + a_2 = \pi$?
:::
