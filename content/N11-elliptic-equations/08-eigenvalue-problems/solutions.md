---
title: Solutions
---

## Answers to the checks

::: answer chk:eei-opening
1. Not at all. If $u(x)$ is an eigenfunction for one string, then $u(1 - x)$ is one for the other, with the same $\lambda$.
2. The mass near $x = \frac12$. There the string moves most, and near $x = 0$ it hardly moves.
3. Multiply by $u$ and integrate: $\int_U A \nabla u \cdot \nabla u \, dx = \lambda \int_U \rho u^2 \, dx$. The left side is positive, since $u = 0$ on $\partial U$ and $u \ne 0$.
:::

::: answer chk:eei-symmetric
1. In the step that $T$ is self-adjoint and $a$ is an inner product. The complete system and the min-max formula both depend on it.
2. $\frac{1}{100} \lambda_1^0 \le \lambda_1 \le \lambda_1^0$ with the value $\lambda_1^0$ for $\rho = 1$, by @eq:eei-two-sided and part 2 of @cor:eei-monotone. For the unit disc these are $0.0578$ and $5.783$.
3. A negative quotient grows if $\rho$ grows. For $-u'' - 20u = \lambda \rho u$ on $(0, 1)$ we have $\lambda_1 = \frac{\pi^2 - 20}{\rho}$. This is $-10.13$ for $\rho = 1$ and $-5.07$ for $\rho = 2$.
4. Yes. They are finite sums of products of sines. So smooth data are sufficient for smooth eigenfunctions, but not necessary.
:::

::: answer chk:eei-neumann
1. If $\mu = 0$, the test function $u$ gives $\nabla u = 0$, and $u$ is constant because $U$ is connected. So $0$ is a simple eigenvalue. For two discs the functions that are constant on each disc have dimension $2$, and $\mu_2 = 0$.
2. Take $v = 1$ in @eq:eei-neumann-weak: $0 = \mu_k \int_U \psi_k \, dx$, and $\mu_k > 0$.
3. $\mu_2 = \pi^2 / a^2 > \pi^2$. This is no contradiction. The value goes up for this smaller set and down for another one, so there is no rule.
4. $H_0^1(U) \subset H^1(U)$ and the quotients are the same. So the minimum for $\mu_k$ runs over more spaces $E$.
:::

::: answer chk:eei-principal
1. $\pi^2 + 4$ again. The map $x \mapsto 1 - x$ changes the sign of $u'$ and of $b$, and the drift pushes the ink against the other wall.
2. In the claim about too large factors. It excludes that $u_R$ is a fixed point of $S$ itself. Without it we could not say that $\lVert u_R \rVert = R$.
3. $\lambda_1$ becomes $\lambda_1 + \beta$, and $\varphi_1$ stays.
4. By part 3 of @thm:eei-principal $0$ is not an eigenvalue. So @cor:esc-fredholm gives exactly one solution. If $f \ge 0$, then $L(-u) \le 0$ and $-u = 0$ on $\partial U$, and @thm:eei-maximum gives $-u \le 0$.
5. No. For a symmetric operator $w = \varphi_2$ has $\frac{Lw}{w} = \lambda_2 > \lambda_1$ at all these points.
:::

::: answer chk:eei-nodal
1. $u_t = 2 \sin x \sin y \, (\cos y + t \cos x)$. For $|t| \le 1$ the nodal set is the graph $y = \arccos(-t \cos x)$ over $0 < x < \pi$, which cuts the square into two parts. For $|t| > 1$ it is a graph over the $y$ axis.
2. The eigenvalue is $8$, and the list $2, 5, 5, 8$ gives $k = 4$. Here Courant's bound is attained.
3. By @eq:eei-piece the function $u \mathbf{1}_N$ has the quotient $\lambda$. We need that it is in $H_0^1(N)$. Take $u > 0$ in $N$, let $v = (u - \varepsilon)_+ \mathbf{1}_N$, and let $\zeta_j \in C_c^\infty(U)$ converge to $u$ in $H^1(U)$. The functions $\min(v, (\zeta_j)_+)$ have compact support in $N$. They are bounded in $H^1$ and converge to $v$ in $L^2$. So $v$ is a weak limit in $H_0^1(N)$, and for $\varepsilon \to 0$ we get $u \mathbf{1}_N \in H_0^1(N)$.
4. In the last step. The function $w$ can be $0$ on one disc and not on the other.
:::

