---
title: Solutions
---

## Check yourself

::: answer chk:cgal-discriminant
1. Here $p = -4$ and $q = 1$, so $\Delta = -4(-4)^3 - 27 = 256 - 27 = 229$. It is positive, so the cubic has three real roots.
2. From the roots, $\delta = i - (-i) = 2i$ and $\Delta = \delta^2 = -4$. From the formula, $b^2 - 4ac = 0 - 4 = -4$.
3. Here $n = 4$, so the sign is $(-1)^6 = 1$, and $a = 1$. The product of the roots is $d = -2$, so $\prod f'(\alpha_i) = 4^4(-2)^3 = -2048$. This is negative, so it is not a square in $\mathbb{Q}$, and $\operatorname{Gal}(f)$ does not lie in $A_4$ by @thm:cgal-discriminant-square.
:::

::: answer chk:cgal-cubics
1. The only possible rational roots are $\pm 1$, and $f(1) = -3$, $f(-1) = 1$. So the cubic is irreducible. Its discriminant is $-4(-3)^3 - 27 = 81 = 9^2$, so the group is $A_3$ by @thm:cgal-cubic.
2. The cubic stays irreducible over $K = \mathbb{Q}(\sqrt{-3})$: a root in $K$ would have degree at most 2 over $\mathbb{Q}$, but $\sqrt[3]{2}$ has degree 3. Its discriminant $-108 = (6\sqrt{-3})^2$ is a square in $K$. So the group over $K$ is $A_3$.
3. No. The group $A_3$ needs $\Delta$ to be a square in $\mathbb{Q}$, and squares of rationals are not negative.
:::

::: answer chk:cgal-quartics
1. Here $a = c = 0$, $b = 4$ and $d = 2$, so $R = x^3 - 4x^2 - 8x + 32 = (x - 4)(x^2 - 8)$ and $\Delta = \Delta(R) = (4 - 2\sqrt2)^2(4 + 2\sqrt2)^2(4\sqrt2)^2 = 64 \cdot 32 = 2048$ by @thm:cgal-quartic. The quartic is irreducible by Eisenstein at 2. The cubic $R$ has one rational root $t = 4$. Then $t^2 - 4d = 8$ and $8 \cdot 2048 = 128^2$, and $a^2 - 4(b - t) = 0$. Both are good, so $G = C_4$ by @prop:cgal-c4-d4.
2. The roots are $\pm\beta, \pm\gamma$ with $\beta^2 + \gamma^2 = -b$. Pairing $\beta$ with $-\beta$ gives $\theta = -\beta^2 - \gamma^2 = b$, a root of $R$ in $K$. So $R$ has a root in $K$, and @thm:cgal-quartic puts $G$ inside $V_4$ or a conjugate of $D_4$.
3. The five transitive subgroups are $S_4$, $A_4$, $D_4$, $C_4$ and $V_4$, up to conjugacy. A 4-cycle is odd, so $D_4$ and $C_4$ are not in $A_4$. The ones inside $A_4$ are $A_4$ and $V_4$.
:::

::: answer chk:cgal-reduction
1. Modulo 11, $x^3 - 2 = (x + 4)(x^2 - 4x + 5)$, with the quadratic irreducible. The pattern is $1\,2$, and the Frobenius permutation is a transposition. Modulo 13 the cubic is irreducible, since 2 is not a cube modulo 13. The pattern is $3$, and the Frobenius permutation is a 3-cycle. Both lie in $S_3$, the group of $x^3 - 2$.
2. A prime $p \geq 5$ does not divide $\Delta$. By @thm:cgal-dedekind the pattern is the cycle type of an element of $V_4$, so it is $1\,1\,1\,1$ or $2\,2$. Neither is the pattern $4$, so $f$ is reducible modulo $p$.
3. The group $C_4$ consists of the identity, two 4-cycles and one product of two transpositions. So the patterns are $1\,1\,1\,1$, $4$ and $2\,2$. The patterns $1\,1\,2$ and $1\,3$ never occur.
:::

