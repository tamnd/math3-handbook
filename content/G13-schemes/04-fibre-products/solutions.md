---
title: Solutions
---

## Check yourself

::: answer chk:fpr-opening
1. Modulo $5$ the squares are $0, 1, 4$, and the solutions are $(\pm 1, 0)$ and $(0, \pm 1)$. The same four pairs are the solutions modulo $3$. By the Chinese remainder theorem (@thm:rcrt-crt) a solution modulo $15$ is a pair of a solution modulo $3$ and a solution modulo $5$. So there are $4 \cdot 4 = 16$.
2. Here $x$ is odd and $y$ is even. Then $x^2 = 1$ modulo $8$, so $y^2 = 0$ and $y \in \{0, 4\}$. These are $4 \cdot 2 = 8$ solutions.
3. We have $17 \equiv 1$ and $19 \equiv 3$ modulo $4$. So there are $16$ and $20$ solutions.
4. A morphism $\operatorname{Spec}\mathbb{Z} \to C$ is a pair of integers with $x^2 + y^2 = 1$. There are four: $(\pm 1, 0)$ and $(0, \pm 1)$. Over $\mathbb{Q}$ there are infinitely many, since @eq:fpr-circle-lines gives a different solution for each $t \in \mathbb{Q}$.
:::

::: answer chk:fpr-base
1. They are the $A$-algebra homomorphisms $A[t] \to A[t]$, and each is given by the image $F \in A[t]$ of $t$. So there is one for each polynomial $F$.
2. There is one for each $c \in \mathbb{C}$, by $t \mapsto c$. The image is the kernel of $\mathbb{R}[t] \to \mathbb{C}$. For a real $c$ it is $(t - c)$. For $c$ not real it is the ideal of the polynomial $(t - c)(t - \bar c)$, so $c$ and $\bar c$ give the same point.
3. A morphism $T \to X \times_X Y$ is a pair $(a, b)$ with $a : T \to X$, $b : T \to Y$ and $a = g \circ b$. So $b$ is any morphism, and it determines $a$. Hence $Y$ has the universal property.
4. Yes. The composite of the graph with the second projection $q$ is $u$.
:::

::: answer chk:fpr-existence
1. In the affine case @thm:aff-adjunction is used for a scheme $T$ that need not be affine. In Step 1 the open subschemes $T_i$ of $T$ need not be affine, even if $T$ is. So the universal property of $P_i$ is needed for all schemes.
2. It is empty. A point $z$ of the product would have an image in $S_1 \cap S_2 = \varnothing$.
3. It uses $mn$ affine open sets.
4. The product is covered by $\operatorname{Spec} k[x, t]$ and $\operatorname{Spec} k[x, t^{-1}]$, which meet in $\operatorname{Spec} k[x, t, t^{-1}]$. A global function is an element of $k[x, t] \cap k[x, t^{-1}] = k[x]$.
:::

::: answer chk:fpr-points
1. Let $\alpha = \sqrt[3]{2}$ and $K = \mathbb{Q}(\alpha)$. The ring is $K[x]/(x^3 - 2)$, and $x^3 - 2 = (x - \alpha)(x^2 + \alpha x + \alpha^2)$. The second factor has no root in $K \subseteq \mathbb{R}$, since its roots are not real. So there are two points. Their residue fields have the degrees $3$ and $6$ over $\mathbb{Q}$.
2. The generic point of $xy = 1$ lies over $(\eta, \eta)$. So the points are the generic point of the plane and the generic points of all irreducible curves that are not vertical or horizontal lines.
3. The ring is $k[x]/(x^2(x - 1)) = k[x]/(x^2) \times k$. There is a double point $x = 0$ and a simple point $x = 1$, for each field $k$.
4. Both residue fields are $\mathbb{C}$, and $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} = \mathbb{C} \times \mathbb{C}$. So there are two points, $(x^2 + 1, y - x)$ and $(x^2 + 1, y + x)$.
:::

