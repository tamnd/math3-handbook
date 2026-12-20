---
title: Torsion over the complex numbers
---

On the torus a point of order dividing $n$ is a $z$ with $nz \in \Lambda$. This one remark gives the structure of $E[n]$ over $\mathbb{C}$, explains the degrees of the division polynomials of Chapter 3, and sets up the Galois action that later chapters use.

## The group E[n]

::: theorem thm:ctor-torsion (Torsion over the complex numbers)
Let $E$ be an elliptic curve over $\mathbb{C}$ with lattice $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$, and let $n \geq 1$. The map $\psi$ of @thm:ctor-j-agree maps $\tfrac1n\Lambda/\Lambda$ onto $E[n]$, and
$$ E[n] \cong \mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z} . $$
The points $P_1 = \psi(\omega_1/n)$ and $P_2 = \psi(\omega_2/n)$ form a basis: every $P \in E[n]$ is $aP_1 + bP_2$ for exactly one pair $a, b \in \mathbb{Z}/n\mathbb{Z}$.
:::

::: proof
Since $\psi$ is an isomorphism of groups, $\psi(z) \in E[n]$ exactly when $nz \in \Lambda$, that is, when $z \in \tfrac1n\Lambda$. A point $z = (a\omega_1 + b\omega_2)/n$ of $\tfrac1n\Lambda$ with $a, b \in \mathbb{Z}$ lies in $\Lambda$ exactly when $n \mid a$ and $n \mid b$. So $(a, b) \mapsto (a\omega_1 + b\omega_2)/n + \Lambda$ is an isomorphism from $(\mathbb{Z}/n\mathbb{Z})^2$ onto $\tfrac1n\Lambda/\Lambda$. Composed with $\psi$ it sends $(a, b)$ to $aP_1 + bP_2$.
:::

Chapter 3 found $E[n]$ for the lattice curves of N5. With @thm:ctor-j-agree the count $\#E[n] = n^2$ now holds for every elliptic curve over $\mathbb{C}$. @fig:ctor-torsion shows the nine points of $E[3]$ for $y^2 + y = x^3 - x$.

::: figure fig:ctor-torsion {fig=t4-ctor-torsion width=0.9}
The nine points $(a\omega_1 + b\omega_2)/3$ with $0 \leq a, b \leq 2$ in the period rectangle of $y^2 + y = x^3 - x$, the image of $E[3]$ on the torus. The three filled points $0$, $\omega_1/3$ and $2\omega_1/3$ lie on the real axis, and they give the three real points of $E[3]$: $O$ and two points on the branch. The six open points give points with complex coordinates.
:::

Let $K \subseteq \mathbb{C}$ be a field and $E$ an elliptic curve over $K$. The substitution @eq:ctor-to-lattice and $y' = Y/2$ have coefficients in $K$. They take $E$ to the short form $y'^2 = x'^3 - \tfrac14 g_2x' - \tfrac14 g_3$ over $K$. For a short form $y^2 = f(x)$, a point $P \neq O$ of $E[n]$ with $n \geq 2$ has $\psi_n(P) = 0$ by @prop:tors-division-recursion, part 2. So $x(P)$ is a root of $\psi_n$ for odd $n$, or of $f g_n$ for even $n$, and $y(P)^2 = f(x(P))$. Hence the coordinates are algebraic over $K$, and $E[n]$ lies in $E(\overline{K})$, where $\overline{K}$ is the algebraic closure of $K$ in $\mathbb{C}$.

## The points of order two

::: proposition prop:ctor-half-periods (The points of order two are the half periods)
Let $E$ be an elliptic curve over $\mathbb{C}$ with lattice $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$. Put
$$ e_1 = \wp\big(\tfrac{\omega_1}{2}\big) , \qquad e_2 = \wp\big(\tfrac{\omega_1 + \omega_2}{2}\big) , \qquad e_3 = \wp\big(\tfrac{\omega_2}{2}\big) . $$
The three points of order 2 of $E$ are $\psi(\omega_1/2)$, $\psi((\omega_1 + \omega_2)/2)$ and $\psi(\omega_2/2)$. The numbers $e_1, e_2, e_3$ are the three distinct roots of $4X^3 - g_2X - g_3$, and the points of order 2 have $x = e_i - b_2/12$ and $2y + a_1x + a_3 = 0$.
:::

