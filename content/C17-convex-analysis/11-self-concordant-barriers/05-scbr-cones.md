---
title: Barriers for cones
---

The barrier $-\sum_i \log x_i$ of $\mathbb{R}^n_+$ has a special form: $\phi(tx) = \phi(x) - n \log t$ for $t > 0$. Its gradient $-\phi'(x) = (1/x_1, \dots, 1/x_n)$ is again a point of the open orthant, so the gradient map turns the cone into its dual cone. [[conic-program|Conic programs]] (Chapter 8) need barriers for a cone $K$ and for $K^*$ at the same time. Does every barrier with this homogeneity give one for $K^*$?

In this section $K \subseteq \mathbb{R}^n$ is a proper cone (@def:cprg-proper-cone), and $K^* = \{ s : \langle s, y \rangle \ge 0 \text{ for all } y \in K \}$ is its [[dual-cone|dual cone]]. By the [[bipolar-theorem|bipolar theorem]] (@thm:csep-bipolar), $K^{**} = K$.

::: lemma lem:scbr-dual-cone (Interior of the dual cone) {lean="none: Mathlib has ProperCone and its dual, but not this description of the interior"}
The cone $K^*$ is proper. For $s \in \mathbb{R}^n$ the following are equivalent: (a) $s \in \operatorname{int} K^*$; (b) $\langle s, y \rangle > 0$ for each $y \in K \setminus \{0\}$; (c) there is $c > 0$ with $\langle s, y \rangle \ge c \lVert y \rVert$ for all $y \in K$. The same holds with $K$ and $K^*$ exchanged.
:::

::: proof
$K^*$ is a closed [[convex-cone|convex cone]]. If $\pm s \in K^*$, then $\langle s, \cdot \rangle = 0$ on $K$, hence on the span of $K$, which is $\mathbb{R}^n$ since $K$ has interior points. So $s = 0$. If $K^*$ had no interior point, its affine hull would be a proper subspace, since $n + 1$ affinely independent points span a simplex with interior points. So $K^* \subseteq \{ s : \langle v, s \rangle = 0 \}$ for some $v \ne 0$. Then $\pm v \in K^{**} = K$, against pointedness.

