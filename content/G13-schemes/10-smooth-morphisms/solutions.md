---
title: Solutions
---

## Check yourself

::: answer chk:smo-opening
1. $f(1 + \varepsilon) = (1 + 4\varepsilon) + (1 + \varepsilon) = 2 + 5\varepsilon$. So $f'(1) = 5$ in $\mathbb{Z}/6$.
2. For all $u$, since $(a + u\varepsilon)^p = a^p + pa^{p - 1}u\varepsilon = a^p$.
3. The derivatives of $xy$ are $y$ and $x$. At $(0, 0)$ each vector is a tangent vector. At $(1, 0)$ the condition is $v = 0$, so the tangent vectors are the $(u, 0)$.
4. No. The derivative of $x^5 - x$ is $5x^4 - 1 = -1$. The derivative belongs to the polynomial and not to the function on $\mathbb{F}_5$.
:::

::: answer chk:smo-kaehler
1. For $B = A/I$ all $db$ are $0$, because each $b$ comes from $A$. For $B = A[x]/(x^2 - x)$ the relation is $(2x - 1)\,dx = 0$. As $(2x - 1)^2 = 4(x^2 - x) + 1 = 1$, the factor is a unit. So $\Omega_{B/A} = 0$ in both cases.
2. Take $\omega = x\,dy = -y\,dx$. Then $x\omega = -xy\,dx = 0$ and $y\omega = xy\,dy = 0$. If $\omega = 0$, then $(0, x) = c\,(y, x)$ for some $c \in B$. From $cy = 0$ we get $c \in (x)$, and from $cx = x$ we get $c - 1 \in (y)$. Then $1 \in (x, y)$, which is false.
3. The product rule gives $d(b^p) = pb^{p - 1}\,db = 0$.
4. $\delta(x^2) = y^2 - x^2 = (y - x)(y + x) \equiv 2x\,(y - x)$, since $y + x = 2x + (y - x)$. So $d(x^2) = 2x\,dx$.
:::

::: answer chk:smo-sequences
1. With $C = \mathbb{Z}[x, y]$ it is $0 \to C\,dx \to C\,dx \oplus C\,dy \to C\,dy \to 0$. It is exact and splits.
2. Here $J/J^2 = k \cdot x$, $C \otimes_B \Omega_{B/A} = k\,dx$, and $\Omega_{k/k} = 0$. The map $\beta$ sends $x$ to $dx$ and is an isomorphism. The map $s$ is the inclusion $k \to k[x]/(x^2)$.
3. A homomorphism of rings $\mathbb{F}_p \to \mathbb{Z}/p^2$ sends $p = 0$ to $p \neq 0$, so there is none. The map $\beta$ goes from $(p)/(p^2) \cong \mathbb{F}_p$ to $\mathbb{F}_p \otimes \Omega_{\mathbb{Z}/\mathbb{Z}} = 0$. It is not injective, as the theorem says.
4. We have $\Omega_{B/k} = B\,dx/(nx^{n - 1}dx)$. For $n = 1$ it is $0$, and this is not free of rank $1$ over $B = k$. For $n \ge 2$ we have $x^{n - 1} \neq 0$. So $\Omega_{B/k}$ is free of rank $1$ exactly when $n = 0$ in $k$. In all cases the answer is: the characteristics that divide $n$.
:::

::: answer chk:smo-fields
1. A basis is $dx$, and $y^2 = x^3 - x$ gives $dy = \frac{3x^2 - 1}{2y}\,dx$.
2. For $\mathbb{F}_p$ it is $2$, with the basis $ds$, $dt$. For $\mathbb{F}_p(s)$ it is $1$, with the basis $dt$. For $\mathbb{F}_p(s^p, t^p)$ it is $2$: by @eq:smo-first we divide $\Omega_{K/\mathbb{F}_p}$ by $d(s^p) = 0$ and $d(t^p) = 0$ only.
3. It uses $g'(\theta) \neq 0$. For an inseparable $\theta$ this is $0$, and then a derivation of $L$ can have no extension, or more than one.
:::