::: proof
By @thm:ctor-torsion, $E[2]$ is $\psi$ of the four classes $0$, $\omega_1/2$, $\omega_2/2$ and $(\omega_1 + \omega_2)/2$ of $\tfrac12\Lambda/\Lambda$. At the three half periods $\wp' = 0$, and by @eq:ell-roots the values of $\wp$ there are the distinct roots of $4X^3 - g_2X - g_3$. The point $\psi(z)$ has $X = \wp(z)$ and $Y = \wp'(z)$ in @eq:ctor-to-lattice, so $x = e_i - b_2/12$ and $2y + a_1x + a_3 = Y = 0$.
:::

We keep the names of N5. For a rectangular lattice, with $\omega_1 > 0$ and $\omega_2 \in i\mathbb{R}$, they give $e_1 > e_2 > e_3$. Chapter 2 numbered the real roots of a cubic the other way round, from left to right.

For $y^2 + y = x^3 - x$ the lattice form @eq:ctor-37a gives the cubic $4X^3 - 4X + 1$, and $X = x$ since $b_2 = 0$. Its roots are
$$ e_1 \approx 0.837565 , \qquad e_2 \approx 0.269594 , \qquad e_3 \approx -1.107160 . $$
The points of order 2 are $(e_i, -\tfrac12)$, since $2y + 1 = 0$ (@fig:ctor-half-periods). The cubic has no rational root: it takes the values $1, 1, -\tfrac12, \tfrac52, \tfrac1{16}, \tfrac{31}{16}$ at the candidates $\pm 1, \pm\tfrac12, \pm\tfrac14$. So $E(\mathbb{Q})[2] = \{O\}$.

::: figure fig:ctor-half-periods {fig=t4-ctor-half-periods width=0.95}
Left: the period rectangle of $y^2 + y = x^3 - x$ with its three half periods $\omega_1/2$, $(\omega_1 + \omega_2)/2$ and $\omega_2/2$ marked. Right: the graph of $4X^3 - 4X + 1$ with its three roots $e_3 < e_2 < e_1$, and an arrow from each half period to the root $\wp$ takes there.
:::

## The division polynomials on the torus

