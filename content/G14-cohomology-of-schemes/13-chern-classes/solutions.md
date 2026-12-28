---
title: Solutions
---

## Check yourself

::: answer chk:chrn-opening

1. The form restricts to a quadratic form in $s, t$ with three coefficients, so there are three conditions. We expect a family of dimension $4 - 3 = 1$.
2. There are five conditions on a space of dimension $4$. So we expect no line on a general surface of degree $4$.
3. Suppose that $a, b, c, d$ are all nonzero. The two middle equations are $a^2c = -b^2d$ and $ac^2 = -bd^2$, so $a/c = b/d = \lambda$. Then $a^2c + b^2d = \lambda^2(c^3 + d^3) = -\lambda^2 \neq 0$, which is not possible. If $a = 0$ or $d = 0$, the equations give $a = d = 0$ and $b^3 = c^3 = -1$. If $b = 0$ or $c = 0$, they give $b = c = 0$ and $a^3 = d^3 = -1$. So there are $9 + 9 = 18$ solutions. The nine other lines are $x_0 = \omega x_1$, $x_2 = \omega'x_3$ with $\omega^3 = \omega'^3 = -1$. They meet the line $x_0 = x_1 = 0$, so they are not in the chart.
:::

::: answer chk:chrn-chern-classes

1. The product of $1 + s_1 + s_2 + \dots$ and $1 + c_1 + c_2$ is $1$. So $s_1 = -c_1$, $s_2 = c_1^2 - c_2$ and $s_3 = -s_2c_1 - s_1c_2 = -c_1^3 + 2c_1c_2$.
2. $c(\mathcal{T}_{\mathbb{P}^3}) = (1 + h)^4$. So $c_3 = 4h^3$ has the degree $4$, and $c_2 \cap [\mathbb{P}^3] = 6h^2 \cap [\mathbb{P}^3] = 6[L_1]$.
3. The roots of $\operatorname{Sym}^2\mathcal{S}^\vee$ are $2a, a + b, 2b$. So $c_3 = 4ab(a + b) = 4c_1c_2$, and $\deg(c_1c_3) = 4\deg(c_1^2c_2) = 4$. The lines on the quadric form two families, each parametrized by a $\mathbb{P}^1$. The class $c_1$ is a hyperplane section of $G$ in $\mathbb{P}^5$. So the curve of all lines has the degree $4$ in $\mathbb{P}^5$. Each family is a conic of degree $2$.
:::

::: answer chk:chrn-normal-cone

1. The lowest form of $y^2 - x^3$ is $y^2$. So the cone is $y^2 = 0$ in the plane, with the cycle $2[y = 0]$.
2. For $k = d$ the group $A_d(X)$ is $\mathbb{Z}[X]$, and $i^\ast[X] = [Z]$. For $k < d$ the group $A_{k-d}(Z)$ is $0$, and for $k > d$ the group $A_k(X)$ is $0$. So $i^\ast$ is $0$ in these cases.
3. By adjunction $K_S = \mathcal{O}_S(d - 4)$, and $-2 = \deg K_L = \deg K_S|_L + \deg\mathcal{N}$. So the degree of $\mathcal{N}$ is $-2 - (d - 4) = 2 - d$. By the self-intersection formula this is $\deg i^\ast i_\ast[L]$.
:::

::: answer chk:chrn-product

1. By Bézout's theorem it is $2 \cdot 3 = 6$.
2. The product $[P] \cdot [Q]$ lies in $A_{0+0-1}(X) = 0$, also for $P = Q$. And $[X] \cdot [P] = [P]$.
3. The product is additive in $[V] = [V_1] + [V_2] + [V_3]$. Each term gives the multiplicity $1$. So $m_P = 3$.
:::

::: answer chk:chrn-riemann-roch

