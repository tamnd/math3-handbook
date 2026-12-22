---
title: Solutions
---

## Check yourself

::: answer chk:flt-opening
1. Not for $n \ge 2$: multiplication by $n$ is injective on $\mathbb{Z}$, and it is $0$ on $\mathbb{Z}/n \neq 0$ after tensoring. For $n = 1$ the target is the zero ring, which is the zero module, and it is flat.
2. $x^2y^5 = (xy)^2y^3 = t^2y^3$ and $3x^4y = 3t\,x^3$, so the element is $t^2 \cdot y^3 + 3t \cdot x^3$.
3. It is $k[x, u]/(x, xu - 1) = 0$, since $1 = xu - (xu - 1)$ lies in the ideal. The fibre is empty.
:::

::: answer chk:flt-ideal-criterion
1. $I \cong A/(x) = k$, so $I \otimes_A M \cong k \otimes_A k \cong k$ is not $0$. But $\mu_I(x \otimes m) = xm = 0$. So $\mu_I$ is the zero map on a nonzero module, and $M$ is not flat.
2. For $I = 0$ the module $I \otimes_A M$ is $0$. For $I = A$ the map $\mu_I$ is the isomorphism $A \otimes_A M \cong M$.
3. No. Let $\mathfrak{m} = (2, x)$. The space $\mathfrak{m}/\mathfrak{m}^2$ over $\mathbb{F}_2$ has the basis $2, x$. Let $f_2$ and $f_x$ be the two coordinates of the class of $f \in \mathfrak{m}$. The bilinear map $(f, g) \mapsto f_2 g_x$ into $\mathbb{F}_2$ gives a map on $\mathfrak{m} \otimes \mathfrak{m}$ that sends $2 \otimes x - x \otimes 2$ to $1$. So this element is not $0$, and $\mu_{\mathfrak{m}}$ sends it to $2x - x \cdot 2 = 0$.
:::

::: answer chk:flt-equational
1. Here $a = (4, -6)$ and the column $x$ has the entries $3, 2$. Take $q = 1$, the column $B$ with the entries $3, 2$, and $y = 1$. Then $x = By$ and $aB = 12 - 12 = 0$.
2. A trivial form would be $\bar 1 = \sum_j b_j y_j$ with $x b_j = 0$ in $k[x]$. Then all $b_j = 0$, so $\bar 1 = 0$, which is false.
3. No. Suppose $x = \sum_j b_{1j}y_j$ and $y = \sum_j b_{2j}y_j$ with $y_j \in (x, y)$ and $y b_{1j} - x b_{2j} = 0$. Then $b_{1j} = x c_j$ and $b_{2j} = y c_j$ with $c_j \in k[x, y]$, since $x$ divides $yb_{1j}$. So $x = x\sum_j c_jy_j$, and $1 = \sum_j c_j y_j$ lies in $(x, y)$. This is false.
:::

::: answer chk:flt-local
1. $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, so $\mathbb{Z}/2$ is a direct summand of the free module of rank $1$. It is projective and flat. It is not free, since a nonzero finite free module has at least $6$ elements.
2. The presentation matrix has one column with the entries $1, 2$. So $\operatorname{Fitt}_0 = 0$, since there are no $2 \times 2$ minors, and $\operatorname{Fitt}_1 = (1, 2) = \mathbb{Z}$. By @prop:flt-projective the module is locally free of rank $1$, so it is flat. It is even free, with the class of $(0, 1)$ as a basis.
3. No. Let $\mathfrak{m}_{\mathfrak{m}}$ be free over $A_{\mathfrak{m}}$, with $A = k[x, y]$. It needs two generators, since $\mathfrak{m}/\mathfrak{m}^2$ has dimension $2$, so its rank is $2$. Localizing further at $(0)$ gives the field $k(x, y)$, of dimension $1$ over itself, a contradiction.
:::

::: answer chk:flt-faithful
1. No. The primes of $\mathbb{Z}_{(2)}$ are $(0)$ and $(2)$. The map misses $(p)$ for every odd prime $p$, and $p\mathbb{Z}_{(2)} = \mathbb{Z}_{(2)}$.
2. The image of $\operatorname{Spec} A_f$ is $D(f)$. It is all of $\operatorname{Spec} A$ exactly when $f$ lies in no prime ideal, that is, when $f$ is a unit.
3. For $I = (2)$ we have $I\mathbb{Q} = \mathbb{Q}$, which contracts to $\mathbb{Z} \ne (2)$.
:::

