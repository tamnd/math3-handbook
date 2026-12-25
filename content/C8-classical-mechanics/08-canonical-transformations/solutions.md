---
title: Solutions
---

## Check yourself

::: answer chk:cano-opening
1. $d(aq + bp) \wedge d(cq + dp) = (ad - bc)\,dq \wedge dp$. So the map is canonical exactly when $ad - bc = 1$.
2. Take $\bar{q} = q/p$. Then $d\bar{q} \wedge d\bar{p} = \bigl( \frac1pdq - \frac{q}{p^2}dp \bigr) \wedge p\,dp = dq \wedge dp$. The map is injective on $p > 0$, since $p = \sqrt{2\bar{p}}$ and $q = p\bar{q}$. Here $H = \bar{p}$, so $\bar{q}' = 1$ and $\bar{p}' = 0$.
3. The multiple $\frac1cH \circ \Phi$. Let $X$ be its field. Then $\bar\omega(d\Phi X, d\Phi w) = c\,\omega(X, w) = d(H \circ \Phi)(w) = \bar\omega(X_H, d\Phi w)$. As $d\Phi_z$ is an isomorphism, $d\Phi X = X_H$. For $z \mapsto 2z$ and $H = \frac12(q^2 + p^2)$ we have $c = 4$ and $\frac14H \circ \Phi = H$, as in @pit:cano-one-hamiltonian.
:::

::: answer chk:cano-poisson
1. $\{q, H\} = p/m$ and $\{p, H\} = -U'(q)$. These are the right sides of Hamilton's equations: $q' = \{q, H\}$ and $p' = \{p, H\}$.
2. $\partial_q(qp)\,\partial_p(q^ap^b) - \partial_p(qp)\,\partial_q(q^ap^b) = p \cdot bq^ap^{b - 1} - q \cdot aq^{a - 1}p^b = (b - a)q^ap^b$.
3. $\{f, g\} = 0$, since no derivative in $p$ appears. By rule 2, $\{f, p_ig\} = \{f, p_i\}g + p_i\{f, g\} = \frac{\partial f}{\partial q^i}g$.
:::

::: answer chk:cano-integrals
1. $\{p_1 + p_2, H\} = -\frac{\partial H}{\partial q^1} - \frac{\partial H}{\partial q^2} = -U' + U' = 0$.
2. The equations are $(q^i)' = p_i$ and $p_i' = -q^i$. So $f' = -q^1p_2 - p_1q^2 + p_1q^2 + q^1p_2 = 0$ and $g' = p_1p_2 - q^1q^2 - p_2p_1 + q^2q^1 = 0$. From @eq:cano-bracket-coordinates,
$$ \{f, g\} = q^2 \cdot (-q^2) - p_2 \cdot p_2 + q^1 \cdot q^1 - p_1 \cdot (-p_1) = \bigl( p_1^2 + (q^1)^2 \bigr) - \bigl( p_2^2 + (q^2)^2 \bigr) . $$
This is twice the difference of the energies of the two oscillators, and it is an integral.
3. For $\mathbf{M} \ne \mathbf{0}$, $\lvert\mathbf{A}\rvert^2 = k^2e^2 = k^2 + 2H\lvert\mathbf{M}\rvert^2/m$. This also holds for $\mathbf{M} = \mathbf{0}$, where $\mathbf{A} = -k\mathbf{q}/\lvert\mathbf{q}\rvert$. Multiply by $m/(-2H)$: $\lvert\mathbf{D}\rvert^2 = mk^2/(-2H) - \lvert\mathbf{M}\rvert^2$.
:::

::: answer chk:cano-tests
1. $\{q + p^2, p\} = 1$, so the first map is canonical. It is a drift. $\{qp, p\} = p$ is not $1$ on all of $p > 0$, so the second one is not.
2. $h'(q) = 3q^2$, so $\hat{h}(q, p) = (q^3, p/(3q^2))$. On $\mathbb{R}$ the map $h$ is a bijection, but $h'(0) = 0$. Its inverse is not differentiable at $0$, so $h$ is not a diffeomorphism.
3. The generator of the translations is the constant field $\mathbf{a}$, so $M_\xi = \mathbf{a} \cdot \mathbf{p}$. The generator of the scalings is $\mathbf{q}$, so $M_\xi = \mathbf{q} \cdot \mathbf{p}$.
:::

::: answer chk:cano-darboux
1. With $X = r$ take $Y = r\theta$: $dr \wedge d(r\theta) = r\,dr \wedge d\theta$. With $Y = \theta$ take $X = \frac12r^2$. Both maps are injective on the given set.
2. $X = x$ and $Y = y + \frac13y^3$.
3. The form is not closed: $d\sigma = 2q^2\,dq^2 \wedge dq^1 \wedge dp_1$, and this is not $0$ where $q^2 \ne 0$. A form with canonical coordinates is closed.
:::

