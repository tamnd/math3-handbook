---
title: Solutions
---

## Check yourself

::: answer chk:lbd-opening
1. We have $w\bar{w} = 6$. On $D(3)$ the number $3$ is a unit, so it generates the ideal, which is the whole ring there. On $D(2)$ we have $3 = w\bar{w}/2$, so $w$ generates it. The two generators satisfy $w = (w/3) \cdot 3$. On $D(6)$ the element $w/3$ is a unit, because $w$ divides $6$.
2. On $D(s)$ we have $a = (sa)/s \in (b)$, so $I_s = (b)$. This is free, because $b \neq 0$ and $A$ is a domain. In the same way $I_t = (a)$ on $D(t)$. The sets $D(s)$ and $D(t)$ cover $\operatorname{Spec} A$, since $s + t = 1$.
3. The sets $D(x)$ and $D(y)$ do not cover the plane. The origin is missing, and there the ideal needs two generators.
4. On $D(3)$ the section $w$ is a basis, so it has no zeros there. On $D(2)$ the basis is $2$, and $w = (w/2) \cdot 2$. So $w$ does not generate $\widetilde{P}$ exactly at the primes of $D(2)$ that contain $w$. Since $A/(w) = \mathbb{Z}/6$, two primes contain $w$, namely $(2, w)$ and $(3, w)$. Only $(3, w)$ lies in $D(2)$.
:::

::: answer chk:lbd-picard
1. The morphism $\mathcal{O}_X \to \mathcal{L}$, $a \mapsto as$, is onto on the stalks. A generator of a free module of rank $1$ is a basis. So the morphism is bijective on the stalks.
2. The sign is a unit on $U_1$, and we can change the basis $e_1$ by it. So the sheaf is $\mathcal{O}(2)$. With $s_0 = -t^2s_1$ and $s_1 \in \mathbb{Q}[t^{-1}]$ the sections are the pairs with a polynomial $s_0$ in $t$ of degree at most $2$. They form a space of dimension $3$.
3. Both groups are $0$. The space $\operatorname{Spec}\mathbb{Z}/12$ consists of two open points, and an invertible sheaf is free near each of them. This gives one basis on the whole space. The second ring is local.
4. The sections $x_0^3, x_1^3$ of $\mathcal{O}(3)$ are the pullbacks of $x_0, x_1$, and the transition function $t$ becomes $t^3$. So $f^\ast\mathcal{O}(1) = \mathcal{O}(3)$, and $f^\ast$ is the multiplication by $3$.
:::

::: answer chk:lbd-height-one
1. We have $\mathbb{Z} = \bigcap_p \mathbb{Z}_{(p)}$, because a reduced fraction lies in all these rings only if no prime divides its denominator. The number $1/5$ lies in all of them except $\mathbb{Z}_{(5)}$.
2. The ring $\mathbb{Z}[x]$ is normal, and the prime $(5, x)$ has height $2$. So the ring is $\mathbb{Z}[x]$.
3. A closed point of the affine line has codimension one. The function $1/t$ is regular outside $t = 0$ and does not extend.
4. The class of $xy$ in $A/yA$ is not $0$, since $x \notin A$. The products of $xy$ with $x^2$, $x^3$, $y$ and $xy$ are $x^3 \cdot y$, $x^4 \cdot y$, $xy \cdot y$ and $x^2y \cdot y$. All of them are in $yA$. So the annihilator of this class is the maximal ideal $(x^2, x^3, y, xy)$.
:::

::: answer chk:lbd-weil
1. It is $2V_+(y) - V_+(x) - V_+(x - z)$, and $2 - 1 - 1 = 0$.
2. It is $V(x - 2) + V(x + 2) - V(2) - V(3)$. The four elements are prime elements of $\mathbb{Z}[x]$.
3. A line has codimension $2$, so $\operatorname{Cl}(U) = \mathbb{Z}$. In the second case the classes of the components are $1$ and $2$, and $\operatorname{Cl}(U) = \mathbb{Z}/(1, 2) = 0$.
4. The function $\ell^2/F$. Its divisor on $\mathbb{P}^2_k$ is $2V_+(\ell) - V_+(F)$.
:::

::: answer chk:lbd-cartier
1. Let $t = x_1/x_0$ and $s = 1/t$. The equations are $t - 1$ on $U_0$ and $s - 1$ on $U_1$. On the overlap $(t - 1)/(s - 1) = -t$, a unit. The sheaf is $\mathcal{O}(1)$.
2. It is $t^{-n}k[t]$.
3. Only $x + y$. The elements $x$ and $y$ are zero divisors, since $xy = 0$. If $(x + y)g = 0$, then $g$ is $0$ on both lines, and the ring is reduced, so $g = 0$.
4. $Z(x_0)$ is a line. $Z(x_0x_1^2)$ is the union of this line and of the double line $x_1^2 = 0$. It is not reduced at each point with $x_1 = 0$. This includes the common point of the two lines: with affine coordinates $a, b$ there the ring is $k[a, b]/(ab^2)$, and $ab$ is nilpotent and not $0$.
:::

