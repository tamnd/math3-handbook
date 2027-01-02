---
title: Solutions
---

## Check yourself

::: answer chk:lgco-opening
1. No. The element $p^3$ is the norm of $p \in \mathbb{Q}_p$ from $K_3$, so the class of the algebra is trivial by @cor:grco-cyclic-algebra. The algebra has the degree $3$, so it is $M_3(\mathbb{Q}_p)$.
2. For $p \neq 5$ the number $5$ is a unit of $\mathbb{Z}_p$, and every unit is a norm from the unramified extension $K_3$ (@prop:lunr-norm-units). So $5p$ and $p$ differ by a norm, and the two cyclic algebras have the same class by @cor:grco-cyclic-algebra. Both have the degree $3$. A class contains only one division algebra up to isomorphism (@def:csa-brauer-equivalence and the remark after it), so an algebra of degree $3$ in the class of the division algebra $A_1$ is $M_r(A_1)$ with $r = 1$. So it is isomorphic to $A_1$.
3. Yes. The field $\mathbb{Q}_p(\sqrt a)$ is $K_2$, since $x^2 - a$ stays irreducible modulo $p$. The element $p$ has the valuation $1$, and the norms from $K_2$ have even valuations. So $p$ is not a norm, and the class is not $0$ (@cor:grco-cyclic-algebra). An algebra of degree $2$ with a nonzero class is $M_r(D)$ with $r^2 \dim D = 4$ and $D \neq \mathbb{Q}_p$, so $r = 1$ and it is a division algebra. This agrees with the Hilbert symbol: by @eq:lqfm-odd with $\alpha = 0$ and $\beta = 1$ we get $(a, p) = \left(\frac ap\right) = -1$, and @thm:lqfm-quaternion says that $\mathsf A_{a, p}$ is then a division algebra.
:::

::: answer chk:lgco-galois-cohomology
1. It is @prop:igal-extend, the extension of embeddings for a countable Galois extension. The proof of @thm:igal-fundamental uses it in Step A, twice in Part 3 and twice in Part 4. Section 2 replaces it with @lem:lgco-extend, which has no condition on the size of the field.
2. Let $\Delta$ be the subgroup. The classes of $1$, $-1$, $3$ and $-3$ in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ are different, so $\Delta/\mathbb{Q}^{\times 2}$ has $4$ elements. The field is $\mathbb{Q}(\sqrt{-1}, \sqrt 3)$, and by part 3 of @prop:lgco-kummer-theory its degree is $4$. Here $\mu_2 = \{\pm 1\} \subset \mathbb{Q}$, so the proposition applies.
3. By part 2 of @prop:lgco-brauer-limit each class lies in $\operatorname{Br}(L/K)$ for a finite Galois extension $L$ of $K$. This group is isomorphic to $H^2(\operatorname{Gal}(L/K), L^\times)$ (@thm:grco-brauer), and $[L : K]$ kills it by @cor:tcoh-killed. The Galois extension $L$ comes from part 2 of @prop:lgco-separable-splitting. For a field that is not perfect a maximal subfield can be inseparable (@pit:lgco-inseparable-maximal), and then it gives no Galois splitting field. So part 1 of @prop:lgco-separable-splitting is needed. A10 proved the isomorphism only for perfect fields.
:::

::: answer chk:lgco-unramified
1. The valuation gives an exact sequence of $G$-modules $1 \to U_L \to L^\times \xrightarrow{v_L} \mathbb{Z} \to 0$. Its long exact sequence contains
   $$ (L^\times)^G = K^\times \xrightarrow{v_L} \mathbb{Z} \to H^1(G, U_L) \to H^1(G, L^\times) . $$
   The last group is $0$ by Hilbert 90 (@thm:grco-hilbert-90). The first map is onto, since $v_L(\pi) = 1$ for the unramified extension $L$. So $H^1(G, U_L) = 0$.
2. The invariant maps this group isomorphically onto $\frac14\mathbb{Z}/\mathbb{Z}$. So there is exactly one element of order $2$, with the invariant $\frac12$. By part 3 of @thm:lgco-unramified-h2 it is the inflation of the nonzero class of $H^2(\operatorname{Gal}(K_2/K), K_2^\times)$. By @prop:lgco-cyclic-invariant it is the class of $(K_4/K, \operatorname{Frob}, \pi^2)$.
3. It uses it to identify the layers. Since $\sigma(\pi) = \pi$ for $\sigma \in G$, the isomorphism $U_L^{(i)}/U_L^{(i+1)} \to \ell$, $1 + \pi^ix \mapsto \bar x$, commutes with $G$: $\sigma(1 + \pi^ix) = 1 + \pi^i\sigma(x)$. For a ramified extension no uniformizer $\Pi$ of $L$ is fixed in general. Then $\sigma(1 + \Pi^ix) = 1 + \Pi^i (\sigma\Pi/\Pi)^i \sigma(x)$, so the layer is $\ell$ with the action twisted by the factor $(\sigma\Pi/\Pi)^i$.
:::

::: answer chk:lgco-herbrand-units
1. The sequence $1 \to V \to U_L \to U_L/V \to 1$ is exact. The Herbrand quotient is multiplicative (@prop:tcoh-herbrand-exact), and it is $1$ for a finite module (@prop:tcoh-herbrand-finite). So $h(U_L) = h(V) h(U_L/V) = h(V)$.
2. The index is $2$, the degree, by @prop:lgco-cyclic-order. The element $\sqrt 3$ is a root of the Eisenstein polynomial $x^2 - 3$, so it is a uniformizer of $L$, and its norm is $-3$. A unit $a + b\sqrt 3$ of $L$ has $a \in \mathbb{Z}_3^\times$, and its norm is $a^2 - 3b^2 \equiv a^2 \equiv 1 \pmod 3$. The group $1 + 3\mathbb{Z}_3$ consists of squares (@prop:lhen-powers with $m = 2$), and a square $y^2$ with $y \in \mathbb{Q}_3$ is the norm of $y$. So $N(L^\times) = (-3)^{\mathbb{Z}} \times (1 + 3\mathbb{Z}_3)$. Representatives of the two cosets are $1$ and $-1$. The element $3$ lies in the coset of $-1$.
3. We need it to find a normal subgroup $H \neq G$ with $G/H$ cyclic of prime order. The induction then uses the exact sequence of inflation and restriction in degree $2$, which holds since $H^1(H, L^\times) = 0$, and the count $[F : K]$ of @prop:lgco-cyclic-order for the cyclic extension $F = L^H$. For a group with no normal subgroup of prime index the induction has no first step: @prop:lgco-cyclic-order counts only for cyclic extensions, so no quotient of $G$ gives a known order. The groups of local fields are solvable (@cor:lrmg-solvable), so this does not happen here.
:::

