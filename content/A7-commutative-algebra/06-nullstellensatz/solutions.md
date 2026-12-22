---
title: Solutions
---

## Check yourself

::: answer chk:nlst-opening
1. The difference of the two polynomials is $3$. So $1 = \tfrac13 (x^2 + y^2 - 1) - \tfrac13 (x^2 + y^2 - 4)$.
2. At a common zero $x = 2$ and $y^2 = -3$, which is impossible for real $y$. There is no certificate with real coefficients, since $(2, i\sqrt 3)$ is a common zero in $\mathbb{C}^2$, and @eq:nlst-certificate would fail there.
3. For example $(x^2 - 2)$ in $\mathbb{Q}[x]$ and $(x^2 + x + 1)$ in $\mathbb{F}_2[x]$. The second polynomial has the value $1$ at $0$ and at $1$.
:::

::: answer chk:nlst-zariski
1. Setting $y = x$ gives $\mathbb{Q}[x]/(x^2 + 1) \cong \mathbb{Q}(i)$, of degree $2$ over $\mathbb{Q}$.
2. Inverting $x$ in $k[x]_{(x)}$ gives the field $k(x)$. If $k[x]_{(x)}$ were an affine algebra, then $k(x) = k[x]_{(x)}[1/x]$ would be one too. By Zariski's lemma it would be a finite extension of $k$, but $x$ is not algebraic over $k$.
3. It is used to show that $P[1/f]$ is a field. For an integral extension of domains, @prop:intx-field takes the field $K$ on top to a field at the bottom.
:::

::: answer chk:nlst-weak
1. The two equations have the solution $x = 2$, $y = 1$. So it is the point $(2, 1)$.
2. The four points $(\pm\sqrt 2, \pm\sqrt 3)$, with independent signs.
3. $(y^2 + 1, x - y - 1)$. Both generators vanish at both points. The quotient is $\mathbb{R}[y]/(y^2 + 1) \cong \mathbb{C}$, so the ideal is maximal.
:::

::: answer chk:nlst-strong
1. $\operatorname{rad}(x^2y^3) = (xy)$, since $\mathbb{C}[x, y]$ is a unique factorization domain. By the strong Nullstellensatz this is $I(V(J))$.
2. We have $x^2 \in J$. So the identity shows that $1 \in (J, 1 - tx)$, and @lem:nlst-rabinowitsch gives $x \in \operatorname{rad}(J)$. Substituting $t = 1/x$ and multiplying by $x^2$ gives $x^2 \in J$. The exponent is the degree in $t$ of the coefficient $t^2$ of $x^2$.
3. An irreducible $f$ generates a prime ideal, which is radical. So $(f) = I(V(f)) = I(V(g)) = (g)$. Generators of the same principal ideal of a domain differ by a unit, and the units of $k[x, y]$ are the nonzero constants.
:::

::: answer chk:nlst-normalization
1. Yes. The equation $x^3 - y^2 = 0$ is monic in $x$, so $1, x, x^2$ is a basis over $k[y]$.
2. The part of degree $3$ is $x^2y + xy^2$, with the value $c^2 + c$ at $(c, 1)$. So $c = 1$ works. The substitution $x \mapsto x + y$ gives $2y^3 + 3xy^2 + x^2y + 1$, and we divide by $2$.
3. The ring is finite over $k[y]$ with the basis $1, x$, and $y$ is transcendental over $k$. So $d = 1$. The variety consists of the lines $x = 0$ and $x = 1$, and two points $(0, b)$ and $(1, b)$ lie over each $b$.
:::

::: answer chk:nlst-dimension
1. The polynomial $xz - y^2$ is irreducible, so by @cor:nlst-polynomial-dimension the dimension is $2$. The classes of $(xz - y^2) \subsetneq (x, y) \subsetneq (x, y, z)$ form a chain of length $2$, which is maximal.
2. It is one point. A domain of dimension $0$ is a field, and an affine algebra over $\mathbb{C}$ that is a field is $\mathbb{C}$. So $I(X)$ is a maximal ideal.
3. By @eq:nlst-height-dim, $\dim A/\mathfrak{p} = 5 - 2 = 3$, and every maximal chain of $A/\mathfrak{p}$ has length $3$.
:::

