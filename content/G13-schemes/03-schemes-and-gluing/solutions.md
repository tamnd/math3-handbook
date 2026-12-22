---
title: Solutions
---

## Check yourself

::: answer chk:schm-opening
1. The section is $(9 : 4)$. Over $2$ it is $(1 : 0)$, the point $0$. Over $3$ it is $(0 : 1) = \infty$. Over $5$ it is $(4 : 4)$, the point $1$. Over $7$ it is $(2 : 4)$, the point $2$.
2. The vectors are $(2, 1)$ and $(3, 5)$, with the determinant $2 \cdot 5 - 1 \cdot 3 = 7$. They meet over $7$ only.
3. A global function is a pair with $f(t) = g(-t^{-1})$, so it is an integer again. Replace the coordinate $u$ of the second line by $-u$. This is an automorphism of $\mathbb{Z}[u]$, and it turns the rule into $u = 1/t$. So the result is isomorphic to $\mathbb{P}^1_{\mathbb{Z}}$.
4. Not along $D(t)$ and $D(u)$. The homomorphism $u \mapsto 2/t$ from $\mathbb{Z}[u]$ to $\mathbb{Z}[t, t^{-1}]$ does not send $u$ to a unit. It works over $\mathbb{Z}[1/2]$. Over $\mathbb{Z}$ we can use the smaller sets $D(2t)$ and $D(2u)$, and then the fibre over $2$ is two disjoint lines.
:::

::: answer chk:schm-schemes
1. It is $D(6)$, so it is affine with the ring $\mathbb{Z}[1/6]$.
2. The point has an affine open neighbourhood, and this is $X$. The rings are those with exactly one prime ideal, such as fields and $\mathbb{Z}/p^e$.
3. By @thm:aff-adjunction they are the elements of $\Gamma(X, \mathcal{O}_X)$ and the units of $\Gamma(X, \mathcal{O}_X)$.
4. It is the set of the points of $U$ at which $f|_U$ is not $0$. So it is the basic open set of $f|_U$ in $U$.
:::

::: answer chk:schm-points
1. The residue field is $\mathbb{F}_3(t)$, and the closure is $V(3)$, the line over $\mathbb{F}_3$. The points $y$ are the prime ideals in $(3, t)$: the point $(3, t)$, the points $(3)$ and $(0)$, and the points $(f)$ for irreducible $f \in \mathbb{Z}[t]$ of positive degree with $f(0)$ divisible by $3$.
2. There are two $\mathbb{F}_4$-valued points, since $t^2 + t + 1$ has two zeros in $\mathbb{F}_4$. The scheme has one point with the residue field $\mathbb{F}_4$.
3. The image consists of $x = h(s)$ and $y = h(\eta)$. Since $s \in \overline{\{\eta\}}$ and $h$ is continuous, $x \in \overline{\{y\}}$. The two points can be equal.
4. In this topology each point has the whole space as its closure. By @prop:schm-generic two different points of a scheme have different closures.
:::

::: answer chk:schm-gluing
1. The disjoint union of two lines. It is affine with the ring $k[t] \times k[t]$ (@exr:aff-product).
2. The ring $A_{12}$ is spanned by the monomials $x^e$ of total degree $0$ with $e_0 \ge 0$, and the same for the other indices except $1$ and $2$. So $x_1/x_0$ is not in it. The quotient $x_0/x_1$ is in it and is not a unit. The quotient $x_2/x_1$ is a unit.
3. It is $\mathbb{Z}/6 \cong \mathbb{F}_2 \times \mathbb{F}_3$. It has an idempotent other than $0$ and $1$, so the space is not connected (@prop:lrs-idempotents).
4. $\varphi_{13} = \varphi_{23} \circ \varphi_{12}$ is given by $t \mapsto (t^{-1})^{-1} = t$. So it is the identity.
:::

