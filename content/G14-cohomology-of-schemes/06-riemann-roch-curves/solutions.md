---
title: Solutions
---

## Check yourself

::: answer chk:rrcv-opening

1. The functions $1, x, x^2, y, x^3, xy, x^4$ have the pole orders $0, 2, 4, 5, 6, 7, 8$. So they are a basis, and $\dim L(8P) = 7$.
2. Now $x$ has a pole of order $2$ and $y$ a pole of order $7$. The orders that occur are the even numbers and the odd numbers from $7$ on. The gaps are $1, 3, 5$.
3. The curve $U$ is not smooth. In characteristic $5$ we have $x^5 + 1 = (x + 1)^5$, and both derivatives are $0$ at the point $(-1, 0)$. The pole orders at $P$ are the same as before.
:::

::: answer chk:rrcv-degree

1. $X$ is a plane curve of degree $2$, so $\deg\mathcal{O}_X(1) = 2$ by @eq:rrcv-plane-degree, and $\deg\mathcal{O}_L(1) = 1$. The local ring of $X$ at the generic point has length $2$, so part 2 says $2 = 2 \cdot 1$.
2. By @cor:rrcv-sections $h^0(\mathcal{L}) = 0$. Since $\chi(\mathcal{L}) = \chi(\mathcal{O}_C) = 1 - p_a$, we get $h^1(\mathcal{L}) = p_a - 1$. (So $p_a \geq 1$.)
3. Exactly the even degrees. $\mathcal{O}(1)$ has the degree $2$. If there were a line bundle of odd degree, there would be one of degree $1$. Its Euler characteristic is $2$, so it has a nonzero section. The zeros of the section form a divisor of degree $1$, which is a real point.
:::

::: answer chk:rrcv-riemann-roch

1. $h^0(D) = h^0(K - D)$. Both numbers can be $0$.
2. $p_a = 3$ and $\deg\mathcal{O}_C(1) = 4 = 2 \cdot 3 - 2$.
3. $0 = \chi(\mathcal{E}) = \deg\mathcal{E} + 2(1 - g)$, so $\deg\mathcal{E} = 2(g - 1)$.
:::

::: answer chk:rrcv-embedding

1. The degree $5 = 2g + 1$, and then $C \subset \mathbb{P}^3$. In degree $4$ no line bundle is very ample (@exr:rrcv-genus-two).
2. The function $x$ has only one pole, the double pole at $O$. So $O$ is the only point over $\infty$, its ramification index is $2$, and the degree is $2$.
3. Yes, by part 2 of @prop:rrcv-genus-zero, because $\mathcal{O}_C(P)$ has the odd degree $3$.
:::

::: answer chk:rrcv-singular

1. A plane quintic has $p_a = 6$. Each of the five points has $\delta = 1$, so $6 = g - 1 + 1 + 5$ and $g = 1$.
2. $p_a = -2 + 1 + n = n - 1$. On each component the sections of $\omega^\circ$ are forms with simple poles at $n$ points. So the degree is $n - 2$, and the sum $2n - 4$ is $2p_a - 2$.
3. The map $\mathcal{O}_C \to \pi_\ast\mathcal{O}_{\widetilde{C}}$ is injective only for reduced $C$. Its kernel is the sheaf of nilpotent functions.
:::

::: answer chk:rrcv-hurwitz

1. All $d_P$ are $e_P - 1 \leq 1$. So $2g - 2 = -4 + \#\{P : e_P = 2\}$, and there are $2g + 2$ branch points.
2. One, the point $\infty$. There $d_P = (2 - 1)(5 + 1) = 6$, and $2 \cdot 2 - 2 = -4 + 6$.
3. $2 = 2\deg f + \deg R$ and $\deg R \geq 0$. So $\deg f = 1$.
:::

::: answer chk:rrcv-canonical

1. By Clifford's theorem $h^0(D) - 1 \leq 2$. So the values are $1$, $2$ and $3$. For $h^0(D) = 3$ equality holds, and $D \neq 0$ and $D \not\sim K$ because of the degrees. So the curve is hyperelliptic.
2. Only the second. On the plane quintic $\Omega_C \cong \mathcal{O}_C(2)$, and not $\mathcal{O}_C(1)$. A curve of type $(3, 3)$ is the intersection of a quadric with a cubic. A curve of type $(2, 4)$ has a projection of degree $2$ to $\mathbb{P}^1$ and the genus $3$, so it is hyperelliptic.
3. The forms $dx/y$ and $x\,dx/y$ are a basis of $H^0(\Omega_C)$. Their quotient is $x$, so $\varphi_K$ is the morphism $x : C \to \mathbb{P}^1$ of degree $2$.
:::

