---
title: Solutions
---

## Check yourself

::: answer chk:fop-opening
1. The squares in $\mathbb{F}_3$ are $0$ and $1$, so $C(\mathbb{F}_3) = \{ (\pm 1, 0), (0, \pm 1) \}$. We have $(0, 1)^2 = (-1, 0)$ and $(0, 1)^3 = (0, -1)$. So $(0, 1)$ generates the group.
2. The squares in $\mathbb{F}_5$ are $0, 1, 4$. The only sums equal to $1$ are $1 + 0$ and $0 + 1$. So there are $4$ elements.
3. The elements are $(1, 0), (5, 0), (1, 4), (5, 4)$. They are the kernel of the homomorphism $C(\mathbb{Z}/8) \to C(\mathbb{Z}/4)$, so they form a subgroup. For example $(1, 4)^2 = (1 - 16, 8) = (1, 0)$ and $(5, 0)(1, 4) = (5, 20) = (5, 4)$.
4. It is $(x, y) \mapsto (x, y) \cdot (x, y)$, which doubles the angle.
:::

::: answer chk:fop-yoneda
1. Such a rule is a natural map from the functor of $\mathbb{A}^1$ to itself. So it is given by a polynomial $f \in \mathbb{Z}[t]$, and it sends $a$ to $f(a)$. Examples are $a \mapsto a^2$ and $a \mapsto 3a^5 - 1$. The rule that sends $0$ to $0$ and all other elements to $1$ is not compatible with $\mathbb{Z} \to \mathbb{Z}/2$, because $2$ goes to $0$.
2. These are the pairs that are not $0$ modulo $2$ and not $0$ modulo $3$. So there are $3 \cdot 8 = 24$.
3. The equation $ab = 0$ holds modulo $6$ exactly when it holds modulo $2$ and modulo $3$. There are $3 \cdot 5 = 15$ solutions. The two axes contain $11$ pairs. The other four solutions are $(2, 3)$, $(4, 3)$, $(3, 2)$ and $(3, 4)$.
4. We use it where the morphisms on the affine open subsets of $X$ are glued to one morphism $X \to Y$.
:::

::: answer chk:fop-zariski
1. Let $T$ be the disjoint union of two nonempty open sets $T_1$ and $T_2$. The constant map $0$ on $T_1$ and the constant map $1$ on $T_2$ agree on the empty intersection. But no constant map on $T$ restricts to both.
2. It is the open set $D(\xi)$ of the points at which the value of $\xi$ is not $0$. A pullback of $\xi$ along $g$ is a unit exactly when $g$ has its image in $D(\xi)$.
3. In a field each element is $0$ or a unit. But $F''$ is not an open subfunctor. For $T = \mathbb{A}^1$ and the coordinate $\xi = x$, the pullback $g^\ast x$ is $0$ exactly when $g$ factors through the closed subscheme $V(x)$, and this is not an open subscheme.
:::

