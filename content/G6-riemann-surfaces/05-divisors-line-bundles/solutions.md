---
title: Solutions
---

## Check yourself

::: answer chk:divl-examples
1. $2 [0] - [1] - \infty$, by @eq:divl-rational-divisor. The function $(z - i)^2/z$ has the divisor $2 [i] - [0] - \infty$.
2. $\operatorname{div}(1/x) = 2 \infty - P_+ - P_-$, and $\operatorname{div}(x^2/y) = 2 P_+ + 2 P_- - Q_0 - \dots - Q_4 + \infty$, since $x^2/y$ has the order $-4 + 5 = 1$ at $\infty$.
3. $\operatorname{div} x + \operatorname{div}(dx/y) = P_+ + P_- - 2 \infty + 2 \infty = P_+ + P_-$.
:::

::: answer chk:divl-divisors
1. $\deg D = 2 - 3 + 1 = 0$, and $f = (z - 1)^2/z^3$ has the order $3 - 2 = 1$ at $\infty$.
2. By @prop:divl-torus-classes this holds exactly when $4a = 0$ in $\mathbb{C}/\Lambda$. The solutions are $a = \frac{1}{4} (m \omega_1 + n \omega_2)$ with $0 \leq m, n \leq 3$, so there are $16$.
3. $\operatorname{div}(x - 1) = 2 Q_0 - 2 \infty$, since $x - 1$ has a double zero at $Q_0$ and the pole of $x$ at $\infty$. If $Q_0 \sim \infty$, then $X$ would be biholomorphic to $\mathbb{P}^1$, but its genus is $2$.
:::

::: answer chk:divl-spaces
1. $1, 1/z, 1/z^2$ for $L(2 [0])$. A function in $L(\infty - [1])$ is a polynomial of degree at most $1$ with a zero at $1$, so $z - 1$ is a basis.
2. $1/(\wp - \wp(a))$. By @eq:divl-wp its divisor is $2 [0] - [a] - [-a]$, so it lies in the space. The divisor $[a] + [-a] - 2 [0]$ is principal, so the dimension is $1$.
3. The functions in $L(2 \infty)$ are $\alpha + \beta x$. The value at $P_+$ is $\alpha$, so $L(2 \infty - P_+)$ has the basis $x$. Since $x$ vanishes at $P_-$ too, $L(2 \infty - P_+ - P_-)$ is the same space. Both dimensions are $1$.
:::

::: answer chk:divl-bundles
1. $f_0 = z - 1$ on $U_0$ and $f_1 = 1$ on $U_1$, so $g_{10} = 1/(z - 1)$. The function $f = 1/(z - 1)$ has $\operatorname{div} f + [1] = \infty$.
2. The charts $z$ of $\mathbb{C}/\Lambda$ differ by constants, so all $dz_j/dz_i$ are $1$. Also $dz$ is a section without zeros and poles, so $K = 0$.
3. $t = f s$ with a meromorphic function $f$, the quotient of the coordinates. So $\operatorname{div} t - \operatorname{div} s = \operatorname{div} f$.
:::

::: answer chk:divl-degree
1. The constant $\lambda_1 = 1/5$ in @eq:divl-isomorphic turns it into $z^3$, which is @eq:divl-on with $n = -3$. The degree is $-3$.
2. The divisor of $s$ is effective of degree $0$, so it is $0$. By part 2 of @thm:divl-bundle-divisor, $L \cong O(0)$, the trivial bundle.
3. The charts $z$ have the transition functions $1$, so $h = 1$ in all charts satisfies @eq:divl-metric, and $|dz|^2 = 1$. The curvature is $\bar{\partial} \partial \log 1 = 0$, in accordance with the degree $0$.
:::

::: answer chk:divl-linear-systems
1. $L(2 \infty)$ consists of the $a + b z + c z^2$, so $|2 \infty|$ is a projective plane with the coordinates $(a : b : c)$. Its elements are the pairs of points of $\mathbb{P}^1$. The polynomial $z$ gives $\operatorname{div} z + 2 \infty = [0] + \infty$.
2. An effective divisor of degree $0$ is $0$, and $0 \sim [p] - [q]$ would mean $p = q$ by @prop:divl-torus-classes.
3. The line has the divisor $3 [a]$, so $3a = 0$. There are $9$ such points, $a = \frac{1}{3} (m \omega_1 + n \omega_2)$ with $0 \leq m, n \leq 2$, and $a = 0$ is one of them. Conversely, if $3a = 0$, then $3 [a] \sim 3 [0]$, so a line has the divisor $3 [a]$.
:::