::: answer chk:rrcv-bundles

1. The determinant of $\mathcal{E}^\vee \otimes \mathcal{E}$ is trivial, or use part 3 of @thm:rrcv-degree with $\deg\mathcal{E}^\vee = -\deg\mathcal{E}$. So the degree is $0$ and $\chi = r^2(1 - g)$.
2. The twisted sequences give $h^0(\mathcal{F}_2(P)) = 1 + 1 = 2$, because $H^1(\mathcal{O}_E(P)) = 0$, and $h^0(\mathcal{F}_2(-P)) = 0$.
3. The step from torsion-free to free. The maximal ideal of a node is torsion-free, and it needs two generators.
:::

## Exercises

::: solution exr:rrcv-degree-two

1. At $P$ we have $y^2 = -2$, so $\kappa(P) = \mathbb{Q}(\sqrt{-2})$ and $\deg P = 2$. The degree of $3P - 2O$ is $6 - 2 = 4$.
2. Here $g = 1$. So $h^0(0) = 1$, and $h^0(nP) = 2n$ for $n \geq 1$ by @cor:rrcv-vanishing. The ideal of $P$ is $(x, y^2 + 2)$, and $y^2 + 2 = x^3$. So $x$ has a simple zero at $P$. It has a double pole at $O$ and no other zero, so $\operatorname{div} x = P - 2O$. Hence $1, 1/x$ is a basis of $L(P)$.
3. We have $h^0(O) = 1$ and $h^0(P) = 2$. The degree of the morphism of a function is the degree of its divisor of poles. For $1/x$ this is $\deg P = 2$. Only a simple pole at a point of degree $1$ gives an isomorphism.
:::

::: solution exr:rrcv-forms

1. The degree is $n(2g - 2)$, so $\chi = n(2g - 2) + 1 - g = (2n - 1)(g - 1)$.
2. For $n < 0$ the degree is negative and $h^0 = 0$. For $n = 0$ it is $1$, and for $n = 1$ it is $g$. For $n \geq 2$ the degree is larger than $2g - 2$, so $h^0 = (2n - 1)(g - 1)$.
3. Here $g = 3$ and $\Omega_C = \mathcal{O}_C(1)$. The formula gives $6, 10, 14$. There are $6$, $10$ and $15$ monomials of the degrees $2, 3, 4$ in three variables. In degree $4$ one form vanishes on $C$, the equation.
:::

::: solution exr:rrcv-genus-one-gap

1. $h^0(0) = 1$, and $h^0(nP) = n$ for $n \geq 1$ by @cor:rrcv-vanishing. So $h^0(P) = h^0(0)$, and from $n = 2$ on each step adds $1$.
2. $h^0(P + Q) = 2$ and $h^0(P) = h^0(Q) = 1$. So a function in $L(P + Q)$ that is not constant lies neither in $L(P)$ nor in $L(Q)$, and it has simple poles at both points. If $f$ is one, then $1, f$ is a basis of $L(P + Q)$.
:::

::: solution exr:rrcv-delta

1. Let $n = 2m$. Then $y^2 - x^{2m} = (y - x^m)(y + x^m)$. The normalization consists of two lines with the coordinate $x$, and the function $a + by$ with $a, b \in k[x]$ becomes the pair $(a + bx^m, a - bx^m)$. Since $2$ is invertible, these are all pairs whose difference is divisible by $x^m$. So $\delta_Q = m$.

   Let $n = 2m + 1$. The normalization is $x = t^2$, $y = t^{2m+1}$. The ring $k[x, y]$ has as a basis the powers of $t$ with an exponent that is even or at least $2m + 1$. The exponents $1, 3, \dots, 2m - 1$ are missing, so $\delta_Q = m$.

   So $\delta_Q$ is $1, 1, 2, 2, 3$ for $n = 2, \dots, 6$, and it is $\lfloor n/2 \rfloor$ in general.
2. By @prop:rrcv-singular-genus $3 = g + \lfloor n/2 \rfloor$. So $g = 3 - \lfloor n/2 \rfloor$. Since $g \geq 0$, we have $n \leq 7$.
:::

::: solution exr:rrcv-char-two

