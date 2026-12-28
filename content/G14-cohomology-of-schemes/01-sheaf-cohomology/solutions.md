---
title: Solutions
---

## Check yourself

::: answer chk:shfc-opening

1. The form is $y$, and the sheaf on the left is $\mathcal{O}(-1)$. The map $k \to k$ of the global sections is the identity, so nothing is missing: every value at one point is the value of a constant.
2. For $\mathcal{O}$ and $\mathcal{O}(-1)$ every monomial $x^ay^b$ on the overlap has $a \geq 0$ or $b \geq 0$, since two negative exponents have a sum of at most $-2$. So the quotient is $0$. For $\mathcal{O}(-5)$ the monomials with $a, b \leq -1$ and $a + b = -5$ have $a = -1, -2, -3, -4$. The dimension is $4$.
3. On $x \neq 0$ the form $y^2$ is $t^2$, and $Z$ lies in this open set. So $\Gamma(Z, \mathcal{O}_Z) = k[t]/(t^2)$, of dimension $2$. The functions on $X$ are constants, so the sections $a + bt$ with $b = 0$ come from functions.
:::

::: answer chk:shfc-modules

1. $\mathcal{O}_X$ is $R \to K$, $j_!\mathcal{O}_U$ is $0 \to K$, and $j_\ast\mathcal{O}_U$ is $K \to K$, the identity. Only the last one is flasque.
2. By part 3 of @prop:shfc-extension-zero the group is $(i_!\mathcal{O}_V)(U)$. A section over $U$ is a section of $\mathcal{O}_V$ over $U \cap V = \varnothing$. So the group is $0$.
3. First, multiplication by $n$ on $\mathcal{F}$ is $0$, and it induces multiplication by $n$ on $H^i(X, \mathcal{F})$. Second, $\mathcal{F}$ is a module over the constant sheaf of rings $\underline{\mathbb{Z}/n}$. So $H^i(X, \mathcal{F})$ is a module over its global sections by @thm:shfc-compare, and these contain $\mathbb{Z}/n$.
4. The proof extends a morphism from the submodule $j_!\mathcal{O}_U$ to $\mathcal{O}_X$. This uses that $\mathcal{I}$ is injective for all $\mathcal{O}_X$-modules. If $\mathcal{I}$ is injective only among the quasi-coherent sheaves, the proof does not apply, since $j_!\mathcal{O}_U$ need not be quasi-coherent (@exr:shfc-stalks).
:::

::: answer chk:shfc-sequences

1. For $i > 0$ the map is an isomorphism, since the groups $H^i(X, \mathcal{F})$ and $H^{i+1}(X, \mathcal{F})$ beside it are $0$. For $i = 0$ it is onto, since $H^1(X, \mathcal{F}) = 0$, and its kernel is $H^0(X, \mathcal{F})$.
2. The values are $(\alpha, \alpha + \beta, \alpha - \beta, \beta)$. For $(0, 0, 0, 1)$ we would need $\alpha = 0$, $\beta = 1$ and $\alpha + \beta = 0$. So this vector is no value vector.
3. The filtration is $0 \subset (t^2) \subset (t) \subset \mathcal{O}_X$. Each layer is one-dimensional over $k$, with the bases $t^2$, $t$ and $1$. On $X_0 = \operatorname{Spec} k$ each layer is the sheaf $\mathcal{O}_{X_0}$.
:::

::: answer chk:shfc-noetherian