::: answer chk:fop-grassmannian
1. It has $\binom{5}{2} = 10$ charts and the relative dimension $6$. The same is true for $\operatorname{Gr}(3, 5)$.
2. The first one is a point: $(2, 3)$ and $(1, 1)$ are a basis of $\mathbb{Z}^2$. The second one is not a point. In $\mathbb{Z}^2/\mathbb{Z}(4, 6)$ the class of $(2, 3)$ is not $0$ and has the order $2$, so this quotient is not free.
3. By the proof the $\mathbb{Z}_{(2)}$-point is $W_K \cap \mathbb{Z}_{(2)}^2$. It is spanned by $(2, 3)$, and modulo $2$ we get the line spanned by $(0, 1)$.
4. Then the map $g^\ast\mathcal{W} \to \mathcal{O}_{T'}^n$ need not be injective. So $g^\ast\mathcal{W}$ is not a submodule, and there is no functor. In @pit:fop-submodule the pullback of $2\mathbb{Z}$ to $\mathbb{F}_2$ has rank $1$, and its map to $\mathbb{F}_2$ is $0$.
:::

::: answer chk:fop-tangent
1. The condition on $(v_1, v_2)$ at the point $(a, b)$ is $2bv_2 = 3a^2v_1$. At $(0, 0)$ it is empty, and the tangent space is the plane. At $(1, 1)$ it is $2v_2 = 3v_1$. The numbers $2$ and $3$ are not both $0$ in a field, so the tangent space is a line.
2. It is the line spanned by $e_1 + 2\varepsilon e_2 - \varepsilon e_3$.
3. The elements $c\varepsilon$ with $c \in k$ all have the square $0$, so $T_0F$ has dimension $1$. The set $F(k)$ has the one element $0$.
:::

::: answer chk:fop-groups
1. Let $d = x_{11}x_{22} - x_{12}x_{21}$. The homomorphism is $x_{11} \mapsto x_{22}/d$, $x_{22} \mapsto x_{11}/d$, $x_{12} \mapsto -x_{12}/d$, $x_{21} \mapsto -x_{21}/d$.
2. No. We have $(1 + s)(1 + t) = 1 + s + t + st$, and $st \ne 0$ in $A$. So the image of $s + t$ is not the product of the images.
3. The fibre is $\operatorname{Spec}\mathbb{F}_p[x]/(x^6 - 1)$. The derivative $6x^5$ has no common root with $x^6 - 1$ for $p \ge 5$, so the fibre is reduced. For $p = 2$ and $p = 3$ the polynomial is $(x^3 - 1)^2$ and $(x^2 - 1)^3$, and the fibre is not reduced.
4. We have $(1 + c\varepsilon)^n = 1 + nc\varepsilon$. So $T_1\mu_n$ is $0$ if $n \ne 0$ in $k$, and it is $k$ if the characteristic of $k$ divides $n$.
:::

::: answer chk:fop-moduli
1. It is $Z = \operatorname{Spec} k[t, x]/(x^2 - t)$. For $t = 0$ the fibre is the double point $x^2 = 0$. For $t = 1$ it is given by $x^2 = 1$. These are the two points $\pm 1$, or a double point if $\operatorname{char} k = 2$.
2. Its ring is $k[t, t^{-1}]$, and this is not a finitely generated module over $k[t]$. So $Z \to T$ is not finite.
3. Yes, $\operatorname{Spec} k$ is a nonempty $k$-scheme, and the proof uses $T = \mathbb{P}^1_k$. The quotient is $0$ for every $T$, and $\operatorname{Spec} k$ represents it.
4. Let $T = \mathbb{P}^1_k$. The sheaf $\mathcal{O}(1) \oplus \mathcal{O}$ and the free sheaf of rank $2$ are isomorphic on $U_0$ and on $U_1$. They are not isomorphic on $T$, because their second exterior powers are $\mathcal{O}(1)$ and $\mathcal{O}$. So the functor is not a Zariski sheaf, and no scheme represents it.
:::

::: answer chk:fop-computing
1. For the pivot in column $1$ there are $(1, a, b)$ with $a, b \in \{ 0, 1 \}$, for the pivot in column $2$ there are $(0, 1, a)$, and for column $3$ there is $(0, 0, 1)$. These are $4 + 2 + 1 = 7$.
2. Over $\mathbb{F}_3$ there are $4$ points, and each has $3$ lifts. So there are $12$.
3. The formula gives $8^4 \cdot \frac{1}{2} \cdot \frac{3}{4} = 1536 = 16 \cdot 96$. Each matrix over $\mathbb{Z}/4$ has $2^4 = 16$ lifts to $\mathbb{Z}/8$, and a lift of an invertible matrix is invertible.
:::

::: answer chk:fop-next
1. It is @prop:fop-sheaf, part 1.
2. It is $A^n/W$, a locally free module of rank $n - r$.
3. The map has to be continuous. A compact infinite set $T$ has a point $t$ that is not open, and near $t$ the values must be close to the value at $t$. So the topology of $T$ connects the numbers of the family.
:::

::: solution exr:fop-integer-circle
Let $x^2 + y^2 = 1$ with integers. Then $x^2 \le 1$ and $y^2 \le 1$, and exactly one of the two squares is $1$. The points are $(\pm 1, 0)$ and $(0, \pm 1)$. The point $(0, 1)$ has the square $(-1, 0)$ and the cube $(0, -1)$. So the group is cyclic of order $4$.
:::

::: solution exr:fop-gl2-six
By the Chinese remainder theorem $\mathbb{Z}/6 = \mathbb{Z}/2 \times \mathbb{Z}/3$. A matrix over a product of rings is a pair of matrices, and it is invertible exactly when both are. So the number is $6 \cdot 48 = 288$.
:::

::: solution exr:fop-mu4
1. Over $\mathbb{F}_5$ we have $x^4 - 1 = (x - 1)(x - 2)(x - 3)(x - 4)$. There are four points of degree $1$. The group is $\mathbb{F}_5^\times$, cyclic of order $4$.
2. Over $\mathbb{F}_7$ we have $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, and $-1$ is no square modulo $7$. There are two points of degree $1$ and one point of degree $2$. The group is $\{ \pm 1 \}$.
3. Over $\mathbb{F}_2$ we have $x^4 - 1 = (x - 1)^4$. There is one point of degree $1$ with multiplicity $4$. The group $\mu_4(\mathbb{F}_2)$ is trivial.
:::

::: solution exr:fop-cross
A point over $0$ is $(a\varepsilon, b\varepsilon)$ with $a, b \in k$, and $a\varepsilon \cdot b\varepsilon = 0$ holds always. So the tangent space is the whole plane, of dimension $2$. A point over $(1, 0)$ is $(1 + a\varepsilon, b\varepsilon)$, and the product is $b\varepsilon$. So $b = 0$, and the tangent space is the line of the vectors $(a, 0)$.
:::

::: solution exr:fop-idempotents
A homomorphism $\mathbb{Z}[x]/(x^2 - x) \to A$ is given by the image $e$ of $x$, and the condition is $e^2 = e$. So $E = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - x)$ represents the functor on rings, and $F(T) = E(T)$.