1. The regular functions on $X$ have the basis $x^i, x^iy$ over $k$. By @eq:rrcv-as-orders their pole orders at $P$ are $2i$ and $m + 2i$, and all these numbers are different. So the gaps are the odd numbers $1, 3, \dots, m - 2$. For large $n$ this gives $h^0(nP) = n + 1 - (m - 1)/2$, and by @cor:rrcv-vanishing it is $n + 1 - g$.
2. The morphism $x$ is étale on $X$, so $dx$ has no zeros and no poles there. Hence $\operatorname{div}(dx) = (2g - 2)P = (m - 3)P$. The form $h\,dx$ is regular if and only if $h$ is regular on $X$ with a pole of order at most $m - 3$ at $P$. So $x^i\,dx$ with $0 \leq i \leq (m - 3)/2 = g - 1$ is a basis.
:::

::: solution exr:rrcv-genus-two

1. The formula is $h^0(\mathcal{L}) = d - 1 + h^0(\Omega_C \otimes \mathcal{L}^\vee)$.
   - For $d < 0$ it is $0$, and for $d = 0$ it is $1$ if $\mathcal{L} \cong \mathcal{O}_C$, and $0$ otherwise.
   - For $d = 1$ it is $1$ if $\mathcal{L} \cong \mathcal{O}_C(P)$ for a point $P$, and $0$ otherwise. It is not $2$, because $C \not\cong \mathbb{P}^1$.
   - For $d = 2$ it is $2$ if $\mathcal{L} \cong \Omega_C$, and $1$ otherwise.
   - For $d \geq 3$ it is $d - 1$.
2. For $d \leq 0$ only $\mathcal{O}_C$. For $d = 1$ none, and for $d = 2$ only $\Omega_C$ (@thm:rrcv-canonical), because one section of a sheaf of positive degree has a zero. For $d = 3$ we need $h^0(\mathcal{L}(-P)) = 1$ for all $P$ (@lem:rrcv-test). So $\mathcal{L}$ is generated by its sections if and only if $\mathcal{L} \not\cong \Omega_C(P)$ for all $P$. For $d \geq 4$ all are, by @thm:rrcv-embedding.
3. Exactly those with $d \geq 5$. For these use @thm:rrcv-embedding. For $d \leq 3$ we have $h^0(\mathcal{L}) \leq 2$, and a closed immersion into $\mathbb{P}^1$ would give $g = 0$. Let $d = 4$. The sheaf $\mathcal{L} \otimes \Omega_C^\vee$ has the degree $2$, so by part 1 it has a section, and it is $\mathcal{O}_C(P + Q)$ for some $P, Q$. Then $\mathcal{L}(-P - Q) \cong \Omega_C$ has $h^0 = 2$ and not $h^0(\mathcal{L}) - 2 = 1$. By @lem:rrcv-test $\mathcal{L}$ is not very ample.
:::

::: solution exr:rrcv-not-plane

1. A smooth plane curve of degree $d$ has the genus $(d - 1)(d - 2)/2$ (@eq:sfin-plane-genus). These numbers are $0, 0, 1, 3$ for $d \leq 4$, and they increase. The number $2$ does not occur.
2. Let $C \subset \mathbb{P}^N$ be a complete intersection. If $N = 1$, then $C = \mathbb{P}^1$ and $g = 0$. If $N \geq 2$, then $\Omega_C \cong \mathcal{O}_C(m)$ for some $m \in \mathbb{Z}$ by @eq:sdua-complete-intersection. The degree of $\Omega_C$ is $2 > 0$, so $m \geq 1$. Then $\Omega_C$ is very ample. This contradicts part 3 of @exr:rrcv-genus-two.
:::

::: solution exr:rrcv-cusp

1. Here $\mathcal{O}_{C, P} = k + t^2\widetilde{\mathcal{O}}_P$. By @eq:rrcv-rosenlicht a form $\omega$ lies in the stalk if and only if $\operatorname{Res}(\omega) = 0$ and $\operatorname{Res}(bt^2\omega) = 0$ for all $b \in \widetilde{\mathcal{O}}_P$. The second condition says that the pole has at most the order $2$. So the stalk consists of the forms $(c + t^2b)\,dt/t^2$ with $c \in k$ and $b \in \widetilde{\mathcal{O}}_P$. This is $\mathcal{O}_{C, P} \cdot dt/t^2$.
2. The classes of $t$ and $t^2$ are a basis of $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$, so $\delta_P = 2$. As before the stalk of $\omega^\circ_C$ consists of the forms with a pole of order at most $3$ and with the residue $0$. This is
$$ \omega^\circ_{C, P} = k\,\frac{dt}{t^3} + k\,\frac{dt}{t^2} + \widetilde{\mathcal{O}}_P\,dt . $$
   The maximal ideal is $t^3\widetilde{\mathcal{O}}_P$, and its product with $\omega^\circ_{C, P}$ is $\widetilde{\mathcal{O}}_P\,dt$. So the quotient has dimension $2$. By @thm:jrad-nakayama two generators are needed, and $C$ is not Gorenstein at $P$.