::: answer chk:cano-integrators
1. $p_+ = p - hq$ and $q_+ = q + hp - h^2q$. In the order $(q, p)$ the matrix is $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$, and its determinant is $1 - h^2 + h^2 = 1$.
2. Write the function as $p^2 + q(q - hp)$. We have $q_+ - hp_+ = q$. So the new value is $p_+^2 + q_+q = p^2 - 2hpq + h^2q^2 + q^2 + hpq - h^2q^2 = p^2 - hpq + q^2$.
3. The quadratic form $p^2 - hqp + q^2$ is positive definite exactly for $h < 2$. Then the points stay on an ellipse for all times. For $h = 2$ the trace of the matrix is $-2$, the matrix is not $-I$, and the points can go to infinity with linear growth. For $h > 2$ the trace $2 - h^2$ is less than $-2$. There is an eigenvalue less than $-1$, and most points go to infinity exponentially fast.
:::

::: answer chk:cano-link-c1
1. The quotient is $1.44 \cdot 10^{-2}/(4.58 \cdot 10^{-4}) \approx 31$, near $2^5$. So the energy error here is of the size $th^5$. This is better than the general bound $th^4$ for a method of order $4$.
2. On the level $\tilde{H}$ is constant, and $p = 0$ at the start. So $H(z_k) - H(z_0) = \frac{h}{2}p\sin q + O(h^2)$ over bounded times. To first order it is $0$ where $p = 0$, at the two turning points, and where $q = 0$, at the bottom.
:::

## Exercises

::: solution exr:cano-quarter-turn
With $Q^i = p_i$ and $P_i = -q^i$ we get $\sum dQ^i \wedge dP_i = -\sum dp_i \wedge dq^i = \sum dq^i \wedge dp_i$. Twice gives $(q, p) \mapsto (-q, -p)$. The matrix of the map is $J$, and $J^2 = -I$.
:::

::: solution exr:cano-squares
$\frac{\partial q^2}{\partial q}\frac{\partial p^2}{\partial p} - \frac{\partial q^2}{\partial p}\frac{\partial p^2}{\partial q} = 2q \cdot 2p - 0 = 4qp$. The rules give the same: $\{q^2, p^2\} = 2q\{q, p^2\} = 2q \cdot 2p\{q, p\} = 4qp$.
:::

::: solution exr:cano-scaling
$\sum d(aq^i) \wedge d(bp_i) = ab\,\omega$. So the map is canonical exactly when $ab = 1$. With $a = c$ and $b = 1/c$ this holds.
:::

::: solution exr:cano-bracket-rules
1. By @eq:cano-bracket the bracket is $\omega(X_f, X_g)$. The field $X_f$ depends linearly on $f$, since $df$ does and $\omega$ is nondegenerate. So the bracket is bilinear. It is antisymmetric, since $\omega$ is.
2. $\{fg, h\} = d(fg)(X_h) = f\,dg(X_h) + g\,df(X_h) = f\{g, h\} + \{f, h\}g$. For a constant $c$, $dc = 0$, so $\{c, f\} = 0$ and $\{f, c\} = -\{c, f\} = 0$.
3. The chain rule gives $d\bigl( F(f_1, \dots, f_k) \bigr) = \sum_j\frac{\partial F}{\partial x_j}(f_1, \dots, f_k)\,df_j$. Apply both sides to $X_h$.
:::

::: solution exr:cano-angular
By @prop:triple-product, $\mathbf{a} \cdot \mathbf{M} = \mathbf{a} \cdot (\mathbf{q} \times \mathbf{p}) = \mathbf{p} \cdot (\mathbf{a} \times \mathbf{q}) = \mathbf{q} \cdot (\mathbf{p} \times \mathbf{a})$. So the gradient of $\mathbf{a} \cdot \mathbf{M}$ in $\mathbf{q}$ is $\mathbf{p} \times \mathbf{a}$, and in $\mathbf{p}$ it is $\mathbf{a} \times \mathbf{q}$. Hence
$$ \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{q}\} = -(\mathbf{a} \times \mathbf{q}) \cdot \mathbf{b} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{q} , \qquad \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{p}\} = (\mathbf{p} \times \mathbf{a}) \cdot \mathbf{b} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{p} . $$
With $\mathbf{a} = \mathbf{e}_i$ and $\mathbf{b} = \mathbf{e}_j$ we have $\mathbf{e}_i \times \mathbf{e}_j = \sum_k\varepsilon_{ijk}\mathbf{e}_k$, and these are the first two formulas of @eq:cano-angular.

Let $\delta f = \{\mathbf{a} \cdot \mathbf{M}, f\}$, for vectors in each component. The formulas say $\delta\mathbf{q} = \mathbf{q} \times \mathbf{a}$ and $\delta\mathbf{p} = \mathbf{p} \times \mathbf{a}$. By the product rule $\delta$ acts on products as a derivative does. So
$$ \delta\mathbf{M} = (\mathbf{q} \times \mathbf{a}) \times \mathbf{p} + \mathbf{q} \times (\mathbf{p} \times \mathbf{a}) = \mathbf{p} \times (\mathbf{a} \times \mathbf{q}) + \mathbf{q} \times (\mathbf{p} \times \mathbf{a}) = -\mathbf{a} \times (\mathbf{q} \times \mathbf{p}) = \mathbf{M} \times \mathbf{a} , $$
by the Jacobi identity of the cross product. Then $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{M}\} = \mathbf{b} \cdot (\mathbf{M} \times \mathbf{a}) = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{M}$, which gives the third formula.

