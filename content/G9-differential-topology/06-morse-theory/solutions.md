---
title: Solutions
---

## Check yourself

::: answer chk:mrse-opening
1. The lowest point of the sphere and the bottom of the dent are minima, and at each of them a point comes in. The rim of the dent has in general one lowest and one highest point. At the lowest point of the rim the water of the lake meets the water outside, and a segment comes in. At the highest point a disc comes in. The sum is $1 + 1 - 1 + 1 = 2 = \chi(S^2)$. If the rim is a horizontal circle, all its points are critical, and the list does not apply.
2. The same things in the same order: a point, two segments and a disc. The old highest point is now the lowest one, and the two points of the hole change places.
3. $\chi = 1 - k + 1 = 2 - k$.
:::

::: answer chk:mrse-lemma
1. The derivative $(3x^2 - 3, 2y)$ vanishes at $(\pm 1, 0)$, and the Hessian matrix is $\operatorname{diag}(6x, 2)$. So $(1, 0)$ has the index $0$ and $(-1, 0)$ has the index $1$. For $-f$ the indices are $2$ and $1$.
2. It can be nondegenerate: $x^2 - y^2$ is $0$ on the line $x = y$ through the saddle point. If each point of the curve is critical, then $p$ is not isolated, and it is degenerate by @cor:mrse-isolated.
3. The proof needs $Q^T H_0 = H_0 Q$, and this holds for a power series in $B$. Other square roots of $B$ do not have this property. For $H = H_0 = I$ the matrix $B$ is $I$, and $Q = \begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$ satisfies $Q^2 = I$, but $Q^TQ \neq I$.
:::

::: answer chk:mrse-existence
1. In the coordinate $x$ the function is $ax + bx^2$. For $b \neq 0$ it has one critical point, with the second derivative $2b \neq 0$. For $b = 0$ and $a \neq 0$ it has none. So it is a Morse function for each $(a, b) \neq (0, 0)$.
2. The function $l_{\mathbf{a}}$ with $\mathbf{a} \neq \mathbf{0}$ has the two critical points $\pm\mathbf{a}/|\mathbf{a}|$, a maximum and a minimum, and both are nondegenerate. Only $\mathbf{a} = \mathbf{0}$ fails. For the ring all multiples of a vector on its axis fail too.
3. The function must have the constant value $0$ on $V$ and $1$ on $V'$, and no critical point near $\partial X$. In general $l_{\mathbf{a}}$ is not constant on $V$, so $g + l_{\mathbf{a}}$ is not $0$ there. Also $l_{\mathbf{a}}$ comes from an embedding of the interior only, and near $\partial X$ it can be unbounded.
:::

::: answer chk:mrse-regular
1. The coordinate with the minus sign is $y$, so $\xi = (x, -y)$. The gradient is $(2x, -2y)$. Its derivative at the origin has the eigenvalues $\pm 2$. A gradient-like field has the eigenvalues $\pm 1$ there in its Morse chart, and so in each chart. So the gradient is not gradient-like in our sense, although it has the same flow lines.
2. $M_{-1}$ is the half plane $x \leq -1$. $M_1$ is the half plane $x \leq 1$ without one point, and its fundamental group is $\mathbb{Z}$. So they are not diffeomorphic. No critical point lies between them, but $f^{-1}([-1, 1])$ is not compact.
3. Take the gradient for the metric in which $u$ and $v$ are orthogonal coordinates, changed near the critical points, and a level a little above the next lower critical level. For the minimum the disc is the point itself. For the point at the height $-R + r$ it is a segment of the circle $v = \pi$ on both sides of $u = \pi$, and its ends come near the minimum. For the point at the height $R - r$ it is a segment of the inner circle $u = \pi$ on both sides of $v = 0$, and its ends come near the other saddle point. For the maximum it is the whole part of the torus above the level.
:::

::: answer chk:mrse-cells
1. $M_a$ is homotopy equivalent to a point with three segments attached at their ends, a bouquet of three circles.
2. By $\mu(0) > \varepsilon$ the new value $F(p_i) = c - \mu(0)$ is below $c - \varepsilon$. So $F$ has no critical value in $[c - \varepsilon, c + \varepsilon]$. By $\mu' > -1$ the derivative $-1 - \mu'$ is negative, so $F$ has no new critical points.
3. For $a < 0$ the first space is $X_a \cup D_-(0) = \{ 0 \}$, since $X_a$ is empty. The second is $\{ 0 \}$ again, the third is $[-\sqrt\varepsilon, \sqrt\varepsilon]$, and the fourth is $[-\sqrt b, \sqrt b]$.
:::

::: answer chk:mrse-inequalities
1. By @cor:mrse-lacunary $H_0 \cong \mathbb{Z}$, $H_2 \cong \mathbb{Z}^3$ and $H_4 \cong \mathbb{Z}$, and all others are $0$. So $\chi(M) = 5$.
2. Three is impossible, since $\sum b_k = 4$. Five is impossible too: $c_0 - c_1 + c_2 = 0$, so the number of critical points is $2c_1$, which is even.
3. The strong inequality for $k = 1$ is $c_1 - 2 \geq b_1 - 1$, so $c_1 \geq b_1 + 1 \geq 1$. The sphere with a dent of @chk:mrse-opening has exactly one such point.
4. It says $H_k(M; F) = 0$ for each field $F$, by the weak inequality.
:::