::: answer chk:nlst-jacobson
1. Yes, since $\mathbb{Z}[1/6]$ is generated over $\mathbb{Z}$ by one element. The ring $\mathbb{Z}_{(2)}[x]/(2x - 1) \cong \mathbb{Z}_{(2)}[1/2] = \mathbb{Q}$ is a field. The preimage of its maximal ideal $(0)$ in $\mathbb{Z}_{(2)}$ is $(0)$, which is not maximal. So $\mathbb{Z}_{(2)}$ is not a Jacobson ring, by part 2 of @prop:nlst-jacobson.
2. For example $(3, x^2 + 1)$ and $(2, x^3 + x + 1)$. The polynomials have degree $2$ and $3$ and no root modulo $3$ and $2$, so they are irreducible there.
3. Let $\mathfrak{p}$ be a prime. It is the intersection of finitely many maximal ideals $\mathfrak{m}_1, \dots, \mathfrak{m}_r$, with $r \geq 1$. Then $\mathfrak{m}_1 \cdots \mathfrak{m}_r \subseteq \mathfrak{p}$, so some $\mathfrak{m}_i \subseteq \mathfrak{p}$, and $\mathfrak{p} = \mathfrak{m}_i$.
:::

::: answer chk:nlst-effective
1. There are $\binom{8}{2} = 28$ monomials of degree at most $6$. So there are $2 \cdot 28 = 56$ unknowns.
2. $1 = y^2 \cdot x^2 + (1 + xy)(1 - xy)$. The last product is $1 - x^2y^2$.
3. Take a certificate $1 = h_1f_1 + h_2f_2$ and divide $h_1 = qf_2 + g_1$ with $\deg g_1 < \deg f_2$. With $g_2 = h_2 + qf_1$ we get $1 = g_1f_1 + g_2f_2$. Now $g_2f_2 = 1 - g_1f_1$ has degree less than $\deg f_1 + \deg f_2$. So $\deg g_2 < \deg f_1$.
:::

## Exercises

::: solution exr:nlst-real-curve
For real $a$ and $b$ we have $a^2 + b^2 + 1 \geq 1$, so there is no real zero. By @prop:pring-degree of A4, a nonzero multiple of a polynomial of degree $2$ has degree at least $2$. So $1$ is not in the ideal.

As a polynomial in $y$ over the unique factorization domain $\mathbb{R}[x]$, $y^2 + (x^2 + 1)$ is monic. If it were reducible, it would be a product of two monic factors of degree $1$ in $y$. Then $-(x^2 + 1) = p^2$ for some $p \in \mathbb{R}[x]$. But $p(0)^2 = -1$ is impossible. So the polynomial is irreducible, and in a unique factorization domain it generates a prime ideal.
:::

::: solution exr:nlst-real-line
The ring $\mathbb{R}[x]$ is a principal ideal domain that is not a field, so its maximal ideals are the ideals $(f)$ with $f$ monic and irreducible. A real polynomial of degree at least $1$ has a complex root $\alpha$. If $\alpha$ is real, then $f = x - \alpha$. If not, then $f$ is divisible by $(x - \alpha)(x - \bar\alpha)$, which has real coefficients, so $f$ equals it. Hence the other maximal ideals are $(x^2 + bx + c)$ with $b^2 < 4c$. Such an ideal belongs to the pair of its roots $\bigl(-b \pm i\sqrt{4c - b^2}\bigr)/2$.
:::

::: solution exr:nlst-parabola
Let $f \in I(X)$. Division by $y - x^2$, which is monic in $y$, gives $f = q \cdot (y - x^2) + r(x)$. For every $a \in k$ we get $0 = f(a, a^2) = r(a)$. A nonzero polynomial has finitely many roots and $k$ is infinite, so $r = 0$. Hence $I(X) = (y - x^2)$. The homomorphism $k[x, y] \to k[x]$ with $x \mapsto x$ and $y \mapsto x^2$ is onto with the same kernel, by the same division. So $k[X] \cong k[x]$.