:::

::: solution exr:rrcv-two-lines

1. Use @eq:rrcv-picard. The global units are $k^\times$ on $C$ and $(k^\times)^2$ on $\widetilde{C}$. For each node let the first point lie on the first component. The map from the units of $\widetilde{C}$ to $(k^\times)^n$ is $(a, b) \mapsto (a/b, \dots, a/b)$, and its cokernel is isomorphic to $(k^\times)^{n-1}$. The group $\operatorname{Pic}\widetilde{C} = \mathbb{Z}^2$ is free. So $\operatorname{Pic} C \cong (k^\times)^{n-1} \times \mathbb{Z}^2$.
2. Let $s \neq 0$ be a section. On each component $\mathcal{L}$ is trivial, so $s$ is there $0$ or has no zero. The components meet, so $s$ has no zero on $C$. Hence $s$ is a basis of $\mathcal{L}$, and $\mathcal{L} \cong \mathcal{O}_C$. And $h^0(\mathcal{O}_C) = 1$, because $C$ is reduced and connected.
3. Choose coordinates $t$ and $u$ on the two components such that the nodes are at $0$ and $\infty$ on both. The forms $dt/t$ and $-du/u$ have the residues $1, -1$ at $0$, and $-1, 1$ at $\infty$. So by @prop:rrcv-nodal-dualizing they form a global section of $\omega^\circ_C$. It is a basis at the two nodes. It is also a basis at all other points, because the forms have no zeros. So $\omega^\circ_C \cong \mathcal{O}_C$.
:::

::: solution exr:rrcv-frobenius

1. The space $\Omega_{K/k}$ has dimension $1$ (@prop:smo-fields). Choose $x \in K$ with $dx \neq 0$. Then $\Omega_{K/k(x)} = 0$, so $K/k(x)$ is finite and separable by the same proposition. The map $a \mapsto a^p$ is an isomorphism $K \to K^p$. It takes $k(x)$ to $k(x^p)$, because $k$ is perfect. So $[K^p : k(x^p)] = [K : k(x)]$. Then
$$ [K : K^p]\,[K^p : k(x^p)] = [K : k(x)]\,[k(x) : k(x^p)] = [K : k(x)] \cdot p $$
   gives the claim.
2. A local section of $\mathcal{O}_D$ is $b = a^p$ with $a \in K$. In $\Omega_{K/k}$ we have $db = pa^{p-1}da = 0$. The sheaf $\Omega_C$ is a subsheaf of the constant sheaf $\Omega_{K/k}$. So $F^\ast\Omega_D \to \Omega_C$ is $0$, and $\Omega_{C/D} \cong \Omega_C$ by @thm:smo-sequences.
3. The isomorphism $K \to K^p$ maps $k$ onto $k$, and it maps the discrete valuation rings of $K$ that contain $k$ to those of $K^p$. So it gives an isomorphism of schemes $D \to C$ over an automorphism of $k$. Hence $h^1(\mathcal{O}_D) = h^1(\mathcal{O}_C)$. The formula would say $\deg R = -(p - 1)(2g - 2)$. For $g \geq 2$ this is negative, which is impossible. For $g = 1$ the numbers permit $R = 0$, and for $g = 0$ they permit the degree $2(p - 1)$. But the sequence @eq:rrcv-hurwitz-sequence is not exact in any genus.
:::

::: solution exr:rrcv-cone

By @prop:rrcv-low-genus $C = Q \cap G$ for a cubic surface $G$.

1. The equation of $Q$ has no linear term at $v$. So the tangent space of $Q \cap G$ at $v$ has dimension at least $2$, if $v \in G$. But $C$ is smooth of dimension $1$.
2. *Such divisors lie on lines.* Let $D$ be effective of degree $3$ with $h^0(D) = 2$. By @eq:rrcv-canonical-span $h^0(K - D) = 2$, so $D$ lies on a line $\ell$. The quadric contains a subscheme of length $3$ of $\ell$, so it contains $\ell$. The projection from $v$ maps $Q$ to the conic, which contains no line. So $\ell$ goes through $v$.

   *Each such line gives a divisor.* Let $\ell \subset Q$ be a line through $v$. The irreducible curve $C$ of degree $6$ does not contain $\ell$. So $C \cap \ell = G \cap \ell$ is a divisor $D$ of degree $3$ on $C$. Two independent linear forms vanish on it, so $h^0(D) = h^0(K - D) \geq 2$, and by Clifford's theorem $h^0(D) = 2$.

   *Two lines.* Let $\ell \neq \ell'$ be two such lines with the divisors $D$ and $D'$. By part 1 the divisors have no common point. The plane through $\ell$ and $\ell'$ cuts out a divisor of degree $6$ on $C$ that contains both. So $K \sim D + D'$. Now let $D_1$ and $D_2$ be any two of the divisors, and choose $D'$ on a third line. Then $D_1 \sim K - D' \sim D_2$. So all of them are equivalent, and $K \sim 2D$.