::: answer chk:mrse-examples
1. The index of $p_k$ is twice the number of smaller coefficients. The coefficients are $5, -1, 2$, so the indices are $4, 0, 2$.
2. For $D = I$ the critical points are the symmetric matrices in $SO(3)$. These are $I$ and the half turns $2uu^T - I$ with a unit vector $u$. The half turns form a copy of $\mathbb{R}P^2$. They are not isolated, so $\operatorname{tr} X$ is not a Morse function.
3. The sum is $(-1)^0 + (-1)^4 + (-1)^3 + (-1)^7 = 0$. By @thm:oint-poincare-hopf a gradient-like field $\xi$ and the field $-\xi$ both have the index sum $\chi$. In dimension $7$ each index changes its sign, so $\chi = -\chi = 0$.
:::

::: answer chk:mrse-affine
1. Here $n = 2$, and $H_2(S^2) \cong \mathbb{Z}$ is free, while $H_k(S^2) = 0$ for $k > 2$. For $z = x + iy$ the equation says $|x|^2 - |y|^2 = 1$ and $x \cdot y = 0$. So $|z|^2 = 1 + 2|y|^2$. Its critical points are the points of the real sphere $y = \mathbf{0}$: for $y \neq \mathbf{0}$ the curve $t \mapsto \bigl( \sqrt{1 + t^2|y|^2} \; x/|x|, \, ty \bigr)$ in $V$ changes $|z|^2$ with a derivative that is not $0$. The critical points are not isolated, so $p = \mathbf{0}$ is one of the exceptions of measure zero.
2. Let $V$ be compact with $n \geq 1$. By @thm:pdual-closed the homology $H_{2n}(V; \mathbb{Z}/2)$ is not $0$. But $V$ is homotopy equivalent to a complex of dimension at most $n < 2n$.
3. $B(v, v')$ is the derivative of $w \mapsto dg_w(v')$ in the direction $v$. To get $B(v, iv') = iB(v, v')$ we need $dg_w(iv') = i\,dg_w(v')$ for all $w$ near $\mathbf{0}$. For $w = \mathbf{0}$ this only says $0 = 0$.
:::

::: answer chk:mrse-computing
1. The map $T$ then need not be a contraction. The square can contain two critical points, and the iteration finds one of them or a point outside. Also the test $|T(m) - m| > \frac32 R$ can drop a square with a critical point.
2. Let the vertices be $v_1, \dots, v_n$ in cyclic order and $e_i$ the edge from $v_i$ to the next vertex. The pairs $(v_i, e_i)$ for $i < n$ are a discrete gradient with the critical cells $v_n$ and $e_n$. Without a critical vertex $H_0$ would be $0$ by @thm:mrse-discrete, and this is false.
3. The algorithm uses only the order of the values. Number the vertices and say that of two vertices with the same height the one with the larger number is higher.
:::

::: answer chk:mrse-g29-link
1. The derivative $4x^3 + 2ax + b$ has one, two or three real zeros. If there are two, one of them is a double zero, and this critical point is degenerate. If all are nondegenerate, there is one critical point, a minimum, or there are three, two minima and a maximum between them, since $f \to \infty$ on both sides.
:::

## Exercises

::: solution exr:mrse-cosines
1. The derivatives $-\sin x$ and $-\sin y$ vanish at four points. The Hessian matrix is $\operatorname{diag}(-\cos x, -\cos y)$. So $(0, 0)$ has the value $2$ and the index $2$, the points $(\pi, 0)$ and $(0, \pi)$ have the value $0$ and the index $1$, and $(\pi, \pi)$ has the value $-2$ and the index $0$. The sum $1 - 2 + 1 = 0$ is $\chi$ of the torus.
2. No critical value lies between $-2$ and $-1$, so $M_{-1}$ is diffeomorphic to a small sublevel set at the minimum, a disc. In the same way $\{ f \geq 1 \}$ is a disc around the maximum. So $M_1$ is the torus without an open disc. At the level $0$ two cells of dimension $1$ are attached at the same time. Up to homotopy $M_1$ is a bouquet of two circles.
:::

::: solution exr:mrse-cusp
1. The origin is a critical point, and the Hessian matrix there is $\operatorname{diag}(2, 0)$. It is not invertible.
2. The gradient is $(2x, 3y^2 - \varepsilon)$ and the Hessian matrix is $\operatorname{diag}(2, 6y)$. For $\varepsilon > 0$ there is a minimum at $(0, \sqrt{\varepsilon/3})$ and a point of index $1$ at $(0, -\sqrt{\varepsilon/3})$. For $\varepsilon < 0$ there is no critical point.
3. It is $1 - 1 = 0$ in the first case and $0$ in the second. So the two critical points come together and vanish, and the alternating sum stays.
:::

::: solution exr:mrse-genus
1. By @prop:cell-surfaces the Betti numbers of $M_g$ are $1, 2g, 1$. So there are at least $2g + 2$ critical points.
2. Over $\mathbb{Q}$ the Betti numbers of $N_h$ are $1, h - 1, 0$, and the bound is $h$. Over $\mathbb{Z}/2$ we get from $H_1(N_h) \cong \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$ and @thm:coh-uct-homology the numbers $1, h, 1$, since the summand $\mathbb{Z}/2$ counts in the degrees $1$ and $2$. So there are at least $h + 2$ critical points. The field $\mathbb{Z}/2$ gives the better bound.
:::