::: answer chk:schm-projective-points
1. There are four, one for each point over $\mathbb{F}_3$: $(0 : 1)$, $(4 : 3)$, $(4 : 1)$ and $(4 : 5)$. They are $(0 : 1)$ modulo $2$, and $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ and $(1 : 2)$ modulo $3$.
2. $(6, 10, 15)$ and $(0, -1)$ are unimodular. $(2, 4)$ generates the ideal $(2)$.
3. The image lies in $U_0$ with $t = 3/5$. It is the kernel of $\mathbb{Z}[t] \to \mathbb{Q}$, $t \mapsto 3/5$, which is $(5t - 3)$. The point is not closed. Its closure is the section of $3/5$, and it has a point over each prime number.
4. By @eq:schm-count there are $4 \cdot 7 = 28$ points, and $4$ of them reduce to each of the $7$ points over $\mathbb{F}_2$. To see this, scale a vector so that one entry is $1$. The two other entries have two lifts each.
:::

::: answer chk:schm-local-properties
1. Both. The localization $A_0 = 0$ at the element $0$ is not a domain. For $A = k \times k$ the elements $(1, 0)$ and $(0, 1)$ generate $A$ and give the domain $k$ twice, but $A$ is not a domain.
2. Down holds, since the primes of $A_f$ are some of the primes of $A$. Up fails for $A = k^{11}$ and the $11$ unit vectors.
3. Yes. It is reduced, and it is irreducible, since every nonempty open set contains the generic point. The function field is $k(t)$.
4. $\operatorname{Spec}\mathbb{Z}/12$ is not reduced, since $6^2 = 0$, and it has two points that are both open, so it is not irreducible. $\operatorname{Spec}\mathbb{Z}/8$ has one point, so it is irreducible, and it is not reduced. Neither is integral.
:::

::: answer chk:schm-qcqs
1. Here $f = a \in A$, and $X_a$ is the preimage of $D(a) \subseteq \operatorname{Spec} A$. It is glued from the lines over $A_a$, so it is $\mathbb{P}^1_{A_a}$.
2. The left side is $k[t]_t = k[t, t^{-1}]$. The set $X_t$ is $X$ without both origins, which is $D(t)$ in each line, and its ring is $k[t, t^{-1}]$ too.
3. It applies part 1 to the scheme $U_i \cap U_j$, and part 1 needs a quasi-compact scheme.
4. The union is the plane without the point $(0, 1)$. The translation $y \mapsto y + 1$ turns it into the punctured plane, so it is not affine (@prop:aff-punctured).
:::

::: answer chk:schm-varieties
1. The points that are not closed: the generic point $(0)$ and one point $(f)$ for each irreducible polynomial $f$ up to a constant factor.
2. The closed points are $\infty$ and the points $c \in k$. There is one more point, the generic point, with the residue field $k(t)$.
3. We used that a nilpotent function is $0$. In $Y = \operatorname{Spec} k[x]/(x^2)$ the function $x$ has the value $0$ at the only point, but $x \ne 0$.
4. The union of the two axes in $\mathbb{A}^2$. Its scheme is reduced and reducible, so it is not integral.
:::

::: answer chk:schm-computing
1. $(0, 1)$, $(1, 0)$, $(1, 1)$ and $(1, 2)$. The vector $(0, 2)$ is marked by $(0, 1)$, and the vectors that begin with $2$ are marked by the last three.
2. $v \ne 0$.
3. The vectors are $(3, 1)$ and $(1, 3)$ with $\delta = 8$. They meet over $2$ with the order $3$.
4. $8$ and $9$ divide $\delta$, so $72$ divides $\delta$. The case $\delta = 0$, in which the sections are equal, is included.
:::

## Exercises

::: solution exr:schm-closed-points-p1
The closed points are $\infty$ and the closed points of $\operatorname{Spec}\mathbb{F}_2[t]$, which are the irreducible polynomials. The degree is the degree of the polynomial. Degree $1$: the points $t$, $t + 1$ and $\infty$. Degree $2$: $t^2 + t + 1$. Degree $3$: $t^3 + t + 1$ and $t^3 + t^2 + 1$. These are $6$ points.