::: answer chk:lgco-invariant
1. By part 1 of @prop:lgco-res, $\operatorname{inv}_L(A \otimes L) = 2 \cdot \frac14 = \frac12$. The class of $A$ has the period $4$, so $A$ is a division algebra of degree $4$ (@thm:lgco-period-index). The algebra $A \otimes L$ has the degree $4$ over $L$, and its class has the period $2$, so its index is $2$. So $A \otimes L \cong M_2(D')$, where $D'$ is the quaternion division algebra over $L$. It is not a division algebra.
2. By part 2 of @prop:lgco-res a field of degree $n$ splits the class exactly when $\frac n2 \in \mathbb{Z}$. So every quadratic extension splits it, and no cubic extension does.
3. The Galois condition enters twice: in the isomorphism $\operatorname{Br}(L/K) \cong H^2(\operatorname{Gal}(L/K), L^\times)$ of @thm:grco-brauer, and in the upper bound of @prop:lgco-order-divides. The first half of the proof, the inclusion $\operatorname{Br}(K_n/K) \subseteq \operatorname{Br}(L/K)$, uses only @lem:lgco-res-unramified and part 3 of @prop:lgco-brauer-limit. So it holds for every finite separable $L \subseteq K^{\mathrm{sep}}$ of degree $n$.
:::

::: answer chk:lgco-archimedean
1. The algebra $M_3(\mathbb{H})$ is Brauer equivalent to $\mathbb{H}$, so its invariant is $\frac12$. The class of $\mathbb{H} \otimes \mathbb{H} \otimes \mathbb{H}$ is $3[\mathbb{H}] = [\mathbb{H}]$, with the invariant $\frac32 = \frac12$. It has the dimension $64$, so it is $M_4(\mathbb{H})$.
2. By @prop:csa-h-tensor-c, $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \cong M_2(\mathbb{C})$. So $\operatorname{inv}_{\mathbb{C}}([\mathbb{H}] \otimes \mathbb{C}) = 0$, and $2 \operatorname{inv}_{\mathbb{R}}([\mathbb{H}]) = 2 \cdot \frac12 = 0$.
3. The finite extensions of $\mathbb{R}$ are $\mathbb{R}$ and $\mathbb{C}$. So every class is split by $\mathbb{C}$, and $\operatorname{Br}(\mathbb{R}) = \operatorname{Br}(\mathbb{C}/\mathbb{R})$ has $2$ elements (@prop:lgco-real). Its image is $\{0, \frac12\}$. A nonarchimedean local field has the unramified extension $K_n$ for every $n$, and $\operatorname{Br}(K_n/K)$ gives all of $\frac1n\mathbb{Z}/\mathbb{Z}$.
:::

::: answer chk:lgco-algebras
1. In $\mathsf A_{-1, 3}$ we have $i^2 = -1$, $j^2 = 3$ and $ij = -ji$. The polynomial $x^2 + 1$ is irreducible modulo $3$, so $\mathbb{Q}_3(i)$ is $K_2$. Conjugation by $j$ sends $i$ to $-i$, so it acts on $K_2$ as $\operatorname{Frob}$. So $\mathsf A_{-1, 3} = K_2 \oplus K_2 j \cong (K_2/\mathbb{Q}_3, \operatorname{Frob}, 3)$, and @eq:lgco-cyclic-invariant gives the invariant $v(3)/2 = \frac12$. With the Hilbert symbol: in @eq:lqfm-odd take $\pi = 3$, $a = -1$ with $\alpha = 0$ and $u = -1$, and $b = 3$ with $\beta = 1$ and $w = 1$. Then $(-1, 3)_3 = \left(\frac{-1}3\right) = -1$, and @prop:lgco-quaternion-invariant gives the invariant $\frac12$ again.
2. The invariant is $\frac46 = \frac23$. Its order is $3$, so the period and the index are $3$ (@thm:lgco-period-index). The algebra has the degree $6$, so it is $M_2(D)$, where $D$ is the division algebra of degree $3$ with the invariant $\frac23$. Over $\mathbb{Q}_p$ this $D$ is the algebra $A_2$ of Section 1.
3. There are six. A central simple algebra of degree $6$ is $M_r(D)$ with $r \deg D = 6$. Its class $x$ has the index $\deg D$, which is the period, so $6x = 0$. Conversely, for each $x$ with $6x = 0$ the index $d$ of $x$ divides $6$, and $M_{6/d}(D_x)$ is the only algebra of degree $6$ in the class. So the algebras correspond to the six elements of $\frac16\mathbb{Z}/\mathbb{Z}$. They are $M_6(\mathbb{Q}_p)$, $M_3(D_{1/2})$, $M_2(D_{1/3})$, $M_2(D_{2/3})$, $D_{1/6}$ and $D_{5/6}$, where $D_r$ is the division algebra with the invariant $r$.
:::

## Exercises

::: solution exr:lgco-cyclic-square
We use @prop:lgco-cyclic-invariant: the invariant of $(K_m/K, \operatorname{Frob}, a)$ is $v(a)/m$.

1. $(K_2/K, \operatorname{Frob}, \pi^2)$ has the invariant $\frac22 = 0$. So it is $M_2(K)$, with $D = K$ of degree $1$. Directly: $\pi^2 = N(\pi)$ is a norm from $K_2$.
2. $(K_4/K, \operatorname{Frob}, \pi^6)$ has the invariant $\frac64 = \frac12$. The period is $2$, so the index is $2$ by @thm:lgco-period-index. So the algebra is $M_2(D)$ with $D$ of degree $2$. We can take $D = (K_2/K, \operatorname{Frob}, \pi)$, which has the invariant $\frac12$.
3. $(K_6/K, \operatorname{Frob}, \pi^{-1})$ has the invariant $-\frac16 = \frac56$. The period is $6$, so the index is $6$, which is the degree. So it is a division algebra of degree $6$. It is isomorphic to $(K_6/K, \operatorname{Frob}, \pi^5)$, since $\pi^{-1} = \pi^5 \cdot \pi^{-6}$ and $\pi^{-6} = N(\pi^{-1})$ is a norm from $K_6$.
:::

::: solution exr:lgco-complex
Let $A$ be a central simple algebra over $F$.

*First way.* By @prop:csa-dimension-square, $A \otimes_F \bar F \cong M_n(\bar F)$ for an algebraic closure $\bar F$. Here $\bar F = F$, and $A \otimes_F F = A$. So $A \cong M_n(F)$ and $[A] = 0$.

*Second way.* Let $D$ be a central division algebra of finite dimension over $F$, and let $x \in D$. The subalgebra $F[x]$ is commutative and has finite dimension over $F$. It has no zero divisors, since it lies in $D$. For $y \neq 0$ in $F[x]$ the multiplication by $y$ is an injective $F$-linear map of $F[x]$ to itself, so it is onto, and $y$ has an inverse in $F[x]$. So $F[x]$ is a field of finite degree over $F$. As $F$ is algebraically closed, $F[x] = F$, and $x \in F$. So $D = F$. By @thm:artw-wedderburn every central simple algebra is $M_n(D)$ with a division algebra $D$, whose center is the center $F$ of $M_n(D)$. So $D = F$, and $\operatorname{Br}(F) = 0$.

Both ways apply to $\mathbb{C}$ and to an algebraic closure of $\mathbb{Q}_p$.
:::

::: solution exr:lgco-each-order
1. By part 1 of @thm:lgco-unramified-h2 and @def:lgco-inv-unramified, the invariant maps $H^2(\operatorname{Gal}(K_n/K), K_n^\times)$ isomorphically onto $\frac1n\mathbb{Z}/\mathbb{Z}$. The class $x$ with the invariant $\frac1n$ has the order $n$. The group $\operatorname{Br}(K_n/K)$ is a subgroup of $\operatorname{Br}(K)$, so $x$ has the order $n$ in $\operatorname{Br}(K)$. By @prop:lgco-cyclic-invariant it is the class of $(K_n/K, \operatorname{Frob}, \pi)$.
2. By @thm:lgco-brauer, $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$. The elements of order $n$ in $\mathbb{Q}/\mathbb{Z}$ are the classes of $\frac rn$ with $0 \leq r < n$ and $\gcd(r, n) = 1$. There are $\varphi_{\mathrm{E}}(n)$ of them.
3. Let $L \subseteq K^{\mathrm{sep}}$ have the degree $d$, and let $\operatorname{inv}_K(x) = \frac rn$ with $\gcd(r, n) = 1$. By part 2 of @prop:lgco-res, $L$ splits $x$ exactly when $\frac{dr}n \in \mathbb{Z}$, that is, when $n \mid dr$, that is, when $n \mid d$. For $d = n$ this holds. For $d < n$ it does not.
:::

::: solution exr:lgco-gaussian-units
1. The element $\Pi = 1 + i$ satisfies $\Pi^2 = 2i = 2\Pi - 2$. So it is a root of $x^2 - 2x + 2$, which is an Eisenstein polynomial at $2$ (@def:lunr-eisenstein). By part 1 of @thm:lunr-eisenstein, $L = \mathbb{Q}_2(\Pi)$ is totally ramified of degree $2$, $\Pi$ is a uniformizer of $L$, and $\mathcal{O}_L = \mathbb{Z}_2[\Pi] = \mathbb{Z}_2[i]$.
2. The valuation gives an exact sequence of $G$-modules $1 \to U_L \to L^\times \xrightarrow{v_L} \mathbb{Z} \to 0$. Its long exact sequence contains
   $$ K^\times \xrightarrow{v_L} \mathbb{Z} \xrightarrow{\delta} H^1(G, U_L) \to H^1(G, L^\times) = 0 , $$
   where the last group is $0$ by @thm:grco-hilbert-90. On $K^\times$ we have $v_L = 2v_K$, so the image of the first map is $2\mathbb{Z}$, and $H^1(G, U_L) \cong \mathbb{Z}/2$. The generator is $\delta(1)$. To compute it, lift $1 \in \mathbb{Z}$ to $\Pi$. Then $\delta(1)$ is the class of $\sigma \mapsto \sigma(\Pi)/\Pi$, and
   $$ \frac{\sigma(\Pi)}\Pi = \frac{1 - i}{1 + i} = \frac{(1 - i)^2}{(1 + i)(1 - i)} = \frac{-2i}2 = -i . $$
3. An element $a + bi$ of $\mathcal{O}_L$ is a unit exactly when its norm $a^2 + b^2$ is a unit of $\mathbb{Z}_2$, that is, odd. Then one of $a$, $b$ is odd and the other is even. An odd square is $1$ modulo $8$ and an even square is $0$ modulo $4$, so $a^2 + b^2 \equiv 1 \pmod 4$. So $N(U_L) \subseteq 1 + 4\mathbb{Z}_2$. Conversely, each element of $1 + 8\mathbb{Z}_2$ is the square $y^2$ of some $y \in \mathbb{Z}_2^\times$ by @prop:lhen-powers with $m = 2$, since $\lvert u - 1 \rvert \leq \frac18 < \lvert 2 \rvert^2$, and $y^2 = N(y)$. Also $5 = N(1 + 2i)$. The group $1 + 4\mathbb{Z}_2$ is the union of $1 + 8\mathbb{Z}_2$ and $5(1 + 8\mathbb{Z}_2)$. So $N(U_L) = 1 + 4\mathbb{Z}_2$. Since $\mathbb{Z}_2^\times = \{\pm 1\} \times (1 + 4\mathbb{Z}_2)$,
   $$ \widehat{H}^0(G, U_L) = U_K/N(U_L) = \mathbb{Z}_2^\times/(1 + 4\mathbb{Z}_2) \cong \mathbb{Z}/2 , $$
   generated by the class of $-1$.
4. For the cyclic group $G$, $h(U_L) = \lvert \widehat{H}^0(G, U_L) \rvert / \lvert H^1(G, U_L) \rvert = 2/2 = 1$, as @cor:lgco-herbrand says. Next, $L^\times = \Pi^{\mathbb{Z}} \times U_L$ and $N(\Pi) = (1 + i)(1 - i) = 2$, so
   $$ N(L^\times) = 2^{\mathbb{Z}} \times (1 + 4\mathbb{Z}_2) . $$
   It has the index $2$ in $\mathbb{Q}_2^\times = 2^{\mathbb{Z}} \times \{\pm 1\} \times (1 + 4\mathbb{Z}_2)$, which is the degree, as @prop:lgco-cyclic-order says. The element $-1$ is not a norm. So $-1$ is not a sum of two squares in $\mathbb{Q}_2$.
:::

::: solution exr:lgco-tame-herbrand
Let $\Pi = \sqrt{pu}$. It is a root of the Eisenstein polynomial $x^2 - pu$, so by @thm:lunr-eisenstein the extension $L/K$ is totally ramified of degree $2$, $\Pi$ is a uniformizer, and $\mathcal{O}_L = \mathbb{Z}_p[\Pi]$. Also $\sigma(\Pi) = -\Pi$. The units of $L$ are the elements $a + b\Pi$ with $a \in \mathbb{Z}_p^\times$ and $b \in \mathbb{Z}_p$.

*The group $\widehat{H}^0$.* The norm is
$$ N(a + b\Pi) = a^2 - pub^2 = a^2 \left(1 - pu(b/a)^2\right) . $$
The second factor lies in $1 + p\mathbb{Z}_p$. Since $p$ is odd, $\lvert 2 \rvert = 1$, and each element of $1 + p\mathbb{Z}_p$ is a square by @prop:lhen-powers with $m = 2$. So $N(U_L) \subseteq U_K^2$. Conversely $N(a) = a^2$ for $a \in \mathbb{Z}_p^\times$. So $N(U_L) = U_K^2$. A unit is a square exactly when its residue is a square in $\mathbb{F}_p^\times$. So
$$ \widehat{H}^0(G, U_L) = U_K/U_K^2 \cong \mathbb{F}_p^\times/\mathbb{F}_p^{\times 2} \cong \mathbb{Z}/2 , $$
generated by the class of a unit $\varepsilon$ whose residue is not a square.

*The group $H^1$.* As in @exr:lgco-gaussian-units, the sequence $1 \to U_L \to L^\times \to \mathbb{Z} \to 0$ and Hilbert 90 give $H^1(G, U_L) \cong \mathbb{Z}/v_L(K^\times) = \mathbb{Z}/2$. The generator is the class of $\sigma \mapsto \sigma(\Pi)/\Pi = -1$. We check by hand that this class is not $0$. The element $-1$ has the norm $1$. If $-1 = \sigma(y)/y$ with $y = a + b\Pi \in U_L$, then $a - b\Pi = -a - b\Pi$. So $a = 0$, and $y = b\Pi$ is not a unit.

So $h(U_L) = 2/2 = 1$, as @cor:lgco-herbrand says. For $u = 1$ this is the field $\mathbb{Q}_p(\sqrt p)$ of @pit:lgco-ramified-units. There $\widehat{H}^0(G, U_L) \neq 0$. Here we see that $H^1(G, U_L)$ is not $0$ either, and that the two orders are equal. So the units of a ramified extension are not cohomologically trivial, but their Herbrand quotient is still $1$.
:::

::: solution exr:lgco-quaternion-quadratic
Let $K = \mathbb{Q}_p$, and let $L$ be a quadratic extension of $K$. It is separable, since $K$ has the characteristic $0$. So we can take $L \subseteq K^{\mathrm{sep}}$, and $L/K$ is Galois. By part 2 of @prop:lgco-res, $L$ splits $D$, since $2 \cdot \frac12 = 0$. By @lem:grco-splitting the class of $D$ contains an algebra $A$ of degree $2$ with $L \subseteq A$. Write $A \cong M_r(D')$ with a division algebra $D'$. Then $D' \cong D$, since a class contains only one division algebra up to isomorphism (@def:csa-brauer-equivalence and the remark after it). Also $4 = \dim A = r^2 \dim D = 4r^2$, so $r = 1$. So $A \cong D$, and the image of $L$ in $D$ is a copy of $L$.

The number of quadratic extensions does not enter the proof. For $p = 2$ it is $7$: by @prop:lgco-kummer-theory with $n = 2$, the quadratic extensions correspond to the subgroups of order $2$ of $\mathbb{Q}_2^\times/\mathbb{Q}_2^{\times 2}$. The squares of $\mathbb{Z}_2^\times$ are the elements of $1 + 8\mathbb{Z}_2$ (an odd square is $1$ modulo $8$, and @prop:lhen-powers gives the converse). So $\mathbb{Q}_2^\times/\mathbb{Q}_2^{\times 2} \cong \mathbb{Z}/2 \times (\mathbb{Z}/8)^\times$ has $8$ elements and $7$ subgroups of order $2$.

For example, let $p$ be odd, and let $\varepsilon$ be a unit that is not a square. Then $(\varepsilon, p)_p = \left(\frac\varepsilon p\right) = -1$ by @eq:lqfm-odd, so $\mathsf A_{\varepsilon, p}$ has the invariant $\frac12$ (@prop:lgco-quaternion-invariant) and is $D$. It contains $\mathbb{Q}_p(i) = \mathbb{Q}_p(\sqrt\varepsilon)$ and $\mathbb{Q}_p(j) = \mathbb{Q}_p(\sqrt p)$. @exr:lgco-maximal-subfields proves the same result for every degree $m$.
:::

::: solution exr:lgco-norm-indices
Let $K = \mathbb{Q}_7$ and $U = \mathbb{Z}_7^\times$.

*Roots of unity.* Since $3$ divides $7 - 1$, the field $K$ contains the roots of unity of order $3$ (@prop:lhen-roots-of-unity). So Kummer theory (@prop:lgco-kummer-theory) applies with $n = 3$.

*The group $K^\times/K^{\times 3}$.* Each element of $U^{(1)} = 1 + 7\mathbb{Z}_7$ is a cube by @prop:lhen-powers with $m = 3$, since $\lvert 3 \rvert = 1$. So $U/U^3 \cong \mathbb{F}_7^\times/\mathbb{F}_7^{\times 3}$. The cubes in $\mathbb{F}_7^\times$ are $1$ and $6$, so this quotient has $3$ elements, with the cosets $\{1, 6\}$, $\{2, 5\}$ and $\{3, 4\}$. The class of $2$ generates it. As $K^\times = 7^{\mathbb{Z}} \times U$ (@prop:lcmp-units),
$$ K^\times/K^{\times 3} \cong \mathbb{Z}/3 \times \mathbb{Z}/3 , $$
with the basis given by $7$ and $2$. We write the class of $7^a2^b$ as $(a, b)$ modulo $3$.

*The four fields.* This group has four subgroups of order $3$, the lines generated by $(0, 1)$, $(1, 0)$, $(1, 1)$ and $(1, 2)$. They are the classes of $2$, $7$, $14$ and $28 = 7 \cdot 2^2$. A Galois extension of degree $3$ is cyclic, and its group satisfies $\sigma^3 = 1$. So by part 2 of @prop:lgco-kummer-theory the cyclic extensions of degree $3$ are exactly the fields $K(\sqrt[3]c)$ for $c = 2, 7, 14, 28$, and these four fields are different. The cubes modulo $7$ are $0$, $1$ and $6$, so $x^3 - 2$ has no root modulo $7$, and as a cubic it is irreducible over $\mathbb{F}_7$. So the residue field of $K(\sqrt[3]2)$ has the degree $3$, the extension is unramified, and it is $K_3$ (@cor:lunr-each-degree). The other three polynomials $x^3 - c$ are Eisenstein, so those fields are totally ramified.

*The norm groups.* Let $L = K(\alpha)$ with $\alpha^3 = c$. The minimal polynomial of $\alpha$ is $x^3 - c$, so $N(\alpha) = c$. For $a \in K$ we have $N(a) = a^3$, so $K^{\times 3} \subseteq N(L^\times)$. So $c^{\mathbb{Z}}K^{\times 3} \subseteq N(L^\times)$. The left side has the index $3$ in $K^\times$, and $N(L^\times)$ has the index $3$ by @prop:lgco-cyclic-order. So $N(L^\times) = c^{\mathbb{Z}}K^{\times 3}$, the line of the class of $c$. The four lines are different, so the four norm groups are different.

*Which numbers are norms.* The number $343 = 7^3$ is a cube, so it is a norm from each field. The number $6 \equiv -1 \pmod 7$ is a unit in the coset of $-1 = (-1)^3$, so it is a cube and a norm from each field. The unit $3$ lies in the coset $\{3, 4\}$ of $2^2$, so its class is $(0, 2)$, and it is a norm only from $K(\sqrt[3]2)$. The classes of $7$, $14$ and $28$ are $(1, 0)$, $(1, 1)$ and $(1, 2)$, so each of them is a norm only from its own field.

| $c$ | field | norms among $3, 6, 7, 14, 28, 343$ |
|---|---|---|
| $2$ | $K_3$, unramified | $3$, $6$, $343$ |
| $7$ | totally ramified | $6$, $7$, $343$ |
| $14$ | totally ramified | $6$, $14$, $343$ |
| $28$ | totally ramified | $6$, $28$, $343$ |

*The program.* The package `examples/T6/localnorm` does this in the test `TestFourCubicQ7`. For each $c$ it builds the field of the root of $x^3 - c$ with `New(7, -c, 0, 0, 1)`, where the coefficients are listed from the constant term up. It checks that `Index()` is $3$, and it compares `IsNorm(b)` for the six numbers $b$ with the table. In the folder `examples` the command

```sh
go test ./T6/localnorm/ -run TestFourCubicQ7 -v
```

runs it. On our test machine the test passes, so the package and the hand computation agree. So each of the four subgroups of index $3$ that contain $K^{\times 3}$ is a norm group. Chapter 4 proves a statement of this kind for all open subgroups of finite index.
:::

::: solution exr:lgco-hamilton-places
We find $\operatorname{inv}_{\mathbb{Q}_v}(\mathsf A_{-1, -1})$ for each place $v$.

1. At $v = \infty$ the algebra is $\mathbb{H}$, with the invariant $\frac12$ (@ex:lgco-real-quaternions).
2. At $v = 2$ the invariant is $\frac12$ by @ex:lgco-quaternion-two.
3. At an odd prime $p$ both entries are units. In @eq:lqfm-odd we have $\alpha = \beta = 0$, so $(-1, -1)_p = 1$. By @prop:lgco-quaternion-invariant the invariant is $0$, and the algebra is $M_2(\mathbb{Q}_p)$.

Only two invariants are not $0$, and their sum is $\frac12 + \frac12 = 1 = 0$ in $\mathbb{Q}/\mathbb{Z}$.
:::

::: solution exr:lgco-lean
In Mathlib, `IsMulCoboundary₁ f` is defined as `∃ x : M, ∀ g, g • x / x = f g`, here with `M = Lˣ`. This is the goal of the exercise, so the theorem closes it.

```lean
import Mathlib.RepresentationTheory.Homological.GroupCohomology.Hilbert90

open groupCohomology

example {K L : Type*} [Field K] [Field L] [Algebra K L] [FiniteDimensional K L]
    (f : Gal(L/K) → Lˣ) (hf : IsMulCocycle₁ f) :
    ∃ β : Lˣ, ∀ g : Gal(L/K), g • β / β = f g := by
  exact isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units f hf
```

We did not run Lean on it, so check it before you rely on it.

In Mathlib `Gal(L/K)` is notation for `L ≃ₐ[K] L`, the group of all automorphisms of $L$ over $K$. This group $G$ is finite, since $L/K$ is finite. Let $F = L^G$ be its fixed field. By Artin's theorem, $L/F$ is Galois with the group $G$. So the statement is Hilbert 90 for the Galois extension $L/F$, and it holds.

The proof in Mathlib does not pass through $F$. It uses Dedekind's theorem on the independence of characters. The distinct automorphisms $h \in G$ are linearly independent over $L$, so there is $z \in L$ with $c = \sum_{h \in G} f(h)h(z) \neq 0$. The cocycle rule gives $g(f(h)) = f(gh)f(g)^{-1}$, so
$$ g(c) = \sum_h g(f(h)) \, gh(z) = f(g)^{-1} \sum_h f(gh) \, gh(z) = f(g)^{-1} c . $$
So $f(g) = c/g(c) = g(\beta)/\beta$ with $\beta = c^{-1}$.
:::

::: solution exr:lgco-maximal-subfields
We take $L \subseteq K^{\mathrm{sep}}$, as we may. By @thm:lgco-period-index the class of $D$ has the period $m$, so $m \operatorname{inv}_K(D) = 0$. By part 2 of @prop:lgco-res, $L$ splits $D$. The algebra $D \otimes_K L$ is central simple over $L$ (@thm:csa-tensor) of degree $m$, so $D \otimes_K L \cong M_m(L)$.

Let $V$ be a simple module over $D \otimes_K L$, for example $L^m$ for $M_m(L)$. Then $\dim_L V = m$ and $\dim_K V = m^2$. Through $D = D \otimes 1$, the space $V$ is a left $D$-module. A module over a division algebra is free, so $V \cong D^k$, and $m^2 = \dim_K V = km^2$ gives $k = 1$. So $V \cong D$ as left $D$-modules.

The elements $1 \otimes \ell$ with $\ell \in L$ commute with $D \otimes 1$. So they act on $V$ by maps that are linear over $D$, and we get a ring homomorphism $L \to \operatorname{End}_D(V) \cong \operatorname{End}_D(D)$. A $D$-linear map $\phi$ of the left module $D$ is the right multiplication by $\phi(1)$, since $\phi(x) = \phi(x \cdot 1) = x\phi(1)$. The right multiplications compose in the reverse order. So we get a map $\iota \colon L \to D$ with $\iota(1) = 1$, $\iota(\ell + \ell') = \iota(\ell) + \iota(\ell')$ and $\iota(\ell\ell') = \iota(\ell')\iota(\ell)$. As $\ell\ell' = \ell'\ell$, also $\iota(\ell\ell') = \iota(\ell)\iota(\ell')$. So $\iota$ is a ring homomorphism, and it is linear over $K$, since $c \otimes 1 = 1 \otimes c$ for $c \in K$. It is injective, since $L$ is a field. So $\iota(L)$ is a subfield of $D$ isomorphic to $L$ over $K$.

If $f$ is a separable irreducible polynomial of degree $m$, then $L = K[x]/(f)$ embeds in $D$, and the image of $x$ is a root of $f$ in $D$.

For a Galois $L$, @lem:grco-splitting gives a second proof, as in @exr:lgco-quaternion-quadratic. Milne states the result for every extension of degree $m$ [@milne2020, Chapter IV, Remark 4.4]. For an inseparable $L$, which occurs only in the characteristic $p$, one needs the rule for the restriction to $L$, and @prop:lgco-res gives it only for $L \subseteq K^{\mathrm{sep}}$. @exr:lgco-laurent finds this rule in one case.
:::

::: solution exr:lgco-krull-closed
Here $\operatorname{Frob}$ is the map $x \mapsto x^p$, which A5 writes $\operatorname{Fr}$. For $\sigma \in G$ let $a_n(\sigma) \in \mathbb{Z}/n$ be the exponent with $\sigma = \operatorname{Frob}^{a_n(\sigma)}$ on $\mathbb{F}_{p^n}$. These are the components of the isomorphism of @thm:igal-galois-fp.

1. An element $x$ is fixed by $H$ exactly when $x^p = x$. The $p$ roots of $x^p - x$ are the elements of $\mathbb{F}_p$, so the fixed field of $H$ is $\mathbb{F}_p$. The fixed field of $G$ contains $\mathbb{F}_p$ and lies in that of $H$, so it is also $\mathbb{F}_p$. The automorphism of @ex:igal-not-power is not a power of $\operatorname{Frob}$, so $H \neq G$. Now @thm:lgco-krull says that $H' \mapsto \overline{\mathbb{F}}_p^{H'}$ is injective on the closed subgroups. The group $G$ is closed, and $H$ has the same fixed field. So $H$ is not closed, and the map is not injective on all subgroups.
2. The closure $\overline H$ is a closed subgroup. Its fixed field lies between $\mathbb{F}_p$ and the fixed field $\mathbb{F}_p$ of $H$. By part 1 of @thm:lgco-krull, $\overline H = \operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p) = G$. So $H$ is dense. One can also see this directly. The sets $\sigma\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_{p^n})$ form a base of the neighbourhoods of $\sigma$ (@def:igal-krull). This set consists of the $\tau$ with $a_n(\tau) = a_n(\sigma)$. If $a_n(\sigma)$ is the class of the integer $k$, then $\operatorname{Frob}^k$ lies in the set.
3. We work in $\widehat{\mathbb{Z}}$ with the families $a = (a_n)$, and we write the group additively. Let $N_d = \{a : a_d = 0\}$. It corresponds to $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_{p^d})$, which is open (@def:igal-krull).

   *Claim: $N_d = d\widehat{\mathbb{Z}}$.* If $a = db$, then $a_d = d b_d = 0$ in $\mathbb{Z}/d$, so $d\widehat{\mathbb{Z}} \subseteq N_d$. Let $a \in N_d$. For each $n$, the class $a_{dn} \in \mathbb{Z}/dn$ reduces to $a_d = 0$ modulo $d$. So $a_{dn}$ is the class of $d c_n$ for an integer $c_n$ that is well defined modulo $n$. Let $b_n$ be the class of $c_n$ in $\mathbb{Z}/n$. If $n' \mid n$, then $a_{dn}$ reduces to $a_{dn'}$ modulo $dn'$, so $c_n \equiv c_{n'} \pmod{n'}$, and the family $b = (b_n)$ lies in $\widehat{\mathbb{Z}}$. Also $db_n$ is the class of $dc_n$, which reduces to $a_n$ modulo $n$. So $a = db$.

   Now let $S$ be a subgroup of index $d$. The quotient $\widehat{\mathbb{Z}}/S$ has the order $d$, so $dx \in S$ for all $x$. So $N_d = d\widehat{\mathbb{Z}} \subseteq S$. So $S$ is a union of cosets of the open subgroup $N_d$, and it is open. Its complement is a union of cosets of $S$, so it is open too, and $S$ is closed. So a subgroup that is not closed, such as $H$, has infinite index.
:::

::: solution exr:lgco-kummer-three
1. From $\omega^2 = -1 - \omega$ we get $\lambda^2 = 1 - 2\omega + \omega^2 = -3\omega$. The element $\lambda$ satisfies $(1 - \lambda)^2 + (1 - \lambda) + 1 = 0$, that is, $\lambda^2 - 3\lambda + 3 = 0$. This polynomial is Eisenstein at $3$. By @thm:lunr-eisenstein, $K = \mathbb{Q}_3(\lambda)$ is totally ramified of degree $2$ over $\mathbb{Q}_3$, $\lambda$ is a uniformizer, and $\mathcal{O}_K = \mathbb{Z}_3[\lambda]$. The residue degree is $1$, so the residue field is $\mathbb{F}_3$.
2. Write $U^{(i)} = 1 + \lambda^i\mathcal{O}_K$. From $\lambda^2 = -3\omega$ and $\omega^3 = 1$ we get $3 = -\omega^2\lambda^2$. Let $x \in \mathcal{O}_K$. Then
   $$ (1 + \lambda x)^3 = 1 + 3\lambda x + 3\lambda^2x^2 + \lambda^3x^3 \equiv 1 + \lambda^3(x^3 - \omega^2 x) \pmod{\lambda^4} , $$
   since $3\lambda x = -\omega^2\lambda^3x$ and $3\lambda^2x^2 = -\omega^2\lambda^4x^2$. Modulo $\lambda$ we have $\omega \equiv 1$, and $t^3 = t$ for $t \in \mathbb{F}_3$. So $x^3 - \omega^2x \equiv x^3 - x \equiv 0 \pmod \lambda$, and $(1 + \lambda x)^3 \in U^{(4)}$. So $(U^{(1)})^3 \subseteq U^{(4)}$.

   For the other inclusion let $y \in \mathcal{O}_K$. In the same way
   $$ (1 + \lambda^2y)^3 = 1 + 3\lambda^2y + 3\lambda^4y^2 + \lambda^6y^3 \equiv 1 - \omega^2\lambda^4 y \pmod{\lambda^5} . $$
   Let $u \in U^{(4)}$, say $u = 1 + \lambda^4 z$. Choose $y$ with $-\omega^2 y \equiv z \pmod\lambda$. Then $u$ and $(1 + \lambda^2y)^3$ agree modulo $\lambda^5$, so their quotient $u'$ lies in $U^{(5)}$. Now $\lvert 3 \rvert = \lvert\lambda\rvert^2$, so $\lvert u' - 1 \rvert \leq \lvert \lambda \rvert^5 < \lvert 3 \rvert^2$. By @prop:lhen-powers with $m = 3$, $u' = v^3$ with $\lvert v - 1 \rvert = \lvert u' - 1 \rvert/\lvert 3 \rvert < 1$, so $v \in U^{(1)}$. So $u = ((1 + \lambda^2y)v)^3 \in (U^{(1)})^3$.
3. By @prop:lcmp-units, $K^\times = \lambda^{\mathbb{Z}} \times U_K$. The residue field is $\mathbb{F}_3$, so $U_K/U^{(1)} \cong \{\pm 1\}$, and $U_K = \{\pm 1\} \times U^{(1)}$. As $(-1)^3 = -1$, part 2 gives
   $$ K^{\times 3} = \lambda^{3\mathbb{Z}} \times \{\pm 1\} \times U^{(4)} , \qquad K^\times/K^{\times 3} \cong \mathbb{Z}/3 \times U^{(1)}/U^{(4)} . $$
   Each layer $U^{(i)}/U^{(i+1)}$ has $3$ elements, so $U^{(1)}/U^{(4)}$ has $27$ elements. By part 2 the cube of each of its elements is $1$. An abelian group of order $27$ and exponent $3$ is $(\mathbb{Z}/3)^3$. So $K^\times/K^{\times 3} \cong (\mathbb{Z}/3)^4$.
4. Here $\mu_3 \subset K$, and $3 \neq 0$ in $K$. By @prop:lgco-kummer-theory the cyclic extensions of degree $3$ correspond to the subgroups of order $3$ of $(\mathbb{Z}/3)^4$. Each such subgroup has $2$ generators, so there are $(3^4 - 1)/2 = 40$ of them. The largest abelian extension of exponent $3$ belongs to $\Delta = K^\times$, and its degree is $[K^\times : K^{\times 3}] = 81$.
5. Since $\lambda^6 = (-3\omega)^3 = -27$, we have $1 + 27\mathcal{O}_K = U^{(6)}$. So the program computes in $U^{(1)}/U^{(6)}$, which has $3^5 = 243$ elements. By part 2 the cubes form $U^{(4)}/U^{(6)}$, with $9$ elements. We write the elements of $\mathcal{O}_K/27$ as $a + b\omega$ with $a, b \in \mathbb{Z}/27$, and we use $\omega^2 = -1 - \omega$. An element lies in $U^{(1)}$ when $a + b \equiv 1 \pmod 3$, since $\omega \equiv 1 \pmod\lambda$ and $\lambda \mid 3$.

   ```python
   M = 27

   def mul(x, y):
       a, b = x
       c, d = y
       # (a + b w)(c + d w), w^2 = -1 - w
       return ((a * c - b * d) % M, (a * d + b * c - b * d) % M)

   def cube(x):
       return mul(x, mul(x, x))

   units1 = [(a, b) for a in range(M) for b in range(M) if (a + b - 1) % 3 == 0]
   image = set(cube(x) for x in units1)
   print("size of U1 mod 27:", len(units1))
   print("size of cube image mod 27:", len(image))
   print("index of cubes in U1:", len(units1) // len(image))
   print("total index K^x / K^x3:", 3 * len(units1) // len(image))
   print("omega in image:", (0, 1) in image)
   ```

   It prints $243$, $9$, $27$, $81$ and `False`. So the cubes have the index $27$ in $U^{(1)}$, the index of $K^{\times 3}$ in $K^\times$ is $81$, and $\omega$ is not a cube in $K$. A version that also lists $U^{(5)}$ modulo $27$ finds its $3$ elements inside the image, as the proof of part 2 says.
:::

::: solution exr:lgco-laurent
1. We list the places.

   - Section 2. The field $K$ is not perfect, so we work with $K^{\mathrm{sep}}$ and not with an algebraic closure. Each class has a Galois splitting field by @prop:lgco-separable-splitting, although a maximal subfield can be inseparable (@pit:lgco-inseparable-maximal). Kummer theory holds only for $n$ prime to $p$, but the Brauer group does not use it.
   - Section 3. The extensions $K_n = \mathbb{F}_{q^n}((t))$ are separable. The proof of @prop:lgco-units-unramified uses only the layers of the unit filtration and completeness, so it holds in the characteristic $p$.
   - Section 4. The open subgroup of @lem:lgco-open-trivial comes from a normal basis and needs no logarithm, so it holds in every characteristic. The solvability of @cor:lrmg-solvable holds for all local fields.
   - Section 5. The restriction rule @prop:lgco-res is proved only for $L \subseteq K^{\mathrm{sep}}$.

   With these remarks, @thm:lgco-brauer holds for $K$, and $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$.
2. The polynomial $x^p - t$ is Eisenstein over $\mathbb{F}_q[[t]]$, so it is irreducible and $[E : K] = p$. The field $\mathbb{F}_q((s))$ contains $t = s^p$ and $s$, so it contains $K(s)$. As a vector space over $K = \mathbb{F}_q((s^p))$ it is $\bigoplus_{i=0}^{p-1} s^iK$, of dimension $p$. So $E = K(s) = \mathbb{F}_q((s))$. In the characteristic $p$, $(\sum a_i s^i)^p = \sum a_i^p t^i \in K$ for $a_i \in K$, so $E/K$ is purely inseparable. The polynomial $x^p - t = (x - s)^p$ has only the one root $s$, so $s$ is not separable over $K$, and $E \not\subseteq K^{\mathrm{sep}}$.
3. The polynomial $x^p - t$ is also Eisenstein over $\mathbb{F}_{q^m}[[t]]$, so $K_m \otimes_K E \cong K_m[x]/(x^p - t)$ is the field $K_m(s) = \mathbb{F}_{q^m}((s)) = E_m$, by the argument of part 2 over $\mathbb{F}_{q^m}$. The map $\operatorname{Frob} \otimes 1$ sends $\sum a_i s^i$ to $\sum \operatorname{Frob}(a_i)s^i$, with $\operatorname{Frob}(a) = a^q$ on $\mathbb{F}_{q^m}$. This is the Frobenius of the unramified extension $E_m/E$. So
   $$ (K_m/K, \operatorname{Frob}, t^r) \otimes_K E = \bigoplus_{i=0}^{m-1} E_m u^i , \qquad ux = \operatorname{Frob}(x)u , \quad u^m = t^r = s^{pr} , $$
   which is $(E_m/E, \operatorname{Frob}, s^{pr})$. By @prop:lgco-cyclic-invariant for $E$ with the uniformizer $s$, its invariant is $\frac{pr}m = p \cdot \frac rm$. By part 2 of @thm:lgco-period-index every class $x \in \operatorname{Br}(K)$ is the class of some $(K_m/K, \operatorname{Frob}, t^r)$, with $\operatorname{inv}_K(x) = \frac rm$. So $\operatorname{inv}_E(x \otimes_K E) = p\operatorname{inv}_K(x)$.
4. By part 3, $E$ splits $x$ exactly when $p\operatorname{inv}_K(x) = 0$, that is, when $\operatorname{inv}_K(x) \in \frac1p\mathbb{Z}/\mathbb{Z}$. These are the classes that a separable extension of degree $p$ splits. The algebra of @pit:lgco-inseparable-maximal has the invariant $\frac1p$, and its maximal subfield $K(u)$ with $u^p = t$ is isomorphic to $E$. This agrees: $E$ splits it, as a maximal subfield must (@prop:csa-subfield-splits).
:::

::: solution exr:lgco-cube-root
1. The polynomial $x^3 - 2$ is Eisenstein at $2$, so it is irreducible and $[L : K] = 3$. It is separable, since $K$ has the characteristic $0$. If $L/K$ were Galois, $L$ would contain the roots $\sqrt[3]2$ and $\zeta_3\sqrt[3]2$, and so $\zeta_3$. But $x^2 + x + 1$ is irreducible modulo $2$, so $K(\zeta_3) = K_2$ has the degree $2$, and $2$ does not divide $3$. So $L/K$ is not Galois.
2. In $A_1$ the generator $u$ has $u^3 = 2$, so take $w = u$. In $A_2$ the generator $u$ has $u^3 = 4$. Take $w' = u^2/2$. Then $w'^3 = u^6/8 = 16/8 = 2$. The subalgebra $K[w]$ is a quotient of the field $K[x]/(x^3 - 2)$, and it is not $0$, so $K[w] \cong L$. The same holds for $w'$. So $L$ is a subfield of degree $3$ of each algebra, and by @prop:csa-subfield-splits it splits both. This agrees with part 2 of @prop:lgco-res, since $3 \cdot \frac13 = 3 \cdot \frac23 = 0$. In particular $\operatorname{Br}(L/K) = \{0, [A_1], [A_2]\}$.
3. @cor:grco-cyclic-algebra is a statement about a cyclic Galois extension. The field $L$ is not Galois over $K$, so the corollary says nothing about it. For an extension that is not Galois, $\operatorname{Br}(L/K)$ need not be isomorphic to $K^\times/N(L^\times)$, and this example shows it.
4. The field $K_3$ is a maximal subfield of $A_1 = (K_3/K, \operatorname{Frob}, 2)$, so it splits $A_1$. It is Galois of degree $3$. The Galois closure of $L$ is $M = K(\sqrt[3]2, \zeta_3)$, the splitting field of $x^3 - 2$. Its degree is $6$, since it contains $L$ of degree $3$ and $K_2$ of degree $2$, and its group is $S_3$. It splits $A_1$, since it contains $L$: $A_1 \otimes_K M \cong (A_1 \otimes_K L) \otimes_L M$. Also $6 \cdot \frac13 = 0$.
:::

::: solution exr:lgco-perfect-residue
The route below is ours. We use Serre's Theorem 1 as the first fact. After Theorem 1 Serre notes that the Brauer group of $K$ may be identified with $H^2(K_{\mathrm{nr}}/K)$ [@serre1979, Chapter XII, Section 1, Corollary]. The steps after that are not in the pages we opened.

1. Let $U^{(i)} = 1 + \pi^i\mathcal{O}_L$ for $i \geq 1$. These are $G$-submodules, since $G$ preserves the valuation of $L$. For $i \geq 1$ the map $1 + \pi^ix \mapsto \bar x$ is an isomorphism $U^{(i)}/U^{(i+1)} \to \ell$ of groups, and since $\pi \in K$ it commutes with $G$, which acts on $\ell$ through $G \cong \operatorname{Gal}(\ell/k)$. By @cor:tcoh-additive the additive group $\ell$ is cohomologically trivial. The field $L$ is complete by part 1 of @cor:lext-unique, and the argument for completeness in the proof of @prop:lgco-units-unramified shows that $U^{(1)}$ is complete for this filtration. By @lem:lgco-complete-limit, $U^{(1)}$ is cohomologically trivial.

   The reduction gives an exact sequence of $G$-modules $1 \to U^{(1)} \to U_L \to \ell^\times \to 1$. By the long exact sequence (@thm:tcoh-long-exact), $\widehat{H}^q(G, U_L) \cong \widehat{H}^q(G, \ell^\times)$ for all $q$. For $q = 2$ this is $\operatorname{Br}(\ell/k)$ by @thm:grco-brauer. Since $\pi$ is fixed by $G$, $L^\times = U_L \times \pi^{\mathbb{Z}}$ is a product of $G$-modules, with $\pi^{\mathbb{Z}} \cong \mathbb{Z}$ trivial. So
   $$ H^2(G, L^\times) \cong H^2(G, U_L) \oplus H^2(G, \mathbb{Z}) \cong \operatorname{Br}(\ell/k) \oplus \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z}) , $$
   where the last step is the isomorphism $\delta$ of @eq:clfm-delta-characters.