Next, $\delta\lvert\mathbf{q}\rvert^2 = 2\mathbf{q} \cdot (\mathbf{q} \times \mathbf{a}) = 0$, and the same for $\lvert\mathbf{p}\rvert^2$. Also $\delta(\mathbf{q} \cdot \mathbf{p}) = (\mathbf{q} \times \mathbf{a}) \cdot \mathbf{p} + \mathbf{q} \cdot (\mathbf{p} \times \mathbf{a}) = \mathbf{a} \cdot (\mathbf{p} \times \mathbf{q}) + \mathbf{a} \cdot (\mathbf{q} \times \mathbf{p}) = 0$. By @eq:cano-bracket-chain $\delta f = 0$ for a function $f$ of these three. Finally $\delta\lvert\mathbf{M}\rvert^2 = 2\mathbf{M} \cdot (\mathbf{M} \times \mathbf{a}) = 0$.
:::

::: solution exr:cano-linear
Let $\Phi(z) = Pz$. Its derivative is $P$ at every point, so $(\Phi^*\omega)(u, w) = \omega(Pu, Pw) = u^{\mathsf T}P^{\mathsf T}JPw$. This is $u^{\mathsf T}Jw$ for all $u, w$ exactly when $P^{\mathsf T}JP = J$. So 1 and 2 are equivalent.

Let 2 hold. Then $(J^{-1}P^{\mathsf T}J)P = I$. So the square matrix $P$ is invertible, with $P^{-1} = J^{-1}P^{\mathsf T}J = -JP^{\mathsf T}J$. From $PP^{-1} = I$ we get $PJ^{-1}P^{\mathsf T}J = I$, so $PJ^{-1}P^{\mathsf T} = J^{-1}$. As $J^{-1} = -J$, this is 3. Condition 3 for $P$ is condition 2 for $P^{\mathsf T}$. By the step above, applied to $P^{\mathsf T}$, it implies condition 3 for $P^{\mathsf T}$, and this is $P^{\mathsf T}JP = J$.

If $\Phi$ is canonical, then $\Phi^*(\omega^n) = \omega^n$. The form $\omega^n$ is a nonzero constant times the volume form of the coordinates. So @prop:dfm-top-pullback gives $\det P = 1$. For $n = 1$ we have $\Phi^*(dq \wedge dp) = \det P\,dq \wedge dp$, so $\det P = 1$ is sufficient.
:::

::: solution exr:cano-euler-canonical
With the notation of @ex:cano-shears the step is $L_h \circ K_h$. The kick $K_h$ maps $W \times \mathbb{R}^n$ onto itself, with the smooth inverse $K_{-h}$. The drift $L_h$ is a diffeomorphism of $\mathbb{R}^{2n}$, with the inverse $L_{-h}$. Both are canonical by @ex:cano-shears. So the composition is a canonical diffeomorphism onto $L_h(W \times \mathbb{R}^n)$, and this set is open.
:::

::: solution exr:cano-verlet-composition
$S_h = K_{h/2} \circ L_h \circ K_{h/2}$: first $p_{1/2}$ from $p$, then $q_+$, then $p_+$ with the gradient at $q_+$. The step is defined exactly where $L_h(K_{h/2}(q, p))$ lies in $W \times \mathbb{R}^n$, and this set is open. The three maps are canonical diffeomorphisms onto open sets, so $S_h$ is one too. Its inverse is $K_{h/2}^{-1} \circ L_h^{-1} \circ K_{h/2}^{-1} = K_{-h/2} \circ L_{-h} \circ K_{-h/2} = S_{-h}$. It is defined on the image of $S_h$: from $(q_+, p_+)$ the kick leads back to $p_{1/2}$, and the drift leads back to $q \in W$.
:::

::: solution exr:cano-log-map
We have $Q_q = -1/q$, $Q_p = \cot p$, $P_q = \cot p$ and $P_p = -q/\sin^2p$. So
$$ \{Q, P\} = Q_qP_p - Q_pP_q = \frac1{\sin^2p} - \cot^2p = 1 , $$
and the map is canonical by @thm:cano-characterization. Since $e^Q = \sin p/q$, we get $Pe^Q = \cos p$. On $(0, \pi)$ the cosine is injective, so $(Q, P)$ determines $p$, and then $q = e^{-Q}\sin p$.
:::

::: solution exr:cano-polar-lift
A lift satisfies $p_x\,dx + p_y\,dy = p_r\,dr + p_\theta\,d\theta$ by @prop:cano-cotangent-lift. With $x = r\cos\theta$ and $y = r\sin\theta$ the left side is $(p_x\cos\theta + p_y\sin\theta)\,dr + (-p_xr\sin\theta + p_yr\cos\theta)\,d\theta$. So $p_r = (xp_x + yp_y)/r$ and $p_\theta = xp_y - yp_x$. The vector $(p_x, p_y)$ has the component $p_r$ along the unit vector $(\cos\theta, \sin\theta)$ and the component $p_\theta/r$ along $(-\sin\theta, \cos\theta)$. So $\frac12(p_x^2 + p_y^2) = \frac12\bigl( p_r^2 + p_\theta^2/r^2 \bigr)$.
:::

