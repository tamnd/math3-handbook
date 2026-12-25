---
title: Solutions
---

## Check yourself

::: answer chk:rlr-opening
1. Both. With $u = x - 4$ and $v = y - 8$ the equation $(8 + v)^2 = (4 + u)^3$ becomes $v(16 + v) = u(48 + 12u + u^2)$. Both brackets are units at the point, since $16$ and $48$ are not $0$ in $\mathbb{Q}$. So each of $u$, $v$ is a multiple of the other.
2. Two. The equation $xy = 0$ has no linear term, so it gives no relation between $x$ and $y$ modulo $\mathfrak{m}^2$.
3. The element $x - 1$. In characteristic $3$ the equation is $v(2 + v) = u^3$, and $2 + v$ is a unit. So $v = y - 1$ is a multiple of $u$. In fact $v \in \mathfrak{m}^2$, so $v$ does not generate $\mathfrak{m}$.
:::

::: answer chk:rlr-cotangent
1. The class of $p$ is a basis over $\mathbb{F}_p$. Since $p(p + 1) = p + p^2$, its class has the coordinate $1$.
2. It is $1$. The linear parts are $x$ and $0$, so $r = 1$ and $\operatorname{edim} = 2 - 1$. The ring is $k[y]/(y^3)$ with $x = -y^2$.
3. The fields. If $\mathfrak{m} = \mathfrak{m}^2$, then $\mathfrak{m} = 0$ by Nakayama's lemma, since $\mathfrak{m}$ is finitely generated.
:::

::: answer chk:rlr-regular
1. $\mathbb{Z}/p^2$ is not: its dimension is $0$ and its maximal ideal $(p)$ is not $0$. $\mathbb{Z}/p$ is a field, so it is regular.
2. The polynomials $x^2 - 2$ and $y - x$. The quotient by them is $\mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt 2)$.
3. For all $n \ge 1$. The ring $k[x, y]/(y - x^n)$ is $k[x]$, and its localization at $(x)$ is a DVR.
:::

::: answer chk:rlr-domain
1. The condition $x \notin \mathfrak{m}^2$ gives $\operatorname{edim} B = d - 1$. The condition $x \notin \mathfrak{p}$ is used twice. For the primes $\mathfrak{p}$ with $\dim A/\mathfrak{p} = d$ it gives $\dim B = d - 1$. At the end it gives $b \in \mathfrak{p}$ from $xb \in \mathfrak{p}$.
2. The nilpotent element $x$ lies in every prime. So the dimension is that of $k[y]_{(y)}$, which is $1$. The equations have no linear part, so $\operatorname{edim} A = 2$. The class of $x$ is not $0$ by the linear parts, and $x^2 = 0$. So $A$ is not a domain.
3. No. The ideal $(xz, yz)$ is $(z) \cap (x, y)$, so there are two minimal primes through the origin. The ring is not a domain.
:::

::: answer chk:rlr-graded
1. It is $\binom{2 + 2}{2} = 6$, the number of monomials of degree $2$ in three variables.
2. For $c \ne 0$. Then the lowest form is a multiple of $x$, and the graded ring is $k[x, y]/(x) \cong k[y]$. For $c = 0$ the lowest form is $y^2$, and $k[x, y]/(y^2)$ is not a domain.
3. No. For a regular local ring of dimension $1$ these numbers are $1$.
:::

::: answer chk:rlr-parameters
1. The first two. The classes $x + y$ and $x - y$ are independent, since $2 \ne 0$. The class of $x + y^2$ is that of $x$. The class of $xy$ is $0$, so the third pair fails.
2. The elements $p$ and $x$ form a regular system of parameters. The class of $x^2 - p$ is $-\bar p \ne 0$, so the first ring is regular for every $p$. The element $x^2 - p^2$ is nonzero and lies in $\mathfrak{m}^2$, so the second ring is regular for no $p$.
3. $0 \subset (p) \subset (p, x)$, with the quotients $\mathbb{Z}[x]_{(p, x)}$, $\mathbb{F}_p[x]_{(x)}$ and $\mathbb{F}_p$.
:::