::: answer chk:fpr-base-change
1. The rings are $\mathbb{F}_5[x]/(x^2)$, $(\mathbb{Z}/25)[x]/(x^2 - 5)$ and $\mathbb{Q}(\sqrt{5})$. Only the third is reduced. In the second ring $x^4 = 25 = 0$ and $x \ne 0$.
2. They are equal. Both represent the morphisms $T \to X$ over $S$ for an $S'$-scheme $T$, and each such morphism has its image in $X_U$.
3. One example is the scheme $x^2 - 5xy = 25$ in $\mathbb{A}^2$ over $\mathbb{Z}_{(5)}$. Over $\mathbb{Q}$ put $u = x$ and $v = x - 5y$. Then the equation is $uv = 25$, and the generic fibre is $\operatorname{Spec}\mathbb{Q}[u, u^{-1}]$. Modulo $5$ the equation is $x^2 = 0$, so the special fibre is not reduced.
:::

::: answer chk:fpr-immersions
1. They are $\operatorname{Spec}\mathbb{Z}/2^a3^b$ with $a, b \ge 1$.
2. It is the open immersion of $D(x)$. It is not a closed immersion, because its image is not closed. The homomorphism $k[x] \to k[x, x^{-1}]$ is not surjective either.
3. The image is open and closed in $X$. Conversely, each open and closed subset gives such an $i$. For $X = \operatorname{Spec} A$ they belong to the idempotents of $A$.
4. The ring is $k[x, y]/(y - x^3, y) = k[x]/(x^3)$. It is one point, and the ring has the dimension $3$ over $k$. The line $y = 0$ is a tangent at a point of inflection.
:::

::: answer chk:fpr-reduced
1. We have $72 = 2^3 \cdot 3^2$. The nilradical of $\mathbb{Z}/72$ is $(6)$, so $X_{\mathrm{red}} = \operatorname{Spec}\mathbb{Z}/6$. The closed subschemes are $\operatorname{Spec}\mathbb{Z}/d$ for the $12$ divisors $d$ of $72$. For $d = 1$ this is the empty scheme.
2. It is $\operatorname{Spec}$ of the image of $A \to A_f$. If $A$ is a domain and $f \ne 0$, this map is injective, and the image is $\operatorname{Spec} A$. If $f$ is nilpotent, then $A_f = 0$ and the image is empty.
3. Not always. $(X_{\mathrm{red}})_K$ is a closed subscheme of $X_K$ with all points, so it contains $(X_K)_{\mathrm{red}}$. They are equal exactly when $(X_{\mathrm{red}})_K$ is reduced. For $k = \mathbb{F}_p(t)$ and $X = \operatorname{Spec} K$ with $K = k(t^{1/p})$ this is false.
:::

::: answer chk:fpr-geometric
1. For $c \ne 0$ the polynomial is $(x - \sqrt{c}\,y)(x + \sqrt{c}\,y)$ over $\overline{\mathbb{Q}}$, with two different factors. So $X_{\overline{\mathbb{Q}}}$ is reduced, and it is the union of two different lines. For $c = 0$ it is $x^2 = 0$, irreducible and not reduced. So it is geometrically irreducible only for $c = 0$, and geometrically reduced exactly for $c \ne 0$.
2. There are three, one for each complex root of $x^3 - 2$. The scheme has one point.
3. Yes. An extension field $L$ of $K$ is an extension field of $k$, and $(X_K)_L = X_L$.
4. It is used in @lem:vdim-separating, to find $t_1, \dots, t_r$ such that $F$ is separable over $k(t_1, \dots, t_r)$. For $F = \mathbb{F}_p(t^{1/p})$ over $k = \mathbb{F}_p(t)$ we have $r = 0$, and $F$ is not separable over $k$.
:::

::: answer chk:fpr-computing
1. Modulo $3$ we have $g = (x^2 + 1)^2$. For $d = 1$ we get $\gcd(g, x^3 - x) = 1$. For $d = 2$ the polynomial $x^2 + 1$ divides $x^9 - x$, so $h = x^2 + 1$. For $e = 1$: $g = x^2 + 1$ and $h' = x^2 + 1$, so $n_{2, 1} = 0$. For $e = 2$: $g = 1$ and $h' = 1$, so $n_{2, 2} = 1$. The fibre is one point with the residue field $\mathbb{F}_9$ and multiplicity $2$.
2. Modulo $2$ the polynomial is $-1$, and the fibre is empty. Modulo $3$ it is $2x - 1 = 2(x - 2)$, and the fibre is one point with the residue field $\mathbb{F}_3$. The ring is $\mathbb{Z}[1/2]$.
3. The points have the residue fields $\mathbb{F}_5$ and $\mathbb{F}_{25}$. The field $\mathbb{F}_{125}$ does not contain $\mathbb{F}_{25}$. So there is one point with values in $\mathbb{F}_{125}$. With values in $\mathbb{F}_{25}$ there are $1 + 2 = 3$, since $\mathbb{F}_{25}$ has two automorphisms.
4. $N(1000) = N(8)N(125) = 16 \cdot 25 \cdot 4 = 1600$.
:::