::: solution exr:mrse-negative
1. $\operatorname{Hess}_p(-f) = -\operatorname{Hess}_p f$. The positive directions become negative, so the index is $n - \lambda$.
2. $d(\varphi \circ f) = \varphi'(f) \, df$, so the critical points are the same. At a critical point the term with $\varphi''$ contains $df_p = 0$. So the Hessian is $\varphi'(f(p)) \operatorname{Hess}_p f$, a positive multiple. The function $\varphi \circ f$ is a Morse function with the same indices.
3. $d(f^2) = 2f \, df$, and since $f$ has no zero, the critical points are the same. The Hessian at $p$ is $2f(p) \operatorname{Hess}_p f$. So $f^2$ is a Morse function, with the index $\lambda$ where $f(p) > 0$ and $n - \lambda$ where $f(p) < 0$. At a zero $q$ of $f$ also $d(f^2)_q = 0$, so all zeros are critical points of $f^2$, with the Hessian $2 \, df_q(v) \, df_q(w)$. This form has rank at most $1$. For $n \geq 2$ it is degenerate. For $n = 1$ it is nondegenerate exactly if $df_q \neq 0$. For $n = 0$ all points are critical and nondegenerate for every function.
:::

::: solution exr:mrse-one-variable
1. Integration by parts as in @lem:mrse-hadamard gives $f(x) = x^2 g(x)$. The function $g$ is smooth, and $g(0) = \frac12 f''(0) > 0$. So $\sqrt g$ is smooth near $0$, and $y = x\sqrt{g(x)}$ has the derivative $\sqrt{g(0)} \neq 0$ at $0$.
2. Let $z$ be a coordinate near $0$ with $z^2 = f = y^2$. Then $z(0) = 0$ and $z = \pm y$ at each point. On each side of $0$ neither $y$ nor $z$ has a zero, so the sign is constant there. If the signs on the two sides were different, $z$ would be $|y|$ or $-|y|$, and this has no derivative at $0$. So $z = y$ or $z = -y$.
3. $1 - \cos x = 2\sin^2(x/2)$ gives $y = \sqrt2 \sin(x/2)$. Its derivative $\cos(x/2)/\sqrt2$ is positive exactly on $(-\pi, \pi)$ around $0$, and at $\pm\pi$ lie the next critical points of $f$. In the same way $\cosh x - 1 = 2\sinh^2(x/2)$ gives $y = \sqrt2 \sinh(x/2)$, a coordinate on all of $\mathbb{R}$.
:::

::: solution exr:mrse-odd
1. By @exr:mrse-negative $c_k(-f) = c_{n-k}(f)$. Apply @eq:mrse-euler to both functions:
$$ \chi(M) = \sum_k (-1)^k c_{n-k}(f) = (-1)^n \sum_k (-1)^k c_k(f) = (-1)^n \chi(M) . $$
For odd $n$ this gives $\chi(M) = 0$.
2. The number $\sum c_k$ has the same parity as $\sum (-1)^k c_k = 0$.
3. The number has the parity of $\chi(M)$. For a connected surface it is odd exactly if $M$ is some $N_h$ with odd $h$, since $\chi(M_g) = 2 - 2g$ and $\chi(N_h) = 2 - h$. For a surface with more components it is odd exactly if the number of these components is odd.
:::

::: solution exr:mrse-product
1. $dh = (df, dg)$ vanishes at $(x, y)$ exactly if $x$ and $y$ are critical. In product coordinates the Hessian matrix has the two Hessian matrices as blocks and $0$ in the other places. So it is invertible, and the indices add. This gives the formula. For $\chi$ multiply out:
$$ \sum_k (-1)^k c_k(h) = \Bigl( \sum_i (-1)^i c_i(f) \Bigr) \Bigl( \sum_j (-1)^j c_j(g) \Bigr) . $$
2. By @thm:mrse-cw $M$ and $N$ are homotopy equivalent to finite CW complexes. So @thm:cup-kunneth gives $\dim H^k(M \times N; F) = \sum_{i+j=k} \dim H^i(M; F) \dim H^j(N; F)$. Over a field homology and cohomology have the same dimensions (@thm:coh-uct). So the Betti numbers satisfy the same formula as the $c_k$, and $h$ is perfect.
3. The function $\cos x$ on $S^1$ has the numbers $1, 1$, so it is perfect. By part 2 the function $\cos x_1 + \dots + \cos x_n$ is perfect on $T^n$ with $c_k = b_k = \binom{n}{k}$. So each Morse function has at least $\sum_k b_k = 2^n$ critical points, and this one has exactly so many.
:::