::: answer chk:rlr-jacobian
1. Only the origin. In characteristic $2$ the row is $J = (y, x, 0)$. It vanishes for $x = y = 0$, and then $z = 0$.
2. $J = (2x, 2y)$. In characteristic $2$ it is $0$ everywhere. There $x^2 + y^2 - 1 = (x + y + 1)^2$, so this polynomial does not generate $I(X) = (x + y + 1)$. The theorem asks for generators of $I(X)$.
3. The ranks $0$, $1$ and $2$, since the rank is at most $n - d = 2$. The value $3$ is impossible. For the curve $\{(t^3, t^4, t^5)\}$, with $I(X) = (xz - y^2, x^3 - yz, z^2 - x^2y)$, the rank is $0$ at the origin and $2$ at the other points.
:::

::: answer chk:rlr-regular-rings
1. $\mathbb{Z}/6 \cong \mathbb{F}_2 \times \mathbb{F}_3$ is regular, since its localizations are the fields $\mathbb{F}_2$ and $\mathbb{F}_3$. $\mathbb{Z}/4$ is a local ring that is not a field, of dimension $0$. It is its own localization at $(2)$, and it is not regular.
2. The second case. The image of $\mathfrak{q}$ in $\mathbb{F}_p[x]$ is $(x^2 + 1) \ne 0$. The localization is regular of dimension $2$.
3. The quotient $B = A/(x)$ is then a DVR, so the image of $\mathfrak{p}$ in $B$ is principal.
:::

## Exercises

::: solution exr:rlr-cusp
Here $A$ is the localization of $k[x, y]/(y^2 - x^3)$ at $(x, y)$. The quotient of $A$ by $\mathfrak{m}^2 = (x^2, xy, y^2)$ is $k[x, y]/(x^2, xy, y^2, y^2 - x^3)$. The last generator lies in $(x^2, y^2)$, so it changes nothing. The quotient has the basis $1, x, y$. Its maximal ideal $\mathfrak{m}/\mathfrak{m}^2$ has the basis $x, y$, so $\operatorname{edim} A = 2$.

The polynomial $y^2 - x^3$ is irreducible: it is monic of degree $2$ in $y$, and $x^3$ is not a square in $k(x)$. So $A$ is a domain, and $0 \subset \mathfrak{m}$ is a chain of length $1$. By Krull's height theorem $\mathfrak{m}$ has height at most $2$ in $k[x, y]$. A chain of length $2$ in $A$ would give a chain of primes of length $3$ in $k[x, y]_{(x, y)}$, which starts at $0$ and goes on with $(y^2 - x^3)$. So $\dim A = 1$.
:::

::: solution exr:rlr-dvr-examples
Both rings are local principal ideal domains and not fields. The maximal ideal of $\mathbb{Z}_{(p)}$ is $(p)$, and that of $k[[x]]$ is $(x)$. The nonzero ideals are the powers of the maximal ideal, so the primes are $0$ and $\mathfrak{m}$, and the dimension is $1$. The maximal ideal has one generator, and it is not $0$, so $\operatorname{edim} = 1$ too.

A regular system of parameters is one element that generates $\mathfrak{m}$, for example $p$ and $p(p + 1)$ in $\mathbb{Z}_{(p)}$, where $p + 1$ is a unit. In $k[[x]]$ take $x$ and $x + x^2 = x(1 + x)$.
:::

::: solution exr:rlr-cone-vertex
At the origin $xz - y^2$ has the linear part $0$. So $r = 0$ and $\operatorname{edim} = 3$ by @lem:rlr-linear. The dimension is $2$, since $xz - y^2$ is a nonzero element of the domain $k[x, y, z]_{(x, y, z)}$ of dimension $3$ (@prop:hsam-hypersurface).

At $(1, 1, 1)$ put $x = 1 + u$, $y = 1 + v$ and $z = 1 + w$. Then
$$ xz - y^2 = u + w - 2v + uw - v^2 . $$
The linear part $u - 2v + w$ is not $0$ in any characteristic. So $\operatorname{edim} = 3 - 1 = 2$. The dimension is again $2$, and the ring is regular.
:::

::: solution exr:rlr-table
For $\mathbb{Z}/8$ the maximal ideal is $(2)$, and it is the only prime. So $\dim = 0$. The space $(2)/(4)$ has two elements, and $\operatorname{edim} = 1$. The ring is not regular.

The axes at $(0, 0)$ have $\operatorname{edim} = 2$, because $xy$ has no linear part. The primes of the local ring are $(x)$, $(y)$ and $(x, y)$, so $\dim = 1$. It is not regular. At $(1, 0)$ the element $x$ is a unit, so $xy = 0$ gives $y = 0$. The local ring is $k[x]_{(x - 1)}$, a DVR, with $\dim = \operatorname{edim} = 1$. It is regular.

