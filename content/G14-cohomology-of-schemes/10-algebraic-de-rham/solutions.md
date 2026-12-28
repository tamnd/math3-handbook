---
title: Solutions
---

## Check yourself

::: answer chk:adrc-opening

1. Exactly for $b = 0$. Then $-az^{-1}$ is an integral.
2. The function $x^2y$. The form $y\,dx$ is not closed, because $d(y\,dx) = dy \wedge dx \neq 0$, but every $dg$ is closed.
3. The exponents with $m \equiv -1$ modulo $3$ are $-4$, $-1$, $2$, $5$ and $8$.
:::

::: answer chk:adrc-definition

1. Only for $0 \leq m \leq n$. The group is the cohomology of the complex of global forms, and there are no forms of degree above $n$.
2. For $c \in C^{p,q}$ we get $\partial\partial c = ddc + (-1)^p d\check{d}c + (-1)^{p+1}\check{d}dc + \check{d}\check{d}c = 0$. The sign makes the two mixed terms cancel, since $d$ and $\check{d}$ commute.
3. It is the kernel of $d$ on $k[z]$. In characteristic $0$ this is $k$, and in characteristic $\ell$ it is $k[z^\ell]$.
4. Here $q = 1$ and $p' = 1$, so $c \cdot c' = -c \cup c'$.
:::

::: answer chk:adrc-computations

1. By @prop:adrc-homotopy the groups are those of $\mathbb{G}_m$: $k$ for $n = 0$, $k \cdot \bigl[\frac{dz}{z}\bigr]$ for $n = 1$, and $0$ for $n \geq 2$.
2. The rule for $m = 0$ says $\frac{5}{2}x^4\,\omega = dy$, so $x^4\,\omega \sim 0$. For $m = 2$ we get $\frac{9}{2}x^6\,\omega \sim -2x\,\omega$, so $x^6\,\omega \sim -\frac{4}{9}x\,\omega$.
3. It uses only the dimensions of $H^q(\mathbb{P}^n, \Omega^p)$ and exact sequences. Bott's formula for $\Omega^p$ without a twist is the same over every field. There is no integration.
4. The curve is not smooth. The derivative of $y^2 - f$ in the direction of $y$ is $2y = 0$, so the curve is singular over the roots of $f'(x) = x^2 + a$. Over an algebraic closure there is such a root.
:::

::: answer chk:adrc-spectral-sequence

1. Only the row $q = 0$ is nonzero, with the terms $\Omega^p_X(X)$ and $d_1 = d$. So $E_2^{p,0}$ is the cohomology of the complex of global forms, and the sequence stops there. This is @prop:adrc-cech for affine $X$.
2. By symmetry $h^{2,1} = 0$. The arrows $d_1$ from $E_1^{0,1}$ and into $E_1^{2,1}$ are $0$, and so are both $d_2$. The remaining arrows are $E_1^{0,0} \to E_1^{1,0} \to E_1^{2,0}$ and $E_1^{0,2} \to E_1^{1,2} \to E_1^{2,2}$. (The first one is $0$ on the constants, and the last one is $0$ by @lem:adrc-trace-exact.)
3. The dimensions are $1, 0, 22, 0, 1$ with the sum $24$. The other way is $\chi(\mathcal{O}_X) - \chi(\Omega^1_X) + \chi(\Omega^2_X) = 2 + 20 + 2 = 24$.
4. The curve is a scheme over $\mathbb{C}$, and there it has the dimensions $1, 2g', 1$, where $g'$ is its genus over $\mathbb{C}$. Since $\mathbb{C}/\mathbb{R}$ is separable, the forms over $\mathbb{R}$ and over $\mathbb{C}$ are the same. So over $\mathbb{R}$ the dimensions are $2, 4g', 2$, and with $g = h^1(X, \mathcal{O}_X) = 2g'$ they are $2, 2g, 2$.
:::

::: answer chk:adrc-duality

1. The cocycle of $\mathcal{L}^{\otimes \ell}$ has the entries $\frac{d(g_{ij}^\ell)}{g_{ij}^\ell} = \ell\,\frac{dg_{ij}}{g_{ij}} = 0$.
2. By @prop:adrc-kunneth only $h^{p,p}$ is nonzero, with $h^{0,0} = 1$, $h^{1,1} = 2$, $h^{2,2} = 2$, $h^{3,3} = 1$. All odd groups are $0$, and the even ones have the dimensions $1, 2, 2, 1$.
3. For $n = 1$ the section $D$ consists of points and is in general not connected. Also the last step needs $H^{n-1}(D, \omega_D(am)) = 0$ for large $m$, which fails for $n - 1 = 0$.
4. We have $H^0_{\mathrm{dR}} = k$ and $H^2_{\mathrm{dR}} = 0$. So there is no trace, and part 1 fails. The scheme is not projective.
:::

