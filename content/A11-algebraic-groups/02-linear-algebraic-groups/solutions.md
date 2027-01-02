---
title: Solutions
---

## Check yourself

::: answer chk:lnag-opening
1. Let $\operatorname{char} k \neq 2$. The recipe of Section 2.1 with $a = 0$ and $c = 2$ gives the matrix $g$ with the rows $(0, -1/2)$ and $(2, 0)$. Its determinant is $1$, and its first column is $ge_1 = (0, 2)$. If $\operatorname{char} k = 2$, then $(0, 2) = 0$, and no $g$ exists.
2. The condition $ge_2 = e_2$ says that the second column of $g$ is $e_2$. With $\det g = 1$ we get the matrices with the rows $(1, 0)$ and $(z, 1)$, $z \in k$. This group is isomorphic to $\mathbb{G}_a$, of dimension $1$.
3. Here $a = 1$, $b = 1$ and $c = -1$, so $a^2 + bc = 0$, and $X^2 = 0$ by @eq:lnag-square. Take $v = e_1$. Then $Xv = (1, -1)$, and $P$ has the rows $(1, 1)$ and $(-1, 0)$, with $\det P = 1$. Both $XP$ and $Pe$ have the rows $(0, 1)$ and $(0, -1)$, so $P^{-1}XP = e$.
:::

::: answer chk:lnag-definition
1. The map is $x \mapsto 1 + xE_{12}$. It is a morphism, and $(1 + xE_{12})(1 + yE_{12}) = 1 + (x + y)E_{12}$, so it is a homomorphism. Its inverse $u \mapsto u_{12}$ is the restriction of a coordinate function, so it is a morphism.
2. The binomial coefficients $\binom{p}{j}$ with $0 < j < p$ are $0$ in $k$, so $(x + y)^p = x^p + y^p$. The map is a polynomial, so it is a morphism. If $x^p = y^p$, then $(x - y)^p = 0$ and $x = y$. Since $k$ is algebraically closed, $t^p - a$ has a root for each $a$, so $F$ is onto.
3. The elements $n \cdot 1$ are pairwise different in characteristic $0$, so the set is infinite. A closed subset of $k$ other than $k$ is $V(f)$ with $f \neq 0$, and it is finite. So the closure is $\mathbb{G}_a$.
:::

::: answer chk:lnag-identity-component
1. $G = \{(\pm 1, t)\}$ is the union of $\{1\} \times \mathbb{G}_m = V(x_1 - 1) \cap G$ and $\{-1\} \times \mathbb{G}_m = V(x_1 + 1) \cap G$. They are disjoint, since $1 \neq -1$, and closed and irreducible, since each is isomorphic to $\mathbb{G}_m$. So they are the components, and $G^\circ = \{1\} \times \mathbb{G}_m$, of index $2$.
2. By @thm:lnag-identity-component a closed subgroup $H$ of finite index contains $G^\circ$. If $G$ is connected, then $G^\circ = G$, so $H = G$.
3. Here $s^{-1} = s$, and $s$ exchanges $e_1$ and $e_2$. So $s\operatorname{diag}(t, t^{-1})s^{-1} = \operatorname{diag}(t^{-1}, t)$. Conjugation by $s$ inverts each element of $T$.
:::

::: answer chk:lnag-orbits
1. The orbits are $\{0\}$, the two axes without $0$, and the hyperbolas $xy = c$ with $c \neq 0$. For $xy = c = x'y'$ with $c \neq 0$ take $t = x'/x$; then $t^{-1}y = xy/x' = y'$. The point $0$ and the hyperbolas $V(xy - c)$ are closed. The closure of each punctured axis adds $0$, so these two orbits are not closed.
2. The orbits are $\{0\}$ and the lines through $0$ without $0$. The closure of each punctured line is the line, so $\{0\}$ is the only closed orbit.
3. For $a \neq 0$ we have $\operatorname{diag}(a, a^2) = \varphi(a)$. Conversely each $\varphi(t)$ has this form with $a = t$. The set is $V(x_{12}, x_{21}, x_{22} - x_{11}^2)$ in $\mathrm{GL}_2$, closed as @prop:lnag-image says.
:::