## Exercises

::: solution exr:fpr-quadratic-fibres
Over $2$ the polynomial is $x^2 + 1 = (x + 1)^2$, and over $3$ it is $x^2$. Both fibres are one point with multiplicity $2$ and the residue field $\mathbb{F}_p$. Over $5$ the element $3$ is not a square, so the fibre is one point with the residue field $\mathbb{F}_{25}$. Over $11$ we have $5^2 = 25 = 3$, and the fibre is the two points $x = \pm 5$. Over $13$ we have $4^2 = 16 = 3$, and the fibre is the two points $x = \pm 4$. The points over $5$, $11$ and $13$ are simple, and those over $11$ and $13$ have the residue field $\mathbb{F}_p$.
:::

::: solution exr:fpr-characteristics
The image of $\operatorname{Spec}\mathbb{Q}$ in $\operatorname{Spec}\mathbb{Z}$ is the generic point, and the image of $\operatorname{Spec}\mathbb{F}_p$ is $(p)$. A point of the product would have both as its image. In $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{F}_p$ we have $a \otimes b = (a/p) \otimes pb = 0$. So the ring is $0$, and its spectrum is empty.
:::

::: solution exr:fpr-basic-intersection
The product is the spectrum of $A_f \otimes_A A_g$. By the universal properties a homomorphism from this ring to $B$ is a homomorphism $A \to B$ that sends $f$ and $g$ to units. This is the same as to send $fg$ to a unit. So $A_f \otimes_A A_g = A_{fg}$, and the product is $D(fg) = D(f) \cap D(g)$, as in @ex:fpr-open-intersection.
:::

::: solution exr:fpr-gaussian-field
We have $\mathbb{C} \otimes_{\mathbb{Q}} \mathbb{Q}[x]/(x^2 + 1) = \mathbb{C}[x]/((x - i)(x + i)) = \mathbb{C} \times \mathbb{C}$. There are two points, and both have the residue field $\mathbb{C}$.
:::

::: solution exr:fpr-sum-ideals
1. By @lem:fpr-affine the product is the spectrum of $A/I \otimes_A A/J$. A homomorphism from this ring to $B$ is a homomorphism $A \to B$ that is $0$ on $I$ and on $J$, that is, on $I + J$. So the ring is $A/(I + J)$.
2. The scheme $Z \sqcup Z'$ is the spectrum of $A/I \times A/J$, and the kernel of $A \to A/I \times A/J$ is $I \cap J$. By @prop:fpr-image the image is $\operatorname{Spec} A/(I \cap J)$.
3. The union of $L_1$ and $L_2$ has the ideal $(x) \cap (y) = (xy)$. Its intersection with $D$ has the ring $k[x, y]/(xy, x - y) = k[x]/(x^2)$. The intersections $D \cap L_1$ and $D \cap L_2$ both have the ideal $(x, y)$. So their union is the origin with the ring $k$. The two subschemes have the same point and are different: $(I_1 \cap I_2) + J$ is smaller than $(I_1 + J) \cap (I_2 + J)$.
:::

::: solution exr:fpr-graph
We use points with values in a scheme $T$, and @eq:fpr-functor.

1. A $T$-valued point of the base change is a pair of $(x, y) \in (X \times_S Y)(T)$ and $y' \in Y(T)$ with $(u \circ x, y) = (y', y')$. So $y = y' = u \circ x$, and the point is determined by $x \in X(T)$, which is arbitrary. So $X$ is the base change. Its projection to $X \times_S Y$ is $x \mapsto (x, u \circ x)$, the graph.
2. A $T$-valued point of $E$ is a pair of $h \in X(T)$ and $y \in Y(T)$ with $(u \circ h, v \circ h) = (y, y)$. So the morphisms $T \to E$ are the $h$ with $u \circ h = v \circ h$.
3. Let $S = \operatorname{Spec} R$ and $Y = \operatorname{Spec} B$. The diagonal belongs to $B \otimes_R B \to B$, $b \otimes b' \mapsto bb'$, which is surjective. So $\Delta_Y$ is a closed immersion, and so is its base change $E \to X$ (@prop:fpr-immersions). For the line $Y$ with two origins over $k$ take $X = \mathbb{A}^1_k$ and let $u$ and $v$ be the two inclusions. A point $x \ne 0$ has the open neighbourhood $D(t)$, on which $u = v$. At $x = 0$ the images are different. So $E$ is the open subscheme $\mathbb{A}^1_k \setminus \{0\}$, which is not closed.
:::

