---
title: Solutions
---

## Check yourself

::: answer chk:acrv-examples
1. The orders are $0, 2, 3, 4, 5, 6, 6$. Only the order $6$ occurs twice.
2. $x^5$ and $y^2$, both of order $10$.
3. As a polynomial in $x$ the equation $x^3 y + x + y^3 = 0$ has degree $3$, and a general value of $y$ is taken at three points. So $y$ has degree $3$.
:::

::: answer chk:acrv-function-field
1. The values over $t$ are $t + y$ and $t - y$ with $y^2 = t^5 - 1$. So $c_1 = 2t$ and $c_2 = t^2 - t^5 + 1$.
2. The degree is $2$, the degree of $z^2$. With $w = z$ we get $P = y^2 - x$.
3. $5$, since $y$ has one pole, of order $5$.
:::

::: answer chk:acrv-embedding
1. For $\deg D \geq 1$. For $\deg D = 0$ the map is constant, and for $\deg D < 0$ we have $l(D) = 0$.
2. $l(D) = 2$, and $l(D - p - q) = l(0) = 1 \neq 0$. For each $p$ there is such a $q$ by @prop:divl-torus-classes. So @eq:acrv-separate fails.
3. $\deg D = 7$ and $n = 4$. The curve has degree $7$ in $\mathbb{P}^4$.
:::

::: answer chk:acrv-algebraic
1. $f = z^2$, so $d = 2$. The values of $M/L_0 = z$ on the fibre over $t$ are $\pm \sqrt{t}$, and $G = X_1^2 - X_0 X_2$.
2. Both forms vanish at $\varphi(\infty) = (0 : 0 : 1)$.
3. $X_0 X_2 - X_1^2$ and $X_0 X_3 - X_1 X_2$. At $(1 : 0 : 0 : 0)$ the gradients are $(0, 0, 1, 0)$ and $(0, 0, 0, 1)$.
:::

::: answer chk:acrv-equivalence
1. $F(z) = z^3 + 1$, of degree $3$.
2. $Y$ is biholomorphic to $\mathbb{P}^1$, by @thm:acrv-equivalence.
3. It takes the constant $i$ to $-i$, and $F^*$ fixes the constants.
:::

::: answer chk:acrv-canonical
1. The genus is $3$, and $\varphi_K = (1 : x : x^2)$. It is not an immersion at the ramification points of $x$. These are the seven points $(e^{2 \pi i k/7}, 0)$ and $\infty$.
2. $3 - 3 = 0$, by @prop:acrv-nodes.
3. The line $y = 0$ meets the curve where $z^3 x = 0$. So $\operatorname{div} \omega_2 = 3 (1 : 0 : 0) + (0 : 0 : 1)$.
:::

::: answer chk:acrv-cubics
1. The third point on the line is $(2, 3)$, so the sum is $(2, -3)$.
2. $O$ and the three points $(e_i, 0)$ with $h(e_i) = 0$. For $2P = O$ means $P = -P$, and $-(x, y) = (x, -y)$.
3. The tangent at $O$ is $x + y = 0$. On it $x^3 + y^3 = 0$, so the equation becomes $z^3 = 0$. The points $(x : y : z)$, $(y : x : z)$ and $O$ lie on a line, since the difference of the first two vectors is a multiple of $(1, -1, 0)$. So $-(x : y : z) = (y : x : z)$ when the three points are different, and by continuity always.
:::

## Exercises

::: solution exr:acrv-p1-field
1. $f$ has poles of order $2$ at $0$ and at $\infty$ and no others, so it has degree $4$. By @thm:acrv-finite-extension the degree of the extension is $4$. The equation is $z^4 - f z^2 + 1 = 0$.
2. By @thm:acrv-equivalence they come from the automorphisms of $\mathbb{P}^1$. By @thm:rsurf-automorphisms they are given by $z \mapsto (az + b)/(cz + d)$ with $ad - bc \neq 0$.
:::

