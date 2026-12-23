---
title: Solutions
---

## Check yourself

::: answer chk:boch-opening
1. For $x^2 \, dy$: $\delta\omega = -\partial_y(x^2) = 0$ and $\Delta_H\omega = -2 \, dy$. For $x^2 \, dx$: $\delta\omega = -2x$ and $\Delta_H\omega = -2 \, dx$. Both follow also from the rule that $\Delta_H$ acts on the coefficients as $-\Delta$.
2. $\sqrt2$, because $dx \wedge dy$ and $dy \wedge dz$ are orthonormal.
3. The proof needs $\int_M \operatorname{div} X \, dV_g = 0$. On $\mathbb{R}$ take $\alpha = f$ and $\beta = dx$ with a function $f$ that goes from $0$ to $1$. Then $(df, dx) = 1$, but $\delta \, dx = 0$.
:::

::: answer chk:boch-harmonic
1. In dimension $1$ each form is closed. A form $u \, dx$ is coclosed if its value $\frac{u}{a}$ on the unit field is constant. So $\omega = \frac{a \, dx}{\int_0^1 a(s) \, ds}$, which has the integral $1$.
2. Yes, because $d$, $\nabla$ and orthonormal frames go to $d$, $\nabla$ and orthonormal frames. In the second case $\varphi$ is homotopic to the identity, so $\varphi^*\omega$ and $\omega$ are in the same class. By @prop:boch-shortest $\varphi^*\omega = \omega$.
3. For $\sigma^*\tilde{\omega} = \tilde{\omega}$: both forms are harmonic and in the same class.
:::

::: answer chk:boch-weitzenbock
1. $\nabla f = x$ and $\operatorname{Hess} f = g$. The left side is $\frac12 \Delta |x|^2 = n$. On the right $|g|^2 = n$, $\Delta f = n$ is constant, and $\operatorname{Ric} = 0$.
2. $\operatorname{Ric} = -g$, so $\Delta_H\omega = \nabla^*\nabla\omega - \omega$. For a harmonic form $\nabla^*\nabla\omega = \omega$, so it is not parallel, except $\omega = 0$.
3. In @eq:boch-formula the left side is $0$. So $0 = |\nabla\omega|^2 + \operatorname{Ric}(\omega^\sharp, \omega^\sharp)$, and both terms are $0$. Here $M$ does not have to be compact.
:::

::: answer chk:boch-bochner
1. No. $b_1(T^3) = 3 = n$, so by part 3 of @thm:boch-bochner the metric is flat.
2. No. For a compact connected orientable $M$ of dimension $3$ with $\operatorname{Ric} \ge 0$ the number $b_1$ is $0$, $1$ or $3$.
3. The integral of $\frac12 \Delta|\omega|^2$ is not $0$, and it does not have to exist. For example $x \, dy + y \, dx = d(xy)$ is harmonic and not parallel.
:::

::: answer chk:boch-killing
1. $X$ is parallel by @thm:boch-killing, so it has constant length $|X| \ne 0$ and no zeros.
2. The integral of $\frac12 \Delta|X|^2$, since $\mathbb{H}^n$ is not compact. On a compact quotient the function $|X|^2$ would have a maximum.
3. No. The flow of such an action is the flow of a Killing field $X \ne 0$. If $X_p = 0$, then $(\nabla X)_p \ne 0$ by @prop:boch-killing-number. A skew map of a plane that is not $0$ is invertible with positive determinant. So $p$ is an isolated zero with the index $1$. The sum of the indices is $\ge 0$, but $\chi(\Sigma_2) = -2$.
:::