::: solution exr:cano-jacobi
1. Since $X_fh = \{h, f\}$, we have $[X_f, X_g]h = X_f(X_gh) - X_g(X_fh) = \{\{h, g\}, f\} - \{\{h, f\}, g\}$. By @eq:cano-bracket-fields this is $-X_{\{f, g\}}h = -\{h, \{f, g\}\}$. By antisymmetry $\{\{h, g\}, f\} = \{f, \{g, h\}\}$ and $-\{\{h, f\}, g\} = \{g, \{h, f\}\}$. So
$$ \{f, \{g, h\}\} + \{g, \{h, f\}\} + \{h, \{f, g\}\} = 0 . $$

2. The bracket $\{g, h\}$ is a sum of products of a first derivative of $g$ and a first derivative of $h$. The bracket with $f$ takes one more derivative of it. So after the product rule each term is a constant times a second derivative of one of the functions times first derivatives of the other two. Let $S_f$, $S_g$, $S_h$ be the sums of the terms with a second derivative of $f$, of $g$ and of $h$. The left side of @eq:cano-jacobi is $S_f + S_g + S_h$.

The terms of $S_f$ come from $\{g, \{h, f\}\} + \{h, \{f, g\}\}$. As $\{h, f\} = -X_hf$ and $\{g, F\} = -X_gF$, the first is $X_g(X_hf)$. In the same way $\{h, \{f, g\}\} = -X_h(X_gf)$. The sum is $[X_g, X_h]f$. By @prop:vff-bracket-coordinates this contains only first derivatives of $f$, since the second derivatives cancel. So $S_f = 0$. The left side of @eq:cano-jacobi does not change if $f, g, h$ are permuted cyclically. So $S_g = S_h = 0$ too.
:::

::: solution exr:cano-characterization
Let $\Phi$ be canonical. By @prop:cano-fields and @eq:cano-bracket-derivative,
$$ \{f \circ \Phi, g \circ \Phi\} = df\bigl( d\Phi\,X_{g \circ \Phi} \bigr) = df(X_g) \circ \Phi = \{f, g\} \circ \Phi . $$
Now let $\Phi$ keep all brackets. Then $df\bigl( d\Phi_z X_{g \circ \Phi}(z) \bigr) = df\bigl( X_g(\Phi(z)) \bigr)$ for all $f$ and $g$ and all $z$. Every covector at $\Phi(z)$ is the value of some $df$, so the two vectors are equal. This is @eq:cano-fields for every $g$, and @prop:cano-fields says that $\Phi$ is canonical.

In canonical coordinates $\omega$ and $\bar\omega$ both have the matrix $J$. So $(\Phi^*\bar\omega)_z(u, w) = \bar\omega(Du, Dw) = u^{\mathsf T}D^{\mathsf T}JDw$, and $\Phi^*\bar\omega = \omega$ at $z$ exactly when $D^{\mathsf T}JD = J$ at $z$. The coordinates of a covering reach each $z$, so test 1 at all points is equivalent to @eq:cano-canonical. Tests 1 and 2 at the point $z$ are equivalent by @prop:cano-linear for the matrix $D(z)$. The rows of $D$ are the transposed gradients of the components $\Phi^1, \dots, \Phi^{2n}$, that is $Q^1, \dots, Q^n, P_1, \dots, P_n$. So the entry of $DJD^{\mathsf T}$ in the row $a$ and the column $b$ is $(\nabla\Phi^a)^{\mathsf T}J\,\nabla\Phi^b = \{\Phi^a, \Phi^b\}$. All entries together are equal to those of $J$ exactly when test 3 holds. The entries $\{P_j, Q^i\} = -\delta^i_j$ follow by antisymmetry.
:::

::: solution exr:cano-darboux-planar
For $(x, y) \in R$ the segment from $(x, y_0)$ to $(x, y)$ lies in $R$, so $Y$ is defined. The substitution $s = y_0 + \tau(y - y_0)$ gives
$$ Y(x, y) = (y - y_0)\int_0^1f\bigl( x, y_0 + \tau(y - y_0) \bigr)\,d\tau . $$
The integrand is smooth in $(\tau, x, y)$. By @lem:li-differentiate-under the integral has continuous partial derivatives, and they are integrals of the same type. By induction $Y$ is smooth. The fundamental theorem of calculus gives $\partial Y/\partial y = f$. So
$$ dX \wedge dY = dx \wedge \Bigl( \frac{\partial Y}{\partial x}\,dx + f\,dy \Bigr) = f\,dx \wedge dy = \sigma . $$
The map $(X, Y)$ is injective: $X$ gives $x$, and for a fixed $x$ the function $f(x, \cdot)$ is continuous without zeros on an interval, so it has one sign, and $Y(x, \cdot)$ is strictly monotone. The determinant of its derivative is $f \ne 0$. By @thm:inverse-function the map is a local diffeomorphism. An injective local diffeomorphism is a diffeomorphism onto an open set.