By @prop:schm-points a morphism from $\operatorname{Spec}\mathbb{F}_8$ is a point $x$ with a homomorphism $\kappa(x) \to \mathbb{F}_8$. It exists only if the degree of $x$ divides $3$. Each of the $3$ points of degree $1$ has one, and each of the $2$ points of degree $3$ has three. So there are $3 + 6 = 9$ morphisms. This is the number of points of $\mathbb{P}^1$ over the field $\mathbb{F}_8$.
:::

::: solution exr:schm-z9
If $a$ is a unit in $(a : b)$, we make it $1$. This gives $(1 : b)$ for the $9$ elements $b$. If $a$ is not a unit, then $b$ is one, and we get $(0 : 1)$, $(3 : 1)$ and $(6 : 1)$. So there are $12$ points, as in @eq:schm-count.

Three points reduce to each of the $4$ points over $\mathbb{F}_3$: $(1 : b)$, $(1 : b + 3)$ and $(1 : b + 6)$ reduce to $(1 : b)$ for $b = 0, 1, 2$, and the last three reduce to $(0 : 1)$.
:::

::: solution exr:schm-disjoint
1. This is @thm:schm-glue with an empty overlap. The families have no condition, so $\Gamma(X \sqcup Y, \mathcal{O}) = \Gamma(X, \mathcal{O}_X) \times \Gamma(Y, \mathcal{O}_Y)$.
2. If $X = \operatorname{Spec} A$ and $Y = \operatorname{Spec} B$, then $X \sqcup Y \cong \operatorname{Spec}(A \times B)$ (@exr:aff-product). Conversely, let $Z = X \sqcup Y$ be affine. The function $e = (1, 0)$ has the value $1$ on $X$ and $0$ on $Y$. So $X = Z_e$ is a basic open set of an affine scheme, and it is affine. The same holds for $Y = Z_{1 - e}$.
:::

::: solution exr:schm-axes
The minimal primes of $A = k[x, y]/(xy)$ are $(x)$ and $(y)$, since a prime contains $xy = 0$ and so it contains $x$ or $y$, and $A/(x) = k[y]$ and $A/(y) = k[x]$ are domains. They are the generic points of the axes $x = 0$ and $y = 0$ (@cor:prsp-minimal-components). In the local ring at $(x)$ the element $y$ is a unit, so $x = 0$ there, and the ring is $k[y]_{(0)} = k(y)$. At $(y)$ it is $k(x)$.

For $B = \mathbb{Z}[x]/(6x)$ a prime contains $2$, $3$ or $x$. The quotients are $\mathbb{F}_2[x]$, $\mathbb{F}_3[x]$ and $\mathbb{Z}$, which are domains, and none of the three ideals contains another. So there are three components: the lines over $2$ and over $3$, and the section $x = 0$. At $(2)$ the elements $3$ and $x$ are units, so $2 = 0$, and the local ring is $\mathbb{F}_2(x)$. In the same way it is $\mathbb{F}_3(x)$ at $(3)$. At $(x)$ the number $6$ is a unit, so $x = 0$, and the local ring is $\mathbb{Q}$.
:::