::: answer chk:boch-eigenvalue
1. In @eq:boch-lichnerowicz we divide by $n - 1$. For $n = 1$ the inequality says $0 \ge 0$. The circle of radius $R$ has $\operatorname{Ric} = 0$ and $\lambda_1 = 1/R^2$, which can be any positive number.
2. The products of functions of the two factors suffice by @lem:boch-spectrum. The eigenvalues are $\frac{m^2}{R^2} + l(l+1)$, so $\lambda_1 = \min(\frac{1}{R^2}, 2)$, which goes to $0$ for $R \to \infty$. The Ricci curvature is $0$ in the direction of the circle, so no $k > 0$ is allowed.
3. The functions $f(x) = \langle a, x \rangle$ with $a \in \mathbb{R}^{n+1}$. Indeed $f$ satisfies $u'' = -u$ along each geodesic from a point $p$. So it is determined by $f(p)$ and $df_p$, and the space of solutions has dimension at most $n + 1$.
:::

::: answer chk:boch-forms
1. It is $0$. A skew map $\Xi$ has trace $0$, so $\Xi\omega = 0$ for each $n$-form $\omega$.
2. For unit vectors $e_1, e_2$ of the first factor and $e_3, e_4$ of the second one, $\hat{R}$ is $1$ on $e_1 \wedge e_2$ and $e_3 \wedge e_4$, and it is $0$ on their orthogonal complement. So $\hat{R} \ge 0$, and a harmonic form is parallel and satisfies $(e_1 \wedge e_2)\omega = (e_3 \wedge e_4)\omega = 0$. Only $a \, e^1 \wedge e^2 + b \, e^3 \wedge e^4$ has this property. So the harmonic $2$-forms are $a \, \omega_1 + b \, \omega_2$ with the area forms $\omega_1, \omega_2$ of the factors and constants $a, b$. The dimension is $2$, and the bound is $\binom42 = 6$.
3. No. The form $d\theta$ of the circle is closed and not exact, so $b_1 \ne 0$.
:::

::: answer chk:boch-computing
1. $u' = -\frac{\sinh t}{\cosh^2 t}$ and $u'' = \frac{1}{\cosh t} - \frac{2}{\cosh^3 t} = \big( 1 - \frac{2}{\cosh^2 t} \big) u$. This is $(m^2 - \lambda A^2) u$ for $m = 1$ and $\lambda = 2$.
2. $u = \tanh t$, the height $z$. Its second derivative is $-\frac{2 \tanh t}{\cosh^2 t} = -2A^2u$.
3. Only for $a = b = 0$. The integral of $\omega_0 + df$ over a closed horizontal line is $a$, and over a vertical one it is $b$.
:::

## Exercises

::: solution exr:boch-divergence
By @eq:boch-codifferential and @eq:boch-nabla-form $\delta\omega = -\sum_i (\nabla_{e_i}\omega)(e_i)$. Since $\nabla g = 0$, $(\nabla_Y \omega)(Z) = \langle \nabla_Y X, Z \rangle$. So $\delta\omega = -\sum_i \langle \nabla_{e_i} X, e_i \rangle = -\operatorname{div} X$. In a chart $X^i = \sum_j g^{ij}\omega_j$, and by @prop:lcc-divergence
$$ \delta\omega = -\frac{1}{\sqrt{\det g}} \sum_{i,j} \partial_i \big( \sqrt{\det g} \; g^{ij} \omega_j \big) . $$
:::

::: solution exr:boch-circle-sphere
The Ricci curvature is $0$ in the direction of the circle and $1$ on the sphere, and mixed terms are $0$. So $\operatorname{Ric} \ge 0$. By the proof of @thm:boch-bochner a harmonic $1$-form $\omega$ is parallel, and $\operatorname{Ric}(\omega^\sharp, \omega^\sharp) = 0$. So $\omega^\sharp$ is tangent to the circle at each point, and $\omega = c \, d\theta$. Its length is constant, so $c$ is constant. Conversely $d\theta$ is parallel, hence harmonic. The harmonic $1$-forms are the forms $c \, d\theta$, $c \in \mathbb{R}$.
:::