::: answer chk:smo-sheaf
1. It is $0$ in both cases. For an open immersion the diagonal is an isomorphism, and its ideal is $0$. For a closed immersion we have $\Omega_{B/B'} = 0$ for the quotient $B$ of $B'$.
2. We have $\theta(dt) = (-x_1/x_0^2, 1/x_0) = x_0^{-2}(-x_1, x_0)$. So under $\Omega_{P/A} \cong \mathcal{O}(-2)$ the map $\theta$ is $h \mapsto (-x_1h, x_0h)$. The same formula holds on $U_1$, since $\theta(ds) = -x_1^{-2}(-x_1, x_0)$.
3. The projection $p : X \to Y$ gives $p^\ast\Omega_{Y/S} \to \Omega_{X/S}$. The cokernel is $\Omega_{X/Y} \cong q^\ast\Omega_{Z/S}$, by parts 1 and 3 of @prop:smo-sheaf-rules.
4. It is the vector space $(x, y)/(x, y)^2$ over $k$, of dimension $2$ with the basis $x$, $y$.
:::

::: answer chk:smo-smooth
1. Exactly for the rings $A$ in which $2$ is a unit. If $2$ is a unit, then the derivative $2x$ is a unit in $B$, because $(2x)^2 = 8$. If $2$ is not a unit, then $2 \in \mathfrak{p}$ for some prime $\mathfrak{p}$ of $A$. The fibre over $\mathfrak{p}$ is $\operatorname{Spec}\kappa[x]/(x^2)$ with $\kappa$ of characteristic $2$. It has dimension $0$, and $\Omega$ has rank $1$. So it is not smooth over $\kappa$ (@thm:smo-regular). Of the three rings only $\mathbb{Z}[1/2]$ works.
2. Over $\operatorname{Spec} A$ take $A[x, y]/(xy - 1)$ with $n = 2$ and $r = 1$. The derivative $\partial/\partial y = x$ is a unit. The relative dimension is $1$.
3. Exactly where $x \neq 0$. We have $B = k[x][y]/(xy)$ and $\Omega_{B/k[x]} = B\,dy/(x\,dy)$. For $x \neq 0$ the projection is an open immersion. For $x = 0$ the fibre of $\Omega$ has the dimension $1$. Suppose that the projection is smooth at a closed point with $x = 0$. Near this point the node is given by $n - 1$ equations in $n$ variables over $k[x]$. By @thm:kpit-height its local ring has at least the dimension $(n + 1) - (n - 1) = 2$. But the node has dimension $1$. The smooth points form an open set, so there are none with $x = 0$.
4. Yes. Take $S = \mathbb{A}^1_k$, $X = \mathbb{A}^d \times \mathbb{G}_m$ with the projection to $\mathbb{G}_m \subset S$, and let $S'$ be the origin. The empty scheme is smooth of relative dimension $d$ for each $d$, since there is no point to test.
:::

::: answer chk:smo-regular
1. Neither. Let $\mathfrak{n} = (2, x - 1)$ in $\mathbb{Z}[x]$. Then $x^2 - 5 = (x - 1)^2 + 2(x - 1) - 4 \in \mathfrak{n}^2$. The ring $\mathbb{Z}[x]_{\mathfrak{n}}$ is regular, so by @cor:rlr-hypersurface the quotient is not regular. The fibre over $2$ is $\operatorname{Spec}\mathbb{F}_2[x]/(x - 1)^2$. It is not reduced, so it is not smooth over $\mathbb{F}_2$, by part 2 of @thm:smo-regular.
2. All local rings are regular, so they are domains (@thm:rlr-domain). A function that is nilpotent is $0$ in each local ring, so $X$ is reduced. If two irreducible components meet at $x$, then $\mathcal{O}_{X,x}$ has two minimal primes. This is impossible in a domain. A Noetherian $X$ has finitely many components, and here they are disjoint and closed. So a connected $X$ has exactly one, and $X$ is integral (@prop:schm-integral).
3. For $f = y^2 - x^3 - tx$ in characteristic $2$ the derivatives are $\partial f/\partial y = 0$ and $\partial f/\partial x = x^2 + t$. They vanish for $x^2 = t$. Then $y^2 = x(x^2 + t) = 0$, so $y = 0$. This is one closed point $z$ with the maximal ideal $\mathfrak{m} = (x^2 + t, y)$ and the residue field $k(\sqrt{t})$. In the local ring of the plane, $x$ is a unit, and $f = y^2 - x(x^2 + t)$ is not in $\mathfrak{m}^2$. So the curve is regular at $z$ (@cor:rlr-hypersurface).
4. The residue field $\kappa = k(t^{1/p})$ is not separable over $k$. So $\Omega_{\kappa/k}$ has the dimension $1$, and $\operatorname{trdeg}_k\kappa = 0$.
:::

::: answer chk:smo-etale
1. The derivative is $3(x^2 - 1)$. So it is étale outside $x = 1$ and $x = -1$. The images of these points are $-2$ and $2$.
2. The first one is étale, since the derivative is $-1$. For the second one the derivative is $0$, and $x^p - 1 = (x - 1)^p$. It is not étale.
3. Modulo $x^2 - x + 5$ we have $(2x - 1)^2 = 4(x^2 - x) + 1 = -19$. So the derivative $2x - 1$ is a unit exactly when $p \neq 19$.
4. On $xy = 1$ take $x$, since $dy = -x^{-2}\,dx$. On the plane without the origin take $x$ and $y$: the inclusion into $\mathbb{A}^2_k$ is an open immersion.
:::

::: answer chk:smo-lifting
1. There are $4$ solutions modulo $3$, namely $(0, \pm 1)$ and $(\pm 1, 0)$. Each step from $3$ to $9$ and from $9$ to $27$ multiplies the number by $3$. So we get $36$.
2. No, the squares modulo $8$ are $0$, $1$ and $4$. The derivative $2x$ is $0$ modulo $2$. So $\operatorname{Spec}\mathbb{Z}_2[x]/(x^2 - 5)$ is not smooth over $\mathbb{Z}_2$ at the point of the closed fibre.
3. Let $X$ be an open subscheme of $S$. A lift is a factorization of the given morphism $T \to S$ through $X$. The points of $T$ are those of $T_0$, and they go into $X$. So there is exactly one factorization, and an open immersion is étale.
4. Let $R = k[t]/(t^3)$, $I = (t^2)$, and let $T_0$ go to the node by $x \mapsto t$, $y \mapsto t$. This is allowed since $t^2 = 0$ in $R/I$. A lift sends $x$ to $t + at^2$ and $y$ to $t + bt^2$ with $a, b \in k$. The product is $t^2 \neq 0$ in $R$. So there is no lift. Since $T$ has one point, there is no lift near this point.
:::

::: answer chk:smo-canonical
1. Let $e_1, e_2$ be a basis of $\mathcal{E}$ and $l$ a basis of $\mathcal{L}$ on an open set. Send $(e_1 \otimes l) \wedge (e_2 \otimes l)$ to $(e_1 \wedge e_2) \otimes (l \otimes l)$. If $l$ becomes $ul$, both sides are multiplied by $u^2$. If the $e_i$ change by a matrix, both sides are multiplied by its determinant. So the maps glue.
2. We have $\omega_Y \cong \mathcal{O}(d - 5)|_Y$, and this is trivial for $d = 5$. For other $d$ it is not trivial. To see this, let $m = d - 5 \neq 0$ and suppose that $\mathcal{O}(m)|_Y \cong \mathcal{O}_Y$. We may take $k$ algebraically closed, and $m > 0$, since the dual is trivial too. The sections $x_i^m$ become functions on $Y$. On a connected component $Y'$ they are constants $c_i$ (@prop:vlc-constants). So $c_ix_j^m = c_jx_i^m$ on $Y'$, and not all $c_i$ are $0$. Hence $Y'$ is finite. But its dimension is $3$.
3. The corollary with $n = 2$ and $d = 1$ gives $\mathcal{O}(-2)|_Y$. The line is isomorphic to $\mathbb{P}^1_k$, and $\omega_{\mathbb{P}^1_k} \cong \mathcal{O}(-2)$.
4. The derivatives are $3x_i^2$. Over $\mathbb{F}_2$ and $\mathbb{F}_5$ they have no common zero, and the curve is smooth. Over $\mathbb{F}_3$ the form is $(x_0 + x_1 + x_2)^3$, and the curve is not smooth.
:::

::: answer chk:smo-link-g4
1. Yes, since the derivative $(2x, 2y)$ is $(2, 2i) \neq 0$ there. The value is $1 + i^2 = 0$. The fibre is $x^2 + y^2 = (x + iy)(x - iy) = 0$. This is a union of two lines, and the point lies on one of them.
2. No. The derivative $3x^2$ is $0$ at $0$, so the fibre of $\Omega$ has the dimension $1$ there. A homeomorphism on real points says nothing about this.
:::

::: answer chk:smo-computing
1. The derivatives of $y^2 - x^3 - 1$ are $2y$ and $-3x^2$. For $p \ge 5$ a common zero has $x = y = 0$, and this point is not on the curve. For $p = 2$ the point $(0, 1)$ is singular. For $p = 3$ the point $(-1, 0)$ is singular. So the bad primes are $2$ and $3$.
2. Here $e = 1$ and $\partial g/\partial y = 1$. So $R_1 = 1$ and $N = 1$, and there are no bad primes.
3. In the affine plane $2x = 2y = 0$ on the curve is possible only for $p = 2$, where the equation is $(x + y + 1)^2 = 0$. So $2$ is the only bad prime. For the closure $x^2 + y^2 = z^2$ the derivatives $2x$, $2y$, $-2z$ have no common zero for odd $p$. So the answer is again $2$.
4. We get $16Y^2 = 16X^3 - X$. Over $\mathbb{F}_2$ this is the line $X = 0$, which is smooth. The projective closure is $16Y^2Z = 16X^3 - XZ^2$, and over $\mathbb{F}_2$ it is $XZ^2 = 0$. This is singular: the line $Z = 0$ occurs twice. So the affine part can hide a bad prime. The last question is about all cubic equations of the projective curve. For a "no" you need a number that you can compute from each equation, that contains the bad primes, and that changes in a controlled way under a change of the coordinates. For cubic equations the discriminant has this property. The theory of elliptic curves shows in this way that the answer is "no". We do not prove it here.
:::

## Exercises

::: solution exr:smo-seven
By @eq:smo-dual, $(a + \varepsilon)^7 = a^7 + 7a^6\varepsilon = a^7$, and $a^7 = a$ by Fermat's theorem. So $x^7$ has the value $a$ and the derivative $0$ at each $a$. For $x^7 - x$ we get $a - (a + \varepsilon) = 6\varepsilon$, so the value is $0$ and the derivative is $-1$.

The morphism $x \mapsto f(x)$ is $\operatorname{Spec}\mathbb{F}_7[t][x]/(f(x) - t) \to \operatorname{Spec}\mathbb{F}_7[t]$. For $f = x^7$ the relation is $0 \cdot dx = 0$. So $\Omega$ is free of rank $1$, and the morphism is étale at no point. For $f = x^7 - x$ the derivative is the unit $-1$, and the morphism is étale at each point.
:::

::: solution exr:smo-double-point
By @prop:smo-jacobian, $\Omega_{B/k} = B\,dx/(2x\,dx)$. In characteristic $2$ the relation is $0$, so $\Omega_{B/k} = B\,dx$ is free of rank $1$, of dimension $2$ over $k$. In characteristic $3$ the number $2$ is a unit, so $x\,dx = 0$. The module is $k\,dx$, of dimension $1$. The same holds in each characteristic different from $2$. A free $B$-module of finite rank has an even dimension over $k$, so $\Omega_{B/k}$ is free only in characteristic $2$.
:::

::: solution exr:smo-nodal-five
Let $g = y^2 - x^3 - x^2$. The derivatives are $2y$ and $-3x^2 - 2x = -x(3x + 2)$. By @thm:smo-regular, $X$ is not smooth exactly at the common zeros on $X$. They have $y = 0$ and $x = 0$ or $3x = -2 = 3$, so $x = 1$. At $(1, 0)$ we have $g = -2 \neq 0$. So the only point is $(0, 0)$.

At $(0, 0)$ all vectors $(u, v)$ are tangent vectors. At $(-1, 0)$ we have $\partial g/\partial x = -3 + 2 = -1$, so the condition is $u = 0$. The tangent vectors are the $(0, v)$.
:::

::: solution exr:smo-cubic-quintic
1. By @cor:smo-hypersurface with $n = 2$ we get $\mathcal{O}(d - 3)|_Y$. This is $\mathcal{O}_Y$ for the cubic and $\mathcal{O}(2)|_Y$ for the quintic.
2. The derivatives are $5x_i^4$. For $p \neq 5$ they have no common zero in $\mathbb{P}^2$, so the curve is smooth over $\mathbb{F}_p$. For $p = 5$ the form is $(x_0 + x_1 + x_2)^5$. The curve is not reduced, so it is not smooth (@thm:smo-regular). The answer is: all $p \neq 5$.
:::

::: solution exr:smo-quadratic-rings
1. We have $B = \mathbb{Z}[x]/(x^2 - d)$, so $\Omega_{B/\mathbb{Z}} \cong B/(2\sqrt{d})$. The ideal has the elements $2\sqrt{d}(a + b\sqrt{d}) = 2db + 2a\sqrt{d}$. So as a group $\Omega_{B/\mathbb{Z}} \cong \mathbb{Z}/2d \oplus \mathbb{Z}/2$, with $4\lvert d\rvert$ elements. The length of a finite abelian group is the number of the prime factors of its order. So here it is the number of the prime factors of $4d$, counted with multiplicity. For $d = -1$ this is @ex:smo-gaussian.
2. Over the primes $p$ that do not divide $2d$ the derivative $2\sqrt{d}$ is a unit, since its square is $4d$. So the morphism is étale there. If $p \mid 2d$, then $\Omega_{B/\mathbb{Z}} \otimes \mathbb{F}_p \neq 0$. So the morphism is ramified at some point over $p$.
3. The number $\varphi = \frac{1 + \sqrt{5}}{2}$ is a root of $x^2 - x - 1$, with the derivative $2\varphi - 1 = \sqrt{5}$. So $\Omega \cong \mathbb{Z}[\varphi]/(\sqrt{5})$ has $5$ elements and the length $1$. The morphism is étale outside the prime $5$. For $\mathbb{Z}[\sqrt{5}]$ there are $20$ elements, the length is $3$, and the prime $2$ is ramified too. The two rings are equal after we invert $2$. The larger ring is regular over $2$, since it is étale over $\mathbb{Z}$ there, and the smaller one is not, by question 1 of @chk:smo-regular.
:::

::: solution exr:smo-conic-three
The derivatives of $F = x^2 + y^2 - 3z^2$ are $2x$, $2y$ and $-6z$. A smooth morphism has smooth fibres (@prop:smo-permanence). Conversely, let a derivative of the equation in a chart be different from $0$ at a point. Then the morphism is smooth there, by @lem:smo-minor.

So we look at the charts. In the chart $z = 1$ the derivatives are $2x$ and $2y$. For $p \ge 5$ and in characteristic $0$ they vanish only at the origin, and $-3 \neq 0$ there. For $p = 3$ they vanish at the origin, and this point is on the conic. In the chart $x = 1$ the equation is $1 + y^2 - 3z^2 = 0$ with the derivatives $2y$ and $-6z$. For $p = 3$ both vanish for $y = 0$, but then $1 = 0$. For $p \ge 5$ both vanish only at $y = z = 0$, and $1 \neq 0$. The chart $y = 1$ is the same.

For $p = 2$ the equation is $(x + y + z)^2 = 0$. The fibre is not reduced at any point, so it is smooth nowhere. So $2$ and $3$ are the bad primes of $X$ and of the affine part. The points at which $X \to \operatorname{Spec}\mathbb{Z}$ is not smooth are all points of the fibre over $2$, and the point $(0 : 0 : 1)$ over $3$.
:::

::: solution exr:smo-etale-field
A disjoint union as in the exercise is étale by @ex:smo-etale, and it is of finite type.

Let $X$ be étale of finite type over $k$. By @prop:smo-unramified each local ring $\mathcal{O}_{X,x}$ is a field, namely $\kappa(x)$, and it is finite and separable over $k$. Let $U = \operatorname{Spec} B$ be an affine open set. The ring $B$ is Noetherian, and each prime ideal is maximal, since all local rings are fields. So $B$ is Artinian, and by @thm:nart-structure it is a finite product of its local rings $B_i = \kappa(x_i)$. So $U$ is a finite discrete space. As $X$ is a union of finitely many such $U$, it is a finite discrete space too. Hence it is the disjoint union of its points $\operatorname{Spec}\kappa(x)$.
:::

::: hint exr:smo-composition
First make the affine open sets for $f$ and $g$ equal on $Y$. Then write the two presentations as one. The Jacobian matrix has a block with zeros.
:::

::: solution exr:smo-composition
*Common affine sets.* Let $y = f(x)$. There is an affine open set $\operatorname{Spec} B \ni y$ in $Y$ with $B$ standard smooth over a ring $A$, where $\operatorname{Spec} A \subseteq S$. There is an affine open set $\operatorname{Spec} B' \ni y$ and an affine open set $\operatorname{Spec} C' \ni x$ over it with $C'$ standard smooth over $B'$. By part 3 of @prop:schm-basis there is an open set $W \ni y$ in the intersection that is basic in both. So $W = \operatorname{Spec} B_b = \operatorname{Spec} B'_{b'}$ for some $b \in B$ and $b' \in B'$. By @lem:smo-minor the ring $B_b$ is standard smooth over $A$. The base change $C = C'_{b'}$ is standard smooth over $B'_{b'} = B_b$, and $x \in \operatorname{Spec} C$. So we may write $B$ for $B_b$.