::: answer chk:lbd-factorial
1. With $M = V(v, w)$ we have $\operatorname{div} v = 2M$ by symmetry, and $\operatorname{div} w = L + M$. So both sides are $2L + 2M$.
2. The point is the vertex. At the other points $L$ is given by one equation. The fibre of the tensor product at the vertex has the dimension $2 \cdot 2 = 4$. So it is not invertible, although $2L$ is a Cartier divisor. The ideal of $2L$ is $(u)$. The image of the tensor product in the coordinate ring is $(u, w)^2 = u \cdot (u, v, w)$, and at the vertex this is smaller than $(u)$.
3. $\operatorname{Pic}(\mathbb{A}^n_k)$ is a subgroup of $\operatorname{Cl}(\mathbb{A}^n_k) = 0$. The vertex has codimension $2$, so $\operatorname{Cl}(X \setminus \{\text{vertex}\}) = \operatorname{Cl}(X) = \mathbb{Z}/2$. Outside the vertex the local rings are regular, hence factorial. So $\operatorname{Pic}$ and $\operatorname{Cl}$ agree there. One can also see this directly, since $A_u = k[u, u^{-1}, w]$ and $A_v = k[v, v^{-1}, w]$ have unique factorization.
4. The maximal ideal $\mathfrak{m} = (t^2, t^3)$ has $\mathfrak{m}/\mathfrak{m}^2$ of dimension $2$, so it is not principal. The ring $A$ is a domain, so $t^2$ and $t^3$ are not zero divisors. The ring $A/t^2A$ has the basis $1, t^3$, and $A/t^3A$ has the basis $1, t^2, t^4$. So the dimensions are $2$ and $3$.
:::

::: answer chk:lbd-maps
1. It is $(x_0 : x_1) \mapsto (x_0^2 : x_0x_1 : x_1^2)$, a closed immersion onto the conic $y_0y_2 = y_1^2$. The pullback of $y_0 - y_2$ is $x_0^2 - x_1^2 = (x_0 - x_1)(x_0 + x_1)$. So the divisor is $(1 : 1) + (1 : -1)$. In characteristic $2$ this is $2(1 : 1)$.
2. For the identity take $(\mathcal{O}(1); x_0, \dots, x_n)$. For the constant morphism take $(\mathcal{O}_X; 1, 0, \dots, 0)$.
3. The condition is $\gcd(f, g) = 1$. The morphisms agree exactly when $(f', g') = \pm(f, g)$, because $\pm 1$ are the automorphisms of $\mathcal{O}$.
4. A basis is $x_0x_1, x_0x_2, x_1x_2$. They vanish together where at least two coordinates are $0$. So the base points are the three given points.
:::

::: answer chk:lbd-ample
1. On an affine scheme each quasi-coherent sheaf is globally generated. So $\mathcal{O}_X$ is ample. It is very ample too: there is a closed immersion $X \to \mathbb{A}^N_k = U_0 \subset \mathbb{P}^N_k$, and $\mathcal{O}(1)$ is trivial on $U_0$.
2. The first claim is the definition for the coherent sheaf $\mathcal{M}$. For $\mathcal{F} = \mathcal{O}_X$ the sheaves $\mathcal{L}^n$ are globally generated for large $n$. Take one $n$ for both. Then $\mathcal{M} \cong (\mathcal{L}^n \otimes \mathcal{M}) \otimes (\mathcal{L}^n)^{-1}$.
3. It gives that $X$ is Noetherian, and that each $B_i$ has finitely many generators over $A$. Without this we would need infinitely many sections $t_{ij}$.
4. For all $d$. The scheme is a point, so $\mathcal{O}(d) \cong \mathcal{O}$.
:::

::: answer chk:lbd-blow-up
1. The first ideal is $(p, pq) = (p)$, and the third is $(pq)$. These two morphisms go through the blow-up. The second ideal $(p, q^2)$ is not principal at the origin, since $p$ and $q^2$ are linearly independent in $(p, q^2)/(p, q)(p, q^2)$.
2. The ideal $(x)$ is nilpotent, so the blow-up is empty.
3. The proof uses $T \setminus f^{-1}(Z)$, which is empty then. For $T = \operatorname{Spec} k$ and the origin of the plane, each rational point of $E$ gives a morphism $g$ with $b \circ g = f$.
4. The ideal is $(t, t(t + 1)) = (t)$, so $s = t + 1$. The lift is $t \mapsto (x, s) = (t, t + 1)$. At $t = 0$ it is the point $s = 1$ of $E$, the direction of the tangent $y = x$.
:::

