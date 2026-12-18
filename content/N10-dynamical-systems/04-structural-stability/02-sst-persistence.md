---
title: Persistence of hyperbolic fixed points
---

A fixed point of $f$ is a zero of $f(x) - x$. If the derivative $Df(p) - I$ of this function is invertible at the zero $p$, a small change of the function moves the zero a little and does not destroy it. This is the content of the implicit function theorem, and invertibility of $Df(p) - I$ means that $1$ is not an eigenvalue of $Df(p)$. A hyperbolic fixed point satisfies this, and it stays hyperbolic. This section proves both facts by a contraction, and then proves that a diffeomorphism of an interval with hyperbolic fixed points is structurally stable.

## Fixed points move continuously

Let $A$ be an $n \times n$ matrix with no eigenvalue on the unit circle. For $|z| = 1$ the matrix $A - zI$ is invertible, and $z \mapsto \lVert (A - zI)^{-1} \rVert$ is continuous on the circle, so
$$ m(A) = \min_{|z| = 1} \frac{1}{\lVert (A - zI)^{-1} \rVert} > 0 . $$ {#eq:sst-margin}
If $\lVert B - A \rVert < m(A)$ and $|z| = 1$, then $B - zI = (A - zI)\big( I + (A - zI)^{-1}(B - A) \big)$, and the second factor is invertible by the Neumann series, since $\lVert (A - zI)^{-1}(B - A) \rVert < 1$. So $B$ has no eigenvalue on the unit circle either. On the segment $A + t(B - A)$, $0 \le t \le 1$, no eigenvalue crosses the circle, and the eigenvalues move continuously with $t$, so $B$ has as many eigenvalues inside the circle as $A$.

::: theorem thm:sst-persistence (Persistence of a hyperbolic fixed point)
Let $f$ be a $C^1$ map from an open set $U \subseteq \mathbb{R}^n$ to $\mathbb{R}^n$ with a hyperbolic fixed point $p$, and let $A = Df(p)$ and $L = (A - I)^{-1}$. There are $r > 0$ and $\varepsilon > 0$ with the following property. Let $B$ be the closed ball of radius $r$ about $p$. Every $C^1$ map $g \colon U \to \mathbb{R}^n$ with $d_1(f, g) \le \varepsilon$ on $B$ has exactly one fixed point $p_g$ in $B$. It is hyperbolic, $Dg(p_g)$ has as many eigenvalues inside the unit circle as $A$, and
$$ \lVert p_g - p \rVert \le 2 \lVert L \rVert \, d_1(f, g) . $$ {#eq:sst-move}
:::

::: proof
The matrix $A - I$ is invertible, since $1$ is not an eigenvalue of $A$. Let $\eta = \min\big( 1/(4\lVert L \rVert), \, m(A)/3 \big)$. Choose $r$ with $B \subseteq U$ and $\lVert Df(x) - A \rVert \le \eta$ for $x \in B$, which is possible since $Df$ is continuous. Let $\varepsilon = \min\big( \eta, \, r/(2\lVert L \rVert) \big)$ and $\delta = d_1(f, g) \le \varepsilon$. A fixed point of $g$ is a fixed point of
$$ \Phi(x) = x - L\big( g(x) - x \big) , $$
since $L$ is invertible. Its derivative is $D\Phi(x) = I - L(Dg(x) - I) = L\big( (A - I) - (Dg(x) - I) \big) = L(A - Dg(x))$. For $x \in B$,
$$ \lVert A - Dg(x) \rVert \le \lVert A - Df(x) \rVert + \lVert Df(x) - Dg(x) \rVert \le \eta + \delta \le \frac{1}{2\lVert L \rVert} , $$
so $\lVert D\Phi(x) \rVert \le \frac12$. The ball is convex, so $\Phi$ has the Lipschitz constant $\frac12$ on $B$. Since $f(p) = p$, we have $\Phi(p) - p = -L(g(p) - f(p))$, of norm at most $\lVert L \rVert \delta$. So for $x \in B$,
$$ \lVert \Phi(x) - p \rVert \le \lVert \Phi(x) - \Phi(p) \rVert + \lVert \Phi(p) - p \rVert \le \frac r2 + \lVert L \rVert \varepsilon \le r , $$
and $\Phi$ maps the complete set $B$ into itself. By @thm:cmap-banach it has exactly one fixed point $p_g$ in $B$. The same estimate with $x = p_g$ gives $\lVert p_g - p \rVert \le \frac12 \lVert p_g - p \rVert + \lVert L \rVert \delta$, which is @eq:sst-move. Finally $\lVert Dg(p_g) - A \rVert \le \eta + \delta \le 2m(A)/3 < m(A)$, so by the remark before the theorem $Dg(p_g)$ is hyperbolic with as many eigenvalues inside the circle as $A$.
:::

In particular a sink stays a sink and a saddle stays a saddle with the same dimensions, and the fixed point depends continuously on $g$. The proof also gives an algorithm: iterate $\Phi$ from $p$. This is Newton's method with the derivative frozen at $p$, and it converges at the rate $\frac12$ or better.

For a family of maps the implicit function theorem says more. Let $f_\mu(x)$ be $C^1$ in $(\mu, x) \in \mathbb{R} \times U$, and let $p_0$ be a fixed point of $f_{\mu_0}$ such that $1$ is not an eigenvalue of $D_x f_{\mu_0}(p_0)$. Apply @thm:bder-implicit-function to $F(\mu, x) = f_\mu(x) - x$, whose derivative in $x$ is invertible at $(\mu_0, p_0)$. Near $\mu_0$ the fixed points of $f_\mu$ near $p_0$ form a $C^1$ curve $p(\mu)$, and differentiating $f_\mu(p(\mu)) = p(\mu)$ gives
$$ p'(\mu) = -\big( D_x f_\mu(p(\mu)) - I \big)^{-1} \, \partial_\mu f_\mu(p(\mu)) . $$ {#eq:sst-branch}
The formula fails where $D_x f_\mu - I$ is singular. There the fixed points can collide and disappear, as in the next example.

::: example ex:sst-fold-family (A family with two folds)
Let $f_\mu(x) = x + 0.2(\mu + x - x^3)$ on $\mathbb{R}$. Its fixed points are the solutions of $\mu = x^3 - x$, and $f_\mu'(x) = 1 + 0.2(1 - 3x^2)$. A fixed point with $|x| < \sqrt{11/3}$, that is with $|\mu| < 5.1$, is hyperbolic unless $x = \pm 1/\sqrt3$, where $\mu = \mp 2/(3\sqrt3) = \mp 0.385$. At $x = \pm\sqrt{11/3}$ the derivative is $-1$. For $|\mu| < 0.385$ there are three fixed points, the outer two attracting and the middle one repelling. For $|\mu| > 0.385$ there is one. Along each branch @eq:sst-branch gives $p'(\mu) = 1/(3p^2 - 1)$, which blows up at the folds (@exr:sst-persistence-family).
:::

@fig:sst-persistence draws the fixed points in the $(\mu, x)$-plane. Away from the two folds each fixed point is hyperbolic and moves smoothly with $\mu$, as @thm:sst-persistence says. At a fold an attracting and a repelling fixed point meet, and for $\mu$ beyond the fold both are gone. These are the saddle-node bifurcations of Chapter 5.

::: figure fig:sst-persistence {fig=n10-sst-persistence width=0.65}
The fixed points of $f_\mu(x) = x + 0.2(\mu + x - x^3)$ against $\mu$, that is the cubic $\mu = x^3 - x$: attracting (accent) and repelling (dashed). The program follows the branches in $\mu$ by the contraction of @thm:sst-persistence and checks that they lie on the cubic. They move continuously while they are hyperbolic, and collide at the two folds $\mu = \pm 0.385$ (open dots, with dashed verticals), where $f_\mu'(x) = 1$.
:::

The theorem applies to a hyperbolic periodic point $p$ of prime period $k$, which is a hyperbolic fixed point of $f^k$ (@def:hgr-hyperbolic-fixed-point). If $g$ is $C^1$ close to $f$ on a neighbourhood of the orbit of $p$, then $g^k$ is $C^1$ close to $f^k$ near $p$ (@exr:sst-periodic-persistence). So $g$ has a hyperbolic periodic point near $p$ whose period divides $k$. Its prime period is $k$ when $g$ is close enough, since the points of its orbit lie near the $k$ distinct points of the orbit of $p$.

## Diffeomorphisms of an interval

On an interval the dynamics of an increasing map is decided by its fixed points. Between two neighbouring fixed points every orbit moves in one direction, towards one of them. Two such maps with the same pattern of fixed points are conjugate.

::: lemma lem:sst-fundamental-domain (No fixed points inside)
Let $f$ be an increasing homeomorphism of $[a, b]$ and $g$ one of $[c, d]$, with $f(x) > x$ for $a < x < b$ and $g(y) > y$ for $c < y < d$. Then there is an increasing homeomorphism $h$ of $[a, b]$ onto $[c, d]$ with $h \circ f = g \circ h$. The same holds if $f(x) < x$ and $g(y) < y$ inside the intervals.
:::

::: proof
Fix $x_0$ in $(a, b)$ and let $x_k = f^k(x_0)$ for $k \in \mathbb{Z}$. The sequence is increasing. Its limit as $k \to \infty$ is a fixed point of $f$ in $(x_0, b]$, so it is $b$, and similarly $x_k \to a$ as $k \to -\infty$. So the intervals $I_k = [x_k, x_{k+1})$ cover $(a, b)$ without overlap. Do the same for $g$ with the points $y_k = g^k(y_0)$ for some $y_0$ in $(c, d)$; they tend to $d$ and to $c$. Let $h_0$ be any increasing homeomorphism of $[x_0, x_1]$ onto $[y_0, y_1]$, the linear one for example. Define
$$ h(x) = g^k\big( h_0( f^{-k}(x) ) \big) \quad \text{for } x \in I_k , \qquad h(a) = c , \quad h(b) = d . $$
On $I_k$, $h$ is an increasing homeomorphism onto $[y_k, y_{k+1})$, and the pieces fit: as $x$ increases to $x_{k+1}$ in $I_k$, $h(x) \to g^k(h_0(x_1)) = y_{k+1} = h(x_{k+1})$. So $h$ is an increasing bijection of $[a, b]$ onto $[c, d]$, hence a homeomorphism. For $x \in I_k$ we have $f(x) \in I_{k+1}$, and
$$ h(f(x)) = g^{k+1}\big( h_0( f^{-k-1}(f(x)) ) \big) = g\big( g^k( h_0( f^{-k}(x) ) ) \big) = g(h(x)) . $$
The second case is the first for $f^{-1}$ and $g^{-1}$.
:::

The proof shows how much freedom a conjugacy has: $h_0$ on the fundamental domain $[x_0, f(x_0)]$ is arbitrary. In particular the conjugacy need not be smooth even when $f$ and $g$ are, since $h$ has no reason to be differentiable at $a$ and $b$.

::: theorem thm:sst-interval (Stable diffeomorphisms of an interval)
Let $f$ be an increasing $C^1$ diffeomorphism of $[0, 1]$ all of whose fixed points are hyperbolic, that is, $f'(p) \ne 1$ at every fixed point $p$. Then $f$ is structurally stable.
:::

::: proof
The endpoints $0$ and $1$ are fixed. A hyperbolic fixed point is isolated, so by compactness there are finitely many, $0 = p_0 < p_1 < \cdots < p_m = 1$. On each $(p_{i-1}, p_i)$ the function $f(x) - x$ has no zero, so it has a constant sign $s_i$. Since $f'(p_i) \ne 1$, the function $f(x) - x$ changes sign at each interior $p_i$, so the signs alternate.

Choose $r > 0$ less than half the gaps between the $p_i$, with $|f'(x) - 1| \ge c_1 > 0$ on each $J_i = [p_i - r, p_i + r] \cap [0, 1]$. Off the union of the $J_i$, $|f(x) - x| \ge c_2 > 0$ by compactness. Let $g$ be an increasing diffeomorphism of $[0, 1]$ with $d_1(f, g) < \varepsilon = \min(c_1, c_2, c_1 r)$. Every $C^1$ map $g$ with $d_1(f, g) < \min_{[0, 1]} f'$ has $g' > 0$, so near $f$ the condition that $g$ is increasing holds by itself. Then $g(x) - x$ has no zero off the $J_i$, with the same sign as $f(x) - x$. On $J_i$ its derivative $g' - 1$ has the sign of $f' - 1$ and no zero, so $g(x) - x$ is strictly monotone and has at most one zero there. At the endpoints of $J_i$ inside $(0, 1)$, $|f(x) - x| \ge c_1 r \ge \varepsilon > |g(x) - f(x)|$, so $g(x) - x$ has the sign of $f(x) - x$ there, which changes across $J_i$. So $g$ has exactly one fixed point $q_i$ in each $J_i$, with $q_0 = 0$ and $q_m = 1$, and $g(x) - x$ has the sign $s_i$ on $(q_{i-1}, q_i)$.

By @lem:sst-fundamental-domain, applied to $f$ on $[p_{i-1}, p_i]$ and $g$ on $[q_{i-1}, q_i]$, there is an increasing homeomorphism $h_i$ of $[p_{i-1}, p_i]$ onto $[q_{i-1}, q_i]$ with $h_i \circ f = g \circ h_i$. The maps $h_i$ agree at the common endpoints, since each sends $p_i$ to $q_i$. Together they form a homeomorphism $h$ of $[0, 1]$ with $h \circ f = g \circ h$.
:::

The condition cannot be dropped. Near a fixed point with $f'(p) = 1$, a small change of $f$ can create fixed points or destroy them (@exr:sst-cubic, @exr:sst-linear-line). This is the one-dimensional case of the Morse-Smale systems of @sec:sst-morse-smale.

::: check chk:sst-persistence
1. For $f(x) = 2x$ and $g(x) = 2x + \delta \cos x$, estimate the fixed point of $g$ near $0$ by @eq:sst-move, and compare it with one step of the iteration of $\Phi$ from $0$.
2. In @ex:sst-fold-family, how many fixed points does $f_{0.2}$ have, and which of them attract?
3. Why does the proof of @thm:sst-interval need $\varepsilon \le c_1 r$ and not only $\varepsilon \le c_1$?
:::