::: answer chk:adrc-comparison

1. By @thm:adrc-gaga both sides are $0$, since $H^1(\mathbb{P}^1, \mathcal{O}) = 0$. So we use Serre's theorem.
2. For $\mathbb{C}$ without $r$ points they are $1, r$, from @eq:adrc-line. For a curve of genus $g$ they are $1, 2g, 1$ by @prop:adrc-curves.
3. On $\mathbb{G}_m$ the map $H^0(X, \mathcal{O}_X) \to H^0(X^{\mathrm{an}}, \mathcal{O}_{X^{\mathrm{an}}})$ is not onto: $e^z$ is not in the image. So the maps on the third terms are no isomorphisms, and the five lemma cannot start.
:::

## Exercises

::: solution exr:adrc-three-points
By @eq:adrc-line a basis is given by $\frac{dz}{z}$, $\frac{dz}{z-1}$ and $\frac{dz}{z+1}$. Partial fractions give
$$ \frac{dz}{z^3 - z} = -\frac{dz}{z} + \frac{1}{2}\,\frac{dz}{z-1} + \frac{1}{2}\,\frac{dz}{z+1} , $$
so the coordinates are $(-1, \frac{1}{2}, \frac{1}{2})$. The second form is $d\bigl(-\frac{1}{2(z^2-1)}\bigr)$, so its class is $0$.
:::

::: solution exr:adrc-quadric
The Hodge numbers of $\mathbb{P}^1$ are $h^{0,0} = h^{1,1} = 1$. By @prop:adrc-kunneth $h^{0,0} = h^{2,2} = 1$ and $h^{1,1} = 2$, and all others are $0$. So the diamond has the rows $1$; $0, 0$; $0, 2, 0$; $0, 0$; $1$. This agrees with the surface of degree $2$ in @ex:adrc-surfaces.

Let $u$ and $v$ be the pullbacks of $c_1(\mathcal{O}(1))$ from the two factors. By @eq:adrc-kunneth and @prop:adrc-chern-powers the classes $1, u, v, uv$ form a basis. The ring is $k[u, v]/(u^2, v^2)$ with $u$, $v$ in degree $2$. Since $\mathcal{O}(a, b) = \operatorname{pr}_1^\ast\mathcal{O}(a) \otimes \operatorname{pr}_2^\ast\mathcal{O}(b)$, we get $c_1(\mathcal{O}(a, b)) = au + bv$.
:::

::: solution exr:adrc-dlog
We have $d(u^{-1}) = -u^{-2}\,du$, so $d(u^{-1}\,du) = -u^{-2}\,du \wedge du = 0$. The rule $\frac{d(uv)}{uv} = \frac{du}{u} + \frac{dv}{v}$ gives the homomorphism. The units of $k[z, z^{-1}]$ are $cz^m$ with $c \in k^\times$ and $m \in \mathbb{Z}$, and they go to $m\bigl[\frac{dz}{z}\bigr]$. The class $\bigl[\frac{dz}{z}\bigr]$ is not $0$ over any field. So the kernel is $k^\times$ in characteristic $0$. In characteristic $\ell$ it consists of all $cz^m$ with $\ell \mid m$.
:::

::: solution exr:adrc-node

