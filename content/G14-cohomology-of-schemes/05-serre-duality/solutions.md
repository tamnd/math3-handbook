---
title: Solutions
---

## Check yourself

::: answer chk:sdua-opening

1. For $m = -2, \dots, 2$ we have $h^0 = 0, 0, 1, 3, 6$ and $h^1 = 6, 3, 1, 0, 0$. The numbers $h^1(\mathcal{O}_C(m))$ and $h^0(\mathcal{O}_C(-m))$ agree, so $m' = -m$.
2. $X$ is a surface of degree $2$ in $\mathbb{P}^3$. So $h^1(\mathcal{O}_X(-q)) = 0$ for all $q$ by @thm:cpsp-intersection.
3. The line has no section of $\mathcal{O}(-q)$, and the point has one. So $h^0(\mathcal{O}_X(-q)) = 1$ for all $q \geq 1$. There is no such $\omega$, because $h^1(\omega(q)) = 0$ for all large $q$ by @thm:sfin-serre.
:::

::: answer chk:sdua-ext

1. From $0 \to \mathcal{O}(-1) \to \mathcal{O} \to k(Q) \to 0$ we get the complex $\mathcal{O} \to \mathcal{O}(1)$. It is injective with the cokernel $k(Q)$. So $\mathcal{E}xt^1(k(Q), \mathcal{O}) \cong k(Q)$, and the others are $0$. By @eq:sdua-local-global $\operatorname{Ext}^1(k(Q), \mathcal{O}(m))$ has dimension $1$ for all $m$, and the other groups are $0$. The twist changes nothing, because $\mathcal{O}(m)$ is isomorphic to $\mathcal{O}$ near $Q$.
2. The equation of $L$ gives the complex $\mathcal{O}_{L'} \to \mathcal{O}_{L'}(1)$. It is injective, and its cokernel is $k(Q)$ for the point $Q$ of $L \cap L'$. So only $\mathcal{E}xt^1$ is not $0$, and the dimensions are $0, 1, 0$.
3. The left side is $H^1(\mathcal{O}(m))$, and the right side is $0$. So $m_0 = -1$.
:::

::: answer chk:sdua-projective-space

1. $\mathcal{O}_Z(m) \cong \mathcal{O}_Z$ has $h^0 = s$ and no other cohomology. So $\operatorname{Ext}^n$ has the dimension $s$, and the other groups are $0$. For $n = 2$ the last row of the table in @ex:sdua-ext-point gives $\mathcal{E}xt^2(k(P), \omega) \cong k(P)$ at each of the $s$ points, and the others are $0$.
2. The proof needs $H^{n-i}(P, \mathcal{E}) = 0$ for a sum $\mathcal{E}$ of sheaves $\mathcal{O}(-m)$. For $m = 0$ and $i = n$ the group is $H^0(\mathcal{O}^r) \neq 0$.
3. Only $i = 2$. The last map of the dual of the Koszul complex is $\omega(1)^2 \to \omega(2)$, and its cokernel is $\omega(2)|_L = \mathcal{O}_L(-2)$.
:::

::: answer chk:sdua-dualizing

1. By @eq:sdua-hypersurface $\omega^\circ_X \cong \mathcal{O}_X(-2)$, so $h^0(\omega^\circ_X(2)) = h^0(\mathcal{O}_X) = 1$. But $\omega_{Y_i}(2) \cong \mathcal{O}_{Y_i}(-1)$ has no sections. So the two sheaves are not isomorphic.
2. The group is dual to $H^n(X, \mathcal{F})$. This is $0$, because $\mathcal{F}$ is a sheaf on its support, which has dimension less than $n$ (@prop:drvf-closed, @thm:shfc-vanishing).
3. Here $N = 1$ and $d = 2$. So $\omega^\circ_X \cong \mathcal{O}_X(0) = \mathcal{O}_X$, and $H^0(X, \mathcal{O}_X)$ has dimension $2$.
:::

::: answer chk:sdua-cohen-macaulay

1. Part 2. The ring has dimension $1$, and $(x, y)$ is the annihilator of $x \neq 0$. So it is an associated prime with $\dim B/(x, y) = 0$.
2. The element $x + y + z$ is not $0$ on any axis, and the ring is reduced, so it is a nonzerodivisor. In the quotient $z = -x - y$, and the relations become $xy = 0$, $y^2 = 0$, $x^2 = 0$. So $1, x, y$ is a basis, and the dimension is $3$.
3. Yes. The union is given by one equation, the product of two linear equations. So part 3 of @prop:sdua-cm-rules applies.
:::

::: answer chk:sdua-duality