1. The Euler sequence gives $\operatorname{ch}(\mathcal{T}_{\mathbb{P}^2}) = 3e^h - 1 = 2 + 3h + \frac{3}{2}h^2$. With $c_1 = 3h$ and $c_2 = 3h^2$ we get $\operatorname{td} = 1 + \frac{3}{2}h + h^2$. The part of degree $2$ of the product is $2 + \frac{9}{2} + \frac{3}{2} = 8$. This is the dimension of the space of all $3 \times 3$ matrices modulo the scalar ones.
2. For a free sheaf all $c_i$ with $i \geq 1$ are $0$. So the number is $0$, and $\operatorname{td}(\mathcal{T}_X) = 1$. Hence $\chi(\mathcal{O}_X(D)) = \frac{1}{2}D^2$.
3. Here $\operatorname{ch} = e^{mh}$ and $\operatorname{td} = 1 + \frac{1}{12}c_2 = 1 + \frac{5}{6}h^2$, since $c_1 = 0$. With $\int_Xh^3 = 5$ we get $\chi = 5\bigl(\frac{1}{6}m^3 + \frac{5}{6}m\bigr) = \frac{5}{6}(m^3 + 5m)$. For $m = 1$ this is $5$, the number of coordinates.
:::

## Exercises

::: solution exr:chrn-quadric
Let $h_1, h_2$ be the pull-backs of the class $h$ under the two projections. By @prop:smo-sheaf-rules $\Omega_X$ is the direct sum of the pull-backs of $\Omega_{\mathbb{P}^1}$. The same holds for $\mathcal{T}_X$. By @ex:chrn-tangent $c(\mathcal{T}_{\mathbb{P}^1}) = (1 + h)^2 = 1 + 2h$. So
$$ c(\mathcal{T}_X) = (1 + 2h_1)(1 + 2h_2) = 1 + 2h_1 + 2h_2 + 4h_1h_2 . $$
The class $h_1h_2 \cap [X]$ is a rational point, so the degree of $c_2(\mathcal{T}_X)$ is $4$.
:::

::: solution exr:chrn-segre-line
Let $h = c_1(\mathcal{O}(1))$. Then $c = (1 + ah)(1 + bh) = 1 + (a + b)h$, since $h^2 = 0$ on $\mathbb{P}^1$. So $s = 1 - (a + b)h$. The class $s_0$ is the identity, $s_1 = -(a + b)h$, and all others are $0$.
:::

::: solution exr:chrn-twist
Let $x_1, x_2$ be the roots of $\mathcal{E}$ and $l = c_1(\mathcal{L})$. By the splitting principle the roots of $\mathcal{E} \otimes \mathcal{L}$ are $x_1 + l$ and $x_2 + l$. So
$$ c_1(\mathcal{E} \otimes \mathcal{L}) = c_1 + 2l , \qquad c_2(\mathcal{E} \otimes \mathcal{L}) = (x_1 + l)(x_2 + l) = c_2 + c_1l + l^2 . $$
The expression $c_1^2 - 4c_2$ is $(x_1 - x_2)^2$, and the difference of the roots does not change.
:::

::: solution exr:chrn-product-of-spaces
Let $X = \mathbb{P}^n$ and $\mathcal{E} = \mathcal{O}^{m+1}$. Then $P = \mathbb{P}^n \times \mathbb{P}^m$, and $\xi = h_2$ is the pull-back of $c_1(\mathcal{O}(1))$ from $\mathbb{P}^m$. The group $A_\ast(\mathbb{P}^n)$ has the basis $[L_i]$. By @thm:chrn-projective-bundle the classes $h_2^b \cap p^\ast[L_i]$ with $0 \leq b \leq m$ are a basis of $A_\ast(P)$. Here $p^\ast[L_i] = [L_i \times \mathbb{P}^m]$, and a linear form cuts $L_i \times L_{j+1}$ in $L_i \times L_j$. So $h_2^b \cap p^\ast[L_i] = [L_i \times L_{m-b}]$.

With the first Chern class $h_1$ from $\mathbb{P}^n$ we have $[L_i \times L_j] = h_1^{n-i}h_2^{m-j} \cap [P]$. By part 2 of @thm:chrn-product the product of two such classes is the class of the product of the monomials. Also $h_1^{n+1} = 0$ and $h_2^{m+1} = 0$, since these classes come from $\mathbb{P}^n$ and $\mathbb{P}^m$. So the ring is $\mathbb{Z}[h_1, h_2]/(h_1^{n+1}, h_2^{m+1})$.
:::

::: solution exr:chrn-diagonal-class
By @exr:chrn-product-of-spaces $[\Delta] = \sum_ja_j[L_j \times L_{n-j}]$ with integers $a_j$. We apply $h_1^ih_2^{n-i}$ and take degrees. We have $h_1^ih_2^{n-i} \cap [L_j \times L_{n-j}] = [L_{j-i} \times L_{i-j}]$, and this is $0$ for $i \neq j$ and a rational point for $i = j$. So the right side gives $a_i$.