*One presentation.* Let $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ and $C = B[y_1, \dots, y_m]/(g_1, \dots, g_q)$. Lift the coefficients of the $g_i$ to polynomials in $A[x_1, \dots, x_n]$. This gives $G_i \in A[x_1, \dots, x_n, y_1, \dots, y_m]$ and
$$ C = A[x_1, \dots, x_n, y_1, \dots, y_m]/(f_1, \dots, f_r, G_1, \dots, G_q) . $$
Take the minor for the variables $x_1, \dots, x_r, y_1, \dots, y_q$. The $f_i$ do not contain the $y_j$, so the matrix is
$$ \begin{pmatrix} \partial f_i/\partial x_j & 0 \\ \partial G_i/\partial x_j & \partial G_i/\partial y_j \end{pmatrix} . $$
Its determinant is the product of the two given minors, so it is a unit in $C$. Hence $C$ is standard smooth over $A$. The relative dimension is $(n + m) - (r + q) = (n - r) + (m - q)$.
:::

::: solution exr:smo-product-map
The source is $\operatorname{Spec} k[t][x, y]/(xy - t)$ over $\operatorname{Spec} k[t]$, and the derivatives are $y$ and $x$. Outside the origin one of them is not $0$. So $m$ is smooth there of relative dimension $2 - 1 = 1$ (@lem:smo-minor). At the origin the fibre of $\Omega$ has the dimension $2$. If $m$ is smooth at the origin, then $\Omega$ is free near it, of rank $2$. But each neighbourhood of the origin has other points, and there the rank is $1$. So $m$ is not smooth at the origin.