3. If $x_0 = x_2 = 0$, then $x_1 = 0$ and $x_3 = 0$. So the charts $x_0 = 1$ and $x_2 = 1$ suffice, and they look the same. In the first one $x_2 = x_1^2$, and the curve is the plane curve $x_3^3 = 1 + x_1^6$. The derivatives $3x_3^2$ and $6x_1^5$ are both $0$ only for $x_1 = x_3 = 0$, and this is not a point of the curve. So the scheme is a smooth complete intersection of type $(2, 3)$. By @prop:rrcv-low-genus it is a canonical curve of genus $4$. The quadric $x_0x_2 = x_1^2$ is a cone with the vertex $(0 : 0 : 0 : 1)$.
:::

::: solution exr:rrcv-degree-five

1. By @cor:rrcv-vanishing $h^0(\mathcal{O}_C(2)) = 10 - 1 = 9$. There are $10$ quadratic monomials, so some quadratic form $F \neq 0$ vanishes on $C$. No linear form vanishes on $C$, because the immersion belongs to all sections of the sheaf. So $F$ is irreducible. If $F'$ is a second form that is no multiple of $F$, then $V_+(F, F')$ is a complete intersection of degree $4$ that contains $C$. By part 2 of @thm:rrcv-degree $5 \leq 4$, which is false.
2. $h^0(\mathcal{O}_C(3)) = 15 - 1 = 14$, and there are $20$ cubic monomials. So the cubic forms that vanish on $C$ have at least the dimension $6$. The multiples of $F$ have the dimension $4$.
3. Let $Y = \mathbb{P}^1 \times \mathbb{P}^1$, and let $X$ be the curve. Use the sequence $0 \to \mathcal{O}_Y(-2, -3) \to \mathcal{O}_Y \to \mathcal{O}_X \to 0$ and @thm:cech-kunneth. The sheaf $\mathcal{O}_Y(-2, -3)$ has only $H^2$, of dimension $1 \cdot 2$. So $h^0(\mathcal{O}_X) = 1$ and $h^1(\mathcal{O}_X) = 2$. The curve is connected of genus $2$. The sheaf $\mathcal{O}_Y(-1, -2)$ has no cohomology, so $\chi(\mathcal{O}_X(1, 1)) = \chi(\mathcal{O}_Y(1, 1)) = 4$. The degree is $4 - \chi(\mathcal{O}_X) = 4 + 1 = 5$.
:::

::: solution exr:rrcv-hermitian

1. On $\mathbb{F}_3$ the map $y \mapsto y^3 + y = 2y$ is bijective. So each $x$ gives one $y$, and $N_1 = 3 + 1 = 4$. By the count in Section 6.6 $N_2 = 28$. The map $y \mapsto y^3 + y$ is additive. If $y \neq 0$ is in its kernel, then $y^2 = -1$. But $-1$ is no square in $\mathbb{F}_{27}$, because $27 \equiv 3$ modulo $4$. So the map is bijective, and $N_3 = 27 + 1 = 28$.
2. The program in `examples/G14/curves` represents $\mathbb{F}_{3^n}$ by polynomials modulo an irreducible polynomial of degree $n$. It gives $4, 28, 28, 28$. So over $\mathbb{F}_{81}$ the curve has no other points than those over $\mathbb{F}_9$. This is the case although the field has nine times as many elements.
:::

::: solution exr:rrcv-line-covers

1. The ring $B = k[x, y]/(y^p - y - h)$ is free of rank $p$ over $k[x]$, and the derivative of the equation in $y$ is $-1$. So $x$ is finite and étale of degree $p$. If $h = u^p - u$, then $y^p - y - h = \prod_{i \in \mathbb{F}_p}(y - u - i)$, and $X_h$ is the disjoint union of $p$ lines.

   Conversely let $X_h$ be not connected. Then some component is finite and étale over $\mathbb{A}^1$ of a degree $r$ with $0 < r < p$. So the polynomial $T^p - T - h$ has a monic factor of degree $r$ over $k(x)$. If $y_0$ is a root of the factor in a larger field, then all roots have the form $y_0 + i$ with $i \in \mathbb{F}_p$. The sum of the $r$ roots of the factor is $ry_0 + j$ with $j \in \mathbb{F}_p$, and it lies in $k(x)$. Since $r \neq 0$ in $k$, we get $y_0 \in k(x)$. This element is integral over $k[x]$, so $u = y_0$ is a polynomial, and $h = u^p - u$.