Let $\delta : \mathbb{P}^n \to \mathbb{P}^n \times \mathbb{P}^n$ be the diagonal. Then $[\Delta] = \delta_\ast[\mathbb{P}^n]$, and both $h_1$ and $h_2$ pull back to $h$. By the projection formula the left side gives $\deg(h^n \cap [\mathbb{P}^n]) = 1$. So all $a_i$ are $1$.
:::

::: solution exr:chrn-euler-hypersurface
By @ex:chrn-hypersurfaces $c(\mathcal{T}_X) = (1 + h)^{n+2}/(1 + dh)$. The coefficient of $h^n$ is $\sum_{i=0}^{n}\binom{n+2}{n-i}(-d)^i$, and $\int_Xh^n = d$. Since $\binom{n+2}{n-i} = \binom{n+2}{i+2}$, we get
$$ (1 - d)^{n+2} = 1 - (n + 2)d + d^2\sum_{i=0}^{n}\binom{n+2}{i+2}(-d)^i . $$
So $\int_Xc_n(\mathcal{T}_X) = d\sum_i\binom{n+2}{i+2}(-d)^i = \frac{1}{d}\bigl((1 - d)^{n+2} - 1\bigr) + n + 2$.

For $d = 2$ the first term is $\frac{1}{2}((-1)^{n+2} - 1)$. It is $0$ for even $n$ and $-1$ for odd $n$. So a smooth quadric of dimension $n$ gives $n + 2$ for even $n$ and $n + 1$ for odd $n$.
:::

::: solution exr:chrn-quintic
Let $a, b$ be the roots of $\mathcal{S}^\vee$. The six roots of $\operatorname{Sym}^5\mathcal{S}^\vee$ form three pairs, with the products
$$ 5a \cdot 5b = 25c_2 , \quad (4a + b)(a + 4b) = 4c_1^2 + 9c_2 , \quad (3a + 2b)(2a + 3b) = 6c_1^2 + c_2 . $$
So $c_6 = 25c_2(4c_1^2 + 9c_2)(6c_1^2 + c_2) = 25(24c_1^4c_2 + 58c_1^2c_2^2 + 9c_2^3)$.

As in @ex:chrn-27, $c_2 \cap [G]$ is the class of the lines in a hyperplane, so $c_2 \cap [\operatorname{Gr}(2, 5)] = [\operatorname{Gr}(2, 4)]$. Hence we need three degrees on $\operatorname{Gr}(2, 4)$. From that example $\deg c_2^2 = \deg c_1^2c_2 = 1$. The quotient $\mathcal{Q}$ of $\mathcal{O}^4$ by $\mathcal{S}$ has rank $2$ and $c(\mathcal{Q}) = c(\mathcal{S})^{-1} = (1 - c_1 + c_2)^{-1}$. So $0 = c_3(\mathcal{Q}) = c_1^3 - 2c_1c_2$, and $\deg c_1^4 = 2\deg c_1^2c_2 = 2$. The number is $25(48 + 58 + 9) = 25 \cdot 115 = 2875$.

A form $F$ of degree $5$ gives a section of $\operatorname{Sym}^5\mathcal{S}^\vee$ whose zeros are the lines on $F = 0$. Let $K$ be algebraically closed. If the scheme of zeros is finite, the section is regular, because $G$ is Cohen-Macaulay of dimension $6$. Then the number of lines, counted with the lengths of the local rings, is $2875$ by @prop:chrn-zeros. In every case the hypersurface contains a line, because the class is not $0$.
:::

::: solution exr:chrn-conics