::: solution exr:boch-sphere-radius
$K = \frac{1}{r^2}$, so $\operatorname{Ric} = \frac{n-1}{r^2} g$ and $k = \frac{1}{r^2}$. The bound is $\frac{n}{r^2}$. If the metric is multiplied by $r^2$, then $\Delta$ is multiplied by $r^{-2}$. So by @ex:boch-sphere-spectrum $\lambda_1 = \frac{n}{r^2}$, and the bound is reached.
:::

::: solution exr:boch-flat-killing
Here $\operatorname{Ric} = 0$. By @thm:boch-killing each Killing field is parallel, so its lift to $\mathbb{R}^n$ is constant. Conversely each constant field goes down to the torus and is parallel, hence a Killing field. So the space has the dimension $n$. It is $\frac12 n(n+1)$ only for $n = 1$.
:::

::: solution exr:boch-star
On $k$-forms $\star\star = (-1)^{k(n-k)}$. Apply $\star$ to @eq:boch-star. The form $d\star\omega$ has the degree $n - k + 1$, so
$$ \star\delta\omega = (-1)^{n(k+1)+1+(n-k+1)(k-1)} \, d\star\omega = (-1)^k \, d\star\omega . $$
Indeed $(n-k+1)(k-1) = n(k-1) - (k-1)^2$, and the exponent is $2nk + 1 - (k-1)^2$, which has the parity of $k$. Put $\star\omega$ in the place of $\omega$ in @eq:boch-star. The degree is $n - k$, and
$$ \delta\star\omega = (-1)^{n(n-k+1)+1+k(n-k)} \star d\omega = (-1)^{k+1} \star d\omega . $$
Here the exponent is $n(n+1) + 1 - k^2$. With both rules $\star \, d\delta\omega = (-1)^{k} \, \delta\star\delta\omega = \delta d\star\omega$, since $\delta\omega$ has the degree $k - 1$. In the same way $\star \, \delta d\omega = (-1)^{k+1} \, d \star d\omega = d\delta\star\omega$. The sum is $\star\Delta_H = \Delta_H\star$.

So $\star$ is an isomorphism from $\mathcal{H}^k(M)$ onto $\mathcal{H}^{n-k}(M)$. For compact $M$ both dimensions are equal, and $b_k = b_{n-k}$ by @thm:boch-hodge.
:::

::: solution exr:boch-product-tori
Let $x^i$ be the flat coordinates of $S$ and $y^j$ those of $T$. The product $S \times T$ is a flat torus with the coordinates $(x, y)$. By @ex:boch-torus the harmonic $k$-forms are the sums with constant coefficients of the forms $dx^I \wedge dy^J$ with $|I| + |J| = k$. The form $dx^I$ is harmonic on $S$, and $dy^J$ on $T$. If we count these forms, we get
$$ b_k(S \times T) = \sum_{i=0}^{k} b_i(S) \, b_{k-i}(T) . $$
:::