::: answer chk:eei-shape
1. $\varphi'(l)^2 = \frac{2\pi^2}{l^3}$, and $V \cdot \nu$ is $l$ at the right end and $0$ at the left end. The formula gives $-\frac{2\pi^2}{l^2}$. This is the derivative of $\frac{\pi^2}{l^2 (1 + t)^2}$ at $t = 0$.
2. $\varphi = 2 \sin \pi x \sin \pi y$ has $\partial_x \varphi = -2\pi \sin \pi y$ on the side $x = 1$. The integral of the square is $2\pi^2$. So the rate is $-2\pi^2$, and the derivative of the given function at $0$ is the same.
3. The motion can split the double eigenvalue into two values that depend smoothly on $t$ and cross at $t = 0$. The function $\lambda_2(U_t)$ is the smaller one, and it can have a corner there.
4. $C_1 = 1$, so $\lambda_1 \ge \frac{1}{|U|^2}$. For an interval the true value is $\frac{\pi^2}{|U|^2}$.
:::

::: answer chk:eei-ground-state
1. In several places. $\alpha = m^{1/(p-2)}$ needs $p \ne 2$. In part 3 the factor $\frac12 - \frac1p$ must be positive, and $\lVert w \rVert_{L^p}^{p-2} \ge m$ is a lower bound for $\lVert w \rVert_{L^p}$ only for $p > 2$. In @eq:eei-ladder the distance to $x_*$ grows because $p - 1 > 1$, but for $p \le 2$ the values go down too.
2. $R^{-2/(p-2)} \, u(x/R)$. A larger domain has a smaller solution.
3. The factor on the left side is $\frac14 + \frac12 = \frac34$. Integrate $\frac12 u'^2 + \frac14 u^4 = \frac14 M^4$ over $U$ and use $\int u'^2 = \int u^4$: this gives $\frac34 \int u^4 = \frac14 M^4$. At both ends $u'^2 = \frac12 M^4$ and $x \cdot \nu = \frac12$, so the right side is $\frac14 M^4$ too.
4. Two integrations by parts give $\lambda_1 \int_U u \varphi_1 \, dx = \mu \int_U u \varphi_1 \, dx + \int_U u^{p-1} \varphi_1 \, dx$. The last integral is positive, so $\lambda_1 > \mu$.
:::

::: answer chk:eei-stable
1. $u = 0$ is not stable: $f'(0) = 1$, and in a large ball the first eigenvalue of $-\Delta$ is smaller than $1$. $u = 1$ is stable, since $f'(1) = -2 < 0$.
2. The condition is $\frac{\pi^2}{l^2} \ge 1$, so $l \le \pi$.
3. Take $v = g' = \frac{1}{\sqrt2} (1 - g^2) > 0$. The derivative of the equation is $-v'' = f'(g) \, v$.
4. We divide by $\varphi = u_y$, and the lemma needs $\varphi > 0$. Later we use it again for $g' > 0$, so that the limits $g_-$ and $g_+$ exist and are different.
:::

::: answer chk:eei-computing
1. There is one unknown number, and the matrix is $(8)$. So $\lambda_1 = 8$. A vector with one entry has one quotient, and it is the minimum and the maximum.
2. All vectors stay positive, and by @exr:eei-perron only the eigenvalue $\lambda_1$ has a positive eigenvector.
3. Each pair of neighbors is compared once, when the program visits the second one of the two.
4. The matrix is $\begin{pmatrix} 18 & 4.5 \\ -22.5 & 18 \end{pmatrix}$. Its eigenvalues are $18 \pm i \sqrt{101.25} = 18 \pm 10.06 \, i$. They are not real, although all eigenvalues of the differential operator are.
:::

## Solutions to the exercises

::: solution exr:eei-neumann-rectangle
Let $u_{jk} = \cos \frac{j\pi x}{l} \cos \frac{k\pi y}{h}$. Then $-\Delta u_{jk} = \mu_{jk} u_{jk}$ with the numbers of @eq:eei-rectangle, and $\partial_\nu u_{jk} = 0$ on the four sides. For $v \in C^\infty$ on the closure, Green's formula gives @eq:eei-neumann-weak. These $v$ are dense in $H^1$, so it holds for all $v \in H^1$.

The products are complete in $L^2$. For let $u$ be orthogonal to all of them. For fixed $k$ the function $\int_0^h u(x, y) \cos \frac{k\pi y}{h} \, dy$ of $x$ is orthogonal to all $\cos \frac{j\pi x}{l}$, so it is $0$ for almost all $x$. Hence for almost all $x$ the function $u(x, \cdot)$ is orthogonal to all $\cos \frac{k\pi y}{h}$, and it is $0$.