2. For $u \in k[x]$ the map $y \mapsto y - u$ gives $X_h \cong X_{h_1}$ with $h_1 = h - u^p + u$. If $h$ has the leading term $ax^{pi}$ with $i \geq 1$, take $u = a^{1/p}x^i$. This makes the degree smaller. If $h$ is a constant $c \neq 0$, take a solution $u \in k$ of $u^p - u = c$, and get $0$. After finitely many steps the degree is prime to $p$ or the polynomial is $0$.
3. The computation of @ex:rrcv-artin-schreier uses only the degree of the polynomial. There is one point $P$ over $\infty$, with $\operatorname{ord}_P(x) = -p$ and $\operatorname{ord}_P(y) = -m$. Now $-dy = h'(x)\,dx$, and $h'$ has the degree $m - 1$ because $m \neq 0$ in $k$. So again $g = (p - 1)(m - 1)/2$. In particular $X_h$ is connected.

   An isomorphism $X_h \cong X_{h_1}$ over $k$ extends to the smooth projective curves, so the genera agree. For different $m$ the genera are different, and infinitely many $m$ are prime to $p$.
:::

::: solution exr:rrcv-wild-line

1. Suppose that $f$ has no wild ramification. Then $d_P = e_P - 1$ for all $P$. All $P$ with $d_P > 0$ lie over one point, so $\sum_P d_P \leq n - 1$ by @eq:rrcv-fibre. Hurwitz's formula gives $-2 \leq -2n + n - 1$, so $n \leq 1$. This is false. Wild ramification exists only for $p > 0$.
2. We have $df = -dy$, so $f$ is étale on $\mathbb{A}^1$, and $\infty$ is the only branch point. There $e = p$. Let $s = 1/y$. Then
$$ d(1/f) = -\frac{df}{f^2} = \frac{dy}{f^2} = -\frac{ds}{s^2f^2} , $$
   and the order at $s = 0$ is $2p - 2$. So $d_P = 2(p - 1)$, and $-2 = -2p + 2(p - 1)$.
3. Here $f$ is a polynomial of degree $n$ in $y$. It has no ramification on $\mathbb{A}^1$, so $f'$ has no zeros. So $f' = a$ is a constant, and $a \neq 0$. The derivative of $f - ay$ is $0$, so this polynomial contains only powers of $y^p$. Since $n \geq 2$, the degree of $f$ is $n = p\deg b$. As in part 2 the order of $d(1/f) = a\,ds/(s^2f^2)$ is $2n - 2$.
:::

::: solution exr:rrcv-pencil

1. By @eq:rrcv-divisor-form $h^0((g + 1)P) \geq (g + 1) + 1 - g = 2$. So there is a function $f$ that is not constant and whose only pole is at $P$, of some order $m \leq g + 1$. As a morphism to $\mathbb{P}^1$ it has $f^\ast(\infty) = mP$. So its degree is $m$.
2. Let $D$ be a sum of $g - 2$ points. Each point lowers $h^0$ by at most $1$, so $h^0(K - D) \geq g - (g - 2) = 2$. The degree of $K - D$ is $2g - 2 - (g - 2) = g$. Let $E \sim K - D$ be effective, and let $f \in L(E)$ be not constant. The divisor of poles of $f$ is at most $E$, so $\deg f \leq g$.
3. The genus is $3$, so there is a morphism of degree at most $3$. By @prop:rrcv-low-genus $C$ is a canonical curve, so it is not hyperelliptic, and the degree $2$ is impossible. The degree $1$ would give $C \cong \mathbb{P}^1$. So the least degree is $3$. An example is the projection from a point of $C$.
:::

::: solution exr:rrcv-weierstrass

1. By @eq:rrcv-divisor-form
$$ h^0(nP) - h^0((n - 1)P) = 1 - \bigl(h^0(K - (n - 1)P) - h^0(K - nP)\bigr) . $$
   So $n$ is a gap if and only if $H^0(\Omega_C(-nP))$ is smaller than $H^0(\Omega_C(-(n - 1)P))$. This says that some form has a zero of order exactly $n - 1$. The spaces $H^0(\Omega_C(-nP))$ begin with the dimension $g$ and end with $0$, and each step is at most $1$. So there are $g$ gaps, and all are at most $2g - 1$.