::: answer chk:flt-going-down
1. The base has dimension $1$, and $\mathbb{Z}_{(p)}[x]_{(p, x)}$ has dimension $2$. The fibre ring is $\mathbb{F}_p[x]_{(x)}$, of dimension $1$, and $2 = 1 + 1$.
2. $B/\mathfrak{m}B$ is the field $B/\mathfrak{n}$, of dimension $0$. So $\dim B = \dim A$.
3. No. The prime $(0)$ of $\mathbb{Z}/2$ lies over $(2)$, and $(0) \subset (2)$, but no prime of $\mathbb{Z}/2$ lies over $(0)$.
:::

::: answer chk:flt-completion
1. $(2)^n = (2)$ for $n \ge 1$, so $\hat{A} = A/(2) = \mathbb{F}_2$. It is a direct summand of $\mathbb{Z}/6$, so it is flat. The maximal ideal $(3)$ does not contain $I$, and $3\mathbb{F}_2 = \mathbb{F}_2$. So $\hat{A}$ is not faithfully flat, as part 2 says.
2. No. The element $x - 1$ is a unit of $k[[x, y]]$, so the maximal ideal $(x - 1, y)$ generates the unit ideal. In part 2 of @prop:flt-completion, $(x, y)$ is not contained in every maximal ideal.
3. Flatness speaks about $\mathbb{Z}_p \otimes -$. The inclusion $\mathbb{Z} \to \mathbb{Q}$ gives the injective map $\mathbb{Z}_p \to \mathbb{Z}_p \otimes \mathbb{Q}$. Completion gives $\mathbb{Z}_p \to \hat{\mathbb{Q}} = 0$, which is not injective. The two functors differ on $\mathbb{Q}$, because $\mathbb{Q}$ is not finitely generated.
:::

::: answer chk:flt-families
1. Yes. The polynomial $x^2 - ty$ has degree $1$ in $t$, with the coefficients $x^2$ and $-y$, which have no common factor. So it is irreducible, and the ring is a domain. A nonzero element of $k[t]$ is no multiple of $x^2 - ty$, so $k[t]$ embeds. Hence the ring is torsion-free, and it is flat by @prop:flt-pid. The fibre over $t = 0$ is $k[x, y]/(x^2)$, which is not reduced. For $t = c \neq 0$ the fibre is $k[x, y]/(x^2 - cy) \cong k[x]$.
2. The ring is $\mathbb{Z}[\frac1n]$ for $n \neq 0$ and the zero ring for $n = 0$. Both are flat, so the answer is all $n$. It is faithfully flat only for $n = \pm 1$. Every prime divisor of $n$ becomes a unit, and the zero ring is not faithfully flat over $\mathbb{Z}$.
3. The module is $\mathbb{Z}^{3 - 2} = \mathbb{Z}$. It is free of rank $1$, so it is flat.
:::

## Exercises

::: solution exr:flt-rationals
Let $I = (n)$. For $n = 0$ there is nothing to show. For $n \neq 0$ every element of $I \otimes \mathbb{Q}$ is $n \otimes q$, since $na \otimes q' = n \otimes aq'$. If $\mu_I(n \otimes q) = nq = 0$, then $q = 0$. So $\mu_I$ is injective for every ideal, and $\mathbb{Q}$ is flat.

For $\mathbb{Z}/2$ take $I = (2) \cong \mathbb{Z}$. Then $I \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ has the nonzero element $2 \otimes \bar 1$, and $\mu_I(2 \otimes \bar 1) = \bar 2 = 0$. The injective map $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$, becomes the zero map $\mathbb{Z}/2 \to \mathbb{Z}/2$.
:::

::: solution exr:flt-summand
Let $M = M_1 \oplus M_2$ be flat and $N' \to N$ injective. The tensor product respects direct sums, so $N' \otimes_A M \to N \otimes_A M$ is the direct sum of the two maps $N' \otimes_A M_i \to N \otimes_A M_i$. A direct sum of maps is injective only if both maps are. So $M_1$ is flat.

A submodule of a flat module need not be flat. In @ex:flt-maximal-ideal the ideal $(x, y)$ of $k[x, y]$ is a submodule of the free module $k[x, y]$, and it is not flat.
:::