::: answer chk:lbd-computing
1. The form is irreducible over $\mathbb{F}_2$, so the degree is $2$. The function $(x_0^2 + x_0x_1 + x_1^2)/x_0^2$ has this point as a zero of order $1$ and a pole of order $2$ at $(0 : 1)$.
2. Let $P_{\pm} = (\pm 1, 0)$. Then $\operatorname{div} y = P + P_+ + P_- - 3Q$. As for $x$, $\operatorname{div}(x - 1) = 2P_+ - 2Q$, so the second divisor is $2P_+ - 2P$.
3. The ring of $U$ is $k[t_1, t_1^{-1}, \dots, t_n, t_n^{-1}]$ with $t_i = x_i/x_0$, and its units are the constants times the monomials. The rows are $\epsilon_i - \epsilon_0$ for $i = 1, \dots, n$, where $\epsilon_0, \dots, \epsilon_n$ is the standard basis of $\mathbb{Z}^{n + 1}$. The quotient is $\mathbb{Z}$, by the sum of the coordinates.
4. The greatest common divisor of the entries is $2$ and the determinant is $-8$. So the group is $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

## Exercises

::: solution exr:lbd-number
The divisor is $2(2) + (3) - (5) - (7)$. The divisor is $0$ exactly for $\pm 1$, the units of $\mathbb{Z}$.
:::

::: solution exr:lbd-line-function
The divisor is $(0 : 1) + (1 : 0) - 2(1 : -1)$. The three points are different in each characteristic. The degree is $1 + 1 - 2 = 0$.
:::

::: solution exr:lbd-cubic
The class is $3$ under $\deg : \operatorname{Cl}(\mathbb{P}^2_k) \cong \mathbb{Z}$. If $\ell_i$ is the equation of $L_i$, then $\operatorname{div}(F/(\ell_1\ell_2\ell_3)) = C - L_1 - L_2 - L_3$.
:::

::: solution exr:lbd-two-lines
The class of a line is $1$, and by @prop:lbd-open the class group is $\mathbb{Z}/(1, 1) = 0$. A unit $f$ has a divisor $aL_1 + bL_2$ on $\mathbb{P}^2_k$ with $a + b = 0$. So $f$ and $(\ell_1/\ell_2)^a$ have the same divisor, and their quotient is a constant. The units are $c(\ell_1/\ell_2)^a$ with $c \in k^\times$ and $a \in \mathbb{Z}$.
:::

::: solution exr:lbd-square
1. We have $P^2 = (4, 2w, w^2)$ and $w^2 = -4 + 2\sqrt{-5} = 2(-2 + \sqrt{-5})$. So $P^2 = 2 \cdot (2, w, -2 + \sqrt{-5})$. The second ideal contains $w - (-2 + \sqrt{-5}) = 3$ and $2$, so it contains $1$. Hence $P^2 = (2)$.
2. We have $g^2 = w^2/4 = (-2 + \sqrt{-5})/2$. The number $v_2 = 2$ is a unit on $D(2)$. The element $v_3 = -2 + \sqrt{-5}$ is a unit on $D(3)$, because $v_3 \cdot (-2 - \sqrt{-5}) = 9$. By @prop:lbd-transition this means again that $\widetilde{P} \otimes \widetilde{P}$ is trivial.
:::

::: solution exr:lbd-quadric-class
Let $X$ be the product, $F_1 = \{\infty\} \times \mathbb{P}^1_k$ and $F_2 = \mathbb{P}^1_k \times \{\infty\}$. The scheme $X$ is covered by four planes and is integral. The complement of $F_1 \cup F_2$ is the plane $\operatorname{Spec} k[s, t]$. Its class group is $0$ and its units are the constants. By @prop:lbd-class-open $\operatorname{Cl}(X) = \mathbb{Z}F_1 \oplus \mathbb{Z}F_2$.

The diagonal $\Delta$ is $s = t$ on the plane. The function $s - t$ has a pole of order $1$ along $F_1$: with $s' = 1/s$ it is $(1 - s't)/s'$, and $1 - s't$ does not vanish on all of $F_1$. The same holds for $F_2$. So $\operatorname{div}(s - t) = \Delta - F_1 - F_2$, and the class of $\Delta$ is $(1, 1)$.
:::