For $x^2y$ the derivatives are $2xy$ and $x^2$. If $x \neq 0$ at a point, then the morphism is smooth there of relative dimension $1$. If $x = 0$, both derivatives are $0$, and the rank of $\Omega$ is $2$. Each neighbourhood of such a point has points with $x \neq 0$, where the rank is $1$. As before, the morphism is not smooth there. So it is smooth exactly on $D(x)$, in each characteristic.
:::

::: solution exr:smo-products
1. The projections give morphisms from $p^\ast\Omega_{X/S}$ and $q^\ast\Omega_{Y/S}$ to $\Omega_{X \times_S Y/S}$ (@prop:smo-sheaf-rules), so they give a morphism from the sum. It is enough to show that it is an isomorphism on the affine open sets $\operatorname{Spec} B \times_{\operatorname{Spec} A}\operatorname{Spec} C$, which cover the product. Let $B = A[x_i]/(f_j)$ and $C = A[y_l]/(g_m)$ with any sets of variables and equations. Then $B \otimes_A C = A[x_i, y_l]/(f_j, g_m)$. By @prop:smo-jacobian its module of differentials has the generators $dx_i$, $dy_l$ and the relations $df_j = 0$, $dg_m = 0$. The first relations contain only the $dx_i$, and the second ones only the $dy_l$. So the module is the sum of $\Omega_{B/A} \otimes_A C$ and $B \otimes_A \Omega_{C/A}$.
2. The product is smooth over $k$ of relative dimension $a + b$ (@prop:smo-permanence). Apply @lem:smo-det to the sum in part 1. The pullback of a determinant is the determinant of the pullback, since a basis goes to a basis. This gives $\omega_{X \times Y} \cong p^\ast\omega_X \otimes q^\ast\omega_Y$. For $\mathbb{P}^1_k \times \mathbb{P}^1_k$ we get $p^\ast\mathcal{O}(-2) \otimes q^\ast\mathcal{O}(-2)$.
:::

