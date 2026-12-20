---
title: Torsion over the complex numbers
---

On the torus a point of order dividing $n$ is a $z$ with $nz \in \Lambda$. This gives $E[n]$ over $\mathbb{C}$, the roots of the division polynomials, and a Galois action.

## The group E[n]

::: theorem thm:ctor-torsion (Torsion over the complex numbers)
Let $E$ be an elliptic curve over $\mathbb{C}$ with lattice $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$, and let $n \geq 1$. Then $\psi$ maps $\tfrac1n\Lambda/\Lambda$ onto $E[n]$, and
$$ E[n] \cong \mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z} , $$
with the basis $P_1 = \psi(\omega_1/n)$, $P_2 = \psi(\omega_2/n)$.
:::

::: proof
Since $\psi$ is an isomorphism of groups, $\psi(z) \in E[n]$ exactly when $z \in \tfrac1n\Lambda$. The point $(a\omega_1 + b\omega_2)/n$ lies in $\Lambda$ exactly when $n \mid a$ and $n \mid b$. So $(a, b) \mapsto aP_1 + bP_2$ is an isomorphism from $(\mathbb{Z}/n\mathbb{Z})^2$ onto $E[n]$.
:::

By @thm:ctor-j-agree this holds for every curve over $\mathbb{C}$ (@fig:ctor-torsion).

::: figure fig:ctor-torsion {fig=t4-ctor-torsion width=0.9}
The nine points $(a\omega_1 + b\omega_2)/3$, $0 \leq a, b \leq 2$, in the period rectangle of $y^2 + y = x^3 - x$. The three filled points $0$, $\omega_1/3$ and $2\omega_1/3$ give the real points of $E[3]$: $O$ and two points on the branch. The six open points give points with complex coordinates.
:::

## The points of order two

::: proposition prop:ctor-half-periods (The points of order two are the half periods)
Let $E$ be an elliptic curve over $\mathbb{C}$ with lattice $\mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$. Put
$$ e_1 = \wp\big(\tfrac{\omega_1}{2}\big) , \qquad e_2 = \wp\big(\tfrac{\omega_1 + \omega_2}{2}\big) , \qquad e_3 = \wp\big(\tfrac{\omega_2}{2}\big) . $$
The points of order 2 are $\psi$ of the three half periods. The $e_i$ are the distinct roots of $4X^3 - g_2X - g_3$, and the points have $x = e_i - b_2/12$ and $2y + a_1x + a_3 = 0$.
:::

::: proof
By @thm:ctor-torsion, $E[2]$ is $\psi$ of $\tfrac12\Lambda/\Lambda$. At the half periods $\wp' = 0$, and the values of $\wp$ are the roots by @eq:ell-roots. In @eq:ctor-to-lattice, $X = \wp(z)$ and $Y = \wp'(z) = 0$.
:::

These are the names of N5. For a rectangular lattice $e_1 > e_2 > e_3$, the reverse of the order in Chapter 2. For $y^2 + y = x^3 - x$, @eq:ctor-37a gives $X = x$ and the cubic $4X^3 - 4X + 1$, with
$$ e_1 \approx 0.837565 , \qquad e_2 \approx 0.269594 , \qquad e_3 \approx -1.107160 . $$
The points of order 2 are $(e_i, -\tfrac12)$ (@fig:ctor-half-periods). The cubic takes the values $1, 1, -\tfrac12, \tfrac52, \tfrac1{16}, \tfrac{31}{16}$ at $\pm 1, \pm\tfrac12, \pm\tfrac14$, so it has no rational root, and $E(\mathbb{Q})[2] = \{O\}$.

::: figure fig:ctor-half-periods {fig=t4-ctor-half-periods width=0.95}
Left: the period rectangle of $y^2 + y = x^3 - x$ with the half periods $\omega_1/2$, $(\omega_1 + \omega_2)/2$ and $\omega_2/2$, labelled with the values $e_1$, $e_2$, $e_3$ of $\wp$ there. Right: the graph of $4X^3 - 4X + 1$ with its roots $e_3 < e_2 < e_1$, in matching colours.
:::

## The division polynomials on the torus

Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{C}$, so that $X = x$, $Y = 2y$, $g_2 = -4a$ and $g_3 = -4b$. The function $\wp - \wp(w)$ has order 2, so by @thm:ell-zeros-poles its only zeros are $\pm w$. Hence $\wp(z) = \wp(w)$ exactly when $z \equiv \pm w$.

::: proposition prop:ctor-division-product (The division polynomials as products)
Let $E$ be $y^2 = x^3 + ax + b$ over $\mathbb{C}$, and $n \geq 2$. Let $S_n$ be a set of representatives, up to sign, of the classes of $\tfrac1n\Lambda/\Lambda$ outside $\tfrac12\Lambda/\Lambda$. For odd $n$, $\#S_n = (n^2 - 1)/2$ and $\psi_n = n\prod_{z \in S_n}(x - \wp(z))$. For even $n$, $\#S_n = (n^2 - 4)/2$ and $\psi_n = y\,g_n$ with $g_n = n\prod_{z \in S_n}(x - \wp(z))$. The factors are distinct.
:::