::: solution exr:lbd-open-affine-space
By @prop:lbd-open the map $\operatorname{Cl}(\mathbb{A}^n_k) = 0 \to \operatorname{Cl}(U)$ is onto. By @thm:lbd-factorial $\operatorname{Pic}(U)$ is a subgroup of $\operatorname{Cl}(U)$. For closed subschemes the claim is false. The quadric cone in $\mathbb{A}^3_k$ has the class group $\mathbb{Z}/2$.

The Picard group can be different from $0$ too. Let $\operatorname{char} k \neq 2$ and $g = x^3 - x$. The ring $A = k[x, y]/(y^2 - g)$ is a normal domain (@exr:mph-normal-double-cover) of dimension $1$, so it is a Dedekind domain. The maximal ideal $(x, y)$ is then invertible. Suppose that $a + by$ with $a, b \in k[x]$ generates it. Then $A/(a + by)$ has the dimension $1$ over $k$. This dimension is the degree of the determinant $a^2 - b^2g$ of the multiplication by $a + by$. But $a^2$ has an even degree, and $b^2g$ has an odd degree of at least $3$, or it is $0$. So the degree is even or at least $3$, a contradiction.
:::

::: solution exr:lbd-two-sections
The sections $x_0^2$ and $x_1^2$ generate $\mathcal{O}(2)$, since they are bases on $U_0$ and $U_1$. The morphism is $(x_0 : x_1) \mapsto (x_0^2 : x_1^2)$, on $U_0$ the map $t \mapsto t^2$. The ring $k[t]$ is integral over $k[t^2]$, so $U_0 \to U_0$ is onto. The same holds for $U_1$. The image is $\mathbb{P}^1_k$.

The sections $x_0^2$ and $x_0x_1$ vanish together at $(0 : 1)$, and do not generate. Outside this base point they give $(x_0^2 : x_0x_1) = (x_0 : x_1)$. This is the inclusion of $U_0$, with the image $U_0$. It extends to the identity of $\mathbb{P}^1_k$, which belongs to another family, $(\mathcal{O}(1); x_0, x_1)$. For $x_0x_1$ and $x_1^2$ exchange the coordinates.
:::

::: solution exr:lbd-segre
Let $\mathcal{O}(1, 1) = p^\ast\mathcal{O}(1) \otimes q^\ast\mathcal{O}(1)$ on the product. Its sections $x_iy_j$ generate it, since $x_iy_j$ is a basis on $U_i \times U_j$. The Segre embedding is given there by the quotients $(x_ky_l)/(x_iy_j)$. By @thm:lbd-maps it is the morphism of this family, and the pullback of $\mathcal{O}(1)$ is $\mathcal{O}(1, 1)$. In the same way the Veronese embedding is the morphism of $\mathcal{O}(d)$ with all monomials of degree $d$. So the pullback of $\mathcal{O}(1)$ is $\mathcal{O}(d)$.

The pullback of the hyperplane $\sum_e c_ez_e = 0$ is the zero scheme of the form $\sum_e c_ex^e$. This form is not $0$, since the monomials are linearly independent. Each form $F \neq 0$ of degree $d$ occurs. So the pullbacks are all effective divisors of the class $d$.
:::

::: solution exr:lbd-random-functions
1. The function `Zeros` in `examples/G13/divisors` divides a polynomial by all monic polynomials in the order of their degree. So each divisor that it finds is irreducible. The order at $\infty$ is $\deg g - \deg f$. The test `TestLine` adds the orders times the degrees of the points and finds $0$ for all pairs.
2. Over $\mathbb{F}_2$ let $f/g = 1/(t^2 + t + 1)$. The orders are $-1$ at one point of degree $2$, and $2$ at $\infty$. Their sum is $1$.
3. For fixed $a \in \mathbb{F}_p$ the map $f \mapsto f(a)$ from the space of these polynomials to $\mathbb{F}_p$ is linear and onto. So the part $1/p$ of all $f$ vanishes at $a$. The sum over the $p$ elements $a$ is $1$. In the test, without the polynomial $0$, the means were $0.970$, $0.965$ and $0.995$ for $p = 2, 3, 5$.
:::

::: solution exr:lbd-lean
In Mathlib the order is `IsDiscreteValuationRing.addVal R`, an additive valuation with values in `ℕ∞`. The first proof is the lemma of the library.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

open IsDiscreteValuationRing