1. Let $r : A_s \to A_\eta$ be the restriction. $\mathcal{C}^0(\mathcal{F})$ is the projection $A_s \times A_\eta \to A_\eta$. The cokernel of $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$ is $0$ at $\eta$. At $s$ it is $(A_s \times A_\eta)/\{(a, r(a))\} \cong A_\eta$ by $(a, b) \mapsto b - r(a)$. So $\mathcal{Z}^1 = (A_\eta \to 0)$ and $\mathcal{C}^1(\mathcal{F}) = (A_\eta \to 0)$ too, and all later terms are $0$. The resolution stops with $\mathcal{C}^0(\mathcal{F})$ exactly when $A_\eta = 0$.
2. The cover of $\mathbb{N}$ by its points has no finite subcover. The proof for all covers starts with a finite set $A_0$, and there is none. The product over infinitely many sets does not commute with the colimit.
3. The subsheaves that finitely many sections generate form a filtered system with the colimit $\mathcal{F}$. By @thm:shfc-colimit the group $H^i(X, \mathcal{F})$ is the colimit of the groups $H^i(X, \mathcal{F}') = 0$.
:::

::: answer chk:shfc-vanishing

1. Let $Z$ be an irreducible component. If $Z$ had a closed subset other than $\varnothing$ and $Z$, a component of this subset would give a chain of length $1$. So $\varnothing$ and $Z$ are the only closed subsets of $Z$. Two different components are disjoint, since their intersection is closed in both. So $X$ is a finite disjoint union of open sets $Z$ in which each point has the only neighborhood $Z$ inside $Z$. On each of them $\Gamma$ is a stalk, and it is exact (@ex:drvf-one-point). A finite sum of exact functors is exact.
2. The stalk at the generic point is $\mathbb{Z}$, so $d = 1$. The largest $V$ with $1 \in \mathcal{R}(V)$ is $X \setminus \{0, 1\}$, and $Y = \{0, 1\}$. It cannot be larger, since the stalks at $0$ and $1$ are $2\mathbb{Z}$ and $3\mathbb{Z}$. The proof also works with a smaller $V$.
3. The kernel $\mathcal{R}$ stands on the left of the sequence, so $H^i(X, \mathcal{F})$ is followed by $H^{i+1}(X, \mathcal{R})$. The claim is for all degrees above $n$, and $i + 1 > n$ if $i > n$.
4. The global sections of the resolution are $\mathbb{Z} \to \mathbb{Z}^r$, $n \mapsto (n, \dots, n)$. So $H^1 = \mathbb{Z}^r/\mathbb{Z} \cong \mathbb{Z}^{r-1}$.
:::

::: answer chk:shfc-torsors

1. Take the same sheaf $\mathcal{T}$ with the new action $t * f = t - f$. Then $t_j = t_i * (-c_{ij})$.
2. Over each nonempty open set the sections of $\underline{A}$ are $A$. Let $U_i$ be nonempty sets of the cover with $t_i \in \mathcal{T}(U_i)$, and fix one index $0$. On $U_0 \cap U_i \neq \varnothing$ we have $t_i - t_0 = a_i \in A$. Replace $t_i$ by $t_i - a_i$. Now $t_i = t_0$ on $U_0 \cap U_i$. On $U_i \cap U_j$ the difference $t_j - t_i$ is a constant, and it is $0$ on $U_0 \cap U_i \cap U_j$, which is not empty. So the $t_i$ glue to a global section.
3. Let $X = \operatorname{Spec} A$. Lifts $u$ and $v$ of a unit of $A/I$ and of its inverse satisfy $uv \in 1 + I$, and these are units. So each unit lifts, and $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$ is injective.
4. Pull the sequence back along $\mathcal{O} \to \mathcal{O}_Z$, $1 \mapsto (1, 0)$. The sheaf $\mathcal{E}$ has the sections $(g, a) \in \mathcal{O}(V)^2$ with $g(0) = a(0)$ if $0 \in V$ and $g(\infty) = 0$ if $\infty \in V$. The map to $\mathcal{O}$ is $(g, a) \mapsto a$, and $h \in \mathcal{O}(-2)(V)$ goes to $(xyh, 0)$. The morphism $(g, a) \mapsto g$ to the middle of @eq:shfc-two-points lies over $1 \mapsto (1, 0)$. So the class is $\delta((1, 0))$.
:::

::: answer chk:shfc-direct-images

1. The sheaf $\mathcal{F}$ is a group $A$. Then $j_\ast\mathcal{F}$ is the identity $A \to A$. The stalk of $R^ij_\ast\mathcal{F}$ at $s$ is $H^i(\{\eta\}, A) = 0$ for $i > 0$, and the stalk at $\eta$ is the same group. So $R^ij_\ast\mathcal{F} = 0$ for $i > 0$.
2. Let $\mathcal{F} \to \mathcal{G}^\bullet$ be a resolution by flasque modules. The complex $f_\ast\mathcal{G}^\bullet$ is a resolution of $f_\ast\mathcal{F}$, since its other cohomology sheaves are the $R^if_\ast\mathcal{F} = 0$. Its terms are flasque. So $R^ig_\ast(f_\ast\mathcal{F})$ is the cohomology of $g_\ast f_\ast\mathcal{G}^\bullet = (gf)_\ast\mathcal{G}^\bullet$, and this is $R^i(gf)_\ast\mathcal{F}$.
3. A nonempty open set $W$ of $X$ contains at most one point that is not in $U$. So $H^1(W, j_!\underline{\mathbb{Z}}_U)$ is the cokernel of $\mathbb{Z} \to \mathbb{Z}$ or of $\mathbb{Z} \to 0$, and it is $0$. Hence both groups are $0$.
:::

## Exercises

::: solution exr:shfc-double-points
On $x \neq 0$ with $t = y/x$ the equation is $t^2 = 0$, and on $y \neq 0$ with $u = x/y$ it is $u^2 = 0$. So $\Gamma(Z, \mathcal{O}_Z) = k[t]/(t^2) \times k[u]/(u^2)$ has the dimension $4$. A form of degree $d < 4$ that is $0$ on $Z$ is divisible by $x^2y^2$, so it is $0$. The forms of degree $d$ have the dimension $d + 1$, and they miss $3 - d$ dimensions: $3$, $2$, $1$ and $0$.

Write a section as $(a + bt, a' + b'u)$. A constant $c$ gives $(c, c)$, so for $d = 0$ the conditions are $b = 0$, $b' = 0$ and $a = a'$. For $d = 1$ the bases are $x$ and $y$. A form $\alpha x + \beta y$ is $\alpha + \beta t$ in the basis $x$ on the first open set, and $\alpha u + \beta$ in the basis $y$ on the second. So for $d = 1$ the conditions are $a = b'$ and $b = a'$. There are $3$ and $2$ conditions, as the count says.
:::

::: solution exr:shfc-stalks
The stalks at the origin are $0$, $k[t]_{(t)}$ and $K = k(t)$. For the last one let $V$ be an open set around the origin. Then $(j_\ast\mathcal{O}_U)(V) = \mathcal{O}(V \setminus \{0\})$, and each rational function is regular on $V \setminus \{0\}$ for a small $V$.

The global sections are $0$, $k[t]$ and $k[t, t^{-1}]$. For the first one: a section is a function $f \in k[t, t^{-1}]$ whose support in $U$ is closed in $X$. If $f \neq 0$, its germ is nonzero at every point of $U$, since $U$ is integral. So its support is $U$, which is not closed in $X$.

$\mathcal{O}_X$ is quasi-coherent, and so is $j_\ast\mathcal{O}_U$ by @thm:qcoh-direct-image, since $U$ and $X$ are affine. The sheaf $j_!\mathcal{O}_U$ is not $0$ but has no global sections except $0$. On an affine scheme a quasi-coherent sheaf with this property is $0$ (@thm:qcoh-affine). So it is not quasi-coherent.
:::

::: solution exr:shfc-flasque
$\underline{\mathbb{Z}}$ and $\underline{K}$ are constant sheaves on an irreducible space, so they are flasque. $\mathcal{O}_X$ is not flasque, since $t^{-1} \in \mathcal{O}_X(U)$ is no restriction of a polynomial. The sheaf $j_!\underline{\mathbb{Z}}_U$ is not flasque either. Its sections over $U$ are $\mathbb{Z}$, and its global sections are the integers $n$ with value $0$ at the origin, so they are $0$.

The sequence $0 \to j_!\underline{\mathbb{Z}}_U \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_{\{0\}} \to 0$ is a flasque resolution. Its global sections are the identity $\mathbb{Z} \to \mathbb{Z}$. So $H^i(X, j_!\underline{\mathbb{Z}}_U) = 0$ for all $i \geq 0$.
:::

::: solution exr:shfc-skyscraper
The sections of $x_\ast A$ over $V$ are $A$ or $0$. The restriction from $X$ to $V$ is the identity of $A$ or the map $A \to 0$. So $x_\ast A$ is flasque, $H^0(X, x_\ast A) = A$, and $H^i(X, x_\ast A) = 0$ for $i > 0$. The generic point lies in every nonempty open set of $\mathbb{P}^1_k$. So $x_\ast A$ has the sections $A$ on each of them, and it is the constant sheaf $\underline{A}$.
:::

::: solution exr:shfc-restriction
By part 2 of @exr:shfc-adjoint the functor $\mathcal{F} \mapsto \operatorname{Hom}_{\mathcal{O}_U}(\mathcal{F}, \mathcal{I}|_U)$ is isomorphic to $\mathcal{F} \mapsto \operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{F}, \mathcal{I})$. This is the composite of the exact functor $j_!$ and the exact functor $\operatorname{Hom}_{\mathcal{O}_X}(-, \mathcal{I})$. So it is exact, and $\mathcal{I}|_U$ is injective.
:::