::: answer chk:cgal-chebotarev
1. The group of $x^4 + 1$ is $V_4$, so the density is $1/4$ by @cor:cgal-frobenius-density. The quartic splits modulo an odd $p$ exactly when $\mathbb{F}_p$ contains a root of $x^4 + 1$, a primitive 8th root of unity. That happens when $8 \mid p - 1$, so the primes are those with $p \equiv 1 \pmod 8$.
2. The group $A_3$ has the identity and two 3-cycles. So the pattern $1\,1\,1$ has density $1/3$, the pattern $3$ has density $2/3$, and the pattern $1\,2$ never occurs.
3. By @thm:cgal-dedekind, $G$ contains a 3-cycle and a 4-cycle. So $12$ divides $\lvert G\rvert$, and $G$ contains an odd permutation. The only such subgroup of $S_4$ is $S_4$.
:::

::: answer chk:cgal-resolvents
1. A permutation fixes $x_1 + x_2$ exactly when it maps $\{1, 2\}$ to itself. So the stabilizer is $\langle (12), (34) \rangle$, of order 4, and $R_F$ has degree $24/4 = 6$. Its roots are the six sums $\alpha_i + \alpha_j$.
2. No. By @prop:cgal-resolvent-root, a simple rational root would put $G$ inside a conjugate of $\langle (12), (34) \rangle$. That group keeps a pair of indices together, so it is not transitive. But the group of an irreducible quartic is transitive.
3. The 4-cycle $k \mapsto 2k$ lies in $F_{20}$ and is odd. So $F_{20} \not\subseteq A_5$, and $F_{20} \cap A_5$ has index 2 in $F_{20}$, so order 10. It contains the five translations and the five maps $k \mapsto -k + b$. Each of these maps fixes one point and swaps two pairs, so it is even. These ten maps are the symmetries of the pentagon, the group $D_5$.
:::

::: answer chk:cgal-inverse
1. Here $A = C_5$, so $r = 1$ and $n_1 = 5$. The smallest prime $p \equiv 1 \pmod 5$ is $p = 11$. The proof uses $\mathbb{Q}(\zeta_{11})$, with group $(\mathbb{Z}/11)^\times \cong C_{10}$, and takes $E$ to be the fixed field of its subgroup of order 2. That field is $\mathbb{Q}(\zeta_{11} + \zeta_{11}^{-1})$, of degree 5.
2. With $p_1 = p_2 = p$ the group would be $(\mathbb{Z}/p)^\times$ or $(\mathbb{Z}/p^2)^\times$, which is cyclic for an odd prime $p$. A quotient of a cyclic group is cyclic, so $C_2 \times C_2$ is not a quotient. The proof needs the product of two groups, which the distinct primes give through @prop:rcrt-units-product.
3. Yes. It comes from the general quartic $x^4 - t_1x^3 + t_2x^2 - t_3x + t_4$ at $t = (0, 0, 0, 1)$, and its group is $V_4$. This is no contradiction. Hilbert's theorem says that the group stays $S_4$ for many specializations, not for all of them.
:::

## Exercises

::: solution exr:cgal-x3-9x-9
It is irreducible by Eisenstein at 3. Here $p = -9$ and $q = 9$, so $\Delta = -4(-729) - 27 \cdot 81 = 2916 - 2187 = 729 = 27^2$. So the group is $A_3$ by @thm:cgal-cubic. Since $\Delta > 0$, all three roots are real.
:::

::: solution exr:cgal-x3-3x-3
Here $p = -3$ and $q = 3$, so $\Delta = 108 - 243 = -135 = -15 \cdot 3^2$. The cubic is irreducible by Eisenstein at 3. The discriminant is not a square, so the group over $\mathbb{Q}$ is $S_3$. Since $\Delta < 0$ there is one real root.

Over $K = \mathbb{Q}(\sqrt{-15})$ the cubic stays irreducible, since a root in $K$ would have degree at most 2 over $\mathbb{Q}$. Now $\Delta = (3\sqrt{-15})^2$ is a square in $K$, so the group over $K$ is $A_3$.
:::

::: solution exr:cgal-x3-2-patterns
Modulo 17 the cubic is $(x - 8)(x^2 + 8x - 4)$, since $8^3 = 512 = 30 \cdot 17 + 2$ and the quadratic has no root. The pattern is $1\,2$, a transposition. Modulo 19 the cubic is irreducible, since 2 is not a cube modulo 19, so the pattern is $3$, a 3-cycle. Modulo 43 it has the three roots $-9$, $-11$ and $20$, so the pattern is $1\,1\,1$, the identity. All three cycle types occur in $S_3$.
:::