::: solution exr:flt-not-faithful
$\mathbb{Q}$ is a localization of $\mathbb{Z}$, so it is flat. It is not faithfully flat, because $\mathbb{Z}/2 \neq 0$ and $\mathbb{Z}/2 \otimes \mathbb{Q} = 0$. The sequence $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$ is not exact at the second $\mathbb{Z}$. After tensoring it is $\mathbb{Q} \xrightarrow{2} \mathbb{Q} \to 0$, which is exact.

The map $\mathbb{Z} \to S^{-1}\mathbb{Z}$ is flat, so by @thm:flt-faithful it is faithfully flat exactly when no prime number $p$ has $pS^{-1}\mathbb{Z} = S^{-1}\mathbb{Z}$. This equation holds exactly when $p$ divides an element of $S$. So the condition is $S \subseteq \{1, -1\}$, and then $S^{-1}\mathbb{Z} = \mathbb{Z}$.
:::

::: solution exr:flt-dedekind
1. Let $A$ be a domain, $M$ flat and $a \ne 0$ in $A$. Multiplication $a : A \to A$ is injective, so $a : M \to M$ is injective after tensoring. Hence $am = 0$ implies $m = 0$.
2. Let $(a/s)(x/u) = 0$ in $M_{\mathfrak{m}}$ with $a/s \neq 0$. There is a $v \notin \mathfrak{m}$ with $vax = 0$ in $M$. Since $va \neq 0$ and $M$ is torsion-free, $x = 0$. So $M_{\mathfrak{m}}$ is torsion-free. The ring $A_{\mathfrak{m}}$ is a field or a discrete valuation ring (@prop:dede-local), in both cases a principal ideal domain. By A6, @thm:injf-flat-torsion-free, $M_{\mathfrak{m}}$ is flat over $A_{\mathfrak{m}}$.
3. By @prop:flt-local a module that is flat at every maximal ideal is flat. This and part 1 prove the proposition. The module $\mathbb{Z}[\sqrt{-5}]/(3)$ is not $0$, and $3$ kills it. It has torsion, so it is not flat.
:::

::: solution exr:flt-xy-family
1. We have $B \cong k[x, y]$ with $t = xy$. This is a domain, and $k[t] \to k[x, y]$ is injective, since the powers $(xy)^n$ are different monomials. So $B$ has no torsion over the principal ideal domain $k[t]$, and it is flat.

   For the basis, look at $t^a x^i = x^{a + i}y^a$ with $i \geq 0$ and $t^a y^j = x^a y^{a + j}$ with $j \ge 1$. The first are the monomials with exponent of $x$ at least that of $y$, the second are the others, and each monomial occurs once. A linear relation $\sum_i f_i(t)x^i + \sum_j g_j(t)y^j = 0$ is thus a relation between different monomials. So all coefficients of all $f_i$ and $g_j$ are $0$.
2. Yes, since $B$ is a free module and not $0$. Geometrically, every curve $xy = c$ is nonempty.
3. $x^i \cdot y^j = t^j x^{i - j}$ if $i \geq j$, and $t^i y^{j - i}$ if $i < j$. In the fibre over $t = 0$ the product is $0$ when $i, j \ge 1$, as it must be in $k[x, y]/(xy)$.
:::

::: solution exr:flt-axes
1. In $B$ the relation $x \cdot y = 0$ holds, with coefficient $x \in A$ and element $y \in B$. If it were trivial, then $y = \sum_j b_j y_j$ with $b_j \in A$ and $x b_j = 0$. Since $A$ is a domain, $b_j = 0$, so $y = 0$. But $y \neq 0$ in $B$. By @thm:flt-equational, $B$ is not flat.
2. Every element of $I \otimes_A B$ is $x \otimes b$ for a unique $b$, since $I \cong A$. It goes to $xb$. Write $b = c + xf(x) + yg(y)$ with $c \in k$. Then $xb = cx + x^2f(x)$, which is $0$ only for $c = 0$ and $f = 0$. So the kernel consists of the $x \otimes yg(y)$, and it is isomorphic to $yB$.
3. For $\mathfrak{p} \neq (x)$ the element $x$ is a unit of $A_{\mathfrak{p}}$. Then $xy = 0$ gives $y = 0$ in $B_{\mathfrak{p}}$, so $B_{\mathfrak{p}} = A_{\mathfrak{p}}$ is flat. For $\mathfrak{p} = (x)$ let $s \in k[x]$ with $s(0) \neq 0$. Then $sy = s(0)y \neq 0$, so $y \ne 0$ in $B_{\mathfrak{p}}$, while $xy = 0$. So $B_{\mathfrak{p}}$ has torsion over the domain $A_{\mathfrak{p}}$, and it is not flat. The answer is all primes except $(x)$.
:::