::: solution exr:shfc-connecting
Let $\mathcal{L}_1 = j_!(\mathbb{F}_2)_U$ and $\mathcal{L}_2 = i_\ast(\mathbb{F}_2)_Y$. As in @ex:shfc-sharp, with $\mathbb{F}_2$ in place of $\mathbb{Z}$, the dimensions of $H^0$ and $H^1$ are $0$ and $1$ for $\mathcal{L}_1$. They are $2$ and $0$ for $\mathcal{L}_2$. The bound of the lemma is $2$ for $H^0$ and $1$ for $H^1$.

The sum $\mathcal{L}_1 \oplus \mathcal{L}_2$ has the connecting map $0$, and its dimensions $2$ and $1$ reach the bound. The constant sheaf $\underline{\mathbb{F}_2}$ has the same layers. Its connecting map $\mathbb{F}_2^2 \to H^1(X, \mathcal{L}_1) = \mathbb{F}_2^2/\mathbb{F}_2$ is the quotient map, and it is not $0$. The dimensions of $\underline{\mathbb{F}_2}$ are $1$ and $0$. The connecting map of rank $1$ has cancelled one dimension in each of the two degrees.
:::

::: solution exr:shfc-adjoint

1. The stalks of $j_!\mathcal{F}$ are those of $\mathcal{F}$ on $U$ and $0$ outside $U$. A sequence of sheaves is exact when its stalks are. So $j_!$ is exact.
2. A morphism from the sheaf associated with $P$ to the sheaf $\mathcal{G}$ is a morphism of presheaves $P \to \mathcal{G}$. For $V \not\subseteq U$ it is $0 \to \mathcal{G}(V)$, and there is no choice and no condition. For $V \subseteq U$ it is a family of linear maps $\mathcal{F}(V) \to \mathcal{G}(V)$ that commute with restrictions. This is a morphism $\mathcal{F} \to \mathcal{G}|_U$. The bijection is the restriction of morphisms to $U$, so it is natural.
3. The groups $\operatorname{Ext}^i_{\mathcal{O}_X}(j_!\mathcal{O}_U, -)$ are the derived functors of $\mathcal{G} \mapsto \operatorname{Hom}(j_!\mathcal{O}_U, \mathcal{G}) = \Gamma(U, \mathcal{G}|_U)$. The restriction to $U$ is exact, and it sends injective modules to injective modules (@exr:shfc-restriction). By @prop:drvf-exact-composite the derived functors are $H^i(U, \mathcal{G}|_U)$.
:::

::: solution exr:shfc-disjoint
Let $\mathcal{F} \to \mathcal{G}^\bullet$ be a flasque resolution. The restrictions $\mathcal{G}^n|_{X_a}$ are flasque, and they resolve $\mathcal{F}|_{X_a}$. The sheaf condition for the cover by the disjoint sets $X_a$ gives $\mathcal{G}^n(X) = \prod_a \mathcal{G}^n(X_a)$. A product of exact sequences of groups is exact, so taking cohomology commutes with the product. Hence $H^i(X, \mathcal{F}) = \prod_a H^i(\mathcal{G}^\bullet(X_a)) = \prod_a H^i(X_a, \mathcal{F})$.
:::