For $k[x, y]/(x^2, xy)$ at the origin the linear parts are $0$ and $\operatorname{edim} = 2$. The element $x$ is nilpotent, so the primes are those of $k[y]_{(y)}$, and $\dim = 1$. It is not regular.
:::

::: solution exr:rlr-polynomial-local
1. The field $K_1 = \mathbb{Q}[x]/(x^2 - 2)$ is $\mathbb{Q}(\sqrt 2)$, so $h_1 = x^2 - 2$. The polynomial $y^2 - 3$ is irreducible over $\mathbb{Q}(\sqrt 2)$: if $(a + b\sqrt 2)^2 = 3$ with $a, b \in \mathbb{Q}$, then $ab = 0$, and $a^2 = 3$ or $2b^2 = 3$, which are impossible in $\mathbb{Q}$. So $h_2 = y^2 - 3$ and $K_2 = \mathbb{Q}(\sqrt 2, \sqrt 3)$. Since $\sqrt 6 = \sqrt 2\sqrt 3$ lies in $K_2$, the image of $\mathfrak{n}$ in $K_2[z]$ is $(z - \sqrt 6)$. It lifts to $h_3 = z - xy$, and $K_3 = K_2$. So $\mathfrak{n} = (x^2 - 2, y^2 - 3, z - xy)$.
2. The quotient of $P_i$ by $\mathfrak{n}_{i-1}P_i$ is $K_{i-1}[x_i]$, and the kernel of its map onto $K_i$ is the image of $\mathfrak{n}_i$. This is the evaluation of polynomials at the class $\alpha_i$ of $x_i$. Its kernel is not $0$, since it is a maximal ideal of $K_{i-1}[x_i]$, and this ring is not a field. By definition the monic generator is the minimal polynomial of $\alpha_i$ over $K_{i-1}$.
3. So $K_i = K_{i-1}(\alpha_i)$ has the degree of this minimal polynomial over $K_{i-1}$. Degrees multiply in the tower $k = K_0 \subseteq K_1 \subseteq \dots \subseteq K_n = P/\mathfrak{n}$. In part 1 the product is $2 \cdot 2 \cdot 1 = 4$.
:::

::: solution exr:rlr-dimension-one
1. Let $a \ne 0$. By @thm:acmp-krull-intersection, $\bigcap_n (\pi^n) = 0$. So there is a largest $r$ with $a \in (\pi^r)$. Write $a = u\pi^r$. If $u \in \mathfrak{m}$, then $a \in (\pi^{r+1})$, which is false. So $u$ is a unit.
2. By part 1 a nonzero ideal $I$ is generated by $\pi^r$ for the least $r$ that occurs among its elements. So the ideals are $(\pi^r)$ for $0 \le r \le n$. They are different: if $(\pi^r) = (\pi^{r+1})$ with $r < n$, then $\pi^r = c\pi^{r+1}$ and $\pi^r(1 - c\pi) = 0$. The second factor is a unit, so $\pi^r = 0$, which is false. A prime contains the nilpotent element $\pi$, so $\mathfrak{m}$ is the only prime and $\dim A = 0$. The chain of the $n + 1$ ideals has no refinement, so $\ell(A) = n$. Examples are $k[x]/(x^n)$ and $\mathbb{Z}/p^n$.
3. Let $A$ be a Noetherian local ring of dimension $1$. If it is regular, then it is a domain by @thm:rlr-domain, and $\mathfrak{m}$ is principal, since $\operatorname{edim} A = 1$. By @thm:dede-dvr it is a DVR. The proof of @thm:rlr-domain does not use @prop:rlr-dimension-one, so the argument is not circular. Conversely, the maximal ideal of a DVR is principal, so $\operatorname{edim} A \le 1$, and $A$ is regular.
:::

