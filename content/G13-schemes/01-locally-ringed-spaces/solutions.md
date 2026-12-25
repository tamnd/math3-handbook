---
title: Solutions
---

## Check yourself

::: answer chk:lrs-opening
1. The ring is $k[x]/(x^3)$, with the basis $1, x, x^2$, so the dimension is $3$. It remembers the coefficients of $1$, $x$ and $x^2$ in $p$. The first two are $p(0)$ and $p'(0)$, and the third one is $p''(0)/2$ if $1 + 1 \ne 0$.
2. The class of $(1 + x)/2$.
3. The ring is $\mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt{2})$. A homomorphism to $\mathbb{Q}$ would send $x$ to a rational number with the square $2$. So there is none.
:::

::: answer chk:lrs-basis
1. In the proof of the sheaf condition, $t_V$ and $t_{V'}$ are compared on $V \cap V'$, which must be in $\mathcal{B}$. In the construction of $\varphi_W$, the sections $\alpha_U(s_U)$ are compared on intersections of members of $\mathcal{B}$. The definition of a sheaf on a basis uses it too, when it speaks about $s_i|_{U_i \cap U_j}$.
2. $W$ is the union of the disjoint intervals $(n, n + 1)$ for $n \in \mathbb{Z}$. So $\mathcal{F}(W)$ is the group $\prod_{n \in \mathbb{Z}} \mathbb{Z}$ of all families of integers, also of those with infinitely many entries that are not $0$.
3. For the isomorphisms. The sets $X$ and $\{\eta\}$ are connected, so $\underline{A}$ has the value $A$ on both, with the identity as restriction. If $R \to K$ is an isomorphism, then the sheaf is isomorphic to $\underline{R}$.
4. Yes. If $1 = 0$ in $\mathcal{F}(X)$, then $1 = 0$ in $\mathcal{F}(U)$ for all $U$, since restriction sends $1$ to $1$ and $0$ to $0$. So $\mathcal{F}$ is the zero sheaf, and all stalks are $0$.
:::

::: answer chk:lrs-gluing
1. None, since the triple overlap is empty. Let the signs be $\varepsilon_{12}$, $\varepsilon_{23}$ and $\varepsilon_{31}$. A global section is a triple of integers with $m_2 = \varepsilon_{12} m_1$, $m_3 = \varepsilon_{23} m_2$ and $m_1 = \varepsilon_{31} m_3$. If the product of the signs is $-1$, then $m_1 = -m_1$, and only $0$ is a global section. If the product is $1$, there is a global section with entries $\pm 1$, and multiplication with it is an isomorphism from $\underline{\mathbb{Z}}$. So the sheaf is isomorphic to $\underline{\mathbb{Z}}$ exactly when the product of the signs is $1$.
2. Pairs $(m, n) \in k^2$ with $n = m$ and $n = -m$, so $2m = 0$. Since $1 + 1 \ne 0$, only $0$ is left.
3. $\{0\}$. The germ of $s$ at $0$ is $1$, and the stalks at the other points are $0$.
:::

::: answer chk:lrs-images
1. The stalk of $j^{-1}\mathcal{F}$ at $x \in U$ is $\mathcal{F}_x$. For small intervals $V$ around $0$ the set $V \setminus \{0\}$ has two components, so the stalk of $j_\ast\underline{\mathbb{Z}}$ at $0$ is $\mathbb{Z}^2$.
2. $f_\ast\mathcal{F}(V)$ is $\Gamma(X, \mathcal{F})$ if $y \in V$, and it is $\mathcal{F}(\varnothing) = 0$ otherwise. So $f_\ast\mathcal{F}$ is the skyscraper sheaf at $y$ with the group $\Gamma(X, \mathcal{F})$.
3. For the inclusion $j$ of $\{\eta\}$ the stalk of $j_\ast A$ at $s$ is $A$, although $s$ is not in the image. The proof used that the complement of the image is open. For the inclusion of $\mathbb{C} \setminus \{0\}$ in $\mathbb{C}$ the exactness fails too: the function $z$ has no logarithm on $V \setminus \{0\}$ for any open $V$ around $0$.
:::

::: answer chk:lrs-ringed
1. The morphisms $(\{\ast\}, \mathbb{Z}) \to (\{\ast\}, \mathbb{Q})$ are the ring homomorphisms $\mathbb{Q} \to \mathbb{Z}$. There is none, since $2$ is a unit in $\mathbb{Q}$ and not in $\mathbb{Z}$. In the other direction there is exactly one, the inclusion $\mathbb{Z} \to \mathbb{Q}$.
2. The set $\{x\}$ is the smallest open set around $x$, so the stalk is $\mathcal{O}_X(\{x\}) = k$.
3. The identity and the complex conjugation on $(\{\ast\}, \mathbb{C})$, as in @rem:lrs-linear.
:::

::: answer chk:lrs-local
1. Those with $\mathbb{Z}/8$ and $k[\varepsilon]$, with the maximal ideals $(2)$ and $(\varepsilon)$. The ring $\mathbb{Z}$ has infinitely many maximal ideals, $\mathbb{Z}/6$ has two, and the zero ring has none.
2. Both are local. The only non-unit of $k$ is $0$, and it goes to $0$. The non-units $b\varepsilon$ of $k[\varepsilon]$ go to $0$ in $k$.
3. Yes. The homomorphism $R \to R/\mathfrak{m}_R$ sends $\mathfrak{m}_R$ to $0$, which is the maximal ideal of the field.
:::

::: answer chk:lrs-open
1. In the step about the topology. The set $\varphi_{ij}(V \cap U_{ij})$ is open in $U_{ji}$, and we need that it is open in $X_j$. Without this, $\psi_i(X_i)$ need not be open in $X$.
2. It is the kernel of $\Gamma(X_1, \mathcal{O}_{X_1}) \times \Gamma(X_2, \mathcal{O}_{X_2}) \to \Gamma(U_{12}, \mathcal{O}_{X_1})$, $(a, b) \mapsto a|_{U_{12}} - \varphi_{12}^\flat(b|_{U_{21}})$.
3. From $\varphi_{13} = \varphi_{23} \circ \varphi_{12}$ we get $\varphi_{13}^\flat = \varphi_{12}^\flat \circ \varphi_{23}^\flat$. This is the conjugation applied twice, so it is the identity.
:::

::: answer chk:lrs-values
1. At $\eta$ the values are $7/4$ and $10$ in $\mathbb{Q}$. At $s$ we compute in $\mathbb{F}_5$, where $4 \cdot 4 = 16 = 1$. So $f(s) = 7 \cdot 4 = 28 = 3$ and $g(s) = 0$. Hence $X_f = X$ and $X_g = \{\eta\}$.
2. The space has one local ring $A$. If $f$ is a unit of $A$, then $X_f = X$. If $f \in \mathfrak{m}_A$, then $X_f = \varnothing$.
3. The space has three components, and each open and closed subset is a union of some of them. So there are $2^3 = 8$ idempotents.
4. Each germ $e_x$ is $0$ or $1$, and $0 \ne 1$ in the stalk. So $e_x \ne 0$ exactly when $e_x = 1$, that is, when $x \in X_e$.
:::

::: answer chk:lrs-computing
1. For $U_a$ there are $3$ columns, for $a$, $c$ and $d$, and $2$ rows. For $\{c, d\}$ there are $2$ columns and no row, so the kernel is everything and has the dimension $2$.
2. Let the points be $x$, $y$ and $z$ with $U_x = \{x, y, z\}$, $U_y = \{y, z\}$ and $U_z = \{z\}$. Let all $V$ be $\mathbb{F}_p$, with $r_{xy} = r_{yz} = 1$ and $r_{xz} = 0$. The equations for $U_x$ are $s_y = s_x$, $s_z = s_y$ and $s_z = 0$, so the kernel is $0$ and not $V_x$. No sheaf has these values $V_x$ and these restriction maps.
3. Let $V_s = \mathbb{F}_3$ and $V_\eta = 0$. The section $1$ has the germ $1$ at $s$ and $0$ at $\eta$. A support is closed (@prop:lrs-support), and $\{\eta\}$ is not closed. So the answer to the last question is no.
:::

## Exercises

::: solution exr:lrs-skyscraper
By @ex:lrs-two-point such a sheaf is one homomorphism from the sections over $X$ to the sections over $\{\eta\}$, and these two groups are the stalks at $s$ and at $\eta$. All sections over $\varnothing$ are $0$.

The set $X$ contains $s$, and $\{\eta\}$ does not. So $s_\ast A$ is the homomorphism $A \to 0$. Both sets contain $\eta$, so $\eta_\ast A$ is the identity $A \to A$.

The constant sheaf $\underline{A}$ has the locally constant functions as sections. Both $X$ and $\{\eta\}$ are connected, so its values are $A$ and $A$ with the identity. This is $\eta_\ast A$. The sheaf $s_\ast A$ is not constant, since its stalks $A$ and $0$ are not isomorphic.
:::

::: solution exr:lrs-double-point
Let $B = k[x]/(x^n)$, and write $x$ for the class of $x$. A prime ideal of $B$ contains $0 = x^n$, so it contains $x$. The ideal $(x)$ is maximal, since $B/(x) \cong k$. So a prime ideal contains $(x)$, and it is equal to $(x)$. Conversely $(x)$ is maximal and so prime.

*Units.* Let $g = c + xh$ with $c \in k$. If $c = 0$, then $g \in (x)$ is not a unit. If $c \ne 0$, then $g = c(1 - u)$ with $u = -c^{-1}xh$ and $u^n = 0$. So $1 - u$ has the inverse $1 + u + \dots + u^{n - 1}$, and $g$ is a unit. The units are the elements with constant term different from $0$.

*Ideals.* Each $g \ne 0$ is $x^m u$ with $0 \le m < n$ and a unit $u$: take out the lowest power of $x$. So a nonzero ideal contains $x^m$ for the smallest $m$ that occurs in its elements, and it is $(x^m)$. With $0 = (x^n)$ we have the ideals $(x^m)$ for $0 \le m \le n$. They are different, since $B/(x^m) = k[x]/(x^m)$ has the dimension $m$ over $k$.
:::

::: solution exr:lrs-support
1. A global section is a family $(a_1, a_2, 0)$ with $a_1, a_2 \in k$, and the condition on the restrictions to $\{\eta\}$ says $0 = 0$. So $\Gamma(X, \mathcal{F}) = k^2$. The section $(1, 0)$ has the germs $1$ at $s_1$, $0$ at $s_2$ and $0$ at $\eta$. Its support is $\{s_1\}$, which is a closed set.
2. The space $X$ is connected, since each nonempty open set contains $\eta$, and so two nonempty open sets are never disjoint. So a global section is one constant $a \in k$. For $a = 0$ the support is $\varnothing$, and for $a \ne 0$ it is $X$. No other set occurs, although $\{s_1\}$ is closed.
:::

::: solution exr:lrs-one-point
By @ex:lrs-ringed and @ex:lrs-map-from-point the ringed spaces with one point are the pairs $(\{\ast\}, A)$ with a ring $A$, and the morphisms $(\{\ast\}, A) \to (\{\ast\}, B)$ are the ring homomorphisms $B \to A$.

The stalk is $A$. So the space is locally ringed exactly when $A$ is a local ring, and a morphism between two such spaces is a morphism of locally ringed spaces exactly when $B \to A$ is a local homomorphism.

For a prime number $p$ let $A = \mathbb{Q}$ and $B = \mathbb{Z}_{(p)}$. Both rings are local. The inclusion $\mathbb{Z}_{(p)} \to \mathbb{Q}$ sends the non-unit $p$ to a unit. So it gives a morphism of ringed spaces $(\{\ast\}, \mathbb{Q}) \to (\{\ast\}, \mathbb{Z}_{(p)})$ that is not a morphism of locally ringed spaces.
:::

::: solution exr:lrs-basis-morphisms
1. Let $W$ be open and $s \in \mathcal{F}(W)$. For $U \in \mathcal{B}$ with $U \subseteq W$ put $t_U = \varphi_U(s|_U) \in \mathcal{G}(U)$. If $U' \subseteq U$ is another member of $\mathcal{B}$, then $t_U|_{U'} = t_{U'}$. For any two members $U_1, U_2 \subseteq W$ the set $U_1 \cap U_2$ is covered by members $U'$ of $\mathcal{B}$, and there $t_{U_1}|_{U'} = t_{U'} = t_{U_2}|_{U'}$. Since $\mathcal{G}$ is a sheaf, $t_{U_1}$ and $t_{U_2}$ agree on $U_1 \cap U_2$. So the $t_U$ glue to exactly one section $\varphi_W(s) \in \mathcal{G}(W)$. For $W \in \mathcal{B}$ this section is the old $\varphi_W(s)$, since that one restricts to all $t_U$. A morphism with the given maps on $\mathcal{B}$ must send $s$ to a section with the restrictions $t_U$, so $\varphi$ is unique. The maps $\varphi_W$ are homomorphisms and commute with restrictions, since these equations can be tested on the members of $\mathcal{B}$.
2. The inverse maps $\varphi_U^{-1}$ commute with restrictions. By part 1 they give a morphism $\psi : \mathcal{G} \to \mathcal{F}$. The composites $\psi \circ \varphi$ and $\varphi \circ \psi$ are the identity on each member of $\mathcal{B}$, so by the uniqueness in part 1 they are the identities.
3. Let $\varphi$ be the identity of $\mathbb{Z}$ on $U_{s_1}$ and on $U_{s_2}$, and let it be $(m, n) \mapsto m + n$ on $\{\eta\}$. It commutes with the restrictions, since $(m, 0)$ and $(0, m)$ both go to $m$, and the restriction maps of $\underline{\mathbb{Z}}$ are identities. All three maps are onto. A global section of $\mathcal{F}$ is a pair $(m_1, m_2)$ with $(m_1, 0) = (0, m_2)$, so $\Gamma(X, \mathcal{F}) = 0$. But $\Gamma(X, \mathcal{G}) = \mathbb{Z}$, so $\varphi_X$ is not onto.
:::

::: solution exr:lrs-basis-stalks
1. By the construction in @thm:lrs-basis an element of $\mathcal{F}'(W)$ is a family $(s_U)$ with $s_U \in P(U)$ for the $U \in \mathcal{B}$ inside $W$ that fits together. Put $\theta_W(s) = (s|_U)_U$ for $s \in P(W)$. This commutes with restrictions. For $W \in \mathcal{B}$ it is the bijection $\iota_W$. The stalk of $P$ at $x$ is the colimit of $P(W)$ over all open $W$ around $x$. Each $W$ contains a member of $\mathcal{B}$ around $x$, so these members have the same colimit. The same holds for $\mathcal{F}'$. As $\theta$ is bijective on the members of $\mathcal{B}$, it is bijective on the stalks.
2. Let $\varphi : P \to \mathcal{G}$ be a morphism to a sheaf. Its maps on the members of $\mathcal{B}$ commute with restrictions. By part 3 of @thm:lrs-basis there is exactly one $\psi : \mathcal{F}' \to \mathcal{G}$ with $\psi_U \circ \theta_U = \varphi_U$ for all $U \in \mathcal{B}$. For an arbitrary open $W$ and $s \in P(W)$, the sections $\psi_W(\theta_W(s))$ and $\varphi_W(s)$ of $\mathcal{G}$ have the same restrictions to all $U \in \mathcal{B}$ inside $W$. So they are equal, and $\psi \circ \theta = \varphi$. This $\psi$ is the only one, since the equation on the members of $\mathcal{B}$ determines it. This is the property in @def:shv-sheafification.
3. On the basis of the bounded open intervals and $\varnothing$, the presheaf $P$ is the sheaf of @ex:lrs-interval-basis. The constant sheaf $\underline{A}$ has the same values on this basis, since intervals are connected. So by the uniqueness in @thm:lrs-basis the sheafification of $P$ is $\underline{A}$.
:::

::: solution exr:lrs-direct-products
1. Let $U = \bigcup_a U_a$, and let sections $s^a = (s^a_i)_i$ over $U_a$ agree on overlaps. Then for each $i$ the entries $s^a_i$ agree on overlaps and glue to exactly one $s_i \in \mathcal{F}_i(U)$. So the $s^a$ glue to exactly one section $(s_i)_i$. For the direct image both sides have the sections $\prod_i \mathcal{F}_i(f^{-1}(V))$ over $V$, with the same restriction maps.
2. The homomorphism $\bigl( \prod_{i = 1}^{n} \mathcal{F}_i \bigr)_x \to \prod_{i = 1}^{n} (\mathcal{F}_i)_x$ sends the germ of $(s_i)$ to the family of the germs of the $s_i$. It is onto: given germs of sections $s_i$ over sets $W_i$, restrict all of them to $W = W_1 \cap \dots \cap W_n$. It is injective: if the germ of $s_i$ is $0$ for each $i$, then $s_i = 0$ on some open set $W_i$ around $x$, and all $s_i$ are $0$ on the open set $W_1 \cap \dots \cap W_n$.
3. Let $s_i(x) = \max(0, \lvert x \rvert - 1/i)$. Then $s_i = 0$ on $(-1/i, 1/i)$, so its germ at $0$ is $0$. If the germ of $(s_i)_i$ were $0$, then all $s_i$ would be $0$ on one interval $(-r, r)$. But $s_i(r/2) \ne 0$ when $1/i < r/2$.
:::

::: solution exr:lrs-smooth
1. $C^\infty$ is a sheaf of rings, because having derivatives of all orders is a local property. If $h$ has derivatives of all orders and no zero near $a$, then so has $1/h$. So the argument of @ex:lrs-continuous works without change: the non-units of the stalk at $a$ are the kernel of $h_a \mapsto h(a)$, the stalk is a local ring, and the residue field is $\mathbb{R}$.
2. The inclusions are ring homomorphisms and commute with restrictions. The value of the pullback of $h$ at $x$ is $h(x)$. So a function with the value $0$ pulls back to one with the value $0$, and by @prop:lrs-vanish the morphism is one of locally ringed spaces.
3. An isomorphism, in either direction, would give a ring isomorphism between a stalk $\mathcal{C}_{\mathbb{R}, x}$ and a stalk $C^\infty_a$. In $\mathcal{C}_{\mathbb{R}, x}$ each germ is a cube, since the real cube root of a continuous function is continuous. In $C^\infty_a$ the germ of $t - a$ is not a cube. Indeed let $t - a = g(t)^3$ near $a$, where $g$ has a derivative. Then $g(a) = 0$, and the derivative of $g^3$ at $a$ is $3 g(a)^2 g'(a) = 0$. But the derivative of $t - a$ is $1$. So the two rings are not isomorphic.
:::

::: solution exr:lrs-local-compose
1. $\psi(\varphi(\mathfrak{m}_A)) \subseteq \psi(\mathfrak{m}_B) \subseteq \mathfrak{m}_C$.
2. Let $a \in A$ be such that $\varphi(a)$ is a unit. Then $\psi(\varphi(a))$ is a unit, and since $\psi \circ \varphi$ is local, $a$ is a unit (@lem:lrs-local-hom). So $\varphi$ is local. For the example take the inclusions $k \to k[t]_{(t)} \to k(t)$. The composite is a homomorphism of fields, so it is local. The second one is not local, since $t$ is not a unit in $k[t]_{(t)}$, and it is a unit in $k(t)$.
3. Let $\varphi$ be onto, and let $\varphi(a)$ be a unit. There is $c \in A$ with $\varphi(a)\varphi(c) = 1$, so $1 - ac \in \ker \varphi$. The kernel is not $A$, since $B \ne 0$, so it is contained in $\mathfrak{m}_A$. If $a \in \mathfrak{m}_A$, then also $ac \in \mathfrak{m}_A$ and $1 \in \mathfrak{m}_A$, a contradiction. So $a$ is a unit.
:::

::: solution exr:lrs-functions
*Part 1.* The restriction maps are restrictions of functions. Let $U = \bigcup_i U_i$, and let $h_i \in \mathcal{O}_X(U_i)$ agree on overlaps. There is exactly one function $h : U \to k$ with $h|_{U_i} = h_i$, and it is regular by the second condition of @def:vspc-space. Over $\varnothing$ there is one function. So $\mathcal{O}_X$ is a sheaf of rings.

*The rule is defined.* Let $\varphi : X \to Y$ be a morphism of spaces with functions. For $h \in \mathcal{O}_Y(V)$ the function $h \circ \varphi$ is regular on $\varphi^{-1}(V)$. The map $h \mapsto h \circ \varphi$ is a homomorphism of rings and $k$-linear, and it commutes with restrictions. So $(\varphi, \varphi^*)$ is a morphism of ringed spaces of the required kind. The rule is injective, since the pair contains $\varphi$.

*The rule is onto.* Let $(f, f^\flat)$ be a morphism of ringed spaces with $k$-linear homomorphisms. Let $h \in \mathcal{O}_Y(V)$ and $x \in f^{-1}(V)$, and put $c = f^\flat(h)(x) \in k$. The function $g = h - c$ is in $\mathcal{O}_Y(V)$. By linearity $f^\flat(c) = c \, f^\flat(1) = c$, so $f^\flat(g) = f^\flat(h) - c$ has the value $0$ at $x$.

Suppose that $g(f(x)) \ne 0$. By the third condition of @def:vspc-space, the set $V' = D(g)$ is open, it contains $f(x)$, and $1/g \in \mathcal{O}_Y(V')$. On $f^{-1}(V')$ we have $f^\flat(g) \cdot f^\flat(1/g) = f^\flat(1) = 1$. At the point $x$ this says $0 = 1$ in $k$, a contradiction. So $g(f(x)) = 0$, and $h(f(x)) = c = f^\flat(h)(x)$.

This holds for all $x \in f^{-1}(V)$, so $f^\flat(h) = h \circ f$. In particular $h \circ f$ is regular for each regular $h$, so $f$ is a morphism of spaces with functions, and $f^\flat = f^*$. Linearity was used for the constant $c$, and the third condition for the unit $g$.
:::

::: solution exr:lrs-monodromy
*A remark on constant sheaves.* Let $I$ be a connected space and $V$, $V'$ vector spaces. A morphism $\underline{V} \to \underline{V'}$ on $I$ is given by one linear map $V \to V'$. Indeed it is determined by its map on $\Gamma(I, \underline{V}) = V$, since each section is locally the restriction of a constant.

1. *Two pieces.* Let an interval $I$ be the union of two intervals $I_1$ and $I_2$ that are open in $I$ and whose intersection is a nonempty interval. Let $\mathcal{G}$ be constant on both, with isomorphisms $\psi_i : \underline{V_i} \to \mathcal{G}|_{I_i}$. On $I_1 \cap I_2$ the isomorphism $\psi_2^{-1} \circ \psi_1$ is given by one linear bijection $A : V_1 \to V_2$. Replace $\psi_2$ by $\psi_2 \circ A$. Then $\psi_1$ and $\psi_2$ agree on $I_1 \cap I_2$, and by @lem:lrs-glue-maps they glue to an isomorphism $\underline{V_1} \to \mathcal{G}$. So $\mathcal{G}$ is constant on $I$.

   Now let $S$ be the set of the $t \in (0, 1]$ for which $\mathcal{G}$ is constant on $[0, t)$. It is not empty, since $\mathcal{G}$ is constant near $0$. Let $t_0 = \sup S$. There is an interval $J$ around $t_0$, open in $[0, 1]$, on which $\mathcal{G}$ is constant. There is $t \in S$ that is greater than the left end of $J$ and in $J$. By the first step $\mathcal{G}$ is constant on $[0, t) \cup J$. If $t_0 < 1$, then this set contains $[0, t')$ for some $t' > t_0$, against the choice of $t_0$. So $t_0 = 1$, and $[0, t) \cup J = [0, 1]$. For a constant sheaf on a connected space, a global section is one vector, and its germ at $t$ is the same vector.
2. By part 1 the map from $\Gamma([0, 1], \mathcal{G})$ to each stalk is bijective, so $T$ is defined and bijective. Let $\theta : \underline{V} \to \mathcal{G}$ be the isomorphism that sends $v \in V$ to the global section with the germ $v$ at $0$. On the stalks at $0$ and $1$ it is $\theta_0 = \mathrm{id}$ and $\theta_1 = T$.

   A section $s \in \mathcal{F}(W)$ gives a section of $\mathcal{G}$ over $p^{-1}(W)$ with the germ $s_{p(t)}$ at $t$. Let $v : p^{-1}(W) \to V$ be the locally constant map that corresponds to it under $\theta$. If $o \in W$, then $s_o = \theta_0(v(0)) = v(0)$ and $s_o = \theta_1(v(1)) = T v(1)$. So $v \in \mathcal{F}_T(W)$, and we have a morphism $\mathcal{F} \to \mathcal{F}_T$. The rule $\mathcal{F}_T$ is a sheaf, since both conditions on $v$ can be tested on an open cover of $W$.

   We compare the stalks. For $x = p(t) \ne o$ the map $p$ is a homeomorphism near $t$, so the stalk of $\mathcal{F}_T$ is $V$, and the map on stalks is $\theta_t^{-1}$, which is bijective. At $o$ a germ of $\mathcal{F}_T$ is a pair $(v(0), v(1))$ with $v(0) = T v(1)$. So $v \mapsto v(0)$ is a bijection from the stalk to $V$, and the composite $\mathcal{F}_o \to V$ is $s_o \mapsto v(0) = s_o$, the identity. By @thm:shv-stalks-iso the morphism is an isomorphism.
3. Let $\varphi : \mathcal{F}_T \to \mathcal{F}_{T'}$ be an isomorphism. On $S^1 \setminus \{o\}$, which $p$ identifies with $(0, 1)$, both sheaves are constant, so $\varphi$ is given there by one invertible matrix $A$. Let $w \in V$. The pair $(Tw, w)$ is the germ at $o$ of a section $v$ on a small set $W$ around $o$. Its image $v'$ is $A v$ on $W \setminus \{o\}$. Both maps are locally constant on $p^{-1}(W)$, so $v' = Av$ at $0$ and at $1$ too. The condition $v'(0) = T' v'(1)$ says $A T w = T' A w$. This holds for all $w$, so $T' = A T A^{-1}$. Conversely, for such an $A$ the rule $v \mapsto A v$ maps $\mathcal{F}_T(W)$ to $\mathcal{F}_{T'}(W)$, and its inverse is $v' \mapsto A^{-1}v'$.
4. A locally constant map on $[0, 1]$ is constant. So $\Gamma(S^1, \mathcal{F}_T)$ is the space of the $v \in V$ with $v = T v$, the kernel of $T - 1$. For $V = k$ and $T = 1$ we get the constant sheaf and the global sections $k$. For $T = -1$ we get the twisted sheaf with coefficients in $k$. If $1 + 1 \ne 0$, its only global section is $0$, as in @ex:lrs-twisted.
:::

::: solution exr:lrs-germs-square
1. Let $f$ be continuous near $0$ with $f(0) = 0$. The function $g = \sqrt[3]{f}$ is continuous, and $g(0) = 0$. So $g$ and $g^2$ have germs in $\mathfrak{m}$, and $f = g \cdot g^2 \in \mathfrak{m}^2$. The other inclusion holds, since $\mathfrak{m}$ is an ideal.
2. Suppose that $\mathfrak{m}$ is finitely generated. The Jacobson radical of the local ring $\mathcal{C}_{\mathbb{R}, 0}$ is $\mathfrak{m}$, and $\mathfrak{m} \cdot \mathfrak{m} = \mathfrak{m}$ by part 1. By Nakayama's lemma (@thm:jrad-nakayama) $\mathfrak{m} = 0$. But the germ of the function $x$ is in $\mathfrak{m}$, and it is not $0$.
3. Let $f(0) = 0$. For $x$ near $0$ we have
$$ f(x) = \int_0^1 \frac{d}{dt} f(tx) \, dt = x \int_0^1 f'(tx) \, dt . $$
The last integral has derivatives of all orders in $x$, since we can differentiate under the integral sign. So $f \in (x)$, and $\mathfrak{n} = (x)$. Then $\mathfrak{n}^2 = (x^2)$. If $x = x^2 h$ near $0$, then $1 = xh(x)$ for all small $x \ne 0$, and for $x \to 0$ the right side goes to $0$. So $x \notin \mathfrak{n}^2$. The space $\mathfrak{n}/\mathfrak{n}^2$ is generated by the class of $x$ over $\mathbb{R}$, since $xh - x h(0) = x (h - h(0)) \in \mathfrak{n}^2$. The class is not $0$, so the dimension is $1$.
:::

::: solution exr:lrs-flasque
1. For $V' \subseteq V \subseteq Y$ the map $f_\ast\mathcal{F}(V) \to f_\ast\mathcal{F}(V')$ is the restriction map $\mathcal{F}(f^{-1}(V)) \to \mathcal{F}(f^{-1}(V'))$, so it is onto.
2. By @prop:lrs-exact we must only show that $\mathcal{F}(X) \to \mathcal{F}''(X)$ is onto. Let $t \in \mathcal{F}''(X)$. Consider the pairs $(U, s)$ with $U$ open and $s \in \mathcal{F}(U)$ with the image $t|_U$. Put $(U, s) \le (U', s')$ if $U \subseteq U'$ and $s'|_U = s$. The pair $(\varnothing, 0)$ exists. For a chain of pairs $(U_a, s_a)$, the sections agree on overlaps, so they glue to a section over $\bigcup_a U_a$ with the image $t|_{\bigcup U_a}$. So the chain has an upper bound, and by Zorn's lemma (@thm:cho-zorn) there is a maximal pair $(U, s)$.

   Suppose that $x \in X \setminus U$. Since $\mathcal{F} \to \mathcal{F}''$ is onto on the stalks at $x$, there are an open set $W$ around $x$ and $r \in \mathcal{F}(W)$ with the image $t|_W$. On $U \cap W$ the section $s - r$ goes to $0$ in $\mathcal{F}''$, so it is a section of $\mathcal{F}'$ over $U \cap W$. Since $\mathcal{F}'$ is flasque, it is the restriction of some $q \in \mathcal{F}'(W)$. The section $r + q$ over $W$ has the image $t|_W$, and on $U \cap W$ it is $r + (s - r) = s$. So $s$ and $r + q$ glue to a section over $U \cup W$ with the image $t|_{U \cup W}$, and $(U, s)$ is not maximal. This contradiction shows $U = X$.
3. Let $V \subseteq U$ be open and $t \in \mathcal{F}''(V)$. The restriction of the sequence to $V$ is exact, and $\mathcal{F}'|_V$ is flasque. By part 2 for the space $V$ there is $s \in \mathcal{F}(V)$ with the image $t$. Since $\mathcal{F}$ is flasque, $s$ is the restriction of some $s' \in \mathcal{F}(U)$. The image of $s'$ in $\mathcal{F}''(U)$ restricts to $t$.
4. The map $C(X, \mathbb{C}) \to C(X, \mathbb{C}^\times)$ is not onto for $X = \mathbb{C} \setminus \{0\}$. So by part 2 the sheaf $\underline{2 \pi i \mathbb{Z}}$ on $X$ is not flasque. Directly: let $V$ be the union of two disjoint discs in $X$. The section over $V$ that is $0$ on one disc and $2 \pi i$ on the other one does not extend to $X$, because $X$ is connected and a locally constant function on it is constant.
:::

::: solution exr:lrs-inverse-presheaf
1. For each nonempty $U \subseteq X$ the image $f(U)$ is $Y$, so $P(U) = \mathcal{G}(Y) = \mathbb{Z}$. The two points of $X$ are disjoint open sets that cover $X$. For a sheaf, $P(X)$ would be the product $\mathbb{Z} \times \mathbb{Z}$ of the values on the points, with the two restrictions as projections. But $P(X) = \mathbb{Z}$, and the restriction to both points is the identity. So the pair $(0, 1)$ does not come from $P(X)$.
2. The set $X = Y \setminus \{\eta\}$ is closed. Its open sets are $\varnothing$, $\{a\}$, $\{b\}$ and $X$, since $\{a\} = \{a, \eta\} \cap X$. The smallest open sets of $Y$ that contain $\{a\}$, $\{b\}$ and $X$ are $\{a, \eta\}$, $\{b, \eta\}$ and $Y$. All three are connected, since two nonempty open sets of $Y$ meet in $\eta$. So $P(\{a\}) = P(\{b\}) = P(X) = \mathbb{Z}$, and as in part 1 this is not a sheaf. The points $a$ and $b$ have no disjoint open neighbourhoods in $Y$, and $P$ notices this, but the sheaf $f^{-1}\mathcal{G} = \underline{\mathbb{Z}}$ on $X$ does not.
3. Now $f(U)$ is the smallest open set that contains $f(U)$, so $P(U) = \mathcal{G}(f(U))$. Let $U = \bigcup_i U_i$. Then $f(U) = \bigcup_i f(U_i)$, and $f(U_i \cap U_j) = f(U_i) \cap f(U_j)$, because $f$ is injective. So the sheaf condition of $P$ for this cover is that of $\mathcal{G}$ for the cover of $f(U)$ by the $f(U_i)$.
4. The stalks of $P$ and of $f^{-1}\mathcal{G}$ are the same, and the stalk at $x$ is $\mathcal{G}_{f(x)}$. Let an element of $P(U)$ go to $0$ in $f^{-1}\mathcal{G}(U)$. It comes from some $t \in \mathcal{G}(V)$ with $V \supseteq f(U)$, and its germs are $t_{f(x)} = 0$ for all $x \in U$. So the open set $V' = V \setminus \operatorname{supp} t$ contains $f(U)$, and $t|_{V'} = 0$ by @prop:lrs-support. Hence $t$ gives $0$ in the colimit $P(U)$.
:::

::: solution exr:lrs-tensor
1. A presheaf and its sheafification have the same stalks (@thm:shv-sheafification). So the left side is the colimit of the rings $\mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V)$ over the open $V$ around $y$. Let $D$ be a ring. By @thm:tnsm-algebra a homomorphism $\mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V) \to D$ is the same as a pair of homomorphisms $\mathcal{B}(V) \to D$ and $\mathcal{C}(V) \to D$ that agree on $\mathcal{A}(V)$. A homomorphism from the colimit to $D$ is a family of such pairs for all $V$ that is compatible with restrictions. This is a pair of homomorphisms $\mathcal{B}_y \to D$ and $\mathcal{C}_y \to D$ that agree on $\mathcal{A}_y$, and so a homomorphism $\mathcal{B}_y \otimes_{\mathcal{A}_y} \mathcal{C}_y \to D$. So both rings have the same homomorphisms to every ring $D$, in a natural way, and they are isomorphic. The isomorphism sends the germ of $b \otimes c$ to $b_y \otimes c_y$.
2. Write $\mathcal{E} = \mathcal{B} \otimes_{\mathcal{A}} \mathcal{C}$. The rules $b \mapsto b \otimes 1$ and $c \mapsto 1 \otimes c$ give morphisms of sheaves of rings $\mathcal{B} \to \mathcal{E}$ and $\mathcal{C} \to \mathcal{E}$ that agree on $\mathcal{A}$. Apply $f^{-1}$. We get morphisms $f^{-1}\mathcal{B} \to f^{-1}\mathcal{E}$ and $f^{-1}\mathcal{C} \to f^{-1}\mathcal{E}$ that agree on $f^{-1}\mathcal{A}$. By @thm:tnsm-algebra they give for each open $U \subseteq X$ a ring homomorphism
$$ f^{-1}\mathcal{B}(U) \otimes_{f^{-1}\mathcal{A}(U)} f^{-1}\mathcal{C}(U) \to f^{-1}\mathcal{E}(U) , $$
and these commute with restrictions. This is a morphism from a presheaf to a sheaf, so it gives a morphism from the sheafification $f^{-1}\mathcal{B} \otimes_{f^{-1}\mathcal{A}} f^{-1}\mathcal{C}$ to $f^{-1}\mathcal{E}$. By part 1 on $X$ and by @eq:lrs-pullback-stalk, its map on the stalks at $x$ is
$$ \mathcal{B}_{f(x)} \otimes_{\mathcal{A}_{f(x)}} \mathcal{C}_{f(x)} \to \mathcal{E}_{f(x)} , \qquad b_{f(x)} \otimes c_{f(x)} \mapsto (b \otimes c)_{f(x)} . $$
This is the inverse of the isomorphism of part 1 on $Y$ at the point $f(x)$. So the morphism is an isomorphism by @thm:shv-stalks-iso.
:::

::: solution exr:lrs-gelfand
1. The map $h \mapsto h(x)$ is a homomorphism from $C(X)$ onto the field $\mathbb{R}$ with the kernel $\mathfrak{n}_x$. So $\mathfrak{n}_x$ is a maximal ideal (@thm:rquo-prime-maximal). A compact Hausdorff space is normal (@thm:sax-compact-normal). So for $x \ne y$ there is a continuous $h$ with $h(x) = 0$ and $h(y) = 1$ (@thm:ury-urysohn), and $\mathfrak{n}_x \ne \mathfrak{n}_y$.

   Let $I$ be an ideal that is contained in no $\mathfrak{n}_x$. For each $x \in X$ there is $h_x \in I$ with $h_x(x) \ne 0$, and $h_x$ has no zero on an open set $W_x$ around $x$. Finitely many sets $W_{x_1}, \dots, W_{x_n}$ cover $X$. The function $h = h_{x_1}^2 + \dots + h_{x_n}^2$ is in $I$, and it is positive at each point. So $1/h$ is continuous, $h$ is a unit, and $I = C(X)$. Hence each maximal ideal $M$ is contained in some $\mathfrak{n}_x$, and then $M = \mathfrak{n}_x$.
2. The sets $X_h$ are open. Let $W$ be open and $x \in W$. By the Urysohn lemma for the closed sets $X \setminus W$ and $\{x\}$ there is a continuous $h$ with $h = 0$ on $X \setminus W$ and $h(x) = 1$. So $x \in X_h \subseteq W$. Hence the $X_h$ are a basis. In terms of the ring, the points are the maximal ideals $M$, and $X_h$ is the set of the $M$ with $h \notin M$. So the ring determines the set and its topology.
3. *The field of real numbers.* The only ring homomorphism $\sigma : \mathbb{R} \to \mathbb{R}$ is the identity. It is the identity on $\mathbb{Q}$. A number $a > 0$ is a square, and $\sigma(a) = \sigma(\sqrt{a})^2 > 0$, since $\sigma$ is injective. So $\sigma$ keeps the order. If $\sigma(a) \ne a$, a rational number between them gives a contradiction.

   Let $\varphi : C(Y) \to C(X)$ be a ring homomorphism and $x \in X$. Then $\chi(h) = \varphi(h)(x)$ is a ring homomorphism $C(Y) \to \mathbb{R}$. On the constants it is a ring homomorphism $\mathbb{R} \to \mathbb{R}$, so it is the identity there, and $\chi$ is onto. Its kernel is a maximal ideal, so by part 1 it is $\mathfrak{n}_y$ for exactly one $y \in Y$. Put $f(x) = y$. For $h \in C(Y)$ the function $h - h(y)$ is in $\mathfrak{n}_y$, so $0 = \chi(h - h(y)) = \chi(h) - h(y)$. This says $\varphi(h)(x) = h(f(x))$, so $\varphi(h) = h \circ f$.

   The map $f$ is continuous: for $h \in C(Y)$ the set $f^{-1}(Y_h)$ is the set of the $x$ with $\varphi(h)(x) \ne 0$, which is open, and the $Y_h$ are a basis by part 2. The map is unique, since the functions in $C(Y)$ separate the points of $Y$. If $\varphi$ is an isomorphism, then $\varphi^{-1}$ comes from a continuous map $g : Y \to X$. The composites $g \circ f$ and $f \circ g$ give the identities of $C(X)$ and $C(Y)$, so by uniqueness they are the identity maps, and $f$ is a homeomorphism.
4. Let $I \subseteq C(\mathbb{R})$ be the set of the functions that are $0$ outside some bounded interval. This is an ideal, and $1 \notin I$. By Zorn's lemma it is contained in a maximal ideal $M$. For each $x$ there is a function in $I$ with $h(x) = 1$, for example $h(t) = \max(0, 1 - \lvert t - x \rvert)$. So $M \ne \mathfrak{n}_x$ for all $x$.
:::

::: solution exr:lrs-five-points
There are $11$ open sets. The program finds these dimensions:

| $W$ | dimension of $\mathcal{F}(W)$ |
| --- | --- |
| $\varnothing$ | $0$ |
| $\{d\}$, $\{e\}$ | $1$ |
| $\{d, e\}$ | $2$ |
| $U_{a_1}$, $U_{a_2}$, $U_{a_3}$ | $1$ |
| $U_{a_1} \cup U_{a_2}$, $U_{a_1} \cup U_{a_3}$ | $0$ |
| $U_{a_2} \cup U_{a_3}$ | $1$ |
| $X$ | $0$ |

*By hand.* A set $W$ without the points $a_i$ gives no equation, so its dimension is its number of points. Let $W$ contain some of the $a_i$. Then $d, e \in W$. For $a_i \in W$ the equations are $s_d = s_{a_i}$ and $s_e = q_i s_{a_i}$. So all $s_{a_i}$ are equal to $z = s_d$, and $s_e = q_i z$ for each $i$ with $a_i \in W$. If these $q_i$ are all equal, $z$ is free, and the dimension is $1$. If two of them are different, then $(q_i - q_j) z = 0$ gives $z = 0$, and the dimension is $0$. For the factors $1, 2, 2$ this is the table.

If $q_1 = q_2 = q_3 = q$, then multiplication with $q^{-1}$ at $e$ and with $1$ at the other points is an isomorphism from $\mathcal{F}$ to $\underline{\mathbb{F}_5}$. If the factors are not all equal, then $\Gamma(X, \mathcal{F}) = 0$. A constant sheaf with stalks of dimension $1$ on the connected space $X$ has global sections of dimension $1$. So $\mathcal{F}$ is isomorphic to a constant sheaf exactly when the three factors are equal.
:::

::: solution exr:lrs-lean-field
Let $f : K \to R$ be a ring homomorphism from a field to a local ring, and let $f(a)$ be a unit. Since $R \ne 0$, the element $0$ is not a unit, so $f(a) \ne 0$ and $a \ne 0$. Hence $a$ is a unit of the field $K$. By @lem:lrs-local-hom $f$ is local.

Let $X$ be a locally ringed space and let $X \to (\{\ast\}, K)$ be a morphism of ringed spaces. On the stalk at each $x \in X$ it gives a homomorphism $K \to \mathcal{O}_{X,x}$ from a field to a local ring. So it is always a morphism of locally ringed spaces.

```lean
import Mathlib.RingTheory.LocalRing.RingHom.Basic

theorem field_to_local {K R : Type*} [Field K] [CommRing R] [IsLocalRing R] (f : K →+* R) : IsLocalHom f where
  map_nonunit a ha := by
    rcases eq_or_ne a 0 with rfl | h
    · rw [map_zero] at ha
      exact absurd ha not_isUnit_zero
    · exact h.isUnit
```
:::