1. The ring $B$ has the basis $1, x^i, y^i$ with $i \geq 1$. The module $\Omega_{B/k}$ is generated by $dx$, $dy$ with the relation $x\,dy + y\,dx = 0$. Multiplication with $x$ and with $y$ gives $x^2\,dy = 0$ and $y^2\,dx = 0$. So the elements $x^i\,dx$, $y^i\,dy$ with $i \geq 0$ and $x\,dy = -y\,dx$ generate the space. They are independent, because the relations are spanned by the multiples $x^i(x\,dy + y\,dx)$ and $y^i(x\,dy + y\,dx)$ with $i \geq 0$. So $x\,dy \neq 0$, and $x \cdot x\,dy = 0$ and $y \cdot x\,dy = xy\,dy = 0$.
2. The module $\Omega^2_{B/k}$ is generated by $dx \wedge dy$, with $x\,dx \wedge dy = 0$ and $y\,dx \wedge dy = 0$. So it is $k \cdot dx \wedge dy$. We have $d(x\,dy) = dx \wedge dy$, and $d$ is $0$ on all $x^i\,dx$ and $y^i\,dy$. These forms are the differentials of $\frac{x^{i+1}}{i+1}$ and $\frac{y^{i+1}}{i+1}$. So the cohomology is $k$ in degree $0$ and $0$ in the degrees $1$ and $2$. This is the cohomology of a point, and two crossing lines over $\mathbb{C}$ can be contracted to a point.
3. The quotient has the basis $x\,dy$ and has dimension $1$. On a smooth curve $\Omega^1$ is locally free, so it has no element like $x\,dy$ that is killed by $x$ and $y$. And on a smooth curve $\Omega^2 = 0$, so $H^1$ is the quotient of $\Omega^1$ by the exact forms. Here this quotient is too large, and only the forms of degree $2$ correct it.
:::

::: solution exr:adrc-punctured-plane
Let $U = \{x \neq 0\} \cong \mathbb{G}_m \times \mathbb{A}^1$ and $V = \{y \neq 0\}$. By @prop:adrc-homotopy $U$ has the cohomology $k$, $k \cdot \bigl[\frac{dx}{x}\bigr]$ in the degrees $0$, $1$, and in the same way for $V$. By @prop:adrc-kunneth $U \cap V = \mathbb{G}_m^2$ has the dimensions $1, 2, 1$ with the bases $1$; $\bigl[\frac{dx}{x}\bigr], \bigl[\frac{dy}{y}\bigr]$; $\bigl[\frac{dx}{x} \wedge \frac{dy}{y}\bigr]$. In the Mayer-Vietoris sequence (@prop:adrc-rules) the map in degree $0$ is $k^2 \to k$, onto with the kernel $k$. The map in degree $1$ is an isomorphism. So $H^0_{\mathrm{dR}}(X/k) = k$, $H^1 = H^2 = 0$ and $H^3_{\mathrm{dR}}(X/k) \cong H^2_{\mathrm{dR}}(U \cap V/k) = k$.

A basis is the form $\frac{dx \wedge dy}{xy}$ on $U \cap V$, as a cochain in $C^{2,1}$. If $X$ were affine, all groups above degree $2$ would vanish. The numbers $1, 0, 0, 1$ are the Betti numbers of the sphere $S^3$.
:::

::: solution exr:adrc-residue-sequence

1. Let $\mathcal{A}_m$ be the complex $\mathcal{O}_X(mD) \to \Omega^1_X((m+1)D)$, so that $\mathcal{A}_0$ is the complex $\mathcal{O}_X \to \Omega^1_X(\log D)$. For $m \geq 1$ the quotient $\mathcal{A}_m/\mathcal{A}_{m-1}$ is at each $P_i$ the map from $k \cdot t^{-m}$ to $k \cdot t^{-m-1}\,dt$ with $t^{-m} \mapsto -mt^{-m-1}\,dt$. It is an isomorphism in characteristic $0$. So the quotient is acyclic, and $\mathcal{A}_{m-1} \to \mathcal{A}_m$ is a quasi-isomorphism. The complex $j_\ast\mathcal{O}_U \to j_\ast\Omega^1_U$ is the union of all $\mathcal{A}_m$, so $\mathcal{A}_0$ is quasi-isomorphic to it. For a finite affine cover $(U_i)$ of $X$ the sets $U_i \cap U$ are affine and cover $U$. The Čech complex of $j_\ast\Omega^\bullet_U$ for $(U_i)$ is the one of $\Omega^\bullet_U$ for $(U_i \cap U)$. So the hypercohomology is $H^n_{\mathrm{dR}}(U/k)$ by @prop:adrc-cech.
2. The residue gives $0 \to \Omega^\bullet_X \to \mathcal{A}_0 \to \bigoplus_i k_{P_i}[-1] \to 0$, where $k_{P_i}$ is a skyscraper sheaf. Its long exact sequence is
   $$ 0 \to H^1_{\mathrm{dR}}(X/k) \to H^1_{\mathrm{dR}}(U/k) \to k^r \to H^2_{\mathrm{dR}}(X/k) \to H^2_{\mathrm{dR}}(U/k) \to 0 . $$
   The first map is injective because $H^0$ of the third term is $0$. The last group is a quotient of $H^1(X, \Omega^1_X(D))$, since $H^2(X, \mathcal{O}_X) = 0$. By @lem:adrc-cup-duality $H^1(X, \Omega^1_X(D))$ is dual to $H^0(X, \mathcal{O}_X(-D)) = 0$. By @prop:adrc-curves $H^2_{\mathrm{dR}}(X/k) \cong k$. So $\dim_k H^1_{\mathrm{dR}}(U/k) = 2g + r - 1$. For $\mathbb{A}^1$ without $r - 1$ points, that is $\mathbb{P}^1$ without $r$ points, this is $r - 1$ as in @ex:adrc-line. For the curve $y^2 = x^5 + 1$ with $g = 2$ and $r = 1$ it is $4$ as in @ex:adrc-genus-two.