::: solution exr:rlr-quotient
1. The classes of $x + yz$ and $y$ are $\bar x$ and $\bar y$. They are independent, so the first ring is regular of dimension $1$. The class of $z - xy$ is $\bar z \ne 0$, so the second is regular of dimension $2$. The third ring is the local ring of the axes $xy = 0$ in the plane $z = 0$. It is not a domain, so it is not regular. The class of $x - y^2$ and that of $x + y^2$ are both $\bar x$. Since $2 \ne 0$, the ideal is $(x, y^2)$. If the last ring were regular, its dimension would be $\operatorname{edim} = 3 - 1 = 2$ by @lem:rlr-cut. But $y$ is nilpotent in it and not $0$, so it is not a domain, and it is not regular.
2. By part 1 of @prop:rlr-quotient the ring $B/(x_1, \dots, x_i)$ is regular, so it is a domain by @thm:rlr-domain, and $\mathfrak{p}_i = (x_1, \dots, x_i)$ is prime. By Krull's height theorem (@thm:kpit-height) its height is at most $i$. The primes $\mathfrak{p}_0 \subset \dots \subset \mathfrak{p}_i$ are different, since $\bar x_j$ is not in the span of the classes before it. So the height is at least $i$.
3. Let $V = \mathfrak{m}/\mathfrak{m}^2$, and let $W_I$ and $W_J$ be the images of $I$ and $J$. By @lem:rlr-cut, $a = d - \dim W_I$ and $b = d - \dim W_J$. From $I + J = \mathfrak{m}$ we get $W_I + W_J = V$, so $\dim W_I + \dim W_J \ge d$. Hence $a + b = 2d - \dim W_I - \dim W_J \le d$.
:::

::: solution exr:rlr-node
The matrix is the row $J = (-2x - 3x^2, \; 2y)$.

*Characteristic $2$.* Here $J = (x^2, 0)$, since $-3 = 1$. It vanishes for $x = 0$, and then $f = 0$ gives $y = 0$.

*Characteristic $3$.* Here $J = (-2x, 2y)$, which vanishes only for $x = y = 0$.

*Other characteristics.* We need $y = 0$ and $x(2 + 3x) = 0$, so $x = 0$ or $x = -2/3$. At $(-2/3, 0)$,
$$ f = -x^2(1 + x) = -\frac{4}{9} \cdot \frac{1}{3} = -\frac{4}{27} \ne 0 . $$
So this point is not on the curve.

In every characteristic the rank is $0$ exactly at the origin. The polynomial $f$ is irreducible, since $x^2(1 + x)$ is not a square in $k(x)$. So the origin is the one singular point.

At $(3, 6)$ we have $36 = 9 + 27$ and $J = (-33, 12)$. The tangent line is $-33(x - 3) + 12(y - 6) = 0$, or $y - 6 = \frac{11}{4}(x - 3)$.
:::

::: solution exr:rlr-twisted-cubic
1. Let $\theta : k[x, y, z] \to k[t]$ send $x, y, z$ to $t, t^2, t^3$. Modulo $(y - x^2, z - x^3)$ every polynomial is congruent to a polynomial $g(x)$, and $\theta(g(x)) = g(t)$ is $0$ only for $g = 0$. So the kernel is $(y - x^2, z - x^3)$. A polynomial $f$ vanishes on $X$ exactly when $\theta(f)(t) = 0$ for all $t \in k$. As $k$ is infinite, this says $\theta(f) = 0$. So $I(X)$ is the kernel. The map $\theta$ is surjective, so $k[X] \cong k[t]$. The local rings of $X$ are the rings $k[t]_{(t - c)}$, which are DVRs, and so they are regular.
2. The second row of the matrix is $2(z - x^3)$ times the gradient of $z - x^3$, and this is $0$ on $X$. The first row is $(-2x, 1, 0)$. So the rank is $1$ at every point, less than $n - d = 2$. There is no contradiction, because $z - x^3 \in I(X)$ is not in the ideal $(y - x^2, (z - x^3)^2)$. Modulo $y - x^2$ this ideal is $((z - x^3)^2)$ in $k[x, z]$, and it does not contain $z - x^3$. So the two polynomials do not generate $I(X)$.
:::

::: solution exr:rlr-sqrt3
Put $\alpha = 1 + \sqrt{-3}$.