::: solution exr:smo-lean
The name `Ω[S⁄R]` is the notation of Mathlib for `KaehlerDifferential R S`. The basis of the differentials of the variables is `KaehlerDifferential.mvPolynomialBasis`.

```lean
import Mathlib.RingTheory.Kaehler.Polynomial

open KaehlerDifferential in
example (R I : Type*) [CommRing R] :
    Module.Free (MvPolynomial I R) (Ω[MvPolynomial I R⁄R]) :=
  Module.Free.of_basis (KaehlerDifferential.mvPolynomialBasis R I)
```

On paper: a derivation $D$ of $B = R[x_i : i \in I]$ over $R$ into a module $M$ is given by the elements $D(x_i)$, and each choice of elements $m_i \in M$ occurs, with $D(f) = \sum_i (\partial f/\partial x_i)\,m_i$. So the free module with the basis $dx_i$ has the universal property of $\Omega_{B/R}$. This is @prop:smo-jacobian without equations, and $I$ may be infinite.
:::

::: solution exr:smo-fifty
1. The program (or the number in part 2) gives the bad primes. For example, $a = -1$, $b = 0$ gives $37$, and $a = 2$, $b = 3$ gives $5, 7, 29$. The prime $3$ is bad for the $10$ curves with $a = 0$ and for no other curve. Exactly $18$ curves have only one bad prime. The largest bad prime is $36899$, for $a = -1$ and $b = 9$.