## Exercises

::: solution exr:divl-rational
1. $f = (z - 1)(z + 1)/z$, so $\operatorname{div} f = [1] + [-1] - [0] - \infty$, of degree $0$.
2. $df = (1 + z^{-2}) \, dz = \frac{z^2 + 1}{z^2} \, dz$. It has simple zeros at $\pm i$ and a double pole at $0$. At $\infty$ the function $f$ has a simple pole, so $df$ has a double pole by @eq:sdf-order-df. So $\operatorname{div}(df) = [i] + [-i] - 2 [0] - 2 \infty$, of degree $-2$.
:::

::: solution exr:divl-equivalence
1. The principal divisors form a subgroup of $\operatorname{Div}(X)$ by @eq:divl-div-product and $\operatorname{div} 1 = 0$. The relation $\sim$ is congruence modulo this subgroup. In detail, $D - D = \operatorname{div} 1$. If $D - E = \operatorname{div} f$, then $E - D = \operatorname{div}(1/f)$. If also $E - F = \operatorname{div} g$, then $D - F = \operatorname{div}(fg)$. If $D - D' = \operatorname{div} f$ and $E - E' = \operatorname{div} g$, then $(D + E) - (D' + E') = \operatorname{div}(fg)$.
2. All coefficients are at least $0$ and their sum is $0$, so each is $0$.
:::

::: solution exr:divl-sphere-space
1. $1, z, z^2$, and $l(D) = 3 = 2 + 1$.
2. A function with at most simple poles at $0$ and $1$ and no pole at $\infty$ is $a + b/z + c/(z - 1)$ by partial fractions. The basis is $1, 1/z, 1/(z - 1)$, and $l(D) = 3 = 2 + 1$.
3. These are the polynomials of degree at most $3$ that are divisible by $(z - 1)^2$. The basis is $(z - 1)^2, z (z - 1)^2$, and $l(D) = 2 = 1 + 1$.
:::

::: solution exr:divl-base-points
The point $\infty$ is a base point of $|n \infty|$ exactly when $l((n - 1) \infty) = l(n \infty)$. For $n = 0$ we have $l(- \infty) = 0$ and $l(0) = 1$, so it is not. By @eq:divl-genus-two-dimensions the values for $n = 0, \dots, 6$ are $1, 1, 2, 2, 3, 4, 5$. The value stays the same for $n = 1$ and $n = 3$. So $\infty$ is a base point for $n = 1$ and $n = 3$, and it is none for $n = 0, 2, 4, 5, 6$. The constant $1 \in L(n \infty)$ gives the divisor $n \infty \in |n \infty|$, which contains no point $p \neq \infty$. So no such $p$ is a base point.
:::

::: solution exr:divl-sphere-bundle
1. On $U_0$ the function $z (z - 1)$ has simple zeros at $0$ and $1$ and no other zeros. On $U_1$ the function $1 - w = (z - 1)/z$ is holomorphic, with a simple zero at $w = 1$, that is, at $z = 1$, and no other zeros. So both are local equations of $[0] + [1]$. The transition function is $g_{10} = f_1/f_0 = \frac{z - 1}{z} \cdot \frac{1}{z (z - 1)} = z^{-2}$, which is @eq:divl-on with $n = 2$.
2. Here $s_1 = w^2 s_0(1/w)$. For $s_0 = z^2 + 1$ it is $1 + w^2$, with the value $1$ at $\infty$, so the divisor is $[i] + [-i]$. For $s_0 = z$ it is $w$, so the divisor is $[0] + \infty$. For $s_0 = 1$ it is $w^2$, so the divisor is $2 \infty$. All have degree $2$.
:::