::: solution exr:schm-sections-meet
1. The vectors are $(1, 1)$ and $(1, 7)$ with the determinant $6$. They meet over $2$ and over $3$, at the point $1$ in both fibres.
2. By @ex:schm-integer-points a section is $(a : b)$ with coprime integers. Over $2$ it passes one of the three points of $\mathbb{P}^1$ over $\mathbb{F}_2$. These are $0$, $1$ and $\infty$. So it meets one of the three sections over $2$, or it is equal to it.
3. Let $t = b/a$ with coprime integers. The determinants of $(a, b)$ with $(1, 0)$, $(1, 1)$ and $(0, 1)$ are $-b$, $a - b$ and $a$. If one of them is $0$, then $t$ is one of the three sections, and it meets itself over every prime. So $a$, $b$ and $a - b$ must be powers of $2$ up to sign. If $a$ and $b$ are both odd, they are $\pm 1$ with $a \ne b$, so $t = -1$. If $a$ is odd and $b$ is even, then $a$ and $a - b$ are odd, so both are $\pm 1$, and $b \ne 0$ gives $a - b = -a$ and $t = 2$. If $b$ is odd and $a$ is even, then in the same way $t = 1/2$. The three numbers $-1$, $2$ and $1/2$ have the property.
:::

::: solution exr:schm-open-noetherian
Let $X = U_1 \cup \dots \cup U_r$ with affine open sets and Noetherian rings, and let $U \subseteq X$ be open. Each $U_i$ is a Noetherian space (@prop:prsp-noetherian-space). So the open set $U \cap U_i$ is quasi-compact, and it is a union of finitely many basic open sets of $U_i$. Their rings are localizations of a Noetherian ring, so they are Noetherian. Hence $U$ is a finite union of affine open sets with Noetherian rings.

Let $S = k[x_1, x_2, \dots]$ and let $U = \operatorname{Spec} S \setminus \{o\}$ for the point $o$ of the ideal $(x_1, x_2, \dots)$. The sets $D(x_i)$ cover $U$. Finitely many of them, $D(x_1), \dots, D(x_N)$, do not contain the point of the prime ideal $(x_1, \dots, x_N)$, which is in $U$. So $U$ is not quasi-compact, and $\operatorname{Spec} S$ is.
:::

::: solution exr:schm-quasi-compact
Let $X$ be quasi-compact. The affine open sets cover $X$, so finitely many of them do. Conversely, let $X = U_1 \cup \dots \cup U_r$ with affine open sets, and let an open cover of $X$ be given. Each $U_i$ is quasi-compact (@prop:prsp-quasi-compact), so finitely many sets of the cover contain $U_i$ in their union. Together these are finitely many sets that cover $X$.

For $f \in \Gamma(X, \mathcal{O}_X)$ the set $X_f \cap U_i$ is the basic open set of $f|_{U_i}$, so it is affine. Hence $X_f$ is a union of $r$ affine open sets.
:::

::: solution exr:schm-local-maps
1. For a pair $(x, \varphi)$ take the composite $\operatorname{Spec} R \to \operatorname{Spec}\mathcal{O}_{X,x} \to X$ of the morphism of $\varphi$ and the morphism $j_x$ of @prop:schm-points. Since $\varphi$ is local, the closed point goes to the closed point of $\operatorname{Spec}\mathcal{O}_{X,x}$, and this goes to $x$.

   Conversely, let $h : \operatorname{Spec} R \to X$ be a morphism with $h(s) = x$ for the closed point $s$. The homomorphism of $h$ on the stalks at $s$ is a local homomorphism $\varphi : \mathcal{O}_{X,x} \to R$. Take an affine open set $U = \operatorname{Spec} A$ with $x \in U$. By @eq:schm-local-in-affine $h$ is a morphism to $U$, and it is given by a homomorphism $\alpha : A \to R$. On the stalks at $s$ this gives that $\alpha$ is the composite of $A \to A_{\mathfrak{p}} = \mathcal{O}_{X,x}$ and $\varphi$. So $h$ is the morphism of the pair $(x, \varphi)$. If we begin with a pair, then the homomorphism on the stalks of its morphism is $\varphi$, since $j_x$ is an isomorphism on stalks. So the two maps are inverse to each other.