example {R : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    (a b : R) : addVal R (a * b) = addVal R a + addVal R b :=
  addVal_mul

example {R : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    {a b ϖ : R} (hϖ : Irreducible ϖ) (ha : a ≠ 0) (hb : b ≠ 0) :
    addVal R (a * b) = addVal R a + addVal R b := by
  obtain ⟨m, u, rfl⟩ := eq_unit_mul_pow_irreducible ha hϖ
  obtain ⟨n, v, rfl⟩ := eq_unit_mul_pow_irreducible hb hϖ
  have h : (u : R) * ϖ ^ m * (v * ϖ ^ n) = ((u * v : Rˣ) : R) * ϖ ^ (m + n) := by
    push_cast; ring
  rw [h, addVal_def' (u * v) hϖ, addVal_def' u hϖ, addVal_def' v hϖ]
  push_cast; rfl
```

The second proof is the one on paper: $a = u\varpi^m$ and $b = v\varpi^n$ give $ab = uv\varpi^{m + n}$. If $a$ or $b$ is $0$, both sides are $\infty$.
:::

::: solution exr:lbd-cone-n
1. In $A$ we can replace $uv$ by $w^n$. So the elements $u^iw^c$ and $v^iw^c$ with $i, c \geq 0$ span $A$. We write each $w^c$ with $c \geq n$ as $(uv)^qw^r$, so the elements $u^av^bw^r$ with $0 \leq r < n$ span $A$. Their images are $s^{na + r}t^{nb + r}$. These monomials are different for different $(a, b, r)$, because $r$ is the remainder of the exponent of $s$ modulo $n$, and then $a$ and $b$ are determined. So the map is injective. The image consists of the combinations of the monomials $s^at^b$ with $a \equiv b \pmod n$.
2. Give $s^at^b$ the degree $a - b$ in $\mathbb{Z}/n$. This makes $k[s, t]$ a graded ring, and $A$ is its part of degree $0$. Let $f$ be in the field of fractions of $A$ and integral over $A$. Then $f$ is integral over $k[s, t]$, so $f \in k[s, t]$. Write $f = g/h$ with $g, h \in A$, $h \neq 0$. For the parts $f_i$ of $f$ the equation $hf = g$ gives $hf_i = 0$ for $i \neq 0$. So $f_i = 0$ for $i \ne 0$, and $f \in A$. The characteristic plays no role.
3. The ring $A/(u, w)$ is $k[v]$, so $\mathfrak{p} = (u, w)$ is prime. It is minimal over $(u)$, since $w^n = uv$. So $L = V(\mathfrak{p})$ is a prime divisor, and it is the only one in $V(u)$. In $A_{\mathfrak{p}}$ the element $v$ is a unit and $u = w^n/v$. So $w$ generates the maximal ideal, $v_L(w) = 1$ and $v_L(u) = n$. Hence $\operatorname{div} u = nL$, and by symmetry $\operatorname{div} v = nM$. From $n\operatorname{div} w = \operatorname{div} u + \operatorname{div} v$ we get $\operatorname{div} w = L + M$.

   On $D(w)$ the element $u$ is a unit, since it divides $w^n$, and $v = w^n/u$. So $A_w = k[u, u^{-1}, w, w^{-1}]$ is a unique factorization domain with the units $cu^aw^b$. By @prop:lbd-class-open $\operatorname{Cl}(\operatorname{Spec} A)$ is $\mathbb{Z}L \oplus \mathbb{Z}M$ modulo $nL$ and $L + M$. The homomorphism $aL + bM \mapsto a - b$ to $\mathbb{Z}/n$ is onto. Its kernel is generated by $nL$ and $L + M$, because $aL + bM = (a - b)L + b(L + M)$. So the group is $\mathbb{Z}/n$.
:::

::: solution exr:lbd-ample-quadric
Let $a, b \geq 0$. The products of $x_0^a, x_1^a$ with $y_0^b, y_1^b$ generate $\mathcal{O}(a, b)$. Conversely, let $\mathcal{O}(a, b)$ be globally generated. Its restriction to the closed subscheme $\{x\} \times \mathbb{P}^1_k$ for a rational point $x$ is $\mathcal{O}(b)$, and it is globally generated. So $b \geq 0$, and by symmetry $a \geq 0$.

Let $a, b > 0$. The Veronese embeddings $\mathbb{P}^1_k \to \mathbb{P}^a_k$ and $\mathbb{P}^1_k \to \mathbb{P}^b_k$ give a closed immersion of the products. Follow it by the Segre embedding. By @exr:lbd-segre the pullback of $\mathcal{O}(1)$ under the composite is $\mathcal{O}(a, b)$. So $\mathcal{O}(a, b)$ is very ample relative to $k$, and ample by @thm:lbd-ample.

Let $\mathcal{O}(a, b)$ be ample. By @lem:lbd-ample-rules the restriction $\mathcal{O}(b)$ to $\{x\} \times \mathbb{P}^1_k$ is ample. So $b > 0$ by @ex:lbd-ample-pn, and by symmetry $a > 0$.
:::

::: hint exr:lbd-cusp
An isomorphism between two subsheaves of the constant sheaf $k(t)$ is the multiplication by a function $f$. What does it have to satisfy at the points of $\mathbb{P}^1_k$ other than $t = 0$, and what at $c$? For part 3 embed $\mathcal{L}$ into $\nu_\ast\nu^\ast\mathcal{L}$, and use the homomorphism $g \mapsto g'(0)/g(0)$ on units.
:::

::: solution exr:lbd-cusp
1. On $D_+(z)$ the ring of $C$ is $k[x, y]/(y^2 - x^3) \cong k[t^2, t^3]$. On $D_+(y)$ the curve is $z = x^3$, a line with the coordinate $x = 1/t$. The points of $C$ with $y = 0$ have $x = 0$, so $D_+(y) \cap C = C \setminus \{c\}$, and $\nu$ is an isomorphism over it. The ring $\mathcal{O}_{C, c}$ consists of the $f/h$ with $f, h \in k[t^2, t^3]$ and $h(0) \neq 0$. Then $f'(0) = h'(0) = 0$, so $(f/h)'(0) = 0$. Conversely, let $g = f/h$ with $f, h \in k[t]$, $h(0) = 1$ and $g'(0) = 0$. Multiply $f$ and $h$ by $1 - h'(0)t$. The new $h$ has no linear term, and neither has the new $f = gh$. So both are in $k[t^2, t^3]$.
2. The scheme $C$ is integral, and it is regular at $P_a$. So $P_a$ is an effective Cartier divisor, and $\nu^\ast\mathcal{O}_C(P_a) \cong \mathcal{O}_{\mathbb{P}^1}([a])$, where $[a]$ is the divisor of the point $t = a$. An isomorphism $\mathcal{O}_C(P_a) \to \mathcal{O}_C(P_b)$ is the multiplication by some $f \in k(t)^\times$. At the points other than $c$ it shows that the divisor of $f$ on $\mathbb{P}^1_k$ is the point $a$ minus the point $b$, up to a multiple of the point $0$. At $c$ both sheaves are $\mathcal{O}_{C, c}$, so $f$ is a unit of $\mathcal{O}_{C, c}$, and $0$ does not occur. So for $a \neq b$ we have $f = \lambda(t - a)/(t - b)$, where a factor with $\infty$ is left out. Then $f'(0)/f(0) = -1/a + 1/b$, with $1/\infty = 0$. This is not $0$ for $a \ne b$, which contradicts $f \in \mathcal{O}_{C, c}$.

   The sheaves $\mathcal{O}_C(P_a)$ have the degree $1$. So the degree is a homomorphism from $\operatorname{Pic}(C)$ onto $\mathbb{Z}$. The class of $\mathcal{O}_C(P_1) \otimes \mathcal{O}_C(P_\infty)^\vee$ is in its kernel and is not $0$. A homomorphism from $\mathbb{Z}$ onto $\mathbb{Z}$ is injective. So $\operatorname{Pic}(C) \not\cong \mathbb{Z}$. This works for $k = \mathbb{F}_2$ too.
3. Let $\mathcal{L}$ have the degree $0$, and fix an isomorphism $\nu^\ast\mathcal{L} \cong \mathcal{O}_{\mathbb{P}^1}$. The tensor product of the injective map $\mathcal{O}_C \to \nu_\ast\mathcal{O}_{\mathbb{P}^1}$ with $\mathcal{L}$ embeds $\mathcal{L}$ into $\nu_\ast\nu^\ast\mathcal{L} \cong \nu_\ast\mathcal{O}_{\mathbb{P}^1}$. Outside $c$ the image is all of it. At $c$ the image is $g\mathcal{O}_{C, c}$, and $g$ generates the module $R = k[t]_{(t)}$ over $R$. So $g$ is a unit of $R$, unique up to units of $\mathcal{O}_{C, c}$. Another isomorphism $\nu^\ast\mathcal{L} \cong \mathcal{O}$ changes $g$ by a constant. Conversely, each unit $g$ of $R$ gives such a sheaf. The product of units belongs to the tensor product. So the kernel of the degree is $R^\times/\mathcal{O}_{C, c}^\times$. The map $g \mapsto g'(0)/g(0)$ is a homomorphism $R^\times \to k$ by the rule for the derivative of a product. It is onto, by $g = 1 + \beta t$, and its kernel is $\mathcal{O}_{C, c}^\times$ by part 1.
:::

::: solution exr:lbd-point-ideal
1. Let $\mathfrak{m}$ be a maximal ideal of $k[x, y]$. Its height is $2$. If $\mathfrak{m}$ were invertible, then $\mathfrak{m}$ would generate a principal ideal in the localization at $\mathfrak{m}$. By @thm:kpit-principal its height would be at most $1$.
2. The scheme $\widetilde{X}$ is covered by two planes. So it is integral and locally factorial, and $\operatorname{Pic} = \operatorname{Cl}$. The divisor $E$ is $\mathbb{P}^1_k$, which is integral. The complement of $E$ is the plane without the origin. Its class group is $0$ and its units are the constants. By @prop:lbd-class-open the group is $\mathbb{Z}E$ without relations.
3. Let $C$ be given by $f = f_m + f_{m + 1} + \cdots$ with forms $f_i$ of degree $i$ and $f_m \neq 0$, $m \geq 1$. On the piece with $y = sx$ the pullback is $x^m(f_m(1, s) + xf_{m + 1}(1, s) + \cdots)$, and $f_m(1, s) \neq 0$. So $b^{-1}(C) = mE + C'$, and $C'$ does not contain $E$. The condition is $m = 1$: the linear part of $f$ is not $0$. These are the curves that are regular at the origin.
:::

::: hint exr:lbd-constant-maps
Which sheaves $\mathcal{O}(d)$ are possible for $\varphi^\ast\mathcal{O}(1)$? How many equations are needed to describe the empty set in $\mathbb{P}^n_k$?
:::

::: solution exr:lbd-constant-maps
We have $\varphi^\ast\mathcal{O}(1) \cong \mathcal{O}(d)$ for some $d \in \mathbb{Z}$ (@cor:lbd-pic-pn). The pullbacks of the coordinates are forms $F_0, \dots, F_m$ of degree $d$ in $S = k[x_0, \dots, x_n]$, and they generate $\mathcal{O}(d)$. So $d \geq 0$.

Suppose that $d > 0$. No point of $\mathbb{P}^n_k$ is a common zero of the $F_i$. By @lem:prj-radical a power of each $x_j$ lies in $I = (F_0, \dots, F_m)$. As $I \subseteq S_+ = (x_0, \dots, x_n)$, the prime $S_+$ is minimal over $I$. By @thm:kpit-height its height is at most $m + 1 \leq n$. But its height is $n + 1$, a contradiction.

So $d = 0$, and the $F_i$ are constants $c_i$, not all $0$. By @thm:lbd-maps $\varphi$ is the composite of $\mathbb{P}^n_k \to \operatorname{Spec} k$ and the rational point $(c_0 : \dots : c_m)$.
:::

::: solution exr:lbd-two-origins
1. Let $X = U_1 \cup U_2$ with $U_i \cong \operatorname{Spec} k[t]$ and $U_1 \cap U_2 = \operatorname{Spec} k[t, t^{-1}]$, glued by the identity. An invertible sheaf is free on each $U_i$, since $k[t]$ is a principal ideal domain. So it is given by a unit $g_{12} = \lambda t^d$. The units on $U_1$ and $U_2$ are the constants. By @prop:lbd-transition the isomorphism class is determined by $d$, each $d$ occurs, and the tensor product adds the $d$. So $\operatorname{Pic}(X) \cong \mathbb{Z}$.
2. The sheaf $\mathcal{O}_X(o_1)$ has the bases $e_1 = t^{-1}$ on $U_1$ and $e_2 = 1$ on $U_2$. So $e_2 = te_1$ and $d = 1$. In the same way $\mathcal{O}_X(o_2)$ has $d = -1$. This fits with $\operatorname{div} t = o_1 + o_2$.
3. The sections of the sheaf with the number $d$ are the pairs $(s_1, s_2)$ of polynomials with $s_1 = t^ds_2$. For $d > 0$ each $s_1$ vanishes at $o_1$, and for $d < 0$ each $s_2$ vanishes at $o_2$. So only $\mathcal{O}_X$ is globally generated. No sheaf $\mathcal{L}$ is ample: let $\mathcal{L}$ have the number $d$ and $\mathcal{F}$ the number $e$. Then $\mathcal{F} \otimes \mathcal{L}^n$ has the number $e + nd$. For $e = 1$ and $d = 0$ this is never $0$, and for $d \ne 0$ it is $0$ for at most one $n$.
:::

::: hint exr:lbd-claborn
For part 1 and $\mathfrak{p} \in T$ take $x \in \mathfrak{p}^{-1}$ with $x \notin A$. Then $x\mathfrak{p}$ is an ideal of $A$. Why is it not contained in $\mathfrak{p}$? For part 2 and $y \in J$ consider the ideal of all $a \in A$ with $ay \in A$.
:::

::: solution exr:lbd-claborn
Parts 1 to 3 use only A7. The statement at the beginning of part 4 is taken from the source, and we do not prove it.

1. Let $\mathfrak{p} \notin T$. Then $B \subseteq A_{\mathfrak{p}}$, so $\mathfrak{p}B \subseteq \mathfrak{p}A_{\mathfrak{p}}$ does not contain $1$. Let $\mathfrak{p} \in T$. Since $\mathfrak{p}^{-1} \neq A$, there is an $x \in \mathfrak{p}^{-1}$ with $x \notin A$. By unique factorization $v_{\mathfrak{q}}(x) \geq 0$ for all $\mathfrak{q} \neq \mathfrak{p}$. So $x \in B$ and $v_{\mathfrak{p}}(x) = -1$. The ideal $x\mathfrak{p}$ of $A$ is not contained in $\mathfrak{p}$, because it contains an element with $v_{\mathfrak{p}} = 0$. So $x\mathfrak{p} + \mathfrak{p} = A$, and $1 = xa + a'$ with $a, a' \in \mathfrak{p}$. This is an element of $\mathfrak{p}B$.
2. Let $y \in J$ and $\mathfrak{a} = \{a \in A : ay \in A\}$. This ideal is the product of the powers $\mathfrak{p}^{-v_{\mathfrak{p}}(y)}$ over the $\mathfrak{p}$ with $v_{\mathfrak{p}}(y) < 0$, and all of these are in $T$. By part 1 $\mathfrak{a}B = B$. So $1 = \sum a_ib_i$ with $a_i \in \mathfrak{a}$ and $b_i \in B$, and $y = \sum (a_iy)b_i$ with $a_iy \in J \cap A$. Hence $J = (J \cap A)B$.

   So each ideal of $B$ is generated by a finitely generated ideal of $A$, and $B$ is Noetherian. It is integrally closed in $K$, since it is an intersection of discrete valuation rings. Let $Q$ be a nonzero prime of $B$ and $\mathfrak{p} = Q \cap A$. Then $Q = \mathfrak{p}B$. So $\mathfrak{p} \neq 0$, and $\mathfrak{p}$ is maximal in $A$. By part 1 $\mathfrak{p} \notin T$. Conversely, let $\mathfrak{p} \notin T$. The ideal $\mathfrak{p}B$ lies in a maximal ideal $Q = \mathfrak{q}B$ with $\mathfrak{q} = Q \cap A \supseteq \mathfrak{p}$. So $\mathfrak{q} = \mathfrak{p}$, and $\mathfrak{p}B$ is maximal. Hence all nonzero primes are maximal. Since $T$ does not contain all maximal ideals, $B \neq K$. So $B$ is a Dedekind domain.
3. The rule $I \mapsto IB$ is a homomorphism from the fractional ideals of $A$ to those of $B$. It is onto by part 2 and unique factorization, and it maps principal ideals to principal ideals. So $\operatorname{Cl}(A) \to \operatorname{Cl}(B)$ is defined and onto. The classes of $\mathfrak{p} \in T$ go to $0$. Let $IB = xB$ with $x \in K^\times$, and $x^{-1}I = \prod \mathfrak{p}^{n_{\mathfrak{p}}}$. Then $\prod_{\mathfrak{p} \notin T}(\mathfrak{p}B)^{n_{\mathfrak{p}}} = B$, so $n_{\mathfrak{p}} = 0$ for $\mathfrak{p} \notin T$. So $[I]$ is in the subgroup that the $[\mathfrak{p}]$ with $\mathfrak{p} \in T$ generate.
4. Let $G$ be an abelian group. For $G = 0$ take $\mathbb{Z}$. For $G \ne 0$ write $G \cong F/H$ with a free abelian group $F$ and a subgroup $H \neq F$. Take $A$ with $\operatorname{Cl}(A) \cong F$ from the source. Let $T$ be the set of the maximal ideals whose class is in $H \setminus \{0\}$. Their classes are all elements of $H$ except $0$, so they generate $H$. A class outside $H$ contains a maximal ideal, so $T$ is not the set of all maximal ideals. By part 3 $\operatorname{Cl}(B) \cong F/H \cong G$.

In [@claborn1966] the domain $A$ comes from a polynomial ring in infinitely many variables over a Krull domain with a free class group. A set of prime elements is inverted there, so that all remaining nonzero primes are maximal and the class group does not change. The passage from $F$ to $F/H$ is also in the source, for Krull domains.
:::