By the Chinese remainder theorem $\mathbb{Z}[x]/(x^2 - x) \cong \mathbb{Z} \times \mathbb{Z}$. So $E$ is the disjoint union of two copies of $\operatorname{Spec}\mathbb{Z}$. A morphism $T \to E$ is given by the inverse image of the copy $x = 1$, because each scheme has exactly one morphism to $\operatorname{Spec}\mathbb{Z}$. Hence $F(T)$ is the set of the subsets of $T$ that are open and closed.
:::

::: hint exr:fop-squares
Let $K = \mathbb{Q}(\sqrt{2})$ with the conjugation $\sigma$. Use the description of $X(K)$ by points with homomorphisms $\kappa(x) \to K$.
:::

::: solution exr:fop-squares
Let $K = \mathbb{Q}(\sqrt{2})$, and let $\sigma$ be its automorphism with $\sigma(\sqrt{2}) = -\sqrt{2}$. Suppose that a scheme $X$ represents $F$. By @prop:schm-points an element of $X(K)$ is a pair $(x, \tau)$ with $\tau : \kappa(x) \to K$. If $\sigma$ fixes it, then $\sigma\tau = \tau$. So $\tau$ has its values in the fixed field $\mathbb{Q}$, and the element comes from $X(\mathbb{Q})$. Hence each element of $F(K)$ that $\sigma$ fixes comes from $F(\mathbb{Q})$. But $2 = (\sqrt{2})^2$ is in $F(K)$ and is fixed by $\sigma$, and $2$ is no square in $\mathbb{Q}$. So no scheme represents $F$.
:::

::: solution exr:fop-circle-gm
For an $R$-algebra $A$ and $(x, y) \in C(A)$ let $u = x + iy$. Since $(x + iy)(x - iy) = x^2 + y^2 = 1$, it is a unit. By $i^2 = -1$ we have $(x + iy)(x' + iy') = (xx' - yy') + i(xy' + yx')$. So $(x, y) \mapsto u$ is a homomorphism $C(A) \to A^\times$. It is natural in $A$.

The inverse map is
$$ u \mapsto \Bigl(\frac{u + u^{-1}}{2},\ \frac{u - u^{-1}}{2i}\Bigr) . $$
This point is on the circle, because $\frac{1}{4}\bigl((u + u^{-1})^2 - (u - u^{-1})^2\bigr) = 1$. The two maps are inverse to each other: $x - iy = u^{-1}$ gives back $x$ and $y$, and conversely $\frac{1}{2}(u + u^{-1}) + \frac{1}{2}(u - u^{-1}) = u$. By @thm:fop-rings, which holds over every ring $R$, the schemes are isomorphic, and the isomorphism respects the products.