2. $\operatorname{Spec}(k \times k)$ is the disjoint union of two points with the residue field $k$. We send one to each origin. Suppose that both origins lie in an affine open set $U$. A function on $U$ is a pair of rational functions $a(t)$ and $b(t)$ that are equal in $k(t)$. So it has the same value at the two origins. But two closed points of an affine scheme are two maximal ideals $\mathfrak{m} \ne \mathfrak{m}'$, and an element of $\mathfrak{m}$ outside $\mathfrak{m}'$ has the value $0$ at only one of them.
:::

::: solution exr:schm-noetherian-qs
Let $U$ and $V$ be quasi-compact open subsets of a locally Noetherian scheme. Then $U$ is a finite union of affine open sets, and their rings are Noetherian. So $U$ is a Noetherian scheme. Its open subset $U \cap V$ is a Noetherian scheme by @exr:schm-open-noetherian, so it is quasi-compact.

No. The plane with two origins (@ex:schm-two-origins) is a union of two affine planes, so it is Noetherian. The two planes meet in the punctured plane, which is not affine.
:::

::: solution exr:schm-two-origins-plane
Let $P = \operatorname{Spec} S$ and $W = P \setminus \{o\}$. The two copies $P_1$ and $P_2$ of $P$ are affine open sets of $X$, and $P_1 \cap P_2 = W$.

1. The ring $S$ is Noetherian, so $X$ is Noetherian. Use @exr:schm-noetherian-qs.
2. $P_1$ and $P_2$ are quasi-compact, and $W$ is not, by the solution of @exr:schm-open-noetherian.
3. First we show that $\mathcal{O}(W_f) = S_f$ for each $f \in S$. Let $W' = D(x_1) \cup D(x_2) \subseteq W$. By @exr:aff-punctured-ring, for the ring of coefficients that contains the other variables, the restriction $S \to \mathcal{O}(W')$ is an isomorphism. The set $W'$ is a union of two affine open sets that meet in an affine open set. So @lem:schm-qcqs gives $\mathcal{O}(W'_f) = S_f$. The ring $S$ is a domain, so the restriction from $W_f$ to $W'_f$ is injective. The composite $S_f \to \mathcal{O}(W_f) \to \mathcal{O}(W'_f) = S_f$ is the identity, so $\mathcal{O}(W_f) = S_f$.

   A function on $X$ is a pair of functions $a, b \in S$ on $P_1$ and $P_2$ that agree on $W$, so $a = b$ and $\Gamma(X, \mathcal{O}_X) = S$. The set $X_f$ is the union of $D(f)$ in $P_1$ and in $P_2$, and these sets meet in $W_f$. So a function on $X_f$ is a pair of elements of $S_f$ that agree in $\mathcal{O}(W_f) = S_f$. Hence $\mathcal{O}_X(X_f) = S_f = \Gamma(X, \mathcal{O}_X)_f$. We did not use that the number of variables is finite.
:::

::: solution exr:schm-stalks
1. A localization of a reduced ring is reduced. The proof is the same as in @lem:schm-examples. So the stalks of a reduced scheme are reduced. Conversely, let all stalks be reduced, and let $a \in \mathcal{O}_X(U)$ be nilpotent. Its germ at each point is $0$, so $a = 0$.
2. $\operatorname{Spec}(k \times k)$ has two points with the stalk $k$, and $k \times k$ is not a domain.
3. By part 1, $X$ is reduced. Its space is Noetherian and nonempty, so it has finitely many irreducible components $Z_1, \dots, Z_r$ with $r \ge 1$. Let $\eta_i$ be the generic point of $Z_i$. Suppose that $x \in Z_1 \cap Z_2$. Then $\eta_1$ and $\eta_2$ are points of $\operatorname{Spec}\mathcal{O}_{X,x}$ (@prop:schm-points), and each is a minimal prime there, since a component is maximal among the irreducible sets. A domain has only one minimal prime, so $\eta_1 = \eta_2$ and $Z_1 = Z_2$. So the components are pairwise disjoint. Each is closed, and its complement is a finite union of closed sets, so each is open too. Since $X$ is connected, $r = 1$. So $X$ is irreducible and reduced, and it is integral by @prop:schm-integral.
:::