1. A smooth conic $C$ given by a symmetric matrix $A$ has the tangent line with the coordinates $Ap$ at the point $p$. So the tangent lines are the points of the conic $C^\vee$ with the matrix $A^{-1}$ in the dual plane. The map $C \mapsto C^\vee$ is a bijection between smooth conics in the two planes. The lines $L_1, \dots, L_5$ are five points in the dual plane, and no three of them are on a line. We look for the smooth conics through five such points. Conics form a $\mathbb{P}^5$, and each point is one linear condition, so there is a conic through the points. No conic through them contains a line. For it would be a union of two lines, and each line contains at most two of the points. So each conic through the points is smooth. If there were two of them, they would have no common component and five common points, but $2 \cdot 2 = 4$. So there is exactly one.
2. The restriction of a quadratic form $q$ to a line has a double zero if and only if its discriminant is $0$. This is a quadratic equation in the coefficients of $q$. The restriction to a smooth conic, parametrized by $\mathbb{P}^1$, is a form of degree $4$ in two variables. Its discriminant has degree $6$ in the coefficients. But if $q = l^2$ is the square of a linear form, all these discriminants are $0$. The double lines form a surface in $\mathbb{P}^5$, and it lies in all ten hypersurfaces. So the five hypersurfaces of either kind never meet in finitely many points, and the numbers $2^5 = 32$ and $6^5 = 7776$ include a contribution of this surface. For lines the true number is $1$ by part 1.
:::

::: solution exr:chrn-double-points
Let $\delta$ be the diagonal of $\mathbb{P}^2$. We compute the degree of $\delta^![C \times C]$ for $f \times f : C \times C \to \mathbb{P}^2 \times \mathbb{P}^2$ in two ways.

*First way.* Gysin homomorphisms are compatible with proper push-forward, so the degree is $\deg(f_\ast[C] \cdot f_\ast[C])$. By the projection formula $f_\ast[C]$ has the degree $\deg f^\ast\mathcal{O}(1) = d$. So we get $d^2$ by @cor:chrn-bezout.

*Second way.* Let $\mathcal{I}$ be the ideal sheaf of the diagonal of $\mathbb{P}^2$, and $\mathcal{J}$ that of the diagonal $\Delta_C$ of $C \times C$. The map $f^\ast\Omega_{\mathbb{P}^2} \to \Omega_C$ is onto by hypothesis. So the pull-back of $\mathcal{I}$ maps onto $\mathcal{J}/\mathcal{J}^2$, and by Nakayama it generates $\mathcal{J}$ near $\Delta_C$. Hence the preimage of the diagonal is the disjoint union of $\Delta_C$ and a scheme $R$ with the points $(P, Q)$, $P \neq Q$, $f(P) = f(Q)$. These are $2r$ points. At each of them the two tangent lines differ, so the differentials of the two equations of the diagonal are independent on $C \times C$. So $R$ is reduced, and each point has the multiplicity $1$ by @prop:chrn-multiplicity. The proof of that proposition does not change if $V \times W$ is replaced by a smooth $C \times C$ with a morphism to $\mathbb{P}^2 \times \mathbb{P}^2$.