::: solution exr:fpr-pasting
1. The composite $\operatorname{Spec}\kappa(s') \to S' \to S$ is equal to $\operatorname{Spec}\kappa(s') \to \operatorname{Spec}\kappa(s) \to S$ (@prop:schm-points). By pasting, the base change of $X$ along the first path is $(X_{S'})_{s'}$, and along the second path it is $X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(s')$.
2. Apply part 1 to $S' = Y$. With $s$ the image of $y$, the fibre is $X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(y)$.
3. The morphism $u \times \mathrm{id}_Y : X \times_S Y \to X' \times_S Y$ is the base change of $u$ along the projection $X' \times_S Y \to X'$, by pasting. In the same way $\mathrm{id}_{X'} \times v$ is a base change of $v$. Now $u \times v = (\mathrm{id}_{X'} \times v) \circ (u \times \mathrm{id}_Y)$.
:::

::: solution exr:fpr-chart-of-blowup
Let $\kappa = \kappa(P)$. The fibre is the spectrum of $\kappa[x, y]/(x - a, xy - b) = \kappa[y]/(ay - b)$.

If $a \ne 0$, it is one point with the residue field $\kappa$, with $y = b/a$. If $a = 0$ and $b \ne 0$, the ring is $0$ and the fibre is empty. If $a = b = 0$, then $P$ is the origin, and the fibre is the line $\mathbb{A}^1_k$.

So the image is $D(x) \cup \{o\}$ with the origin $o$. It is not closed, since it contains the generic point of the plane and is not the whole plane. It is not open: its complement is the line $x = 0$ without the origin. The closure of the generic point of this line contains $o$, so the complement is not closed.
:::

::: solution exr:fpr-surjective
1. Let $X \to S$ be surjective, and let $s' \in S'$ have the image $s$. There is $x \in X$ over $s$. By @prop:fpr-points there is a point of $X \times_S S'$ over the pair $(x, s')$.
2. Let $s \in S$. Take $s' \in S'$ over $s$ and a point $z$ of $X_{S'}$ over $s'$. The image of $z$ in $X$ lies over $s$.
3. Take $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$, a map between one-point spaces. Its base change to $\operatorname{Spec}\mathbb{C}$ is $\operatorname{Spec}(\mathbb{C} \times \mathbb{C}) \to \operatorname{Spec}\mathbb{C}$. The only fibre has two points.
:::

::: solution exr:fpr-universally-injective
1. This is part 3 of @exr:fpr-surjective.
2. *From (a) to (b).* Let $\alpha, \beta : \operatorname{Spec} K \to X$ have the same composite with $f$. They give two sections of $X_K = X \times_S \operatorname{Spec} K \to \operatorname{Spec} K$. The morphism is injective, so both sections have the same image $z$, and $\kappa(z)$ is a field with $K \to \kappa(z) \to K$ the identity. So $\kappa(z) = K$, and each section is the canonical morphism $\operatorname{Spec}\kappa(z) \to X_K$. Hence $\alpha = \beta$.

   *From (b) to (c).* Let $f(x) = f(x') = s$. Let $K$ be a residue field of $\kappa(x) \otimes_{\kappa(s)} \kappa(x')$, which is not $0$. We get two points of $X(K)$ with the images $x$ and $x'$ and the same image in $S(K)$. So $x = x'$, and $f$ is injective.

   Let $k = \kappa(s)$, and suppose that $a \in \kappa(x)$ has no power $a^{q^n}$ in $k$. We claim that $k(a)$ has two $k$-homomorphisms to one field that differ at $a$. If $a$ is transcendental over $k$, take $a \mapsto T$ and $a \mapsto T + 1$ to $k(T)$. Let $a$ be algebraic with the minimal polynomial $m(T) = m_1(T^{q^n})$, where $n$ is as large as possible if $q > 1$, and $m_1 = m$ if $q = 1$. Then $m_1$ is irreducible with $m_1' \ne 0$, so it is separable. Its degree is not $1$, because $a^{q^n} \notin k$. So $m_1$ has two different roots in $\overline{k}$, and $m$ has two different roots too. This proves the claim. So $w = a \otimes 1 - 1 \otimes a$ has a nonzero image under a homomorphism from $k(a) \otimes_k k(a)$ to a field, and $w$ is not nilpotent. The ring $k(a) \otimes_k k(a)$ is a subring of $\kappa(x) \otimes_k \kappa(x)$. So $w$ is not nilpotent there, and some prime of $\kappa(x) \otimes_k \kappa(x)$ does not contain $w$. Its residue field $K$ gives two different elements of $X(K)$ with the same image in $S(K)$.

   *From (c) to (a).* Let $S' \to S$ be a morphism, and let $s' \in S'$ have the image $s$. If there is no point of $X$ over $s$, then the fibre over $s'$ is empty. Otherwise there is exactly one such point $x$. By @prop:fpr-points the points over $s'$ are the primes of $B = \kappa(x) \otimes_{\kappa(s)} \kappa(s')$. Let $u = \sum_i a_i \otimes b_i \in B$. If $q > 1$, then for large $n$ we have $u^{q^n} = \sum_i a_i^{q^n} \otimes b_i^{q^n} \in \kappa(s')$. If $q = 1$, then $\kappa(x) = \kappa(s)$ and $B = \kappa(s')$. So each element of $B$ is a unit or nilpotent, and $B$ has exactly one prime.
:::

::: solution exr:fpr-dvr-ideal
1. The open sets of $X$ are $\varnothing$, $\{\eta\}$ and $X$. An open cover of $X$ contains $X$ itself, and an open cover of $\{\eta\}$ contains $\{\eta\}$. So each presheaf with the value $0$ on $\varnothing$ is a sheaf. The restriction $\mathcal{I}(X) = 0 \to K$ is the restriction of $\mathcal{O}_X$, and $\mathcal{I}(U)$ is an ideal of $\mathcal{O}_X(U)$ for each $U$.
2. The stalk at $x$ is the value on $X$, the smallest neighbourhood of $x$. So $(\mathcal{O}_X/\mathcal{I})_x = R/0 = R$ and $(\mathcal{O}_X/\mathcal{I})_\eta = K/K = 0$. Hence $Z = \{x\}$, and the restriction of the sheaf is the ring $R$ on one point. If this were a scheme, it would be affine, because an affine neighbourhood of $x$ is all of $Z$. So it would be $\operatorname{Spec} R$. But $\operatorname{Spec} R$ has two points.
3. By @thm:fpr-closed-affine $Z = \operatorname{Spec} R/I$ for an ideal $I$. The kernel has the sections $I$ on $X$ and $I_K = I \cdot K$ on $\{\eta\}$. So it is one of the sheaves with $\mathcal{I}(X) = I$ and $\mathcal{I}(\{\eta\}) = I \cdot K$. For $I = 0$ this is the zero sheaf. For $I = (\pi^n)$, $n \ge 0$, the value on $\{\eta\}$ is $K$.
:::

::: solution exr:fpr-separable
*Separable gives reduced.* By @thm:sepn-primitive-element $K = k[x]/(f)$ with a separable irreducible $f$. So $K \otimes_k \overline{k} = \overline{k}[x]/(f)$, and $f$ is a product of different linear factors. By @thm:tnsm-fields the ring is $\overline{k}^{[K : k]}$.

*Reduced gives separable.* Let $a \in K$ have a minimal polynomial $f$ that is not separable. Then $f$ has a multiple root $\alpha \in \overline{k}$, so $\overline{k}[x]/(f)$ has the nonzero nilpotent element $f/(x - \alpha)$. This ring is $k(a) \otimes_k \overline{k}$. It is a subring of $K \otimes_k \overline{k}$, because $\overline{k}$ is flat over $k$. So $K \otimes_k \overline{k}$ is not reduced.

*The points.* The ring $B = K \otimes_k \overline{k}$ has finite dimension over $\overline{k}$. So each prime is maximal, and its residue field is a finite extension of $\overline{k}$, hence $\overline{k}$. The primes correspond to the $\overline{k}$-homomorphisms $B \to \overline{k}$, by the kernel. These are the $k$-homomorphisms $K \to \overline{k}$. Their number is $[K : k]_s$ by @def:sepn-separable-degree.

*The example.* With $u = t^{1/p} \in \overline{k}$ the ring is $\overline{k}[x]/(x^p - t) = \overline{k}[x]/((x - u)^p)$. It has one point, of multiplicity $p$.
:::

::: solution exr:fpr-rational-connected
*Step 1. The projection is open.* Let $K$ be an extension field of $k$. The question is local on $X$, so let $X = \operatorname{Spec} A$. We show that the image of $D(u)$ is open for each $u \in A \otimes_k K$. The element $u$ lies in $A \otimes_k K_0$ for a finitely generated extension field $K_0$ of $k$. The set $D(u)$ in $X_K$ is the preimage of $D(u)$ in $X_{K_0}$, and $X_K \to X_{K_0}$ is surjective by @prop:fpr-points. So both have the same image in $X$, and we can assume $K = K_0$. Then $K$ is finite over some $E = k(t_1, \dots, t_r)$, and $X_K \to X$ is the composite $X_K \to X_E \to X$. It is enough that both maps are open.

*The field $E$.* Let $u \in A \otimes_k E$. After multiplication by a unit from $k[t_1, \dots, t_r]$ we have $u \in A[t_1, \dots, t_r]$. The points of $D(u)$ over $\mathfrak{p} \in X$ are the primes of $\kappa(\mathfrak{p}) \otimes_k E$ that do not contain the image $\bar u$ of $u$. This ring is a domain, a ring of fractions of $\kappa(\mathfrak{p})[t_1, \dots, t_r]$. So there is such a prime exactly when $\bar u \ne 0$, that is, when a coefficient of $u$ is not in $\mathfrak{p}$. So the image of $D(u)$ is the union of the sets $D(c)$ for the coefficients $c$ of $u$.

*The finite extension.* Let $B = A \otimes_k E$ and $u \in B \otimes_E K$. This ring is a free $B$-module of rank $n = [K : E]$. Let $T^n + c_1T^{n - 1} + \dots + c_n$, with $c_i \in B$, be the characteristic polynomial of the multiplication by $u$. Let $\mathfrak{q}$ be a prime of $B$. Then $D(u)$ has no point over $\mathfrak{q}$ exactly when the image $\bar u$ in $\kappa(\mathfrak{q}) \otimes_E K$ is nilpotent. This holds exactly when all $c_i$ are $0$ in $\kappa(\mathfrak{q})$. In one direction the characteristic polynomial of a nilpotent matrix over a field is $T^n$. In the other direction use the theorem of Cayley and Hamilton. So the image of $D(u)$ is $\bigcup_i D(c_i)$.

*Step 2. For an algebraic $K$ the projection is closed.* Again let $X = \operatorname{Spec} A$. The ring $A \otimes_k K$ is integral over $A$, since it is generated by the elements $1 \otimes b$, $b \in K$. For an ideal $J$ of it with the preimage $I$ in $A$, the ring $(A \otimes_k K)/J$ is integral over $A/I$. By @thm:intx-lying-over the image of $V(J)$ is $V(I)$.

*Step 3. The scheme $X_{\overline{k}}$ is connected.* It is nonempty. Let $X_{\overline{k}} = U \cup V$ with disjoint nonempty open sets. Both are closed too. So their images in $X$ are open, closed and nonempty. Since $X$ is connected, both images are $X$. So $U$ and $V$ both have a point over $x_0$. But by @prop:fpr-points the points over $x_0$ are those of $\operatorname{Spec}(k \otimes_k \overline{k})$, only one point. This is a contradiction.

*Step 4. All other fields.* Let $K$ be an extension field of $k$. As in the proof of @prop:fpr-geometric-test there is a field $L$ that contains $\overline{k}$ and $K$, and $X_L \to X_K$ is surjective. The image of a connected space is connected. So it is enough that $X_L = (X_{\overline{k}})_L$ is connected. Let $Y = X_{\overline{k}}$, and let $Y_L = U \cup V$ with disjoint open sets. The points of $Y_L$ over $y \in Y$ are those of $\operatorname{Spec}(\kappa(y) \otimes_{\overline{k}} L)$. By @lem:fpr-domain this ring is a domain, so the set of these points is irreducible. Hence it lies in $U$ or in $V$. So the images of $U$ and $V$ in $Y$ are disjoint. They are open by Step 1, which holds over each field, and they cover $Y$. Since $Y$ is connected, one of the images is empty. So $U$ or $V$ is empty. This step did not use $x_0$. It shows that a scheme $X$ with a connected $X_{\overline{k}}$ is geometrically connected.
:::

::: solution exr:fpr-circle-line
1. Let $\mathbb{P}^1_{\mathbb{Q}}$ have the pieces $\operatorname{Spec}\mathbb{Q}[t]$ and $\operatorname{Spec}\mathbb{Q}[w]$ with $w = t^{-1}$. The point $P = (t^2 + 1)$ of the first piece has the residue field $\mathbb{Q}(i)$. In the second piece it is $(w^2 + 1)$. So it is a closed point of $\mathbb{P}^1_{\mathbb{Q}}$, and $U = \mathbb{P}^1_{\mathbb{Q}} \setminus \{P\}$ has the pieces $D(1 + t^2)$ and $D(1 + w^2)$. The pairs of functions
   $$ \Big( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \Big) , \qquad \Big( \frac{w^2 - 1}{w^2 + 1}, \frac{2w}{w^2 + 1} \Big) $$
   satisfy the equation of $C$ and agree for $w = t^{-1}$. So they give a morphism $\psi : U \to C$.

   The open sets $C_{1 + x}$ and $C_{1 - x}$ cover $C$, because $(1 + x) + (1 - x) = 2$ is a unit. On the first piece $1 + x = 2/(1 + t^2)$ is a unit. On the second piece $1 + x = 2w^2/(1 + w^2)$ is invertible exactly where $w \ne 0$. So $\psi^{-1}(C_{1 + x}) = D(1 + t^2)$. The restriction $D(1 + t^2) \to C_{1 + x}$ has the inverse $t = y/(1 + x)$. Indeed, on $C_{1 + x}$ we have $1 + t^2 = ((1 + x)^2 + y^2)/(1 + x)^2 = 2/(1 + x)$, a unit. Then $1 - t^2 = 2x/(1 + x)$, and the two formulas give $x$ and $y$ back. In the other direction $y/(1 + x) = t$. By the symmetry $x \mapsto -x$, $t \mapsto w$, the restriction $D(1 + w^2) \to C_{1 - x}$ is an isomorphism with the inverse $w = y/(1 - x)$. So $\psi$ is an isomorphism.
2. Let $A$ be the ring of $C$ and $F = \mathbb{Q}(i)$. With $u = x + iy$ and $x - iy = u^{-1}$ we have $A \otimes_{\mathbb{Q}} F = F[u, u^{-1}]$. So $C_F$ is the open subscheme $\mathbb{A}^1_F \setminus \{0\}$ of the line.

   The units of $F[u, u^{-1}]$ are the $cu^n$ with $c \in F^\times$ and $n \in \mathbb{Z}$. The conjugation of $F$ acts on $A \otimes_{\mathbb{Q}} F$, it fixes the elements of $A$, and it sends $u$ to $u^{-1}$. So a unit $cu^n$ of $A$ satisfies $cu^n = \bar c u^{-n}$, and $n = 0$, $c \in \mathbb{Q}$. Hence $A^\times = \mathbb{Q}^\times$. A nonempty open subscheme of $\mathbb{A}^1_{\mathbb{Q}}$ that is not the whole line is $D(F_1)$ for a polynomial $F_1$ of positive degree, and it has the unit $F_1 \notin \mathbb{Q}$. So $C$ is not isomorphic to it. If $C$ is isomorphic to $\mathbb{A}^1_{\mathbb{Q}}$ as a scheme, then $A \cong \mathbb{Q}[t]$, and this is an isomorphism of $\mathbb{Q}$-algebras. So $F[u, u^{-1}] \cong F[t]$. This is false, since the units of $F[t]$ are the elements of $F^\times$.
:::

::: solution exr:fpr-thickenings
A closed subscheme of $\mathbb{A}^1_k$ is given by an ideal $I$ of $k[x]$. The morphism $g$ factors through it exactly when $I$ goes to $0$ in each $k[x]/(x^n)$. So $I \subseteq \bigcap_n (x^n) = 0$, and the closed subscheme is $\mathbb{A}^1_k$. All points of $T$ go to the point $0$, which is closed. So the closure of $g(T)$ is $\{0\}$.

The scheme $T$ is a union of infinitely many disjoint nonempty open sets, so $g$ is not quasi-compact. The kernels do not agree on smaller sets. For $U = \mathbb{A}^1_k$ we have $I_U = 0$. For $U_x = D(x)$ the preimage is empty, and $I_{U_x} = k[x, x^{-1}]$. The step that fails is "$f'^ma' = 0$ for some $m$": for $f = x$ and $a = 1$ no power of $x$ is $0$ on $T$.
:::

::: solution exr:fpr-field-dimension
*Purely transcendental fields.* Let $M$ and $N$ be transcendence bases of $K$ and $L$ over $k$, with $m$ and $n$ elements. Let $K' = k(M)$ and $L' = k(N)$. Then $K \otimes_k L$ is generated by elements that are algebraic over $K'$ and $L'$, so it is integral over $K' \otimes_k L'$. The homomorphism $K' \otimes_k L' \to K \otimes_k L$ is injective, since we can go from $K'$ to $K$ and from $L'$ to $L$ over the field $k$. By @cor:intx-dimension both rings have the same dimension. So let $K = k(M)$ and $L = k(N)$. Then $K \otimes_k L$ is the ring of fractions of the polynomial ring $k[M, N]$ with the denominators $g h$, $0 \ne g \in k[M]$, $0 \ne h \in k[N]$.

*Upper bound.* The ring is a ring of fractions of $L[M]$. If $m$ is finite, then $\dim L[M] = m$ (@thm:kpit-polynomial), and a ring of fractions has at most this dimension. So $\dim(K \otimes_k L) \le m$. In the same way it is at most $n$.

*Lower bound.* Let $r$ be a finite number with $r \le m$ and $r \le n$. Take different $s_1, \dots, s_r \in M$ and $t_1, \dots, t_r \in N$. For $0 \le i \le r$ let $\mathfrak{p}_i = (s_1 - t_1, \dots, s_i - t_i) \subseteq k[M, N]$. The quotient by $\mathfrak{p}_i$ is the polynomial ring in the variables $M$ and $N \setminus \{t_1, \dots, t_i\}$. So $\mathfrak{p}_i$ is prime. The elements of $M$ go to different variables, and so do the elements of $N$. Hence $k[M]$ and $k[N]$ go injectively to the quotient, which is a domain, and $\mathfrak{p}_i$ contains no product $gh$ of nonzero elements. So $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r$ gives a chain of primes in $K \otimes_k L$. The inclusions are strict, since $s_{i + 1} - t_{i + 1} \notin \mathfrak{p}_i$. So the dimension is at least $r$.

The two bounds give $\min(m, n)$. For $K = k(x)$ and $L = k(y)$ the dimension is $1$. The chain $(0) \subset (x - y)$ consists of the generic points of the plane and of the diagonal, both over $(\eta, \eta)$. The plane has the dimension $2$, but its closed points do not lie over this pair.
:::

::: solution exr:fpr-frequencies
There are $167$ such primes. The test `TestFrequencies` finds $25$ primes with three points, $87$ with one point of degree $1$ and one of degree $2$, and $55$ with one point of degree $3$. The frequencies are about $0.150$, $0.521$ and $0.329$. In $S_3$ there are $1$ identity, $3$ transpositions and $2$ cycles of length $3$. The fractions are $1/6$, $1/2$ and $1/3$. A theorem of Chebotarev says that the frequencies tend to these fractions. The first primes with three points are $59$, $101$, $167$ and $173$.
:::

::: solution exr:fpr-lean
The functor `Spec` turns the pushout of rings into a pullback of schemes.

```lean
import Mathlib.AlgebraicGeometry.Pullbacks

open CategoryTheory AlgebraicGeometry TensorProduct

universe u

example (R A B : Type u) [CommRing R] [CommRing A] [CommRing B]
    [Algebra R A] [Algebra R B] :
    IsPullback
      (Spec.map (CommRingCat.ofHom
        (Algebra.TensorProduct.includeLeftRingHom : A →+* A ⊗[R] B)))
      (Spec.map (CommRingCat.ofHom
        (Algebra.TensorProduct.includeRight : B →ₐ[R] A ⊗[R] B).toRingHom))
      (Spec.map (CommRingCat.ofHom (algebraMap R A)))
      (Spec.map (CommRingCat.ofHom (algebraMap R B))) :=
  isPullback_SpecMap_of_isPushout _ _ _ _ (CommRingCat.isPushout_tensorProduct R A B)
```
:::