:::

::: solution exr:adrc-chern-line
The basis of $\mathcal{O}(m)$ on $U_i$ is $x_i^m$. So $g_{01} = z^m$, and the cochain is $m\,\frac{dz}{z}$ on $U_0 \cap U_1$. For $\Omega^1$ we have $dw = -z^{-2}\,dz$, so $g_{01} = -z^{-2}$ and $\frac{dg_{01}}{g_{01}} = -2\,\frac{dz}{z}$. This is the cochain of $\mathcal{O}(-2)$, as it must be, because $\Omega^1_{\mathbb{P}^1} \cong \mathcal{O}(-2)$. By @ex:adrc-projective-line the class of $\frac{dz}{z}$ is a basis of $H^2_{\mathrm{dR}}(\mathbb{P}^1/k)$. So in characteristic $0$ the class $c_1$ knows the degree $m$, and in characteristic $\ell$ it knows $m$ modulo $\ell$.
:::

::: solution exr:adrc-two-quadrics

1. We have $\chi(\Omega^1_X) = h^{1,0} - h^{1,1} + h^{1,2}$, and $h^{1,2} = h^{1,0}$ by @cor:sdua-hodge-symmetry.
2. By @thm:cpsp-intersection $H^1(X, \mathcal{O}_X(m)) = 0$ for all $m$, and $h^{0,0} = 1$. The resolution $0 \to \mathcal{O}(m-4) \to \mathcal{O}(m-2)^2 \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0$ gives
   $$ \chi(\mathcal{O}_X(m)) = \binom{m+4}{4} - 2\binom{m+2}{4} + \binom{m}{4} , $$
   where the binomials are polynomials in $m$. So $\chi(\mathcal{O}_X) = 1$, $\chi(\mathcal{O}_X(-1)) = 1$ and $\chi(\mathcal{O}_X(-2)) = 5$. From $h^{0,1} = 0$ we get $h^{0,2} = 0$. The conormal sheaf is $\mathcal{O}_X(-2)^2$, so we have
   $$ 0 \to \mathcal{O}_X(-2)^2 \to \Omega^1_{\mathbb{P}^4}|_X \to \Omega^1_X \to 0 , \qquad 0 \to \Omega^1_{\mathbb{P}^4}|_X \to \mathcal{O}_X(-1)^5 \to \mathcal{O}_X \to 0 . $$
   The resolution also gives $H^0(X, \mathcal{O}_X(-1)) = 0$. As in @ex:adrc-surfaces $h^{1,0} = 0$. Moreover $\chi(\Omega^1_X) = 5 \cdot 1 - 1 - 2 \cdot 5 = -6$. So $h^{1,1} = 6$. All terms of odd total degree are $0$, so the spectral sequence degenerates at $E_1$. The dimensions are $1, 0, 6, 0, 1$.
:::

::: solution exr:adrc-gysin
Part 1 of @exr:adrc-residue-sequence did not use that $X$ is projective. So the residue sequence $0 \to \Omega^\bullet_X \to \mathcal{A}_0 \to k_P[-1] \to 0$ gives a long exact sequence with $H^n(X, k_P[-1]) = H^{n-1}(P, k) = H^{n-1}_{\mathrm{dR}}(P/k)$, and $\gamma$ is the connecting map.

Take a finite affine cover of $X$ in which exactly one set $V$ contains $P$ and $P$ has an equation $t$ on $V$. Let $c$ be the cochain with $\frac{dt}{t}$ on $V$ and $0$ on the other sets. Its residue is $1$. It has the degree $p = 1$ and $dc = 0$, so $\partial c = -\check{d}c$ by @eq:adrc-total. This cocycle represents $\gamma(1)$. Its value on $U_i \cap U_j$ is $-(c_j - c_i)$.