::: proof
A class with $z \equiv -z$ lies in $\tfrac12\Lambda$. For odd $n$ only $0$ is such a class, and for even $n$ there are four. So the other classes form $(n^2 - 1)/2$ or $(n^2 - 4)/2$ pairs $\{z, -z\}$, and the $\wp(z)$ with $z \in S_n$ are distinct. For $z \in S_n$, $P = \psi(z) \neq O$ has $\psi_n(P) = 0$ by part 2 of @prop:tors-division-recursion, which Chapter 3 proves only for $n \leq 3$ and cites for larger $n$. For even $n$, $y(P) = \tfrac12\wp'(z) \neq 0$ by @prop:ell-distinct-roots, so $g_n(\wp(z)) = 0$. By part 1 of @prop:tors-division-recursion, $\psi_n$ or $g_n$ has degree $\#S_n$ and leading coefficient $n$, which forces the product.
:::

Take $y^2 = x^3 - x$, with $\psi_3 = 3x^4 - 6x^2 - 1$ from Chapter 3. Its lattice is $\varpi(\mathbb{Z} + \mathbb{Z}i)$ with $\varpi = \pi/M(\sqrt2, 1) \approx 2.622058$ (@sec:ell-integrals). Take $S_3 = \{\varpi/3, i\varpi/3, \varpi(1 + i)/3, \varpi(1 - i)/3\}$. By @eq:ell-scaling, $\wp(iz) = -\wp(z)$, and
$$ \wp(\varpi/3) = \sqrt{1 + 2/\sqrt3} \approx 1.467890 , \qquad \wp(\varpi(1 \pm i)/3) = \mp i\sqrt{2/\sqrt3 - 1} \approx \mp 0.393320\,i , $$
since $x^2 = 1 \pm 2/\sqrt3$ solves $3x^4 - 6x^2 - 1 = 0$. The real root $-\wp(\varpi/3)$ has $x^3 - x < 0$, so only $\wp(\varpi/3)$ gives the two real points of order 3 of Chapter 3.

## The Galois action

For $E$ over $K \subseteq \mathbb{C}$, let $K(E[n])$ be the field generated over $K$ by the coordinates of the points of $E[n]$.

::: proposition prop:ctor-galois-torsion (The Galois action on torsion)
Let $E$ be an elliptic curve over a field $K \subseteq \mathbb{C}$, and $n \geq 2$. Then $K(E[n])/K$ is finite and Galois. Each $\sigma$ in its Galois group acts on $E[n]$ by $\sigma(x, y) = (\sigma(x), \sigma(y))$ as a group automorphism. With a basis $P_1, P_2$, the matrix
$$ \rho_n(\sigma) = \begin{pmatrix} a & b \\ c & d \end{pmatrix} , \qquad \sigma(P_1) = aP_1 + cP_2 , \quad \sigma(P_2) = bP_1 + dP_2 , $$
defines an injective homomorphism $\rho_n \colon \operatorname{Gal}(K(E[n])/K) \to \mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$.
:::

::: proof
The change to a short form $y^2 = f(x)$ is linear over $K$, so we may use it. Let $F = \psi_n$ for odd $n$ and $F = fg_n$ for even $n$. By @prop:ctor-division-product its roots are the $x$-coordinates of $E[n] \setminus \{O\}$. For $n \geq 4$ this rests on the cited part of @prop:tors-division-recursion. Put $G(T) = F(T)\prod_{F(x_0) = 0}(T^2 - f(x_0))$. The product is symmetric in the roots of $F$, so $G \in K[T]$ by @cor:splf-symmetric-roots. Its roots are the coordinates of $E[n]$, so $K(E[n])$ is a splitting field over $K$, and it is Galois by @thm:ftgt-galois-equiv, as $K$ has characteristic 0.

Each $\sigma$ fixes $a$ and $b$, and the formulas of @prop:glaw-formulas have coefficients in $K$. So $\sigma(P + Q) = \sigma(P) + \sigma(Q)$, and $\sigma$ maps $E[n]$ to itself with inverse $\sigma^{-1}$. Then $\rho_n(\sigma\tau) = \rho_n(\sigma)\rho_n(\tau)$. If $\rho_n(\sigma) = 1$, then $\sigma$ fixes the generators of $K(E[n])$, so $\sigma = 1$.
:::

So $[K(E[n]) : K]$ divides $\#\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$, which is $(p^2 - 1)(p^2 - p)$ for a prime $n = p$. For $n = 2$ this is $6$, and $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z}) \cong S_3$ permutes the three points of order 2. Three curves over $\mathbb{Q}$ show the range.

- For $y^2 = x^3 - x$ the roots $0, \pm1$ are rational, and $\rho_2$ is trivial.
- For $y^2 = x^3 - 2$, $\mathbb{Q}(E[2]) = \mathbb{Q}(\sqrt[3]2, e^{2\pi i/3})$ has degree 6 (@prop:ftgt-s3), so $\rho_2$ is onto.
- For $y^2 + y = x^3 - x$, $\mathbb{Q}(E[2])$ is the splitting field of $4x^3 - 4x + 1$, which is irreducible. The discriminant of $x^3 - x + \tfrac14$ is $-4(-1)^3 - 27 \cdot \tfrac1{16} = \tfrac{37}{16}$, not a square. By @thm:cgal-cubic the group is $S_3$, and $\rho_2$ is onto.

::: check chk:ctor-torsion
1. How many points of order exactly 5 does an elliptic curve over $\mathbb{C}$ have?
2. A curve over $\mathbb{Q}$ has a rational point of order 2. Why can the image of $\rho_2$ not be all of $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$?
3. For $y^2 + y = x^3 - x$, the field $\mathbb{Q}(E[2])$ lies in $\mathbb{R}$. What is $\rho_2$ of complex conjugation, restricted to it?
:::
