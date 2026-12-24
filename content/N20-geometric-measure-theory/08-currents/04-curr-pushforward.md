---
title: Images and homotopies
---

A smooth map pulls forms back, so it pushes currents forward. If the map moves, the image sweeps out a current of one dimension more. This gives the homotopy formula and the cone.

## Images

Let $V \subset \mathbb{R}^p$ be open, and let $f \colon U \to V$ be smooth. Let $T \in \mathcal{D}_m(U)$, and let $f$ be *proper on* $\operatorname{supp} T$: for each compact $K \subset V$ the set $f^{-1}(K) \cap \operatorname{supp} T$ is compact. This holds for every $f$ if $T$ has compact support. The *image* $f_\# T \in \mathcal{D}_m(V)$ is
$$ f_\# T(\omega) = T(\chi \, f^*\omega) , $$ {#eq:curr-image}
where $\chi \in C_c^\infty(U)$ is $1$ near $f^{-1}(\operatorname{supp} \omega) \cap \operatorname{supp} T$. Two such $\chi$ give the same number, because the difference of the two forms vanishes near $\operatorname{supp} T$. If $\omega_j \to \omega$ in $\mathcal{D}^m(V)$, one $\chi$ serves for all $j$, so $f_\# T$ is a current.

Since $d(f^*\omega) = f^*d\omega$ (@thm:dfm-pullback-d) and $d\chi = 0$ near the relevant part of the support, $\partial f_\# T = f_\# \partial T$. Also $(g \circ f)_\# T = g_\#(f_\# T)$ if both sides are defined, and $\operatorname{supp} f_\# T \subset f(\operatorname{supp} T)$. By part 5 of @prop:curr-comass-rules, for $T$ of finite mass
$$ \mathbf{M}(f_\# T) \le \int_U \lVert \Lambda_m Df \, \vec{T} \rVert \, d\lVert T \rVert \le \Big( \sup_{\operatorname{supp} T} \lVert Df \rVert \Big)^m \mathbf{M}(T) . $$ {#eq:curr-image-mass}

::: example ex:curr-cube-map (The unit circle under the cube map)
Let $S$ be the unit circle, run counterclockwise, and $f(z) = z^3$ on $\mathbb{C} = \mathbb{R}^2$. The restriction of $f$ to $S$ is $\theta \mapsto 3\theta$. For a $1$-form with $\omega = a(\theta) \, d\theta$ on $S$, $f_\#[\![S]\!](\omega) = \int_0^{2\pi} a(3\theta) \, 3 \, d\theta = 3 \int_0^{2\pi} a(\theta) \, d\theta$. So $f_\#[\![S]\!] = 3 [\![S]\!]$. The mass grows by the factor $3 = \sup_S \lVert Df \rVert$, and @eq:curr-image-mass is an equality. In @fig:curr-multiplicity the parts of a curve cancel or add under a projection to a line.
:::

::: figure fig:curr-multiplicity {fig=n20-curr-multiplicity width=0.95}
(a) The unit circle under $z \mapsto z^3$, drawn slightly off the circle. The current is $3 [\![S]\!]$. (b) An S-shaped curve and its projection to a line. Over the middle part the curve runs right, left and right. The multiplicity there is $1 - 1 + 1 = 1$.
:::

## The homotopy formula

Let $J$ be an open interval with $[0, 1] \subset J$. A form on $J \times U$ is $\omega = \alpha_t + dt \wedge \beta_t$, where $\alpha_t$ and $\beta_t$ contain no $dt$ and depend smoothly on $t$. For $T \in \mathcal{D}_m(U)$ let
$$ ([\![0, 1]\!] \times T)(\omega) = \int_0^1 T(\beta_t) \, dt \qquad \text{for } \omega \in \mathcal{D}^{m+1}(J \times U) . $$ {#eq:curr-product}
The function $T(\beta_t)$ is continuous in $t$. For an oriented surface $M$ this is $[\![ [0, 1] \times M ]\!]$ with the direction $\partial_t$ first. Let $\omega$ have the degree $m$. Then $d\omega = d_x \alpha_t + dt \wedge ( \partial_t \alpha_t - d_x \beta_t )$, where $d_x$ is the derivative in $U$. So
$$ ([\![0, 1]\!] \times T)(d\omega) = \int_0^1 \frac{d}{dt} T(\alpha_t) \, dt - \int_0^1 \partial T(\beta_t) \, dt , $$
and with $([\![s]\!] \times T)(\omega) = T(\alpha_s)$ this is
$$ \partial( [\![0, 1]\!] \times T ) = [\![1]\!] \times T - [\![0]\!] \times T - [\![0, 1]\!] \times \partial T . $$ {#eq:curr-product-boundary}

::: theorem thm:curr-homotopy (Homotopy formula) {lean="none: Mathlib has no currents"}
Let $h \colon J \times U \to V$ be smooth, and proper on $[0, 1] \times \operatorname{supp} T$. Let $f = h(0, \cdot)$ and $g = h(1, \cdot)$. Then for $T \in \mathcal{D}_m(U)$
$$ g_\# T - f_\# T = \partial \, h_\#( [\![0, 1]\!] \times T ) + h_\#( [\![0, 1]\!] \times \partial T ) , $$ {#eq:curr-homotopy}
and the last term is $0$ for $m = 0$. If $T$ has finite mass, then
$$ \mathbf{M} \big( h_\#( [\![0, 1]\!] \times T ) \big) \le \int_0^1 \int_U |\partial_t h| \, \lVert D_x h \rVert^m \, d\lVert T \rVert \, dt . $$ {#eq:curr-homotopy-mass}
:::

::: proof
The support of $[\![0, 1]\!] \times T$ lies in $[0, 1] \times \operatorname{supp} T$, so the images are defined. Apply $h_\#$ to @eq:curr-product-boundary and use $h_\# \partial = \partial h_\#$. Since $h$ is $g$ on $\{1\} \times U$ and $f$ on $\{0\} \times U$, the first two terms give $g_\# T - f_\# T$. This is @eq:curr-homotopy.

For the mass, let $\omega$ have comass at most $1$. The part $\beta_t$ of $h^*\omega$ satisfies $\langle \beta_t, \xi \rangle = \langle h^*\omega, \partial_t \wedge \xi \rangle = \langle \omega, \partial_t h \wedge \Lambda_m D_x h \, \xi \rangle$ for $\xi \in \Lambda_m \mathbb{R}^n$. By parts 4 and 5 of @prop:curr-comass-rules this is at most $|\partial_t h| \, \lVert D_x h \rVert^m \lVert \xi \rVert$. Put $\xi = \vec{T}(x)$ and integrate.
:::

::: example ex:curr-moving-segment (A moving segment)
Let $h(t, x) = x + t e_2$ on $\mathbb{R}^2$. For $T = [\![0, e_1]\!]$ the current $Q = h_\#([\![0, 1]\!] \times T)$ has the $2$-vector $e_2 \wedge e_1$. So $Q$ is the unit square with the clockwise orientation. Its boundary contains the upper side from left to right, which is $g_\# T$, the lower side from right to left, which is $-f_\# T$, the right side down and the left side up. These two sides are $-h_\#([\![0, 1]\!] \times \partial T)$, because $\partial T = [\![e_1]\!] - [\![0]\!]$. All signs agree with @eq:curr-homotopy and @fig:curr-homotopy.
:::

::: figure fig:curr-homotopy {fig=n20-curr-homotopy width=0.95}
(a) A curve $T$ moves to $g_\# T$. It sweeps out $Q = h_\#([\![0, 1]\!] \times T)$, and its end points sweep out the two sides. The arrows show $\partial Q$, a clockwise curve, so on the lower curve they are opposite to $T$. (b) The cone over a closed curve $T$ with the vertex $a$.
:::

In the *affine homotopy* $h(t, x) = (1 - t) f(x) + t g(x)$ let $f$ and $g$ have derivatives of norm at most $L$ on $\operatorname{supp} T$. Then $\lVert D_x h \rVert \le L$ there, and
$$ \mathbf{M} \big( h_\#( [\![0, 1]\!] \times T ) \big) \le \sup_{\operatorname{supp} T} |g - f| \; L^m \, \mathbf{M}(T) . $$ {#eq:curr-affine-homotopy}

::: corollary cor:curr-cone (The cone) {lean="none: Mathlib has no currents"}
Let $m \ge 1$ and let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have compact support in the closed ball $\overline{B}(a, R)$. Let $h(t, x) = a + t(x - a)$, and let $C_a(T) = h_\#([\![0, 1]\!] \times T)$ be the *cone* over $T$ with the vertex $a$. If $\partial T = 0$, then $\partial C_a(T) = T$. If $T$ has finite mass, then $\mathbf{M}(C_a(T)) \le \frac{R}{m + 1} \mathbf{M}(T)$.
:::

::: proof
Here $f$ is constant, so $f^*\omega = 0$ for each form of degree $m \ge 1$ and $f_\# T = 0$. The map $g$ is the identity. The formula follows from @eq:curr-homotopy. In @eq:curr-homotopy-mass we have $|\partial_t h| = |x - a| \le R$ and $\lVert D_x h \rVert = t$, and $\int_0^1 t^m \, dt = \frac{1}{m + 1}$.
:::

For $m = 0$ the same computation gives $T - T(1) [\![a]\!] = \partial h_\#([\![0, 1]\!] \times T)$. So a $0$-current of compact support is the boundary of a current of compact support if and only if $T(1) = 0$. Without the second condition on supports this is false: on $\mathbb{R}$ the point $[\![0]\!]$ is the boundary of $[\![(-\infty, 0]]\!]$.

## Lipschitz maps

The bounds contain only first derivatives of the maps. So images make sense for Lipschitz maps, if the boundary has finite mass too.

::: proposition prop:curr-lipschitz-image (Images under Lipschitz maps) {lean="none: Mathlib has no currents"}
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have compact support and $\mathbf{M}(T) + \mathbf{M}(\partial T) < \infty$. Let $f \colon \operatorname{supp} T \to \mathbb{R}^p$ be Lipschitz with the constant $L$. There is exactly one current $f_\# T$ such that $f_{j\#} T \to f_\# T$ for all sequences of smooth maps $f_j \colon \mathbb{R}^n \to \mathbb{R}^p$ that converge to $f$ uniformly on $\operatorname{supp} T$ with $\sup_j \sup_{\operatorname{supp} T} \lVert D f_j \rVert < \infty$. It satisfies
$$ \partial f_\# T = f_\# \partial T , \qquad \mathbf{M}(f_\# T) \le L^m \, \mathbf{M}(T) , \qquad \operatorname{supp} f_\# T \subset f(\operatorname{supp} T) . $$ {#eq:curr-lipschitz-image}
If $g \colon f(\operatorname{supp} T) \to \mathbb{R}^q$ is Lipschitz, then $(g \circ f)_\# T = g_\#(f_\# T)$.
:::

::: proof
Such sequences exist. Extend $f$ to $\mathbb{R}^n$ with the same constant $L$ (@thm:lipf-kirszbraun). The mollifications $f_j = f * \rho_{1/j}$ converge uniformly to $f$ and have the Lipschitz constant $L$.

Let $(f_j)$ and $(g_j)$ be two sequences as in the claim, and let $L'$ be a bound for all derivatives. Let $\delta_{ij}$ be the supremum of $|g_j - f_i|$ on $\operatorname{supp} T$. The affine homotopy from $f_i$ to $g_j$ and @eq:curr-affine-homotopy, for $T$ and for $\partial T$, give
$$ g_{j\#} T - f_{i\#} T = \partial Q + R , \quad \mathbf{M}(Q) \le \delta_{ij} L'^m \, \mathbf{M}(T) , \quad \mathbf{M}(R) \le \delta_{ij} L'^{m-1} \, \mathbf{M}(\partial T) , $$ {#eq:curr-cauchy}
with $R = 0$ for $m = 0$. So for each $\omega \in \mathcal{D}^m(\mathbb{R}^p)$
$$ |g_{j\#} T(\omega) - f_{i\#} T(\omega)| \le \mathbf{M}(Q) \sup \lVert d\omega \rVert + \mathbf{M}(R) \sup \lVert \omega \rVert \to 0 \qquad (i, j \to \infty) . $$
With $g_j = f_j$ this shows that $f_{j\#} T(\omega)$ is a Cauchy sequence. In general it shows that all sequences have the same limit $f_\# T(\omega)$. By @eq:curr-image-mass for the mollifications, $|f_\# T(\omega)| \le L^m \mathbf{M}(T) \sup \lVert \omega \rVert$. So $f_\# T$ is a current with the bound of the claim. The formula for the boundary passes to the limit, because $\partial T$ is a current of the same kind. If $\operatorname{supp} \omega$ does not meet the compact set $f(\operatorname{supp} T)$, then it does not meet $f_j(\operatorname{supp} T)$ for large $j$, and $f_\# T(\omega) = 0$.

For the last claim let $g_i$ be mollifications of an extension of $g$. For fixed $i$ the maps $g_i \circ f_j$ converge to $g_i \circ f$, with bounded derivatives. So $g_{i\#}(f_\# T) = \lim_j g_{i\#}(f_{j\#} T) = \lim_j (g_i \circ f_j)_\# T = (g_i \circ f)_\# T$. The left side converges to $g_\#(f_\# T)$ for $i \to \infty$. On the right choose $j(i)$ so large that $|g_i \circ f_{j(i)} - g_i \circ f| \le \frac1i$ on $\operatorname{supp} T$ and that $(g_i \circ f_{j(i)})_\# T(\omega)$ is within $\frac1i$ of $(g_i \circ f)_\# T(\omega)$. The maps $g_i \circ f_{j(i)}$ converge to $g \circ f$, so the limit is $(g \circ f)_\# T(\omega)$.
:::

The formula @eq:curr-homotopy and the bound @eq:curr-affine-homotopy hold for Lipschitz maps $f, g$ and such $T$ as well, by the same limit. In particular $f_\# T$ depends only on $f$ on $\operatorname{supp} T$. The condition $\mathbf{M}(\partial T) < \infty$ is needed. For $T(\omega) = \omega_1(0)$ on $\mathbb{R}^2$, the image should be the vector $\partial_1 f(0)$ at $f(0)$, and a Lipschitz map need not have this derivative.

::: check chk:curr-pushforward
1. Let $f(x, y) = (x, 0)$, and let $S$ be the unit circle. Compute $f_\#[\![S]\!]$ in two ways: from the upper and lower half circle, and from the boundary of $f_\#[\![D]\!]$.
2. Which signs in @ex:curr-moving-segment change if the segment runs from $e_1$ to $0$?
3. Is the bound of the cone in @cor:curr-cone an equality for a circle and its center? And for a square and its center?
:::