For $f = y$ and $y_0 = 0$ we get $Y = \frac12y^2$. Then $dX \wedge dY = \sigma$, but the points $(x, y)$ and $(x, -y)$ have the same image.
:::

::: solution exr:cano-kepler-algebra
The rule $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = (\mathbf{a} \cdot \mathbf{c})\mathbf{b} - (\mathbf{a} \cdot \mathbf{b})\mathbf{c}$ gives $\mathbf{p} \times \mathbf{M} = \lvert\mathbf{p}\rvert^2\mathbf{q} - (\mathbf{q} \cdot \mathbf{p})\mathbf{p} = \mathbf{W}$. So $m\mathbf{A} = \mathbf{W} - mk\,\mathbf{u}$. Put $s = \lvert\mathbf{p}\rvert^2$, $\sigma = \mathbf{q} \cdot \mathbf{p}$, $r = \lvert\mathbf{q}\rvert$, and $N_{ij} = q^ip_j - q^jp_i = \sum_k\varepsilon_{ijk}M_k$.

First the brackets with $\mathbf{M}$. In the solution of @exr:cano-angular, $\delta = \{\mathbf{a} \cdot \mathbf{M}, \cdot\}$ satisfies $\delta\mathbf{q} = \mathbf{q} \times \mathbf{a}$ and $\delta\mathbf{p} = \mathbf{p} \times \mathbf{a}$, and it is $0$ on $s$, $\sigma$ and $r$. The vector $\mathbf{A}$ is a combination of $\mathbf{q}$ and $\mathbf{p}$ whose coefficients are functions of $s$, $\sigma$ and $r$. So $\delta\mathbf{A} = \mathbf{A} \times \mathbf{a}$, and $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{A}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{A}$.

Next the brackets of $\mathbf{W}$. From @eq:cano-bracket-coordinates
$$ \{q^i, s\} = 2p_i , \quad \{q^i, \sigma\} = q^i , \quad \{p_i, \sigma\} = -p_i , \quad \{s, \sigma\} = -2s , \quad \{s, p_i\} = 0 . $$
With the product rule we get
$$ \{sq^i, sq^j\} = 2s(p_iq^j - q^ip_j) = -2sN_{ij} , \qquad \{\sigma p_i, \sigma p_j\} = -\sigma p_ip_j + \sigma p_ip_j = 0 , $$
$$ \{sq^i, \sigma p_j\} = sq^ip_j + s\sigma\delta_{ij} - 2sq^ip_j = s\sigma\delta_{ij} - sq^ip_j . $$
So $\{W_i, W_j\} = -2sN_{ij} - \{sq^i, \sigma p_j\} + \{sq^j, \sigma p_i\} = -2sN_{ij} + s(q^ip_j - q^jp_i) = -sN_{ij}$.

Now the mixed brackets. The function $u_j$ depends only on $\mathbf{q}$, and $\partial u_j/\partial q^l = (\delta_{jl} - u_ju_l)/r$. Also $\partial W_i/\partial p_l = 2p_lq^i - q^lp_i - \sigma\delta_{il}$. Since $\sum_lq^l(\delta_{jl} - u_ju_l) = 0$,
$$ \{W_i, u_j\} = -\sum_l\frac{\partial W_i}{\partial p_l}\frac{\partial u_j}{\partial q^l} = -\frac1r\bigl( 2q^ip_j - \sigma u_iu_j - \sigma\delta_{ij} \bigr) , $$
where $2q^iu_j(\mathbf{u} \cdot \mathbf{p}) = 2\sigma u_iu_j$ was used. The last two terms are symmetric in $i$ and $j$. So $\{W_i, u_j\} + \{u_i, W_j\} = \{W_i, u_j\} - \{W_j, u_i\} = -\frac2rN_{ij}$. As $\{u_i, u_j\} = 0$,
$$ m^2\{A_i, A_j\} = -sN_{ij} + mk\,\frac2rN_{ij} = -2m\Bigl( \frac{s}{2m} - \frac kr \Bigr)N_{ij} = -2mH\,N_{ij} . $$
This is the second formula of @eq:cano-lenz-brackets.

For the scaled vector: the functions $M_i$ and $A_i$ are constant along all motions, so $\{M_i, H\} = \{A_i, H\} = 0$ by @prop:cano-first-integral. Write $\mathbf{D} = c\mathbf{A}$ with $c = \sqrt{m/(-2H)}$, a smooth function of $H$ on $N_-$. By @eq:cano-bracket-chain all brackets of $c$ with $M_i$, $A_i$ and $c$ are $0$. So $\{M_i, D_j\} = c\{M_i, A_j\}$ and $\{D_i, D_j\} = c^2\{A_i, A_j\} = \frac{m}{-2H} \cdot \frac{-2H}{m}N_{ij} = N_{ij}$. Also $\{D_i, H\} = 0$.