::: solution exr:boch-normal
Write $f_i = \partial_i f$ and so on, and compute at $p$. Since $\partial_l g^{ij} = 0$ at $p$, for each function $h$ we have $\Delta h = \sum_l \partial_l^2 h$ there. So
$$ \tfrac12 \Delta |\nabla f|^2 = \tfrac12 \sum_l \partial_l^2 \Big( \sum_{i,m} g^{im} f_i f_m \Big) = \sum_{i,l} f_{il}^2 + \sum_{i,l} f_i f_{ill} + \tfrac12 \sum_{i,m,l} (\partial_l^2 g^{im}) f_i f_m . $$
The first sum is $|\operatorname{Hess} f|^2$. From $\Delta f = \sum g^{lm} \big( f_{lm} - \sum_k \Gamma^k_{lm} f_k \big)$ we get $\partial_i \Delta f = \sum_l f_{lli} - \sum_{l,m} (\partial_i \Gamma^m_{ll}) f_m$. So
$$ \tfrac12 \Delta |\nabla f|^2 = |\operatorname{Hess} f|^2 + \langle \nabla f, \nabla \Delta f \rangle + \sum_{i,m} f_i f_m \sum_l \Big( \tfrac12 \partial_l^2 g^{im} + \partial_i \Gamma^m_{ll} \Big) . $$
At $p$ we have $\partial_l^2 g^{im} = -\partial_l^2 g_{im}$ and $\partial_i \Gamma^m_{ll} = \partial_i\partial_l g_{lm} - \frac12 \partial_i\partial_m g_{ll}$. Take the mean of the last bracket and the one with $i$ and $m$ exchanged. It is
$$ -\tfrac12 \sum_l \big( \partial_l^2 g_{im} + \partial_i\partial_m g_{ll} - \partial_i\partial_l g_{lm} - \partial_m\partial_l g_{li} \big) = \operatorname{Ric}_{im} , $$
because $\operatorname{Ric}_{im} = \sum_l (\partial_l \Gamma^l_{im} - \partial_i \Gamma^l_{lm})$ at $p$, where the products of two $\Gamma$ are $0$.
:::

::: solution exr:boch-bi-invariant
Let $\omega$ be a bi-invariant $k$-form. Since $\nu(ax) = \nu(x) a^{-1}$, the map $\nu$ exchanges left and right translations. So $\nu^*\omega$ is bi-invariant too. The derivative of $\nu$ at $1$ is $-1$, so $\nu^*\omega = (-1)^k\omega$ at $1$, and by invariance everywhere.

The form $d\omega$ is bi-invariant of degree $k + 1$. So $(-1)^{k+1} d\omega = \nu^* d\omega = d\nu^*\omega = (-1)^k d\omega$, and $d\omega = 0$.

The translations are isometries. So is $\nu$, since $\nu(ax) = \nu(x)a^{-1}$ moves the statement to the point $1$, where the derivative is $-1$. Isometries commute with $\delta$. So $\delta\omega$ is bi-invariant of degree $k - 1$, and the same computation gives $\delta\omega = 0$. Hence $\omega$ is harmonic.
:::

::: solution exr:boch-parallel
If $\nabla\omega = 0$, then $d\omega = 0$ by @lem:boch-d and $\delta\omega = 0$ by definition. So $\Delta_H\omega = 0$.

On $\mathbb{R}^2$ take $x \, dy + y \, dx = d(xy)$. It is closed and coclosed, and its coefficients are not constant.

On $\Sigma_2$ with any metric $b_1 = 4$. So by @thm:boch-hodge there is a harmonic $1$-form $\omega \ne 0$. By Section 12.1 it has a zero. A parallel form with a zero is $0$, so $\omega$ is not parallel.
:::

::: solution exr:boch-low-dimension
1. There are $n - 1$ independent harmonic $1$-forms, and they are parallel. So there are $n - 1$ parallel fields $Z_i$, orthonormal at each point. Let $e$ be a unit vector orthogonal to them at a point. Then $R(x, y)Z_i = 0$, hence $\langle R(x, y)e, Z_i \rangle = 0$, and $\langle R(x, y)e, e \rangle = 0$. So $R = 0$. If $M$ were orientable, then the star of the product of the $n - 1$ forms would be one more parallel $1$-form that is orthogonal to them. This would give $b_1 = n$. So $M$ is not orientable. For $n = 2$ it is a Klein bottle by @prop:scc-flat-surfaces, and $b_1 = 1$ is right by @exr:drc-klein. For $n = 3$ take $K \times S^1$ with the product metric. The forms $dx$ of the Klein bottle and $d\theta$ are parallel, so $b_1 \ge 2$. The manifold is not orientable, so it is no flat torus and $b_1 = 2$.

