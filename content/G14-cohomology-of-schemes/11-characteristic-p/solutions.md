---
title: Solutions
---

## Check yourself

::: answer chk:dgen-opening

1. Only $z^4\,dz = d(2z^5)$. The other two forms contain $z^5\,dz$ and $z^2\,dz$, with exponents $\equiv 2$ modulo $3$.
2. The basis is $1, z, \dots, z^{p-1}$. We use $dz, z\,dz, \dots, z^{p-1}\,dz$ for the forms. Since $d(z^m) = m \cdot z^{m-1}\,dz$, the matrix has the entries $1, 2, \dots, p - 1$ above the diagonal and zeros elsewhere. Its rank is $p - 1$.
3. The kernel is $k[z^p, z^{-p}]$. The cokernel is free over this ring with the basis $[z^{p-1}\,dz]$. The class of $\frac{dz}{z} = z^{-p} \cdot z^{p-1}\,dz$ is a basis too.
:::

::: answer chk:dgen-cartier

1. For $p = 5$ only $z^4\,dz$ counts, and the result is $dz'$. For $p = 3$ only $6z^2\,dz = 0$ counts, and the result is $0$.
2. We have $d(u^{-1}\,du) = -u^{-2}\,du \wedge du = 0$. Also $\frac{du}{u} = u^{-p} \cdot u^{p-1}\,du$, so @eq:dgen-cartier-rules gives $C\bigl(\frac{du}{u}\bigr) = u'^{-1}\,du'$.
3. Here $f^{(p-1)/2} = x^3 - x$ has no term $x^2$, so $c = 0$. All $x \in \mathbb{F}_3$ are roots of $f$. This gives three points with $y = 0$ and the point $O$, so $4 \equiv 1$ modulo $3$.
4. In step 4, for étale coordinates. It is also used that $\Omega^i_{B/k} = B \otimes_A \Omega^i_{A/k}$ is free. Steps 1 and 2 work for every scheme over $k$.
:::

::: answer chk:dgen-deligne-illusie