1. The components have the dimensions $1$ and $0$. The group $H^0(X, \mathcal{O}_X(-q))$ is not $0$, because of the point.
2. They are dual to $H^2(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$, $H^1(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$ and $H^0(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$.
3. The union $D$ is an effective divisor with $\mathcal{O}(D) \cong \mathcal{O}(2)$, and this is ample. So $D$ is connected. Two disjoint lines would be a union of two nonempty closed subsets.
:::

::: answer chk:sdua-computed

1. We need $r = 3$ and $d_1 + d_2 + d_3 = 5$. So the types are $(1, 1, 3)$ and $(1, 2, 2)$, up to order.
2. $\omega_X \cong \mathcal{O}_X(4 - 4) = \mathcal{O}_X$. So $h^2(\mathcal{O}_X) = h^0(\omega_X) = 1$, and $h^1(\mathcal{O}_X) = 0$ by @prop:cpsp-hypersurface.
3. $f_\ast\mathcal{O}(-2)$ has rank $2$, no sections, and $h^1 = 1$. So it is $\mathcal{O}(-2) \oplus \mathcal{O}(-1)$. The other side is $\mathcal{H}om(\mathcal{O} \oplus \mathcal{O}(-1), \mathcal{O}(-2)) = \mathcal{O}(-2) \oplus \mathcal{O}(-1)$.
:::

::: answer chk:sdua-residues

1. $\frac{dz}{z} + \frac{dz}{z - 1}$. Each summand has the residue $-1$ at $\infty$.
2. $\frac{dz}{z} = \frac{du}{2z^2} = \frac{du}{2u}$, so the trace is $2 \cdot \frac{du}{2u} = \frac{du}{u}$. The residue of $\frac{dz}{z}$ at the only point over $0$ is $1$, and the residue of $\frac{du}{u}$ is $1$.
3. All global homomorphisms $\mathcal{O}_C \to \Omega_C$ are multiples of $\omega$. Write $\omega = (c + \cdots)dt$ at $P$ with $c \neq 0$. The condition is $-2 + ac = 0$. So there is one such $a$, namely $a = 2/c$.
:::

::: answer chk:sdua-grothendieck

1. Here $f^!k = \omega_X[n]$, and the formula reads $R\Gamma(X, \mathcal{E}^\vee \otimes \omega_X)[n] \cong \operatorname{Hom}_k(R\Gamma(X, \mathcal{E}), k)$. In degree $-i$ this is $H^{n-i}(X, \mathcal{E}^\vee \otimes \omega_X) \cong H^i(X, \mathcal{E})^\vee$.
2. We have $g^!k = \omega_P[N]$, and $i_\ast i^!$ is $R\mathcal{H}om(\mathcal{O}_X, -)$. So the cohomology sheaf in degree $j$ is $\mathcal{E}xt^{N+j}_P(\mathcal{O}_X, \omega_P)$. It can be nonzero only for $-n \leq j \leq 0$, and in degree $-n$ it is $\omega^\circ_X$.
:::

## Exercises

::: solution exr:sdua-quintic
*Part 1.* By @eq:sdua-hypersurface $\omega^\circ_C \cong \mathcal{O}_C(5 - 3) = \mathcal{O}_C(2)$. So $H^1(\mathcal{O}_C(m))$ is dual to $H^0(\mathcal{O}_C(2 - m))$, and $m' = 2 - m$.

*Part 2.* By @thm:cpsp-intersection $h^0(\mathcal{O}_C(m))$ is the dimension of the space of forms of degree $m$ minus the dimension of the space of forms of degree $m - 5$. For $m = 0, 1, 2, 3, 4$ this is $1, 3, 6, 10, 15$. For $m \geq 3$ it is $\binom{m+2}{2} - \binom{m-3}{2} = 5m - 5$, where the second term is $0$ for $m = 3$ and $m = 4$. For $m < 0$ it is $0$. By part 1 $h^1(\mathcal{O}_C(m)) = h^0(\mathcal{O}_C(2 - m))$. This is $0$ for $m \geq 3$, then $1, 3, 6$ for $m = 2, 1, 0$, and $5(2 - m) - 5 = 5 - 5m$ for $m \leq -1$.
:::

::: solution exr:sdua-point-extension
*Part 1.* $\operatorname{Ext}^i(k(P), \omega_C)$ is dual to $H^{1-i}(k(P))$. So the dimensions are $0$ for $i = 0$ and $1$ for $i = 1$.

*Part 2.* The sheaf $\mathcal{O}_C(-P)$ is invertible. So we get the complex $\mathcal{O}_C \to \mathcal{O}_C(P)$, the inclusion. Hence $\mathcal{E}xt^1(k(P), \mathcal{O}_C) = \mathcal{O}_C(P)/\mathcal{O}_C$, which is isomorphic to $k(P)$, and the other sheaves are $0$. The groups $\operatorname{Ext}^i$ have the dimensions $0$ and $1$ for $i = 0, 1$. This agrees with part 1, because $\omega_C \cong \mathcal{O}_C$ near $P$.

*Part 3.* $0 \to \mathcal{O}_C \to \mathcal{O}_C(P) \to k(P) \to 0$. It does not split, because $\mathcal{O}_C(P)$ is torsion-free and $k(P)$ is not.
:::

::: solution exr:sdua-quadric
*Part 1.* $\omega^\circ_Q \cong \mathcal{O}_Q(-2)$. For $m \geq 0$ we have $h^0(\mathcal{O}_Q(m)) = \binom{m+3}{3} - \binom{m+1}{3} = (m + 1)^2$, and for $m < 0$ it is $0$. All $h^1$ are $0$. By duality $h^2(\mathcal{O}_Q(m)) = h^0(\mathcal{O}_Q(-2 - m))$. This is $(m + 1)^2$ for $m \leq -2$ and $0$ for $m \geq -1$.

*Part 2.* By @exr:smo-products $\Omega_Q$ is the sum of the two pullbacks of $\mathcal{O}(-2)$, so $\omega_Q \cong \mathcal{O}(-2, -2)$. This is $\mathcal{O}_Q(-2)$. By @thm:cech-kunneth $h^0(\mathcal{O}(m, m)) = h^0(\mathcal{O}(m))^2 = (m + 1)^2$ for $m \geq 0$, and $h^2(\mathcal{O}(m, m)) = h^1(\mathcal{O}(m))^2 = (-m - 1)^2$ for $m \leq -2$. And $h^1(\mathcal{O}(m, m)) = 2h^0(\mathcal{O}(m))h^1(\mathcal{O}(m)) = 0$, because one of the factors is always $0$.

*Part 3.* None. Part 1 uses only the degree of the equation.
:::

::: solution exr:sdua-dimension-zero
*Part 1.* $X$ is finite over $k$, so it is projective, and $n = 0$. A coherent sheaf on $X$ is a $B$-module $M$ of finite dimension over $k$. The map $\operatorname{Hom}_B(M, B^\vee) \to \operatorname{Hom}_k(M, k)$, $\varphi \mapsto (m \mapsto \varphi(m)(1))$, is the map of the definition. Its inverse sends $\mu$ to the homomorphism $m \mapsto (b \mapsto \mu(bm))$. So the pairing is perfect.

*Part 2.* Let $\lambda(x^{e-1}) = 1$ and $\lambda(x^j) = 0$ for $j < e - 1$. Then $(x^i\lambda)(x^j)$ is $1$ for $i + j = e - 1$ and $0$ otherwise. So the $x^i\lambda$ are the dual basis in reverse order, and $b \mapsto b\lambda$ is an isomorphism $B \to B^\vee$.

*Part 3.* Let $\mathfrak{n} = (x, y)$. The transpose of the map $B \to B^2$, $b \mapsto (xb, yb)$, is the map $(\lambda, \mu) \mapsto x\lambda + y\mu$ with the image $\mathfrak{n}B^\vee$. So $B^\vee/\mathfrak{n}B^\vee$ is dual to the kernel of $B \to B^2$. This kernel is spanned by $x$ and $y$. So $B^\vee/\mathfrak{n}B^\vee$ has dimension $2$, and $B/\mathfrak{n}B$ has dimension $1$.
:::

::: solution exr:sdua-simple-poles
*Part 1.* $\frac{dz}{z}$ has the residues $1$ at $0$ and $-1$ at $\infty$. The form $\frac{dz}{z^2 + 1}$ has the residues $\frac{1}{2i}$ at $i$ and $-\frac{1}{2i}$ at $-i$. At $\infty$ it is $-\frac{du}{1 + u^2}$ with $u = 1/z$, so there is no pole.

*Part 2.* The sum must be $0$ by @thm:sdua-residues. For the converse take $\sum \frac{c_i\,dz}{z - P_i}$ over all $P_i \neq \infty$. It has the right residues at these points. At $\infty$ it has at most a simple pole with the residue $-\sum c_i$ over the same $i$. This is the right number if $\infty$ is one of the points, and it is $0$ if not. Then there is no pole at $\infty$. The difference of two such forms has only simple poles with the residue $0$, so it has no poles. And $H^0(\mathbb{P}^1, \Omega) = H^0(\mathcal{O}(-2)) = 0$.
:::

::: solution exr:sdua-splitting
*Part 1.* Both sides are additive for direct sums, so let $\mathcal{E} = \mathcal{O}(a)$. Then $\mathcal{E}^\vee(-2) = \mathcal{O}(-a - 2)$. By @cor:cpsp-numbers $h^1(\mathcal{O}(a)) = -a - 1$ for $a \leq -2$, and $0$ otherwise. And $h^0(\mathcal{O}(-a - 2)) = -a - 1$ for $a \leq -2$, and $0$ otherwise.

*Part 2.* Let $\mathcal{E} = \Omega(-D)$. Then $\mathcal{E}^\vee \otimes \Omega = \mathcal{O}(D)$. Its sections are the polynomials in $z$ of degree at most $a$, with the basis $1, z, \dots, z^a$. The pairing of $z^i$ and the class of $z^{-j-1}dz$ is $\operatorname{Res}_0(z^{i-j-1}dz)$. This is $1$ for $i = j$ and $0$ otherwise. So the $a + 1$ classes are linearly independent. By part 1 $h^1(\Omega(-D)) = h^0(\mathcal{O}(D)) = a + 1$. So they form a basis, and $1, z, \dots, z^a$ is the dual basis.
:::

::: solution exr:sdua-embedded-point
*Part 1.* The kernel of $\mathcal{O}_X \to \mathcal{O}_L$ is generated by $x_0$. On the chart $x_1 \neq 0$ the ideal of $X$ contains $x_0/x_1$, so the kernel is $0$ there. On the chart $x_0 \neq 0$ the scheme $X$ is empty. On the chart $x_2 = 1$ the ring is $A/(x_0^2, x_0x_1)$ with $A = k[x_0, x_1]$. There $ax_0 \in (x_0^2, x_0x_1)$ exactly if $a \in (x_0, x_1)$. So the kernel is $A/(x_0, x_1)$, the sheaf $k(P)$.

*Part 2.* The twist by $-q$ does not change $k(P)$. Since $H^0(\mathcal{O}_L(-q)) = 0$, we get $h^0(\mathcal{O}_X(-q)) = h^0(k(P)) = 1$. So condition 2 of @thm:sdua-duality fails with $n = 1$, and $X$ is not Cohen-Macaulay. Outside of $P$ it is the line $L$. So the local ring at $P$, that is $k[x, y]/(x^2, xy)$ at the origin, is not Cohen-Macaulay.

*Part 3.* The sheaf $\mathcal{E}xt^1(\mathcal{O}_L, \omega) = \mathcal{O}_L(1 - 3) = \mathcal{O}_L(-2)$ is the only one that is not $0$ for $L$, and $\mathcal{E}xt^2(k(P), \omega) \cong k(P)$ is the only one for $P$. The long exact sequence @eq:sdua-ext-long gives $\mathcal{E}xt^1(\mathcal{O}_X, \omega) \cong \mathcal{O}_L(-2)$ and $\mathcal{E}xt^2(\mathcal{O}_X, \omega) \cong k(P)$. So $\omega^\circ_X \cong \mathcal{O}_L(-2)$, and exactly the multiples of $x_0$ act as $0$.
:::

::: solution exr:sdua-quartic-cone
*Part 1.* Put $p = s^3t$ and $r = st^3$. Then $pr = s^4t^4$, $p^4 = (s^4)^3t^4$ and $r^4 = s^4(t^4)^3$. So $B/(s^4, t^4)$ is spanned by the classes of $1, p, p^2, p^3, r, r^2, r^3$.

*Part 2.* We have $t^4 \cdot (s^3t)^2 = s^6t^6 = s^4 \cdot (st^3)^2 \in s^4B$. But $(s^3t)^2 = s^4 \cdot s^2t^2$ and $s^2t^2 \notin B$. By the equations of part 1 $B$ is finite over the polynomial ring $k[s^4, t^4]$, so $\dim B = 2$. Since $B$ is an affine domain and $\mathfrak{n}$ is maximal, $\dim B_\mathfrak{n} = 2$ (@prop:nlst-catenary). By part 1 $B_\mathfrak{n}/(s^4, t^4)$ has dimension $0$. If $B_\mathfrak{n}$ were Cohen-Macaulay, then $s^4, t^4$ would be a regular sequence by @prop:sdua-cm-rules. So $(s^3t)^2$ would lie in $s^4B_\mathfrak{n}$. Then $g \cdot (s^3t)^2 \in s^4B$ for some $g$ with constant term $c \neq 0$. The ideal $s^4B$ is spanned by monomials. The part of $g \cdot (s^3t)^2$ of degree $8$ is $c\,s^6t^2$, so $s^6t^2 \in s^4B$, a contradiction.

*Part 3.* An ideal $\mathfrak{p}$ that contains $s^4$ and $t^4$ contains $p$ and $r$ by the equations of part 1, so it is $\mathfrak{n}$. In $B[1/s^4]$ we have $t/s = s^3t/s^4$. So $B[1/s^4] = k[s^4, s^{-4}, t/s]$, which is a localization of a polynomial ring in two variables. The same holds for $t^4$. So all other local rings are regular, and regular local rings are Cohen-Macaulay.
:::

::: solution exr:sdua-product
*Part 1.* By @exr:smo-products $\Omega_Z \cong p^\ast\Omega_X \oplus q^\ast\Omega_Y$. The highest exterior power of a direct sum is the tensor product of the highest exterior powers.

*Part 2.* By @thm:shfc-vanishing the only summand of the Künneth formula in degree $m + n$ is $H^m(X, \omega_X) \otimes H^n(Y, \omega_Y) \cong H^{m+n}(Z, \omega_Z)$. So the linear form is defined. Let $\mathcal{F} = p^\ast\mathcal{E} \otimes q^\ast\mathcal{E}'$. Then $\operatorname{Hom}(\mathcal{F}, \omega_Z)$ is the space $H^0$ of $p^\ast(\mathcal{E}^\vee \otimes \omega_X) \otimes q^\ast(\mathcal{E}'^\vee \otimes \omega_Y)$, which is $\operatorname{Hom}(\mathcal{E}, \omega_X) \otimes \operatorname{Hom}(\mathcal{E}', \omega_Y)$. And $H^{m+n}(Z, \mathcal{F}) = H^m(X, \mathcal{E}) \otimes H^n(Y, \mathcal{E}')$. The pairing sends $(\varphi \otimes \varphi', \alpha \otimes \beta)$ to $\operatorname{tr}_X(\varphi_\ast\alpha)\operatorname{tr}_Y(\varphi'_\ast\beta)$. A tensor product of two perfect pairings of spaces of finite dimension is perfect, as we see in dual bases.

*Part 3.* $\mathcal{O}_Z$ has $h^0 = 1$ and no other cohomology. By @cor:sdua-hodge-symmetry $\omega_Z$ has only $h^2 = 1$. And $\Omega_Z = \mathcal{O}(-2, 0) \oplus \mathcal{O}(0, -2)$ has only $h^1 = 1 + 1 = 2$.
:::

::: solution exr:sdua-omega-endomorphisms
*Part 1.* By @def:sdua-dualizing with $\mathcal{F} = \omega^\circ_X$ the space $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ is dual to $H^n(X, \omega^\circ_X)$. By @thm:sdua-duality with $\mathcal{F} = \mathcal{O}_X$ and $i = n$ the space $\operatorname{Ext}^n(\mathcal{O}_X, \omega^\circ_X) = H^n(X, \omega^\circ_X)$ is dual to $H^0(X, \mathcal{O}_X)$.

*Part 2.* By part 1 it is enough to show that the map is injective. Let $a \in H^0(X, \mathcal{O}_X)$ act as $0$ on $\omega^\circ_X$. Then it acts as $0$ on $H^n(X, \omega^\circ_X)$. The duality with $H^0(X, \mathcal{O}_X)$ is natural in $\mathcal{F} = \mathcal{O}_X$, so the multiplication by $a$ on $H^0(X, \mathcal{O}_X)$ is $0$. It sends $1$ to $a$, so $a = 0$.

*Part 3.* There $\omega^\circ_X \cong \mathcal{O}_L(-2)$, and $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X) = H^0(L, \mathcal{O}_L)$ has dimension $1$. But $H^0(X, \mathcal{O}_X)$ has dimension $2$, by the sequence of @exr:sdua-embedded-point and $H^1(k(P)) = 0$.
:::

::: solution exr:sdua-torsion-free
*Part 1.* Let $\eta$ be the generic point, and let $\mathcal{T}$ be the kernel of the map from $\omega^\circ_X$ to the constant sheaf of its stalk at $\eta$. It is a coherent sheaf, and if $as = 0$ with $a \neq 0$, then $s \in \mathcal{T}(U)$, because $a$ is invertible at $\eta$. The stalk $\mathcal{T}_\eta$ is $0$, so the support of $\mathcal{T}$ is a closed set of dimension less than $n$. By the second question of @chk:sdua-dualizing $\operatorname{Hom}(\mathcal{T}, \omega^\circ_X) = 0$. So the inclusion $\mathcal{T} \to \omega^\circ_X$ is $0$, and $\mathcal{T} = 0$.

*Part 2.* The image of $f$ is closed of dimension $n$, so $f$ is surjective. Let $\xi$ be the generic point of $\mathbb{P}^n_k$ and $F = k(\mathbb{P}^n_k)$. The fibre over $\xi$ is only the generic point of $X$, because the image of a smaller closed subset has a dimension less than $n$. So $(f_\ast\mathcal{O}_X)_\xi = K$, a finite extension of $F$. By @prop:sdua-finite the stalk of $\omega^\circ_X$ at the generic point is $\operatorname{Hom}_F(K, \omega_\xi) \cong \operatorname{Hom}_F(K, F)$. It has the dimension $[K : F]$ over $F$, so it has dimension $1$ over $K$.
:::

::: solution exr:sdua-divisors-quadric
*Part 1.* We use $0 \to \mathcal{O}(-a, -b) \to \mathcal{O}_X \to \mathcal{O}_D \to 0$. Since $D \neq \varnothing$, $(a, b) \neq (0, 0)$ and $h^0(\mathcal{O}(-a, -b)) = 0$. By @thm:cech-kunneth $h^0(\mathcal{O}_X) = 1$ and $h^1(\mathcal{O}_X) = 0$. So $h^0(\mathcal{O}_D) = 1 + h^1(\mathcal{O}(-a, -b))$. For $a, b \geq 1$ the Künneth formula gives $h^1 = 0$, and $h^0(\mathcal{O}_D) = 1$. For $b = 0$ it gives $h^1 = h^1(\mathcal{O}(-a)) = a - 1$, and $h^0(\mathcal{O}_D) = a$. For $a = 0$ we get $h^0(\mathcal{O}_D) = b$.

*Part 2.* If $D$ and $D'$ do not meet, then $D + D'$ is their disjoint union, so $h^0(\mathcal{O}_{D+D'}) \geq 2$. By part 1 $a + a' = 0$ or $b + b' = 0$. So the types are $(a, 0), (a', 0)$ or $(0, b), (0, b')$. All of these occur: take multiples of two different fibres.

*Part 3.* It covers the divisors with $a, b \geq 1$, because these $\mathcal{O}(a, b)$ are ample. The condition is not necessary. One fibre has the type $(1, 0)$, and it is connected.
:::

::: solution exr:sdua-monomial-ideals
*Part 1.* We first see why the Taylor complex is a resolution. Its part of degree $c \in \mathbb{Z}^n$, $c \geq 0$, has a basis vector for each $T$ such that $m_T$ divides $x^c$. These are all subsets of the set of the $i$ with $m_i \mid x^c$. If this set is not empty, we have the complex of a full simplex, and it is exact. If it is empty, only $e_\varnothing$ is left, and $x^c \notin I$.

The dual complex has the basis vector $e_T^\vee$ in the degree $-m_T$. So its part of degree $a$ has one basis vector $x^{a + m_T}e_T^\vee$ for each $T$ such that $a + m_T$ has no negative entry. Here $m_T$ also denotes the exponent. The differential goes from $T$ to the sets $T \cup \{i\}$ with the signs of a simplicial complex. If $a \geq 0$, all $T$ occur, and the complex is exact for $r \geq 1$.

*Part 2.* The program computes this complex for each $a$ and adds up. The function `cech.Cohomology` is the one of Chapter 2.

```go file=examples/G14/duality/duality.go region=ext
// Ext returns the dimensions over F_p of the parts of degree d of Ext^i_A(A/I, A) for i = 0, 1, ..., where I is
// generated by the monomials with the given exponents.
func Ext(p, d int, ideal [][]int) []int {
    h := make([]int, len(ideal)+1)
    low, high := lowest(ideal), make([]int, len(ideal[0]))
    for j := range high {
        high[j] = d - sum(low) + low[j]
    }
    walk(low, high, func(a []int) {
        if sum(a) == d {
            for i, dim := range part(p, a, ideal) {
                h[i] += dim
            }
        }
    })
    return h
}

// part returns the part of the exponent a. The Taylor resolution of A/I has a generator e_T for each set T of monomials,
// in the degree of their least common multiple. The part a of its dual has a basis vector for each T such that a plus
// the exponent of the least common multiple has no negative entry.
func part(p int, a []int, ideal [][]int) []int {
    if slices.Min(a) >= 0 {
        return nil // each set T occurs, also the empty one, and the complex is exact
    }
    return append([]int{0}, cech.Cohomology(p, len(ideal), func(set int) bool {
        for j := range a {
            lcm := 0
            for i, g := range ideal {
                if set&(1<<i) != 0 {
                    lcm = max(lcm, g[j])
                }
            }
            if a[j]+lcm < 0 {
                return false
            }
        }
        return true
    })...)
}
```

The degrees $-6 \leq d \leq 0$ show which modules are $0$. By part 1 the part of degree $a$ depends only on the numbers $\min(a_i, 0)$, and it is $0$ if one $-a_i$ is larger than all exponents of $x_i$ in the $m_T$. For our ideals the numbers $a_i$ are at least $-2$ for the first two ideals, and at least $-1$ for the others. So a module that is not $0$ has a nonzero part in this range. The program ran for $-6 \leq d \leq 3$ over $\mathbb{F}_2$ and $\mathbb{F}_5$, with the same results.

| ideal | $\dim B$ | $\operatorname{Ext}^i_A(B, A) \neq 0$ | dimension in degree $d$ |
| --- | --- | --- | --- |
| $(x^2, xy)$ | $1$ | $i = 1$ | $1$ for $d \geq -1$ |
| | | $i = 2$ | $1$ for $d = -3$ |
| $(x^2, xy, y^2)$ | $0$ | $i = 2$ | $2$ for $d = -3$, $1$ for $d = -2$ |
| $(xy, yz, zx)$ | $1$ | $i = 2$ | $2$ for $d = -3$, $3$ for $d \geq -2$ |
| $(xz, xw, yz, yw)$ | $2$ | $i = 2$ | $2(d + 3)$ for $d \geq -2$ |
| | | $i = 3$ | $1$ for $d = -4$ |
| $(ab, bc, cd, de, ea)$ | $2$ | $i = 3$ | $1$ for $d = -5$, $5(d + 5)$ for $d \geq -4$ |

The rows agree with the text. The first one is the local situation of @exr:sdua-embedded-point. The second one is in @exr:sdua-dimension-zero, the third one in @ex:sdua-three-axes, and the fourth one in @eq:sdua-planes-omega.

*Part 3.* Let $N$ be the number of the variables. At the origin $B$ is Cohen-Macaulay exactly if $\operatorname{Ext}^i_A(B, A) = 0$ there for $i > N - \dim B$ (@thm:sdua-cm-ext). A graded module that is not $0$ is not $0$ at the origin. So the second, the third and the fifth ring are Cohen-Macaulay, and the first and the fourth are not.
:::

::: solution exr:sdua-finite-free
*Part 1.* Let $M \neq 0$. In the proof of @thm:sdua-cm-ext we found a free resolution $0 \to F_p \to \cdots \to F_0 \to M \to 0$ of finite length with matrices whose entries lie in the maximal ideal $\mathfrak{m}$. Let $F_p \neq 0$. If $p > 0$, then $\operatorname{Ext}^p_A(M, A)$ is the cokernel of $F_{p-1}^\vee \to F_p^\vee$. The image lies in $\mathfrak{m}F_p^\vee \neq F_p^\vee$. So $\operatorname{Ext}^p_A(M, A) \neq 0$, against the hypothesis. So $p = 0$, and $M \cong F_0$.

*Part 2.* By @prop:sfin-ample-finite $\mathcal{L} = \pi^\ast\mathcal{O}(1)$ is ample, and by @thm:lbd-ample $\mathcal{L}^m$ is very ample for some $m \geq 1$. So $X$ is a closed subscheme of some $\mathbb{P}^N_k$ with $\mathcal{O}_X(1) = \mathcal{L}^m$. Let $\mathcal{E} = \pi_\ast\mathcal{O}_X$. By @cor:cech-affine-morphism and the projection formula (@prop:cech-projection)
$$ H^i(X, \mathcal{L}^{-mq}) \cong H^i(P, \mathcal{E}(-mq)) . $$
By @thm:sdua-projective-space this is dual to $\operatorname{Ext}^{n-i}_P(\mathcal{E}(-mq), \omega_P)$. By @prop:sdua-ext-twist it is $H^0(P, \mathcal{E}xt^{n-i}(\mathcal{E}, \omega_P)(mq))$ for all large $q$. This twisted sheaf is globally generated for large $q$. So the group is $0$ for all large $q$ exactly if $\mathcal{E}xt^{n-i}(\mathcal{E}, \omega_P) = 0$. For $j > n$ the sheaf $\mathcal{E}xt^j(\mathcal{E}, \omega_P)$ is always $0$, because $\operatorname{Ext}^{j}_P(\mathcal{E}(-mq), \omega_P) = 0$ in the same way.

By @thm:sdua-duality $X$ is Cohen-Macaulay exactly if this holds for all $i < n$, that is, if $\mathcal{E}xt^j(\mathcal{E}, \omega_P) = 0$ for all $j > 0$. The stalks are the groups $\operatorname{Ext}^j_A(\mathcal{E}_y, A)$ with the regular local rings $A = \mathcal{O}_{P, y}$. By part 1 they are $0$ for all $j > 0$ and all $y$ exactly if all $\mathcal{E}_y$ are free. For a coherent sheaf this means that $\mathcal{E}$ is locally free.

*Part 3.* The equation of $X$ is $cx_{n+1}^d + \cdots$ with $c \neq 0$, because the point is not on $X$. Over the chart $x_i \neq 0$ of $\mathbb{P}^n_k$ the scheme $X$ is $\operatorname{Spec} R[w]/(g)$ with $w = x_{n+1}/x_i$, where $R$ is the ring of the chart and $g$ is $c$ times a monic polynomial of degree $d$. So $1, w, \dots, w^{d-1}$ is a basis over $R$. The multiplication by $x_{n+1}^j$ is a global map $\mathcal{O}(-j) \to \pi_\ast\mathcal{O}_X$, and on the chart it sends the generator $x_i^{-j}$ to $w^j$. So the sum of these maps for $0 \leq j < d$ is an isomorphism.
:::

::: solution exr:sdua-normal-surface
*Part 1.* By @thm:lbd-ample $\mathcal{L}^m$ is very ample for some $m \geq 1$. So $X$ is a closed subscheme of some $\mathbb{P}^N_k$ with $\mathcal{O}_X(1) = \mathcal{L}^m$. Write $q = ma + b$ with $0 \leq b < m$. Then $\mathcal{L}^{-q} = \mathcal{L}^{-b} \otimes \mathcal{O}_X(-a)$. We apply @cor:sdua-enriques-severi to the $m$ sheaves $\mathcal{E} = \mathcal{L}^{-b}$. For large $q$ the number $a$ is large enough for each $b$.

*Part 2.* The sequence $0 \to \mathcal{L}^{-q} \to \mathcal{O}_X \to \mathcal{O}_{D_q} \to 0$ shows that the kernel is a quotient of $H^1(X, \mathcal{L}^{-q})$. This is $0$ for large $q$.

*Part 3.* By @eq:sdua-planes-numbers $h^1(\mathcal{O}_X(-q)) = 1$ for all $q \geq 1$. The surface is not normal, because the local ring at the common point is not a domain.
:::

::: solution exr:sdua-double-cover
*Part 1.* Let $u$ be a parameter at $Q$. If there are two points over $Q$, then $e_P = 1$ for both, and $u$ is a parameter at both. So both residues are $\operatorname{Res}_Q\theta$. If there is one point $P$, then $u = t^2v$ with a parameter $t$ and $v(0) \neq 0$. Since $\operatorname{char} k \neq 2$, $v$ has a square root in $k[[t]]$. So we may choose $t$ with $u = t^2$. Then $u^jdu = 2t^{2j+1}dt$. Its residue is $2$ for $j = -1$ and $0$ for all other $j$.

*Part 2.* The field $K$ has the basis $1, y$ over $k(x)$, and $dx$ generates $\Omega_K$. So $\omega = (a + by)dx$ with $a, b \in k(x)$. Then $\omega + \sigma^\ast\omega = 2a\,dx = \pi^\ast\theta$ with $\theta = 2a\,dx$ on $\mathbb{P}^1_k$. We have $\operatorname{Res}_P(\sigma^\ast\omega) = \operatorname{Res}_{\sigma(P)}\omega$, so $\omega$ and $\sigma^\ast\omega$ have the same sum of residues. By part 1
$$ 2\sum_P\operatorname{Res}_P\omega = \sum_P\operatorname{Res}_P\pi^\ast\theta = 2\sum_Q\operatorname{Res}_Q\theta = 0 , $$
and $2$ is invertible in $k$.

*Part 3.* There are two points over $a$, with $y = b$ and $y = -b$, and $x - a$ is a parameter at both. The residues are the values of $1/y$, that is $\frac{1}{b}$ and $-\frac{1}{b}$.
:::

::: solution exr:sdua-gap-surface
*Part 1.* $\mathbb{P}^1_k \times \mathbb{P}^1_k$ is smooth over $k$ by @prop:smo-permanence, so $X$ is Cohen-Macaulay by @cor:sdua-smooth. The Segre embedding pulls $\mathcal{O}(1)$ back to $\mathcal{O}(1, 1)$, and $i^\ast\mathcal{O}(1) = \mathcal{O}(4)$. So $\mathcal{O}_X(m) \cong \mathcal{O}(4m, m)$. By the Künneth formula
$$ h^1(\mathcal{O}(4m, m)) = h^0(\mathcal{O}(4m))h^1(\mathcal{O}(m)) + h^1(\mathcal{O}(4m))h^0(\mathcal{O}(m)) . $$
For $m \geq 0$ both $h^1$ on the right are $0$, and for $m < 0$ both $h^0$ are $0$.

*Part 2.* By @eq:sfin-gap $h^1(\mathcal{I}(m))$ is the codimension of the restrictions of the forms of degree $m$ in $H^0(\mathcal{O}(4m, m))$. The restriction goes through $\mathbb{P}^3_k \times \mathbb{P}^1_k$. There the products of $m$ coordinates $z_{ij} = x_iy_j$ give all products of a monomial of degree $m$ in the $x_i$ and one in the $y_j$. So the image is $V_m \otimes H^0(\mathcal{O}(m))$, where $V_m \subseteq H^0(\mathbb{P}^1, \mathcal{O}(4m))$ is the image of the forms of degree $m$ on $\mathbb{P}^3_k$. The codimension is $h^1(\mathcal{I}_{C_4}(m)) \cdot h^0(\mathcal{O}(m))$. For $C_4$ the first factor is $1$ for $m = 1$ and $0$ for all other $m$ (Section 4.1). So $h^1(\mathcal{I}(1)) = 2$, and $h^1(\mathcal{I}(m)) = 0$ for $m \neq 1$.

*Part 3.* $T$ is a subring of $\bigoplus_m H^0(\mathcal{O}(4m, m))$, so it is a domain. It has the chain of primes $0$, the ideal of a rational point of $X$, and $\mathfrak{n}$, so $\dim T_\mathfrak{n} \geq 2$. Let $s \in H^0(X, \mathcal{O}_X(1))$ be a section that is not in $T_1$. By part 2 $T_2 = H^0(X, \mathcal{O}_X(2))$, so $z s \in T$ for each coordinate $z$. Fix a coordinate $x$ whose class in $T$ is not $0$. The element $xs \in T$ is not in $xT$, and $z \cdot xs = x \cdot zs \in xT$ for all $z$. So $\mathfrak{n}$ annihilates a nonzero element of $T/xT$. This stays true at $\mathfrak{n}$. So the regular sequence $x$ of $T_\mathfrak{n}$ cannot be continued. By part 2 of @lem:sdua-depth there is no regular sequence of length $2$, and $T_\mathfrak{n}$ is not Cohen-Macaulay.
:::

::: solution exr:sdua-linkage
All twists are by $\mathcal{O}_P(1)$, restricted to $X$, $C$ and $C'$. By @eq:sdua-complete-intersection $\omega^\circ_X \cong \mathcal{O}_X(e)$. All schemes here have dimension $1$. For a Cohen-Macaulay scheme $D$ whose components have dimension $1$, @thm:sdua-duality gives $h^i(\omega^\circ_D(m)) = h^{1-i}(\mathcal{O}_D(-m))$, so $\chi(\omega^\circ_D(m)) = -\chi(\mathcal{O}_D(-m))$.

*Part 1.* By @prop:sdua-finite for the inclusion $C \to X$ we have $\omega^\circ_C = \mathcal{H}om_X(\mathcal{O}_C, \omega^\circ_X) \cong \mathcal{J}'(e)$.

*Part 2.* Since $X \neq C$, $\mathcal{J} \neq 0$, so $\mathcal{J}' \neq \mathcal{O}_X$ and $C' \neq \varnothing$. Let $x \in C'$ be a closed point, $A = \mathcal{O}_{X, x}$ and $J, J' \subseteq A$ the stalks of the ideals. The ring $A$ is Cohen-Macaulay of dimension $1$, so its maximal ideal contains a nonzerodivisor $u$. The map $A/J' \to \operatorname{Hom}_A(J, A)$, $a \mapsto (c \mapsto ac)$, is injective, since $J'$ is the annihilator of $J$. Now $u$ is a nonzerodivisor on $\operatorname{Hom}_A(J, A)$, and so on $A/J'$. So $\mathcal{O}_{C', x} = A/J'$ is Cohen-Macaulay of dimension $1$.

By part 1 $\mathcal{J}' \neq 0$, so $C' \neq X$. The sequence $0 \to \mathcal{J}' \to \mathcal{O}_X \to \mathcal{O}_{C'} \to 0$ and part 1 give
$$ \chi(\mathcal{O}_{C'}(m)) = \chi(\mathcal{O}_X(m)) - \chi(\omega^\circ_C(m - e)) = \chi(\mathcal{O}_X(m)) + \chi(\mathcal{O}_C(e - m)) . $$
Let $C''$ be the scheme that is linked to $C'$ by $X$. Its ideal is the annihilator of $\mathcal{J}'$, so it contains $\mathcal{J}$, and $C'' \subseteq C$. We apply the formula twice:
$$ \chi(\mathcal{O}_{C''}(m)) = \chi(\mathcal{O}_X(m)) + \chi(\mathcal{O}_X(e - m)) + \chi(\mathcal{O}_C(m)) = \chi(\mathcal{O}_C(m)) . $$
Here the first two terms cancel by the duality on $X$. So the kernel $\mathcal{K}$ of $\mathcal{O}_C \to \mathcal{O}_{C''}$ has $\chi(\mathcal{K}(m)) = 0$ for all $m$. For large $m$ this is $h^0(\mathcal{K}(m))$, and $\mathcal{K}(m)$ is globally generated. So $\mathcal{K} = 0$ and $C'' = C$.

*Part 3.* In @thm:cpsp-intersection the polynomial $\chi(\mathcal{O}_X(m)) = \binom{m+3}{3} - \binom{m-a+3}{3} - \binom{m-b+3}{3} + \binom{m-a-b+3}{3}$ has the linear term $abm$. By duality it changes its sign under $m \mapsto e - m$. So $\chi(\mathcal{O}_X(m)) = ab\bigl(m - \frac{e}{2}\bigr)$. We put this into the formula for $\chi(\mathcal{O}_{C'}(m))$ and compare coefficients. The linear terms give $\deg C' = ab - \deg C$. The constant terms give $1 - p_a(C') = -\frac{abe}{2} + e\deg C + 1 - p_a(C)$. So $p_a(C) - p_a(C') = \frac{e}{2}(2\deg C - ab) = \frac{e}{2}(\deg C - \deg C')$.

*Part 4.* All forms of degree $m$ on $X$ come from $P$, by @thm:cpsp-intersection. So by @eq:sfin-gap $H^1(\mathcal{I}_C(m))$ is the cokernel of the restriction $\rho : H^0(\mathcal{O}_X(m)) \to H^0(\mathcal{O}_C(m))$. In the same way $H^1(\mathcal{I}_{C'}(e - m))$ is the cokernel of $H^0(\mathcal{O}_X(e - m)) \to H^0(\mathcal{O}_{C'}(e - m))$. By the long exact sequence this is the kernel of $H^1(\mathcal{J}'(e - m)) \to H^1(\mathcal{O}_X(e - m))$. By part 1 this is the map
$$ \epsilon : H^1(\omega^\circ_C(-m)) \to H^1(\omega^\circ_X(-m)) $$
that comes from $\varphi \mapsto \varphi(1)$. By @prop:sdua-finite $\operatorname{tr}_C$ is $\operatorname{tr}_X$ after this map. So $\operatorname{tr}_C(\rho(s)\alpha) = \operatorname{tr}_X(s\,\epsilon(\alpha))$ for $s \in H^0(\mathcal{O}_X(m))$ and $\alpha \in H^1(\omega^\circ_C(-m))$. This says that $\epsilon$ is the transpose of $\rho$ under the dualities of $C$ and $X$. So the kernel of $\epsilon$ is dual to the cokernel of $\rho$.

*Part 5.* Here $e = 1$, $\deg C = 4$ and $p_a(C) = 0$. So $\deg C' = 2$, and $0 - p_a(C') = \frac{1}{2}(4 - 2)$ gives $p_a(C') = -1$. By part 4 $h^1(\mathcal{I}_{C'}(m)) = h^1(\mathcal{I}_{C_4}(1 - m))$. This is $1$ for $m = 0$ and $0$ for all other $m$. Two disjoint lines have these numbers. For an example take $X$ with the equations $x_0x_3 = x_1x_2$ and $x_0x_2^2 = x_1^2x_3$. On the quadric $x_0 = pr$, $x_1 = ps$, $x_2 = qr$, $x_3 = qs$ with $(p : q), (r : s) \in \mathbb{P}^1$. The second equation becomes $pq(qr^3 - ps^3) = 0$. So $X$ is the union of $C_4$ and of the two lines $x_0 = x_1 = 0$ and $x_2 = x_3 = 0$.

This exercise follows Section 5 of the notes of Migliore and Nagel [@migliorenagel2002]. The formula of part 3 is their Remark 5.14, and the example is Example 5.15 there. They work with the graded rings. The proof by the dualizing sheaf is ours.
:::

::: solution exr:sdua-lean
On paper: if $fa = 0$ implies $a = 0$, then $c \mapsto (-gc, fc)$ is injective. Let $fa + gb = 0$. Then $gb = f \cdot (-a)$, so $b = fc$ for some $c$. Now $f(a + gc) = 0$, so $a = -gc$. For the polynomial ring let $x_1a = x_0b$. The element $x_0$ is prime and does not divide $x_1$, so it divides $a$. The Lean proof has the same steps.

```lean
import Mathlib.RingTheory.Regular.RegularSequence
import Mathlib.Algebra.MvPolynomial.Division
import Mathlib.Algebra.Exact.Basic
import Mathlib.Tactic.LinearCombination

open RingTheory.Sequence MvPolynomial

theorem weaklyRegular_pair {R : Type*} [CommRing R] {f g : R} :
    IsWeaklyRegular R [f, g] ↔
      (∀ a, f * a = 0 → a = 0) ∧ ∀ a b, g * a = f * b → ∃ c, a = f * c := by
  rw [isWeaklyRegular_cons_iff, isWeaklyRegular_cons_iff]
  simp only [IsWeaklyRegular.nil, and_true]
  refine and_congr (by rw [isSMulRegular_iff_right_eq_zero_of_smul]; rfl) ?_
  rw [isSMulRegular_quotient_iff_mem_of_smul_mem]
  simp only [Submodule.mem_smul_pointwise_iff_exists, Submodule.mem_top, true_and,
    smul_eq_mul]
  constructor
  · intro h a b hab
    obtain ⟨c, hc⟩ := h a ⟨b, hab.symm⟩
    exact ⟨c, hc.symm⟩
  · rintro h a ⟨b, hb⟩
    obtain ⟨c, hc⟩ := h a b hb.symm
    exact ⟨c, hc.symm⟩

theorem koszul_exact {R : Type*} [CommRing R] {f g : R}
    (h : IsWeaklyRegular R [f, g]) :
    Function.Injective (fun c : R => (-(g * c), f * c)) ∧
      Function.Exact (fun c : R => (-(g * c), f * c))
        (fun p : R × R => f * p.1 + g * p.2) := by
  obtain ⟨hf, hg⟩ := weaklyRegular_pair.mp h
  constructor
  · intro c c' hc
    have h2 : f * c = f * c' := congrArg Prod.snd hc
    exact sub_eq_zero.mp (hf _ (by rw [mul_sub, h2, sub_self]))
  · rintro ⟨a, b⟩
    constructor
    · intro hab
      change f * a + g * b = 0 at hab
      obtain ⟨c, rfl⟩ := hg b (-a) (by linear_combination hab)
      have ha : a + g * c = 0 := hf _ (by linear_combination hab)
      exact ⟨c, Prod.ext (by linear_combination -ha) rfl⟩
    · rintro ⟨c, hc⟩
      obtain ⟨rfl, rfl⟩ := Prod.ext_iff.mp hc
      change f * -(g * c) + g * (f * c) = 0
      ring

theorem X_X_weaklyRegular (K : Type*) [Field K] :
    IsWeaklyRegular (MvPolynomial (Fin 2) K) [(X 0 : MvPolynomial (Fin 2) K), X 1] := by
  refine weaklyRegular_pair.mpr ⟨fun a ha => ?_, fun a b hab => ?_⟩
  · exact (mul_eq_zero.mp ha).resolve_left (X_ne_zero (R := K) (0 : Fin 2))
  · have hp : Prime (X 0 : MvPolynomial (Fin 2) K) := prime_X
    refine (hp.dvd_or_dvd ⟨b, hab⟩).resolve_left fun hd => ?_
    have h1 := (X_dvd_X (R := K) (i := (0 : Fin 2)) (j := 1)).mp hd
    exact absurd h1 (by decide)
```

The three theorems check at the pinned version of Mathlib without `sorry`.
:::