2. For functions $h_1, \dots, h_g$ let $W_t(h) = \det(h_i^{(j-1)})$ with the derivatives in $t$. We need two rules.
   - For a function $\varphi$ we have $W_t(\varphi h_1, \dots, \varphi h_g) = \varphi^gW_t(h)$. For by the product rule the column $(\varphi h_i)^{(j-1)}$ is $\varphi h_i^{(j-1)}$ plus a combination of the columns before it. The coefficients of this combination do not depend on $i$.
   - Let $u$ be another function with $du \neq 0$, and $\rho = dt/du$. Then $dh/du = \rho\,dh/dt$. So the derivative of order $j$ in $u$ is $\rho^jh^{(j)}$ plus a combination of derivatives of lower order in $t$. Hence $W_u(h) = \rho^{0 + 1 + \dots + (g-1)}W_t(h) = \rho^{g(g-1)/2}W_t(h)$.

   Let $N = g(g + 1)/2$. We have $\omega_i = f_i\,dt = f_i\rho\,du$. So the Wronskian for $u$ is
$$ W_u(\rho f_1, \dots, \rho f_g) = \rho^{g + g(g-1)/2}\,W_t(f) = \rho^NW_t(f) , $$
   and $W_u(\rho f)(du)^N = W_t(f)(dt)^N$. Now let $P$ be a point and take for $t$ a generator of its maximal ideal. Then $dt$ is a basis of $\Omega_{C, P}$. So the $f_i$ are regular at $P$, and derivatives in $t$ of regular functions are regular. So $W$ is regular at $P$. This holds for all $P$, and $W(dt)^N$ is a section of $\Omega_C^{\otimes N}$.
3. Let $t$ be as at the end of part 2. Another basis of $H^0(C, \Omega_C)$ changes $W$ by a nonzero constant. By part 1 there is a basis such that $f_i$ has the order $a_i = n_i - 1$ at $P$, and we may assume that $f_i = t^{a_i} + \cdots$. The derivative $f_i^{(j-1)}$ begins with $a_i(a_i - 1)\cdots(a_i - j + 2)\,t^{a_i - j + 1}$. So $W$ is
$$ \det\bigl(a_i(a_i - 1) \cdots (a_i - j + 2)\bigr) \cdot t^{\sum a_i - g(g-1)/2} + \text{higher powers of } t . $$
   Column operations turn the determinant into the determinant of Vandermonde of $a_1, \dots, a_g$. It is $\prod_{i < l}(a_l - a_i)$. In characteristic $0$ this is not $0$, because the $a_i$ are different. So $W \neq 0$, and its order at $P$ is $\sum_i (n_i - 1) - \sum_i (i - 1) = w(P)$. The degree of $\Omega_C^{\otimes N}$ is $N(2g - 2) = g(g + 1)(g - 1) = g^3 - g$, and this is $\sum_P w(P)$. We have $n_i \geq i$, so $w(P) \geq 0$, and $w(P) = 0$ only for the gaps $1, \dots, g$.
4. Let $\psi : C \to \mathbb{P}^1$ have degree $2$. By Hurwitz's formula it has $2g + 2$ points $P$ with $e_P = 2$. For such a point $2P$ is a fibre, so there is a function with a double pole at $P$ and no other pole. Its powers show that no even number is a gap. All $g$ gaps are at most $2g - 1$, so they are $1, 3, \dots, 2g - 1$. The weight is $\sum_i (2i - 1 - i) = g(g - 1)/2$. The sum of these weights is $(2g + 2)g(g - 1)/2 = g^3 - g$. So there are no other Weierstrass points.
:::

::: solution exr:rrcv-atiyah

The result is part of Atiyah's classification of the vector bundles of all ranks and degrees on $E$. Biswas and Schaffhauser recall it for $k = \mathbb{C}$ [@biswasschaffhauser2016, Section 3.1]. The steps below are ours. Note that $\Omega_E \cong \mathcal{O}_E$, because $\Omega_E$ has the degree $0$ and a nonzero section.