2. By @thm:rcur-gauss-bonnet, for $M$ or its orientation cover, $\chi(M) \ge 0$. By @thm:cw-classification $M$ is $S^2$, $\mathbb{R}P^2$, the torus or the Klein bottle. Their Betti numbers $b_1$ are $0, 0, 2, 1$. So $S^2$ and $\mathbb{R}P^2$ occur, and they do with their round metrics.

3. Let $\omega$ be a harmonic form of length $1$, and $X = \omega^\sharp$. The integrals of $\omega$ over loops form a subgroup $P$ of $\mathbb{R}$. The group $\pi_1(M)$ is finitely generated and $b_1(M) = 1$. So all homomorphisms $\pi_1(M) \to \mathbb{R}$ are multiples of one that has the image $\mathbb{Z}$. Hence $P = c\mathbb{Z}$, and $c > 0$, since $\omega$ is not exact: a function on a compact manifold has a critical point. So $h(x) = \int_p^x \omega$ is a map $h \colon M \to \mathbb{R}/c\mathbb{Z}$ with $dh = \omega$.

    The field $X$ is parallel, so its flow $\varphi_t$ consists of isometries, and $h(\varphi_t(x)) = h(x) + t$. Let $F = h^{-1}(0)$. This is a compact surface, orthogonal to $X$. The map $\Phi \colon \mathbb{R} \times F \to M$, $\Phi(t, x) = \varphi_t(x)$, is surjective. It is a local isometry for the product metric, because $X$ is a unit field orthogonal to all $\varphi_t(F)$. We have $\Phi(t, x) = \Phi(t', x')$ exactly if $t' = t + mc$ and $x' = \varphi_{-mc}(x)$ for an integer $m$. So $M$ is the quotient by $(t, x) \mapsto (t + c, \varphi(x))$ with $\varphi = \varphi_{-c}|_F$. If $F$ had $m > 1$ components, then $\varphi$ would permute them in one cycle, because $M$ is connected. Then each loop would have an integral in $mc\mathbb{Z}$, against $P = c\mathbb{Z}$. So $F$ is connected.

    The Ricci curvature of the product is $K$ times the metric of $F$ on $TF$, so $K \ge 0$. Thus $F$ is $S^2$, $\mathbb{R}P^2$, a flat torus or a flat Klein bottle, by part 2 and @thm:rcur-gauss-bonnet. All four occur. For $S^2$ and $\mathbb{R}P^2$ take $S^1 \times F$. A harmonic $1$-form on $M$ is $a \, dt$ plus a parallel form of $F$ that $\varphi$ keeps. So for a flat $F$ we need a $\varphi$ that keeps no parallel $1$-form of $F$ except $0$. For $\mathbb{R}^2/\mathbb{Z}^2$ take $\varphi(x) = -x$. For the Klein bottle $K_{a,b}$ take $\varphi(x, y) = (-x, y)$. It satisfies $\varphi\alpha\varphi^{-1} = \alpha^{-1}$ and $\varphi\beta\varphi^{-1} = \beta$, and it maps the parallel form $dx$ to $-dx$.

    If two isometries $\varphi$ can be joined by a smooth family of isometries $\varphi_s$, then the quotients are diffeomorphic. To see this, change $\varphi$ along the $t$-axis from one to the other. The isometry group $O(3)$ of the round $S^2$ has two components. They give $S^1 \times S^2$ and one manifold that is not orientable, with $\varphi(x) = -x$. The isometry group of the round $\mathbb{R}P^2$ is $O(3)/\{1, -1\} \cong SO(3)$, which is connected. So here $M$ is diffeomorphic to $S^1 \times \mathbb{R}P^2$.
:::