Let $u$ be an eigenfunction for $\mu$. Take $v = u_{jk}$ in the equation of $u$, and $v = u$ in the equation of $u_{jk}$. The left sides agree, so $(\mu - \mu_{jk}) \int u \, u_{jk} = 0$. If $\mu$ is not in the list, then $u = 0$.

Let $l \ge h$. Then $\mu_2 = \frac{\pi^2}{l^2}$, and $\mu_3$ is the smaller one of $\frac{\pi^2}{h^2}$ and $\frac{4\pi^2}{l^2}$. So $\mu_2 = \mu_3$ only for $l = h$, the square.
:::

::: solution exr:eei-drift-length
With $u = e^{bx/2} v$ the equation $Lu = \lambda u$ becomes $-v'' = \big( \lambda - \frac{b^2}{4} \big) v$ with $v(0) = v(l) = 0$. So
$$ \lambda_1 = \frac{\pi^2}{l^2} + \frac{b^2}{4} , \qquad \varphi_1 = e^{bx/2} \sin \frac{\pi x}{l} . $$
By @thm:eei-maximum the maximum principle holds for $L - \mu$ if and only if $\mu < \lambda_1$. This is true for every length exactly if $\mu \le \frac{b^2}{4}$. Without drift no $\mu > 0$ has this property.
:::

::: solution exr:eei-product
The nodal set consists of the lines $x = \frac\pi2$, $y = \frac\pi3$ and $y = \frac{2\pi}{3}$. There are $2 \cdot 3 = 6$ nodal domains. The eigenvalue is $4 + 9 = 13$. The list of the numbers $j^2 + k^2$ starts with $2, 5, 5, 8, 10, 10, 13, 13$, so $13$ has the place $7$. The theorem allows $7$ domains, and there are $6$.
:::

::: solution exr:eei-tanh
We have $u' = \frac{1}{\sqrt2} (1 - u^2)$, and so $u'' = -\sqrt2 \, u u' = -u (1 - u^2)$. This is $-u'' = u - u^3$.

If $u$ solves this equation, then $u(\sqrt\kappa \, x)$ solves the one with the factor $\kappa$. So $\tanh \big( \sqrt{\frac\kappa2} \, x \big)$ is a solution. The layer between the values near $-1$ and near $1$ has a width of the order $\kappa^{-1/2}$. For $\kappa \to \infty$ it shrinks to the point $0$, and the solution converges to the sign of $x$ for $x \ne 0$.
:::

::: solution exr:eei-constants
1. The quotient in @eq:eei-minmax with $c = 0$ is multiplied by $\frac\alpha\beta$. So the eigenvalues are $\frac\alpha\beta \lambda_k$.
2. If $u$ is an eigenfunction in $U$ for $\lambda_k$, then $v(x) = u(x/R)$ is one in $RU$, because each derivative gives a factor $\frac1R$. The eigenvalues are $\lambda_k / R^2$.
3. The mass per length is $\frac14$ of the old one, so $\lambda_k$ becomes $4 \lambda_k$. The frequency $\omega_k = \sqrt{\lambda_k}$ doubles. The string sounds one octave higher.
:::

::: solution exr:eei-second
By @prop:psv-first $\lambda_1 < \lambda_2$, and $\varphi_1$ has one sign, say $\varphi_1 > 0$. As $\lambda_2 \ne \lambda_1$, the function $u$ is orthogonal to $\varphi_1$. So $\int_U u \varphi_1 \, dx = 0$ and $u \ne 0$, and $u$ takes both signs. This gives at least two nodal domains. @thm:eei-courant with $k = 2$ gives at most two.
:::

::: solution exr:eei-gradient-drift
1. We have $\nabla u = e^{-h} (\nabla v - v \nabla h)$ and
$$ \Delta u = e^{-h} \big( \Delta v - 2 \nabla h \cdot \nabla v - v \Delta h + |\nabla h|^2 v \big) . $$
In $-\Delta u - 2 \nabla h \cdot \nabla u$ the terms with $\nabla h \cdot \nabla v$ cancel, and $-|\nabla h|^2 v + 2 |\nabla h|^2 v = |\nabla h|^2 v$. The rest is the claim.
2. The factor $e^{-h}$ is positive and smooth. So $L$ has the same eigenvalues as $-\Delta + q$ with $q = |\nabla h|^2 + \Delta h$. Let $-\Delta v + qv = \lambda v$ with a complex $v \ne 0$. Multiply by $\bar v$ and integrate: $\int (|\nabla v|^2 + q |v|^2) = \lambda \int |v|^2$, so $\lambda$ is real. The principal eigenvalue is the smallest one, and by @eq:eei-minmax
$$ \lambda_1(L) = \min \Big\{ \int_U \big( |\nabla v|^2 + (|\nabla h|^2 + \Delta h) \, v^2 \big) \, dx : v \in H_0^1(U) , \ \lVert v \rVert = 1 \Big\} . $$
3. $-\operatorname{div}(e^{2h} \nabla u) = e^{2h} (-\Delta u - 2 \nabla h \cdot \nabla u) = e^{2h} Lu$. So $Lu = \lambda u$ means $-\operatorname{div}(\rho \nabla u) = \lambda \rho u$ with $\rho = e^{2h}$.
4. There $-2h' = b$, so $h = -\frac{bx}{2}$. Then $h'^2 + h'' = \frac{b^2}{4}$ and $u = e^{bx/2} v$, as in the example.
:::