To show the independence, let $\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D} = 0$ on $N_-$. The states on circular orbits have $\mathbf{A} = \mathbf{0}$, since $\lvert\mathbf{A}\rvert = ke$ (@cor:nwtn-orbit-from-a). There $\mathbf{M}$ takes every direction, so $\mathbf{a} = \mathbf{0}$. The states with $\mathbf{p} = \mathbf{0}$ have $H = -k/r < 0$ and $\mathbf{A} = -k\mathbf{u}$. So $\mathbf{D}$ takes every direction, and $\mathbf{b} = \mathbf{0}$.

It remains to find the isomorphism. By @eq:cano-so4 the span is closed under the bracket, and
$$ \{\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D}, \; \mathbf{a}' \cdot \mathbf{M} + \mathbf{b}' \cdot \mathbf{D}\} = (\mathbf{a} \times \mathbf{a}' + \mathbf{b} \times \mathbf{b}') \cdot \mathbf{M} + (\mathbf{a} \times \mathbf{b}' + \mathbf{b} \times \mathbf{a}') \cdot \mathbf{D} . $$
The matrices $R(\mathbf{a}, \mathbf{b})$ are exactly the skew $4 \times 4$ matrices. In $RR' - R'R$ the upper left block is $[\hat{\mathbf{a}}, \hat{\mathbf{a}}'] - (\mathbf{b}\mathbf{b}'^{\mathsf T} - \mathbf{b}'\mathbf{b}^{\mathsf T})$. Since $(\mathbf{b}\mathbf{b}'^{\mathsf T} - \mathbf{b}'\mathbf{b}^{\mathsf T})\mathbf{x} = \mathbf{b}(\mathbf{b}' \cdot \mathbf{x}) - \mathbf{b}'(\mathbf{b} \cdot \mathbf{x}) = -(\mathbf{b} \times \mathbf{b}') \times \mathbf{x}$, and by @prop:lgp-so3-cross, this block belongs to the vector $\mathbf{a} \times \mathbf{a}' + \mathbf{b} \times \mathbf{b}'$. The upper right block is $\mathbf{a} \times \mathbf{b}' - \mathbf{a}' \times \mathbf{b} = \mathbf{a} \times \mathbf{b}' + \mathbf{b} \times \mathbf{a}'$. So $\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D} \mapsto R(\mathbf{a}, \mathbf{b})$ carries the bracket to the commutator. By the independence it is well defined and bijective. So it is an isomorphism onto $\mathfrak{so}(4)$. In particular the span satisfies Jacobi's identity, as it must by @thm:cano-jacobi-identity.
:::

::: solution exr:cano-moser
1. $\int_M(\mu_1 - \mu_0) = 0$. By @thm:drc-top-cohomology the class of $\mu_1 - \mu_0$ in $H^n(M)$ is $0$, so $\mu_1 - \mu_0 = d\alpha$ for a smooth $(n - 1)$-form $\alpha$. For $0 \le t \le 1$ the form $\mu_t = (1 - t)\mu_0 + t\mu_1$ is positive. As $M$ is compact, it is positive for all $t$ in an open interval $I$ that contains $[0, 1]$. At a point $p$ the linear map $Z \mapsto i_Z\mu_t$ from $T_pM$ to the alternating $(n - 1)$-forms is injective, since $\mu_t \ne 0$. Both spaces have the dimension $n$, so it is bijective. In charts $Z_t$ is the solution of a linear system with an invertible matrix that depends smoothly on $(t, p)$. So $Z_t$ exists, is unique, and is smooth in $(t, p)$.

2. On $I \times M$ let $\hat{Z} = \partial_t + Z_t$. Its integral curves are $(t, \psi_t(p))$, with a shift of the time. While $t$ is in $[0, 1]$, they stay in the compact set $[0, 1] \times M$. So they exist for all these times, forward and backward. By @thm:vff-fundamental-flows $\psi_t$ is a diffeomorphism of $M$ for $0 \le t \le 1$.

Let $\hat\mu$ be the $n$-form on $I \times M$ that has the coefficients of $\mu_t$ at $(t, p)$ and no $dt$. Let $j_t(p) = (t, p)$, and let $\Theta$ be the flow of $\hat{Z}$. Then $\Theta_t \circ j_0 = j_t \circ \psi_t$ and $j_t^*\hat\mu = \mu_t$. So $\psi_t^*\mu_t = j_0^*\Theta_t^*\hat\mu$, and by @lem:tlie-flow-derivative
$$ \frac{d}{dt}\psi_t^*\mu_t = j_0^*\Theta_t^*\mathcal{L}_{\hat{Z}}\hat\mu = \psi_t^*\bigl( j_t^*\mathcal{L}_{\hat{Z}}\hat\mu \bigr) . $$
Here $i_{\hat{Z}}\hat\mu$ is $i_{Z_t}\mu_t$ without $dt$, and $d\hat\mu = dt \wedge \partial_t\mu_t + d\mu_t$ with $d\mu_t$ taken on $M$. Cartan's formula (@thm:dfm-cartan) and $j_t^*dt = 0$ give
$$ j_t^*\mathcal{L}_{\hat{Z}}\hat\mu = d(i_{Z_t}\mu_t) + \partial_t\mu_t + i_{Z_t}d\mu_t = -d\alpha + (\mu_1 - \mu_0) + 0 = 0 . $$
So $\psi_t^*\mu_t$ does not depend on $t$. At $t = 0$ it is $\mu_0$, and at $t = 1$ it is $\psi_1^*\mu_1$.