1. Every element of $A$ is $a + b\alpha$ with $a, b \in \mathbb{Z}$, and $\alpha^2 = -2 + 2\sqrt{-3} = 2\alpha - 4$. So $A \cong \mathbb{Z}[X]/(X^2 - 2X + 4)$, and $A/\mathfrak{p} \cong \mathbb{F}_2[X]/(X, X^2) = \mathbb{F}_2$. Further $\mathfrak{p}^2 = (4, 2\alpha, \alpha^2) = (4, 2\alpha)$, since $\alpha^2 = 2\alpha - 4$. This is $2(2, \alpha) = 2\mathfrak{p}$.
2. As a group $\mathfrak{p} = \mathbb{Z} \cdot 2 + \mathbb{Z}\alpha$: this group is closed under multiplication by $\alpha$, because $2\alpha$ and $\alpha^2 = 2\alpha - 4$ lie in it. So $\mathfrak{p} \cong \mathbb{Z}^2$, and $\mathfrak{p}/2\mathfrak{p}$ has $4$ elements. It is a vector space over $\mathbb{F}_2$ of dimension $2$. The elements outside $\mathfrak{p}$ act on it as units, so it does not change under localization, and $\operatorname{edim} A_{\mathfrak{p}} = 2$. The ring $A$ is integral over $\mathbb{Z}$, so its dimension is $1$ (@cor:intx-dimension). As $A$ is a domain and $\mathfrak{p} \ne 0$, $\dim A_{\mathfrak{p}} = 1$.
3. Put $\beta = 1 + \sqrt{-5}$. Then $\beta^2 = -4 + 2\sqrt{-5} = 2\beta - 6$. So $\mathfrak{q}^2 = (4, 2\beta, 2\beta - 6) = (4, 6, 2\beta) = (2)$, since $6 - 4 = 2$. The quotient by $\mathfrak{q}$ is $\mathbb{F}_2$ as in part 1. As a group $\mathfrak{q} = \mathbb{Z} \cdot 2 + \mathbb{Z}\beta$ has index $2$ in the ring, and $(2)$ has index $4$. So $\mathfrak{q}/\mathfrak{q}^2$ has $2$ elements, and the embedding dimension is $1$. The dimension is $1$ too, and the localization is regular.
:::

::: solution exr:rlr-domain
1. By @thm:acmp-krull-intersection, $\bigcap_r \mathfrak{m}^r = 0$. So $a \ne 0$ is not in all $\mathfrak{m}^r$, and there is a largest $r$ with $a \in \mathfrak{m}^r$. The leading form $a^*$ is not $0$.
2. Let $a, b \in A$ be nonzero, with leading forms $a^*$ of degree $r$ and $b^*$ of degree $s$. The product $a^*b^*$ in $G$ is the class of $ab$ in $\mathfrak{m}^{r+s}/\mathfrak{m}^{r+s+1}$. If $G$ is a domain, this class is not $0$. So $ab \notin \mathfrak{m}^{r+s+1}$, and $ab \ne 0$. For a regular local ring $G \cong k[X_1, \dots, X_d]$ by @thm:rlr-graded, and this is a domain. The proof of @thm:rlr-graded does not use @thm:rlr-domain, so the argument is not circular.
3. The local ring of the cusp at the origin is a domain, since $y^2 - x^3$ is irreducible. The lowest form of $y^2 - x^3$ is $y^2$. So $G \cong k[x, y]/(y^2)$ by @lem:hsam-lowest-form, and here $y \ne 0$ and $y^2 = 0$.
:::

::: solution exr:rlr-graded
1. The kernel of $\varphi$ contains $gS$. The part of $gS$ of degree $i$ is $g$ times the forms of degree $i - s$, which has the dimension $\binom{i-s+d-1}{d-1}$ for $i \ge s$ and is $0$ for $i < s$. The map $\varphi$ is surjective, so $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ has at most the dimension $\binom{i+d-1}{d-1}$ minus this number. The sum of $\binom{i+d-1}{d-1}$ over $0 \le i < n$ is $\binom{n+d-1}{d}$, and the sum of the second terms over $s \le i < n$ is $\binom{n-s+d-1}{d}$. This is @eq:rlr-too-small. Put $q(n) = \binom{n+d-1}{d}$, a polynomial with the leading term $n^d/d!$. The powers $n^d$ cancel in $q(n) - q(n - s)$, and what is left has the leading term
$$ \frac{s\, n^{d-1}}{(d-1)!} . $$
2. Let $\bar F \in S$ be $F$ with its coefficients taken modulo $\mathfrak{m}$, a form of degree $s$ or $0$. Then $\varphi(\bar F)$ is the class of $F(x_1, \dots, x_d) = 0$ in $\mathfrak{m}^s/\mathfrak{m}^{s+1}$, so it is $0$. The ring $A$ is regular, since its dimension is $d$ and $\mathfrak{m}$ has $d$ generators. So $\varphi$ is injective by @thm:rlr-graded, and $\bar F = 0$.
3. By @prop:rlr-quotient, $A/(x_1)$ is regular of dimension $1$, so it is a domain by @thm:rlr-domain, and the class of $x_2$ in it is not $0$. From $bx_2 = ax_1$ we get $bx_2 = 0$ in $A/(x_1)$, so $b = cx_1$ for some $c \in A$. Then $x_1(a - cx_2) = 0$. As $A$ is a domain and $x_1 \ne 0$, $a = cx_2$. This sharpens part 2, which says only that $a, b \in \mathfrak{m}$.
:::