::: solution exr:eei-neumann-proof
*Part 1.* Let $b(u, v) = \int_U (\nabla u \cdot \nabla v + uv) \, dx$. This is the inner product of $H = H^1(U)$. For $u \in L^2(U)$ let $Gu \in H$ be the function with $b(Gu, v) = \int_U uv \, dx$ for all $v \in H$ (@thm:hilb-riesz-frechet). The restriction $T$ of $G$ to $H$ is compact, because $H^1(U) \to L^2(U)$ is compact for a Lipschitz domain (@thm:esm-rellich-kondrachov). It is self-adjoint with $b(Tu, u) = \lVert u \rVert^2 > 0$ for $u \ne 0$. From here the proof of @thm:eei-spectrum applies word for word. It gives numbers $\kappa_k \to \infty$ and a complete orthonormal system $\psi_k$ with $b(\psi_k, v) = \kappa_k \int_U \psi_k v \, dx$. This is @eq:eei-neumann-weak with $\mu_k = \kappa_k - 1$. The min-max formula for $b$ has the quotient $\frac{\lVert \nabla u \rVert^2}{\lVert u \rVert^2} + 1$, and we subtract $1$. The quotient is $\ge 0$, so $\mu_1 \ge 0$. By the answer to the first question of @chk:eei-neumann $0$ is a simple eigenvalue.

*Part 2.* See the last answer there.

*Part 3.* Let $u = \sum_k c_k \psi_k$. Since $\psi_1$ is constant, $u - u_U = \sum_{k \ge 2} c_k \psi_k$. By part 2 of @thm:eei-spectrum for $b$ we have $\lVert \nabla u \rVert^2 = \sum_k \mu_k c_k^2$. So
$$ \lVert \nabla u \rVert^2 \ge \mu_2 \sum_{k \ge 2} c_k^2 = \mu_2 \, \lVert u - u_U \rVert^2 , $$
with equality for $u = \psi_2$.
:::

::: solution exr:eei-simple
1. By @lem:esb-truncation $|u| \in H_0^1(U)$ with $a(|u|, |u|) = a(u, u)$. So $|u|$ has the quotient $\lambda_1$ too. With $|u| = \sum_i c_i \varphi_i$ this says $\sum_i (\lambda_i - \lambda_1) c_i^2 = 0$. All terms are $\ge 0$, so $|u|$ is a sum of eigenfunctions for $\lambda_1$. The same holds for $u_+ = \frac12 (u + |u|)$, which is an eigenfunction or $0$.
2. Let $\eta \in C_c^\infty(U)$ with $0 \le \eta \le 1$ and $\eta = 1$ on $B$, and let $z = \log(w + \varepsilon)$. The test function $\frac{\eta^2}{w + \varepsilon}$ is in $H_0^1(U)$, and it gives
$$ \int_U \big( 2 \eta \, A \nabla z \cdot \nabla \eta - \eta^2 A \nabla z \cdot \nabla z \big) \, dx = \int_U (\lambda_1 \rho - c) \, \frac{w}{w + \varepsilon} \, \eta^2 \, dx . $$
Let $C$ be a bound for $|\lambda_1 \rho - c|$. Then
$$ a_0 \int_U \eta^2 |\nabla z|^2 \, dx \le 2 a_1 \int_U \eta \, |\nabla z| \, |\nabla \eta| \, dx + C |U| \le \frac{a_0}{2} \int_U \eta^2 |\nabla z|^2 \, dx + \frac{2 a_1^2}{a_0} \int_U |\nabla \eta|^2 \, dx + C |U| . $$
So $\int_B |\nabla z|^2 \, dx$ has a bound without $\varepsilon$.
3. The function $z_\varepsilon = \log(1 + \frac w\varepsilon)$ differs from $z$ by a constant, and it is $0$ where $w = 0$. @prop:esm-zero-set with $p = 2$ in $B$ gives $\lVert z_\varepsilon \rVert_{L^2(B)} \le C'$ for all $\varepsilon$. For $\varepsilon \to 0$ the function $z_\varepsilon$ increases to $\infty$ at each point with $w > 0$. By monotone convergence these points form a null set in $B$.
4. Let $w \ge 0$ be an eigenfunction, and suppose that $w = 0$ on a set of positive measure. Then this holds in some ball, and $w = 0$ almost everywhere in it. Let $G$ be the set of the points of $U$ around which $w = 0$ almost everywhere. It is open and not empty. Let $x \in U$ be a limit of points of $G$, and let $B$ be a ball around $x$ with closure in $U$. Then $w = 0$ on a part of $B$ with positive measure, so $x \in G$ by part 3. As $U$ is connected, $G = U$ and $w = 0$, which is false. So $w > 0$ almost everywhere.