For $k = \mathbb{F}_2$ the step from $r(a) = 0$ for all $a$ to $r = 0$ fails. The polynomial $x^2 + x$ vanishes at $0$ and at $1$. It lies in $I(X)$ but not in $(y - x^2)$.
:::

::: solution exr:nlst-residue-fields
1. If $B = k[b_1, \dots, b_m]$, then the classes of the $b_i$ generate $B/\mathfrak{n}$ over $k$. So it is an affine algebra and a field, and Zariski's lemma says that it is a finite extension of $k$. If $k$ is algebraically closed, the extension has degree $1$.
2. The map $A/\varphi^{-1}(\mathfrak{n}) \to B/\mathfrak{n}$ is injective and linear over $k$. So $D = A/\varphi^{-1}(\mathfrak{n})$ is a domain of finite dimension over $k$. Let $c \in D$ be nonzero. Multiplication by $c$ is a linear map $D \to D$, and it is injective since $D$ is a domain. So it is onto, and $cb = 1$ for some $b \in D$. Thus $D$ is a field, and $\varphi^{-1}(\mathfrak{n})$ is maximal.
3. The preimage contains $x^2 + 1$, which generates a maximal ideal of $\mathbb{R}[x]$. So the preimage is $(x^2 + 1)$. Both residue fields are isomorphic to $\mathbb{C}$.
:::

