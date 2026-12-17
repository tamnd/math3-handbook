---
title: The Hartman-Grobman theorem for maps
---

Near a saddle the orbits of a map bend away from those of its linear part, as in @fig:hgr-opening, but the pattern stays the same. This section proves that a homeomorphism carries one pattern to the other. The proof follows Pugh's short argument [@pugh1969]. It works with maps defined on all of $\mathbb{R}^n$ that differ from a linear map by a small bounded term, and it finds the conjugacy as the fixed point of a contraction.

::: theorem thm:hgr-hartman-grobman (Hartman-Grobman theorem for maps)
Let $f$ be a $C^1$ map from an open set of $\mathbb{R}^n$ to $\mathbb{R}^n$ with a hyperbolic fixed point $p$, and let $A = Df(p)$. There are open neighbourhoods $U$ of $p$ and $V$ of $0$ and a homeomorphism $h \colon U \to V$ with $h(p) = 0$ and
$$ h(f(x)) = A \, h(x) \qquad \text{for all } x \in U \text{ with } f(x) \in U . $$ {#eq:hgr-conjugacy}
:::

The proof has four steps. First, cut $f$ off so that it becomes a small perturbation of $A$ on all of $\mathbb{R}^n$. Second, write $h = I + u$ and turn @eq:hgr-conjugacy into a fixed point equation for $u$ in a Banach space. Third, solve it by a contraction. Fourth, show by the uniqueness of the solution that $h$ is a homeomorphism.

## Step 1: the cut-off

We move $p$ to $0$ and write $f(x) = Ax + F(x)$ with $F(0) = 0$ and $DF(0) = 0$. Fix the function $\chi$ on $[0, \infty)$ with $\chi(s) = 1$ for $s \le 1$, $\chi(s) = 0$ for $s \ge 2$ and $\chi(s) = 1 - 3(s - 1)^2 + 2(s - 1)^3$ in between. It is $C^1$, and $|\chi'| \le \frac32$.

::: proposition prop:hgr-cutoff (The cut-off)
For every $\delta > 0$ there is an $r > 0$ with the following property. Let $\tilde F(x) = \chi(\lVert x \rVert_2 / r) F(x)$, extended by $0$ outside the ball of radius $2r$. Then $\tilde F = F$ on the ball of radius $r$, $\tilde F(0) = 0$, and $\tilde F$ is bounded with the Lipschitz constant $\delta$ on $\mathbb{R}^n$.
:::

::: proof
We use the Euclidean norm $\lVert \cdot \rVert_2$ here. Let $\eta(r) = \sup \{ \lVert DF(x) \rVert : \lVert x \rVert_2 \le 2r \}$, which tends to $0$ as $r \to 0$ since $DF$ is continuous and $DF(0) = 0$. On the ball of radius $2r$ the mean value inequality gives $\lVert F(x) \rVert_2 \le \eta(r) \lVert x \rVert_2 \le 2r \, \eta(r)$. By the product rule, for $0 < \lVert x \rVert_2 < 2r$,
$$ \lVert D\tilde F(x) \rVert \le \frac{|\chi'|}{r} \lVert F(x) \rVert_2 + \chi \, \lVert DF(x) \rVert \le \frac{3}{2r} \cdot 2r \, \eta(r) + \eta(r) = 4 \eta(r) , $$
and $D\tilde F = 0$ outside. So $\tilde F$ is $C^1$ with $\lVert D\tilde F \rVert \le 4 \eta(r)$ everywhere, and the mean value inequality gives the Lipschitz constant $4 \eta(r)$. Choose $r$ with $4 \eta(r) \le \delta$. The bound $\lVert \tilde F \rVert_2 \le 2r \eta(r)$ holds everywhere.
:::

The map $\tilde f = A + \tilde F$ agrees with $f$ near $0$ and with $A$ far away (@fig:hgr-cutoff). A different norm changes the Lipschitz constant by at most a fixed factor, so we may ask for the Lipschitz constant $\delta$ in the adapted norm of $A$.

::: figure fig:hgr-cutoff {fig=n10-hgr-cutoff panels=2 width=1.0}
(a) The cut-off function $\chi$. (b) The second coordinate of $f(x, 0) = (x/2, x^2)$ for the map $f(x, y) = (x/2, 2y + x^2)$, and of its cut-off $\tilde f$ with $r = 0.5$, which agrees with $f$ for $|x| \le 0.5$ and with the linear part for $|x| \ge 1$.
:::

## Step 2: the equation for the conjugacy

From now on $A$ is hyperbolic, $\lVert \cdot \rVert$ is an adapted norm with the constant $\lambda < 1$ of @thm:hgr-adapted-norm, and $x_s$ and $x_u$ are the parts of $x$ in $E^s$ and $E^u$. Let $C_b$ be the space of bounded continuous maps $u \colon \mathbb{R}^n \to \mathbb{R}^n$ with the norm $\lVert u \rVert_\infty = \sup_x \lVert u(x) \rVert$. It is a Banach space by @thm:nsp-ck-banach, applied to each coordinate.

::: lemma lem:hgr-perturbation-homeomorphism (Small perturbations are homeomorphisms)
Let $F \colon \mathbb{R}^n \to \mathbb{R}^n$ have the Lipschitz constant $\delta$ with $\delta \lVert A^{-1} \rVert < 1$. Then $f = A + F$ is a homeomorphism of $\mathbb{R}^n$.
:::

::: proof
The equation $f(x) = z$ says $x = A^{-1}(z - F(x))$. The right side is a contraction in $x$ with the constant $\lVert A^{-1} \rVert \delta < 1$, so by @thm:cmap-banach it has exactly one solution $x = f^{-1}(z)$. If $x = f^{-1}(z)$ and $x' = f^{-1}(z')$, then $\lVert x - x' \rVert \le \lVert A^{-1} \rVert (\lVert z - z' \rVert + \delta \lVert x - x' \rVert)$, so $f^{-1}$ is Lipschitz with the constant $\lVert A^{-1} \rVert / (1 - \lVert A^{-1} \rVert \delta)$.
:::

The heart of the proof is a statement about two perturbations of $A$ at once.

::: lemma lem:hgr-unique (Conjugacies of perturbations)
There is a $\delta_0 > 0$ with the following property. Let $F$ and $G$ be bounded continuous maps of $\mathbb{R}^n$ with the Lipschitz constant $\delta \le \delta_0$ in the adapted norm, and let $f = A + F$ and $g = A + G$. Then there is exactly one $u \in C_b$ such that $h = I + u$ satisfies
$$ h \circ f = g \circ h . $$ {#eq:hgr-two-maps}
:::

::: proof
Take $\delta_0 > 0$ with $\delta_0 \lVert A^{-1} \rVert < 1$ and $\lambda + \delta_0 < 1$. By @lem:hgr-perturbation-homeomorphism, $f$ is a homeomorphism. With $h = I + u$, the two sides of @eq:hgr-two-maps are $Ax + F(x) + u(f(x))$ and $Ax + Au(x) + G(x + u(x))$, so the equation says
$$ A \, u(x) = u(f(x)) + F(x) - G(x + u(x)) . $$
Write $\Phi(u)(x) = F(x) - G(x + u(x))$, a bounded continuous map, and split the equation into its parts in $E^s$ and $E^u$. On $E^u$ we apply $A^{-1}$; on $E^s$ we replace $x$ by $f^{-1}(x)$. The equation becomes $u = T(u)$ with
$$ T(u)_s = A \, u_s \circ f^{-1} - \Phi(u)_s \circ f^{-1}, \qquad T(u)_u = A^{-1} \big( u_u \circ f + \Phi(u)_u \big) . $$ {#eq:hgr-operator}
Both parts are bounded and continuous, so $T$ maps $C_b$ to itself. For $u, v \in C_b$, $\lVert \Phi(u)(x) - \Phi(v)(x) \rVert \le \delta \lVert u(x) - v(x) \rVert$, and the projections have norm at most $1$. So @eq:hgr-adapted gives
$$ \lVert T(u)_s - T(v)_s \rVert_\infty \le (\lambda + \delta) \lVert u - v \rVert_\infty , \qquad \lVert T(u)_u - T(v)_u \rVert_\infty \le \lambda (1 + \delta) \lVert u - v \rVert_\infty . $$
Both constants are less than $1$. So $T$ is a contraction of $C_b$, and @thm:cmap-banach gives exactly one fixed point.
:::

## Step 3: the conjugacy is a homeomorphism

::: proof (of @thm:hgr-hartman-grobman)
Let $\delta \le \delta_0$, and let $\tilde f = A + \tilde F$ be the cut-off of @prop:hgr-cutoff, with $\tilde f = f$ on a ball $W$ about $0$. By @lem:hgr-unique with $(F, G) = (\tilde F, 0)$ there is an $h_1 = I + u_1$ with $h_1 \circ \tilde f = A \circ h_1$. With $(F, G) = (0, \tilde F)$ there is an $h_2 = I + u_2$ with $h_2 \circ A = \tilde f \circ h_2$. Then
$$ (h_1 \circ h_2) \circ A = h_1 \circ \tilde f \circ h_2 = A \circ (h_1 \circ h_2) , $$
and $h_1 \circ h_2 = I + u_2 + u_1 \circ h_2$ is the identity plus a bounded continuous map. The identity also solves this equation, so the uniqueness in @lem:hgr-unique with $F = G = 0$ gives $h_1 \circ h_2 = I$. In the same way $h_2 \circ h_1 \circ \tilde f = h_2 \circ A \circ h_1 = \tilde f \circ h_2 \circ h_1$, and the uniqueness with $F = G = \tilde F$ gives $h_2 \circ h_1 = I$. So $h = h_1$ is a homeomorphism of $\mathbb{R}^n$ with the inverse $h_2$.

The point $h(0)$ satisfies $A h(0) = h(\tilde f(0)) = h(0)$, and $A$ has no eigenvalue $1$, so $h(0) = 0$. Let $U = W$ and $V = h(W)$. For $x \in U$ we have $f(x) = \tilde f(x)$, so $h(f(x)) = A h(x)$.
:::

The theorem says that near a hyperbolic fixed point the map is a copy of its linear part, seen through a continuous change of coordinates. So the orbits of $f$ near $p$ do what @prop:hgr-splitting says about those of $A$. The points whose orbits stay near $p$ and tend to it form the image $h^{-1}(E^s \cap V)$, a topological manifold of the dimension of $E^s$. Chapter 3 shows that it is smooth.

## Computing the conjugacy

For $G = 0$ the equation is linear in $u$: $\Phi(u) = F$ does not depend on $u$. The iterates $T^k(0)$ are the partial sums of two series. Unwinding @eq:hgr-operator gives
$$ u_u(x) = \sum_{k \ge 0} A^{-(k+1)} F_u\big(f^k(x)\big), \qquad u_s(x) = -\sum_{k \ge 1} A^{k-1} F_s\big(f^{-k}(x)\big) . $$ {#eq:hgr-series}
The unstable part of $h$ is computed along the forward orbit of $x$, and the stable part along its backward orbit, each with geometric weights.

::: algorithm alg:hgr-conjugacy (The conjugacy of a planar saddle)
1. input: multipliers $|\lambda_s| < 1 < |\lambda_u|$, a bounded map $F$ with a small Lipschitz constant, so that $f(z) = (\lambda_s z_0, \lambda_u z_1) + F(z)$; a point $z$; a number $n$ of terms
2. $u_1 \leftarrow 0$, $w \leftarrow z$, $q \leftarrow 1/\lambda_u$; repeat $n$ times: $u_1 \leftarrow u_1 + q F_1(w)$, $w \leftarrow f(w)$, $q \leftarrow q / \lambda_u$
3. $u_0 \leftarrow 0$, $w \leftarrow z$, $q \leftarrow 1$; repeat $n$ times: $w \leftarrow f^{-1}(w)$, found by the iteration $w \leftarrow A^{-1}(z' - F(w))$ of @lem:hgr-perturbation-homeomorphism; $u_0 \leftarrow u_0 - q F_0(w)$, $q \leftarrow q \lambda_s$
4. return $h(z) = (z_0 + u_0, z_1 + u_1)$, with the error of $h(f(z)) = A h(z)$ as a check
:::

```go file=examples/N10/linearize/linearize.go region=conjugacy
var u0, u1 float64
w, q := z, 1/m.Lu
for k := 0; k < n; k++ { // forward orbit: unstable part
    u1 += m.F(w)[1] * q
    w, q = m.Map(w), q/m.Lu
}
w, p := z, 1.0
for k := 1; k <= n; k++ { // backward orbit: stable part
    w = m.Inverse(w)
    u0 -= p * m.F(w)[0]
    p *= m.Ls
}
return Vec{z[0] + u0, z[1] + u1}
```

The truncation errors are of the order $|\lambda_u|^{-n}$ and $|\lambda_s|^n$. For the map $f(x, y) = (x/2, 2y + x^2)$ the series can be summed by hand. Only the second component of $F$ is nonzero, and $f^k(x, y)$ has the first component $x/2^k$, so
$$ u_u(x, y) = \sum_{k \ge 0} \frac{(x/2^k)^2}{2^{k+1}} = \frac{x^2}{2} \sum_{k \ge 0} 8^{-k} = \frac{4x^2}{7} , $$
and $h(x, y) = (x, y + \frac47 x^2)$. Indeed $h(f(x, y)) = (x/2, 2y + x^2 + \frac17 x^2) = (x/2, 2(y + \frac47 x^2))$. The function $F$ is not bounded here, but the series still converges, and the package `linearize` checks this case to $10^{-12}$. @fig:hgr-conjugacy-grid shows the conjugacy of a saddle with a bounded perturbation.

::: figure fig:hgr-conjugacy-grid {fig=n10-hgr-conjugacy-grid panels=2 width=1.0}
The conjugacy of @alg:hgr-conjugacy for $f(x, y) = (x/2, 3y) + 0.2 \, \chi(\lVert z \rVert_2) (y^2, x^2)$. (a) A square grid. (b) Its image under $h$. A line bends where the orbits of its points pass through the disc of radius $2$ (dashed), outside which $f$ is linear. The error of $h(f(z)) = A h(z)$ on the grid is below $10^{-12}$.
:::

::: check chk:hgr-theorem
1. In @lem:hgr-unique, why must $f$ be a homeomorphism for $T$ to be defined?
2. For $f(x, y) = (x/2 + y^2, 2y)$, sum the series @eq:hgr-series to find $h$.
3. Let $A = \operatorname{diag}(\frac12, 2)$ and $F = 0$. What are the solutions $h = I + u$ with $u \in C_b$ of $h \circ A = A \circ h$?
:::