Now let $u$ be an eigenfunction for $\lambda_1$. If $u_+$ and $u_-$ were both not $0$, both would be positive almost everywhere, which is impossible. So $u$ has one sign, and it is not $0$ almost everywhere. If $\lambda_1$ were not simple, there would be two eigenfunctions with $\langle u, \tilde u \rangle_\rho = 0$. But $u \tilde u$ has one sign.
:::

::: solution exr:eei-triangle
1. Let $\xi \in C_c^\infty(U)$. As in the proof of @prop:eei-positive-stable, we multiply $-\Delta w \ge \kappa w$ by $\xi^2 / w$ and get $\kappa \int \xi^2 \le \int |\nabla \xi|^2$. These functions are dense in $H_0^1(U)$, so the first eigenvalue is $\ge \kappa$.
2. The height is $h = \frac{\sqrt3}{2}$, and $l_1 + l_2 + l_3 = h$ in $U$. The gradients of the $l_i$ are unit vectors with $\nabla l_i \cdot \nabla l_j = -\frac12$ for $i \ne j$. So $\Delta w = 2 \sum l_k \cdot (-\frac12) = -h$. By the inequality of the means $w \le \big( \frac h3 \big)^3$. Hence $\frac{-\Delta w}{w} \ge \frac{27}{h^2} = 36$.
3. $w$ is Lipschitz and $0$ on $\partial U$, and $\int |\nabla w|^2 = \int w \, (-\Delta w) = h \int w$. The mean of $w$ is $\frac{2}{5!} h^3 = \frac{h^3}{60}$, and the mean of $w^2$ is $\frac{2 \cdot 2^3}{8!} h^6 = \frac{h^6}{2520}$. The quotient is $\frac{2520}{60 \, h^2} = \frac{42}{h^2} = 56$.
4. Each term of $v$ is the sine of a linear function whose gradient has the length $\frac{2\pi}{h}$. So $-\Delta v = \frac{4\pi^2}{h^2} v = \frac{16\pi^2}{3} v$. The three angles $\frac{2\pi l_i}{h}$ have the sum $2\pi$. For such angles the sum of the sines is a product, and
$$ v = 4 \sin \frac{\pi l_1}{h} \sin \frac{\pi l_2}{h} \sin \frac{\pi l_3}{h} . $$
In $U$ we have $0 < l_i < h$, so $v > 0$, and $v = 0$ on $\partial U$. Part 1 with $w = v$ gives $\lambda_1 \ge \frac{16\pi^2}{3}$, and $v$ as a trial function gives $\le$.
:::