::: solution exr:acrv-degree-two
1. $1/(x - 1)$. The function $x$ has degree $2$ and is ramified at $(1, 0)$, so $x - 1$ has a double zero there and no other zero.
2. By @prop:acrv-hyperelliptic-canonical such a function is $m \circ x$ with a Möbius map $m$. Its poles form a fibre of $x$. So it exists if and only if $x(p) = x(q)$, that is, $p = (x_0, y_0)$ and $q = (x_0, -y_0)$ with $y_0 \neq 0$. Then $1/(x - x_0)$ is one.
3. There is none of degree $1$, since the genus is not $0$. The function $(y + i)/x^2$ has degree $3$. Near $(0, -i)$ we have $y + i = x^5/(y - i)$, so there is no pole there. At $(0, i)$ there is a pole of order $2$, and at $\infty$ one of order $5 - 4 = 1$.
:::

::: solution exr:acrv-quintic
1. $g = 4 \cdot 3/2 = 6$. Since $2H$ is canonical by @prop:acrv-plane-genus, $l(2H) = 6$.
2. Choose coordinates with $(0 : 1 : 0) \notin C$, and let $H$ be the divisor of $z = 0$. An effective canonical divisor is $\operatorname{div} \omega$ with $\omega = P \, dx/f_y$ and $\deg P \leq 2$. Let $Q = z^2 P(x/z, y/z)$. By the proof of @prop:acrv-plane-genus, $\operatorname{div} \omega = \operatorname{div}(Q/z^2) + 2H$. This is the divisor of the zeros of $Q$ on $C$.
:::

::: solution exr:acrv-genus-table
The outputs are $6 - 4 = 2$, $3 - 2 = 1$, $10$, $1 - 1 = 0$, and an error, since $3 - 4 < 0$. By @eq:acrv-delta-genus no irreducible quartic has points with $\delta = 3$ and $\delta = 1$. A quartic with such points is reducible.
:::

::: solution exr:acrv-two-functions
The function $f^i w^j$ lies in $L((i + j) D)$, and $i + j \leq 4d - 2$. So all $4d^2$ monomials lie in $L((4d - 2) D)$. By @thm:divl-dimension-bound its dimension is at most $(4d - 2) d + 1 = 4d^2 - 2d + 1$. This is less than $4d^2$. So the monomials are linearly dependent, and a nontrivial relation is the polynomial $R$.
:::

::: solution exr:acrv-base-points
1. By @prop:rroc-large-degree, $l(D) = \deg D + 1 - g$ and $l(D - p) = \deg D - g$, since $\deg(D - p) \geq 2g - 1$. So no $p$ is a base point (@eq:divl-base-point-free).
2. Let $D = K + p$. Then $l(D) = (2g - 1) + 1 - g = g = l(K) = l(D - p)$, so $p$ is a base point.
:::

::: solution exr:acrv-not-plane
1. For $g = 0, 1, 3, 6, 10$, with $d = 1$ or $2$, and $3, 4, 5, 6$. The curves $x^d + y^d + z^d = 0$ are smooth, and $(d - 1)(d - 2)/2$ increases for $d \geq 2$.
2. The genus is at least $3$. By @prop:rroc-plane-differentials, in homogeneous coordinates $\varphi_K$ is given by all monomials of degree $e = d - 3 \geq 1$. So all quotients $M L_0^{e - 1}/L_0^e = M/L_0$ of linear forms $M, L_0$ are quotients of holomorphic differentials. These quotients separate the points of $\mathbb{P}^2$, and near a point some of them are affine coordinates. So $\varphi_K$ is an embedding, and the curve is not hyperelliptic by @thm:acrv-canonical. Every surface of genus $2$ is hyperelliptic. For $d \leq 3$ the genus is at most $1$.
:::