::: solution exr:shfc-direct-sum
Let $X$ be the disjoint union of copies $X_n$ of the space with four points, for $n \in \mathbb{N}$. Each $X_n$ is open and closed. Let $\mathcal{F}_n$ be $\underline{\mathbb{Z}}$ on $X_n$ and $0$ on the other copies. By @exr:shfc-disjoint we have $H^1(X, \mathcal{F}_n) = H^1(X_n, \mathbb{Z}) = \mathbb{Z}$.

The sheaf $\bigoplus_n \mathcal{F}_n$ is $\underline{\mathbb{Z}}$ on each $X_n$. So it is the constant sheaf on $X$, and $H^1(X, \bigoplus_n \mathcal{F}_n) = \prod_n \mathbb{Z}$. The map is the inclusion of $\bigoplus_n \mathbb{Z}$ in $\prod_n \mathbb{Z}$. The family $(1, 1, 1, \dots)$ is not in its image. The space $X$ is not quasi-compact, so it is not Noetherian, and @thm:shfc-colimit does not apply.
:::

::: solution exr:shfc-constant

1. Let the components $Z_1, \dots, Z_r$ be pairwise disjoint. There are finitely many, so each $Z_a$ is open. For $U \subseteq X$ open $\underline{\mathbb{Z}}(U)$ is the product of the groups $\underline{\mathbb{Z}}(U \cap Z_a)$, which are $\mathbb{Z}$ or $0$. The restriction from $X$ is onto in each factor, so $\underline{\mathbb{Z}}$ is flasque.

   Now let $P \in Z_1 \cap Z_2$. The sets $U_1 = X \setminus \bigcup_{a \neq 1} Z_a$ and $U_2 = X \setminus \bigcup_{a \neq 2} Z_a$ are open and nonempty. They lie in $Z_1$ and in $Z_2$, and $U_1 \cap U_2 = \varnothing$. Let $s$ be $0$ on $U_1$ and $1$ on $U_2$. An extension of $s$ to $X$ would be constant on the connected sets $Z_1$ and $Z_2$, with the values $0$ and $1$. At $P$ this is impossible. So $\underline{\mathbb{Z}}$ is not flasque.
2. Let $X = Z_1 \cup Z_2$ and $Z_1 \cap Z_2 = \{P\}$. The groups $H^i$ of $Z_1$, $Z_2$ and $\{P\}$ are $0$ for $i > 0$. The sequence of @prop:drvf-mayer-vietoris-closed gives $H^i(X, \mathbb{Z}) = 0$ for $i \geq 2$, and $H^1(X, \mathbb{Z})$ is the cokernel of $\mathbb{Z}^2 \to \mathbb{Z}$, $(a, b) \mapsto a - b$. This map is onto, so $H^1(X, \mathbb{Z}) = 0$. By part 1 the sheaf is not flasque if $Z_1$ and $Z_2$ are different components.
:::

::: solution exr:shfc-baer

1. Write $[t, t']$ for the class of a pair and let $[t, t'] + f = [t + f, t'] = [t, t' + f]$. Let $V$ be an open set over which $\mathcal{T}$ and $\mathcal{T}'$ have sections $t$ and $t'$. Every section over $V$ is locally $[t + g, t' + g'] = [t, t'] + (g + g')$. If $[t, t'] + f = [t, t']$, then $(t + f, t') = (t + h, t' - h)$ for some $h$. So $h = 0$ and $f = 0$. Hence locally the difference of two sections exists and is unique, and by gluing this holds on every open set. Condition 2 holds on a common cover.

   Let $t_i$ and $t'_i$ be sections over a common cover $(U_i)$ with the cocycles $c$ and $c'$. Then $[t_j, t'_j] = [t_i + c_{ij}, t'_i + c'_{ij}] = [t_i, t'_i] + c_{ij} + c'_{ij}$. By part 2 of @thm:shfc-torsors the class is the sum.