::: solution exr:schm-no-qc
1. In $k[t]/(t^n)$ the element $t$ is nilpotent. So $X_f = \varnothing$, and $a = 1$ has the restriction $0$ to $X_f$. But $f^m \cdot 1 = f^m$ is not $0$, since $t^m \ne 0$ in the component with $n = m + 1$.
2. The set $X_f$ is the disjoint union of the sets $D(t)$. Take $b = (1/t^n)_n$. If $f^mb$ extends to $c \in \Gamma(X, \mathcal{O}_X)$, then $t^m/t^n \in k[t]$ for all $n$. This is false for $n = m + 1$. For part 1 let $a = (a_n)$ with $a|_{X_f} = 0$. Then $a_n = 0$ in $k[t, t^{-1}]$, so $a_n = 0$ for all $n$, and $a = 0$.
:::

::: solution exr:schm-class-group
1. The sets $D(2)$ and $D(3)$ cover $\operatorname{Spec} B$, since $3 - 2 = 1$. Over $B_2$ the vector $(2, w)$ is unimodular, since $2$ is a unit. Over $B_3$ the vector $(\bar{w}, 3)$ is unimodular. In $B_6$ the element $\bar{w}$ is a unit, since $w\bar{w} = 6$. So $v = \bar{w}/2$ is a unit of $B_6$, and $v \cdot (2, w) = (\bar{w}, w\bar{w}/2) = (\bar{w}, 3)$. By @lem:schm-vector-map the two morphisms agree on $D(6)$, and they glue to $h$.
2. Suppose that $h = [(a, b)]$ with a unimodular vector $(a, b) \in B^2$. Over $B_2$ the vectors $(a, b)$ and $(2, w)$ differ by a unit. So $aw = 2b$ in $B_2$, and this holds in the domain $B$ too. For the ideal $I = (2, w)$ we get
$$ aI = (2a, aw) = (2a, 2b) = 2 \, (a, b) = 2B . $$
   So $a \ne 0$, and $2 = ac$ for some $c \in I$. Then $aI = acB$, and $I = cB$ is a principal ideal. This contradicts @prop:dede-class-z-sqrt-5, by which the class of $I$ is not trivial.
:::

::: solution exr:schm-finite-not-affine
Let $s_1$ and $s_2$ be the closed points, $\eta$ the open point, and $v_1$, $v_2$ the valuations of $R_1$, $R_2$ on $K$. By @thm:schm-glue $\Gamma(X, \mathcal{O}_X) = R_1 \cap R_2$, as a subring of $K$.

If $R_1 = R_2$, then a function is an element $a \in R_1$, and it has the value $0$ at $s_1$ exactly when it has the value $0$ at $s_2$. So $u_X$ sends $s_1$ and $s_2$ to the same point, and $X$ is not affine.

Let $R_1 \ne R_2$. First, $R_1 \not\subseteq R_2$. Suppose $R_1 \subseteq R_2$, and take $c \in R_2 \setminus R_1$. Then $v_1(c) < 0$. Every element of $K$ is $dc^m$ with $d \in R_1$ and a large $m$. So $K \subseteq R_2$, a contradiction. In the same way $R_2 \not\subseteq R_1$.

Take $a \in R_1 \setminus R_2$ and $b \in R_2 \setminus R_1$, and put $c = b/a$. Then $v_1(c) < 0$ and $v_2(c) > 0$. Let
$$ e = \frac{1}{1 + c} , \qquad 1 - e = \frac{c}{1 + c} . $$
We have $v_1(1 + c) = v_1(c)$ and $v_2(1 + c) = 0$. So $v_1(e) > 0$, $v_2(e) = 0$, $v_1(1 - e) = 0$ and $v_2(1 - e) > 0$. Hence $e \in R_1 \cap R_2$. The function $e$ is $0$ at $s_1$ and not at $s_2$, and $1 - e$ is $0$ at $s_2$ and not at $s_1$. Both are nonzero in $K$. So $X_e = \{s_2, \eta\} = \operatorname{Spec} R_2$ and $X_{1 - e} = \operatorname{Spec} R_1$. These are affine, and $e + (1 - e) = 1$. By @thm:schm-affine-criterion $X$ is affine.
:::