::: solution exr:divl-torsion
1. We have $(y - i)(y + i) = y^2 + 1 = x^5$. At $P_+$ the factor $y + i$ has the value $2i$, and $x$ is a chart, so $y - i$ has order $5$. A zero of $y - i$ has $x = 0$ and $y = i$, so there is no other. The pole at $\infty$ is that of $y$, of order $5$.
2. By part 1, five times the class is $0$. So its order is $1$ or $5$. If it were $1$, then $P_+ \sim \infty$, and $X$ would be biholomorphic to $\mathbb{P}^1$. But $X$ has genus $2$.
3. $x - 1$ has a double zero at $Q_0$, so $\operatorname{div}(x - 1) = 2 Q_0 - 2 \infty$. From $2y \, dy = 5x^4 \, dx$: where $y \neq 0$, $x$ is a chart and $dy = \frac{5 x^4}{2y} \, dx$ has zeros of order $4$ at $P_+$ and $P_-$. At $Q_k$ the function $y$ is a chart, so $dy$ has order $0$. At $\infty$ the order is $-5 - 1 = -6$. So $\operatorname{div}(dy) = 4 P_+ + 4 P_- - 6 \infty$, of degree $2 = 2g - 2$.
:::

::: solution exr:divl-degree-zero
1. If $f \in L(D)$ is not $0$, then $\operatorname{div} f + D$ is effective of degree $0$, so it is $0$ by @exr:divl-equivalence, and $D = \operatorname{div}(1/f)$ is principal. So $l(D) = 0$ if $D$ is not principal. If $D$ is principal, then $D \sim 0$ and $l(D) = l(0) = 1$.
2. The degree of $K$ is $2g - 2 = 0$. By @prop:divl-canonical-bundle $\dim \Omega(X) = l(K)$. By part 1 this is $1$ if $K$ is principal and $0$ otherwise. If $\omega \in \Omega(X)$ is not $0$, then $\operatorname{div} \omega$ is effective of degree $0$, so it is $0$, and $\omega$ has no zeros.
:::

::: solution exr:divl-tensor
1. Take a cover with local equations $f_i$ of $D$ and $e_i$ of $E$ on the same sets $U_i$. Then $f_i e_i$ is a local equation of $D + E$. The transition function of $O(D + E)$ is $f_i e_i/(f_j e_j)$, the product of $f_i/f_j$ and $e_i/e_j$, and this is the transition function of $O(D) \otimes O(E)$.
2. The sections $f f_i$ and $g e_i$ have the product $f g \, f_i e_i$. So the map is $(f, g) \mapsto fg$. For $D = - \infty$ and $E = \infty$ on $\mathbb{P}^1$ we have $L(D) = 0$, so all products are $0$, but $L(D + E) = L(0) = \mathbb{C}$.
:::

::: solution exr:divl-torus-functions
1. By part 3 of @thm:divl-dimension-bound, $l(n [0])$ is $l((n - 1) [0])$ or one more, and it is one more exactly when a function has a pole of order $n$ at $[0]$ and no other pole. We have $l(0) = 1$. For $n = 1$ there is no such function (@cor:ell-no-order-one). For $n = 2, 3, 4$ the functions $\wp$, $\wp'$ and $\wp^2$ are examples. So the values for $n = 0, \dots, 4$ are $1, 1, 2, 3, 4$.
2. Differentiate $\wp'^2 = 4 \wp^3 - g_2 \wp - g_3$ and divide by $2 \wp'$. This gives $\wp'' = 6 \wp^2 - \frac{g_2}{2}$. So $\wp^2 = \frac{1}{6} \wp'' + \frac{g_2}{12}$.
3. Take
$$ f(z) = \det \begin{pmatrix} 1 & \wp(z) & \wp'(z) \\ 1 & \wp(a) & \wp'(a) \\ 1 & \wp(b) & \wp'(b) \end{pmatrix} . $$
It lies in $L(3 [0])$ and vanishes at $a$ and $b$, where two rows are equal. The coefficient of $\wp'$ is $\wp(b) - \wp(a)$, which is not $0$ since $b \neq \pm a$. So $f$ has a pole of order $3$, and $\operatorname{div} f = [a] + [b] + [c] - 3 [0]$ with $a + b + c = 0$ by @prop:divl-torus-classes. If $c$ is $a$ or $b$, that zero is double.
:::