The part of the class on $\Delta_C \cong C$ comes from the normal cone of $\Delta_C$ in $C \times C$. This is the total space $T$ of $\mathcal{T}_C$ in $\pi : N' \to C$, the total space of $\mathcal{E} = f^\ast\mathcal{T}_{\mathbb{P}^2}$. Let $\mathcal{M} = \mathcal{E}/\mathcal{T}_C$, an invertible sheaf. The sheaf $\pi^\ast\mathcal{E}$ has a section whose value at each point of $N'$ is this point. The scheme of zeros of its image in $\pi^\ast\mathcal{M}$ is $T$. So $[T] = c_1(\pi^\ast\mathcal{M}) \cap [N'] = \pi^\ast(c_1(\mathcal{M}) \cap [C])$. Hence the part on $C$ is $c_1(\mathcal{M}) \cap [C]$, of degree $\deg f^\ast\mathcal{T}_{\mathbb{P}^2} - \deg\mathcal{T}_C = 3d - (2 - 2g)$.

Together $d^2 = 3d - 2 + 2g + 2r$. So $r = \frac{1}{2}(d^2 - 3d + 2) - g = \frac{1}{2}(d - 1)(d - 2) - g$.
:::

::: solution exr:chrn-grassmannian
Let $G = \operatorname{Gr}(2, 4)$ and let $F$ be the space of the pairs of a line in $\mathbb{P}^3$ and a point on it. It is the space of lines in the bundle $\mathcal{S}$ of rank $2$ on $G$. The pairs with a given point $x$ correspond to the lines in $K^4/x$. So $F$ is also the space of lines in the quotient of $\mathcal{O}^4$ by $\mathcal{O}(-1)$ on $\mathbb{P}^3$, a bundle of rank $3$.

By @thm:chrn-projective-bundle for $F \to \mathbb{P}^3$ the group $A_k(F)$ is $\bigoplus_{i=0}^{2}A_{k-2+i}(\mathbb{P}^3)$. So it is free, of rank $1, 2, 3, 3, 2, 1$ for $k = 0, \dots, 5$. By the same theorem for $F \to G$ we have $A_k(F) \cong A_{k-1}(G) \oplus A_k(G)$. So each $A_k(G)$ is free, because it is a subgroup of a free group. For the ranks $r_k$ of $A_k(G)$ we get $r_0 = 1$, $r_0 + r_1 = 2$, $r_1 + r_2 = 3$, $r_2 + r_3 = 3$ and $r_3 + r_4 = 2$. So $r_1 = 1$, $r_2 = 2$, $r_3 = 1$ and $r_4 = 1$.
:::

::: solution exr:chrn-tor
Let $R$ be the local ring of $\mathbb{A}^4$ at the origin, $I_1 = (x, y)$ and $I_2 = (z, w)$. Then $\mathcal{O}_V = R/I_1 \cap I_2$ and $\mathcal{O}_W = R/(x - z, y - w)$. The sequence $x - z, y - w$ is regular on $R$, so the Koszul complex $R \to R^2 \to R$ of these two elements is a free resolution of $\mathcal{O}_W$ (@thm:exto-koszul-regular). Hence $\operatorname{Tor}_i(M, \mathcal{O}_W)$ is the homology of $M \to M^2 \to M$, for each $R$-module $M$, and it is $0$ for $i > 2$.

For $M = R/I_1$ the two elements are $-z, -w$, a regular sequence with the quotient $K$. So $\operatorname{Tor}_0 = K$, and the others are $0$. The same holds for $R/I_2$. For $M = K$ all maps are $0$, so the lengths are $1, 2, 1$. We use the exact sequence
$$ 0 \to R/(I_1 \cap I_2) \to R/I_1 \oplus R/I_2 \to R/(I_1 + I_2) = K \to 0 . $$
Its long exact sequence gives $\operatorname{Tor}_2(\mathcal{O}_V, \mathcal{O}_W) = 0$ and $\operatorname{Tor}_1(\mathcal{O}_V, \mathcal{O}_W) \cong \operatorname{Tor}_2(K, \mathcal{O}_W) = K$. The rest of the sequence is
$$ 0 \to \operatorname{Tor}_1(K, \mathcal{O}_W) = K^2 \to \operatorname{Tor}_0(\mathcal{O}_V, \mathcal{O}_W) \to K \oplus K \to K \to 0 . $$
So $\operatorname{Tor}_0$ has the length $2 + 2 - 1 = 3$. The alternating sum is $3 - 1 + 0 = 2$, and this is the multiplicity in @ex:chrn-planes.
:::

::: solution exr:chrn-associative
All classes on closed subschemes are compared after push-forward to the larger scheme that we name.

1. If $\lambda = 0$ on $W$, then the normal cone of $W \cap T_\lambda = W$ in $W$ is the zero section of $W \times \mathbb{A}^1$. Its class is $c_1$ of a trivial sheaf by @lem:chrn-zero-section, so $t_\lambda^![W] = 0$. If $\lambda$ is not identically $0$ on $W$, then $W \cap T_\lambda$ is an effective Cartier divisor on $W$ or empty, and $t_\lambda^![W] = [W \cap T_\lambda]$ by part 2 of @thm:chrn-gysin. In the second case let $D$ be the principal divisor of $\lambda$ on $W$. Then $t_\lambda^![V] = D \cdot [V]$ for each subvariety $V$ of $W$, with the product of @def:chgr-divisor-product. For $V \subseteq T_\lambda$ both sides are $0$, because $\mathcal{O}(D)$ is trivial.

   Now let $\lambda, \mu$ be two functions. If neither is identically $0$ on $W$, the claim for $[W]$ is part 1 of @thm:chgr-commute for the two divisors on $W$. If $\lambda = 0$ on $W$, then $t_\lambda^![W] = 0$. The class $t_\mu^![W]$ is a sum of subvarieties of $W$, and $\lambda = 0$ on them. So $t_\lambda^!t_\mu^![W] = 0$ too.

2. Let $i : Z \to X$ and $j : Y \to V$ be regular embeddings, and let $T$ have morphisms to $X$ and to $V$. Let $T_Z$ and $T_Y$ be the preimages of $Z$ and $Y$ in $T$, and $\alpha \in A_k(T)$. We must show $j^!i^!\alpha = i^!j^!\alpha$ on $T_Z \cap T_Y$. Let $M = M_{T_Z}T$ with the function $\lambda$, and let $\pi' : N' \to T_Z$ be the total space of the pull-back of the normal sheaf of $i$. Then $M_\lambda = C_{T_Z}T \subseteq N'$. Let $\gamma \in A_{k+1}(M)$ be a lift of $\alpha$, so it restricts to $\operatorname{pr}^\ast\alpha$ for $\lambda \neq 0$. By the construction of $i^!$ we have $\pi'^\ast i^!\alpha = t_\lambda^!\gamma$ on $N'$. Here $t_\lambda^!$ is the restriction to the divisor $\lambda = 0$ by part 3 of @thm:chrn-gysin.

   The preimage of $Y$ in $M$ is $M_Y = M \times_T T_Y$. It contains $M' = M_{T_Z \cap T_Y}(T_Y)$ as a closed subscheme, and the two are equal for $\lambda \neq 0$. Let $\gamma'$ be a lift of $j^!\alpha$ on $M'$. By part 1 of @thm:chrn-gysin for the flat maps to $T$ and $M$ the class $j^!\gamma$ restricts to $\operatorname{pr}^\ast j^!\alpha$ for $\lambda \neq 0$. So does $\gamma'$. By excision $j^!\gamma - \gamma'$ on $M_Y$ comes from the closed subscheme $\lambda = 0$. By part 1 of this exercise $t_\lambda^!$ is $0$ on such classes. So $t_\lambda^!j^!\gamma = t_\lambda^!\gamma'$.

   On the preimage of $T_Z \cap T_Y$ in $N'$ the right side is $\pi'^\ast i^!j^!\alpha$. By hypothesis the left side is $j^!t_\lambda^!\gamma = j^!\pi'^\ast i^!\alpha = \pi'^\ast j^!i^!\alpha$. Since $\pi'^\ast$ is injective, the claim follows.

3. By part 1 the map $t_\mu^!$, for $j : \{0\} \to \mathbb{A}^1$, commutes with all $t_\lambda^!$. So by part 2 it commutes with every $i^!$. Hence each Gysin homomorphism $j^!$ commutes with all $t_\lambda^!$. We apply part 2 again: $j^!$ commutes with each $i^!$.

4. Let $\omega = \alpha \times \beta \times \gamma$ on $X \times X \times X$, and let $\delta$ be the diagonal of $X$. We write $\delta_{12}^!$ for the Gysin homomorphism of $\delta$ along the projection $\operatorname{pr}_{12}$ to the first two factors, and $\delta_{23}^!$ for the last two.

   We show $(\alpha \cdot \beta) \times \gamma = \delta_{12}^!\omega$. For $\gamma = [U]$ the product with $[U]$ is a flat pull-back along $X \times X \times U \to X \times X$, followed by a push-forward to $X \times X \times X$. So this is part 1 of @thm:chrn-gysin. The class $\delta_{12}^!\omega$ lives on the subscheme of the points $(x, x, z)$. We identify it with $X \times X$ by $(x, z)$. Then $\operatorname{pr}_{23}$ is the identity on it, and $\delta_{23}^!$ is $\delta^\ast$. So
   $$ (\alpha \cdot \beta) \cdot \gamma = \delta^\ast\bigl((\alpha \cdot \beta) \times \gamma\bigr) = \delta_{23}^!\delta_{12}^!\omega . $$
   In the same way $\alpha \cdot (\beta \cdot \gamma) = \delta_{12}^!\delta_{23}^!\omega$. By part 3 the two are equal.
:::

::: solution exr:chrn-lean
The class $h$ is nilpotent, because $h^{n+1} = 0$. For a nilpotent element $h$ the sum $1 + h$ is a unit, with the inverse $1 - h + h^2 - \cdots$.

```lean
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.RingTheory.Nilpotent.Basic

open Polynomial

theorem isUnit_one_add_class (n : ℕ) :
    IsUnit (1 + Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
  have h : IsNilpotent (Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
    refine ⟨n + 1, ?_⟩
    rw [← map_pow, Ideal.Quotient.eq_zero_iff_mem]
    exact Ideal.mem_span_singleton_self _
  exact h.isUnit_one_add
```
:::