::: answer chk:lnag-lie-algebra
1. The ideal of $\mathrm{GL}_1$ in $k[\mathrm{GL}_1]$ is $0$. By @thm:lnag-lie-algebra, part 1, $\operatorname{Lie}(\mathbb{G}_m) = \mathfrak{gl}_1 = k$, with the bracket $0$.
2. The group $\mu_n$ of points is finite, so $\dim \mu_n = 0$, and $\operatorname{Lie}(\mu_n) = 0$ by part 2. This holds in every characteristic. The group scheme $\mu_n$ of Chapter 1 has the Lie algebra $k$ when $n = 0$ in $k$; its points do not see this.
3. Let $H$ be the group. Its ideal contains $x_{12}$, $x_{21}$ and $x_{22} - x_{11}^2$. At $1 + \varepsilon X$ these give $\varepsilon X_{12}$, $\varepsilon X_{21}$ and $\varepsilon(X_{22} - 2X_{11})$. So $\operatorname{Lie}(H)$ lies in the line $k \operatorname{diag}(1, 2)$. Since $\dim \operatorname{Lie}(H) = \dim H = 1$, it is this line. For $p = 2$ it is $kE_{11}$.
:::

::: answer chk:lnag-adjoint
1. If $G$ is commutative, then $\operatorname{Int} g$ is the identity of $G$. So $\operatorname{Ad}(g) = d(\operatorname{Int} g)$ is the identity of $\mathfrak{g}$.
2. By @prop:lnag-ad, $\operatorname{Ad}(g)X = gXg^{-1}$. So $\operatorname{Ad}(g)E_{12} = (a/b)E_{12}$ and $\operatorname{Ad}(g)E_{21} = (b/a)E_{21}$.
3. For $p = 2$ we have $-1 = 1$, so $h = E_{11} + E_{22} = 1$. It commutes with every matrix, so $\operatorname{ad} h = 0$.
:::

::: answer chk:lnag-dimension
1. The kernel is trivial, so the image has the dimension $1 - 0 = 1$ by @thm:lnag-homomorphism-dimension.
2. The kernel $\mu_n$ has at most $n$ elements. So the image is a closed connected subgroup of dimension $1$ of $\mathbb{G}_m$ (@prop:lnag-image). A closed subset of $\mathbb{G}_m$ other than $\mathbb{G}_m$ is finite, so the image is $\mathbb{G}_m$. Directly: $t^n = a$ has a root, since $k$ is algebraically closed.
3. The stabilizer is $\{\pm(1 + yE_{12})\}$, of dimension $1$. So the orbit has the dimension $3 - 1 = 2$. This agrees with Section 2.1: the orbit is open in the cone $\mathcal{N}$, which has dimension $2$.
:::

::: answer chk:lnag-separable
1. The map is onto, and $\varphi^*$ maps $t$ to $t^2$. The extension $k(t) \supseteq k(t^2)$ is algebraic with the minimal polynomial $X^2 - t^2$. Its derivative $2X$ is $0$ exactly when $p = 2$. So $\varphi$ is separable exactly when $p \neq 2$; for $p = 2$ we have $X^2 - t^2 = (X - t)^2$.
2. $H \cap K$ is a closed subgroup of $H$ and of $K$. By @thm:lnag-lie-algebra, part 4, $\operatorname{Lie}(H \cap K)$ lies in $\operatorname{Lie}(H)$ and in $\operatorname{Lie}(K)$.
3. For a derivation $D$ at a point, $D(x^p) = px^{p-1}D(x) = 0$. So the differential is $0$ at every point.
:::

::: answer chk:lnag-next
1. Two results: the dimensions $\dim \mathrm{SO}_n = n(n - 1)/2$ and $\dim \mathrm{Sp}_{2m} = m(2m + 1)$ in Section 2.5, and @prop:lnag-char-zero-intersection. Both use @thm:agsc-cartier. In characteristic $0$ each dominant morphism is also separable.
2. The Frobenius $F \colon \mathbb{G}_a \to \mathbb{G}_a$, $F(x) = x^p$, for $p > 1$ (@ex:lnag-frobenius).
3. Let $G = \mathrm{O}(q_2)$ and $H = T = G^\circ$ of @ex:lnag-o2. Then $H^\circ = G^\circ$, so $\operatorname{Lie}(H) = \operatorname{Lie}(G)$ by @thm:lnag-lie-algebra, part 4, while $H \neq G$.
:::

## Solutions