::: solution exr:flt-local
1. The map $n \otimes m \mapsto n \otimes m/1$ has the inverse $n \otimes (m/s) \mapsto \frac1s n \otimes m$. The inverse is well defined. If $m/s = m'/s'$, there is a $u \notin \mathfrak{p}$ with $us'm = usm'$, and
$$ \tfrac{1}{s}n \otimes m = \tfrac{1}{uss'}n \otimes us'm = \tfrac{1}{uss'}n \otimes usm' = \tfrac{1}{s'}n \otimes m' . $$
   Both maps are compatible with maps of $N$. Let $M$ be flat over $A$ and $N' \to N$ an injective map of $A_{\mathfrak{p}}$-modules. Then $N' \otimes_A M \to N \otimes_A M$ is injective, and this is $N' \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}} \to N \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}}$. So $M_{\mathfrak{p}}$ is flat over $A_{\mathfrak{p}}$.
2. The localization of $N \otimes_A M$ at $\mathfrak{m}$ is $A_{\mathfrak{m}} \otimes_A N \otimes_A M \cong N_{\mathfrak{m}} \otimes_A M$. By part 1 this is $N_{\mathfrak{m}} \otimes_{A_{\mathfrak{m}}} M_{\mathfrak{m}}$. Now let all $M_{\mathfrak{m}}$ be flat, and let $N' \to N$ be an injective map of $A$-modules. Then $N'_{\mathfrak{m}} \to N_{\mathfrak{m}}$ is injective, and so is the map after tensoring with $M_{\mathfrak{m}}$. This is the localization of $N' \otimes_A M \to N \otimes_A M$ at $\mathfrak{m}$. By @prop:lclz-exact-local the map $N' \otimes_A M \to N \otimes_A M$ is injective. So $M$ is flat.

Part 3 is a special case of part 2 of the proposition, so all three parts are equivalent.
:::

::: solution exr:flt-local-faithful
Let $\mathfrak{m}$ and $\mathfrak{n}$ be the maximal ideals of $A$ and $B$.

1. If $\varphi$ is faithfully flat, then $\mathfrak{m}B \neq B$ by @thm:flt-faithful. A proper ideal of the local ring $B$ lies in $\mathfrak{n}$. So $\varphi(\mathfrak{m}) \subseteq \mathfrak{m}B \subseteq \mathfrak{n}$, and $\varphi$ is local. The map $\mathbb{Z}_{(p)} \to \mathbb{Q}$ is a flat map between local rings. It is not local, since $p$ lies in the maximal ideal of $\mathbb{Z}_{(p)}$ and its image is a unit. So it is not faithfully flat.
2. By @cor:flt-local-faithful, $\varphi$ is faithfully flat, so @eq:flt-contract holds. With $I = 0$ it says that $\varphi$ is injective. So $A$ is isomorphic to a subring of $B$, and it is a domain if $B$ is one. Let $B$ be Noetherian and $I_1 \subseteq I_2 \subseteq \cdots$ a chain of ideals of $A$. The chain $I_1B \subseteq I_2B \subseteq \cdots$ becomes constant. Since $I_n = \varphi^{-1}(I_nB)$, the first chain does too.
:::

::: solution exr:flt-not-projective
1. Every $a \in A$ has $a^2 = a$, since this holds in $\mathbb{F}_2$. For $a, b \in A$ put $e = a + b + ab$. Then $ae = a + ab + ab = a$ and $be = b$, so $(a, b) = (e)$. By induction every finitely generated ideal is $J = (e)$ with $e^2 = e$. Then $A = eA \oplus (1 - e)A$, so $J$ is a direct summand of $A$. Hence $J \otimes_A M \to A \otimes_A M$ is injective for every module $M$. By @thm:flt-ideal-criterion every $A$-module is flat.
2. Suppose that $A/I$ is projective. Then $A \to A/I$ splits, and $I$ is a direct summand of $A$. The projection $A \to I$ is onto, so $I$ is generated by the image $e$ of $1$. The sequence $e$ has finitely many ones. Every multiple of $e$ is $0$ wherever $e$ is $0$. So the sequence with a single one, at a place where $e$ is $0$, lies in $I$ and not in $(e)$. This is a contradiction.
:::

::: solution exr:flt-cusp
1. The extension is integral, since $x$ is a root of $T^2 - x^2$, and both rings are domains. By @cor:intx-dimension, $\dim A = \dim k[x] = 1$. Let $\mathfrak{p}_0 \subseteq \mathfrak{p}_1$ be primes of $A$ and $\mathfrak{q}_1$ a prime of $B$ over $\mathfrak{p}_1$. If $\mathfrak{p}_0 = \mathfrak{p}_1$, take $\mathfrak{q}_0 = \mathfrak{q}_1$. If not, then $\mathfrak{p}_0 = (0)$, and $\mathfrak{q}_0 = (0)$ lies over it.
2. $\mathfrak{p}$ consists of the elements of $A$ with constant term $0$, so $\mathfrak{p} = (x^2, x^3)A$ and $\mathfrak{p}B = x^2B$. The fibre ring $k[x]/(x^2)$ has the basis $1, x$. Suppose that $B$ is flat over $A$. Then $B_{\mathfrak{p}}$ is flat over $A_{\mathfrak{p}}$ by @prop:flt-local. It is finitely generated, since $B = A + Ax$. So it is free by @thm:flt-local-free. Its rank is the dimension of $B_{\mathfrak{p}}/\mathfrak{p}B_{\mathfrak{p}} = B/\mathfrak{p}B$, which is $2$. Localize further at $(0)$. The field of fractions of $A$ contains $x = x^3/x^2$, so it is $k(x)$. Then $B$ becomes $k(x)$, of rank $1$. This is a contradiction.
:::

::: solution exr:flt-ideal-criterion
1. For $n = 0$ there is nothing to show. For $n \ge 1$ let $K_1 = K \cap A^{n - 1}$, the elements of $K$ with last coordinate $0$, and let $I$ be the ideal of the last coordinates of $K$. The sequence $0 \to K_1 \to K \to I \to 0$ is exact, so $K_1 \otimes_A M \to K \otimes_A M \to I \otimes_A M \to 0$ is exact. Let $z \in K \otimes_A M$ go to $0$ in $M^n$. Its image in $I \otimes_A M$ goes to $0$ in $M$, the last coordinate. As $\mu_I$ is injective, this image is $0$. So $z$ comes from some $z_1 \in K_1 \otimes_A M$. The image of $z_1$ in $M^{n - 1} \subseteq M^n$ is the image of $z$, which is $0$. By induction $z_1 = 0$, so $z = 0$.
2. Let $K \subseteq L \subseteq A^n$. Then $N' \otimes_A M$ is $L \otimes_A M$ modulo the image of $K \otimes_A M$, and $N \otimes_A M$ is $M^n$ modulo the image of $K \otimes_A M$. Let $z \in N' \otimes_A M$ go to $0$ in $N \otimes_A M$, and lift it to $w \in L \otimes_A M$. The image of $w$ in $M^n$ is the image of some $v \in K \otimes_A M$. Let $v'$ be the image of $v$ in $L \otimes_A M$. Then $w - v'$ goes to $0$ in $M^n$. By part 1 for $L$, $w = v'$. So $z = 0$.
3. Let $N' \subseteq N$ be any modules, and let $z = \sum_i n_i \otimes m_i \in N' \otimes_A M$ go to $0$ in $N \otimes_A M$. The tensor product is a free abelian group on pairs modulo the bilinear relations. So the fact that $\sum_i n_i \otimes m_i = 0$ in $N \otimes_A M$ uses finitely many relations, which contain finitely many elements of $N$. Let $N_0$ be the submodule of $N$ generated by them and the $n_i$, and $N_0' \subseteq N_0$ the submodule generated by the $n_i$. The element $z_0 = \sum_i n_i \otimes m_i$ of $N_0' \otimes_A M$ goes to $0$ in $N_0 \otimes_A M$. By part 2, $z_0 = 0$. The map $N_0' \otimes_A M \to N' \otimes_A M$ sends $z_0$ to $z$, so $z = 0$.
:::

::: solution exr:flt-equational
1. For $m = 1$ part 3 is part 2. Let $m \geq 2$ and $Px = 0$. Let $p$ be the first row of $P$ and $P'$ the matrix of the other rows. The relation $px = 0$ is trivial, so $x = B_1 y_1$ with $pB_1 = 0$. Then $(P'B_1)y_1 = P'x = 0$, and $P'B_1$ has $m - 1$ rows. By induction $y_1 = B_2 y$ with $P'B_1B_2 = 0$. Put $B = B_1B_2$. Then $x = By$, $pB = (pB_1)B_2 = 0$ and $P'B = 0$, so $PB = 0$.
2. Let $N$ have the generators $e_1, \dots, e_n$, and let the rows of the matrix $P$ generate the relations among them. Let $f : N \to M$ be linear and $x$ the column of the $f(e_i)$. Then $Px = 0$, so $x = By$ with $PB = 0$ and $y \in M^q$. The rows of $B$ satisfy the relations of $N$, so $e_i \mapsto (b_{i1}, \dots, b_{iq})$ defines a linear map $g : N \to A^q$. Let $h : A^q \to M$ send the $j$-th basis vector to $y_j$. Then $hg(e_i) = \sum_j b_{ij}y_j = x_i = f(e_i)$, so $f = hg$.
3. Let $\sum_i a_i x_i = 0$ in $M$, and let $N$ be $A^n$ modulo the submodule generated by $(a_1, \dots, a_n)$. It is finitely presented, and $e_i \mapsto x_i$ defines a linear map $N \to M$. Write it as $N \xrightarrow{g} A^q \xrightarrow{h} M$. Let $g(e_i) = (b_{i1}, \dots, b_{iq})$, and let $y_j$ be the image of the $j$-th basis vector under $h$. Then $x_i = \sum_j b_{ij}y_j$. Applying $g$ to $\sum_i a_i e_i = 0$ gives $\sum_i a_ib_{ij} = 0$ for all $j$. So the relation is trivial, and $M$ is flat by @thm:flt-equational.
:::

::: solution exr:flt-going-down
1. The ring $D = A_{\mathfrak{p}}/\mathfrak{p}'A_{\mathfrak{p}}$ is a localization of the domain $A/\mathfrak{p}'$. So it is a domain with the field of fractions $k(\mathfrak{p}')$, and $D \to k(\mathfrak{p}')$ is injective. By part 3 of @prop:flt-base-change, $B_{\mathfrak{q}}$ is flat over $A_{\mathfrak{p}}$. So $B_{\mathfrak{q}}/\mathfrak{p}'B_{\mathfrak{q}} \to B_{\mathfrak{q}} \otimes_A k(\mathfrak{p}')$ is injective. The left side is not $0$, because $\mathfrak{p}'B_{\mathfrak{q}} \subseteq \mathfrak{q}B_{\mathfrak{q}} \neq B_{\mathfrak{q}}$. So the right side, the fibre ring of $A \to B_{\mathfrak{q}}$ over $\mathfrak{p}'$, is not $0$. It has a prime ideal, which gives a prime of $B_{\mathfrak{q}}$ over $\mathfrak{p}'$ by @thm:lclz-fibre. By @thm:lclz-prime-correspondence this prime is $\mathfrak{q}'B_{\mathfrak{q}}$ with a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ of $B$, and $\mathfrak{q}'$ lies over $\mathfrak{p}'$.
2. Let $\mathfrak{p}_1$ be the prime of $A$ under $\mathfrak{q}$. Then $\mathfrak{p} \subseteq \mathfrak{p}_1$, since $\mathfrak{p}B \subseteq \mathfrak{q}$. By going down there is a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ over $\mathfrak{p}$. It contains $\mathfrak{p}B$, and $\mathfrak{q}$ is minimal with this property, so $\mathfrak{q}' = \mathfrak{q}$. Hence $\mathfrak{q}$ lies over $\mathfrak{p}$.

   For $k[x, y] \to k[x, u]$ with $y \mapsto xu$ and $\mathfrak{p} = (y)$ the extended ideal is $(xu)$. Its minimal primes are $(x)$ and $(u)$. The prime $(x)$ contains $x$ and $xu$, so it lies over $(x, y)$ and not over $(y)$.
:::

::: solution exr:flt-blow-up
1. Let $\mathfrak{q} = (x, u)$, which lies over $\mathfrak{p} = (x, y)$. If $\varphi$ were flat, then $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ would be a flat local homomorphism of Noetherian local rings. Both rings have dimension $2$. The fibre ring $B_{\mathfrak{q}}/\mathfrak{p}B_{\mathfrak{q}} = B_{\mathfrak{q}}/xB_{\mathfrak{q}} \cong k[u]_{(u)}$ has dimension $1$. But $2 \ne 2 + 1$, against @prop:flt-dimension-formula.
2. Let $x \notin \mathfrak{q}$. Then $x \notin \mathfrak{p}$. After inverting $x$ the map $k[x, y]_x \to k[x, u]_x$ is an isomorphism, with inverse $u \mapsto y/x$. So $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ is an isomorphism, and it is flat.

   Let $x \in \mathfrak{q}$. Then $\mathfrak{q}$ contains $xu$ too, so $\mathfrak{p} \supseteq (x, y)$. This ideal is maximal, so $\mathfrak{p} = (x, y)$ and $\dim A_{\mathfrak{p}} = 2$. The fibre ring is $B_{\mathfrak{q}}/xB_{\mathfrak{q}}$, and $x$ is not a zero divisor of the domain $B_{\mathfrak{q}}$. By @prop:hsam-hypersurface its dimension is $\dim B_{\mathfrak{q}} - 1$. If the map were flat, @eq:flt-dimension would give $\dim B_{\mathfrak{q}} = 2 + \dim B_{\mathfrak{q}} - 1$, which is false.
:::

::: solution exr:flt-serre
1. Let $s \ge 1$. A polynomial with nonzero constant term is a unit modulo the $s$-th power of the ideal $(x_1, \dots, x_n)$ of $\mathbb{C}[x_1, \dots, x_n]$. So $A/\mathfrak{m}^s$ is the ring of polynomials modulo the terms of degree at least $s$, with the monomials of degree less than $s$ as a basis.

   Let $h \in H$. Then $h = g + r$ with a polynomial $g$ of degree less than $s$ and a series $r$ whose terms have degree at least $s$. Give each term of $r$ to one monomial of degree $s$ that divides it. Then $r = \sum_{\alpha} x^\alpha r_\alpha$ over the monomials $x^\alpha$ of degree $s$. Each $x^\alpha r_\alpha$ is a part of an absolutely convergent series, so $r_\alpha$ converges near $0$. So $r \in \mathfrak{n}^s$. Conversely every element of $\mathfrak{n}^s$ has only terms of degree at least $s$. So $H/\mathfrak{n}^s$ has the same basis, and $A/\mathfrak{m}^s \to H/\mathfrak{n}^s$ is an isomorphism. The inverse limits over $s$ agree. They are the completion of the polynomial ring at the ideal of the variables, which is $C$ by @prop:acmp-power-series.
2. Let $N' \to N$ be an injective map of $A$-modules, and let $K$ be the kernel of $H \otimes_A N' \to H \otimes_A N$. Since $C$ is flat over $H$, the module $C \otimes_H K$ is the kernel of $C \otimes_H (H \otimes_A N') \to C \otimes_H (H \otimes_A N)$. By @eq:flt-cancel this is the map $C \otimes_A N' \to C \otimes_A N$, which is injective because $C$ is flat over $A$. So $C \otimes_H K = 0$. Since $C$ is faithfully flat over $H$, $K = 0$. So $H$ is flat over $A$.
3. $A$ and $H$ are Noetherian local rings with the completion $C$. By @prop:flt-completion, $C$ is flat over $A$ and faithfully flat over $H$. By part 2, $H$ is flat over $A$. The homomorphism $A \to H$ is local, since $\mathfrak{m}H = \mathfrak{n}$. By @cor:flt-local-faithful it is faithfully flat.

   Let $I$ be the ideal of $A$ generated by $f_1, \dots, f_m$. Then $f \in IH \cap A = I$ by @eq:flt-contract. So $f = \sum_i (g_i/g)f_i$ with polynomials $g_i$ and a common denominator $g$ with $g(0) \neq 0$. Hence $gf = \sum_i g_if_i$ in the polynomial ring.
:::

::: solution exr:flt-local-criterion
All tensor products are over $A$.

1. Let $0 \to X' \to Y' \to N \to 0$ be exact, and let $P \subseteq Y' \times F$ be the module of the pairs with the same image in $N$. The projection $P \to F$ is onto with kernel $X'$, and $P \to Y'$ is onto with kernel $X$. Since $F$ is free, the first projection splits, so $P \cong X' \oplus F$, and $X' \otimes M \to P \otimes M$ is injective.

   Let $z \in X' \otimes M$ go to $0$ in $Y' \otimes M$, and let $z_P$ be its image in $P \otimes M$. The sequence $X \otimes M \to P \otimes M \to Y' \otimes M$ is exact, so $z_P$ is the image of some $w \in X \otimes M$. The composition $X' \to P \to F$ is $0$, so $z_P$ goes to $0$ in $F \otimes M$. The composition $X \to P \to F$ is the inclusion, so $w$ goes to $0$ in $F \otimes M$. By assumption $w = 0$. So $z_P = 0$ and $z = 0$. Hence $N$ is good.

   For $N = A/\mathfrak{m}$ use $0 \to \mathfrak{m} \to A \to A/\mathfrak{m} \to 0$. The assumption is that $\mu_{\mathfrak{m}}$ is injective.
2. Choose a free module $F$ with a surjective map $F \to N$ and kernel $X$. Let $X_1$ be the inverse image of $N_1$ in $F$. Then $X \subseteq X_1 \subseteq F$ with $X_1/X \cong N_1$ and $F/X_1 \cong N/N_1$. Since these are good, $X \otimes M \to X_1 \otimes M$ and $X_1 \otimes M \to F \otimes M$ are injective. So the composition is injective, and $N$ is good by part 1. The zero module is good. A module of finite length has a composition series with factors $A/\mathfrak{m}$, so it is good by induction on the length.
3. Let $n \ge 1$ and $I_n = I \cap \mathfrak{m}^n$. The map $I/I_n \to A/\mathfrak{m}^n$ is injective, and its cokernel $A/(I + \mathfrak{m}^n)$ has finite length. By part 2, $(I/I_n) \otimes M \to (A/\mathfrak{m}^n) \otimes M = M/\mathfrak{m}^nM$ is injective. The image of $z$ in $(I/I_n) \otimes M$ goes to the class of $\mu_I(z) = 0$. So it is $0$, and $z$ lies in the image of $I_n \otimes M$ in $I \otimes M$, by right exactness.

   By @thm:acmp-artin-rees there is a $c$ with $I_n = \mathfrak{m}^{n - c}I_c \subseteq \mathfrak{m}^{n - c}I$ for all $n \ge c$. So $z \in \mathfrak{m}^{n - c}(I \otimes M) \subseteq \mathfrak{n}^{n - c}(I \otimes M)$ for all $n \geq c$. Here $B$ acts on $I \otimes M$ through $M$. The $B$-module $I \otimes M$ is finitely generated, by the products of generators of $I$ and of $M$. By @thm:acmp-krull-intersection the intersection of the $\mathfrak{n}^j(I \otimes M)$ is $0$. So $z = 0$, and $\mu_I$ is injective for every ideal $I$. By @thm:flt-ideal-criterion, $M$ is flat over $A$.
:::

::: solution exr:flt-compute
Over $(0, 0)$ the equations are $x = 0$ and $xu = 0$, and the fibre is the line $x = 0$, of dimension $1$. Over $(1, 0)$ they are $x = 1$, $xu = 0$, with the single point $(1, 0)$. Over $(1, 2)$ they are $x = 1$, $xu = 2$, with the single point $(1, 2)$. Both have dimension $0$.

For $(x, u) \mapsto (x^2, u^2)$ the equations over $(a, b)$ are $x^2 = a$ and $u^2 = b$. So all three fibres are finite and nonempty, of dimension $0$. The ring $k[x, u]$ is free over $k[x^2, u^2]$ with the basis $1, x, u, xu$, so this map is flat. By @eq:flt-height all its fibres at closed points have dimension $2 - 2 = 0$. The first map is not flat, and its fibre dimension jumps.
:::

::: solution exr:flt-lean
The lemma `Module.free_of_flat_of_isLocalRing` asks only for a finitely generated module. Lean finds that a finitely presented module is finitely generated.

```lean
import Mathlib

example (A M : Type*) [CommRing A] [IsLocalRing A] [AddCommGroup M] [Module A M]
    [Module.FinitePresentation A M] [Module.Flat A M] : Module.Free A M := by
  exact Module.free_of_flat_of_isLocalRing
```
:::