2. By the first fact each class of $\operatorname{Br}(K)$ is split by a finite unramified extension. This extension lies in a finite unramified Galois extension $L \subseteq K^{\mathrm{sep}}$. Indeed, its residue field lies in a finite Galois extension $\ell$ of $k$, and by the second fact the field $L$ with the residue field $\ell$ contains it. So $\operatorname{Br}(K)$ is the union of the groups $\operatorname{Br}(L/K) \cong H^2(\operatorname{Gal}(L/K), L^\times)$ over these $L$, and by part 1 of @prop:lgco-brauer-limit the maps of the union are the inflations.

   Let $L \subseteq L'$ with the residue fields $\ell \subseteq \ell'$ and the groups $G$, $G'$. Both fields have the uniformizer $\pi$, so $L^\times = U_L \times \pi^{\mathbb{Z}}$ lies in $L'^\times = U_{L'} \times \pi^{\mathbb{Z}}$ factor by factor. So the inflation is the sum of two inflations. On the units it is the inflation $H^2(G, \ell^\times) \to H^2(G', \ell'^\times)$, since reduction is compatible with the inclusion, and this is the inclusion $\operatorname{Br}(\ell/k) \subseteq \operatorname{Br}(\ell'/k)$ (part 1 of @prop:lgco-brauer-limit for $k$). On $\mathbb{Z}$ it corresponds under $\delta$ to $\chi \mapsto \chi \circ (G' \to G)$, since $\delta$ commutes with inflation. So
   $$ \operatorname{Br}(K) \cong \bigcup_\ell \operatorname{Br}(\ell/k) \oplus \bigcup_\ell \operatorname{Hom}(\operatorname{Gal}(\ell/k), \mathbb{Q}/\mathbb{Z}) , $$
   where $\ell$ runs over the finite Galois extensions of $k$ in $\bar k$. The field $k$ is perfect, so $\bar k = k^{\mathrm{sep}}$, and the first union is $\operatorname{Br}(k)$ by part 2 of @prop:lgco-brauer-limit. A continuous $\chi \colon G_k \to \mathbb{Q}/\mathbb{Z}$ has an open kernel, since $\mathbb{Q}/\mathbb{Z}$ is discrete. By @thm:lgco-krull this kernel contains $G_\ell$ for a finite Galois $\ell$ (take the Galois closure of its fixed field), so $\chi$ comes from $\operatorname{Gal}(\ell/k)$. So the second union is $\operatorname{Hom}_c(G_k, \mathbb{Q}/\mathbb{Z})$, and
   $$ \operatorname{Br}(K) \cong \operatorname{Br}(k) \oplus \operatorname{Hom}_c(G_k, \mathbb{Q}/\mathbb{Z}) . $$
   The splitting depends on the choice of $\pi$. The map $\operatorname{Br}(K) \to \operatorname{Hom}_c(G_k, \mathbb{Q}/\mathbb{Z})$ and its kernel $\operatorname{Br}(k)$ do not.
3. For $K = \mathbb{C}((t))$ the residue field $\mathbb{C}$ is algebraically closed. So $\operatorname{Br}(\mathbb{C}) = 0$ (@exr:lgco-complex) and $G_{\mathbb{C}} = 1$, and $\operatorname{Br}(\mathbb{C}((t))) = 0$.

   For $K = \mathbb{R}((t))$ we get $\operatorname{Br}(\mathbb{R}) \oplus \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong (\mathbb{Z}/2)^2$. We can see the four classes. The only unramified extensions are $K$ and $L = \mathbb{C}((t))$, so $\operatorname{Br}(K) = \operatorname{Br}(L/K) \cong K^\times/N(L^\times)$ by @cor:grco-cyclic-algebra. The norm of $t^m c(1 + tg)$ with $c \in \mathbb{C}^\times$ and $g \in \mathbb{C}[[t]]$ is $t^{2m}\lvert c \rvert^2 h$ with $h \in 1 + t\mathbb{R}[[t]]$. Each element of $1 + t\mathbb{R}[[t]]$ is a square in $K$ by @prop:lhen-powers, and a square $y^2$ with $y \in K$ is the norm of $y$. So $N(L^\times) = t^{2\mathbb{Z}} \times \mathbb{R}_{>0} \times (1 + t\mathbb{R}[[t]])$, and the quotient has the representatives $1$, $-1$, $t$ and $-t$. The four classes are those of the quaternion algebras $(-1, b) = (L/K, \text{conjugation}, b)$ for these $b$. The class of $(-1, -1) = \mathbb{H} \otimes_{\mathbb{R}} K$ comes from $\operatorname{Br}(\mathbb{R})$.

   For $K = \mathbb{Q}_p$ the residue field is $\mathbb{F}_p$. Its Brauer group is $0$ by @thm:csa-little-wedderburn, and $G_{\mathbb{F}_p} \cong \widehat{\mathbb{Z}}$ with the generator $\operatorname{Frob}$ of a dense subgroup (@exr:lgco-krull-closed). A continuous $\chi$ is determined by $\chi(\operatorname{Frob})$, since two continuous maps to the discrete group $\mathbb{Q}/\mathbb{Z}$ that agree on a dense subgroup are equal. Each element of $\mathbb{Q}/\mathbb{Z}$ of order $n$ is the value of a character that factors through $\mathbb{Z}/n$. So $\operatorname{Hom}_c(\widehat{\mathbb{Z}}, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Q}/\mathbb{Z}$, and the formula gives $\operatorname{Br}(\mathbb{Q}_p) \cong \mathbb{Q}/\mathbb{Z}$, as @thm:lgco-brauer says.
:::

::: solution exr:lgco-totally-ramified
1. *The fields.* Let $L_m = LK_m$. The field $L \cap K_m$ is totally ramified and unramified over $K$, so it is $K$. So $L_m/K_m$ is Galois, and restriction gives $\operatorname{Gal}(L_m/K_m) \cong G$. Through it $G$ acts on $L_m$, fixing $K_m$. For $m \mid m'$ we have $L_m \subseteq L_{m'}$, and the actions agree. So $G$ acts on the field $\Omega = \bigcup_m L_m$. The extension $L_m/L$ is unramified of degree $m$, so the normalized valuation $w_m$ of $L_m$ restricts to $w$ on $L$, and to $w_m$ on $L_m$ inside $L_{m'}$. So there is one $w' \colon \Omega^\times \to \mathbb{Z}$ that extends all of them, and $w = w' \circ \iota$ for the inclusion $\iota \colon L^\times \to \Omega^\times$. The valuation of $L_m$ is the only one that extends the valuation of $K_m$ (@cor:lext-unique), so $w_m \circ \sigma = w_m$ for $\sigma \in G$, and $w'$ is a map of $G$-modules. So $w_* = w'_* \circ \iota_*$, and it is enough to show that $\Omega^\times$ is cohomologically trivial.

   *The first two degrees.* Let $H$ be a subgroup of $G$, $F = L^H$ and $F_m = FK_m$. Then $L_m/F_m$ is Galois with the group $H$. A cochain of the finite group $H$ with values in $\Omega^\times$ takes finitely many values, so they lie in one $L_m^\times$, and so does every equation between cochains. So $H^q(H, \Omega^\times)$ is the union of the images of the groups $H^q(H, L_m^\times)$ for $q \geq 1$. By Hilbert 90, $H^1(H, L_m^\times) = 0$, so $H^1(H, \Omega^\times) = 0$.

   For $q = 2$, $H^2(H, L_m^\times) \cong \operatorname{Br}(L_m/F_m)$ by @thm:grco-brauer. Let $m \mid m'$. The map $L_m \otimes_{F_m} F_{m'} \to L_{m'}$ is onto, since its image is a field that contains $L_m$ and $F_{m'}$. Both sides have the dimension $\lvert H \rvert m'/m$ over $F_m$, so it is an isomorphism, and it commutes with $H$. So for a cocycle $f$ with values in $L_m^\times$, $A_f \otimes_{F_m} F_{m'} = \bigoplus_h L_{m'}u_h$ is the crossed product of $f$ over $F_{m'}$. So the map $H^2(H, L_m^\times) \to H^2(H, L_{m'}^\times)$ is $x \mapsto x \otimes_{F_m} F_{m'}$. The field $F_{m'}$ has the degree $m'/m$ over $F_m$, so by part 1 of @prop:lgco-res it multiplies the invariants by $m'/m$. The classes split by $L_m$ have the invariants in $\frac1{\lvert H \rvert}\mathbb{Z}/\mathbb{Z}$ (@thm:lgco-brauer). Take $m' = m\lvert H \rvert$. Then each class goes to $0$. So $H^2(H, \Omega^\times) = 0$. This is the same mechanism as in [@serre1979, Chapter XIII, Section 1, Proposition 2]: in the directed system the map is induced by multiplication by $m$, and it is zero when $m$ is a multiple of the order.

   By @thm:tcoh-vanishing, $\Omega^\times$ is cohomologically trivial. So $w_* = 0$ on $\widehat{H}^q(G, L^\times)$ for every $q \in \mathbb{Z}$.
2. The valuation gives the exact sequence $1 \to U_L \to L^\times \xrightarrow{w} \mathbb{Z} \to 0$. Its long exact sequence (@thm:tcoh-long-exact) contains
   $$ \widehat{H}^{q-1}(G, L^\times) \xrightarrow{w_* = 0} \widehat{H}^{q-1}(G, \mathbb{Z}) \xrightarrow{\delta} \widehat{H}^q(G, U_L) \to \widehat{H}^q(G, L^\times) \xrightarrow{w_* = 0} \widehat{H}^q(G, \mathbb{Z}) . $$
   So $0 \to \widehat{H}^{q-1}(G, \mathbb{Z}) \to \widehat{H}^q(G, U_L) \to \widehat{H}^q(G, L^\times) \to 0$ is exact.

   For $q = 1$: $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$ and $H^1(G, L^\times) = 0$, so $H^1(G, U_L) \cong \mathbb{Z}/n$.

   For $q = 2$: $\widehat{H}^1(G, \mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Z}) = 0$, since $G$ is finite. So the inclusion gives $H^2(G, U_L) \cong H^2(G, L^\times)$, a cyclic group of order $n$.
3. The map $\delta \colon \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n \to H^1(G, U_L)$ is an isomorphism by part 2, so $\delta(1)$ generates. To compute it, lift $1$ to $\Pi$, which has $w(\Pi) = 1$. Then $\delta(1)$ is the class of $s \mapsto s(\Pi)/\Pi$, which takes values in $U_L$.
4. By the case $q = 2$ of part 2, each class in $H^2(G, L^\times)$ is the class of a cocycle $f$ with values in $U_L$. By @thm:grco-brauer, each class of $\operatorname{Br}(L/K)$ is then $[A_f]$ for such an $f$. All the values of $f$ have the valuation $0$, but $\operatorname{Br}(L/K)$ has $n$ classes with $n$ different invariants. So the invariant is not a function of the valuations of the values. For $K_n$ the situation is the opposite: $H^2(\operatorname{Gal}(K_n/K), U_{K_n}) = 0$ (@prop:lgco-units-unramified), so only the trivial class has a cocycle with values in the units, and the invariant is read off from $v$.
:::