::: solution exr:rlr-completion
Put $\hat{\mathfrak{m}} = \mathfrak{m}\hat A$. The ring $\hat A$ contains the image of $K$, and $K \to \hat A/\hat{\mathfrak{m}} = k$ is an isomorphism.

1. Write a series $F$ as $\sum_j F_j$ with $F_j$ a form of degree $j$ over $K$. Then $F_j(x) = F_j(x_1, \dots, x_d) \in \hat{\mathfrak{m}}^j$. So the partial sums form a Cauchy sequence, and it has a limit $\psi(F)$ in the complete ring $\hat A$. The terms of degree less than $r$ of a sum and of a product depend only on the terms of degree less than $r$ of the factors. So $\psi$ is compatible with sums and products modulo each $\hat{\mathfrak{m}}^r$, and these powers have the intersection $0$. So $\psi$ is a homomorphism.
2. Let $b \in \hat A$. We find forms $F_0, F_1, \dots$ with $b - \sum_{j<r} F_j(x) \in \hat{\mathfrak{m}}^r$ for all $r$. For $r = 0$ there is nothing to show. Given the forms for $j < r$, call the difference $c \in \hat{\mathfrak{m}}^r$. The ideal $\hat{\mathfrak{m}}^r$ is generated by the monomials of degree $r$ in the $x_i$, so $c$ is a combination of them with coefficients in $\hat A$. Each coefficient is an element of $K$ plus an element of $\hat{\mathfrak{m}}$. The elements of $K$ give the form $F_r$, and $c - F_r(x) \in \hat{\mathfrak{m}}^{r+1}$. Now $\psi(\sum_j F_j) = b$.
3. Let $F \ne 0$ have the lowest form $F_s \ne 0$. Then $\psi(F)$ is congruent to $F_s(x)$ modulo $\hat{\mathfrak{m}}^{s+1}$. By @prop:rlr-completion, $\hat A$ is regular with the regular system of parameters $x_1, \dots, x_d$. By @thm:rlr-graded the class of $F_s(x)$ in $\hat{\mathfrak{m}}^s/\hat{\mathfrak{m}}^{s+1}$ is not $0$. So $\psi(F) \ne 0$. Hence $\hat A \cong K[[X_1, \dots, X_d]]$. The kernel of $A \to \hat A$ is $\bigcap_r \mathfrak{m}^r = 0$, so $A$ embeds in this ring.
4. The equation is $x^2 + y^2 - 2y = 0$, or $y = \frac12(x^2 + y^2)$. Its linear part is $-2y$, so $x$ is a regular system of parameters, and $y$ is a series in $x$. As $y \in (x^2)$, $y^2 \in (x^4)$. So $y = \frac12 x^2$ up to terms of order $4$, and the term of order $3$ is $0$.
:::