::: solution exr:divl-degree-two
1. An effective divisor of degree $2$ is $[p] + [q]$. By @prop:divl-torus-classes it is equivalent to $D$ exactly when $p + q = S(D)$.
2. By @prop:divl-torus-spaces $l(D) = 2$, and $l(D - p) = 1$ for each $p$, since $D - p$ has degree $1$. So $|D|$ is base point free by @eq:divl-base-point-free. Let $f_0, f_1$ be a basis of $L(D)$. The divisors $E_0 = \operatorname{div} f_0 + D$ and $E_1 = \operatorname{div} f_1 + D$ have no common point, since a common point would be a base point: a combination $a_0 f_0 + a_1 f_1$ would lie in $L(D - p)$ for all $a_0, a_1$. The function $f_0/f_1$ has the divisor $E_0 - E_1$, so it has two zeros. Its degree is $2$, and it is $\varphi_D$ up to the order of the coordinates.
3. By @thm:divl-linear-system-map the fibre over a point of $\mathbb{P}^1$ is a divisor $[p] + [q]$ in $|D|$. The point $p$ is a ramification point exactly when $q = p$, that is, $2p = S(D)$. This equation has four solutions in $\mathbb{C}/\Lambda$, which differ by half periods.
:::

::: solution exr:divl-dimension-equality
Choose a point $p$, and let $E = D - (d - 1) p$, a divisor of degree $1$. By part 3 of @thm:divl-dimension-bound each step lowers the dimension by at most $1$, so $l(E) \geq d + 1 - (d - 1) = 2$. Let $f_0, f_1 \in L(E)$ be linearly independent. The divisors $\operatorname{div} f_j + E$ are effective of degree $1$, so they are points $q_0$ and $q_1$. They are different, since $f_0$ and $f_1$ are not proportional (@thm:divl-principal-degree). The function $f_0/f_1$ has the divisor $q_0 - q_1$. So it has exactly one pole, of order $1$, and $X$ is biholomorphic to $\mathbb{P}^1$ by @cor:brc-simple-pole.
:::

::: solution exr:divl-trivial-bundle
1. An isomorphism from the trivial bundle to $L$ carries the section $1$ to a holomorphic section without zeros. Conversely, let $s$ be such a section with the coordinates $s_i$. Then $g_{ij} = s_i s_j^{-1}$, which is @eq:divl-isomorphic with $\lambda_i = s_i$ and the trivial transition functions $1$. So $L$ is trivial.
2. If $L$ is trivial, so is $L^{-1}$, and both have the section $1$. Conversely, let $s$ and $t$ be nonzero holomorphic sections of $L$ and $L^{-1}$. Then $s_i t_i = (g_{ij} s_j)(g_{ij}^{-1} t_j) = s_j t_j$, so these products form one holomorphic function on $X$. It is constant by @thm:rsurf-compact-constant. It is not $0$, since $s$ and $t$ have finitely many zeros. So $s$ has no zeros, and part 1 applies.
3. An isomorphism from $L$ to itself is given by holomorphic functions $\lambda_i$ without zeros and $g_{ij} = \lambda_i g_{ij} \lambda_j^{-1}$. So $\lambda_i = \lambda_j$ on the overlaps. They form one holomorphic function on $X$, which is constant.
:::

::: solution exr:divl-canonical-metric
1. From $dw = - dz/z^2$ we get $|dw|^2 = |z|^{-4} (1 + |z|^2)^2 = (1 + |z|^{-2})^2 = (1 + |w|^2)^2$. This is smooth and positive at $w = 0$.
2. In the frame $dz$ the metric is $h = (1 + |z|^2)^2$, so $\log h = -2 \log h_0$ with the $h_0$ of @prop:divl-fubini-study. The curvature is $-2$ times that of $h_0$, so the integral is $-2 = 2 \cdot 0 - 2$.
3. The form $\alpha = \partial \log h_0 = - \bar{z} \, dz/(1 + |z|^2)$ is smooth on the disc, and $d \alpha = \Theta$. On $|z| = R$ we have $\bar{z} \, dz = R^2 \, dz/z$. So
$$ \int_{|z| < R} \Theta = \oint_{|z| = R} \alpha = - \frac{R^2}{1 + R^2} \, 2 \pi i , \qquad \frac{i}{2 \pi} \int_{|z| < R} \Theta = \frac{R^2}{1 + R^2} . $$
:::