2. The derivative of $g = y^2 + y - x^3 - ax - b$ by $y$ is $2y + 1$. For $p = 2$ it is $1$, so $2$ is never bad. The number $64a^3 + 27(4b + 1)^2$ is odd, so the claim holds for $p = 2$. Let $p$ be odd, and put $c = 4b + 1$. A singular point has $y = -1/2$, and $4g = (2y + 1)^2 - (4x^3 + 4ax + c)$. So $x$ is a root of $h = 4x^3 + 4ax + c$ and of the derivative $3x^2 + a = h'/4$. Conversely each common root gives a singular point. So $p$ is bad exactly when $h$ has a multiple root over $\overline{\mathbb{F}}_p$. This means that the discriminant of $h/4 = x^3 + ax + c/4$ is $0$. By A5, @prop:cgal-cubic-formula, it is $-4a^3 - 27(c/4)^2 = -(64a^3 + 27c^2)/16$. This formula is an identity with integer coefficients, so it holds in each characteristic.
:::

::: hint exr:smo-open-diagonal
In part 1 show that the ideal of the diagonal is of finite type, and use Nakayama's lemma. In part 2 find $J = J^2$ with a lift.
:::

::: solution exr:smo-open-diagonal
*A remark.* Let $i : Z \to O$ be a closed immersion whose ideal $\mathcal{I}$ is of finite type with $\mathcal{I} = \mathcal{I}^2$ near each point of $i(Z)$. Then $i$ is an open immersion. Indeed, let $z \in i(Z)$. The fibre of $\mathcal{I}$ at $z$ is $\mathcal{I}_z/\mathfrak{m}_z\mathcal{I}_z$, and $\mathcal{I}_z = \mathcal{I}_z^2 \subseteq \mathfrak{m}_z\mathcal{I}_z$. So the fibre is $0$. By @prop:qcoh-nakayama, $\mathcal{I} = 0$ on an open neighbourhood $V$ of $z$. So $V \subseteq i(Z)$, and $i$ is an isomorphism over $V$. Hence $i(Z)$ is open, and $i$ is an isomorphism onto this open subscheme.