::: solution exr:rlr-hypersurface
1. By the Nullstellensatz $I(X)$ is the radical of $(f)$, and $(f)$ is a prime ideal since $P$ is a unique factorization domain. So $I(X) = (f)$. Let $a \in X$. The ring $P_{\mathfrak{m}_a}$ is regular of dimension $n$ by @prop:rlr-polynomial-local, so it is a domain. By @prop:hsam-hypersurface, $\dim (P/(f))_{\mathfrak{m}_a} = n - 1$, and $\dim k[X] = n - 1$ by the same proposition at all points. By @cor:rlr-hypersurface the local ring of $X$ at $a$ is regular exactly when $f \notin \mathfrak{m}_a^2P_{\mathfrak{m}_a}$. The ideal $\mathfrak{m}_a^2$ is the set of polynomials without terms of degree $0$ and $1$ in the $y_j = x_j - a_j$. An element of $P$ in $\mathfrak{m}_a^2P_{\mathfrak{m}_a}$ is in $\mathfrak{m}_a^2$, because $P/\mathfrak{m}_a^2$ is a local ring, where the elements outside $\mathfrak{m}_a$ are units already. By @eq:rlr-taylor, $f \notin \mathfrak{m}_a^2$ says that some $(\partial f/\partial x_j)(a)$ is not $0$, so $\operatorname{rank} J(a) = 1 = n - d$. Now let $f_1, \dots, f_m$ be any generators of $(f)$. Write $f_i = g_if$ and $f = \sum_i h_if_i$. Then $\sum_i h_ig_i = 1$, so some $g_i(a) \ne 0$. Since $f(a) = 0$, row $i$ of their matrix is $g_i(a)$ times the row of $f$, by the product rule. So both matrices have the same rank at $a$.
2. Then $\partial f/\partial x_j \in I(X) = (f)$. If it is not $0$, its degree in $x_j$ is less than that of $f$, but a nonzero multiple of $f$ has at least the degree of $f$ in $x_j$. So $\partial f/\partial x_j = 0$.
3. Let $\operatorname{char} k = 0$. If all derivatives are $0$, no variable occurs in $f$, so $f$ is constant, which is false. So $\operatorname{char} k = p > 0$, and each exponent of each variable in $f$ is a multiple of $p$. So $f = \sum_e c_e x^{pe}$ with exponent vectors $e$. As $k$ is algebraically closed, $c_e = b_e^p$, and $f = (\sum_e b_e x^e)^p$. This is not irreducible. So some derivative is not $0$ at some point of $X$, and $X$ is regular there.
:::

::: solution exr:rlr-zariski
1. The polynomial $x^p - t$ is irreducible over $k$. Let $\tau$ be a root in an algebraic closure, so $x^p - t = (x - \tau)^p$. A monic factor of degree $j$ with $0 < j < p$ is $(x - \tau)^j$, with the coefficient $-j\tau$ of $x^{j-1}$. As $j \ne 0$ in $k$, this would give $\tau \in k$, which is false. So $P/\mathfrak{n} \cong k[x]/(x^p - t)$ is a field. We have $f = y^2 - (x^p - t) \in \mathfrak{n}$. In $P/(f)$ the relation $x^p - t = y^2$ holds. So the maximal ideal of $A = (P/(f))_{\mathfrak{n}}$ is $(y, x^p - t) = (y)$. The ring $P_{\mathfrak{n}}$ is regular of dimension $2$ by @prop:rlr-polynomial-local. As it is a domain and $f \ne 0$, $\dim A = 1$. So $A$ is regular of dimension $1$, and by @prop:rlr-dimension-one it is a DVR with the uniformizer $y$. The argument holds for every $p$, also for $p = 2$.
2. $\partial f/\partial x = -px^{p-1} = 0$ and $\partial f/\partial y = 2y \in \mathfrak{n}$. So both entries are $0$ in $P/\mathfrak{n}$.
3. Over $K$ we have $f = y^2 - (x - \tau)^p$. With $u = x - \tau$ it is $y^2 - u^p$, and $p \ge 2$. So $f$ is a nonzero element of the square of the maximal ideal $(u, y)$. By @cor:rlr-hypersurface the local ring is not regular.
4. The ring $P_{\mathfrak{n}}$ is regular of dimension $n$, so $\dim_\kappa \mathfrak{n}/\mathfrak{n}^2 = n$. (Localization does not change $\mathfrak{n}/\mathfrak{n}^2$, since the elements outside $\mathfrak{n}$ act on it as units.) Let $W$ be the image of $I$ in $\mathfrak{n}/\mathfrak{n}^2$. By @lem:rlr-cut, $\operatorname{edim} A = n - \dim_\kappa W$. Define $D : \mathfrak{n} \to \kappa^n$ by sending $f$ to the classes of its partial derivatives. By the product rule $D(gf) = \bar gD(f)$ for $f \in \mathfrak{n}$, since the terms with $f$ vanish in $\kappa$. In the same way $D$ is $0$ on $\mathfrak{n}^2$. So $D$ gives a $\kappa$-linear map $\mathfrak{n}/\mathfrak{n}^2 \to \kappa^n$. It sends $W$ onto the span of the rows of the matrix, because the classes of the $f_i$ span $W$. So $\dim_\kappa W \ge r$ and $\operatorname{edim} A \le n - r$. If $r = n - \dim A$, then $\operatorname{edim} A \le \dim A$, and $A$ is regular. In part 2 the map $D$ is not injective, and the converse fails.
:::