2. Let $\mathcal{E}$ and $\mathcal{E}'$ be the middle terms, with the torsors $\mathcal{T}$ and $\mathcal{T}'$ of their sections over $1$. In the Baer sum the sections over $1$ are locally the classes of pairs $(e, e') \in \mathcal{T} \times \mathcal{T}'$ modulo $(e, e') \sim (e + f, e' - f)$. This is $\mathcal{T} + \mathcal{T}'$. The sheaf of the sections over $1$ of an extension $\xi$ is the torsor of the lifts of $1$, so its class is $\delta_\xi(1)$ by @thm:shfc-torsors. Now part 1 gives the formula.
:::

::: solution exr:shfc-two-components

1. By @exr:shfc-disjoint $H^i(C, \mathbb{Z}) = H^i(C_1, \mathbb{Z}) \oplus H^i(C_2, \mathbb{Z})$. This is $\mathbb{Z}^2$ for $i = 0$ and $0$ for $i > 0$, since $C_1$ and $C_2$ are irreducible. For a map to one point $R^q$ is $H^q(C, -)$, and a point has no higher cohomology. So all five groups of the low corner are $0$.
2. The map $f$ is a closed immersion of spaces on each $C_a$. A set $f^{-1}(V)$ is the disjoint union of the $C_a \cap V$, so $R^qf_\ast$ is the sum of the higher direct images of the two inclusions. By @prop:shfc-direct-image they are $0$ for $q > 0$. By @cor:shfc-leray $H^1(X, f_\ast\underline{\mathbb{Z}}) = H^1(C, \mathbb{Z}) = 0$, and all five groups are $0$ again.

   The stalk of $f_\ast\underline{\mathbb{Z}}$ is $\mathbb{Z}^2$ at $P$ and $Q$ and $\mathbb{Z}$ at the other points. So $\mathcal{Q}$ is a sum of two skyscraper sheaves $\mathbb{Z}$ at $P$ and $Q$, where we use the difference $b - a$ of the two values. The global sections and the first groups are
$$ 0 \to \mathbb{Z} \to \mathbb{Z}^2 \xrightarrow{\ (a, b) \mapsto (b - a,\ b - a)\ } \mathbb{Z}^2 \to H^1(X, \mathbb{Z}) \to 0 . $$
   So $H^1(X, \mathbb{Z}) = \mathbb{Z}$.
:::

::: solution exr:shfc-affine-picard

1. On an affine scheme an invertible sheaf is $\widetilde{P}$ for an invertible module $P$, one that is locally free of rank $1$ (@thm:qcoh-affine, @prop:lbd-inverse).

   *Injective.* Let $P/IP \cong A/I$, and let $e \in P$ be a lift of a generator. Then $P = Ae + IP$. We insert this once more and get $P = Ae + I(Ae + IP) = Ae$, since $I^2 = 0$. So $A \to P$, $a \mapsto ae$, is onto. In the localization at a prime ideal $P$ is free of rank $1$, and the map is multiplication by an element that generates $A_{\mathfrak{p}}$, so by a unit. Hence $A \cong P$. The map of the Picard groups is a homomorphism, so it is injective.

   *Onto.* Let $\bar{P}$ be an invertible module over $\bar{A} = A/I$. It is finitely presented and locally free, so it is projective (@prop:flt-projective). By @thm:proj-idempotent it is the image $\bar{A}^n\bar{e}$ of an idempotent matrix $\bar{e} \in M_n(\bar{A})$. The matrices with entries in $I$ form an ideal of $M_n(A)$ with the square $0$. By @thm:jrad-lifting-idempotents there is an idempotent $e \in M_n(A)$ over $\bar{e}$. Let $P = A^ne$. It is finitely generated and projective, and $P/IP = \bar{P}$. Each prime ideal $\mathfrak{p}$ of $A$ contains $I$. The module $P_{\mathfrak{p}}$ is free of some rank $r$ (@prop:jrad-local-free), and modulo $I$ it has the rank $1$ over a nonzero ring. So $r = 1$. By @prop:flt-projective $P$ is locally free, and its rank is $1$ everywhere. So $\widetilde{P}$ is invertible, and it restricts to the given sheaf.
2. Let $B = R \oplus M$ with $(r, m)(r', m') = (rr', rm' + r'm)$, and let $I = M$. Then $I^2 = 0$ and $B/I = R$. In @eq:shfc-thickening-picard for $X = \operatorname{Spec} B$ the ideal sheaf $\mathcal{I}$ is $\widetilde{M}$ on the space $\operatorname{Spec} R$. A unit $r$ of $R$ lifts to the unit $(r, 0)$, so $H^1(X, \mathcal{I}) \to \operatorname{Pic} B$ is injective. Its image is the kernel of $\operatorname{Pic} B \to \operatorname{Pic} R$, and this is $0$ by part 1. So $H^1(\operatorname{Spec} R, \widetilde{M}) = 0$.
:::

::: solution exr:shfc-four-points

1. The stalk at a point $x$ is the group of the sections over the smallest open set around $x$. The open sets of $a$ and $b$ are single points, and those of $c$ and $d$ contain $a$ and $b$. So the restrictions are the four matrices, and there is no condition on them since no three points form a chain. The sets $U_c$ and $U_d$ cover $X$, they have no cohomology in positive degrees, and $U_c \cap U_d = \{a, b\}$ is discrete. By @thm:drvf-mayer-vietoris $H^0$ and $H^1$ are the kernel and the cokernel of
$$ F_c \oplus F_d \to F_a \oplus F_b , \qquad (u, v) \mapsto (r_{ca}u - r_{da}v,\ r_{cb}u - r_{db}v) , $$
   and $H^i = 0$ for $i \geq 2$. The kernel and the cokernel of a matrix have dimensions with the difference of the statement.
2. Let $m$ of the spaces $F_c$, $F_d$ and $l$ of the spaces $F_a$, $F_b$ be $\mathbb{F}_2$. There are $\binom{2}{m}\binom{2}{l}$ choices and $2^{ml}$ families of maps. The sum is $4 + 18 + 25 = 47$, for $m = 0$, $1$, $2$. The program uses no Mayer-Vietoris sequence. It takes the first step $0 \to \mathcal{F} \to \mathcal{C}^0(\mathcal{F}) \to \mathcal{Z}^1 \to 0$ of the Godement resolution. Then $H^i(X, \mathcal{F}) = H^{i-1}(X, \mathcal{Z}^1)$ for $i \geq 2$, and $H^1(X, \mathcal{F})$ is the cokernel of the map of global sections.

```go file=examples/G14/finitespace/finitespace.go region=cohomology
h := make([]int, top+1)
h[0] = s.Sections()
if top == 0 {
    return h
}
next := s.Next()
stalks := 0 // the dimension of the sections of C^0(F), the product of all stalks
for _, d := range s.Dim {
    stalks += d
}
shifted := next.Cohomology(top - 1)
h[1] = h[0] - stalks + shifted[0]
copy(h[2:], shifted[1:])
return h
```

   The stalk of $\mathcal{Z}^1$ at $x$ is the product of the $F_y$ over the $y \neq x$ in $U_x$, by $(v_y) \mapsto (v_y - r_{xy}v_x)$. The counts are:

| $\dim H^0$ | $\dim H^1 = 0$ | $\dim H^1 = 1$ | $\dim H^1 = 2$ |
| --- | --- | --- | --- |
| $0$ | $11$ | $8$ | $1$ |
| $1$ | $8$ | $13$ | $2$ |
| $2$ | $1$ | $2$ | $1$ |

   The entries add up to $47$. By hand: $\dim H^1 = 2$ needs $F_a = F_b = \mathbb{F}_2$ and all maps $0$. The spaces $F_c$ and $F_d$ are then free, and this gives $1$, $2$ and $1$ sheaves with $\dim H^0 = 0$, $1$ and $2$. This is the last column.
:::

::: solution exr:shfc-products

1. The restriction $\prod_a \mathcal{F}_a(X) \to \prod_a \mathcal{F}_a(U)$ is a product of surjective maps, so it is surjective.
2. Embed each $\mathcal{F}_a$ in a flasque sheaf $\mathcal{I}_a$ with the quotient $\mathcal{Q}_a$. By part 1 $\mathcal{I} = \prod_a \mathcal{I}_a$ is flasque. Let $\mathcal{Q} = \mathcal{I}/\mathcal{F}$. Let $\mathcal{T} = \mathcal{T}_q$ be an $\mathcal{F}$-torsor with lifts $g_i = (g_{i,a})_a$ of $q \in \mathcal{Q}(X)$ over a cover $(U_i)$, and let $q_a$ be the image of $q$ in $\mathcal{Q}_a(X)$. By naturality the image of $c(\mathcal{T})$ in $H^1(X, \mathcal{F}_a)$ is $\delta(q_a)$. This is the class of the torsor $\mathcal{T}_{q_a}$, which has the cocycle $(g_{j,a} - g_{i,a})$. So the map sends a cocycle to the family of its components.

   *Injective.* Let all $\mathcal{T}_{q_a}$ have global sections $y_a \in \mathcal{I}_a(X)$ over $q_a$. Then $g_i - (y_a)_a$ is a section of $\mathcal{I}$ over $U_i$ with all components in $\mathcal{F}_a$, so it lies in $\mathcal{F}(U_i)$. Hence $(y_a)_a$ is a lift of $q$, and $\mathcal{T}$ is trivial.

   *Image.* Connecting maps commute with the restriction to an open set $U$, so $c(\mathcal{T}|_U) = c(\mathcal{T})|_U$. If the classes come from $\mathcal{T}$, they are $0$ on each $U_i$ of a cover for $\mathcal{T}$. Conversely let the classes $\alpha_a$ be $0$ on each set of one cover. By @thm:shfc-torsors they are the classes of cocycles $c_a$ on this cover. The family $(c_a)_a$ is a cocycle of $\mathcal{F}$, and its torsor has the image $(\alpha_a)_a$.
3. Let $X$ be the union of a point $\infty$ and copies $X_n$ of the space with four points, for $n \in \mathbb{N}$. A subset $U$ is open if all $U \cap X_n$ are open and, in case $\infty \in U$, it contains $X_n$ for all large $n$. Each $X_n$ is open and closed. Let $\mathcal{F}_n$ be $\underline{\mathbb{Z}}$ on $X_n$ and $0$ elsewhere, and let $\alpha_n$ be a generator of $H^1(X, \mathcal{F}_n) = H^1(X_n, \mathbb{Z}) = \mathbb{Z}$. An open set around $\infty$ contains some $X_n$, and there $\alpha_n$ is not $0$. So no cover kills all $\alpha_n$, and $(\alpha_n)$ is not in the image.

   Let $\mathcal{I}_n = \mathcal{C}^0(\mathcal{F}_n)$ and $\mathcal{Q}_n = \mathcal{I}_n/\mathcal{F}_n$. The product $\prod_n \mathcal{I}_n$ is flasque by part 1. If the product of the sequences $0 \to \mathcal{F}_n \to \mathcal{I}_n \to \mathcal{Q}_n \to 0$ were exact, it would give $H^1(X, \prod_n \mathcal{F}_n)$ as the product of the groups $H^1(X, \mathcal{F}_n)$, and the map would be onto. So this product of sequences is not exact. On each $X_m$ only one factor is nonzero, so the fault is at the stalk of $\infty$, where $\prod_n \mathcal{I}_n \to \prod_n \mathcal{Q}_n$ is not onto.
:::

::: solution exr:shfc-chain
*Dimension.* In a finite space a closed set is the finite union of the closures of its points. So an irreducible closed set is the closure of a point. A point $y$ lies in the closure of $x$ when $x$ is in the smallest open set around $y$. So the closure of $a_m$ is $a_m$ with all $a_l$, $b_l$ for $l > m$, and the same holds for $b_m$. In a strict chain of closures the index $m$ changes at each step. So a chain has at most $n + 1$ members, and the closures of $a_n, a_{n-1}, \dots, a_0$ are such a chain. The dimension is $n$.

*Cohomology.* The open sets $U$ of $a_n$ and $V$ of $b_n$ cover $S_n$, and $U \cap V = S_{n-1}$. In $U$ the point $a_n$ has only the neighborhood $U$, so $U$ and $V$ have no cohomology in positive degrees, and $H^0 = \mathbb{Z}$. The space $S_1$ is the circle with four points of @ex:drvf-finite-circle, where $H^0$ and $H^1$ are $\mathbb{Z}$ and the others are $0$. Let $n \geq 2$, and assume the claim for $S_{n-1}$. The Mayer-Vietoris sequence starts with
$$ 0 \to H^0(S_n, \mathbb{Z}) \to \mathbb{Z}^2 \xrightarrow{\ (a, b) \mapsto a - b\ } \mathbb{Z} \to H^1(S_n, \mathbb{Z}) \to 0 . $$
So $H^0(S_n, \mathbb{Z}) = \mathbb{Z}$ and $H^1(S_n, \mathbb{Z}) = 0$. For $i \geq 2$ it gives $H^i(S_n, \mathbb{Z}) \cong H^{i-1}(S_{n-1}, \mathbb{Z})$. This is $\mathbb{Z}$ for $i = n$ and $0$ for the other $i \geq 2$. So for each $n \geq 1$ the bound of @thm:shfc-vanishing is reached by a constant sheaf on a space with $2n + 2$ points.
:::

::: solution exr:shfc-injective-dimension
This exercise is ours. A closed subset of $X$ is $X$ or a finite set of closed points. So a nonempty open set $W$ together with one closed point $x$ is open again. We use this gluing: a germ $\mu \in \mathcal{M}_x$ and a section $m \in \mathcal{M}(W)$ with $x \notin W$ and the same germ at $\eta$ give a section over $W \cup \{x\}$. Indeed a section $\tilde{\mu}$ near $x$ represents $\mu$, and it agrees with $m$ on some nonempty open set $W'' \subseteq W$. Then $\tilde{\mu}$ on $W'' \cup \{x\}$ and $m$ on $W$ agree on the intersection $W''$.

1. *One generator.* Let $V$ be open and nonempty, $\mathcal{J} \subseteq j_!\mathcal{O}_V$ a submodule and $\varphi : \mathcal{J} \to \mathcal{M}$. All sheaves here have the stalk $0$ outside $V$ or are only needed on $V$ (@exr:shfc-adjoint). So we may take $V = X$ and $\mathcal{J} \subseteq \mathcal{O}_X$. Here the new $X$ has $\eta$ and some of the old closed points. It may have none, and then $W = X$ below. We look for $\mu \in \mathcal{M}(X)$ with $\varphi(a) = a\mu$ for all sections $a$ of $\mathcal{J}$.

   The stalk $\mathcal{J}_\eta$ is a subspace of $K$. If it is $0$, then $\mathcal{J} = 0$, since $\mathcal{O}_x \to K$ is injective. Then $\mu = 0$ works. Let $\mathcal{J}_\eta = K$. Then $\mathcal{J}$ has a nonzero section over some open set, and this section is a unit on a smaller nonempty open set $W$. So $\mathcal{J}|_W = \mathcal{O}_W$, and we put $m = \varphi(1) \in \mathcal{M}(W)$. Let $x$ be one of the finitely many points outside $W$. The stalk $\mathcal{J}_x$ is $0$ or $(t_x^n)$ for some $n \geq 0$. Choose $\mu' \in \mathcal{M}_x$ with the image $m_\eta$ in $\mathcal{M}_\eta$. If $\mathcal{J}_x = 0$, put $\mu_x = \mu'$. If $\mathcal{J}_x = (t_x^n)$, then $t_x^n\mu' - \varphi_x(t_x^n)$ has the image $t_x^nm_\eta - \varphi_\eta(t_x^n) = 0$. So it lies in the divisible kernel, and it is $t_x^n\nu$ with $\nu$ in the kernel. Put $\mu_x = \mu' - \nu$. Then $t_x^n\mu_x = \varphi_x(t_x^n)$. By the gluing above $m$ and the $\mu_x$ give a section $\mu \in \mathcal{M}(X)$, and $a\mu = \varphi(a)$ holds in all stalks.

   *All modules.* Let $\mathcal{A} \subseteq \mathcal{B}$ and $\psi : \mathcal{A} \to \mathcal{M}$. By Zorn's lemma there is a maximal extension $\psi' : \mathcal{A}' \to \mathcal{M}$ with $\mathcal{A} \subseteq \mathcal{A}' \subseteq \mathcal{B}$. If $\mathcal{A}' \neq \mathcal{B}$, there is a section $s \in \mathcal{B}(V)$ that is not in $\mathcal{A}'(V)$. It gives $\sigma : j_!\mathcal{O}_V \to \mathcal{B}$. Let $\mathcal{J} = \sigma^{-1}(\mathcal{A}')$. Extend $\psi'\sigma : \mathcal{J} \to \mathcal{M}$ to $\rho$ on $j_!\mathcal{O}_V$. Then $\sigma(v) + a \mapsto \rho(v) + \psi'(a)$ is well defined on $\sigma(j_!\mathcal{O}_V) + \mathcal{A}'$, and it extends $\psi'$. This contradicts the choice of $\psi'$. So $\mathcal{M}$ is injective.
2. Let $\mathcal{M}$ be injective. It is flasque (@lem:shfc-injective-flasque). A germ at $\eta$ comes from a section over an open set, this section extends to $X$, and so the germ comes from $\mathcal{M}_x$. Now let $U = X \setminus \{x\}$ with the inclusion $j$. By @eq:shfc-open-closed the quotient $\mathcal{O}_X/j_!\mathcal{O}_U$ is the skyscraper sheaf $x_\ast\mathcal{O}_x$. A morphism from it to $\mathcal{M}$ is a section $\mu \in \mathcal{M}(X)$ with $\mu|_U = 0$. By the gluing with $m = 0$ these sections correspond to the germs $\mu_x$ in the kernel $\mathcal{N}_x$ of $\mathcal{M}_x \to \mathcal{M}_\eta$. Multiplication by $t_x$ is a monomorphism $x_\ast\mathcal{O}_x \to x_\ast\mathcal{O}_x$. As $\mathcal{M}$ is injective, multiplication by $t_x$ on $\mathcal{N}_x$ is onto. Every nonzero element of $\mathcal{O}_x$ is a unit times a power of $t_x$. So $\mathcal{N}_x$ is divisible.
3. Let $\mathcal{M}$ be injective, $\mathcal{M}' \subseteq \mathcal{M}$ and $\mathcal{Q} = \mathcal{M}/\mathcal{M}'$. The map $\mathcal{Q}_x \to \mathcal{Q}_\eta$ is onto since $\mathcal{M}_x \to \mathcal{M}_\eta \to \mathcal{Q}_\eta$ is. Its kernel consists of the classes of the $m \in \mathcal{M}_x$ with $m_\eta \in \mathcal{M}'_\eta$.

   First, $\mathcal{M}_x$ is divisible. For $m \in \mathcal{M}_x$ choose $m'' \in \mathcal{M}_x$ with the image $m_\eta/t_x$ in the $K$-vector space $\mathcal{M}_\eta$. Then $t_xm'' - m$ lies in the kernel $\mathcal{N}_x$, and it is $t_x\nu$ with $\nu \in \mathcal{N}_x$. So $m = t_x(m'' - \nu)$. Now let $m_\eta \in \mathcal{M}'_\eta$ and $m = t_xm'$. Then $m'_\eta = m_\eta/t_x$ lies in $\mathcal{M}'_\eta$, since this is a $K$-vector space. So the class of $m'$ is in the kernel of $\mathcal{Q}_x \to \mathcal{Q}_\eta$, and the kernel is divisible. By part 1 $\mathcal{Q}$ is injective. For a module $\mathcal{F}$ embed $\mathcal{F}$ in an injective module $\mathcal{M}$. The resolution $0 \to \mathcal{F} \to \mathcal{M} \to \mathcal{M}/\mathcal{F} \to 0$ has the length $1$.
4. Let $R_o$ be the local ring at $o$, and $\mathcal{G}$ the sheaf of $R/xR$. We compute $\operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{G}, o_\ast k)$. Let $k \to E^\bullet$ be an injective resolution of $R_o$-modules. The functor $o_\ast$ is exact, since $o$ is a closed point, and it sends injective modules to injective sheaves of modules (see the proof of @thm:shfc-injectives). So $o_\ast E^\bullet$ is an injective resolution of $o_\ast k$. By @eq:shfc-skyscraper-adjoint $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{G}, o_\ast E^n) = \operatorname{Hom}_{R_o}(\mathcal{G}_o, E^n)$. Hence
$$ \operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{G}, o_\ast k) = \operatorname{Ext}^i_{R_o}(R_o/xR_o, k) . $$
   In $R = k[x, y]/(xy)$ the elements that $x$ kills are the multiples of $y$, and the elements that $y$ kills are the multiples of $x$. So $\cdots \xrightarrow{x} R_o \xrightarrow{y} R_o \xrightarrow{x} R_o$ is a free resolution of $R_o/xR_o$. On $\operatorname{Hom}(R_o, k) = k$ both $x$ and $y$ act as $0$. So all these groups are $k$, for every $i \geq 0$. With an injective resolution of $o_\ast k$ of length $n$ the groups would be $0$ for $i > n$. So there is none.