1. Let $\Delta$ be a closed immersion into the open subscheme $O$ of $X \times_S X$, with the ideal $\mathcal{I}$. The set $\Delta(X)$ is covered by sets $\operatorname{Spec} B \otimes_A B$, where $B$ is generated by finitely many elements $b_1, \dots, b_n$ over $A$. There the ideal $I$ is generated by all $\delta(b)$, as in the proof of @prop:smo-diagonal. The formula for $\delta(bb')$ shows that $\delta(b_1), \dots, \delta(b_n)$ are enough. So $\mathcal{I}$ is of finite type near $\Delta(X)$. If $f$ is unramified, then $\mathcal{I}/\mathcal{I}^2 = \Omega_{X/S} = 0$, that is, $I = I^2$ on these sets. By the remark $\Delta$ is an open immersion. Conversely, if $\Delta$ is an open immersion, then we can take $O = \Delta(X)$ and $\mathcal{I} = 0$. So $\Omega_{X/S} = 0$.
2. Let $\operatorname{Spec} B \subseteq X$ be affine and open, and let $\operatorname{Spec} B/J$ be its preimage in $Y$. An étale morphism is locally of finite presentation, so $J$ is finitely generated (@prop:mph-presentation). Consider the test square with $T_0 = \operatorname{Spec} B/J$ and $T = \operatorname{Spec} B/J^2$, with the identity $T_0 \to \operatorname{Spec} B/J$ and the inclusion $T \to \operatorname{Spec} B$. By @thm:smo-lifting there is a lift $T \to Y$ over $X$. It is a homomorphism of $B$-algebras $B/J \to B/J^2$. So $J$ acts as $0$ on $B/J^2$, and $J = J^2$. By the remark $i$ is an open immersion.
:::

::: solution exr:smo-etale-maps
*Finite presentation.* We may take $S = \operatorname{Spec} A$, $Y = \operatorname{Spec} B$ and $X = \operatorname{Spec} C$. Let $b_1, \dots, b_m$ generate $B$ over $A$, and $c_1, \dots, c_n$ generate $C$ over $A$. The surjection $A[y_1, \dots, y_m, x_1, \dots, x_n] \to C$ with $y_i \mapsto h^\flat(b_i)$ and $x_j \mapsto c_j$ has a finitely generated kernel (@prop:mph-presentation). The images of the generators generate the kernel of $B[x_1, \dots, x_n] \to C$. So $h$ is locally of finite presentation.

*Lifting.* Let a test square for $h$ be given: $u : T_0 \to X$ and $v : T \to Y$ with $v|_{T_0} = h \circ u$. We compose $v$ with $Y \to S$. As $X$ is étale over $S$, there is exactly one $S$-morphism $w : T \to X$ with $w|_{T_0} = u$. We must show that $h \circ w = v$. Both are $S$-morphisms $T \to Y$ with the restriction $h \circ u$ to $T_0$. Since $Y$ is unramified over $S$, they are equal. So $w$ is a lift for $h$. Another lift for $h$ is also a lift over $S$, so it is $w$. By part 3 of @thm:smo-lifting, $h$ is étale.

From $Y$ we used only that it is unramified over $S$.
:::

::: solution exr:smo-not-reduced
Let $\theta = t^{1/p}$ and $K = k(\theta)$. The polynomial $u^p - t$ is irreducible over $k$ (A5, @ex:sepn-xp-t), so $k[u]/(u^p - t) = K$.

1. On $U$ put $u = x/y$. Then $U = \operatorname{Spec} k[u, y, 1/y]/(u^p - t) = \operatorname{Spec} K[y, 1/y]$. This is a localization of a principal ideal domain. The local ring at the generic point is the field $K(y)$. At the other points it is the ring $K[y]_{(h)}$ with a monic irreducible $h \neq y$, a discrete valuation ring. So $U$ is regular of dimension $1$. At the origin let $\mathfrak{m} = (x, y)$ in the local ring of the plane. The equation $x^p - ty^p$ lies in $\mathfrak{m}^p \subseteq \mathfrak{m}^2$ and is not $0$. So $X$ is not regular there (@cor:rlr-hypersurface).
2. We have $U \times_k \operatorname{Spec} k' = \operatorname{Spec} k'[u, y, 1/y]/((u - \theta)^p)$. The function $u - \theta$ is nilpotent and not $0$. So the scheme is not reduced. Both derivatives of $x^p - ty^p$ are $0$. So $\Omega_{X/k}$ is free of rank $2$. But $X$ is a curve in the plane, of dimension $1$. By @thm:smo-regular, $X$ is smooth over $k$ at no point.
3. In the chart $z = 1$ the ring is $k[x, y]/(x^p + sy^p + t)$. It is a localization of
$$ \mathbb{F}_p[s, t, x, y]/(t + x^p + sy^p) \cong \mathbb{F}_p[s, x, y] , $$
because we only invert the elements of $\mathbb{F}_p[s, t]$ that are not $0$. The polynomial ring is regular (@prop:rlr-polynomial), and so are its localizations. In the chart $y = 1$ we solve $x^p + s + tz^p = 0$ for $s$ in the same way. A point outside both charts has $y = z = 0$, so $x^p = 0$, and there is none. So the curve is regular. In each chart both derivatives are $0$, so $\Omega$ has rank $2$. The dimension is $1$, and the curve is smooth over $k$ at no point.
:::

::: hint exr:smo-section
On affine sets the section is a homomorphism $B \to A$. What does @eq:smo-second say for $A \to B \to A$?
:::

::: solution exr:smo-section
Choose affine open sets $\operatorname{Spec} B \ni x$ in $X$ and $\operatorname{Spec} A \ni s$ in $S$ such that $B$ is standard smooth over $A$. The set $\sigma^{-1}(\operatorname{Spec} B) \cap \operatorname{Spec} A$ is an open neighbourhood of $s$, so it contains some $D(a) \ni s$ with $a \in A$. Replace $A$ by $A_a$ and $B$ by $B_a$. Now $\sigma$ sends $\operatorname{Spec} A$ into $\operatorname{Spec} B$. If $\sigma(s') \in \operatorname{Spec} B$, then $s'$ is its image in $\operatorname{Spec} A$. So $\sigma(S) \cap \operatorname{Spec} B$ is the closed subscheme of the surjection $\sigma^\flat : B \to A$. Let $J$ be its kernel. For $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ and $a_i = \sigma^\flat(x_i)$ it is generated by $x_1 - a_1, \dots, x_n - a_n$.

We use @eq:smo-second for $A \to B \to B/J = A$. The structure map $A \to B \to B/J^2$ is a section of $B/J^2 \to A$. So $\beta$ is injective, and its image is a direct summand. As $\Omega_{A/A} = 0$, the map
$$ \beta : J/J^2 \to A \otimes_B \Omega_{B/A}, \qquad g \mapsto 1 \otimes dg , $$
is an isomorphism. Take the tensor product with $\kappa(s) = \kappa(x)$. We get an isomorphism $J \otimes_B \kappa(x) \to \Omega_{X/S} \otimes \kappa(x)$ of vector spaces of dimension $d$. Choose $g_1, \dots, g_d \in J$ whose classes are a basis of $J \otimes_B \kappa(x)$. By @prop:qcoh-nakayama they generate $J$ near $x$. Their differentials are a basis of $\Omega_{X/S} \otimes \kappa(x)$, so by @thm:smo-etale-local they are étale coordinates near $x$. Take for $U$ an open set on which both hold.
:::

::: solution exr:smo-dense
1. The set is open by @def:smo-smooth. Let $V \subseteq X$ be a nonempty open set, and let $\operatorname{Spec} B \subseteq V$ be affine and not empty. Let $\eta$ be a minimal prime of $B$. The local ring $B_\eta$ has one prime ideal, and it is reduced, so its maximal ideal is $0$. So $\mathcal{O}_{X,\eta}$ is a field, and $X$ is regular at $\eta$. As $k$ is perfect, $X$ is smooth at $\eta$ (@thm:smo-regular). So $V$ contains a smooth point.
2. Take $\operatorname{Spec} k[x, y]/(x^p - t)$ with $k = \mathbb{F}_p(t)$. This is $\operatorname{Spec} K[y]$ with the field $K = k(t^{1/p})$, so it is reduced, and even regular, of dimension $1$. Both derivatives of $x^p - t$ are $0$, so $\Omega$ has rank $2$ at each point. By @thm:smo-regular the scheme is smooth over $k$ at no point.
:::

::: hint exr:smo-minkowski
In part 1 the local ring of $\mathbb{Z}[x_1, \dots, x_n]$ has dimension $n + 1$, and its maximal ideal is generated by $p$ and the $n$ equations. In part 3 look at the discriminant of $K$.
:::

::: solution exr:smo-minkowski
1. The image of a closed point under a finite morphism is closed (@prop:mph-finite-closed), so $x$ lies over a prime $p$. By @def:smo-smooth we have $\mathcal{O}_{X,x} = R/(f_1, \dots, f_n)$, where $R$ is the local ring of $P = \mathbb{Z}[x_1, \dots, x_n]$ at a maximal ideal $\mathfrak{n}$ with $p \in \mathfrak{n}$. The ring $R$ is regular (@prop:rlr-polynomial). The ideal $\mathfrak{n}/(p)$ of $\mathbb{F}_p[x_1, \dots, x_n]$ has the height $n$ (@prop:rlr-polynomial-local), and $(0) \subset (p)$ is one more step. So $\dim R \ge n + 1$.

   By @prop:smo-unramified the maximal ideal of $\mathcal{O}_{X,x}$ is generated by $p$. So the maximal ideal of $R$ is generated by the $n + 1$ elements $p, f_1, \dots, f_n$. Hence $\dim R = n + 1$, and these elements are a regular system of parameters. By @prop:rlr-quotient, $\mathcal{O}_{X,x}$ is regular of dimension $1$. So it is a discrete valuation ring (@prop:rlr-dimension-one), with the maximal ideal $(p)$.
2. As $f$ is finite, $X = \operatorname{Spec} B$, where $B$ is a finitely generated $\mathbb{Z}$-module. Each local ring of $B$ is a localization of a local ring at a closed point. So all local rings are domains. As $X$ is connected, Noetherian and not empty, it is integral, as in question 2 of @chk:smo-regular. So $B$ is a domain. By part 1 each prime $p$ below a closed point is not $0$ in $B$. If a prime $q$ is $0$ in $B$, then all points lie over $q$, and this is a contradiction. So $\mathbb{Z} \subseteq B$, and the field of fractions $K$ of $B$ is a finite extension of $\mathbb{Q}$. The local rings of $B$ at the maximal ideals are integrally closed, so $B$ is integrally closed (@prop:intx-normal-local). It is also integral over $\mathbb{Z}$. So $B = \mathcal{O}_K$. By part 1 no prime $p$ is ramified in $K$: the maximal ideals of $\mathcal{O}_K$ over $p$ occur with the exponent $1$ in $p\,\mathcal{O}_K$.
3. This is the part from number theory. Minkowski's theorem says that the discriminant $d_K$ of a number field $K \neq \mathbb{Q}$ satisfies $\lvert d_K\rvert > 1$ [@minkowski1891] (T2, @thm:geon-ramified-prime). By Dedekind's theorem each prime divisor of $d_K$ is ramified in $K$ (T2, @thm:ramk-discriminant). So $K = \mathbb{Q}$ and $B = \mathbb{Z}$, and $f$ is an isomorphism.
:::