For $R = \mathbb{F}_{13}$ take $i = 5$. The number of points is $|\mathbb{F}_{13}^\times| = 12$.
:::

::: solution exr:fop-characters
A morphism $\mathbb{G}_m \to \mathbb{G}_m$ is a unit $f$ of $k[x, x^{-1}]$. The units are $cx^n$ with $c \in k^\times$ and $n \in \mathbb{Z}$. On points the map is $a \mapsto ca^n$. It is a homomorphism exactly when $cx^ny^n = cx^n \cdot cy^n$ in $k[x^{\pm 1}, y^{\pm 1}]$, that is, when $c = c^2$. So $c = 1$, and the homomorphisms are the maps $a \mapsto a^n$ with $n \in \mathbb{Z}$. They are different for different $n$.
:::

::: solution exr:fop-count-subspaces
We count the lists $(v_1, \dots, v_r)$ of independent vectors in $\mathbb{F}_q^n$. The vector $v_{i + 1}$ can be each vector outside the span of $v_1, \dots, v_i$, which has $q^i$ elements. So there are $\prod_{i = 0}^{r - 1}(q^n - q^i)$ lists. Each subspace of dimension $r$ has $\prod_{i = 0}^{r - 1}(q^r - q^i)$ bases by the same argument with $n = r$. The quotient is the number of subspaces.

For $r = 2$, $n = 4$ we get $15 \cdot 14/(3 \cdot 2) = 35$ for $q = 2$, and $80 \cdot 78/(8 \cdot 6) = 130$ for $q = 3$.
:::

::: hint exr:fop-sequences
The dual of a vector space with an infinite basis $I$ is the space of all functions on $I$. Is it countable?
:::

::: solution exr:fop-sequences
1. Let $a_1, \dots, a_r$ generate the unit ideal of $A$, and let $\xi_i \in F(A_{a_i})$ agree over the rings $A_{a_ia_j}$. For each $m$ the $m$-th terms glue to exactly one element of $A$, because $A \mapsto A$ is the functor of $\mathbb{A}^1$. Only finitely many of these elements are not $0$, since there are finitely many $\xi_i$, and each has finitely many terms that are not $0$. So $F$ is a Zariski sheaf.

   The elements of $T_0F$ are the sequences $(c_1\varepsilon, c_2\varepsilon, \dots)$ with $c_m \in k$ and finitely many $c_m \ne 0$. Addition and multiplication by scalars act on each term. So $T_0F$ is a vector space over $\mathbb{F}_2$ with a countable infinite basis. It is a countable infinite set.
2. Suppose that $X$ represents $F$, and let $x \in X(k)$ be the point of the sequence $0$. The operations of a tangent space are defined by the functor. So $T_0F \cong \operatorname{Hom}_k(E, k)$ with $E = \mathfrak{m}/\mathfrak{m}^2$, by @prop:fop-tangent. If $E$ has finite dimension, then this dual is a finite set. If $E$ has an infinite basis $I$, then the dual is the set of all functions $I \to \mathbb{F}_2$, that is, of all subsets of $I$. This set is not countable. In both cases it is not a countable infinite set, a contradiction.
:::

::: solution exr:fop-separated
1. Let $x$ be the image point. The composite $k \to \kappa(x) \to k$ is the identity, so $\kappa(x) = k$. We test the morphism over the affine open sets $U = \operatorname{Spec} B$ of $X$. If $x \in U$, then the morphism is given by a homomorphism of $k$-algebras $B \to k$. It is surjective, so $\operatorname{Spec} k \to U$ is a closed immersion. If $x \notin U$, then the inverse image of $U$ is empty, and the empty scheme is a closed subscheme of $U$. Being a closed immersion is local on $X$, so the claim follows.
2. Let $d : G \times_k G \to G$ be the morphism $(g, h) \mapsto gh^{-1}$ on points. A pair $(g, h) \in G(T) \times G(T)$ satisfies $g = h$ exactly when $d(g, h)$ is the neutral element of $G(T)$. So the square with the diagonal $G \to G \times_k G$, the morphism $d$, the structure morphism $G \to \operatorname{Spec} k$ and $e : \operatorname{Spec} k \to G$ is a fibre product. By part 1 the morphism $e$ is a closed immersion. A base change of a closed immersion is a closed immersion (@prop:fpr-immersions). So the diagonal is a closed immersion, and $G$ is separated.
:::