::: solution exr:acrv-cusp
1. With $t = 1/s$ the point is $(t^3 : 1 : t^5)$, so the map extends with $\infty \mapsto (0 : 1 : 0)$. For $s \neq 0, \infty$ we have $s = y/x^2$ in the coordinates with $z = 1$, and $0 \mapsto (0 : 0 : 1)$. So the map is injective. Let $y^2 = x^5$. If $x \neq 0$, put $s = y/x^2$. Then $s^2 = x$ and $s^5 = s x^2 = y$. If $z = 0$, then $x = 0$. So the map is onto. Since $s = y/x^2$, the coordinates generate $\mathbb{C}(s)$, and $\mathbb{P}^1$ is the normalization.
2. The gradient of $y^2 z^3 - x^5$ is $(-5 x^4, 2 y z^3, 3 y^2 z^2)$. It vanishes at $(0 : 1 : 0)$ and $(0 : 0 : 1)$ only. At the first point the coordinates are $a = t^3$ and $b = t^5$, and the proof of @prop:acrv-hyperelliptic-closure gives $\delta = 4$. At the second point they are $s^2$ and $s^5$. A germ of order at least $4$ is $A_1(s^2) \, s^4 + A_2(s^2) \, s^5$, so it lies in $\mathcal{O}$. Below the order $4$ there are $1$ and $s^2$. So $\delta = 4 - 2 = 2$.
3. $6 - 4 - 2 = 0$, the genus of $\mathbb{P}^1$.
:::

::: solution exr:acrv-two-branches
1. The function $a$ is a chart at both points. A power series $H$ gives the germs $h_1 = H(a, \beta_1(a))$ and $h_2 = H(a, \beta_2(a))$. The difference $h_2 - h_1$ is divisible by $\beta_2 - \beta_1$, hence by $a^m$. Conversely, let $h_2 - h_1 = a^m u$. Since $\beta_2 - \beta_1 = a^m e$ with $e(0) \neq 0$, the series $H = h_1(a) + (b - \beta_1(a)) \, u(a)/e(a)$ gives the pair $(h_1, h_2)$. So $\mathcal{O}$ is given by the $m$ independent conditions that the first $m$ coefficients of $h_1$ and $h_2$ agree. Hence $\delta_q = m$.
2. With $a = x/y$ and $b = 1/y$ the curve is $b^2 = a^4 - b^4$. At the two points at infinity $x$ has a simple pole and $y$ a double one, so $a$ is a chart, and $b/a^2 = y/x^2$ takes the values $1$ and $-1$. So $\beta_1 - \beta_2 = 2a^2 + \cdots$, and $\delta = 2$. The curve has no other singular point. The formula gives $3 - 2 = 1$, and @prop:brc-hyperelliptic-genus gives $\lceil 4/2 \rceil - 1 = 1$.
:::

::: solution exr:acrv-origin
1. Let $R = P \ast Q$. By @eq:acrv-group-law, $A(R) = s - A(P) - A(Q)$. Since $A(O) = 0$, the third point on the line through $O$ and $R$ has the image $s - A(R) = A(P) + A(Q)$.
2. Let $P \neq Q$ be flexes, so $3 A(P) = 3 A(Q) = s$. For $R = P \ast Q$ we get $3 A(R) = 3s - s - s = s$, so $R$ is a flex. If $R = P$, then $2 A(P) + A(Q) = s = 3 A(P)$ and $Q = P$, a contradiction. In the same way $R \neq Q$.
:::

::: solution exr:acrv-prove-extension
1. A polynomial equation of degree $m < n$ for $w$ over $\mathbb{C}(f)$ gives, for general $t$ near $t_1$, a nonzero polynomial of degree at most $m$ with the $n$ different values of $w$ on $f^{-1}(t)$ as roots. This is impossible. So the equation of degree $n$ has the least degree, it is irreducible, and $1, w, \dots, w^{n - 1}$ is a basis of $\mathbb{C}(f, w)$.
2. For $t$ near $t_1$, outside a finite set, $w$ has $n$ different values on $f^{-1}(t)$ and $h$ has finite values there. The numbers $w(p_i) - w(p_j) + c (h(p_i) - h(p_j))$ with $i < j$ are not $0$, except for at most one $c$ for each pair. By @lem:acrv-symmetric, $w$ and $h$ satisfy equations of degree $n$, so $[\mathbb{C}(f, w, h) : \mathbb{C}(f)] \leq n^2$.
3. Choose $c$ that is good for part 2 and for the generation. Then $\mathbb{C}(f, w, h) = \mathbb{C}(f, w + ch)$ has degree $n$ over $\mathbb{C}(f)$ by part 1. It contains $\mathbb{C}(f, w)$, also of degree $n$. So the fields are equal, and $h \in \mathbb{C}(f, w)$. This holds for each $h$, so $\mathcal{M}(X) = \mathbb{C}(f, w)$. A suitable $w$ exists by @lem:acrv-values.
:::