::: solution exr:lnag-gln-affine
The set $Y$ is closed. A point $(g, t)$ lies in $Y$ exactly when $\det g \neq 0$ and $t = 1/\det g$. So the map is a bijection, with the inverse $(g, t) \mapsto g$. On $Y$ the product is $(g, t)(g', t') = (gg', tt')$, since $\det(gg') = \det g \det g'$. The inverse is $(g, t) \mapsto (t \operatorname{adj}(g), \det g)$, where $\operatorname{adj}(g)$ is the adjugate. All entries are polynomials, so both maps are morphisms. The ring $k[x_{ij}, t]/(t\det(x) - 1)$ is isomorphic to $k[x_{ij}][1/\det(x)]$, a subring of the field $k(x_{ij})$. So it is a domain, the ideal $(t\det(x) - 1)$ is prime, and it is the ideal of $Y$ by the Nullstellensatz.
:::

::: solution exr:lnag-frobenius-inverse
By @thm:avar-pullback a morphism $\mathbb{G}_a \to \mathbb{G}_a$ is given by a polynomial $f \in k[t]$. Suppose that $f(x^p) = x$ for all $x \in k$. Then the polynomial $f(t^p) - t$ has infinitely many zeros, so $f(t^p) = t$ in $k[t]$. But each monomial of $f(t^p)$ has a degree divisible by $p$, and $t$ has the degree $1$. Since $p > 1$, this is a contradiction.
:::

::: solution exr:lnag-lie-diagonal
The set $D_n$ is the zero set of the $x_{ij}$ with $i \neq j$ in $\mathrm{GL}_n$. Let $J_0$ be the ideal that they generate in $k[\mathrm{GL}_n] = k[x_{ij}][1/\det(x)]$. The quotient is $k[x_{11}, \dots, x_{nn}][1/x_{11} \cdots x_{nn}]$, a domain. So $J_0$ is prime, and $J_{D_n} = J_0$ by the Nullstellensatz. For $f = \sum_l a_lg_l$ with generators $g_l$ we have $f(1 + \varepsilon X) = \sum_l a_l(1 + \varepsilon X)g_l(1 + \varepsilon X)$. So the condition of @thm:lnag-lie-algebra, part 1, needs to be checked only on the generators. For $i \neq j$ we have $x_{ij}(1 + \varepsilon X) = \varepsilon X_{ij}$. So $\operatorname{Lie}(D_n)$ is the space of the diagonal matrices. Its dimension $n$ is $\dim D_n$, as part 2 says, since $D_n \cong \mathbb{G}_m^n$.
:::

::: solution exr:lnag-closure-powers
Let $C = \{ \operatorname{diag}(a, a^2) : a \neq 0 \}$. It is a subgroup, closed as the zero set of $x_{12}$, $x_{21}$ and $x_{22} - x_{11}^2$ in $\mathrm{GL}_2$, and $a \mapsto \operatorname{diag}(a, a^2)$ is an isomorphism $\mathbb{G}_m \to C$. The powers $g^n = \operatorname{diag}(2^n, 4^n)$ lie in $C$, and they are pairwise different, since the rational numbers $2^n$ are. A closed subset of $\mathbb{G}_m = k \setminus \{0\}$ is the trace of a closed subset of $k$, so it is finite or all of $\mathbb{G}_m$. So the closure of the infinite set $\{g^n\}$ is $C$. If $\operatorname{char} k = \ell$ is an odd prime, then $2 \in \mathbb{F}_\ell^\times$ has a finite order $d$. The group $\{g^n\}$ has $d$ elements, and it is closed, since finite sets are closed.
:::

::: solution exr:lnag-dim-zero
The space $G$ is Noetherian, so it has finitely many irreducible components, each of dimension at most $\dim G$. An irreducible variety $X$ with two points $x \neq y$ has the chain $\{x\} \subsetneq X$, since points are closed, so $\dim X \ge 1$. So if $\dim G = 0$, each component is a point, and $G$ is finite. Conversely, the components of a finite set are its points, so $\dim G = 0$. A connected group is irreducible (@thm:lnag-identity-component), so a connected group of dimension $0$ is a point, the group $\{e\}$. Finally $\dim G = \dim G^\circ$, since the components are the cosets of $G^\circ$. So $\dim G = 0$ exactly when the connected group $G^\circ$ is trivial.
:::

::: solution exr:lnag-sp-connected
1. We have $\omega(x, x) = \sum_{i \le m} (x_ix_{m+i} - x_{m+i}x_i) = 0$, and so $\omega(x, y) = -\omega(y, x)$. Let $\tau = \tau_{v, a}$. Then
$$ \omega(\tau x, \tau y) = \omega(x, y) + a\,\omega(v, y)\,\omega(x, v) + a\,\omega(v, x)\,\omega(v, y) + a^2\omega(v, x)\,\omega(v, y)\,\omega(v, v) . $$
The two middle terms cancel, and the last one is $0$. So $\tau \in \mathrm{Sp}_{2m}$; it is invertible by part 2.
2. Since $\omega(v, v) = 0$, we get $\tau_{v, a}(\tau_{v, b}x) = x + b\,\omega(v, x)\,v + a\,\omega(v, x)\,v = \tau_{v, a + b}x$. In particular $\tau_{v, -a}$ is the inverse of $\tau_{v, a}$. Since $\omega(v, x) = v^{\mathsf T}J_mx$, the map is $x \mapsto x + a\,v(v^{\mathsf T}J_mx)$, with the matrix $1 + a\,vv^{\mathsf T}J_m$.
3. The map $\varphi \colon k^{2m} \times k \to \mathrm{Sp}_{2m}$, $(v, a) \mapsto 1 + a\,vv^{\mathsf T}J_m$, is a morphism from an irreducible variety, and $\varphi(0, 0) = e$. Its image is the set of all symplectic transvections. By @prop:lnag-generation the subgroup that it generates is closed and connected. By the given fact this subgroup is $\mathrm{Sp}_{2m}$.
:::

::: solution exr:lnag-so-connected
Let $b$ be the polar form of $q = q_n$ and $K_n = \{ g \in \mathrm{O}(q_n) : \det g = 1 \}$, a closed subgroup. Since $\operatorname{char} k \neq 2$, the form $b$ is nondegenerate (Section 2.3), and $b(x, x) = 2q(x)$.

*Reflections.* For $q(u) \neq 0$ let $s_u(x) = x - \frac{b(x, u)}{q(u)}u$. Then $q(s_ux) = q(x) - \frac{b(x, u)^2}{q(u)} + \frac{b(x, u)^2}{q(u)^2}q(u) = q(x)$. The map $s_u$ fixes the hyperplane $u^\perp$ and maps $u$ to $-u$, and $u \notin u^\perp$. So $s_u \in \mathrm{O}(q)$ and $\det s_u = -1$. So $\mathrm{O}(q) = K_n \cup s_uK_n$, and $K_n$ has index $2$.

*A lemma.* A nondegenerate form $q'$ on a space $W \neq 0$ has a vector $u$ with $q'(u) \neq 0$: otherwise $b'(x, y) = q'(x + y) - q'(x) - q'(y) = 0$ for all $x, y$. By induction on $\dim W$, with $W = ku \oplus u^\perp$, the space $W$ has a basis $u_1, \dots, u_r$ with $b'(u_i, u_j) = 0$ for $i \neq j$. Scaling each $u_i$ by a square root of $q'(u_i)^{-1}$ gives $q' = y_1^2 + \dots + y_r^2$. So all nondegenerate forms of dimension $r$ are equivalent. Let $K(q') = \{ g \in \mathrm{O}(q') : \det g = 1 \}$. An equivalence $W \to k^r$ carries $K(q')$ isomorphically onto $K_r$.

*Transitivity.* Let $n \ge 2$ and $X = \{ v : q(v) = 1 \}$, a closed set. Let $v, w \in X$. Then $q(v - w) + q(v + w) = 2q(v) + 2q(w) = 4 \neq 0$. If $q(v - w) \neq 0$, then $b(v, v - w) = 2 - b(v, w) = q(v - w)$, so $s_{v - w}v = w$. If $q(v + w) \neq 0$, then in the same way $s_{v + w}v = -w$, and $s_ws_{v+w}v = w$. So some $g \in \mathrm{O}(q)$ maps $v$ to $w$. Since $b(w, w) = 2 \neq 0$, we have $k^n = kw \oplus w^\perp$, and the form is nondegenerate on $w^\perp$, of dimension $n - 1 \ge 1$. So by the lemma there is $u \perp w$ with $q(u) \neq 0$. If $\det g = -1$, replace $g$ by $s_ug$; then $s_ugv = w$. So $K_n$ acts transitively on $X$.

*$X$ is irreducible.* A product of two polynomials of degree $1$ has a quadratic part $l_1l_2$, whose polar form has rank at most $2$. The quadratic part of $q - 1$ has rank $n$. So for $n \ge 3$ the polynomial $q - 1$ is irreducible. For $n = 2$, comparing coefficients shows that $x_1x_2 - 1$ has no linear factor. So $X = V(q - 1)$ is irreducible.

*The stabilizer.* Let $w = e_1 + e_{m+1} \in X$, and $W = w^\perp$, so $k^n = kw \oplus W$. An element $g$ of the stabilizer $(K_n)_w$ maps $W$ to $W$, and $\det g = \det(g|_W)$. So $g \mapsto g|_W$ is an isomorphism of algebraic groups from $(K_n)_w$ onto $K(q|_W)$, with the inverse $h \mapsto h \oplus \mathrm{id}_{kw}$. The form $q|_W$ is nondegenerate, so $(K_n)_w \cong K_{n-1}$ by the lemma.

*From the stabilizer to the group.* Let a group $G$ act transitively on an irreducible variety $X$, with a connected stabilizer $G_x$. Let $g_1, \dots, g_r$ represent the cosets of $G^\circ$. Since $G^\circ$ is normal, the $G^\circ$-orbits are the sets $g_iG^\circ x$, finitely many. Their closures cover $X$, so one of them is dense, and then $G^\circ x$ is dense, since $g_i$ acts as an automorphism of $X$. By @prop:lnag-orbit, $G^\circ x$ is open in its closure $X$, so all the sets $g_iG^\circ x$ are open. They are disjoint and cover the irreducible $X$, so $G^\circ x = X$. For $g \in G$ choose $h \in G^\circ$ with $gx = hx$. The group $G_x$ is irreducible and contains $e$, so $G_x \subseteq G^\circ$. Then $h^{-1}g \in G_x \subseteq G^\circ$, so $g \in G^\circ$, and $G$ is connected.

*Induction.* $K_1 = \{1\}$, since $\mathrm{O}(q_1) = \{\pm 1\}$. For $n \ge 2$ the stabilizer $(K_n)_w \cong K_{n-1}$ is connected by induction, so $K_n$ is connected. For $n = 2$ we get $K_2 = T$, as in @ex:lnag-o2. A connected subgroup lies in $\mathrm{O}(q_n)^\circ$, and a closed subgroup of finite index contains it (@thm:lnag-identity-component). So $K_n = \mathrm{O}(q_n)^\circ = \mathrm{SO}_n$.
:::

::: solution exr:lnag-borel-derived
1. The map $B_n \to D_n$ that keeps the diagonal is a homomorphism with the kernel $U_n$, since the diagonal of a product of upper triangular matrices is the product of the diagonals. The group $D_n$ is commutative, so each commutator lies in $U_n$, and $(B_n, B_n) \subseteq U_n$. Conversely let $i < j$, $b \in k$ and $t = \operatorname{diag}(t_1, \dots, t_n)$. Then for every $a \in k$
$$ t(1 + aE_{ij})t^{-1}(1 + aE_{ij})^{-1} = (1 + (t_i/t_j)aE_{ij})(1 - aE_{ij}) = 1 + (t_i/t_j - 1)aE_{ij} . $$
Since $k$ is infinite, we can choose $t$ with $t_i/t_j \neq 1$. With $a = b/(t_i/t_j - 1)$ we get $1 + bE_{ij}$. These matrices generate $U_n$: left multiplication by $1 + cE_{il}$ adds $c$ times row $l$ to row $i$, and with $l = i + 1, \dots, n$ in turn this clears row $i$ of $u \in U_n$. So $U_n \subseteq (B_n, B_n)$.
2. The only element of $\mathbb{F}_2^\times$ is $1$. So $B_2(\mathbb{F}_2) = U_2(\mathbb{F}_2)$ has two elements, it is commutative, and its commutator group is trivial, while $U_2(\mathbb{F}_2)$ is not. The step that fails is the choice of $t$ with $t_i/t_j \neq 1$. The function `DerivedOrder` of `examples/A11/lie` finds the orders $1$ against $2$ for $n = 2$ and $2$ against $8$ for $n = 3$ over $\mathbb{F}_2$. Over $\mathbb{F}_3$ it finds equality for $n = 2, 3$, and over $\mathbb{F}_5$ for $n = 2$.
:::

::: solution exr:lnag-ad-eigenvalues
1. Here $g^{-1}$ has the rows $(a^{-1}, -b)$ and $(0, a)$. By @prop:lnag-ad, $\operatorname{Ad}(g)X = gXg^{-1}$, and a direct computation gives
$$ \operatorname{Ad}(g)e = a^2e , \qquad \operatorname{Ad}(g)h = h - 2ab\,e , \qquad \operatorname{Ad}(g)f = a^{-2}f + a^{-1}b\,h - b^2e . $$
So the matrix of $\operatorname{Ad}(g)$ in the basis $e, h, f$ is upper triangular with the diagonal $a^2, 1, a^{-2}$.
2. Let $v$ be an eigenvector of $g$ for $a$, and complete it to a basis $v, w$ with $\det(v, w) = 1$. The matrix $P$ with the columns $v$ and $w$ lies in $\mathrm{SL}_2$, and $g' = P^{-1}gP$ has the rows $(a, b)$ and $(0, a^{-1})$ for some $b$. Then $\operatorname{Ad}(g) = \operatorname{Ad}(P)\operatorname{Ad}(g')\operatorname{Ad}(P)^{-1}$, since $\operatorname{Ad}$ is a homomorphism. So $\operatorname{Ad}(g)$ and $\operatorname{Ad}(g')$ have the same eigenvalues, and part 1 gives them.
3. For $a = b = 1$ part 1 gives the columns $(1, 0, 0)$, $(-2, 1, 0)$ and $(-1, 1, 1)$. This is $\operatorname{Ad}(u)$ in @eq:lnag-ad-sl2.
:::

::: solution exr:lnag-nilpotent-orbits
1. Let $P^{-1}NP$ be a sum of Jordan blocks. Let $J$ be one block of size $r$, with $Je_1 = 0$ and $Je_i = e_{i-1}$, and let $D = \operatorname{diag}(1, t, \dots, t^{r-1})$. Then $D^{-1}JDe_i = t^{i-1}D^{-1}e_{i-1} = te_{i-1}$, so $D^{-1}JD = tJ$. Doing this in each block shows that $tN$ lies in the orbit $GN$. So $GN$ contains $k^\times N$. The set $k^\times N$ is a nonempty open subset of the irreducible line $kN$, so its closure is $kN$, and it contains $0$. So $0$ lies in the closure of $GN$. For $N \neq 0$ the orbit does not contain $0$, so it is not closed. The orbit $\{0\}$ is closed.
2. The stabilizer of $N$ is $C(N) \cap \mathrm{GL}_n$, the open subset $\det \neq 0$ of the linear space $C(N)$. It contains $1$, so it is not empty, and it has the dimension $\dim C(N)$ (@thm:vdim-trdeg). By @cor:lnag-orbit-dimension the orbit has the dimension $n^2 - \dim C(N)$.
3. Let $N = J$ be one block of size $n$, and let $Y \in C(N)$. Write $Ye_n = \sum_i c_ie_i = q(N)e_n$ with $q(N) = \sum_i c_iN^{n-i}$. Both $Y$ and $q(N)$ commute with $N$, so they agree on each $N^je_n = e_{n-j}$, and $Y = q(N)$. The matrices $1, N, \dots, N^{n-1}$ are linearly independent, since $N^je_n = e_{n-j}$. So $\dim C(N) = n$, and the orbit has the dimension $n^2 - n$ by part 2.
:::

::: solution exr:lnag-finite-kernel-surjective
By @thm:lnag-homomorphism-dimension, $\dim \varphi(G) = \dim G - \dim \ker \varphi = \dim G$, since a finite set has dimension $0$. By @prop:lnag-image, $\varphi(G)$ is a closed subgroup, and it is irreducible as the image of the irreducible $G$. A proper irreducible closed subset of the irreducible $H$ has a smaller dimension, since a chain in it extends by $H$. So $\varphi(G) = H$. For the example, the map $t \mapsto (t, 1)$ is injective, and both groups have dimension $1$. Its image $\mathbb{G}_m \times \{1\}$ is the identity component of $\mathbb{G}_m \times \mu_2$, of index $2$, so the map is not onto.
:::

::: solution exr:lnag-nilpotent-compute
The call `NilpotentOrbits(4)` returns one orbit for each partition of $4$. The test `TestNilpotentOrbits` checks the centralizers against $\sum_j (\lambda'_j)^2$ for $n \le 5$. The values are in the table.

| $\lambda$ | $\lambda'$ | $\dim C(N)$ | $\dim$ orbit |
| --- | --- | --- | --- |
| $(4)$ | $(1, 1, 1, 1)$ | $4$ | $12$ |
| $(3, 1)$ | $(2, 1, 1)$ | $6$ | $10$ |
| $(2, 2)$ | $(2, 2)$ | $8$ | $8$ |
| $(2, 1, 1)$ | $(3, 1)$ | $10$ | $6$ |
| $(1, 1, 1, 1)$ | $(4)$ | $16$ | $0$ |

For $n = 3$ the call `NilpotentOrbits(3)` gives the centralizers $3$, $5$ and $9$ and the orbits $6$, $4$ and $0$, as in @ex:lnag-nilpotent-dimension; the test `TestComputeGL3` checks these. For $\lambda = (2, 2)$ let $N = J_2 \oplus J_2$, with $J_2 = E_{12}$ in $\mathfrak{gl}_2$. Write $Y$ in $2 \times 2$ blocks $Y_{ab}$. Then $YN = NY$ says $Y_{ab}J_2 = J_2Y_{ab}$ for all four blocks. A matrix $Z$ with $ZJ_2 = J_2Z$ has the rows $(z, z')$ and $(0, z)$, a space of dimension $2$. So $\dim C(N) = 4 \cdot 2 = 8$, and the orbit has the dimension $16 - 8 = 8$. The largest orbit has the dimension $12 = n^2 - n$, as @exr:lnag-nilpotent-orbits says.
:::

::: solution exr:lnag-intersection-char-p
1. $J = (y - x^p) + (y) = (y, x^p)$, and $k[x, y]/J = k[x]/(x^p)$. The group scheme $M$ has the points $M(R) = \{ (r, 0) : r \in R,\ r^p = 0 \}$ in each $k$-algebra $R$, with the addition of $\mathbb{G}_a^2$. This is $\alpha_p$ on the first coordinate.
2. Step 1 holds: $\operatorname{Lie}(M)$ is the set of the derivations that kill $y$ and $x^p$, that is, $k\,\partial_x = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. Step 2 fails: $M$ is not smooth, since $k[x]/(x^p)$ has the nilpotent element $x \neq 0$. @thm:agsc-cartier needs characteristic $0$, and $\alpha_p$ is not smooth. In Step 3 the set of the points of $M$ is still $H \cap K = \{0\}$. But $J$ is not radical, so $J \neq J_{H \cap K} = (x, y)$, and $M$ is not the group scheme of $H \cap K$. So $\operatorname{Lie}(H \cap K) = 0$, while $\operatorname{Lie}(H) \cap \operatorname{Lie}(K) = k\,\partial_x$.
3. $H \cap K$ is the set of the $c \cdot 1$ with $c^2 = 1$. For $p = 2$ this is $\{1\}$, so $\operatorname{Lie}(H \cap K) = 0$. We have $\operatorname{Lie}(H) = k \cdot 1$, since $H \cong \mathbb{G}_m$, and $\operatorname{Lie}(K) = \mathfrak{sl}_2$ (@ex:lnag-lie-classical). Since $\operatorname{tr}(c \cdot 1) = 2c = 0$, the intersection is $k \cdot 1 \neq 0$.
:::

::: solution exr:lnag-u3-derived
1. The map $\pi \colon U_3 \to \mathbb{G}_a^2$, $u \mapsto (u_{12}, u_{23})$, is a homomorphism, since $(uv)_{12} = u_{12} + v_{12}$ and $(uv)_{23} = u_{23} + v_{23}$. Its kernel is $Z$, and $\mathbb{G}_a^2$ is commutative, so each commutator lies in $Z$. Each $z = 1 + sE_{13}$ is central in $U_3$, since $E_{13}M = ME_{13} = 0$ for each strictly upper triangular $M$. Write $xx' = (x, x')\,x'x$ with $(x, x') = 1 + sE_{13}$. The $(1, 3)$ entries give $b + b' + ac' = s + b' + b + a'c$, so $s = ac' - a'c$. With $a = 1$, $c = 0$, $a' = 0$ and $c' = s$ every element of $Z$ is a commutator, so $(U_3, U_3) = Z$. If $u$ is central, then $u$ commutes with $1 + E_{12}$ and $1 + E_{23}$, and the formula gives $u_{23} = u_{12} = 0$. So $Z$ is the centre, and it is isomorphic to $\mathbb{G}_a$, of dimension $1$.
2. Let $U^{(2)}$ be the set of the $u \in U_n$ with $u_{i, i+1} = 0$ for all $i$. The map $u \mapsto (u_{12}, u_{23}, \dots, u_{n-1, n})$ is a homomorphism $U_n \to \mathbb{G}_a^{n-1}$ with the kernel $U^{(2)}$, so $(U_n, U_n) \subseteq U^{(2)}$. For $i < j < l$ let $A = aE_{ij}$ and $B = bE_{jl}$. Then $A^2 = B^2 = BA = 0$ and $AB = abE_{il}$, and expanding gives
$$ (1 + A)(1 + B)(1 - A)(1 - B) = 1 + abE_{il} . $$
For $l \ge i + 2$ take $j = i + 1$; so each $1 + cE_{il}$ with $l \ge i + 2$ is a commutator. These matrices generate $U^{(2)}$: for $u \in U^{(2)}$, adding multiples of the rows $l = i + 2, \dots, n$ in turn to row $i$ clears row $i$, and these steps do not change the entries $(i, i+1)$. So $(U_n, U_n) = U^{(2)}$. It is an affine space in the coordinates $u_{il}$ with $l \ge i + 2$, of dimension $n(n - 1)/2 - (n - 1) = (n - 1)(n - 2)/2$.
:::

::: solution exr:lnag-generation-subgroups
1. Apply @prop:lnag-generation to the inclusions $H_i \to G$. Each $H_i$ is connected, so it is irreducible, and it contains $e$. So $H$ is closed and connected, and $H = H_{a_1}^{\sigma_1} \cdots H_{a_m}^{\sigma_m}$ with $m \le 2\dim H$. Since $H_i^{-1} = H_i$, the signs do not matter.
2. The proof of @prop:lnag-generation gives one word $\mathbf a = (a_1, \dots, a_r)$ with $r \le \dim H$ and $H = Y_{\mathbf a}Y_{\mathbf a}$. Here each letter stands for a set $H_i$ or $H_i^{-1}$, and both are $H_i$. So $H = H_{a_1} \cdots H_{a_r}H_{a_1} \cdots H_{a_r}$, and the $r$ groups $H_{a_1}, \dots, H_{a_r}$ generate $H$.
3. A product in $UU^-U$ is
$$ (1 + aE_{12})(1 + bE_{21})(1 + cE_{12}) = \begin{pmatrix} 1 + ab & a + c(1 + ab) \\ b & 1 + bc \end{pmatrix} . $$
Let $g \in \mathrm{SL}_2$ have the rows $(x, y)$ and $(z, w)$ with $z \neq 0$. Take $b = z$, $a = (x - 1)/z$ and $c = (w - 1)/z$. The diagonal entries are $x$ and $w$, and the $(1, 2)$ entry is $a + cx = (xw - 1)/z = y$. So $UU^-U$ contains the open set $z \neq 0$. The group $\mathrm{SL}_2$ is connected (@ex:lnag-sl-connected), so @lem:lnag-uv gives $\mathrm{SL}_2 = (UU^-U)(UU^-U) = UU^-UU^-U$, since $UU = U$. The set $UU^-U$ is not all of $\mathrm{SL}_2$ by itself: for $z = 0$ it gives only the matrices $1 + (a + c)E_{12}$.
:::

::: solution exr:lnag-trace-lean
```lean
import Mathlib

example (n : Type) [Fintype n] [DecidableEq n] (X Y : Matrix n n ℚ) :
    Matrix.trace ⁅X, Y⁆ = 0 := by
  rw [Ring.lie_def, Matrix.trace_sub, Matrix.trace_mul_comm, sub_self]
```

The lemma `Ring.lie_def` unfolds the bracket of a ring to $XY - YX$. Then `Matrix.trace_sub` and `Matrix.trace_mul_comm` give $\operatorname{tr}(YX) - \operatorname{tr}(YX)$, which is $0$. Mathlib also has the statement as `LieAlgebra.matrix_trace_commutator_zero n ℚ X Y`.
:::