::: solution exr:schm-origins-automorphisms
Let $X_1$ and $X_2$ be the two lines in $X$, and $u = u_X : X \to \operatorname{Spec} k[t]$. For $a \in k^\times$ the automorphism $t \mapsto at$ of both lines respects the rule $u = t$ of the gluing. So it gives an automorphism $\sigma_a$ of $X$ that fixes both origins. The exchange of the two lines is an automorphism $\tau$ of order $2$. We have $\sigma_a\tau = \tau\sigma_a$, and $\tau$ is no $\sigma_a$. So these automorphisms form a group that is isomorphic to $k^\times \times \mathbb{Z}/2$.

Let $\sigma$ be any $k$-linear automorphism. It gives a $k$-linear automorphism of $\Gamma(X, \mathcal{O}_X) = k[t]$, so $t \mapsto at + b$ with $a \in k^\times$ and $b \in k$. This automorphism of the line respects the set of the points over which $u$ is not injective. The only such point is $t = 0$, so $b = 0$. We replace $\sigma$ by its composite with $\sigma_a^{-1}$, and get $u \circ \sigma = u$. Then $\sigma$ permutes the two origins. After composition with $\tau$, if this is needed, it fixes both. Outside the origins $u$ is injective, so $\sigma$ fixes all points and maps $X_1$ and $X_2$ to themselves. The restriction of $u$ to $X_i$ is an isomorphism, so $u \circ \sigma = u$ gives $\sigma|_{X_i} = \mathrm{id}$. Hence $\sigma = \mathrm{id}$.
:::

::: solution exr:schm-no-closed-point
1. Let $X \ne \varnothing$ be quasi-compact. Write $X = U_1 \cup \dots \cup U_r$ with affine open sets, and choose $r$ as small as possible. Then $r \ge 1$, and the closed set $Z = X \setminus (U_2 \cup \dots \cup U_r)$ is nonempty. It lies in $U_1$, and it is a nonempty closed set of the affine scheme $U_1$. So it is $V(J)$ for an ideal $J \ne \mathcal{O}_X(U_1)$, and it contains a maximal ideal, a point $x$ that is closed in $U_1$. Then $x$ is closed in $Z$, and $Z$ is closed in $X$. So $x$ is closed in $X$.
2. The order on $G$ is a total order that respects the addition. Each monomial $x^\alpha$ in the $x_i$ has an exponent $\alpha \in G$. For a polynomial $f \ne 0$ let $v(f)$ be the smallest exponent of a monomial that occurs in $f$. Let $x^\alpha$ and $x^\beta$ be the smallest monomials in $f$ and $g$. For all other pairs of monomials $x^{\alpha'}$, $x^{\beta'}$ in $f$ and $g$ we have $\alpha' + \beta' > \alpha + \beta$. So $x^{\alpha + \beta}$ occurs in $fg$ and it is the smallest one. This gives $v(fg) = v(f) + v(g)$. A monomial of $f + g$ occurs in $f$ or in $g$, so $v(f + g) \ge \min(v(f), v(g))$. Now put $v(f/g) = v(f) - v(g)$. It is well defined by the first rule. The second rule for fractions follows when we take a common denominator. So $v$ is a valuation, and $v(x_i)$ is the $i$-th unit vector.
3. $V$ consists of $0$ and the elements with $v \ge 0$. It is a valuation ring, and $\mathfrak{m}$ consists of $0$ and the elements with $v > 0$. For $n \ge 0$ let $\tau_n : G \to \mathbb{Z}^n$ take the first $n$ entries, and order $\mathbb{Z}^n$ lexicographically. If $\alpha \ge 0$, then $\tau_n(\alpha) \ge 0$. Put
$$ \mathfrak{p}_n = \{0\} \cup \{ c \in V : c \ne 0, \ \tau_n(v(c)) > 0 \} . $$
   This is an ideal: for $c, d \in \mathfrak{p}_n$ and $e \in V$ the first $n$ entries of $v(ce)$ and of $v(c + d)$ are positive in $\mathbb{Z}^n$ or the element is $0$. It is a prime ideal: if $c$ and $d$ are not in it, then $\tau_n(v(c)) = \tau_n(v(d)) = 0$, so $\tau_n(v(cd)) = 0$, and $1$ is not in it. The element $x_{n+1}$ is in $\mathfrak{p}_{n+1}$ and not in $\mathfrak{p}_n$. So