::: solution exr:cgal-x4-plus-3
Here $a = b = c = 0$ and $d = 3$. The formula gives $R = x^3 - 12x = x(x^2 - 12)$, with the one rational root $t = 0$. The discriminant is $256 \cdot 27 = 6912 = 2^8 \cdot 3^3$, which is not a square. The quartic is irreducible by Eisenstein at 3.

So we are in step 6 of @alg:cgal-quartic. Here $a^2 - 4(b - t) = 0$ is good, but $t^2 - 4d = -12$ is not a square, and $-12 \cdot 6912 < 0$ is not a square either. So $G = D_4$.
:::

::: solution exr:cgal-x4-5x-5
It is irreducible by Eisenstein at 5. Here $a = b = 0$, $c = d = 5$, so $R = x^3 - 20x - 25 = (x - 5)(x^2 + 5x + 5)$. The quadratic has discriminant 5, so $t = 5$ is the one rational root. The discriminant $5^3 \cdot 11^2$ is not a square.

Then $t^2 - 4d = 5$ and $a^2 - 4(b - t) = 20$. Here $5\Delta = (5^2 \cdot 11)^2$ and $20\Delta = (2 \cdot 5^2 \cdot 11)^2$. Both are good, so $G = C_4$ by @prop:cgal-c4-d4.
:::

::: solution exr:cgal-cyclic-cubic-7
Let $\zeta = e^{2\pi i/7}$, so $c_k = \zeta^k + \zeta^{-k}$. Then $c_1 + c_2 + c_3 = \zeta + \dots + \zeta^6 = -1$. Also $c_1c_2 = c_1 + c_3$, $c_1c_3 = c_2 + c_3$ and $c_2c_3 = c_1 + c_2$, so $c_1c_2 + c_1c_3 + c_2c_3 = 2(c_1 + c_2 + c_3) = -2$. And $c_1c_2c_3 = (c_1 + c_3)c_3 = c_2 + c_3 + (c_1 + 2) = 1$, using $c_3^2 = c_6 + 2 = c_1 + 2$. So the $c_k$ are the roots of $x^3 + x^2 - 2x - 1$.

Next, $c_1^2 - 2 = \zeta^2 + \zeta^{-2} = c_2$, and likewise $c_2^2 - 2 = \zeta^4 + \zeta^{-4} = c_3$. So $\mathbb{Q}(c_1)$ contains all three roots and is the splitting field. The cubic has no rational root, since $f(1) = -1$ and $f(-1) = 1$, so it is irreducible and this field has degree 3. So the group has order 3 and is $A_3$. This agrees with @thm:cgal-cubic, since $\Delta = 49 = 7^2$ is a square.
:::

::: solution exr:cgal-c3-c3
The discriminant of $f_1f_2$ is $\Delta(f_1)\Delta(f_2)\operatorname{Res}(f_1, f_2)^2 = 49 \cdot 81$, since its $\delta$ is the product of the root differences of $f_1$, those of $f_2$, and the differences $\alpha_i - \beta_j$ across. So 13 does not divide it, and $f_1f_2$ has distinct roots. The pattern of $f_1f_2$ modulo 13 is $1\,1\,1\,3$. By @thm:cgal-dedekind the group of $f_1f_2$ contains an element $\sigma$ that fixes the three roots of $f_1$ and moves the roots of $f_2$ in a 3-cycle.

If $L_1 = L_2$, then $\sigma$ fixes $L_1$, so it fixes $L_2$ and the roots of $f_2$. That is false, so $L_1 \neq L_2$. Then $L_1 \cap L_2$ is a proper subfield of $L_1$, and $[L_1 : \mathbb{Q}] = 3$ is prime, so $L_1 \cap L_2 = \mathbb{Q}$. The splitting field of $f_1f_2$ is $L_1L_2$. Its group maps to $\operatorname{Gal}(L_1/\mathbb{Q}) \times \operatorname{Gal}(L_2/\mathbb{Q}) \cong C_3 \times C_3$ by restriction, and the map is injective. The order $[L_1L_2 : \mathbb{Q}]$ divides 9, since the restriction map is injective, and exceeds 3, since $L_1L_2 \neq L_2$. So it is 9. So the group is $C_3 \times C_3$.
:::