::: solution exr:fop-orthogonal
A point over $1$ is $1 + \varepsilon N$ with a matrix $N$ over $k$. We have
$$ (1 + \varepsilon N)^{\mathsf{T}}(1 + \varepsilon N) = 1 + \varepsilon(N + N^{\mathsf{T}}) . $$
So the tangent space is the space of the matrices with $N^{\mathsf{T}} = -N$.

If $\operatorname{char} k \ne 2$, then the diagonal of $N$ is $0$, and the entries above the diagonal are free. The dimension is $n(n - 1)/2$. If $\operatorname{char} k = 2$, then the condition is $N^{\mathsf{T}} = N$. The diagonal is free too, and the dimension is $n(n + 1)/2$.

The scheme $\operatorname{O}_1$ is given by $x^2 = 1$, so it is $\mu_2$. For $\operatorname{char} k \ne 2$ it consists of two points $\operatorname{Spec} k$, and it is smooth. For $\operatorname{char} k = 2$ it is $\operatorname{Spec} k[x]/((x - 1)^2)$. This is not reduced, so it is not smooth.
:::

::: hint exr:fop-alpha-mu
For part 2 write the homomorphism as a polynomial $f$ of degree less than $p$ with $f(x + y) = f(x)f(y)$ modulo $x^p$ and $y^p$. Compare the terms that are linear in $y$.
:::

::: solution exr:fop-alpha-mu
1. In characteristic $p$ we have $x^p - 1 = (x - 1)^p$. So $x \mapsto x - 1$ gives an isomorphism $\mathbb{F}_p[x]/(x^p) \to \mathbb{F}_p[x]/(x^p - 1)$.
2. A morphism $\alpha_p \to \mathbb{G}_m$ is a unit of $\mathbb{F}_p[x]/(x^p)$, written as a polynomial $f = f_0 + f_1x + \dots + f_{p - 1}x^{p - 1}$. It is a homomorphism exactly when
$$ f(x + y) = f(x)f(y) \quad\text{in } \mathbb{F}_p[x, y]/(x^p, y^p) . $$
   The neutral element goes to the neutral element, so $f_0 = 1$. We compare the coefficients of $y$. They are polynomials in $x$ of degree less than $p$, and we get $f'(x) = f_1f(x)$. The coefficient of $x^{p - 1}$ in $f'$ is $0$, so $f_1f_{p - 1} = 0$. The coefficient of $x^{m - 1}$ gives $mf_m = f_1f_{m - 1}$ for $1 \le m \le p - 1$, and hence $m!f_m = f_1^m$. For $m = p - 1$ we find $f_1^p = 0$. So $f_1 = 0$, all $f_m$ with $m \ge 1$ are $0$, and $f = 1$.

   An isomorphism $\alpha_p \to \mu_p$ followed by the inclusion $\mu_p \to \mathbb{G}_m$ would be a homomorphism that is injective on points. The trivial homomorphism is not injective on $\alpha_p(\mathbb{F}_p[\varepsilon])$, which has $p$ elements. So there is no such isomorphism.
:::

::: solution exr:fop-distinct-points
The morphism $Z \to T$ is flat and of finite presentation, because locally on $T$ it is given by the free algebra $A[x]/(f)$. A morphism is étale when it is smooth of relative dimension $0$ (@def:smo-etale). Since $T$ is locally Noetherian, @thm:flm-smooth lets us test this on the fibres. The fibre over $t \in T$ is $\operatorname{Spec}\kappa[x]/(f_t)$ with $\kappa = \kappa(t)$ and $f_t$ the image of $f$.

This fibre is étale over $\kappa$ exactly when $f_t$ and its derivative $f_t'$ generate the unit ideal of $\kappa[x]$, by the Jacobian criterion for one equation in one variable. This means that $f_t$ has no multiple root in an algebraic closure of $\kappa$. By the property of the discriminant this holds exactly when $\Delta(t) = \Delta(c_1(t), \dots, c_n(t)) \ne 0$ in $\kappa$.