::: solution exr:divl-quartic
1. The functions have poles of the orders $0, 2, 3, 4$ at $[0]$ and no other poles. So they lie in $L(4 [0])$ and are linearly independent, and $l(4 [0]) = 4$ by @prop:divl-torus-spaces.
2. Near $0$ divide by $\wp^2$. The map is $(1/\wp^2 : 1/\wp : \wp'/\wp^2 : 1)$, so $\varphi(0) = (0 : 0 : 0 : 1)$. The coordinate $\wp'/\wp^2 = -2z + \cdots$ has a nonzero derivative at $0$. Away from $[0]$ the first coordinate is $1$, so $\varphi(0)$ is taken only at $0$. There the coordinates $\wp$ and $\wp'$ separate the points by @prop:ell-torus-curve, and one of $\wp'$, $\wp''$ is not $0$, as in the proof of @prop:divl-torus-cubic. So $\varphi$ is an embedding.
3. The image satisfies both equations, by @thm:ell-differential-equation. Conversely, let $(X_0 : X_1 : X_2 : X_3)$ satisfy them. If $X_0 = 0$, then $X_1 = 0$, then $X_2 = 0$, and the point is $\varphi(0)$. If $X_0 = 1$, then $X_3 = X_1^2$ and $X_2^2 = 4 X_1^3 - g_2 X_1 - g_3$. By @prop:ell-torus-curve there is a $z \notin \Lambda$ with $\wp(z) = X_1$ and $\wp'(z) = X_2$.
:::

::: solution exr:divl-dedekind-weber
We use two facts. If $v(a) < v(b)$, then $v(a + b) = v(a)$, since otherwise $v(a) \geq \min(v(a + b), v(-b)) > v(a)$. And by @prop:divl-hyperelliptic-basis, $\mathbb{C}[x, y]$ is the ring of the functions in $M$ without poles outside $\infty$. Each $f \in M$ is a quotient $q_1/q_2$ of such functions with $q_2 \neq 0$, since a polynomial $q_2$ in $x$ with high zeros at the finite poles of $f$ removes them.

1. From $2 v(y) = v(h(x)) \geq 0$ we get $v(y) \geq 0$. So $v \geq 0$ on the nonzero elements of $\mathbb{C}[x, y]$. Suppose that $v(x - a) = 0$ for all $a \in \mathbb{C}$. Then $v = 0$ on the nonzero polynomials in $x$ and so on $\mathbb{C}(x)$, and $v(y) = 0$. Each $f \in M$ is $a + b y$ with $a, b \in \mathbb{C}(x)$, so $v(f) \geq 0$ for all $f \neq 0$. With $1/f$ also $v(f) \leq 0$. This contradicts that $v$ is onto. So there is an $a$ with $v(x - a) > 0$. Let $b^2 = h(a)$. Then $(y - b)(y + b) = h(x) - h(a)$ is a multiple of $x - a$, so $v(y - b) > 0$ or $v(y + b) > 0$. Choose the sign of $b$ so that $v(y - b) > 0$, and let $P = (a, b)$. Each $q \in \mathbb{C}[x, y]$ is $q(P) + (x - a) q' + (y - b) q''$ with $q', q'' \in \mathbb{C}[x, y]$. So $v(q) = 0$ if $q(P) \neq 0$, and $q \in I$ if $q(P) = 0$.
2. Let $f = q_1/q_2$ as above. Since $\operatorname{ord}_P f = 0$, $q_1$ and $q_2$ have the same order $m \geq 0$ at $P$. Let $r = (y + b)/(x - a)$. If $b \neq 0$, then $r$ has order $-1$ at $P$, and it has no pole at $(a, -b)$, where $y + b$ vanishes and $x - a$ has a simple zero. If $b = 0$, then $r$ has the order $1 - 2 = -1$ at $P$. In both cases $r$ has no other pole outside $\infty$. So $q_1 r^m$ and $q_2 r^m$ lie in $\mathbb{C}[x, y]$, have no zero at $P$, and have the quotient $f$. By part 1, $v(f) = 0$. Now let $t = x - a$ if $b \neq 0$ and $t = y$ if $b = 0$. Then $\operatorname{ord}_P t = 1$ and $v(t) > 0$. For $f \in M$ with $k = \operatorname{ord}_P f$ the function $f t^{-k}$ has order $0$ at $P$, so $v(f) = k \, v(t)$. Since $v$ is onto, $v(t) = 1$, and $v = \operatorname{ord}_P$.
3. Let $v(x) = -m < 0$. By the first fact $v(h(x)) = -(2g + 1) m$, and this is $2 v(y)$. So $m = 2e$ with an integer $e \geq 1$, and $v(x^i y^j) = - e (2i + (2g + 1) j) = e \operatorname{ord}_\infty(x^i y^j)$. For $j \leq 1$ these numbers are different for different $(i, j)$. So by the first fact $v(q) = e \operatorname{ord}_\infty q$ for each nonzero $q \in \mathbb{C}[x, y]$, and then for each $f \in M$. Since $v$ is onto, $e = 1$. Different points give different valuations: $\operatorname{ord}_\infty$ is negative on $x$, and $P = (a, b)$ is the only point at which $x - a$ and $y - b$ both have a positive order.
:::

::: solution exr:divl-brill-noether
1. The differential $f \omega_i$ has at most simple poles, and only at the points $p_k$. There $f \omega_i = (c_k/z_k + \cdots)(w_i(p_k) + \cdots) \, dz_k$, so its residue is $c_k B_{ik}$. By @thm:sdf-residue-theorem the sum of the residues is $0$.
2. The map $L(D) \to \mathbb{C}^d$, $f \mapsto (c_1, \dots, c_d)$, is linear. Its kernel consists of the holomorphic functions, the constants, of dimension $1$. By part 1 its image lies in the space of the $c$ with $B c = 0$, of dimension $d - \operatorname{rank} B$. So $l(D) \leq 1 + d - \operatorname{rank} B$.
3. By @prop:divl-canonical-bundle with $K = 2 \infty$, $dx/y$ and $x \, dx/y$ form a basis of $\Omega(X)$. If $x(p) = x(q)$, then $q = \sigma(p)$, and $x - x(p)$ has the divisor $p + q - 2 \infty$. So $D \sim 2 \infty$ and $l(D) = 2$. Let $x(p) \neq x(q)$. The differential $dx/y$ has no zeros outside $\infty$, so its coefficients $e_1$ at $p$ and $e_2$ at $q$ are not $0$. The matrix is
$$ B = \begin{pmatrix} e_1 & e_2 \\ x(p) \, e_1 & x(q) \, e_2 \end{pmatrix} , \qquad \det B = e_1 e_2 (x(q) - x(p)) \neq 0 . $$
So $\operatorname{rank} B = 2$ and $l(D) \leq 1$. The constants lie in $L(D)$, so $l(D) = 1$.
:::

::: solution exr:divl-compute
1. The dimensions for $n = 0, 1, \dots, 10$ are $1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9$, and $n + 1 - g = n - 1$ takes the values $-1, 0, 1, \dots, 9$. The numbers differ for $n = 0, 1, 2$, where $l(n \infty)$ is larger by $2$, $1$ and $1$. They agree for $3 \leq n \leq 10$. For $n = 10$ the basis is $1, x, x^2, y, x^3, xy, x^4, x^2 y, x^5$, in the order of the poles.
2. The program prints $P_+ + P_- - 2 \infty$ for $x$, the five points $Q_k$ and $-5 \infty$ for $y$, and for $x - 1 + y$ the point $Q_0$, four points $(r, 1 - r)$ with $r^4 + r^3 + r^2 + 2 = (r^2 - r + 1)(r^2 + 2r + 2) = 0$, and $-5 \infty$. All degrees are $0$. The test of the package checks this.
:::

::: solution exr:divl-lean
The two theorems are the two statements. The second one needs $c \neq 0$, since for $c = 0$ the product is the zero function, to which Mathlib gives the divisor $0$.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Meromorphic.Divisor

open MeromorphicOn

example (c : ℂ) (U : Set ℂ) : divisor (fun _ : ℂ => c) U = 0 := by
  exact divisor_const c

example (c : ℂ) (hc : c ≠ 0) (f : ℂ → ℂ) (U : Set ℂ) :
    divisor (c • f) U = divisor f U := by
  exact divisor_const_smul hc
```
:::