::: solution exr:cgal-a4-patterns
The discriminant is $576^2 = 2^{12} \cdot 3^4$, so every prime $p \geq 5$ is allowed in @thm:cgal-dedekind. The group is $A_4$, whose elements are the identity, eight 3-cycles and three products of two transpositions. None is a 4-cycle, so the pattern is never $4$ and $f$ is reducible modulo $p$. The patterns are $1\,1\,1\,1$, $1\,3$ and $2\,2$, with densities $1/12$, $2/3$ and $1/4$ by @cor:cgal-frobenius-density.
:::

::: solution exr:cgal-guess-from-shares
The test counts the patterns $1\,1\,1\,1$, $1\,1\,2$, $2\,2$, $1\,3$ and $4$ over the first 2000 primes, leaving out the primes that divide $\Delta$.

| $f$ | counts | primes used | nearest group |
| --- | --- | --- | --- |
| $x^4 - x - 1$ | 69, 517, 247, 673, 493 | 1999 | $S_4$ |
| $x^4 + 8x + 12$ | 167, 0, 497, 1334, 0 | 1998 | $A_4$ |
| $x^4 + 1$ | 486, 0, 1513, 0, 0 | 1999 | $V_4$ |
| $x^4 - 4x^2 + 2$ | 500, 0, 494, 0, 1005 | 1999 | $C_4$ |
| $x^4 - 2$ | 236, 508, 755, 0, 500 | 1999 | $D_4$ |

Scaled to a total of 24, the shares of the cycle types are these. $S_4$ gives 1, 6, 3, 8, 6 and $A_4$ gives 2, 0, 6, 16, 0. $D_4$ gives 3, 6, 9, 0, 6, $C_4$ gives 6, 0, 6, 0, 12, and $V_4$ gives 6, 0, 18, 0, 0. For $x^4 - 2$, the counted shares are 0.118, 0.254, 0.378, 0 and 0.250. They lie close to the $D_4$ shares 0.125, 0.25, 0.375, 0 and 0.25. In each row the nearest group is the one that `Group` returns. The zeros by themselves rule out most groups. For $x^4 + 8x + 12$, the zeros at $1\,1\,2$ and $4$ leave only $A_4$ and $V_4$, and the many 3-cycles exclude $V_4$.
:::

::: solution exr:cgal-lean-cubic-disc
The definition `Cubic.discr` is the formula of @prop:cgal-cubic-formula in the four fields. Unfolding it leaves arithmetic, which `norm_num` does.

```lean
example : (⟨1, 0, -3, 1⟩ : Cubic ℚ).discr = 81 := by
  norm_num [Cubic.discr]
```

Mathlib also proves that `Cubic.discr` equals the product of the squared root differences, in `Cubic.discr_eq_prod_three_roots`. That is the link to @def:cgal-discriminant.
:::

::: solution exr:cgal-biquadratic
Here $a = c = 0$, so the formula gives $R = x^3 - bx^2 - 4dx + 4bd = (x - b)(x^2 - 4d)$. By @prop:cgal-cubic-formula with $f'(\alpha) = 4\alpha^3 + 2b\alpha$, the product of the $f'(\alpha_i)$ is $16d$ times $\prod(2\alpha_i^2 + b)$. The numbers $2\alpha^2 + b$ are $\pm\sqrt{b^2 - 4d}$, each twice, so that product is $(b^2 - 4d)^2$, and $\Delta = 16d(b^2 - 4d)^2$.

If $d$ is a square, $R$ has three roots in $\mathbb{Q}$, so $G = V_4$. Otherwise $R$ has the one root $t = b$, and $t^2 - 4d = b^2 - 4d$, $a^2 - 4(b - t) = 0$. Now $b^2 - 4d$ is not a square, since otherwise $f$ would factor as a product of two quadratics in $x^2$, and it is not 0, since $f$ has distinct roots. So it is good exactly when $(b^2 - 4d)\Delta = 16d(b^2 - 4d)^3$ is a square, that is, when $d(b^2 - 4d)$ is a square. Then $G = C_4$, and otherwise $G = D_4$, by @prop:cgal-c4-d4.
:::