::: solution exr:acrv-prove-embedding
1. A canonical divisor has degree $2g - 2$. The divisors $K - D$, $K - D + p$ and $K - D + p + q$ have degree at most $-3$, $-2$ and $-1$, so their spaces are $0$. Hence $l(D) = \deg D + 1 - g$, $l(D - p) = l(D) - 1$ and $l(D - p - q) = l(D) - 2$.
2. The first equation says that there are no base points. Let $p \neq q$. There is an $f \in L(D - q)$ that is not in $L(D - p - q)$. The hyperplane of $f$ contains $\varphi_D(q)$ and not $\varphi_D(p)$. For $p = q$ there is an $f \in L(D - p)$ that is not in $L(D - 2p)$. Its hyperplane pulls back to a divisor with the coefficient $1$ at $p$. Let $L$ be its linear form and $L'$ one with $L'(\varphi_D(p)) \neq 0$. Then $(L/L') \circ \varphi_D$ has a simple zero at $p$, so the derivative of $\varphi_D$ at $p$ is not $0$.
:::

::: solution exr:acrv-prove-canonical
Let $\Omega(-p)$ and $\Omega(-p - q)$ be the spaces of the $\omega \in \Omega(X)$ that vanish at $p$, and at $p$ and $q$ (doubly at $p$ if $p = q$). They are isomorphic to $L(K - p)$ and $L(K - p - q)$. By @prop:rroc-canonical, $\Omega(-p)$ has dimension $g - 1$. If the two spaces are equal, then $l(K - p - q) = g - 1$, and @thm:rroc-riemann-roch gives $l(p + q) = 2 + 1 - g + g - 1 = 2$. So there is a function that is not constant with at most the poles $p + q$. Its degree is $2$, since degree $1$ gives genus $0$. So $X$ is hyperelliptic. If $X$ is not hyperelliptic, then for all $p, q$ some $\omega$ vanishes at $p$ and not at $q$ (or, for $p = q$, to order exactly $1$ at $p$). So $\varphi_K$ is injective and an immersion, as in the solution of @exr:acrv-prove-embedding.

Conversely, let $f$ have degree $2$, and let $p + q$ be the divisor of its poles. Then $l(p + q) \geq 2$ and $l(K - p - q) = l(p + q) - 3 + g \geq g - 1$. So each $\omega$ that vanishes at $p$ vanishes at $q$, or doubly at $p$. Hence $\varphi_K(p) = \varphi_K(q)$, or the derivative of $\varphi_K$ at $p$ is $0$.
:::

::: solution exr:acrv-genus-three-quartic
1. $x, y, 1 \in L(K)$, so the products of four of them lie in $L(4K)$. Its degree is $16 \geq 2g - 1$, so $l(4K) = 16 + 1 - 3 = 14 < 15$.
2. By @thm:acrv-canonical $\varphi_K$ is an embedding. Let $L_0, L_1$ be linear forms without a common zero on the canonical curve. Then $L_1/L_0$ has degree $\deg K = 4$, and for all but finitely many $t$ the line $L_1 = t L_0$ meets the curve in $4$ different points. If a form $G$ of degree less than $4$ vanishes on the curve, then it vanishes on each of these lines. Their union is dense in $\mathbb{P}^2$, so $G = 0$.
3. If $F = AB$ with factors of smaller degree, then $A(x, y, 1) \, B(x, y, 1) = 0$ in the field $\mathcal{M}(X)$, so one factor vanishes at $(x, y, 1)$, against part 2. So $F$ is irreducible. After a linear change of coordinates $x$ is not constant and $F$ contains $Y^4$. A general fibre of $x$ consists of points with different $y$. By @thm:acrv-primitive each form that vanishes on the curve is a multiple of $F$. By part 1 of @thm:acrv-algebraic the curve is the set of the common zeros of these forms, which is $F = 0$. By @lem:acrv-plane-image it is smooth.
:::

::: solution exr:acrv-noether
1. The six products are independent, since a quadratic form that vanishes on the canonical curve is $0$ by part 2 of @exr:acrv-genus-three-quartic. Also $l(2K) = 8 + 1 - 3 = 6$.
2. A plane pulls back to a canonical divisor, of degree $2g - 2 = 6$. There are $10$ quadratic monomials in four variables, and $l(2K) = 12 + 1 - 4 = 9$. So some quadratic form $Q \neq 0$ vanishes on $C$. If $Q$ is a product of linear forms, one of them vanishes on $C$, but the basis of $\Omega(X)$ is independent. So $Q$ is irreducible. There are $20$ cubic monomials and $l(3K) = 18 + 1 - 4 = 15$. So the cubic forms that vanish on $C$ have at least the dimension $5$, and the multiples of $Q$ have the dimension $4$.
3. The quadratic forms in $g$ variables have the dimension $g(g + 1)/2$. By the theorem they map onto a space of dimension $l(2K) = 4g - 4 + 1 - g = 3g - 3$. The kernel has the dimension $g(g + 1)/2 - 3g + 3 = (g - 2)(g - 3)/2$. This is $0, 1, 3$ for $g = 3, 4, 5$.
:::

::: solution exr:acrv-chow
1. Suppose that $A$ is infinite. Since $\mathbb{P}^1$ is compact, $A$ has a limit point $q$, and $q \in A$. Near $q$ the functions that define $A$ have zeros with the limit $q$, so they are all $0$, and $A$ contains a neighbourhood of $q$. So the set of the limit points of $A$ is open. It is also closed and not empty, so it is $\mathbb{P}^1$.
2. Part 1 of @thm:acrv-algebraic.
3. Let $R(z, e^z) = 0$ with $R = \sum_{j \leq m} r_j(z) w^j$ and $r_m \neq 0$. Then $\sum_j r_j(z) e^{(j - m) z} = 0$. For real $z \to \infty$ the terms with $j < m$ tend to $0$, so $r_m(z) \to 0$, and the polynomial $r_m$ is $0$, a contradiction. The set is not closed: for $z = -n$ the points $(-n : e^{-n} : 1)$ tend to $(1 : 0 : 0)$, which is not in the set.
:::

::: solution exr:acrv-compute
1. The outputs are $\wp'^2 - 4 \wp^3 + 4 \wp = 0$ and $y^2 - x^5 + 1 = 0$, one relation in each case.
2. There are $7 + 4 + 2 = 13$ monomials, with $j = 0, 1, 2$, and $2$ relations. They are $y^2 - x^5 + 1 = 0$ and its product with $x$. All $13$ monomials lie in $L(12 \infty)$, of dimension $12 - 1 = 11$. This leaves at least $2$ relations. By @thm:acrv-primitive each relation is a multiple of $y^2 - x^5 + 1$, and only the factors $\alpha + \beta x$ keep the order at most $12$.
3. $\wp'' = z^{-4} (6 + 6 G_4 z^4 + \cdots)$. With $a = 2$, $b = 4$ and $N = 4$ the relation is $\wp'' - 6 \wp^2 + 30 G_4 = 0$, here $\wp'' = 6 \wp^2 - 2$.
:::

::: solution exr:acrv-lean
Both parts are computations with natural numbers.

```lean
import Mathlib.Tactic.NormNum

example : (4 - 1) * (4 - 2) / 2 = 3 ∧ (5 - 1) * (5 - 2) / 2 - 4 = 2 := by
  norm_num
```
:::