::: solution exr:eei-translation
1. For $V = e$ the sets $U_t$ are translates of $U$, so $\lambda(t)$ is constant. Hence $\int_{\partial U} (\partial_\nu \varphi)^2 \, \nu \cdot e \, dS = 0$ for each $e$, which means $\int_{\partial U} (\partial_\nu \varphi)^2 \, \nu \, dS = 0$. For $V = (-y, x)$ the map $x \mapsto x + tV$ is a rotation times $\sqrt{1 + t^2}$. So $\lambda(t) = \frac{\lambda}{1 + t^2}$ has the derivative $0$ at $t = 0$, and
$$ \int_{\partial U} (\partial_\nu \varphi)^2 \, (x \nu_2 - y \nu_1) \, dS = 0 . $$
2. Let $X = (e \cdot \nabla u) \nabla u - \frac12 |\nabla u|^2 e + F(u) e$. Then
$$ \operatorname{div} X = \nabla (e \cdot \nabla u) \cdot \nabla u + (e \cdot \nabla u) \Delta u - \tfrac12 \, e \cdot \nabla |\nabla u|^2 + f(u) \, e \cdot \nabla u = 0 , $$
because the first and the third term cancel, and the second and the fourth one too. On $\partial U$ we have $\nabla u = (\partial_\nu u) \nu$ and $F(u) = 0$, so $X \cdot \nu = \frac12 (\partial_\nu u)^2 \, e \cdot \nu$. The divergence theorem gives the claim for each $e$.
3. Only if $\partial_\nu u$ vanishes on all of $\partial U$. The first component of the identity is an integral of $(\partial_\nu u)^2 \nu_1$, and only points with $\nu_1 > 0$ contribute. So $\partial_\nu u = 0$ there too. This last case occurs: in a ball take $u = \psi - \psi(x_0)$ with a radial Neumann eigenfunction $\psi$ and a point $x_0$ of the boundary.
:::