::: solution exr:nlst-varieties
1. From $J \subseteq \operatorname{rad}(J)$ we get $V(\operatorname{rad}(J)) \subseteq V(J)$. Let $a \in V(J)$ and $f \in \operatorname{rad}(J)$, with $f^N \in J$. Then $f(a)^N = 0$, so $f(a) = 0$. This proves equality. The same step shows that $f^N \in I(X)$ implies $f \in I(X)$, so $I(X)$ is radical.
2. Let $X = V(J)$. Every element of $J$ vanishes on $X$, so $J \subseteq I(X)$ and $V(I(X)) \subseteq V(J) = X$. The inclusion $X \subseteq V(I(X))$ holds by definition. So $V(I(X)) = X$. For a radical ideal $J$, @thm:nlst-strong gives $I(V(J)) = J$.
3. A polynomial vanishes on $X \cup Y$ exactly when it vanishes on $X$ and on $Y$. A point is a zero of $I(X) + I(Y)$ exactly when it is a zero of both ideals. So $V(I(X) + I(Y)) = X \cap Y$, and @thm:nlst-strong gives $I(X \cap Y) = \operatorname{rad}(I(X) + I(Y))$. For the parabola and the line, $I(X) + I(Y) = (y - x^2, y) = (x^2, y)$. It does not contain $x$. The intersection is the origin, with the ideal $(x, y)$.
4. Let $X \subseteq Y$. A polynomial that vanishes on $Y$ vanishes on $X$, so $I(Y) \subseteq I(X)$. Let $J \subseteq J'$. A zero of $J'$ is a zero of $J$, so $V(J') \subseteq V(J)$. Now let $X$ be irreducible. It is not empty, so $1 \notin I(X)$. If $fg \in I(X)$, then $X$ is the union of $X \cap V(f)$ and $X \cap V(g)$. One of them is $X$, so $f \in I(X)$ or $g \in I(X)$. Conversely, let $I(X)$ be prime. Then $X \neq \emptyset$. Suppose that $X = W_1 \cup W_2$ with varieties $W_1$ and $W_2$. By part 3, $I(W_1)\,I(W_2) \subseteq I(W_1) \cap I(W_2) = I(X)$. So $I(W_i) \subseteq I(X)$ for some $i$. As $W_i \subseteq X$, the two ideals are equal, and $W_i = X$ by part 2. Last, @thm:nlst-weak says that the maximal ideals are the $\mathfrak{m}_a$, and $\mathfrak{m}_a = I(\{a\})$.
:::

::: solution exr:nlst-radical
Since $x^2 \in J$ and $y \in J$, we have $(x, y) \subseteq \operatorname{rad}(J)$. The ideal $(x, y)$ is maximal and $\operatorname{rad}(J)$ is proper, so they are equal. A zero $(a, b)$ of $J$ has $a^2 = 0$ and $b = 0$, so it is the origin. Finally $k[x, y]/J \cong k[x]/(x^2)$ has the basis $1, x$.
:::

::: solution exr:nlst-hyperbola
1. In $A$ we have $y = u - x$, so $x(u - x) = 1$ and $x^2 - ux + 1 = 0$. Hence $A = k[u][x]$ is generated by $1$ and $x$ as a module over $k[u]$. We identify $A$ with $k[x, 1/x]$, where $x$ is transcendental over $k$. If $u$ were algebraic over $k$, then $x$ would be algebraic over $k(u)$ and so over $k$, a contradiction.
2. If $A$ were finite over $k[x]$, then $y = 1/x$ would be integral over $k[x]$. The ring $k[x]$ is integrally closed by @prop:intx-ufd-normal, and $1/x \notin k[x]$.
3. The equation $x^2 - ux + 1 = 0$ has the discriminant $u^2 - 4$. There is no real point over $u$ exactly when $-2 < u < 2$. In @prop:nlst-projection the field is algebraically closed. Over $\mathbb{C}$ the equation has a root for every $u$.
:::

::: solution exr:nlst-rationals
Suppose that $\mathbb{Q} = \mathbb{Z}[a_1, \dots, a_n]$, and let $c$ be a common denominator of the $a_i$. Every element of $\mathbb{Z}[a_1, \dots, a_n]$ has the form $m/c^N$. Let $p$ be a prime that does not divide $c$. If $1/p = m/c^N$, then $pm = c^N$, so $p$ divides $c$, a contradiction.

The second proof is shorter. By @prop:nlst-z-residue a field that is finitely generated as a ring is finite, and $\mathbb{Q}$ is infinite.
:::

::: solution exr:nlst-plane-line
1. A prime $\mathfrak{p}$ of $k[x, y, z]$ with $xy, xz \in \mathfrak{p}$ contains $x$, or it contains $y$ and $z$. So every prime of $A$ contains the class of $(x)$ or of $(y, z)$. These two are primes of $A$, and neither contains the other. A maximal chain cannot be extended at its lower end, so it starts with one of them.
2. The maximal chains that start with $(x)$ are the maximal chains of $A/(x) \cong k[y, z]$. By @thm:nlst-dimension they have length $2$. Those that start with $(y, z)$ are the maximal chains of $k[x]$, of length $1$.
3. The ideal $(x, y - 1, z)$ contains $(x)$ but not $(y, z)$, since it does not contain $y$. All chains that end at it start with $(x)$ or can be extended to do so. Its height is its height in $k[y, z]$, which is $2$. The ideal $(x - 1, y, z)$ contains only $(y, z)$, and it has height $1$. The ideal $(x, y, z)$ contains both. The longest chains to it have length $2$, so its height is $2$.
:::

::: solution exr:nlst-zariski
1. Let $K = k[a_1]$ be a field. If $a_1$ were transcendental over $k$, then $k[a_1]$ would be a polynomial ring, which is not a field. So $a_1$ is algebraic, and $K$ is a finite extension of $k$.
2. The field $K$ contains $k(a_1)$, and $K = k(a_1)[a_2, \dots, a_n]$ has $n - 1$ generators over $k(a_1)$. By induction it is a finite extension of $k(a_1)$. If $a_1$ is algebraic over $k$, then $k(a_1)$ is finite over $k$, and so is $K$, by the tower law.
3. By part 2 each $a_j$ with $j \geq 2$ is algebraic over $k(a_1)$, the field of fractions of $k[a_1]$. By @lem:intx-denominators there is a nonzero $f_j \in k[a_1]$ such that $f_j a_j$ is integral over $k[a_1]$. Let $f = f_2 \cdots f_n$. An element $z \in K$ is a polynomial in $a_2, \dots, a_n$ with coefficients in $k[a_1]$. Let $N$ be its total degree in $a_2, \dots, a_n$. Then $f^N z$ is a polynomial in $fa_2, \dots, fa_n$ with coefficients in $k[a_1]$. So it is integral over $k[a_1]$.
4. An irreducible factor $g$ of $1 + a_1f$ does not divide $f$. By part 3 some $f^N/g$ is integral over $k[a_1]$. It lies in $k(a_1)$, and $k[a_1]$ is integrally closed, so $f^N/g \in k[a_1]$. Thus $g$ divides $f^N$, and since $g$ is prime, it divides $f$, a contradiction. So $a_1$ is algebraic over $k$, and part 2 finishes the proof.
:::

::: solution exr:nlst-strong
1. A common zero $(a, c)$ would have $a \in V(J)$, so $f(a) = 0$. Then $1 - tf$ has the value $1 - cf(a) = 1$ at $(a, c)$, a contradiction.
2. By the weak form, $1 = \sum_i g_if_i + h\,(1 - tf)$ with $g_i, h \in P[t]$. For each element $u$ of the field $k(x_1, \dots, x_n)$ there is a homomorphism $P[t] \to k(x_1, \dots, x_n)$ that fixes $P$ and sends $t$ to $u$. We take $u = 1/f$, which exists as $f \neq 0$. This gives $1 = \sum_i g_i(x_1, \dots, x_n, 1/f)f_i$. Multiply by $f^N$, where $N$ is at least the degree in $t$ of every $g_i$. The result is an identity in $P$ that shows $f^N \in J$.
3. At a zero of $J$, one coordinate is $0$ by $xy = 0$, and then the other is $0$ by $x^2 + y^2 = 0$. So $V(J)$ is the origin, where $x + y$ vanishes. Since $f^2 = (x^2 + y^2) + 2xy$, a certificate is
$$ 1 = t^2 \cdot (x^2 + y^2) + 2t^2 \cdot xy + (1 + tf)(1 - tf) . $$
The substitution $t = 1/f$ and multiplication by $f^2$ give $f^2 = (x^2 + y^2) + 2xy \in J$. The exponent $1$ is not enough, since a nonzero element of $J$ has degree at least $2$.
:::

::: solution exr:nlst-normalization
1. For $n = 1$ a nonzero polynomial has finitely many roots, and $k$ is infinite. For $n \geq 2$ write $g = \sum_i g_i x_n^i$ with $g_i \in k[x_1, \dots, x_{n-1}]$. Some $g_i$ is not zero, so by induction $g_i(c') \neq 0$ for some $c' \in k^{n-1}$. Then $g(c', x_n)$ is a nonzero polynomial in one variable, and it has a nonzero value at some $c_n$. Over $\mathbb{F}_q$ the polynomial $x^q - x$ vanishes at every point.
2. Let $e$ be the total degree of $f$, and let $f_e$ be its part of degree $e$. Then $e \geq 1$, since $A \neq 0$. By part 1 there is $c \in k$ with $f_e(c, 1) \neq 0$. Put $b = a_1 - ca_2$. Then $0 = f(b + ca_2, a_2)$ is a polynomial in $a_2$ over $k[b]$ of degree $e$, and its leading coefficient is the constant $f_e(c, 1)$. So $A = k[b][a_2]$ is finite over $k[b]$. If $b$ is transcendental over $k$, then $d = 1$ and $y_1 = b$. If $b$ is algebraic over $k$, then $k[b]$ is finite over $k$, and so is $A$. Then $d = 0$.
3. Put $u = x - z$ and $v = y - z$. The relation becomes $(u + z)(v + z)z = 1$, that is,
$$ z^3 + (u + v)z^2 + uvz - 1 = 0 . $$
So $A \cong \mathbb{Q}[u, v][z]/(z^3 + (u + v)z^2 + uvz - 1)$. The polynomial is monic in $z$, so $A$ has the basis $1, z, z^2$ over $\mathbb{Q}[u, v]$. In particular $u$ and $v$ are algebraically independent, and $\mathbb{Q}[u, v]$ is a normalization.
:::

::: solution exr:nlst-z-residue
1. In characteristic $p$ the field $L$ contains $\mathbb{F}_p$, and $L = \mathbb{F}_p[a_1, \dots, a_n]$. By Zariski's lemma it is a finite extension of $\mathbb{F}_p$, so it has finitely many elements.
2. In characteristic $0$ the field $L$ contains $\mathbb{Q}$, and $L = \mathbb{Q}[a_1, \dots, a_n]$ is a finite extension of $\mathbb{Q}$ by Zariski's lemma. By @lem:intx-denominators there are nonzero integers $c_i$ such that $c_ia_i$ is integral over $\mathbb{Z}$. Let $c = c_1 \cdots c_n$. Then every $a_i$ is integral over $\mathbb{Z}[1/c]$, and so is $L$, by @prop:intx-tower.
3. By @prop:intx-field the ring $\mathbb{Z}[1/c]$ is a field. But a prime $p$ that does not divide $c$ has no inverse in it, by the first proof in @exr:nlst-rationals. So $L$ has positive characteristic $p$, and it is finite. For a maximal ideal $\mathfrak{n}$ of $\mathbb{Z}[x_1, \dots, x_n]$ this applies to $L = \mathbb{Z}[x_1, \dots, x_n]/\mathfrak{n}$. The kernel of $\mathbb{Z} \to L$ is $\mathfrak{n} \cap \mathbb{Z} = (p)$.
:::

::: solution exr:nlst-degree-three
1. At a common zero, $x^d = 0$ gives $x = 0$. Then $f_2 = 0$ gives $y^d = 0$, so $y = 0$. But then $f_3 = 1$.
2. Put $z = 1/t$. From $f_3 = 0$ we get $y = t^{d-1}$. From $f_2 = 0$ we get $x = y^d t^{d-1} = t^{d(d-1) + (d-1)} = t^{d^2-1}$. So $a = d^2 - 1$ and $b = d - 1$.
3. The substitution turns the certificate into
$$ 1 = g_1(t^{d^2-1}, t^{d-1}, 1/t) \cdot t^{d(d^2-1)} . $$
So $t^{-(d^3-d)}$ occurs in the first factor. A monomial $x^\alpha y^\beta z^\gamma$ becomes $t^{(d^2-1)\alpha + (d-1)\beta - \gamma}$. Hence some monomial of $g_1$ has $\gamma \geq d^3 - d$, and $\deg g_1 \geq d^3 - d$. So $\deg(g_1f_1) \geq d^3$. For $d \geq 3$ this is the bound $\max(3, d)^3$ of @eq:nlst-kollar, so that bound cannot be improved for $n = 3$. For $d = 2$ the example needs degree $8$, and the bound is $27$.
:::

::: solution exr:nlst-hilbert
1. A nonzero $f \in J$ is not constant, as $J$ is proper. The field $k$ is infinite, so part 1 of @lem:nlst-monic gives a linear change of variables after which $f$ has the form $c\,x_n^e + \dots$ with $c \neq 0$ and $e \geq 1$, the total degree of $f$. The change is an automorphism of $P$. It moves the zeros of ideals by an invertible linear map of $k^n$, so we may prove the statement for the changed ideal. Put $g = f/c$. The ideal $J'$ does not contain $1$, so it is proper. By assumption it has a zero $a'$. For $n = 1$ we have $P' = k$ and $J' = (0)$, and $k^0$ is one point.
2. The first $e$ rows of the Sylvester matrix hold the coefficients of $x_n^{e-1}f, \dots, x_nf, f$, and the last $s$ rows those of $x_n^{s-1}g, \dots, g$. The columns belong to the powers $x_n^{s+e-1}, \dots, x_n, 1$. Multiply each column by its power of $x_n$, and add all of them to the last column. This does not change the determinant, and the entries of the last column become $x_n^{e-1}f, \dots, f, x_n^{s-1}g, \dots, g$. Expand along this column. So $R$ is a combination of $f$ and $g$ with coefficients in $P$, and $R \in J$. Its entries were in $P'$ at the start, so $R \in J \cap P' = J'$.
3. Then $f_0(a') = 1$ and $f_i(a') = 0$ for $i \geq 1$. Let $I_e$ be the identity matrix of size $e$. At $a'$ the matrix is
$$ \begin{pmatrix} 0 & I_e \\ T & U \end{pmatrix} , $$
where $T$ has size $s$. The matrix $T$ is upper triangular with ones on the diagonal, since $g$ is monic. So $R(a') = \pm 1$. But $R \in J'$ and $a'$ is a zero of $J'$, so $R(a') = 0$, a contradiction.
4. The substitution $x_i \mapsto a'_i$ for $i < n$ is a homomorphism from $P$ onto $k[x_n]$. So the polynomials $f(a', x_n)$ with $f \in J$ form an ideal of $k[x_n]$. Every $f \in J$ can be written with some $s \geq 1$, so by part 3 the ideal does not contain $1$. It is a principal ideal $(h)$, and $h \neq 0$ since $g(a', x_n)$ is monic. So $h$ is not constant, and it has a root $b \in k$. Then $f(a', b) = 0$ for all $f \in J$, and $(a', b)$ is a zero of $J$. For $J = (0)$ every point is a zero, so this completes the induction.
:::

::: solution exr:nlst-uncountable
1. The classes of the monomials $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ span $K$, and there are countably many monomials.
2. Since $t \notin k$, each $t - c$ is nonzero in the field $K$. Suppose that $\sum_{j=1}^r \lambda_j/(t - c_j) = 0$ with distinct $c_j$ and $\lambda_1 \neq 0$. Multiply by $\prod_j (t - c_j)$. Then $p(t) = 0$ for the polynomial
$$ p(z) = \sum_{j=1}^r \lambda_j \prod_{i \neq j} (z - c_i) \in k[z] . $$
We have $p(c_1) = \lambda_1 \prod_{i \neq 1}(c_1 - c_i) \neq 0$, so $p \neq 0$. Hence $t$ is algebraic over $k$. As $k$ is algebraically closed, $t \in k$, a contradiction.
3. Let $v_1, v_2, \dots$ span $K$. Each element $1/(t - c)$ lies in the span of $v_1, \dots, v_N$ for some $N$. For a fixed $N$ this span contains at most $N$ of these elements, as they are linearly independent. So there are only countably many of them, while $k$ is uncountable. Hence no such $t$ exists, and $K = k$. So for every maximal ideal $\mathfrak{m}$ of $P$ there are $a_i \in k$ with $x_i - a_i \in \mathfrak{m}$, and $\mathfrak{m} = \mathfrak{m}_a$ as in the text.
4. The algebraic closure of $\mathbb{Q}$ is countable. So the family in part 2 is countable, and part 3 gives no contradiction.
:::

::: solution exr:nlst-compute
For $h = y^2$ there is nothing with $N = 0$. With $N = 1$ the program prints $u = 1$ and $v = -x - 1$. Indeed
$$ (x^2 + y^2 - 1) - (x + 1)(x - 1) = y^2 . $$
For $h = y$ it finds nothing with $N \leq 4$. This proves nothing about larger $N$. For a proof, set $x = 1$. This sends $f$ to $y^2$ and $g$ to $0$, so every element of $(f, g)$ becomes a multiple of $y^2$. The polynomial $y$ stays $y$, which is not such a multiple.

So $(f, g) = (x - 1, y^2)$. The only common zero is $(1, 0)$. The radical contains $x - 1$ and $y$, which generate a maximal ideal, so $\operatorname{rad}(f, g) = (x - 1, y)$.
:::

::: solution exr:nlst-lean
The hypothesis says that $f$ lies in the vanishing ideal of the zero locus of $J$. The library theorem rewrites this ideal as the radical of $J$, and membership in the radical means that a power of $f$ lies in $J$.

```lean
import Mathlib

open MvPolynomial

example {k : Type*} [Field k] [IsAlgClosed k] {n : ℕ}
    (J : Ideal (MvPolynomial (Fin n) k)) (f : MvPolynomial (Fin n) k)
    (hf : ∀ a ∈ zeroLocus k J, aeval a f = 0) : ∃ m : ℕ, f ^ m ∈ J := by
  have h : f ∈ vanishingIdeal k (zeroLocus k J) := fun a ha => hf a ha
  rw [vanishingIdeal_zeroLocus_eq_radical (K := k) J] at h
  exact h
```
:::