Chapter 3 defined $\psi_n$ for a short form and promised that its roots are distinct. On the torus we can write $\psi_n$ down. Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{C}$. Its lattice form has $X = x$ and $Y = 2y$, so $g_2 = -4a$, $g_3 = -4b$ and $\psi(z) = (\wp(z), \tfrac12\wp'(z))$.

The values of $\wp$ tell classes apart up to sign: $\wp(z) = \wp(w)$ exactly when $z \equiv \pm w \pmod\Lambda$. Indeed, $\wp - \wp(w)$ has order 2, so by @thm:ell-zeros-poles its zeros in a period parallelogram are $w$ and $-w$, and no others.

::: proposition prop:ctor-division-product (The division polynomials as products)
Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{C}$ with lattice $\Lambda$, and let $n \geq 2$.

1. For odd $n$, let $S_n$ be a set of representatives of the nonzero classes of $\tfrac1n\Lambda/\Lambda$ up to sign. Then $S_n$ has $(n^2 - 1)/2$ elements and
$$ \psi_n = n\prod_{z \in S_n}(x - \wp(z)) . $$
2. For even $n$, let $S_n$ be a set of representatives of the classes of $\tfrac1n\Lambda/\Lambda$ outside $\tfrac12\Lambda/\Lambda$, up to sign. Then $S_n$ has $(n^2 - 4)/2$ elements and $\psi_n = y\,g_n(x)$ with
$$ g_n = n\prod_{z \in S_n}(x - \wp(z)) . $$

In both cases the factors are distinct, so $\psi_n$ for odd $n$, and $g_n$ for even $n$, have distinct roots.
:::

::: proof
A class $z$ with $z \equiv -z$ has $2z \in \Lambda$. For odd $n$ none of the $n^2 - 1$ nonzero classes of $\tfrac1n\Lambda/\Lambda$ has this property, since $nz \in \Lambda$ and $2z \in \Lambda$ give $z \in \Lambda$. So they fall into $(n^2 - 1)/2$ pairs $\{z, -z\}$. For even $n$ the same holds for the $n^2 - 4$ classes outside $\tfrac12\Lambda/\Lambda$, which form $(n^2 - 4)/2$ pairs. By the remark above, the values $\wp(z)$ for $z \in S_n$ are distinct.

Let $z \in S_n$ and $P = \psi(z) \in E[n]$, so $P \neq O$. By @prop:tors-division-recursion, part 2, $\psi_n(P) = 0$. For odd $n$, $\psi_n$ is a polynomial in $x$, so $\wp(z) = x(P)$ is a root of it. For even $n$, $z$ is not a half period, so $\wp'(z) \neq 0$ by @prop:ell-distinct-roots. Then $y(P) = \tfrac12\wp'(z) \neq 0$, and $g_n(\wp(z)) = 0$.

So the polynomial $\psi_n$ (odd $n$) or $g_n$ (even $n$) has the $\#S_n$ distinct roots $\wp(z)$. By @prop:tors-division-recursion, part 1, its degree is $(n^2 - 1)/2$ or $(n^2 - 4)/2$, which is $\#S_n$, and its leading coefficient is $n$. A polynomial with leading coefficient $n$ and these roots is $n\prod(x - \wp(z))$.
:::

Take $y^2 = x^3 - x$, with $\psi_3 = 3x^4 - 6x^2 - 1$ as in Chapter 3. Its lattice is the square lattice $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$ with $\varpi = \pi/M(\sqrt2, 1) \approx 2.622058$ (N5, @sec:ell-integrals). We can take $S_3 = \{\varpi/3, \ i\varpi/3, \ \varpi(1 + i)/3, \ \varpi(1 - i)/3\}$. Since $i\Lambda = \Lambda$, @eq:ell-scaling gives $\wp(iz) = i^{-2}\wp(z) = -\wp(z)$. So the four roots come in pairs $\pm x_0$ and $\pm x_1$:
$$ \wp(\varpi/3) = x_0 = \sqrt{1 + 2/\sqrt3} \approx 1.467890 , \qquad \wp(\varpi(1 \pm i)/3) = \mp i\sqrt{2/\sqrt3 - 1} \approx \mp 0.393320\,i . $$
Indeed $x^2 = 1 \pm 2/\sqrt3$ are the roots of $3x^4 - 6x^2 - 1$. The root $-x_0$ is real too, but $f(-x_0) = x_0 - x_0^3 < 0$, so its points have imaginary $y$. Only $x_0$ gives real points, the two real points of order 3 found in Chapter 3.

## The Galois action

Let $K \subseteq \mathbb{C}$ be a field and $E$ an elliptic curve over $K$. Write $K(E[n])$ for the field generated over $K$ by the coordinates of the points of $E[n]$ other than $O$.

::: proposition prop:ctor-galois-torsion (The Galois action on torsion)
Let $E$ be an elliptic curve over a field $K \subseteq \mathbb{C}$, and let $n \geq 2$. Then $K(E[n])$ is a finite Galois extension of $K$. Each $\sigma \in \operatorname{Gal}(K(E[n])/K)$ maps $E[n]$ to itself by $\sigma(x, y) = (\sigma(x), \sigma(y))$ and $\sigma(O) = O$, and this map is a group automorphism. With a basis $P_1, P_2$ of $E[n]$, write
$$ \sigma(P_1) = aP_1 + cP_2 , \qquad \sigma(P_2) = bP_1 + dP_2 , \qquad \rho_n(\sigma) = \begin{pmatrix} a & b \\ c & d \end{pmatrix} . $$
Then $\rho_n$ is an injective homomorphism from $\operatorname{Gal}(K(E[n])/K)$ to $\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$.
:::

::: proof
The changes of coordinates above are linear with coefficients in $K$, so they change neither $K(E[n])$ nor the action. So let $E$ be $y^2 = f(x) = x^3 + ax + b$ with $a, b \in K$.

Galois. Let $F = \psi_n$ for odd $n$ and $F = f g_n$ for even $n$, a polynomial in $K[x]$. By @prop:tors-division-recursion, part 2, and @prop:ctor-division-product, the roots of $F$ are the $x$-coordinates of the points of $E[n]$ other than $O$. Over a root $x_0$ lie the points $(x_0, \pm\sqrt{f(x_0)})$. Put
$$ G(T) = F(T)\prod_{F(x_0) = 0}\big(T^2 - f(x_0)\big) . $$
The product is symmetric in the roots of $F$, so its coefficients lie in $K$ by @cor:splf-symmetric-roots. The roots of $G$ are the coordinates of the points of $E[n]$, so $K(E[n])$ is a splitting field of $G$ over $K$. It is also the splitting field of the product of the distinct irreducible factors of $G$, which is separable since $K$ has characteristic 0. By @thm:ftgt-galois-equiv, $K(E[n])/K$ is Galois.

The action. Let $\sigma \in \operatorname{Gal}(K(E[n])/K)$. It fixes $a$ and $b$, so it maps points of $E$ to points of $E$. The addition formulas of @prop:glaw-formulas are rational expressions with coefficients in $K$, so $\sigma(P + Q) = \sigma(P) + \sigma(Q)$. Hence $n\sigma(P) = \sigma(nP) = O$ for $P \in E[n]$, and $\sigma$ maps $E[n]$ to itself. Its inverse is the map of $\sigma^{-1}$, so it is a group automorphism.

The matrix. The automorphisms of $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$ correspond to the invertible matrices through the basis. The map of $\sigma\tau$ is the map of $\sigma$ after that of $\tau$, so $\rho_n(\sigma\tau) = \rho_n(\sigma)\rho_n(\tau)$. If $\rho_n(\sigma) = 1$, then $\sigma$ fixes every coordinate of every point of $E[n]$. These generate $K(E[n])$, so $\sigma = 1$.
:::

So the Galois group of $K(E[n])/K$ is a subgroup of $\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$, and $[K(E[n]) : K]$ divides $\#\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$. For a prime $n = p$ this order is $(p^2 - 1)(p^2 - p)$. The points of $E(K)[n]$ are those fixed by every $\sigma$, since the fixed field of the Galois group is $K$.

For $n = 2$ the group $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$ has order $(4 - 1)(4 - 2) = 6$. It permutes the three nonzero vectors of $(\mathbb{Z}/2\mathbb{Z})^2$ in all six ways, so it is $S_3$. For a short form, the points of order 2 are $(e, 0)$ with $f(e) = 0$, and $\rho_2$ is the action of $\operatorname{Gal}(f)$ on the three roots. Three curves over $\mathbb{Q}$ show the range.

- For $y^2 = x^3 - x$ the roots $0, \pm 1$ are rational, $\mathbb{Q}(E[2]) = \mathbb{Q}$, and $\rho_2$ is trivial.
- For $y^2 = x^3 - 2$, $\mathbb{Q}(E[2])$ is the splitting field $\mathbb{Q}(\sqrt[3]2, e^{2\pi i/3})$ of $x^3 - 2$, of degree 6 (@prop:ftgt-s3). So $\rho_2$ is onto $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$.
- For $y^2 + y = x^3 - x$ the points of order 2 are $(e_i, -\tfrac12)$, so $\mathbb{Q}(E[2])$ is the splitting field of $4x^3 - 4x + 1$. This cubic has no rational root, so it is irreducible. Its monic form $x^3 - x + \tfrac14$ has discriminant $-4(-1)^3 - 27(\tfrac14)^2 = \tfrac{37}{16}$, not a square in $\mathbb{Q}$. By @thm:cgal-cubic the Galois group is $S_3$, and $\rho_2$ is onto.

For larger $n$ the image of $\rho_n$ is harder to find. For a curve over $\mathbb{Q}$ without complex multiplication it is all of $\mathrm{GL}_2(\mathbb{Z}/p\mathbb{Z})$ for every prime $p$ outside a finite set. This theorem of Serre needs tools beyond this volume, and the notes say more.

::: check chk:ctor-torsion
1. How many points of order exactly 5 does an elliptic curve over $\mathbb{C}$ have?
2. A curve over $\mathbb{Q}$ has a rational point of order 2. Why can the image of $\rho_2$ not be all of $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$?
3. For $y^2 + y = x^3 - x$, the field $\mathbb{Q}(E[2])$ lies in $\mathbb{R}$. What is $\rho_2$ of complex conjugation, restricted to it?
:::