::: solution exr:cgal-trinomial
For a root $\alpha$, $\alpha f'(\alpha) = n\alpha^n + a\alpha = n(-a\alpha - b) + a\alpha = -(n - 1)a\alpha - nb$. Suppose first that $ab \neq 0$, and put $c = (n - 1)a$. Then
$$ \prod_i \alpha_if'(\alpha_i) = \prod_i(-c\alpha_i - nb) = c^n\prod_i\Big(-\frac{nb}{c} - \alpha_i\Big) = c^nf\Big(-\frac{nb}{c}\Big) . $$
Multiplying out, $c^nf(-nb/c) = (-1)^nn^nb^n - nbac^{n-1} + bc^n = (-1)^nn^nb^n - b(n - 1)^{n-1}a^n$. Also $\prod\alpha_i = (-1)^nb$. Dividing,
$$ \prod_i f'(\alpha_i) = n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n , $$
and @prop:cgal-cubic-formula gives the formula. Both sides are polynomials in $a$ and $b$ that agree whenever $ab \neq 0$, so they agree everywhere.

For $n = 2$ the formula gives $-(4b - a^2) = a^2 - 4b$. For $n = 3$ it gives $-(27b^2 + 4a^3)$, the formula $-4p^3 - 27q^2$ with $p = a$, $q = b$.
:::

::: solution exr:cgal-sn-every-n
1. The leading coefficient is $-15 + 10 + 6 = 1$. Modulo 2, $-15 \equiv 1$ and $10 \equiv 6 \equiv 0$, so $f \equiv f_2$. In the same way $f \equiv f_3 \pmod 3$ and $f \equiv f_5 \pmod 5$. Irreducible polynomials of each degree exist over each $\mathbb{F}_p$ by @thm:ffld-factor-xq, so $f_2, f_3, f_5$ exist. For $f_5$, write $n - 2$ as one odd number or as $1 + (n - 3)$, and pick distinct factors.
2. Each of $f_2, f_3, f_5$ has distinct irreducible factors modulo its prime, so it has distinct roots there, and $p \nmid \Delta(f)$ for $p = 2, 3, 5$. Modulo 2 the pattern is $n$, so $f$ is irreducible and $G$ contains an $n$-cycle. So $G$ is transitive. Modulo 3 the pattern is $1\,(n - 1)$, which gives an $(n - 1)$-cycle. Modulo 5 the pattern is $2$ plus odd parts, which gives $\sigma$ with one 2-cycle and odd cycles. If $m$ is the least common multiple of the odd parts, then $\sigma^m$ is a transposition.
3. The $(n - 1)$-cycle fixes one point $i$ and moves the others in one cycle. So the stabilizer of $i$ is transitive on the other points, and with the transitivity of $G$ this makes $G$ transitive on ordered pairs of distinct points. Conjugating the transposition $(jk)$ by an element that sends $j, k$ to any $j', k'$ gives $(j'k')$. So $G$ contains every transposition, and $G = S_n$ by @prop:alt-transpositions-generate.
:::

::: solution exr:cgal-q8
1. Let $N$ be the norm from $K$ to $\mathbb{Q}(\sqrt 3)$, the product of an element and its image under $s$. Then $N(u) = (2 + \sqrt 2)(2 - \sqrt 2)(3 + \sqrt 3)^2 = 2(3 + \sqrt 3)^2$. If $u = w^2$ with $w \in K$, then $N(u) = N(w)^2$ is a square in $\mathbb{Q}(\sqrt 3)$. Then $2$ would be a square in $\mathbb{Q}(\sqrt 3)$, which is false. So $x^2 - u$ is irreducible over $K$, and $[L : \mathbb{Q}] = 8$.
2. Let $t$ change the sign of $\sqrt 3$. Then $u\,s(u) = 2(3 + \sqrt 3)^2$, $u\,t(u) = 6(2 + \sqrt 2)^2$ and $u\,st(u) = 12$. So
$$ s(u) = \Big(\frac{\sqrt 2(3 + \sqrt 3)}{a}\Big)^2, \quad t(u) = \Big(\frac{\sqrt 6(2 + \sqrt 2)}{a}\Big)^2, \quad st(u) = \Big(\frac{2\sqrt 3}{a}\Big)^2 . $$
The minimal polynomial of $a$ over $\mathbb{Q}$ has the roots $\pm\sqrt{u}$ and $\pm$ the square roots of the conjugates of $u$. All of them lie in $L$, and $L = \mathbb{Q}(a)$ since $K \subseteq \mathbb{Q}(a)$ by degree. So $L$ is a splitting field, and $L/\mathbb{Q}$ is Galois.
3. An element $\rho$ that restricts to $s$ on $K$ sends $a$ to a square root of $s(u)$, so $\rho(a) = \varepsilon\sqrt 2(3 + \sqrt 3)/a$ with $\varepsilon = \pm 1$. Then
$$ \rho^2(a) = \frac{\varepsilon\rho(\sqrt 2)(3 + \sqrt 3)}{\rho(a)} = \frac{-\varepsilon\sqrt 2(3 + \sqrt 3)\,a}{\varepsilon\sqrt 2(3 + \sqrt 3)} = -a . $$
The same computation works over $t$ and $st$, since $t$ and $st$ change the sign of $\sqrt 6$ and $\sqrt 3$ in the formulas. So the six elements that move $K$ all have square $z\colon a \mapsto -a$, which fixes $K$. The group has order 8, and its only element of order 2 is $z$. It is not cyclic, since it has six elements of order 4 and none of order 8. The groups of order 8 with one element of order 2 are $C_8$ and $Q_8$, so the group is $Q_8$.
:::