3. Take a chart in which the point is $0$. By @thm:form-symplectic-basis we can change it linearly so that $\omega = \omega_0 = \sum dq^i \wedge dp_i$ at the point $0$. Let $\omega_t = \omega_0 + t(\omega - \omega_0)$. At $0$ it is $\omega_0$ for every $t$, so its determinant is not $0$ there. The determinant is continuous in $(t, z)$ and $[0, 1]$ is compact. So there are a ball $B$ about $0$ and an open interval $I$ that contains $[0, 1]$ with $\omega_t$ nondegenerate on $B$ for $t \in I$.

The form $\omega - \omega_0$ is closed. By @thm:drc-poincare-lemma it is $d\alpha$ on $B$. Subtract from $\alpha$ the form with the constant coefficients of $\alpha$ at $0$. This form is closed, so $d\alpha$ does not change, and now $\alpha = 0$ at $0$. Let $i_{Z_t}\omega_t = -\alpha$. This has a unique smooth solution, since $\omega_t$ is nondegenerate, and $Z_t(0) = 0$.

The curve $\psi_t(0) = 0$ exists for $0 \le t \le 1$. The domain of the flow of $\hat{Z}$ is open and contains $[0, 1] \times \{(0, 0)\}$. So $\psi_1$ is defined on a neighborhood $V$ of $0$, and it is a diffeomorphism onto an open neighborhood of $0$. The computation of part 2 holds for $\omega_t$ in the place of $\mu_t$, since $d\omega_t = 0$. It gives $\psi_1^*\omega = \omega_0$ on $V$. So $\psi_1^{-1}$, composed with the chart, gives canonical coordinates for $\omega$ near the point.
:::

::: solution exr:cano-modified-hamiltonian
1. By @eq:cano-bracket-derivative $\mathsf{A}$ is the derivative along $X_T$. The flow of $X_T$ for the time $s$ is the drift $L_s$, so $\frac{d}{ds}(G \circ L_s) = (\mathsf{A}G) \circ L_s$. Hence the Taylor series of $G \circ L_s$ is $\sum\frac{s^j}{j!}\mathsf{A}^jG = e^{s\mathsf{A}}G$. In the same way $G \circ K_s$ has the series $e^{s\mathsf{B}}G$. Now $G \circ S_h = ((G \circ K_{h/2}) \circ L_h) \circ K_{h/2}$. So the operator of the first map $K_{h/2}$ is applied last, and the series is $E(h)G$ with $E(h) = e^{\frac h2\mathsf{B}}e^{h\mathsf{A}}e^{\frac h2\mathsf{B}}$.