$$ 0 = \mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \mathfrak{p}_2 \subsetneq \cdots , \qquad \bigcup_n \mathfrak{p}_n = \mathfrak{m} . $$
   The last equation holds because a positive $\alpha \in G$ has its first nonzero entry at some place $n$, and then $\tau_n(\alpha) > 0$. No $\mathfrak{p}_n$ is $\mathfrak{m}$, since the chain does not stop.

   Let $U = \operatorname{Spec} V \setminus \{\mathfrak{m}\}$. It is open, since $\mathfrak{m}$ is a closed point, so it is a scheme, and it contains the point $(0)$. Let $\mathfrak{q}$ be a point of $U$. Then $\mathfrak{q} \subsetneq \mathfrak{m}$, so there is an element $c \in \mathfrak{m} \setminus \mathfrak{q}$, and $c \in \mathfrak{p}_n$ for some $n$. So $\mathfrak{p}_n \not\subseteq \mathfrak{q}$. The ideals of a valuation ring form a chain (@prop:dede-valuation-local), so $\mathfrak{q} \subsetneq \mathfrak{p}_n$. The point $\mathfrak{p}_n$ lies in $U$ and in the closure of $\mathfrak{q}$, and it is not $\mathfrak{q}$. So $\mathfrak{q}$ is not closed in $U$. By part 1, $U$ is not quasi-compact.
:::

::: solution exr:schm-count
1. The function `Points` in `examples/G13/gluing/gluing.go` is @alg:schm-points. Its test compares the number of vectors with the product formula for all $m \le 100$ and $n = 1, 2$, and all are equal. The sum over all $m \le 100$ is $7664$ for $\mathbb{P}^1$ and $592151$ for $\mathbb{P}^2$.
2. For $m = 90 = 2 \cdot 9 \cdot 5$ there are $3 \cdot 12 \cdot 6 = 216$ points, and this is the largest number. The number is $m \prod_{p \mid m}(1 + 1/p)$, so it is large when $m$ is large and has many small prime factors.
3. For $m \ge 2$ the vectors $(1, b)$ and $(0, 1)$ give $m + 1$ different points. So $12$ points need $m \le 11$. The program finds $m = 6, 8, 9, 11$. The formula gives $3 \cdot 4$, $4 \cdot 3$, $3 \cdot 4$ and $12$.
:::

::: solution exr:schm-lean
In Mathlib an affine open set has the type `IsAffineOpen U`, which says that the scheme `U` is affine. If $U$ is the whole space, then this scheme is isomorphic to $X$ by `Scheme.topIso`, and a scheme that is isomorphic to an affine scheme is affine.

```lean
import Mathlib.AlgebraicGeometry.AffineScheme

open AlgebraicGeometry in
example (X : Scheme) (U : X.Opens) (hU : IsAffineOpen U) (h : U = ⊤) :
    IsAffine X := by
  subst h
  have : IsAffine (⊤ : X.Opens) := hU
  exact .of_isIso X.topIso.inv
```
:::