::: solution exr:cgal-stickelberger
Since $p \nmid \Delta(f)$, the reduction $\bar f$ has distinct roots in a splitting field $\bar L$ over $\mathbb{F}_p$. The group $\operatorname{Gal}(\bar L/\mathbb{F}_p)$ is generated by $x \mapsto x^p$ (@thm:ffld-galois-cyclic). This map permutes the roots of each irreducible factor of degree $k$ in one $k$-cycle, so its sign is $(-1)^{n-r}$. The proof of @thm:cgal-discriminant-square shows that $\bar\delta$ is fixed by an element exactly when the element is even, since $\bar\delta \neq -\bar\delta$. So $\Delta(f) \bmod p = \bar\delta^2$ is a square in $\mathbb{F}_p$ exactly when $\bar\delta \in \mathbb{F}_p$, exactly when $n - r$ is even.

For $x^3 - 2$ we have $\Delta = -108$. Modulo 5, $-108 \equiv 2$, not a square, and $x^3 - 2 = (x + 2)(x^2 - 2x - 1)$ has $r = 2$, so $n - r = 1$ is odd. Modulo 7, $-108 \equiv 4 = 2^2$, and $x^3 - 2$ is irreducible, so $r = 1$ and $n - r = 2$ is even.
:::

::: solution exr:cgal-frobenius-divisions
1. If $\tau = g\sigma g^{-1}$, then $\langle\tau\rangle = g\langle\sigma\rangle g^{-1}$, so conjugate elements lie in one division. So a division is a union of classes. If $\langle\sigma\rangle = g\langle\tau\rangle g^{-1}$, then $\sigma = g\tau^kg^{-1}$ with $k$ prime to the order of $\tau$. Each cycle of $\tau$ has a length $\ell$ that divides that order, so $\tau^k$ moves the same points in cycles of length $\ell$. So $\tau^k$ and $\sigma$ have the cycle type of $\tau$.
2. In $S_n$ two permutations with the same cycle type are conjugate (@thm:alt-conjugacy). By part 1, $\sigma$ has the cycle type of $\tau$, so $\sigma$ and $\tau$ are conjugate.
3. The group $C_5 = \langle\sigma\rangle$ is abelian, so it has five classes, one per element. Its divisions are $\{1\}$ and $\{\sigma, \sigma^2, \sigma^3, \sigma^4\}$, since all four generate the same subgroup. Frobenius's theorem gives the densities $1/5$ and $4/5$, and so the shares of the patterns $1^5$ and $5$. Chebotarev's theorem gives the density $1/5$ to each $\sigma^k$ separately, so it tells the four classes of the second division apart.
:::

::: solution exr:cgal-hilbert-x5-x-t
1. Modulo 2, $x^5 - x - 1 = (x^2 + x + 1)(x^3 + x^2 + 1)$, with both factors irreducible, since neither has a root in $\mathbb{F}_2$. Modulo 3 it is irreducible. Neither 2 nor 3 divides $2869$. So $f_1$ is irreducible over $\mathbb{Q}$, and by @thm:cgal-dedekind $G$ contains a 5-cycle and an element $\sigma$ of type $2\,3$. Then $\sigma^3$ is a transposition. A 5-cycle and a transposition generate $S_5$, as in @ex:cgal-quintic-s5. So $G = S_5$.
2. $f_0 = x(x^4 - 1)$, and $f_{30}(2) = 32 - 2 - 30 = 0$, so $f_{30} = (x - 2)(x^4 + 2x^3 + 4x^2 + 8x + 15)$. Both are reducible, so their groups are not transitive and not $S_5$.
:::