So $Z \to T$ is étale if and only if $\Delta(t) \ne 0$ for all $t \in T$. This says that the image of $T \to \mathbb{A}^n$ is in $D(\Delta)$.
:::

::: solution exr:fop-frobenius
1. The kernel is $K(A) = \{ a : a^p = 0 \}$ for $\mathbb{G}_a$ and $\{ a : a^p = 1 \}$ for $\mathbb{G}_m$. So $K$ is $\alpha_p$ and $\mu_p$.

   For $\mathbb{G}_a$ the morphism $\varphi$ belongs to the homomorphism $k[x] \to k[x]$ of $k$-algebras with $x \mapsto x^p$. It is injective with the image $R = k[x^p]$, and $k[x]$ is integral over $R$. So each prime of $R$ is $\mathfrak{q} \cap R$ for a prime $\mathfrak{q}$ of $k[x]$. For $g \in k[x]$ we have $g^p \in R$, because the $p$-th power of a sum is the sum of the $p$-th powers. Now $g \in \mathfrak{q}$ if and only if $g^p \in \mathfrak{q} \cap R$. So $\mathfrak{q} \cap R$ determines $\mathfrak{q}$, and $\varphi$ is a bijection on points. The space $\mathbb{G}_m$ is the open subset $D(x)$, and it is the inverse image of itself. So $\varphi$ is a bijection there too.
2. The elements $\varepsilon \in \alpha_p(k[\varepsilon])$ and $1 + \varepsilon \in \mu_p(k[\varepsilon])$ are not neutral. So $K$ is not trivial. In an algebraically closed field each element $a$ has a $p$-th root, because $x^p - a$ has a zero, and the root of $a \ne 0$ is not $0$. But for $A = k[x, x^{-1}]$ the unit $x$ is no $p$-th power. So $G(A) \to G(A)$ is not onto, in both cases.
:::

::: hint exr:fop-hilbert-tangent
For part 1 use @thm:flt-ideal-criterion. The ring $k[\varepsilon]$ has only three ideals. For part 2 look at @prop:fop-tangent-grassmannian.
:::

::: solution exr:fop-hilbert-tangent
1. The ideals of $k[\varepsilon]$ are $0$, $(\varepsilon)$ and $(1)$. By @thm:flt-ideal-criterion the module $M$ is flat if and only if $(\varepsilon) \otimes M \to M$ is injective. The ideal $(\varepsilon)$ is isomorphic to $k[\varepsilon]/(\varepsilon)$, by $\varepsilon \mapsto 1$. So $(\varepsilon) \otimes M \cong M/\varepsilon M$, and the map becomes $m + \varepsilon M \mapsto \varepsilon m$. It is injective exactly when $\varepsilon m = 0$ implies $m \in \varepsilon M$.
2. For $\varphi \in \operatorname{Hom}_B(I, B/I)$ let
$$ J_\varphi = \{ a + \varepsilon b : a \in I,\ b + I = \varphi(a) \} . $$
   It is closed under addition. For $c + \varepsilon d \in B[\varepsilon]$ we have $(c + \varepsilon d)(a + \varepsilon b) = ca + \varepsilon(cb + da)$, and $cb + da + I = c\varphi(a) = \varphi(ca)$. So $J_\varphi$ is an ideal, and its image in $B$ is $I$. Let $M = B[\varepsilon]/J_\varphi$, and let $m$ be the class of $c + \varepsilon d$ with $\varepsilon m = 0$. Then $\varepsilon c \in J_\varphi$, so $c + I = \varphi(0) = 0$ and $c \in I$. Choose $b$ with $b + I = \varphi(c)$. Then $c + \varepsilon b \in J_\varphi$, and $m$ is the class of $\varepsilon(d - b)$. By part 1 the module $M$ is flat.

   Conversely, let $J$ be a deformation. We claim that $\varepsilon c \in J$ if and only if $c \in I$. If $c \in I$, then there is $c + \varepsilon b \in J$, and $\varepsilon c = \varepsilon(c + \varepsilon b) \in J$. If $\varepsilon c \in J$, then by part 1 the class of $c$ is in $\varepsilon M$. So $c - \varepsilon e \in J$ for some $e \in B$, and $c \in I$. For $a \in I$ choose $a + \varepsilon b \in J$. By the claim $b$ is unique modulo $I$. We put $\varphi(a) = b + I$. This map is $B$-linear, since $J$ is an ideal, and $J = J_\varphi$. The two constructions are inverse to each other.