::: solution exr:boch-torus-group
Let $G$ be the identity component of $\operatorname{Iso}(M)$. By @thm:hori-myers-steenrod and Section 6.8 $\operatorname{Iso}(M)$ is a Lie group, and it is compact by @prop:hori-isometry-compact. Its one-parameter groups are flows of Killing fields. By @thm:boch-killing these fields are parallel. For parallel fields $[X, Y] = \nabla_X Y - \nabla_Y X = 0$, so their flows commute. The connected group $G$ is generated by its one-parameter groups, so it is commutative. A compact connected commutative Lie group is $\mathbb{R}^d/L$ with a lattice $L$: the exponential map $\mathbb{R}^d \to G$ is a homomorphism, it is surjective, and its kernel is discrete. So $G$ is a torus. Its dimension $d$ is at most the dimension of the space of parallel fields, which is at most $n$.
:::

::: solution exr:boch-gradient-sum
1. These functions are $f(x) = \langle a, x \rangle$, and $\operatorname{Hess} f = -fg$. The derivative of $C$ in the direction $Y$ is $2\operatorname{Hess} f(\nabla f, Y) + 2f \, Yf = 0$. In fact $C = |a|^2$, since $\nabla f$ is the part of $a$ that is orthogonal to $x$.

2. If $C$ is constant, then $\operatorname{Hess} f(\nabla f, Y) = -f \, Yf$ for all $Y$. So where $\nabla f \ne 0$, the vector $\nabla f$ is an eigenvector of $\operatorname{Hess} f$ with the eigenvalue $-f$. The trace is $-\lambda f$, so the other eigenvalue is $(1 - \lambda)f$. Hence $|\operatorname{Hess} f|^2 = f^2 + (1 - \lambda)^2 f^2$. The left side of @eq:boch-functions is $\frac12 \Delta (C - f^2) = -|\nabla f|^2 + \lambda f^2$. So
$$ (K - \lambda + 1) \, |\nabla f|^2 = (\lambda - 1)(2 - \lambda) \, f^2 . $$
    The points with $\nabla f \ne 0$ are dense: on an open set where $f$ is constant, $\lambda f = -\Delta f = 0$, so $f = 0$ and $C = 0$ there, but $C \ge \max f^2 > 0$. Now $|\nabla f|$ is $0$ at a maximum of $f^2$. Let points with $\nabla f \ne 0$ go to it. The left side goes to $0$, since $K$ is bounded, and $f^2$ goes to $\max f^2 > 0$. So $\lambda = 1$ or $\lambda = 2$. Then the right side is $0$ everywhere, and $K = \lambda - 1$ on a dense set, hence on $M$.

3. By @ex:rcur-spheroid $K = c^2$ at the poles and $K = \frac{1}{c^2}$ on the equator. For $c \ne 1$ these are different, so $K$ is not constant. By part 2 $C$ is not constant for any eigenfunction.
:::

::: solution exr:boch-dual-lattice
For $\xi \in \Lambda^*$ the functions $\cos 2\pi\langle \xi, x \rangle$ and $\sin 2\pi\langle \xi, x \rangle$ are functions on $T$, and $-\Delta f = 4\pi^2|\xi|^2 f$ for both. Their finite sums form an algebra by the addition theorems, and it contains $1$. It separates the points of $T$: if $\langle \xi, x - y \rangle \in \mathbb{Z}$ for all $\xi$ in a basis of $\Lambda^*$, then $x - y \in \Lambda$. By @thm:sw-stone-weierstrass the algebra is dense in $C(T)$. By @lem:boch-spectrum the list of eigenvalues is complete, and $\lambda_1 = 4\pi^2 \min_{\xi \ne 0}|\xi|^2$.

For $a \ge 1$ let $\Lambda$ be the lattice with the basis $a e_1, \frac{1}{a} e_2, e_3, \dots, e_n$. Its torus is flat and has the volume $1$. The vector $\frac{1}{a} e_1$ is in $\Lambda^*$. So $\lambda_1 \le \frac{4\pi^2}{a^2}$, which goes to $0$ for $a \to \infty$.
:::