The sheaf $\mathcal{O}_X(P)$ has the basis $e = t^{-1}$ on $V$ and $e = 1$ on the other sets. So $\frac{de_i}{e_i} = -c_i$ for all $i$. From $g_{ij} = e_j/e_i$ we get $\frac{dg_{ij}}{g_{ij}} = -(c_j - c_i)$. The two cocycles are equal, so $\gamma(1) = c_1(\mathcal{O}_X(P))$.

Let $X$ be projective and geometrically connected. By the solution of @exr:adrc-residue-sequence for $r = 1$ we have $H^2_{\mathrm{dR}}(U/k) = 0$. So $\gamma$ maps $k$ onto $H^2_{\mathrm{dR}}(X/k) \cong k$, and $\gamma(1) \neq 0$.
:::

::: solution exr:adrc-abelian-surface
Both curves have the Hodge numbers $h^{0,0} = h^{1,0} = h^{0,1} = h^{1,1} = 1$. By @prop:adrc-kunneth the diamond has the rows $1$; $2, 2$; $1, 4, 1$; $2, 2$; $1$. The de Rham numbers of a curve are $1, 2, 1$, and the products give $1, 4, 6, 4, 1$. These are the sums of the rows.

Let $V$ and $V'$ be the pullbacks of $H^1_{\mathrm{dR}}(E/k)$ and $H^1_{\mathrm{dR}}(E'/k)$. By @eq:adrc-kunneth $H^1_{\mathrm{dR}}(X/k) = V \oplus V'$. The product of two classes of degree $1$ is antisymmetric, and $2 \neq 0$, so all squares are $0$ and the product is defined on $\Lambda^2(V \oplus V') = \Lambda^2V \oplus (V \otimes V') \oplus \Lambda^2V'$. The part $V \otimes V'$ goes isomorphically to $H^1 \otimes H^1$ in @eq:adrc-kunneth. By @ex:adrc-elliptic-pairing the product $[\omega][\eta]$ is a basis of $H^2_{\mathrm{dR}}(E/k)$. So $\Lambda^2V$ goes isomorphically to $H^2 \otimes H^0$, and $\Lambda^2V'$ to $H^0 \otimes H^2$. The three images together are $H^2_{\mathrm{dR}}(X/k)$.
:::

::: solution exr:adrc-pole-order

1. Put $\omega = dx/y$. As in @ex:adrc-genus-two $\omega$ generates the forms on $U$, so every form is $(P(x) + Q(x)y)\,\omega$, and $Q(x)y\,\omega = Q(x)\,dx$ is exact. We have
   $$ d(x^my) = \Bigl(mx^{m-1}f + \frac{1}{2}x^mf'\Bigr)\omega . $$
   If $f$ has the leading coefficient $c$, then the bracket has the leading term $c\bigl(m + g + \frac{1}{2}\bigr)x^{m+2g}$. The factor is not $0$. So we can remove all powers $x^n$ with $n \geq 2g$, and no nonzero $P$ of degree below $2g$ gives an exact form. At $O$ the form $dx$ has a pole of order $3$. So $\omega$ has order $2g - 2$ there, and $x^i\omega$ has order $2g - 2 - 2i$.
2. The orders of $x^j\omega$ are even and those of $x^jy\,\omega$ are odd, and all of them are different. So a form has a pole of order at most $m$ exactly if each of its terms has one. For $x^j\omega$ this means $2j \leq m + 2g - 2$. Hence $\dim_k P_m = \min(g + \lfloor m/2 \rfloor, 2g)$. The space $P_0$ has the basis $x^j\omega$ with $j < g$. These forms are regular on $X$, so $P_0$ is the image of $H^0(X, \Omega^1_X)$, which is $F^1H^1_{\mathrm{dR}}(X/k)$.
3. By @eq:adrc-reduction $x^{m+4}\omega \sim -\frac{2m}{2m+5}x^{m-1}\omega$. For $m = 4$ we get $x^8\omega \sim -\frac{8}{13}x^3\omega$. For $m = 5$ we get $x^9\omega \sim -\frac{2}{3}x^4\omega \sim 0$. For $m = 9$ we get $x^{13}\omega \sim -\frac{18}{23}x^8\omega \sim \frac{144}{299}x^3\omega$.
4. The polynomial $f$ is irreducible modulo $2$, so it has no multiple root. Here $x^{m+6}\omega \sim \frac{1}{2m+7}\bigl((2m+1)x^m - 2mx^{m-1}\bigr)\omega$. So each step from $x^n$ divides by $2n - 5$. The program gives
   $$ x^6\omega \sim \tfrac{1}{7}\omega , \quad x^7\omega \sim \tfrac{1}{9}(3x - 2)\,\omega , \quad \dots , \quad x^{12}\omega \sim \tfrac{1}{19}\bigl(\tfrac{13}{7} - 12x^5\bigr)\omega . $$
   The primes are divisors of the numbers $2j - 5$ with $6 \leq j \leq n$. The prime $2$ never occurs.
:::

::: solution exr:adrc-periods
The exercise is ours. The steps follow the usual proof of Riemann's bilinear relations.

1. The form $\alpha - \alpha_1\,dt_1 - \alpha_2\,dt_2$ is closed, and its integrals over $\gamma_1$ and $\gamma_2$ are $0$. So its integral along paths from a fixed point defines a function, and the form is exact. By Stokes' theorem an exact form times a closed form has the integral $0$. So we can replace $\alpha$ by $\alpha_1\,dt_1 + \alpha_2\,dt_2$ and $\beta$ in the same way. Then $\alpha \wedge \beta = (\alpha_1\beta_2 - \alpha_2\beta_1)\,dt_1 \wedge dt_2$, and the integral of $dt_1 \wedge dt_2$ is $1$.
2. Put $h = -2x^2/y$, so that $\tilde{\eta} = x\omega + d(\rho h)$. Away from the disc this is $x\omega$. Where $\rho = 1$ it is $x\omega + dh = -(2aw^2 + 3bwv)\,\omega$, which is regular at $O$ by @eq:adrc-second-kind. In between it is smooth, since $O$ is the only pole of $x\omega$ and of $h$ in the disc. It is closed, and on $\gamma_1$, $\gamma_2$ it equals $x\omega$. The cocycle $[\eta]$ consists of the two holomorphic forms and of the function $h$ between them. The function $\rho$ glues them to one smooth form.
3. By part 1 the integral is $\omega_1\eta_2 - \omega_2\eta_1$. Outside the disc $\omega \wedge x\omega = 0$. Let $\Delta'$ be a small disc around $O$ where $\rho = 1$. There $\omega \wedge \tilde{\eta} = 0$ too, because both forms are multiples of $dw$. On the ring between, $\omega \wedge \tilde{\eta} = \omega \wedge d(\rho h) = -d(\rho h\omega)$. On the outer circle $\rho = 0$. So Stokes' theorem gives
   $$ \int \omega \wedge \tilde{\eta} = \oint_{\partial\Delta'} h\omega = 2\pi i\,\operatorname{res}_O(h\omega) = 2\pi i \cdot 4 = 8\pi i , $$
   since $h\omega = (-2w^{-1} + \cdots)(-2 + \cdots)\,dw$.
4. In @ex:adrc-elliptic-pairing the algebraic trace is $\operatorname{tr}([\omega][\eta]) = \pm 4$, the same residue. The factor $2\pi i$ comes from the integral over the small circle, as in @eq:adrc-period. The determinant of the integrals of $\omega$ and $\tilde{\eta}$ over $\gamma_1$, $\gamma_2$ is not $0$. A class in $H^1(E^{\mathrm{an}}, \mathbb{C})$ is known by its two integrals, so $[\omega]$ and $[\eta]$ go to a basis. This agrees with @thm:adrc-grothendieck.
:::

::: solution exr:adrc-lean
The first statement is the rule for the derivative of a power, which holds for every derivation. In characteristic $\ell$ the factor $\ell$ is $0$.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.CharP.Defs

open Polynomial KaehlerDifferential

variable (k : Type*) [Field k]

theorem d_pow (m : ℕ) :
    D k k[X] (X ^ m) = ((m : k[X]) * X ^ (m - 1)) • D k k[X] X := by
  rw [Derivation.leibniz_pow, mul_smul, Nat.cast_smul_eq_nsmul]

theorem d_pow_char (l : ℕ) [CharP k l] : D k k[X] (X ^ l) = 0 := by
  rw [d_pow, CharP.cast_eq_zero, zero_mul, zero_smul]
```
:::