:::

::: solution exr:shfc-lean
```lean
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.PUnit
import Mathlib.Logic.Equiv.Defs

/-- A sheaf of abelian groups on the space with the points `η` and `s`. -/
structure TwoSheaf where
  S : Type
  E : Type
  [groupS : AddCommGroup S]
  [groupE : AddCommGroup E]
  res : S →+ E

attribute [instance] TwoSheaf.groupS TwoSheaf.groupE

/-- A morphism: two homomorphisms that commute with the restriction. -/
structure TwoSheaf.Hom (F G : TwoSheaf) where
  onS : F.S →+ G.S
  onE : F.E →+ G.E
  comm : ∀ x, onE (F.res x) = G.res (onS x)

/-- The extension by zero of a group `A` at the open point. -/
def extendByZero (A : Type) [AddCommGroup A] : TwoSheaf where
  S := PUnit
  E := A
  res := 0

theorem extendByZero_sections (A : Type) [AddCommGroup A] (x : (extendByZero A).S) :
    x = 0 := rfl

/-- Morphisms from the extension by zero are homomorphisms at the open point. -/
def extendByZeroEquiv (A : Type) [AddCommGroup A] (G : TwoSheaf) :
    TwoSheaf.Hom (extendByZero A) G ≃ (A →+ G.E) where
  toFun φ := φ.onE
  invFun u := ⟨0, u, fun _ => by
    change u 0 = G.res 0
    rw [map_zero, map_zero]⟩
  left_inv φ := by
    obtain ⟨a, b, h⟩ := φ
    have ha : a = 0 := by
      ext x
      exact map_zero a
    subst ha
    rfl
  right_inv _ := rfl
```

On paper: the only open set that contains $s$ is the whole space, so the extension by zero has the sections $0$ over the whole space and $A$ over $\{\eta\}$. A morphism $\varphi$ to $\mathcal{G}$ is a pair of homomorphisms $0 \to \mathcal{G}(X)$ and $u : A \to \mathcal{G}(\{\eta\})$. The first one is zero. The square with the restrictions commutes for each $u$, since both ways send $0$ to $0$. So $\varphi \mapsto u$ is a bijection. In the program `left_inv` says that $\varphi$ is determined by $u$, and the field `comm` of the inverse is the commuting square.
:::