::: solution exr:boch-einstein-three
1. In an orthonormal frame let $a_{ij} = \langle \nabla_{e_i} X, e_j \rangle$. Then $\mathcal{L}_X g$ has the entries $a_{ij} + a_{ji}$, and $d\omega$ has the entries $a_{ij} - a_{ji}$. So
$$ |\mathcal{L}_X g|^2 = 2\sum_{i,j} a_{ij}^2 + 2\sum_{i,j} a_{ij}a_{ji} , \qquad |d\omega|^2 = \sum_{i<j} (a_{ij} - a_{ji})^2 = \sum_{i,j} a_{ij}^2 - \sum_{i,j} a_{ij}a_{ji} . $$
    Hence $\frac12 |\mathcal{L}_X g|^2 = 2|\nabla X|^2 - |d\omega|^2$. By @thm:boch-weitzenbock and @prop:boch-rough $\int_M |\nabla X|^2 \, dV_g = (\Delta_H\omega, \omega) - \int_M \operatorname{Ric}(X, X) \, dV_g$. Since $\delta\omega = 0$, @eq:boch-energy gives $\|d\omega\|^2 = (\Delta_H\omega, \omega)$. The two together give the formula.

2. If $\Delta_H\omega = 4\omega$, then the right side is $4\|\omega\|^2 - 4\|\omega\|^2 = 0$. So $\mathcal{L}_X g = 0$, and $X$ is a Killing field. Conversely, for a Killing field @lem:boch-killing gives $\nabla^*\nabla\omega = \operatorname{Ric}(\omega) = 2\omega$. So $\Delta_H\omega = 2\omega + 2\omega = 4\omega$.

3. The Killing fields of $S^3$ form a space of dimension $6$. By @prop:boch-killing-number it is not larger, and the skew matrices of size $4$ give so many. The forms of @ex:boch-groups are $3$ of them.
:::

::: solution exr:boch-maximum
1. Let $\omega = X^\flat$, the $1$-form with $\omega^\sharp = X$. It is closed since $\nabla X$ is symmetric, and coclosed since $\operatorname{div} X = 0$. So @eq:boch-formula says $\frac12 \Delta|X|^2 = |\nabla X|^2 + \operatorname{Ric}(X, X)$. At a maximum of $|X|^2$ the left side is $\le 0$. So $\operatorname{Ric}(X, X) \le 0$ there, and $X = 0$ at this point. The maximum of $|X|^2$ is $0$.

2. A field with a skew $\nabla X$ is a Killing field. By @eq:boch-killing $\frac12 \Delta|X|^2 = |\nabla X|^2 - \operatorname{Ric}(X, X)$. At a maximum of $|X|^2$ this is $\le 0$, so $\operatorname{Ric}(X, X) \ge 0$, and again $X = 0$ there.

3. If $\operatorname{Ric} \ge 0$ only, then at the maximum we get $\nabla X = 0$ and $\operatorname{Ric}(X, X) = 0$ at this one point, not everywhere. So the argument gives neither that $X$ is parallel nor $b_1 \le n$. It also does not give the case of a strict sign at one point only, since the maximum can be at another point. The same holds for $\operatorname{Ric} \le 0$. The integral sees all points at the same time. The comparison with the paper is yours.
:::

::: solution exr:boch-lowest
1. Extend $\Xi$ to the complex $k$-forms. It is skew, so $i\Xi$ is symmetric for the complex inner product, and we need its eigenvalues. With $|\Xi| = 1$ we have $\sum_j \mu_j^2 = 1$. On $1$-forms $\Xi$ has the eigenvectors $e^{2j-1} \pm i e^{2j}$, with the eigenvalues $\pm i\mu_j$ in some order, and $0$ on $e^n$ for odd $n$. Products of $k$ of these $1$-forms are a basis of the complex $k$-forms, and they are eigenvectors. If a product has both vectors for the same $j$, their two eigenvalues cancel. So each eigenvalue of $i\Xi$ on $k$-forms is $\sum_{j \in S} \pm \mu_j$ for a set $S$ with at most $k$ elements. By the inequality of Cauchy and Schwarz its square is at most $k \sum_j \mu_j^2 = k$.