(a) gives (b): if $s - \varepsilon y \in K^*$, then $\langle s, y \rangle \ge \varepsilon \lVert y \rVert^2$. (b) gives (c) with $c$ the minimum of $\langle s, \cdot \rangle$ on the compact set of unit vectors of $K$. (c) gives (a): if $\lVert s' - s \rVert < c$, then $\langle s', y \rangle \ge (c - \lVert s' - s \rVert) \lVert y \rVert \ge 0$ on $K$. Since $K^{**} = K$, the roles can be exchanged.
:::

::: definition def:scbr-log-homogeneous (Logarithmically homogeneous barrier) {lean="none: Mathlib has no self-concordant barriers"}
Let $\nu > 0$. A closed self-concordant function $\phi$ on $\operatorname{int} K$ is a **logarithmically homogeneous barrier** with parameter $\nu$ for $K$ if
$$ \phi(tx) = \phi(x) - \nu \log t \qquad \text{for all } x \in \operatorname{int} K , \ t > 0 . $$
:::

The name anticipates the next result: such a $\phi$ is a $\nu$-barrier.

::: proposition prop:scbr-homogeneous (Identities for homogeneous barriers) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a logarithmically homogeneous barrier with parameter $\nu$ for $K$, and $x \in \operatorname{int} K$.

1. $\langle \phi'(x), x \rangle = -\nu$, $\phi''(x) x = -\phi'(x)$, and $\lVert x \rVert_x^2 = \nu$.
2. $\phi$ is a nondegenerate $\nu$-barrier, and $\lambda(x) = \sqrt\nu$.
3. $\langle -\phi'(x), y \rangle \ge \lVert y \rVert_x$ for each $y \in K$, and $-\phi'(x) \in \operatorname{int} K^*$.
:::

::: proof
Part 1. Differentiate $\phi(tx) = \phi(x) - \nu \log t$ in $t$ at $t = 1$. This gives $\langle \phi'(x), x \rangle = -\nu$. The gradient of both sides in $x$ gives $t \phi'(tx) = \phi'(x)$. Differentiate this in $t$ at $t = 1$: $\phi'(x) + \phi''(x) x = 0$. Then $\lVert x \rVert_x^2 = \langle \phi''(x) x, x \rangle = -\langle \phi'(x), x \rangle = \nu$.

Part 2. By part 1 and Cauchy-Schwarz for the form $\langle \phi''(x) u, v \rangle$, we get $\lvert \langle \phi'(x), h \rangle \rvert = \lvert \langle \phi''(x) x, h \rangle \rvert \le \lVert x \rVert_x \lVert h \rVert_x = \sqrt\nu \, \lVert h \rVert_x$. So $\phi$ is a $\nu$-barrier. If $\phi''(x) h = 0$ with $h \ne 0$, step 2 of the proof of @thm:scbr-dikin puts the line $x + \mathbb{R} h$ into $K$. Then $\pm h = \lim_{t \to \infty} (x \pm th)/t \in K$, against pointedness. Finally $\phi''(x)^{-1} \phi'(x) = -x$, so $\lambda(x)^2 = -\langle \phi'(x), x \rangle = \nu$.

Part 3. Let $y \in K$ and $r = \lVert y \rVert_x$. For $t > 0$ the point $z = x + ty$ lies in $\operatorname{int} K$, and so does $z + sy$ for each $s > 0$. Semiboundedness (@prop:scbr-semiboundedness) at $z$ gives $s \langle \phi'(z), y \rangle \le \nu$ for all $s > 0$, so $\langle \phi'(z), y \rangle \le 0$. Part 3 of @thm:scbr-dikin for the pair $x, z$ gives
$$ \langle \phi'(z) - \phi'(x), y \rangle \ge \frac1t \cdot \frac{t^2 r^2}{1 + tr} = r - \frac{r}{1 + tr} . $$
Hence $\langle -\phi'(x), y \rangle \ge r - r/(1 + tr)$ for all $t > 0$, and $t \to \infty$ gives the bound. Since $\phi''(x) \succ 0$, there is $c > 0$ with $\lVert y \rVert_x \ge c \lVert y \rVert$. So (c) of @lem:scbr-dual-cone holds for $-\phi'(x)$.
:::

## The conjugate barrier

For $s \in \mathbb{R}^n$ let
$$ \phi_*(s) = \sup \{ -\langle s, x \rangle - \phi(x) : x \in \operatorname{int} K \} . $$
This is the [[convex-conjugate|conjugate]] of $\phi$ (@def:lcvf-conjugate) at $-s$. The sign makes $\phi_*$ live on $K^*$ and not on $-K^*$.

::: theorem thm:scbr-conjugate (The conjugate barrier) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a logarithmically homogeneous barrier with parameter $\nu$ for $K$. Then $\phi_*$ is finite exactly on $\operatorname{int} K^*$, and there it is a logarithmically homogeneous barrier with parameter $\nu$ for $K^*$. The map $x \mapsto -\phi'(x)$ is a bijection from $\operatorname{int} K$ onto $\operatorname{int} K^*$, with the inverse $s \mapsto -\phi_*'(s)$, and $\phi_*''(-\phi'(x)) = \phi''(x)^{-1}$.
:::

We call $\phi_*$ the **conjugate barrier** of $\phi$.

::: proof
*Step 1: $s \in \operatorname{int} K^*$.* By @lem:scbr-dual-cone there is $c > 0$ with $\langle s, y \rangle \ge c \lVert y \rVert$ on $K$. Let $g(x) = \langle s, x \rangle + \phi(x)$. Fix $\hat x \in \operatorname{int} K$. For a unit vector $u \in \operatorname{int} K$, convexity gives $\phi(u) \ge \phi(\hat x) - \lVert \phi'(\hat x) \rVert (1 + \lVert \hat x \rVert) = m$. With homogeneity, $g(tu) \ge ct - \nu \log t + m$. So $g(x) \to \infty$ as $\lVert x \rVert \to \infty$, and the set $\{ g \le g(\hat x) \}$ is bounded. It is closed in $\mathbb{R}^n$ since $g$ is closed. So $g$ has a minimizer $x$, with $\phi'(x) = -s$. It is unique, since $\phi'' \succ 0$ (@prop:scbr-homogeneous). Hence $\phi_*(s) = -\langle s, x \rangle - \phi(x)$ is finite.

*Step 2: $s \notin K^*$.* Some $y \in K$ has $\langle s, y \rangle < 0$. In the proof of @prop:scbr-homogeneous we saw $\langle \phi'(\hat x + ty), y \rangle \le 0$, so $\phi(\hat x + ty) \le \phi(\hat x)$ for $t \ge 0$. Then $-\langle s, \hat x + ty \rangle - \phi(\hat x + ty) \to \infty$, and $\phi_*(s) = \infty$.

*Step 3: $s \in K^* \setminus \operatorname{int} K^*$.* By @lem:scbr-dual-cone some $y \in K \setminus \{0\}$ has $\langle s, y \rangle = 0$. Fix $e \in \operatorname{int} K$. By homogeneity $\phi(e + ty) = H(1/t)$, where $H(\varepsilon) = \phi(y + \varepsilon e) + \nu \log \varepsilon$ for $\varepsilon > 0$. With $z = y + \varepsilon e$ and $\varepsilon \langle \phi'(z), e \rangle = \langle \phi'(z), z - y \rangle = -\nu - \langle \phi'(z), y \rangle$,
$$ H'(\varepsilon) = \langle \phi'(z), e \rangle + \frac{\nu}{\varepsilon} = \frac{1}{\varepsilon} \langle -\phi'(z), y \rangle \ge \frac{\lVert y \rVert_z}{\varepsilon} $$
by part 3 of @prop:scbr-homogeneous. Since $K$ is closed and $-y \notin K$, also $\varepsilon e - y = z - 2y \notin K$ for small $\varepsilon$, say $\varepsilon \le \varepsilon_0$. Then $\lVert 2y \rVert_z \ge 1$ by @thm:scbr-dikin. So $H' \ge 1/(2\varepsilon)$ on $(0, \varepsilon_0]$, and $H(\varepsilon) \le H(\varepsilon_0) - \frac12 \log (\varepsilon_0/\varepsilon) \to -\infty$ as $\varepsilon \to 0$. Hence $-\langle s, e + ty \rangle - \phi(e + ty) = -\langle s, e \rangle - H(1/t) \to \infty$.

*Step 4: smoothness.* By part 3 of @prop:scbr-homogeneous and step 1, $\Phi(x) = -\phi'(x)$ maps $\operatorname{int} K$ onto $\operatorname{int} K^*$, and it is injective by uniqueness in step 1. Its derivative $-\phi''(x)$ is invertible. By the inverse function theorem (@thm:bder-inverse-function) the inverse $x(s)$ is $C^1$ with $D x(s) = -\phi''(x(s))^{-1}$. The right side is $C^1$, so $x(s)$ is $C^2$. From $\phi_*(s) = -\langle s, x(s) \rangle - \phi(x(s))$ and $\phi'(x(s)) = -s$ we get $\phi_*'(s) = -x(s)$. So $\phi_*$ is $C^3$, with $\phi_*''(s) = \phi''(x(s))^{-1} \succ 0$.

*Step 5: self-concordance.* Let $H = \phi''(x)$ at $x = x(s)$, let $k \in \mathbb{R}^n$ and $h = H^{-1} k$. The derivative of $A^{-1}$ in a direction is $-A^{-1} (DA) A^{-1}$, and $D x(s) k = -h$. So
$$ D^3 \phi_*(s)[k, k, k] = -\big\langle H^{-1} \big( D^3 \phi(x)[-h, \cdot , \cdot] \big) H^{-1} k, k \big\rangle = D^3 \phi(x)[h, h, h] . $$
Also $\langle \phi_*''(s) k, k \rangle = \langle H^{-1} k, k \rangle = \langle H h, h \rangle = \lVert h \rVert_x^2$. So the bound $\lvert D^3 \phi(x)[h, h, h] \rvert \le 2 \lVert h \rVert_x^3$ is the self-concordance of $\phi_*$ in the direction $k$.

*Step 6: homogeneity and closedness.* With $x = x'/t$ we get $-\langle ts, x \rangle - \phi(x) = -\langle s, x' \rangle - \phi(x') - \nu \log t$, so $\phi_*(ts) = \phi_*(s) - \nu \log t$. As a supremum of affine functions of $s$, $\phi_*$ is a closed convex function on $\mathbb{R}^n$. By steps 1 to 3 it is finite exactly on $\operatorname{int} K^*$. Its epigraph is closed, and it is the epigraph of the restriction to $\operatorname{int} K^*$.
:::

::: example ex:scbr-orthant-conjugate (The conjugate barrier of the orthant)
For $\phi(x) = -\sum_i \log x_i$ and $s > 0$, the supremum of $\sum_i (-s_i x_i + \log x_i)$ splits into $n$ problems in one variable. Each has its maximum at $x_i = 1/s_i$, with the value $-1 - \log s_i$. So $\phi_*(s) = -\sum_i \log s_i - n$. Up to the constant, the barrier of $\mathbb{R}^n_+$ is its own conjugate, and the bijection is $x \mapsto (1/x_1, \dots, 1/x_n)$.
:::

## The Lorentz cone and the semidefinite cone

For the [[lorentz-cone|Lorentz cone]] and the cone of positive semidefinite matrices, C4 shows that $-\log(t^2 - \lVert x \rVert^2)$ and $-\log \det X$ are convex and homogeneous (@prop:ipm-socp-barrier). We add self-concordance and the parameter.

::: proposition prop:scbr-standard-cones (Barriers of the standard cones) {lean="none: Mathlib has no self-concordant barriers"}
1. $\phi(x, t) = -\log(t^2 - \lVert x \rVert^2)$ is a logarithmically homogeneous barrier with parameter $2$ for $\mathbb{L}^{n+1}$.
2. $\phi(X) = -\log \det X$ is a logarithmically homogeneous barrier with parameter $n$ for $\mathbb{S}^n_+$.
:::

::: proof
Both proofs use one pattern. Suppose that along each line $\phi(z + \tau h) = \phi(z) - \sum_{i=1}^m \log (1 + \mu_i \tau)$ with real $\mu_i$. Then at $\tau = 0$
$$ \psi' = -\sum_i \mu_i , \qquad \psi'' = \sum_i \mu_i^2 , \qquad \psi''' = -2 \sum_i \mu_i^3 . $$
Since $\lvert \mu_i \rvert^3 \le (\sum_j \mu_j^2)^{1/2} \mu_i^2$, we get $\lvert \psi''' \rvert \le 2 \psi''^{3/2}$. By Cauchy-Schwarz $\psi'^2 \le m \psi''$.

Part 1. Let $z = (x, t)$ with $t > \lVert x \rVert$ and $h = (x_h, t_h)$. Then $q(\tau) = (t + \tau t_h)^2 - \lVert x + \tau x_h \rVert^2 = q_0 + 2b\tau + c\tau^2$ with $q_0 = t^2 - \lVert x \rVert^2 > 0$, $b = t t_h - \langle x, x_h \rangle$ and $c = t_h^2 - \lVert x_h \rVert^2$. We claim $b^2 \ge q_0 c$. The polynomial $P(\sigma) = q(\sigma z - h)$, with $q(w) = w_t^2 - \lVert w_x \rVert^2$, equals $q_0 \sigma^2 - 2b\sigma + c$. At $\sigma = t_h/t$ the last coordinate of $\sigma z - h$ is $0$, so $P(\sigma) \le 0$. Since $q_0 > 0$, $P$ has a real root, and its discriminant $4b^2 - 4q_0 c$ is $\ge 0$. So $q(\tau) = q_0 (1 + \mu_1 \tau)(1 + \mu_2 \tau)$ with real $\mu_1, \mu_2$, and the pattern gives self-concordance and $\nu = 2$. At a boundary point of $\mathbb{L}^{n+1}$ we have $t = \lVert x \rVert$, so $q \to 0$ and $\phi \to \infty$. Finally $q(sz) = s^2 q(z)$ gives $\phi(sz) = \phi(z) - 2 \log s$.

Part 2. For $X \succ 0$ and symmetric $H$, let $\mu_1, \dots, \mu_n$ be the eigenvalues of $X^{-1/2} H X^{-1/2}$. Then $\det(X + \tau H) = \det X \prod_i (1 + \mu_i \tau)$, and the pattern gives self-concordance and $\nu = n$. At a boundary point $X$ is singular, so $\det \to 0$. Finally $\det(sX) = s^n \det X$.
:::

The parameter of the Lorentz cone is $2$ in every dimension. A second-order cone constraint costs as much as two linear inequalities.

::: example ex:scbr-lorentz-hessian (The Hessian at the axis)
Let $\phi = -\log q$ with $q(x, t) = t^2 - \lVert x \rVert^2$, at $e = (0, 1)$. Here $q(e) = 1$, $q'(e) = (0, 2)$ and $q''(e) = \operatorname{diag}(-2, \dots, -2, 2)$. From $\phi'' = -q''/q + q' q'^{\mathsf T}/q^2$,
$$ \phi'(e) = (0, \dots, 0, -2) , \qquad \phi''(e) = \operatorname{diag}(2, \dots, 2, -2) + \operatorname{diag}(0, \dots, 0, 4) = 2I . $$
So $\phi''(e) e = (0, 2) = -\phi'(e)$ and $\lVert e \rVert_e^2 = 2 = \nu$, as @prop:scbr-homogeneous says. The Dikin ellipsoid $W(e)$ is the ball of radius $1/\sqrt2$ around $e$. It touches the cone, since the distance from $e$ to the boundary line $t = \lVert x \rVert$ is $1/\sqrt2$.
:::

## The exponential cone

The next lemma builds barriers for sets $\{ t < f(u) \}$ under a concave function $f$.

::: lemma lem:scbr-hypograph (Barriers for hypographs) {lean="none: Mathlib has no self-concordant barriers"}
Let $\psi$ be a $\mu$-barrier on an open convex set $U \subseteq \mathbb{R}^m$, with the local norm $\lVert \cdot \rVert_{u}$. Let $f \colon U \to \mathbb{R}$ be concave and $C^3$ with
$$ \lvert D^3 f(u)[h, h, h] \rvert \le 3 \big( -D^2 f(u)[h, h] \big) \lVert h \rVert_u \qquad \text{for all } u \in U , \ h \in \mathbb{R}^m . $$
Then $\phi(u, t) = -\log(f(u) - t) + \psi(u)$ is a $(\mu + 1)$-barrier on $Q = \{ (u, t) : u \in U , \ t < f(u) \}$.
:::

::: proof
The set $Q$ is open and convex. Fix a point of $Q$ and a direction $(h, \tau)$. Along the line let $w(s) = f(u + sh) - t - s\tau > 0$, and at $s = 0$ let $A = w'/w$, $B = -w''/w \ge 0$, $a = \lvert A \rvert$ and $\sigma = \lVert h \rVert_u$. Then $w''' = D^3 f[h, h, h]$, so $\lvert w'''/w \rvert \le 3B\sigma$. For $-\log w$ the derivatives are
$$ (-\log w)'' = A^2 + B , \qquad (-\log w)''' = -\frac{w'''}{w} - 3AB - 2A^3 . $$
So $m = \phi'' = a^2 + B + \sigma^2$, and with $\lvert \psi''' \rvert \le 2\sigma^3$,
$$ \lvert \phi''' \rvert \le 2a^3 + 2\sigma^3 + 3B(a + \sigma) . $$
Let $S = a + \sigma$. Then $2a^3 + 2\sigma^3 = 2S(a^2 + \sigma^2 - a\sigma)$ and $3BS = 3S(m - a^2 - \sigma^2)$. The sum is $S(3m - (a^2 + \sigma^2) - 2a\sigma) = 3mS - S^3$. On $S \ge 0$ this is largest at $S = \sqrt m$, with the value $2 m^{3/2}$. So $\phi$ is self-concordant; it is convex since $\phi'' \ge 0$.

The slope is $\phi' = -A + \psi'$ with $\psi'^2 \le \mu \sigma^2$, so by Cauchy-Schwarz $\phi'^2 \le (a + \sqrt\mu \, \sigma)^2 \le (1 + \mu)(a^2 + \sigma^2) \le (1 + \mu) \phi''$.

For closedness let $(u_k, t_k) \to (\bar u, \bar t) \in \partial Q$. If $\bar u \in \partial U$, then $\psi(u_k) \to \infty$. The concave $f$ is bounded above on bounded sets, by $f(u) \le f(u_0) + \langle f'(u_0), u - u_0 \rangle$, so $-\log(f(u_k) - t_k)$ is bounded below. If $\bar u \in U$, then $\bar t = f(\bar u)$, so $-\log(f(u_k) - t_k) \to \infty$, while $\psi(u_k) \to \psi(\bar u)$.
:::

::: proposition prop:scbr-exponential (A barrier for the exponential cone) {lean="none: Mathlib has no exponential cone"}
The function $\phi(x, y, z) = -\log\big( y \log(z/y) - x \big) - \log y - \log z$ is a logarithmically homogeneous barrier with parameter $3$ for $K_{\exp}$.
:::

::: proof
First we find $\operatorname{int} K_{\exp}$; recall that $K_{\exp}$ is the closure of $\{ y > 0 , \ y e^{x/y} \le z \}$ (@sec:cprg-cones). Points of $K_{\exp}$ have $y \ge 0$, so interior points have $y > 0$. The points of $K_{\exp}$ with $y > 0$ satisfy $y e^{x/y} \le z$ by continuity. If $(x, y, z)$ is interior, then also $(x, y, z - \delta) \in K_{\exp}$ for small $\delta > 0$, so $y e^{x/y} < z$. Conversely, the set $\{ y > 0 , \ y e^{x/y} < z \}$ is open and lies in $K_{\exp}$. So
$$ \operatorname{int} K_{\exp} = \{ (x, y, z) : y > 0 , \ z > 0 , \ x < y \log(z/y) \} . $$
Apply @lem:scbr-hypograph with $U = \{ (y, z) : y, z > 0 \}$, the $2$-barrier $\psi = -\log y - \log z$, $f(y, z) = y \log z - y \log y$, and $x$ in the role of $t$. For a direction $(b, c)$ let $p = b/y$ and $q = c/z$, so $\sigma^2 = p^2 + q^2$. The partial derivatives give
$$ D^2 f = -\frac{b^2}{y} + \frac{2bc}{z} - \frac{y c^2}{z^2} = -y (p - q)^2 , \qquad D^3 f = \frac{b^3}{y^2} - \frac{3 b c^2}{z^2} + \frac{2 y c^3}{z^3} = y (p - q)^2 (p + 2q) . $$
So $f$ is concave, and $\lvert D^3 f \rvert = (-D^2 f) \lvert p + 2q \rvert \le \sqrt5 \, \sigma (-D^2 f) \le 3 \sigma (-D^2 f)$. The lemma gives a $3$-barrier. Each of the three logarithms has an argument that is homogeneous of degree $1$, so $\phi(t \cdot) = \phi - 3 \log t$.
:::

So a conic program over $K_{\exp}$ pays $\nu = 3$ per cone, and its dual over $K_{\exp}^*$ pays the same with the conjugate barrier.

::: check chk:scbr-cones
1. Check $\langle \phi'(x), x \rangle = -n$ for $\phi = -\sum_i \log x_i$.
2. Is $-\log(t^2 - \lVert x \rVert^2) + t$ logarithmically homogeneous? Is it a barrier?
3. In step 3 of the proof of @thm:scbr-conjugate, take $K = \mathbb{R}^2_+$, $s = (1, 0)$, $y = (0, 1)$ and $e = (1, 1)$. Compute $\phi(e + ty)$ and watch it tend to $-\infty$.
:::