1. Let $\mathcal{L}$ be the saturation of the subsheaf, as in @prop:rrcv-filtration. The subsheaf maps to $\mathcal{L}$ without kernel, so $a = \deg\mathcal{L}$ is positive (@cor:rrcv-sections). The quotient $\mathcal{M} = \mathcal{E}/\mathcal{L}$ is invertible of degree $-a$. The class of the extension lies in $H^1(E, \mathcal{L} \otimes \mathcal{M}^\vee)$. This group is $0$, because the degree is $2a > 0$. So the sequence splits.
2. The degree of $\mathcal{E}(P)$ is $2$, so $h^0(\mathcal{E}(P)) \geq \chi(\mathcal{E}(P)) = 2$. Let $s_1, s_2$ be independent sections. Suppose that their values are independent in the fibre at each point $Q$. Then $\mathcal{O}_E^2 \to \mathcal{E}(P)$ is an isomorphism by @thm:jrad-nakayama. This is false, because the degrees are $0$ and $2$. So at some $Q$ a combination $s \neq 0$ of the two sections has the value $0$. It is a nonzero section of $\mathcal{E}(P - Q)$. This is an injective map $\mathcal{O}_E(Q - P) \to \mathcal{E}$, and $\deg(Q - P) = 0$.
3. Let $\mathcal{L}$ be the saturation of the subsheaf of part 2. Its degree is at least $0$, and by part 1 it is not positive. So $\mathcal{L}$ and $\mathcal{M} = \mathcal{E}/\mathcal{L}$ have the degree $0$. The sequence does not split, so $H^1(E, \mathcal{L} \otimes \mathcal{M}^\vee) \neq 0$. By the theorem of Riemann and Roch $\mathcal{L}^\vee \otimes \mathcal{M}$ has a nonzero section, and by @cor:rrcv-sections it is trivial. So $\mathcal{M} \cong \mathcal{L}$, and $\mathcal{E} \otimes \mathcal{L}^\vee$ is an extension of $\mathcal{O}_E$ by $\mathcal{O}_E$ that does not split. By @prop:rrcv-elliptic-extension it is $\mathcal{F}_2$.

   By the same proposition the only invertible subsheaf of degree $0$ in $\mathcal{F}_2 \otimes \mathcal{L}$ is isomorphic to $\mathcal{L}$. So $\mathcal{E}$ determines $\mathcal{L}$.
4. Let $\mathcal{E} \cong \mathcal{L} \oplus \mathcal{M}$ with $\deg\mathcal{L} = a \geq 0$ and $\deg\mathcal{M} = -a$. A nonzero map from an invertible sheaf $\mathcal{N}$ to $\mathcal{L}$ exists only for $\deg\mathcal{N} \leq a$, and for $\deg\mathcal{N} = a$ only if $\mathcal{N} \cong \mathcal{L}$. The same holds for $\mathcal{M}$ and $-a$. So $a$ is the largest degree of an invertible subsheaf. For $a > 0$ the subsheaves of degree $a$ are isomorphic to $\mathcal{L}$, and $\mathcal{M} \cong \det\mathcal{E} \otimes \mathcal{L}^\vee$. For $a = 0$ the subsheaves of degree $0$ are isomorphic to $\mathcal{L}$ or $\mathcal{M}$, and both occur. If only one class occurs, then $\mathcal{L} \cong \mathcal{M}$.

   The complete list is this:

   - $\mathcal{L} \oplus \mathcal{M}$ with $\deg\mathcal{L} = a > 0$ and $\deg\mathcal{M} = -a$;
   - $\mathcal{L} \oplus \mathcal{M}$ for each pair without order of two classes in $\operatorname{Pic}^0(E)$;
   - $\mathcal{F}_2 \otimes \mathcal{L}$ for each class in $\operatorname{Pic}^0(E)$.

   No sheaf in the last row is a sum of two invertible sheaves. By @prop:rrcv-genus-one the classes in $\operatorname{Pic}^0(E)$ are the points of $E$.
:::

::: solution exr:rrcv-lean

On paper: over an algebraically closed field $f$ is a constant times a product of $\deg f$ factors $x - a$. So the multiplicities of the roots have the sum $\deg f$, and the order at infinity cancels it. For $f = 0$ Lean uses the conventions that there are no roots and that the degree is $0$, and the statement is true too. In the proof the multiplicity of $a$ is the number of times that $a$ occurs in the multiset of the roots.

```lean
import Mathlib.FieldTheory.IsAlgClosed.Basic

open Polynomial

theorem degree_principal_divisor {k : Type*} [Field k] [IsAlgClosed k] [DecidableEq k]
    (f : k[X]) :
    ∑ a ∈ f.roots.toFinset, (f.rootMultiplicity a : ℤ) - f.natDegree = 0 := by
  have h : ∑ a ∈ f.roots.toFinset, f.rootMultiplicity a = f.natDegree := by
    simp_rw [← count_roots]
    rw [Multiset.toFinset_sum_count_eq, IsAlgClosed.card_roots_eq_natDegree]
  rw [← h, Nat.cast_sum, sub_self]
```
:::