2. Let $\omega \ne 0$ at the point, and $a_\alpha = |\Xi_\alpha\omega|^2/|\omega|^2$ in the notation of @prop:boch-forms, with $\rho_\alpha$ for the eigenvalue of $\Xi_\alpha$. Then $0 \le a_\alpha \le k$ by part 1, and $\sum_\alpha a_\alpha = k(n-k)$ by @eq:boch-sphere-term. Let $m = n - k$. For $\alpha > m$ we have $\rho_\alpha \ge \rho_m$, and $\sum_{\alpha > m} a_\alpha = \sum_{\alpha \le m} (k - a_\alpha)$. So
$$ \sum_\alpha \rho_\alpha a_\alpha \ge \sum_{\alpha \le m} \rho_\alpha a_\alpha + \rho_m \sum_{\alpha \le m} (k - a_\alpha) \ge \sum_{\alpha \le m} \rho_\alpha a_\alpha + \sum_{\alpha \le m} \rho_\alpha (k - a_\alpha) = k \sum_{\alpha \le m} \rho_\alpha . $$
    Now let the sum of the lowest $n - k$ eigenvalues be positive at every point, and let $\omega$ be a harmonic $k$-form. By @prop:boch-forms and @prop:boch-rough $\int_M |\nabla\omega|^2 \, dV_g + \int_M \langle \mathcal{R}(\omega), \omega \rangle \, dV_g = 0$. Both integrands are $\ge 0$, so the second one is $0$, and $\omega = 0$. By @thm:boch-hodge $b_k(M) = 0$. This step uses the stated part of that theorem.

3. By @ex:boch-cpn the eigenvalues are $0, 0, 2, 2, 2, 6$. For $k = 1$ the sum of the lowest three is $2 > 0$, so $b_1 = 0$, which is true. For $k = 2$ the sum of the lowest two is $0$, and the theorem says nothing. In fact $b_2 \ge 1$.
:::

::: solution exr:boch-spheroids
`TestSpheroids` in `examples/G8/bochner` computes both parts.

1. The numbers for $c = 0.5$, $1$ and $2$ are in the table of Section 12.8. For $c = 0.9$ the second eigenvalue for $m = 0$ is $2.2589$ and the first for $m = 1$ is $2.0856$. So $\lambda_1 = 2.0856$ and $nk = 1.62$. For $c = 1.1$ they are $1.7771$ and $1.9250$, so $\lambda_1 = 1.7771$ and $nk = 1.6529$. For $c < 1$ the frequency is $m = 1$, and for $c > 1$ it is $m = 0$. The long direction gives the lowest eigenvalue. For $c = 1$ both agree.

2. We need a smaller step, because near the equator $s$ changes by about $\frac{h}{c}$ in one step. With $h = 0.004$ for $c = 0.2$ and $h = 0.002$ for the other two we get $\lambda_1 = 3.1215$, $3.2962$ and $3.3602$. The frequency is $1$. The numbers seem to tend to $3.38996$. The differences are $0.268$, $0.094$ and $0.030$. On the flat disc with two sides an eigenfunction that is the same on both sides satisfies the condition at the boundary.
:::

::: solution exr:boch-lean
By the theorem of Pythagoras $\|h + e\|^2 = \|h\|^2 + \|e\|^2$. Then compare the squares of two numbers $\ge 0$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (h e : V)
    (he : inner ℝ h e = 0) : ‖h‖ ≤ ‖h + e‖ := by
  have key : ‖h + e‖ ^ 2 = ‖h‖ ^ 2 + ‖e‖ ^ 2 := by
    rw [norm_add_sq_real, he]
    ring
  nlinarith [norm_nonneg h, norm_nonneg (h + e), sq_nonneg ‖e‖]
```
:::