3. Let $B = k[x, y]$. The ring $B/I$ has the basis $1, x, y$. For a deformation $J$ the ring $B[\varepsilon]/J$ is finite over $k[\varepsilon]$, because it is spanned by lifts of $1, x, y$. So each deformation is a point of the Hilbert functor of $\mathbb{A}^2_k$, and the tangent space is $\operatorname{Hom}_B(I, B/I)$.

   The ideal $I$ is generated by $x^2, xy, y^2$, and all relations between them follow from $y \cdot x^2 = x \cdot xy$ and $y \cdot xy = x \cdot y^2$. So a homomorphism is a triple $(a, b, c)$ in $B/I$ with $ya = xb$ and $yb = xc$. Let $a_0, b_0, c_0$ be the constant terms. The products of $x$ and $y$ with $x$ and $y$ are $0$ in $B/I$. So the conditions are $a_0y = b_0x$ and $b_0y = c_0x$, that is, $a_0 = b_0 = c_0 = 0$. The linear terms are free, and there are $3 \cdot 2 = 6$ of them. The dimension is $6$.
:::

::: solution exr:fop-count-mod-m
1. Each direct summand $W$ of rank $r$ of $(\mathbb{Z}/m)^n$ is free, because $\mathbb{Z}/m$ is a finite product of local rings. The rows of an $r \times n$ matrix are a basis of a direct summand exactly when its minors of size $r$ generate the unit ideal. This means that the rows are independent modulo each prime $p$ that divides $m$. Each $W$ has $|\operatorname{GL}_r(\mathbb{Z}/m)|$ bases. So we count the matrices whose minors and $m$ have the greatest common divisor $1$, and divide. The function `Summands` in `examples/G13/functors/` does this. For $\operatorname{Gr}(2, 4)$ and $m = 2, 3, 4$ it finds $35, 130, 560$.
2. For $m = \prod p^e$ the number is
$$ \prod_{p \mid m} p^{(e - 1)r(n - r)} \prod_{i = 0}^{r - 1}\frac{p^n - p^i}{p^r - p^i} . $$
   Points over a product of rings are lists of points, and a point over $\mathbb{F}_p$ has $p^{(e - 1)r(n - r)}$ lifts to $\mathbb{Z}/p^e$ by the charts. For $r = 1$, $n = 2$ this is $\prod_{p \mid m}(p^e + p^{e - 1}) = m\prod_{p \mid m}(1 + 1/p)$. For a prime $m$ it is $m + 1$. If $m = p^e$ with $e \ge 2$, it is $m + p^{e - 1} > m + 1$. If two different primes $p$ and $q$ divide $m$, it is larger than $m + m/p > m + 1$. So the numbers agree exactly for prime $m$. The program confirms the formula for $m \le 12$.
:::

::: solution exr:fop-lean
```lean
import Mathlib

open LaurentPolynomial

example (A : Type*) [CommRing A] (u : Aˣ) :
    ∃! f : ℤ[T;T⁻¹] →+* A, f (T 1) = u := by
  refine ⟨eval₂ (Int.castRingHom A) u, by simp, fun g hg => ?_⟩
  refine IsLocalization.ringHom_ext (Submonoid.powers (Polynomial.X : Polynomial ℤ)) ?_
  refine Polynomial.ringHom_ext' (RingHom.ext_int _ _) ?_
  simp [hg]
```

On paper: the ring $\mathbb{Z}[T, T^{-1}]$ is the localization of $\mathbb{Z}[T]$ at the powers of $T$. A homomorphism from $\mathbb{Z}[T]$ is given by the image $u$ of $T$, and it extends to the localization, in one way, exactly when $u$ is a unit. So $\operatorname{Spec}\mathbb{Z}[T, T^{-1}] = \mathbb{G}_m$ represents $A \mapsto A^\times$. The Lean proof uses `LaurentPolynomial.eval₂` for the existence and `IsLocalization.ringHom_ext` for the uniqueness.
:::