1. Here $P(1, 2) = 1 \cdot 2 + 1 \cdot 4 = 6 = 0$. So the sum is $(3, 3 - 0) = (0, 0)$, and the product is $(2,\ 1 \cdot 2 + 8 \cdot 1) = (2, 1)$. The pairs $(1, 1)$, $(2, 2)$, $(2, 1)$ are $4$, $5$, $2$ modulo $9$. Indeed $4 + 5 = 9$ and $4 \cdot 5 = 20 \equiv 2$.
2. We have $p\tilde{v} = p\tilde{w}$ if and only if $\tilde{v} - \tilde{w} \in p\tilde{\mathcal{O}}$. So the quotient is known only modulo $p$.
3. Here $u_2(z) = z$, so $f_2(dz') = z^{p-1}\,dz + dz$. From $G_2(z^2) = (z^p + pz)^2 = z^{2p} + 2p\,z^{p+1}$ we get $u_2(z^2) = 2z^{p+1}$.
4. In step 2 we divide by $i!$, so $\Phi^i$ exists for $i < p$. In step 4 the sum of these $\Phi^i$ must reach all $i$ with $\Omega^i_{X'} \neq 0$.
:::

::: answer chk:dgen-degeneration

1. After the shrinking the dimensions in @eq:dgen-constant are the same for all points $s$ and for $X$. If the sum formula holds for one fibre, then it holds for $X$.
2. All these numbers are $0$. With $i = 2$ and $\Omega^2_X = \omega_X \cong \mathcal{O}_X$ the theorem gives $h^j(X, \mathcal{L}) = 0$ for $j > 0$. The dual form with $i = 0$ and $j = 1 < 2$ gives $h^1(X, \mathcal{L}^{-1}) = 0$.
3. We have $\Omega^1 = \mathcal{O}(-2)$. For $\mathcal{M} = \mathcal{O}(1)$ the two sides are $2 \leq p + 1$ for $m = 0$, $0 \leq p - 1$ for $m = 1$, and $0 \leq 0$ for $m = 2$. For $\mathcal{M} = \mathcal{O}(-1)$ they are $0 \leq 0$, then $0 \leq p - 1$, and $2 \leq p + 1$ for $m = 2$.
4. The right side of @eq:dgen-power contains the groups $H^0(X, \Omega^m_X \otimes \mathcal{M}^p)$. For $m \leq n$ these are not $0$ for large powers of $\mathcal{L}$, so there is no conclusion.
:::

## Exercises

::: solution exr:dgen-closed-forms

1. The exponents $11$ and $5$ are $\equiv 2$ modulo $3$, and $z^3\,dz = d(z^4)$ because $4 = 1$ in $k$. So $\omega = (z^{11} + 2z^5)\,dz + d(z^4)$ and $C(\omega) = (z'^3 + 2z')\,dz'$.
2. We have $d\omega = 3x^2y^2\,dy \wedge dx + 3x^2y^2\,dx \wedge dy = 0$. By @eq:dgen-cartier-rules $C(y^3 \cdot x^2\,dx) = y'\,dx'$ and $C(x^3 \cdot y^2\,dy) = x'\,dy'$. So $C(\omega) = y'\,dx' + x'\,dy' = d(x'y') \neq 0$, and $\omega$ is not exact. With $h = xy$ we get $h^2\,dh = x^2y^2(y\,dx + x\,dy) = \omega$. This agrees with the rule $C(h^2\,dh) = dh'$.
:::

::: solution exr:dgen-witt-sum

1. For $p = 2$ we have $P(a, c) = ac$. So $(1, 1) + (1, 0) = (0,\ 1 + 0 - 1) = (0, 0)$, and $(1, 1) = -1$ is the number $3$.
2. We have $x^2 = (\alpha^2, 0)$ and $P(\alpha^2, \alpha) = \alpha^3 = 1$. So $x^2 + x = (\alpha^2 + \alpha, -1) = (1, 1)$, and $x^2 + x + 1 = (1, 1) + (1, 0) = 0$ by part 1. In $W_2(\mathbb{F}_4)$ we have $4 = 0$ by @lem:dgen-witt. So $T \mapsto x$ defines a homomorphism from $(\mathbb{Z}/4)[T]/(T^2 + T + 1)$ to $W_2(\mathbb{F}_4)$. Its image $S$ goes onto $\mathbb{F}_4$. For each $a \in \mathbb{F}_4$ the set $S$ contains some $(a, b)$, hence $2(a, b) = (0, a^2)$. These are all pairs $(0, b)$, so the map is onto. Both rings have $16$ elements, so it is bijective.
:::

::: solution exr:dgen-twist

1. The coefficients are replaced by their $p$th powers, so $X' : y^2 = x^3 + t^5x + 1$. For $a \in \mathbb{F}_p$ we have $a^p = a$. Then the equations do not change.
2. The derivatives of $x^2 + xy + y^2 - tz^2$ by $x$ and $y$ are $y$ and $x$. If both are $0$ at a point, then $tz^2 = 0$, so $z = 0$ too. This is no point of $\mathbb{P}^2$, and $X$ is smooth. Let $(x : y : z)$ be a point of $X(k)$. We can take polynomials $x, y, z \in \mathbb{F}_2[t]$ without a common factor. For $t = 0$ we get $x(0)^2 + x(0)y(0) + y(0)^2 = 0$ in $\mathbb{F}_2$. This holds only for $x(0) = y(0) = 0$. So $t$ divides $x$ and $y$, and $t^2$ divides $tz^2$. Then $t$ divides $z$, which is a contradiction. The equation of $X'$ is $x^2 + xy + y^2 = t^2z^2$, and $(t : 0 : 1)$ is a point of $X'(k)$.
:::

::: solution exr:dgen-cartier-map

1. Both sides are additive in $f$, and the coefficients of $f$ go to themselves on both sides. So let $f = z^m$. Then $D^{p-1}(z^m) = m(m - 1) \cdots (m - p + 2)\,z^{m-p+1}$. The product has $p - 1$ consecutive factors. If $m \not\equiv -1$ modulo $p$, one of them is divisible by $p$, and $C(z^m\,dz) = 0$ as well. If $m = pl + p - 1$, the product is $(p - 1)! \equiv -1$ by Wilson's theorem. So $-D^{p-1}(z^m) = z^{pl} = F^\ast(z'^l)$, and $C(z^m\,dz) = z'^l\,dz'$.
2. The polynomial has the degree $8 < 9$, so only the coefficient of $z^4$ counts. The powers of $1 + z + z^2$ have the middle coefficients $1, 1, 3, 7, 19$. So the result is $19\,dz' = 4\,dz'$.
3. By @eq:dgen-cartier-rules $C(h^{p-1}\,dh) = dh' = g\,dz'$ with $F^\ast g = D(h)^p$. Indeed for $h = \sum_m b_mz^m$ we have $dh' = \sum_m mb_m^p\,z'^{m-1}\,dz'$, and $m = m^p$ in $k$. So $F^\ast g = \sum_m (mb_mz^{m-1})^p = D(h)^p$. Now use part 1. For $p = 2$ the product rule gives $D(h\,D(h)) = D(h)^2 + h\,D^2(h)$. Here $D^2(z^m) = m(m - 1)z^{m-2} = 0$, and $D(h)^2 = -D(h)^2$.
:::

::: solution exr:dgen-supersingular

1. All exponents in $(x^3 + 1)^{(p-1)/2}$ are divisible by $3$, and $p - 1 \equiv 1$ modulo $3$. So $c = 0$. Since $3$ and $p - 1$ have no common factor, $x \mapsto x^3$ is a bijection of $\mathbb{F}_p$. So for each $y \in \mathbb{F}_p$ there is exactly one $x$ with $x^3 = y^2 - 1$. This gives $p$ points and the point $O$.
2. We have $\frac{dx}{y} = \frac{y^4\,dx}{y^5} = y^{-5}(x^6 + 2x^3 + 1)\,dx$ and $d(y^{-5}) = 0$. So we integrate the polynomial: $g = y^{-5}(3x^7 + 3x^4 + x)$. Indeed $7 \cdot 3 = 21 = 1$ and $4 \cdot 3 = 12 = 2$ modulo $5$.
3. The curve $E$ has a lift by @exr:dgen-lift-affine, and $1 < p$. So @thm:dgen-deligne-illusie applies. The map $F^\ast$ on forms of degree $1$ is $0$, since $d(y^p) = 0$. So on cohomology it is the composite
   $$ H^1_{\mathrm{dR}}(E'/k) \to H^1(E', \mathcal{O}_{E'}) \to H^1_{\mathrm{dR}}(E/k) . $$
   The first map is onto, because the spectral sequence of $E'$ degenerates. The second one comes from $\mathcal{O}_{E'} \to F_\ast\Omega^\bullet_E$. This is the map $\Phi^0$, the inclusion of a summand in @eq:dgen-sum-map, so it is injective. Since $h^1(\mathcal{O}_{E'}) = 1$, we get $\dim_k L = 1$.

   The kernel of $H^1_{\mathrm{dR}}(E/k) \to H^1(E, \mathcal{O}_E)$ is $H^0(E, \Omega^1_E)$, of dimension $1$. So $L = H^0(E, \Omega^1_E)$ if and only if the composite $H^1(E', \mathcal{O}) \to H^1(E, \mathcal{O})$ is $0$. It sends the basis $[y'/x']$ to $[(y/x)^p] = c \cdot [y/x]$ by @prop:dgen-hasse.
:::

::: solution exr:dgen-hodge-twist

1. The Hodge numbers are part 3 of @lem:dgen-twist. The total Čech complex of forms of $X'$ is that of $X$, tensored with $k$ along $c \mapsto c^p$. This operation is exact, so it does not change the dimensions of the cohomology.
2. The curve $E'$ has the equation $y^2 = f'(x)$, where $f'$ has the $p$th powers of the coefficients of $f$. The map $a \mapsto a^p$ is a homomorphism, so the coefficient is $c^p$.
3. Let $q = p^2$. The proof of part 3 of @prop:dgen-hasse works for $k$ with $q$ in the place of $p$. The degree of $f^{(q-1)/2}$ is $\frac{3}{2}(q - 1) < 2(q - 1)$. So $\#E(k) \equiv 1 - a$, where $a$ is the coefficient of $x^{q-1}$ in $f^{(q-1)/2}$. Since $\frac{q-1}{2} = \frac{p-1}{2}(1 + p)$, this polynomial is the product of $\sum_l a_lx^l = f^{(p-1)/2}$ and its $p$th power $\sum_m a_m^px^{pm}$. We need $l + pm = p^2 - 1$, so $l \equiv -1$ modulo $p$. From $l \leq \frac{3}{2}(p - 1) < 2p - 1$ we get $l = p - 1$ and $m = p - 1$. So $a = c \cdot c^p$.

   For $p = 5$ and $c = 2$ we have $c^6 = 64 \equiv 4$ and $1 - 4 = -3 \equiv 2$. Also $27 \equiv 2$ modulo $5$.
:::

::: solution exr:dgen-hasse-compute
The functions `Hasse` and `Points` of the package in `examples/G14/cartier` give these numbers.

| $p$ | $3$ | $5$ | $7$ | $11$ | $13$ | $17$ | $19$ | $23$ |
|---|---|---|---|---|---|---|---|---|
| $c$ | $0$ | $2$ | $3$ | $9$ | $9$ | $0$ | $18$ | $19$ |
| $N$ | $4$ | $9$ | $5$ | $14$ | $18$ | $18$ | $21$ | $28$ |

| $p$ | $29$ | $37$ | $41$ | $43$ | $47$ | $53$ | $59$ | $61$ |
|---|---|---|---|---|---|---|---|---|
| $c$ | $23$ | $27$ | $7$ | $10$ | $35$ | $49$ | $56$ | $12$ |
| $N$ | $36$ | $48$ | $35$ | $34$ | $60$ | $58$ | $63$ | $50$ |

| $p$ | $67$ | $71$ | $73$ | $79$ | $83$ | $89$ | $97$ |
|---|---|---|---|---|---|---|---|
| $c$ | $12$ | $13$ | $2$ | $73$ | $77$ | $79$ | $1$ |
| $N$ | $56$ | $59$ | $72$ | $86$ | $90$ | $100$ | $97$ |

So $c = 0$ for $p = 3$ and $p = 17$. By @thm:rrsf-weil-bound $N$ lies in an interval of length $4\sqrt{p}$. For $p > 16$ this is less than $p$, so the interval has at most one number $\equiv 1 - c$ modulo $p$. For $p = 97$ we have $1 - c = 0$ and $|N - 98| \leq 19.7$, so $N = 97$. For $p = 31$ the discriminant $-16 \cdot 31$ is $0$, and the curve is not smooth.
:::

::: solution exr:dgen-lift-affine

1. A point of $X$ has an affine open neighbourhood with a standard smooth ring $B = k[z_1, \dots, z_n]/(g_1, \dots, g_r)$. Lift the coefficients of the $g_\nu$ to $W_2(k)$, and let $\tilde{B}$ be the quotient of $W_2(k)[z_1, \dots, z_n]$ by the new polynomials. The Jacobian minor of @def:smo-smooth is a unit modulo $p$. So it is a unit in $\tilde{B}$, and $\tilde{B}$ is smooth over $W_2(k)$.

   Two lifts of $U = \operatorname{Spec} B$ are affine (@cor:cech-reduced). Let $\tilde{B}_1$, $\tilde{B}_2$ be their rings. The homomorphism $\tilde{B}_1 \to B = \tilde{B}_2/p\tilde{B}_2$ lifts to a homomorphism $\psi : \tilde{B}_1 \to \tilde{B}_2$ over $W_2(k)$. The argument is the first step in the proof of @lem:cohb-affine-deformation, with $W_2(k)$ as the base ring. Modulo $p$ the map $\psi$ is the identity of $B$. By @eq:dgen-divide it is also bijective from $p\tilde{B}_1$ to $p\tilde{B}_2$. So $\psi$ is bijective.

   By @lem:smo-lifts, the maps $\tilde{B} \to \tilde{B}$ over $W_2(k)$ that are the identity modulo $p$ are $\tilde{y} \mapsto \tilde{y} + pD(y)$. Here $D : B \to B$ is a derivation over $k$. The inverse is $1 - pD$.
2. All $\psi$ are the identity modulo $p$ and on $p\mathcal{O}_X$. So $\psi(1 + pD) = (1 + pD)\psi$. We compute $\psi_{\nu\rho}\psi_{\mu\nu}\psi_{\lambda\mu}$ on four sets in two ways. The results are $\psi_{\lambda\rho}(1 + pD_{\lambda\mu\rho} + pD_{\mu\nu\rho})$ and $\psi_{\lambda\rho}(1 + pD_{\lambda\nu\rho} + pD_{\lambda\mu\nu})$. So $D_{\mu\nu\rho} - D_{\lambda\nu\rho} + D_{\lambda\mu\rho} - D_{\lambda\mu\nu} = 0$, and $D$ is a cocycle. By part 1 every other choice of the isomorphisms is $\psi_{\lambda\mu}(1 + pE_{\lambda\mu})$. It adds $\check{d}E$ to $D$. All intersections are affine, since $X$ is separated. So $H^2(X, \mathcal{T}_X)$ is the Čech group (@thm:cech-compare).

   If the class is $0$, we choose the isomorphisms with $D = 0$. Then the $A_\lambda$ glue to a lift of $X$. Conversely let $\tilde{\mathcal{O}}$ be a lift. By part 1 there are isomorphisms $\theta_\lambda$ from $A_\lambda$ to $\tilde{\mathcal{O}}$ on $U_\lambda$. The choice $\psi_{\lambda\mu} = \theta_\mu^{-1}\theta_\lambda$ has $D = 0$.
3. The sheaf $\mathcal{T}_X$ is quasi-coherent. So $H^2(X, \mathcal{T}_X) = 0$ for affine $X$ by @thm:cech-affine, and for a curve by @thm:shfc-vanishing.
:::

::: solution exr:dgen-product-curves

1. Let $\omega_1$, $\omega_2$ be the sheaves of forms on the two curves. The degree of $\omega_1 \otimes \mathcal{L}$ is more than $2g_1 - 2$. So $H^1(C_1, \omega_1 \otimes \mathcal{L}) = 0$ by @cor:rrcv-vanishing, and in the same way $H^1(C_2, \omega_2 \otimes \mathcal{M}) = 0$. We have $\Omega^1_X = (\omega_1 \boxtimes \mathcal{O}) \oplus (\mathcal{O} \boxtimes \omega_2)$ and $\Omega^2_X = \omega_1 \boxtimes \omega_2$ (@prop:smo-sheaf-rules). By @thm:cech-kunneth
   $$ H^2(X, \Omega^1_X \otimes \mathcal{N}) = H^1(\omega_1 \otimes \mathcal{L}) \otimes H^1(\mathcal{M}) \ \oplus\ H^1(\mathcal{L}) \otimes H^1(\omega_2 \otimes \mathcal{M}) = 0 . $$
   Every summand of $H^1(X, \Omega^2_X \otimes \mathcal{N})$ and of $H^2(X, \Omega^2_X \otimes \mathcal{N})$ has a factor $H^1(\omega_1 \otimes \mathcal{L})$ or $H^1(\omega_2 \otimes \mathcal{M})$, so it is $0$. The other groups with $i + j > 2$ are $0$ by dimension.
2. Take $\mathcal{M} = \omega_2$. Its degree is $2g_2 - 2 > 0$, and $H^1(C_2, \omega_2) \neq 0$ by part 2 of @cor:rrcv-vanishing. By part 1 of the same corollary $h^0(\omega_1 \otimes \mathcal{L}) = g_1 - 1 + \deg\mathcal{L} \geq 1$. So the summand $H^0(\omega_1 \otimes \mathcal{L}) \otimes H^1(\omega_2)$ of $H^1(X, \Omega^1_X \otimes \mathcal{N})$ is not $0$.

   The sheaf $\mathcal{N}$ is ample. To see this take closed immersions of $C_1$ and $C_2$ by powers $\mathcal{L}^e$ and $\mathcal{M}^e$ into projective spaces (@prop:rrcv-ample, @thm:lbd-ample). The Segre embedding of the product of these spaces shows that $\mathcal{N}^e$ is very ample. So the vanishing theorem applies to $\mathcal{N}$ for every $k$ of characteristic $0$, and its bound is sharp.
:::

::: solution exr:dgen-obstruction

1. Let $\tilde{y}$ be a section of $A_\mu$, and let $G_\lambda(\tilde{x}) = \tilde{x}^p + pu_\lambda(\tilde{x})$. The map $\psi = \psi_{\lambda\mu}$ is the identity on $pA_\lambda = p\mathcal{O}_X = pA_\mu$. So $\psi G_\lambda\psi^{-1}(\tilde{y}) = \tilde{y}^p + pu_\lambda(\psi^{-1}\tilde{y})$. This is a lift of Frobenius on $A_\mu$, and by @eq:dgen-divided its map is again $f_\lambda$. Part 3 of @lem:dgen-frobenius-lift for the two lifts $\psi G_\lambda\psi^{-1}$ and $G_\mu$ gives a linear map $h_{\lambda\mu}$ with
   $$ p\,h_{\lambda\mu}(dy') = G_\mu(\tilde{y}) - \psi_{\lambda\mu}G_\lambda\psi_{\lambda\mu}^{-1}(\tilde{y}) , \qquad f_\mu - f_\lambda = d \circ h_{\lambda\mu} . $$
2. We conjugate the first formula with $\psi_{\mu\nu}$, which does not change the left side, and add the formula for $h_{\mu\nu}$. On $A_\nu$ we get
   $$ p\,(h_{\lambda\mu} + h_{\mu\nu})(dy') = G_\nu(\tilde{y}) - \psi_{\lambda\nu}(1 + pD)G_\lambda(1 - pD)\psi_{\lambda\nu}^{-1}(\tilde{y}) , \qquad D = D_{\lambda\mu\nu} . $$
   For $\tilde{x}$ in $A_\lambda$ we have $G_\lambda(pD(x)) = pD(x)^p$ and $D(x^p) = 0$. So $(1 + pD)G_\lambda(1 - pD)(\tilde{x}) = G_\lambda(\tilde{x}) - pD(x)^p$. Hence the right side is $p\,h_{\lambda\nu}(dy') + pD(y)^p$.
3. Let $\tilde{\mathcal{O}}$ be a lift of $X$. Take $A_\lambda = \tilde{\mathcal{O}}|_{U_\lambda}$ and all $\psi_{\lambda\mu} = 1$. Then $D = 0$, and $(f_\lambda, h_{\lambda\mu})$ is a splitting.
4. The forms $\hat{f}_\lambda(\omega) - f_\lambda(\omega)$ are closed with the class $0$. So $\hat{f}_\lambda - f_\lambda$ is a linear map from $\Omega^1_{U'_\lambda}$ to the image of $d : F_\ast\mathcal{O} \to F_\ast\Omega^1$. On the affine set $U'_\lambda$ the module of $\Omega^1$ is projective. So there is a linear $g_\lambda$ with $\hat{f}_\lambda - f_\lambda = d \circ g_\lambda$. Put $t_{\lambda\mu} = \hat{h}_{\lambda\mu} - h_{\lambda\mu} - g_\mu + g_\lambda$. Then
   $$ d \circ t_{\lambda\mu} = (\hat{f}_\mu - \hat{f}_\lambda) - (f_\mu - f_\lambda) - (\hat{f}_\mu - f_\mu) + (\hat{f}_\lambda - f_\lambda) = 0 . $$
   By @thm:dgen-cartier for $i = 0$ the kernel of $d$ on $F_\ast\mathcal{O}_X$ is $\mathcal{O}_{X'}$, embedded by $F^\ast$. So $t_{\lambda\mu}$ is a section of $\mathcal{T}_{X'}$. The parts $\hat{h}$ and $g$ cancel in $t_{\lambda\mu} + t_{\mu\nu} - t_{\lambda\nu}$, and by part 2 it sends $dy'$ to $-D_{\lambda\mu\nu}(y)^p = -F^\ast\bigl(D_{\lambda\mu\nu}(y)'\bigr)$.

   Since $k$ is perfect, $W : X' \to X$ is an isomorphism of schemes. So there are derivations $E_{\lambda\mu}$ of $\mathcal{O}_X$ with $t_{\lambda\mu}(dy') = E_{\lambda\mu}(y)'$. They are linear over $k$, because $t_{\lambda\mu}(d(ay)') = a^pt_{\lambda\mu}(dy')$ for $a \in k$. We get $D = -\check{d}E$, and $X$ has a lift by @exr:dgen-lift-affine.

   A splitting for any affine cover restricts to a splitting for a finer one, with $\hat{h}_{\lambda\lambda} = 0$ and $\hat{h}_{\mu\lambda} = -\hat{h}_{\lambda\mu}$. So we may take a cover that has local lifts with lifts of Frobenius.
:::

::: solution exr:dgen-lean
The rule for the derivative of a power gives $d(f^p) = p \cdot f^{p-1}\,df$, and $p$ is $0$ in $B$. The second statement is the product rule.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.CharP.Defs

open KaehlerDifferential

variable (k B : Type*) [CommRing k] [CommRing B] [Algebra k B]

theorem d_pow_char (p : ℕ) [CharP B p] (f : B) : D k B (f ^ p) = 0 := by
  rw [Derivation.leibniz_pow, ← Nat.cast_smul_eq_nsmul B, CharP.cast_eq_zero, zero_smul]

theorem d_pow_char_mul (p : ℕ) [CharP B p] (f g : B) :
    D k B (f ^ p * g) = f ^ p • D k B g := by
  rw [Derivation.leibniz, d_pow_char, smul_zero, add_zero]
```
:::