2. Write $E(h) = \sum h^jE_j$. Then $E_0 = 1$, $E_1 = \mathsf{A} + \mathsf{B}$ and $E_2 = \frac12(\mathsf{A} + \mathsf{B})^2$, and
$$ E_3 = \frac{\mathsf{A}^3}{6} + \frac{\mathsf{B}^3}{6} + \frac{\mathsf{A}^2\mathsf{B} + \mathsf{B}\mathsf{A}^2}{4} + \frac{\mathsf{B}^2\mathsf{A} + \mathsf{A}\mathsf{B}^2}{8} + \frac{\mathsf{B}\mathsf{A}\mathsf{B}}{4} . $$
We have $(\mathsf{A} + \mathsf{B})G = \{G, H\}$, so $E_1H = E_2H = 0$. Let $G = \mathsf{A}H = \{U, T\} = U'p$. Then $\mathsf{B}H = -G$, and
$$ E_3H = \Bigl( \frac16 - \frac14 \Bigr)\mathsf{A}^2G + \Bigl( \frac18 - \frac16 \Bigr)\mathsf{B}^2G - \frac18\mathsf{A}\mathsf{B}G + \Bigl( \frac14 - \frac14 \Bigr)\mathsf{B}\mathsf{A}G . $$
For $T = \frac12p^2$ the operators are $\mathsf{A} = p\,\partial_q$ and $\mathsf{B} = -U'\,\partial_p$. So $\mathsf{A}^2G = U'''p^3$, $\mathsf{B}G = -U'^2$, $\mathsf{B}^2G = 0$ and $\mathsf{A}\mathsf{B}G = -2U'U''p$. This gives
$$ E_3H = -\frac1{12}U'''p^3 + \frac14U'U''p . $$
The coefficient of $h^3$ in $E(h)\tilde{H}_h - \tilde{H}_h$ is $E_3H + (\mathsf{A} + \mathsf{B})H_2$. Take
$$ H_2 = \frac1{12}p^2U'' - \frac1{24}U'^2 . $$
Then $\mathsf{A}H_2 = \frac1{12}p^3U''' - \frac1{12}pU'U''$ and $\mathsf{B}H_2 = -\frac16pU'U''$. The sum is $\frac1{12}U'''p^3 - \frac14U'U''p = -E_3H$. So the coefficient of $h^3$ is $0$. For $U = -\cos q$ this is @eq:cano-modified-verlet.

Let $R(h) = E(h)\tilde{H}_h - \tilde{H}_h$ and let $ch^4$ be its term of degree $4$. The terms of lower degree are $0$. Since $E(-h)E(h) = 1$ and $\tilde{H}_{-h} = \tilde{H}_h$,
$$ E(-h)R(h) = \tilde{H}_h - E(-h)\tilde{H}_h = -R(-h) . $$
The terms of degree $4$ give $c = -c$, so $c = 0$. The function $(h, z) \mapsto \tilde{H}_h(S_h(z)) - \tilde{H}_h(z)$ is smooth, and its derivatives in $h$ up to the order $4$ are $0$ at $h = 0$. Taylor's formula gives the bound $Ch^5$ for $z$ in a compact set and $0 \le h \le 1$.

3. Let $C_1h^5$ be the bound of part 2 on the compact set, and let $\lvert H_2 \rvert \le C_2$ there. After $k$ steps with $kh \le t$, $\tilde{H}_h$ has changed by at most $kC_1h^5 \le C_1th^4$. And $H = \tilde{H}_h - h^2H_2$, so $\lvert H(S_h^kz_0) - H(z_0) \rvert \le C_1th^4 + 2C_2h^2$.

So up to times of the size $h^{-2}$ the error is $O(h^2)$, with no growth to this order. A larger part of the series gives longer times, and @eq:cano-long-time is a result of this kind for exponentially long times.

4. To the order $h^2$ the energy error at a point $(q, p)$ is $-h^2\bigl( H_2(q, p) - H_2(1, 0) \bigr)$, and the points lie on $\frac12p^2 = \cos q - \cos 1$ up to $O(h^2)$. With $c = \cos q$ in $[\cos 1, 1]$,
$$ H_2(q, p) - H_2(1, 0) = \frac{c(c - \cos 1)}{6} - \frac{1 - c^2}{24} + \frac{\sin^21}{24} . $$
This is $0$ at $c = \cos 1$ and it increases with $c > 0$. So the largest value is at $c = 1$, at the bottom:
$$ \frac{1 - \cos 1}{6} + \frac{\sin^21}{24} \approx 0.1061 . $$
The prediction $0.1061h^2$ is $0.00106$ for $h = 0.1$ and $0.00424$ for $h = 0.2$. The table in @ex:cano-pendulum-energy has the same values up to $t = 10$.
:::

::: solution exr:cano-compute
Call `EnergyError` with the methods `ExplicitEuler`, `SymplecticEuler`, `StormerVerlet` and `RK4`.

| Method | $h$ | $t = 10$ | $t = 10^3$ | $t = 10^4$ |
| --- | --- | --- | --- | --- |
| explicit Euler | $0.1$ | $0.540$ | more than $40$ | more than $100$ |
| explicit Euler | $0.2$ | $1.32$ | more than $40$ | more than $100$ |
| symplectic Euler | $0.1$ | $0.0226$ | $0.0226$ | $0.0226$ |
| symplectic Euler | $0.2$ | $0.0473$ | $0.0473$ | $0.0473$ |
| Störmer-Verlet | $0.1$ | $0.00106$ | $0.00106$ | $0.00106$ |
| Störmer-Verlet | $0.2$ | $0.00424$ | $0.00425$ | $0.00425$ |
| RK4 | $0.1$ | $5.27 \cdot 10^{-7}$ | $4.59 \cdot 10^{-5}$ | $4.58 \cdot 10^{-4}$ |
| RK4 | $0.2$ | $1.54 \cdot 10^{-5}$ | $1.46 \cdot 10^{-3}$ | $1.44 \cdot 10^{-2}$ |

The errors of explicit Euler and of RK4 grow with $t$. From $10^3$ to $10^4$ the error of RK4 grows by a factor near $10$. The errors of the two symplectic methods do not grow. When $h$ is halved, the error at $t = 10^4$ is divided by about $2.1$ for symplectic Euler, by $4.0$ for Störmer-Verlet and by about $31$ for RK4. The test of the package checks these numbers.
:::

::: solution exr:cano-lean
Mathlib has both facts, for every finite index type and every commutative ring.

```lean
open Matrix in
example : Matrix.J (Fin 2) ℝ * Matrix.J (Fin 2) ℝ = -1 :=
  Matrix.J_squared (Fin 2) ℝ

open Matrix in
example : (Matrix.J (Fin 2) ℝ)ᵀ = -Matrix.J (Fin 2) ℝ :=
  Matrix.J_transpose (Fin 2) ℝ
```

Both sides of each equation stay the same or change the sign together if $J$ is replaced by $-J$.
:::