::: solution exr:eei-pohozaev-ball
1. Let $f(u) = \mu u + u^5$ and $F(u) = \frac\mu2 u^2 + \frac16 u^6$. The computation in the proof of @thm:eei-pohozaev with $F(u)$ instead of $\frac1p |u|^p$ gives
$$ \int_B \big( 3 F(u) - \tfrac12 |\nabla u|^2 \big) \, dx = \frac12 \int_{\partial B} (\partial_\nu u)^2 \, dS , \qquad \int_B |\nabla u|^2 \, dx = \int_B u f(u) \, dx . $$
Here $3F(u) - \frac12 u f(u) = \mu u^2$, and this is the identity. By @cor:emx-positive for $-\Delta - \mu$ we have $\partial_\nu u < 0$ on $\partial B$, so $\mu > 0$. The first eigenvalue of the ball is $\pi^2$ with the eigenfunction $\frac{\sin \pi r}{r}$. The last question of @chk:eei-ground-state gives $\mu < \pi^2$.
2. Let $s = 1 + \frac{r^2}{3}$. Then $w' = -\frac r3 s^{-3/2}$, and
$$ (r^2 w')' = -r^2 s^{-3/2} + \frac{r^4}{3} s^{-5/2} = -r^2 s^{-5/2} = -r^2 w^5 . $$
So $-\Delta w = w^5$. The radial solution with $w(0) = 1$ is unique, and this one is positive for all $r$.
3. $-\Delta w_\varepsilon = \varepsilon^{-5/2} w(x/\varepsilon)^5 = w_\varepsilon^5$. For $|x| = 1$ we have $w_\varepsilon = \varepsilon^{1/2} \big( \varepsilon^2 + \frac13 \big)^{-1/2} \approx \sqrt3 \, \varepsilon^{1/2}$, which goes to $0$. At the center $w_\varepsilon(0) = \varepsilon^{-1/2} \to \infty$. So these functions are nearly solutions with zero boundary values, and their maximum is as large as we like. The solutions for $p$ slightly below $6$ look like them. This is the branch that goes to infinity in the figure.
:::

::: solution exr:eei-minimizer
1. Let $\xi \in C_c^\infty(B)$. The function $s \mapsto E_B(u + s\xi)$ has a minimum at $s = 0$. Its second derivative there is $\int (|\nabla \xi|^2 - (1 - 3u^2) \xi^2) \, dx \ge 0$, and $f'(u) = 1 - 3u^2$.
2. Use $\frac12 a^2 + \frac12 b^2 \ge ab$ with $a = w'$ and $b = \frac{1}{\sqrt2} (1 - w^2)$. The product $ab$ is the derivative on the right side. Equality holds where $w' = \frac{1}{\sqrt2} (1 - w^2)$, and this is the equation of the profile. Let $u$ be the profile, $B = (\alpha, \beta)$ and $w = u + \xi$. The integral of the right side depends only on $w(\alpha) = u(\alpha)$ and $w(\beta) = u(\beta)$. So $E_B(w)$ is at least this number, and $E_B(u)$ is equal to it.
3. In $B_R$ the function $0$ has the energy $\frac14 |B_R|$, which grows like $R^n$. Let $\xi \in C_c^\infty(B_R)$ with $0 \le \xi \le 1$, $\xi = 1$ in $B_{R-1}$ and $|\nabla \xi| \le 2$. The energy of $\xi$ comes only from the shell $B_R \setminus B_{R-1}$, and it is at most $C R^{n-1}$. For large $R$ this is smaller. The constants $1$ and $-1$ have the energy $0$, so they are minimizers.
:::

::: solution exr:eei-perron
1. For $x \in \Sigma$ the vector $Mx$ has positive entries, because $x \ge 0$ has an entry that is not $0$. The map $x \mapsto Mx / \sum_i (Mx)_i$ is continuous from the compact convex set $\Sigma$ into itself. So it has a fixed point $x$, and $Mx = \mu x$ with $\mu = \sum_i (Mx)_i > 0$. The entries of $x = \frac1\mu Mx$ are positive.
2. Let $\ell$ have positive entries with $\ell^{\mathsf T} M = \mu' \ell^{\mathsf T}$. Then $\mu' \, \ell \cdot x = \ell \cdot Mx = \mu \, \ell \cdot x$ and $\ell \cdot x > 0$, so $\mu' = \mu$. Let $Mz = \lambda z$ with $z \ne 0$, and let $|z|$ be the vector of the numbers $|z_i|$. Then $|\lambda| \, |z_i| \le \sum_j M_{ij} |z_j|$. Multiply by $\ell_i$ and add: $|\lambda| \, \ell \cdot |z| \le \mu \, \ell \cdot |z|$.
3. Let $y \ge 0$ be an eigenvector. The product with $\ell$ shows as in part 2 that its eigenvalue is $\mu$. Its entries are positive, since $y = \frac1\mu My$. Let $s$ be the largest number with $y - sx \ge 0$. If $y - sx \ne 0$, then $y - sx = \frac1\mu M(y - sx)$ has positive entries, and $s$ could be larger. So $y = sx$.
4. Part 1 is the step with Schauder's theorem. There the set of positive functions with bounded norm replaces $\Sigma$, and the function $w$ is needed because the integral of $Gu$ has no positive lower bound on the positive functions with integral $1$. Part 3 is part 4 of the theorem: lower or raise a multiple until it touches. The condition "strictly positive" replaces "positive entries".
:::

::: solution exr:eei-general-domains
1. For $w > 0$ the inequality $Lw \ge \lambda w$ in $U$ means $\lambda \le \inf_U \frac{Lw}{w}$. So this is @cor:eei-min-max.
2. A function $w$ that is allowed for $U_{j+1}$ with $\lambda$ is allowed for $U_j$ with the same $\lambda$. So $\lambda_1(L, U_j) \ge \lambda_1(L, U_{j+1}) \ge \lambda_1(L, U)$. With $w = 1$ we may take $\lambda = \min c$. So the sequence has a limit $\lambda_* \ge \lambda_1(L, U)$. The function $\varphi$ of part 3 satisfies $L\varphi = \lambda_* \varphi$. It is allowed in the definition, which gives $\lambda_1(L, U) \ge \lambda_*$.
3. Fix $x_0 \in U_1$, and let $\varphi_j$ be the principal eigenfunction in $U_j$ with $\varphi_j(x_0) = 1$. Let $K$ be a compact connected subset of $U$ with $x_0 \in K$. It lies in $U_j$ for large $j$. Harnack's inequality of Chapter 10 for $L - \lambda_1(L, U_j)$ bounds $\varphi_j$ on $K$ by a number that does not depend on $j$. By @thm:esc-interior the $\varphi_j$ are then bounded in $C^{2,\gamma}$ on compact subsets. A diagonal subsequence converges with its first and second derivatives, uniformly on compact subsets. The limit satisfies $\varphi \ge 0$, $\varphi(x_0) = 1$ and $L\varphi = \lambda_* \varphi$. By @cor:emx-positive $\varphi > 0$. By part 2 $\lambda_* = \lambda_1(L, U)$.

The article shows more: with a weak form of the boundary condition the eigenfunction is unique up to a factor, and the maximum principle holds exactly for $\lambda_1 > 0$.
:::

::: solution exr:eei-three-dimensions
1. Let $W(u) = \frac14 (1 - u^2)^2$. Then $W'(u) = -(u - u^3) = \Delta u$. So
$$ \frac{d}{dt} E_R(u^t) = \int_{B_R} \big( \nabla u^t \cdot \nabla \partial_t u^t + \Delta u^t \, \partial_t u^t \big) \, dx = \int_{B_R} \operatorname{div} \big( \partial_t u^t \, \nabla u^t \big) \, dx . $$
2. By @prop:emx-bernstein $|\nabla u|$ is bounded by a constant $C$. Since $\partial_t u^t > 0$, part 1 gives
$$ E_R(u) \le E_R(u^T) + C \int_{\partial B_R} \int_0^T \partial_t u^t \, dt \, dS = E_R(u^T) + C \int_{\partial B_R} (u^T - u) \, dS . $$
The last term is at most $C' R^2$. We show $E_R(u^T) \to 0$ for $T \to \infty$ and fixed $R$. The continuous functions $z = 1 - u^T$ decrease to $0$, so by Dini's theorem they converge uniformly on $\bar B_{R+1}$. They satisfy $-\Delta z = -u^T (1 + u^T) \, z$, and the right side goes to $0$ uniformly too. By @thm:ecz-interior and @thm:esm-embedding with $p > 3$ also $\nabla z \to 0$ uniformly on $\bar B_R$.
3. Let $\varphi = \partial_3 u$ and $\sigma = \partial_i u / \partial_3 u$ for $i = 1, 2$. As in the proof of @thm:eei-de-giorgi-plane, $\operatorname{div}(\varphi^2 \nabla \sigma) = 0$. Here $\int_{B_R} \varphi^2 \sigma^2 \le \int_{B_R} |\nabla u|^2 \le 2 E_R(u) \le C R^2$. By the lemma both quotients are constant. So $\nabla u$ has a constant direction, and the level sets are planes.
4. Without the condition the limits of $u(x', x_3)$ for $x_3 \to \pm\infty$ are functions of $x' \in \mathbb{R}^2$. They solve the same equation, and they are stable, because $u$ is stable. In the plane every stable bounded solution depends on one variable: stability gives a positive solution $\varphi$ of the linear equation, which replaces $\partial_y u$ in the proof of the theorem. So the limit for $x_3 \to +\infty$ is $\pm 1$ or a profile. Its energy in a cylinder of radius and height $R$ is at most $C R^2$. Then the argument of part 2 works with this limit instead of $1$.
:::

::: solution exr:eei-compute-nodal
The code uses `NodalDomains` on a grid and compares the count with $jk$. The count is equal to the place only for the places $1$, $2$ and $6$, that is, for $(j, k) = (1, 1)$, $(1, 2)$ and $(2, 3)$. The last ten eigenfunctions have the places $41$, $42$, $43$, $44$, $45$, $46$, $46$, $46$, $49$ and $49$, and the quotients
$$ \frac{30}{41} , \ \frac{24}{42} , \ \frac{18}{43} , \ \frac{32}{44} , \ \frac{30}{45} , \ \frac{27}{46} , \ \frac{35}{46} , \ \frac{7}{46} , \ \frac{10}{49} , \ \frac{14}{49} . $$
The largest one is $\frac{35}{46} = 0.761$, for $(5, 7)$. It is above $0.692$. This is no contradiction: @eq:eei-pleijel is a statement about the limit, and the second term in @eq:eei-weyl-two is still large here.

For products $\frac{jk}{\text{place}}$ has the limit superior $\frac2\pi = 0.637$. By the inequality of the means $\lambda \ge \frac{2\pi^2 jk}{ab}$ on a rectangle with the sides $a$ and $b$, and Weyl's law gives the place $\approx \frac{ab \, \lambda}{4\pi} \ge \frac\pi2 jk$.
:::

::: solution exr:eei-lean-perron
The larger root of $\mu^2 - (a + d) \mu + ad - bc = 0$ is $\mu = \frac12 (a + d + s)$ with $s^2 = (a - d)^2 + 4bc$. Since $s > |a - d|$, we have $\mu > a$ and $\mu > 0$. The first row of the equation gives the eigenvector $(b, \mu - a)$. The hypothesis on $a$ is not used.

```lean
import Mathlib

/-- A real 2 x 2 matrix with positive entries has a positive eigenvalue with a positive eigenvector. -/
theorem perron_two (a b c d : ℝ) (_ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    ∃ μ x y : ℝ, 0 < μ ∧ 0 < x ∧ 0 < y ∧ a * x + b * y = μ * x ∧
      c * x + d * y = μ * y := by
  have hbc : 0 < b * c := mul_pos hb hc
  set s := Real.sqrt ((a - d) ^ 2 + 4 * (b * c))
  have h2 : s ^ 2 = (a - d) ^ 2 + 4 * (b * c) := Real.sq_sqrt (by positivity)
  have h1 : |a - d| < s := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_lt_sqrt (sq_nonneg _) (by linarith)
  have h3 := (abs_lt.mp h1).1
  have h4 := (abs_lt.mp h1).2
  refine ⟨(a + d + s) / 2, b, (a + d + s) / 2 - a, by linarith, hb, by linarith, by ring, ?_⟩
  linear_combination (-1 / 4) * h2
```
:::