::: solution exr:rlr-ufd
1. As $d \ge 2$, $\mathfrak{m}$ has height $d \ne 1$, so $\mathfrak{p} \ne \mathfrak{m}$. Also $\operatorname{edim} A = d \ne 0$, so $\mathfrak{m} \ne \mathfrak{m}^2$. By @lem:rlr-avoid there is $x \in \mathfrak{m}$ outside $\mathfrak{m}^2$ and $\mathfrak{p}$. By @prop:rlr-quotient, $B = A/(x)$ is regular of dimension $d - 1$.
2. Let the image of $\mathfrak{p}$ in $B$ be generated by the class of $f \in \mathfrak{p}$. Let $a \in \mathfrak{p}$. Then $a = cf + xb$ with $b, c \in A$. So $xb \in \mathfrak{p}$, and as $x \notin \mathfrak{p}$, $b \in \mathfrak{p}$. Hence $\mathfrak{p} = (f) + x\mathfrak{p}$. The module $M = \mathfrak{p}/(f)$ is finitely generated and $M = xM$. So $M = 0$ by Nakayama's lemma, and $\mathfrak{p} = (f)$.
3. For $d = 2$ the ring $B$ is regular of dimension $1$. By @prop:rlr-dimension-one it is a DVR, and all its ideals are principal. So part 2 applies to every prime $\mathfrak{p}$ of height $1$, and each of them is principal. The ring $A$ is a Noetherian domain by @thm:rlr-domain. By @prop:kpit-ufd it is a unique factorization domain.
4. The ring $B$ is then regular of dimension $2$, and its ideals need not be principal: its maximal ideal needs two generators. By part 3 $B$ is a unique factorization domain, so each prime of height $1$ in $B$ is principal. But the image of $\mathfrak{p}$ in $B$ need not be a prime ideal, and part 3 says nothing about other ideals. The theorem of Auslander and Buchsbaum implies that the image is principal, but its proof takes another way.
:::

::: solution exr:rlr-compute
1. The test `TestSingular` in `examples/A7/regular`, run with `go test -v`, finds $6$ points on $y^2 = x^3 + x^2$ and $7$ on $y^2 = x^3$. On each of these curves the rank is $0$ at $(0, 0)$ only and $1$ at the other points. On $y^2 = x^3 - x$ it finds $3$ points, and the rank is $1$ at all of them. They are $(0, 0)$, $(1, 0)$ and $(-1, 0)$.
2. Work over an algebraic closure $K$ of $\mathbb{Q}$. The three equations are irreducible, since the right sides are not squares in $K(x)$. So each $f$ generates the ideal of its curve, and @thm:rlr-jacobian applies with $n - d = 1$. A singular point has $\partial f/\partial y = 2y = 0$, so $y = 0$. Then $f = 0$ says that $x$ is a root of the right side $g(x)$, and $\partial f/\partial x = 0$ says $g'(x) = 0$. So $x$ is a multiple root of $g$. The multiple root of $x^3 + x^2$ is $0$, and so is that of $x^3$. The polynomial $x^3 - x = x(x - 1)(x + 1)$ has no multiple root. So the search missed no singular point.
3. If the characteristic is not $2$, the argument of part 2 holds, and $0, 1, -1$ are different. So there is no singular point, in characteristic $3$ too. In characteristic $2$ the row is $(-3x^2 + 1, 2y) = (x^2 + 1, 0)$, and it vanishes for $x = 1$. The equation gives $y^2 = 0$. So $(1, 0)$ is the one singular point. There $x^3 - x = x(x + 1)^2$.
:::

::: solution exr:rlr-lean
Mathlib has the statement for every Noetherian local ring.

```lean
import Mathlib

open IsLocalRing

example (R : Type*) [CommRing R] [IsLocalRing R] [IsNoetherianRing R] :
    Module.finrank (ResidueField R) (CotangentSpace R) = 0 ↔ IsField R := by
  exact finrank_cotangentSpace_eq_zero_iff
```

The proof on paper is part 1 of @prop:rlr-dim-edim. The number of generators of $\mathfrak{m}$ is $0$ exactly when $\mathfrak{m} = 0$, and this says that $R$ is a field.
:::