::: solution exr:mrse-spheres
1. The function $x_0$ on $S^p$ has the critical points $\pm\mathbf{e}_0$. Near them $x_0 = \pm\sqrt{1 - |x'|^2}$ in the other coordinates $x'$. So $\mathbf{e}_0$ is a nondegenerate maximum of index $p$, and $-\mathbf{e}_0$ is a minimum of index $0$. By @exr:mrse-product $f$ has four critical points.

| $(x_0, y_0)$ | $(-1, -1)$ | $(1, -1)$ | $(-1, 1)$ | $(1, 1)$ |
| --- | --- | --- | --- | --- |
| Value | $-3$ | $-1$ | $1$ | $3$ |
| Index | $0$ | $p$ | $q$ | $p + q$ |

2. The differences of the indices are $p$, $q$, $|p - q|$ and $p + q$. So we need $p \geq 2$, $q \geq 2$ and $|p - q| \neq 1$.
3. The inclusion $x \mapsto (x, y_0)$ of $S^p$ followed by the projection to $S^p$ is the identity. So $H_p(S^p \times S^q) \to H_p(S^p) \cong \mathbb{Z}$ is surjective, and in the same way $H_q(S^p \times S^q) \to H_q(S^q)$ is. For $p = q$ the two projections together give a surjective map to $\mathbb{Z}^2$, since the inclusion of one factor followed by the projection to the other is constant. So over $\mathbb{Q}$ we have $b_p \geq 1$ and $b_q \geq 1$, and $b_p \geq 2$ for $p = q$. Also $b_0 = 1$, since the product is connected. These bounds are the numbers $c_0$, $c_p$ and $c_q$, so by the weak inequalities they are equalities. The numbers $c_k$ and $b_k$ have the same alternating sum, so $b_{p+q} = c_{p+q} = 1$ too.

So $f$ is perfect over $\mathbb{Q}$, and all cellular boundary maps have the rank $0$. They are integer matrices, so they are $0$. Hence $H_k(S^p \times S^q; \mathbb{Z})$ is free of rank $c_k$: one summand $\mathbb{Z}$ for each of the degrees $0$, $p$, $q$ and $p + q$, and $\mathbb{Z}^2$ in the degree $p$ if $p = q$.
:::

::: solution exr:mrse-three
1. On each component $f$ has a minimum and a maximum. They are different points, since a constant function on a surface has degenerate critical points only. So each component has at least two critical points, and there is only one component.
2. There is a point of index $0$ and one of index $2$. By @eq:mrse-strong for $k = 1$ we have $c_1 \geq c_0 - 1 + b_1 \geq c_0 - 1$, and for $-f$ this says $c_1 \geq c_2 - 1$. If the third index were $0$ or $2$, then $c_1 = 0$ and $c_0 = 2$ or $c_2 = 2$, a contradiction. So the third index is $1$.
3. Now $\chi(M) = 1 - 1 + 1 = 1$. By @thm:cw-rado and @lem:cw-one-polygon $M$ is homeomorphic to the surface of a word, and @thm:cw-classification lists these surfaces. $S^2$ and $M_g$ have an even Euler characteristic, and $N_h$ has $2 - h$. So $M$ is homeomorphic to $N_1 = \mathbb{R}P^2$. The function $x_1^2 + 2x_2^2$ of @ex:mrse-rpn for $n = 2$ has three critical points.
:::

::: solution exr:mrse-focal
1. The derivative of $L_p$ in the direction $w \in T_xM$ is $2\langle x - p, w \rangle$. It vanishes for all $w$ exactly if $p - x \perp T_xM$.
2. Let $x(u)$ be a parametrization of $M$ near the point, with the partial derivatives $x_i$ and $x_{ij}$, and let $v = p - x$. The Hessian of $L_p$ is given by
$$ \tfrac12 \operatorname{Hess}(x_i, x_j) = \langle x_i, x_j \rangle - \langle x_{ij}, v \rangle . $$
Take a curve $(x(t), v(t))$ in $\nu_M$ through $(x, v)$ with $\dot x = w = \sum_i a_i x_i$. Differentiate $\langle x_j(x(t)), v(t) \rangle = 0$ to get $\langle x_j, \dot v \rangle = -\sum_i a_i \langle x_{ij}, v \rangle$. Hence
$$ \langle x_j, \dot x + \dot v \rangle = \tfrac12 \operatorname{Hess}(w, x_j) , \qquad dE(\dot x, \dot v) = \dot x + \dot v . $$
Suppose that $dE$ vanishes on $(\dot x, \dot v) \neq 0$. If $w = \mathbf{0}$, then $\dot x + \dot v = \dot v \neq \mathbf{0}$, a contradiction. So $w \neq \mathbf{0}$ and $\operatorname{Hess}(w, \cdot) = 0$, and the critical point is degenerate.

Conversely let $w \neq \mathbf{0}$ and $\operatorname{Hess}(w, \cdot) = 0$. Then $m = \dot x + \dot v$ is orthogonal to $T_xM$ for each curve with $\dot x = w$. The vector $(\mathbf{0}, m)$ is tangent to the fibre of $\nu_M$ at $(x, v)$, and so $(w, \dot v - m)$ is a tangent vector of $\nu_M$. It is not $0$, and $dE$ maps it to $\mathbf{0}$. The dimensions of $\nu_M$ and $\mathbb{R}^N$ are equal, so $(x, v)$ is a critical point of $E$.

So $L_p$ is a Morse function exactly if $p$ is a regular value of $E$. By @thm:msrd-morse-sard almost every $p$ is one.

3. For $p = x(s) + \rho n(s)$ the formula of part 2 with $|x'| = 1$ and $\langle x'', p - x \rangle = \rho\kappa$ gives $\operatorname{Hess}(x', x') = 2(1 - \rho\kappa)$. The point is degenerate exactly for $\rho = 1/\kappa$, when $p$ is the centre of curvature. The index is $1$ for $\rho\kappa > 1$, when $p$ lies beyond the centre of curvature. For all other $\rho \neq 1/\kappa$ it is $0$.
4. In the coordinate $x$ we have $L_p = x^2 + (x^2 - t)^2$, with the first derivative $2x(1 + 2x^2 - 2t)$ and the second $2 + 12x^2 - 4t$. For $t < \frac12$ the only critical point is $x = 0$, with the index $0$. For $t > \frac12$ the point $x = 0$ has the index $1$, and there are two more points, $x = \pm\sqrt{t - \frac12}$, with the second derivative $8t - 4 > 0$ and the index $0$. For $t = \frac12$ the point $x = 0$ is degenerate, and $(0, \frac12)$ is the centre of curvature at the vertex.
:::

::: solution exr:mrse-strong
Let $s_k = \sum_{i \leq k} (-1)^{k-i}(c_i - b_i)$ and $s_{-1} = 0$. Then $s_k + s_{k-1} = c_k - b_k$ for all $k \geq 0$, and the strong inequalities say $s_k \geq 0$.

1. The sum of $s_k \geq 0$ and $s_{k-1} \geq 0$ is $c_k - b_k \geq 0$. For $k = n + 1$ we have $s_{n+1} = -s_n$, since $c_{n+1} = b_{n+1} = 0$. Both are at least $0$, so $s_n = 0$. This is the formula for the alternating sums.
2. If the strong inequalities hold, then $s_k = 0$ for all $k \geq n$ by part 1. Put $r_k = s_k$. The coefficient of $t^k$ in $(1 + t)\sum r_kt^k$ is $r_k + r_{k-1} = c_k - b_k$, and this is @eq:mrse-polynomial. Conversely let @eq:mrse-polynomial hold with $r_k \geq 0$. Then $r_k + r_{k-1} = c_k - b_k$ with $r_{-1} = 0$. By induction $r_k = s_k$, so $s_k \geq 0$.
3. From $0 = c_{k-1} \geq b_{k-1} \geq 0$ we get $r_{k-1} + r_{k-2} = 0$, so $r_{k-1} = 0$. In the same way $r_{k+1} + r_k = 0$ gives $r_k = 0$. So $c_k - b_k = r_k + r_{k-1} = 0$.
4. For $k = 1$ the strong inequality is $c_1 - c_0 \geq b_1 - b_0$, and here $b_0 = 1$ and $b_1 \geq 0$.
:::

::: solution exr:mrse-grassmannian
1. The projection onto $e^{tY}S$ is $e^{tY}P_Se^{-tY}$, since $e^{tY}$ is unitary. With $P = P_S$ the derivative of $f$ is
$$ \operatorname{tr}\bigl( D(YP - PY) \bigr) = \operatorname{tr}\bigl( Y(PD - DP) \bigr) . $$
The matrix $Z = PD - DP$ is skew-Hermitian. At a critical point the derivative vanishes for $Y = Z$. But $\operatorname{tr}(Z^2) = -\operatorname{tr}(ZZ^*)$ is minus the sum of the squares of the absolute values of the entries of $Z$. So $Z = 0$, and $P$ commutes with $D$. The diagonal entries of $D$ are different, so $P$ is diagonal, with the entries $0$ and $1$. So $S$ is the span of two of the vectors $\mathbf{e}_i$, and there are $\binom42 = 6$ such spaces.
2. Order the basis with $I$ first. The columns of $B = \begin{pmatrix} 1 \\ A \end{pmatrix}$ are a basis of $S$, and $P_S = B(B^*B)^{-1}B^*$. Let $D_I$ and $D_J$ be the blocks of $D$. Then
$$ f(S) = \operatorname{tr}\bigl( (1 + A^*A)^{-1}(D_I + A^*D_JA) \bigr) = \operatorname{tr} D_I + \operatorname{tr}(A^*D_JA) - \operatorname{tr}(A^*A D_I) + O(|A|^4) . $$
The two traces of second order are $\sum j|a_{ji}|^2$ and $\sum i|a_{ji}|^2$. This gives the claim. In particular all six points are critical and nondegenerate.
3. Each pair $(i, j)$ with $j < i$ gives two negative directions, the real and the imaginary part of $a_{ji}$. So the index of the span for $I$ is twice the number of pairs $i \in I$, $j \in J$ with $j < i$.

| $I$ | $1, 2$ | $1, 3$ | $1, 4$ | $2, 3$ | $2, 4$ | $3, 4$ |
| --- | --- | --- | --- | --- | --- | --- |
| Value | $3$ | $4$ | $5$ | $5$ | $6$ | $7$ |
| Index | $0$ | $2$ | $4$ | $4$ | $6$ | $8$ |

All indices are even. By @cor:mrse-lacunary $H_k(X; \mathbb{Z})$ is $\mathbb{Z}$ for $k = 0, 2, 6, 8$, it is $\mathbb{Z}^2$ for $k = 4$, and it is $0$ in all other degrees. So $\chi(X) = 6$.

4. With skew-symmetric $Y$ and real $A$ the same computation holds, and each pair gives one negative direction. So the indices are $0, 1, 2, 2, 3, 4$, and $\chi(X') = 1 - 1 + 2 - 1 + 1 = 2$. The Betti numbers over each field are at most $1, 1, 2, 1, 1$. The principle of the gap does not apply, and to find the homology we would have to study the boundary maps.
:::

::: solution exr:mrse-orthogonal
1. We have $\operatorname{tr}(U\Sigma VX) = \operatorname{tr}(\Sigma \cdot VXU)$, and $X \mapsto VXU$ is a diffeomorphism of $O(3)$. It maps critical points to critical points and keeps the Hessians. It can exchange the two components.
2. Let $D = \Sigma$. As in @ex:mrse-so3, $X$ is critical exactly if $S = \Sigma X$ is symmetric, and at a diagonal critical point $X = \operatorname{diag}(e_1, e_2, e_3)$ the Hessian is given by @eq:mrse-so3 with $d_i = \sigma_i$.

If $\sigma_i = \sigma_j$ for some $i \neq j$, take a diagonal $X$ with $e_i = 1$ and $e_j = -1$. It is critical, and the coefficient of $a_{ij}^2$ is $0$. So $f$ is not a Morse function.

Let the $\sigma_i$ be different. If $S = \Sigma X$ is symmetric, then $S^2 = SS^T = \Sigma^2$, so $S$ commutes with $\Sigma^2$ and is diagonal. Row $i$ of $\Sigma X$ is $\sigma_i$ times row $i$ of $X$. So for $\sigma_i > 0$ row $i$ of $X$ is $\pm\mathbf{e}_i$. At most one $\sigma_i$ is $0$. The row that belongs to it is a unit vector orthogonal to the other two, so it is $\pm\mathbf{e}_i$ too. Hence $X$ is diagonal. For $i < j$ the number $\sigma_ie_i + \sigma_je_j$ has the sign of $e_j$, since $\sigma_j > \sigma_i \geq 0$. So all coefficients of the Hessian are different from $0$, and $f$ is a Morse function.

3. The critical points are the eight matrices $\operatorname{diag}(e_1, e_2, e_3)$. The index is the number of pairs $i < j$ with $e_j = 1$, so $e_2 = 1$ contributes $1$ and $e_3 = 1$ contributes $2$. The sign $e_1$ does not matter for the index. For each choice of $e_2$ and $e_3$ it is fixed by the determinant. So on each component there is one critical point of each index $0, 1, 2, 3$.
4. For different singular values $\sigma_1 < \dots < \sigma_n$ the critical points in the case $D = \Sigma$ are the matrices $\operatorname{diag}(e_1, \dots, e_n)$, and the index is the sum of all $j - 1$ with $e_j = 1$. The proof is the same. On each component the sign $e_1$ is determined by the others. So the numbers $c_k$ are the coefficients of
$$ (1 + t)(1 + t^2) \cdots (1 + t^{n-1}) . $$
For $n = 4$ this is $1 + t + t^2 + 2t^3 + t^4 + t^5 + t^6$. So $SO(4)$ has two critical points of index $3$ and one of each other index from $0$ to $6$.
:::

::: solution exr:mrse-fundamental-group
1. By @thm:mrse-cw $M$ is homotopy equivalent to a finite CW complex $K$ with $c_k$ cells of dimension $k$. $K$ is connected, and so is its $1$-skeleton, since the boundary of a cell of dimension at least $2$ has a connected image. Let $T$ be a maximal tree in the $1$-skeleton. It contains all $c_0$ vertices, so it has $c_0 - 1$ edges. By @prop:cw-presentation $\pi_1(K)$ has one generator for each of the $c_1 - c_0 + 1$ other edges and one relation for each of the $c_2$ cells of dimension $2$.
2. The local minima are the critical points of index $0$, so $c_0 = 1$ and $c_1 = 0$. So there is no generator.
3. Here $c_0 = c_3 = 1$. By @prop:pdual-odd-euler $0 = \chi(M) = c_0 - c_1 + c_2 - c_3$, so $c_1 = c_2$. The presentation of part 1 has $c_1$ generators and $c_2$ relations.
:::

::: solution exr:mrse-hypersurface
1. $V$ has the complex dimension $n = 2$. By @thm:mrse-affine-varieties its homology vanishes in all degrees $k > 2$, and $H_2$ is free.
2. Let $G = w\,g(z_1, z_2) - 1$. On $V = \{ G = 0 \}$ we have $\partial G/\partial w = g \neq 0$, so $V$ is a nonsingular affine hypersurface. The map $(z_1, z_2) \mapsto (z_1, z_2, 1/g(z_1, z_2))$ from $U$ to $V$ is smooth, and the projection is its smooth inverse. So $H_k(U; \mathbb{Z}) = 0$ for $k \geq 3$, and $H_2(U; \mathbb{Z})$ is free of finite rank.
3. For $g = z_1z_2$ we get $U = (\mathbb{C} \setminus \{ 0 \})^2$, which is homotopy equivalent to the torus $S^1 \times S^1$. So $H_2(U) \cong \mathbb{Z}$. The space $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ is homotopy equivalent to $S^3$ and has $H_3 \cong \mathbb{Z}$. So it is not $U$ for a polynomial that is not constant. For a constant $g$ the set $U$ is empty or $\mathbb{C}^2$.
4. The step is @eq:mrse-minus. A real tangent space has no multiplication by $i$, and the quadratic form $B(v, v)$ can have the same sign for all $v$. On the sphere $L_p$ has a maximum of index $2$ for each $p \neq \mathbf{0}$.
:::

::: solution exr:mrse-lefschetz
1. The set $\{ x \in V : L_p(x) < a \}$ is open in $V$, and $V$ is open in $W$. So its complement $W_a$ is closed. The set $\{ x \in V : L_p(x) \leq a \}$ is compact, since $L_p$ is proper. So its complement in $W$ is open. It contains $A$ and lies in $W_a$. Let $O$ be an open neighbourhood of $A$. Then $W \setminus O$ is a compact subset of $V$, so $L_p < a$ on it for large $a$, and then $W_a \subseteq O$.
2. By @prop:mrse-half-index a critical point of $L_p$ has an index $\lambda \leq n$. For $-L_p$ its index is $2n - \lambda \geq n$. By @prop:mrse-finite there are finitely many critical points. Let $V^s = \{ x \in V : L_p(x) \geq s \}$, a sublevel set of $-L_p$. The sets between two levels are compact. So @thm:mrse-regular-interval and @thm:mrse-cell apply to $-L_p$, and for $s < s'$ with at most one critical value between them, $V^s$ is homotopy equivalent to $V^{s'}$ with cells of dimension at least $n$ attached. The equivalence in @thm:mrse-cell is an inclusion, so $H_k(V^s, V^{s'}) = 0$ for $k < n$. Go down from $s' = a$ in finitely many steps to a level $s < 0$, where $V^s = V$. The exact sequences of the triples give $H_k(V, V^a) = 0$ for $k < n$.

By part 1 the closed set $A$ lies in the interior of $W_a$. So @thm:exc-excision, with $Z = A$, gives
$$ H_k(W, W_a) \cong H_k(W \setminus A, W_a \setminus A) = H_k(V, V^a) = 0 \qquad \text{for } k < n . $$

3. Let $a$ be larger than all critical values. The interior of $W_a$ is a neighbourhood of $A$, so @thm:tubn-tubular gives a tube of $A$ in it. Since $A$ is compact, we can take for $T$ a closed tube of a small radius. It retracts along the fibres to $A$, so $A \to T$ is a homotopy equivalence. By part 1 there is an $a' > a$ with $W_{a'} \subseteq T$.

By part 1 of @thm:mrse-regular-interval for $-L_p$ there is a deformation of $V^a$ onto $V^{a'}$ that does not move the points of $V^{a'}$. Continue it by the identity on $A$. $W_a$ is the union of the closed sets $W_{a'}$ and $\{ x \in V : a \leq L_p(x) \leq a' \}$, and the deformation is continuous on both. So $W_{a'} \to W_a$ is a homotopy equivalence.

In the sequence $H_k(A) \to H_k(W_{a'}) \to H_k(T) \to H_k(W_a)$ let the maps be $\alpha$, $\beta$ and $\gamma$. We know that $\beta\alpha$ and $\gamma\beta$ are isomorphisms. So $\beta$ is surjective and injective, and hence an isomorphism. Then $\alpha$ and $\gamma$ are isomorphisms too, and so is $\gamma\beta\alpha$.

4. By part 3 $H_k(W_a, A) = 0$ for all $k$. The exact sequence of the triple $(W, W_a, A)$ then gives $H_k(W, A) \cong H_k(W, W_a)$, and this is $0$ for $k < n$. The statement about $H_k(A) \to H_k(W)$ is the exact sequence of the pair (@prop:exc-pair-sequence).

For $W = \mathbb{C}P^n$ the set $A$ is a hyperplane $\mathbb{C}P^{n-1}$ in it. The inclusion induces isomorphisms for $k \leq 2n - 2$, and this is more than the theorem says. For the surface take the plane $z_0 = z_3$. The conic $A$ is $z_0^2 = z_1z_2$, and it is diffeomorphic to $\mathbb{C}P^1$. The theorem says that $H_0(A) \to H_0(W)$ is an isomorphism and that $H_1(A) = 0 \to H_1(W)$ is surjective. By @exr:mrse-spheres $H_1(W) = 0$, as it must be, and $H_2(W) \cong \mathbb{Z}^2$. So $H_2(A) \cong \mathbb{Z} \to H_2(W)$ is not surjective, and the bound for $k$ cannot be larger.
:::

::: solution exr:mrse-random
The numbers below come from the test `TestRandomPolynomials` in `examples/G9/morse`, with a fixed seed.

1. The search ends for all $200$ functions. In each case $c_0 - c_1 + c_2 = 0$, $c_0 \geq 1$ and $c_1 \geq c_0 + 1$. The last one is the strong inequality for $k = 1$, since $b_1 - b_0 = 1$.
2. The numbers of critical points are as follows.

| Critical points | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Functions | 2 | 1 | 2 | 17 | 31 | 50 | 31 | 32 | 13 | 11 | 3 | 4 | 3 |

From $c_1 = c_0 + c_2$ we see that the number is $2c_1$, so it is even. The smallest possible number $4$ does not occur here.

3. The $200$ functions have $971$ minima, $1953$ saddle points and $982$ maxima, so about $4.9$, $9.8$ and $4.9$ for each function. The number of saddle points is exactly the sum of the other two numbers. If we replace $a_{jk}$ by $-a_{jk}$, the distribution does not change, and $f$ becomes $-f$. So the expected numbers of minima and maxima are equal, and the difference in the experiment is due to chance.
:::

::: solution exr:mrse-lean
The first theorem divides a smooth function with $k(0) = 0$ by $x$, with the integral $\int_0^1 k'(xt) \, dt$ as the quotient. We use it twice and get $f(x) = x^2q(x)$. The second derivative at $0$ is $2q(0)$, so $q(0) > 0$, and $y = x\sqrt{q(x)}$ is the function we look for.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open scoped ContDiff Topology

/-- A smooth function that vanishes at `0` is `x` times a smooth function. -/
theorem exists_eq_mul (k : ℝ → ℝ) (hk : ContDiff ℝ ∞ k) (h0 : k 0 = 0) :
    ∃ g : ℝ → ℝ, ContDiff ℝ ∞ g ∧ ∀ x, k x = x * g x := by
  have hd : ContDiff ℝ ∞ (deriv k) := (contDiff_infty_iff_deriv.1 hk).2
  refine ⟨fun x ↦ ∫ t in (0 : ℝ)..1, deriv k (x * t), ?_, fun x ↦ ?_⟩
  · exact ContDiff.parametric_intervalIntegral (f := fun p : ℝ × ℝ ↦ deriv k (p.1 * p.2))
      (hd.comp (contDiff_fst.mul contDiff_snd))
  · have h (t : ℝ) : HasDerivAt (fun t ↦ k (x * t)) (x * deriv k (x * t)) t := by
      have h1 : HasDerivAt (fun t : ℝ ↦ x * t) x t := by
        simpa using (hasDerivAt_id t).const_mul x
      have h2 := (hk.differentiable (by simp) (x * t)).hasDerivAt
      rw [mul_comm]
      exact h2.comp t h1
    have hc : Continuous fun t ↦ x * deriv k (x * t) := by
      have := hd.continuous
      fun_prop
    have h3 := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1)
      (fun t _ ↦ h t) (hc.intervalIntegrable _ _)
    rw [intervalIntegral.integral_const_mul] at h3
    simpa [h0] using h3.symm

/-- The product rule for `x * g x`. -/
theorem hasDerivAt_mul_self {g : ℝ → ℝ} {g' x : ℝ} (h : HasDerivAt g g' x) :
    HasDerivAt (fun t ↦ t * g t) (g x + x * g') x := by
  simpa using (hasDerivAt_id' x).fun_mul h

example (f : ℝ → ℝ) (hf : ContDiff ℝ ∞ f) (h0 : f 0 = 0) (h1 : deriv f 0 = 0)
    (h2 : 0 < deriv (deriv f) 0) :
    ∃ y : ℝ → ℝ, ContDiffAt ℝ ∞ y 0 ∧ y 0 = 0 ∧ 0 < deriv y 0 ∧
      ∀ᶠ x in 𝓝 0, f x = y x ^ 2 := by
  obtain ⟨g, hg, hfg⟩ := exists_eq_mul f hf h0
  have dg (x : ℝ) : HasDerivAt g (deriv g x) x := (hg.differentiable (by simp) x).hasDerivAt
  have df : deriv f = fun x ↦ g x + x * deriv g x := by
    funext x
    rw [show f = fun x ↦ x * g x from funext hfg]
    exact (hasDerivAt_mul_self (dg x)).deriv
  have g0 : g 0 = 0 := by simpa [df] using h1
  obtain ⟨q, hq, hgq⟩ := exists_eq_mul g hg g0
  have dq (x : ℝ) : HasDerivAt q (deriv q x) x := (hq.differentiable (by simp) x).hasDerivAt
  have hg' : ContDiff ℝ ∞ (deriv g) := (contDiff_infty_iff_deriv.1 hg).2
  have g1 : deriv g 0 = q 0 := by
    rw [show g = fun x ↦ x * q x from funext hgq]
    simpa using (hasDerivAt_mul_self (dq 0)).deriv
  have q0 : 0 < q 0 := by
    have h3 := (dg 0).fun_add
      (hasDerivAt_mul_self (hg'.differentiable (by simp) 0).hasDerivAt)
    have h4 : deriv (deriv f) 0 = q 0 + q 0 := by
      rw [df]
      simpa [g1] using h3.deriv
    linarith
  have hs : ContDiffAt ℝ ∞ (fun x ↦ √(q x)) 0 := hq.contDiffAt.sqrt q0.ne'
  refine ⟨fun x ↦ x * √(q x), contDiffAt_id.mul hs, by simp, ?_, ?_⟩
  · rw [(hasDerivAt_mul_self (hs.differentiableAt (by simp)).hasDerivAt).deriv]
    simpa using q0
  · filter_upwards [hq.continuous.continuousAt.eventually (lt_mem_nhds q0)] with x hx
    rw [mul_pow, Real.sq_sqrt hx.le, hfg, hgq]
    ring
```
:::
