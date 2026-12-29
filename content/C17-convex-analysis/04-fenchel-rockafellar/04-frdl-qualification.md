---
title: Qualification conditions
---

In the plane let $f = \iota_M$ and $g = \iota_N$ with $M = \{ x_2 = 0 \}$ and $N = \{ x_1 = x_2 \}$. Neither function is continuous at a point of the other domain, so @thm:frdl-fenchel-rockafellar does not apply. Yet the dual problem has a solution. For $z = (1, 0)$, $(f + g)^*(z) = \sigma_{\{0\}}(z) = 0$. Here $f^* = \iota_{M^\perp}$ and $g^* = \iota_{N^\perp}$, and $z = (0, 1) + (1, -1)$ with the parts in $M^\perp$ and $N^\perp$. So $f^*(y) + g^*(z - y) = 0$ for $y = (0, 1)$. The reason is that $\operatorname{dom} f - \operatorname{dom} g = M + N$ is the plane. This section makes a theorem of this on Banach spaces. Its tool is the Robinson-Ursescu theorem, an open mapping theorem for convex set valued maps.

## The Robinson-Ursescu theorem

A set valued map $\Phi$ from $X$ to $Y$ gives each $x \in X$ a set $\Phi(x) \subseteq Y$. Its graph is $\{ (x, y) : y \in \Phi(x) \}$, and its range is $\Phi(X) = \bigcup_x \Phi(x)$. For $S \subseteq X$ put $\Phi(S) = \bigcup_{x \in S} \Phi(x)$. The open ball of radius $\delta$ around $x$ is $B(x, \delta)$, and $B_Y$ is the open unit ball of $Y$.

::: theorem thm:frdl-robinson-ursescu (Robinson-Ursescu theorem) {lean="none: Mathlib has no set valued maps with convex graphs"}
Let $X$ and $Y$ be Banach spaces, and let $\Phi$ be a set valued map from $X$ to $Y$ with a closed convex graph. Let $y_0$ lie in the core (@def:csep-core) of the range $\Phi(X)$, and let $y_0 \in \Phi(x_0)$. Then $y_0$ is an interior point of $\Phi(B(x_0, \delta))$ for every $\delta > 0$. In particular $y_0$ is an interior point of $\Phi(X)$.
:::

This is the **Robinson-Ursescu theorem** [@ursescu1975; @robinson1976]. The plan of the proof: $\Phi$ of a ball is convex and absorbing, so its closure is a neighbourhood of $y_0$ by @thm:csep-core. Halving steps then remove the closure, and the closed graph keeps the limit.

::: proof
Replace the graph $G$ by $G - (x_0, y_0)$, and then $\Phi(x)$ by $\Phi(\delta x)$. The new graph is again closed and convex, so we may take $x_0 = 0$, $y_0 = 0$ and $\delta = 1$. Let $B$ be the open unit ball of $X$.

Step 1: scaling. If $y \in \Phi(x)$ and $0 \le s \le 1$, then $(s x, s y) = s (x, y) + (1 - s)(0, 0) \in G$. So $s \, \Phi(S) \subseteq \Phi(s S)$ for every $S \subseteq X$.

Step 2: $\Phi(B)$ is convex and absorbing. It is the image of the convex set $G \cap (B \times Y)$ under $(x, y) \mapsto y$, so it is convex. Let $y \in Y$. Since $0 \in \operatorname{core} \Phi(X)$, there are $t > 0$ and $x_1$ with $t y \in \Phi(x_1)$. Take $s \in (0, 1]$ with $s \lVert x_1 \rVert < 1$. By step 1, $s t y \in \Phi(s x_1) \subseteq \Phi(B)$. Since $\Phi(B)$ is convex and contains $0$, it contains $\tau y$ for $0 \le \tau \le st$. So $0 \in \operatorname{core} \Phi(B)$.

Step 3: the closure. The set $C = \overline{\Phi(B)}$ is closed and convex, and $0 \in \operatorname{core} C$. Since $Y$ is complete, @thm:csep-core gives $0 \in \operatorname{int} C$: there is an $r > 0$ with $r B_Y \subseteq \overline{\Phi(B)}$. So each $w$ with $\lVert w \rVert < r$ has a $y' \in \Phi(x')$ with $\lVert x' \rVert < 1$ and $\lVert w - y' \rVert < r/2$.

Step 4: the series. Let $\lVert y \rVert < r/2$ and $w_0 = 2y$. By step 3 choose in turn $y_{k+1} \in \Phi(x_{k+1})$ with $\lVert x_{k+1} \rVert < 1$ and $\lVert w_k - y_{k+1} \rVert < r/2$, and put $w_{k+1} = 2 (w_k - y_{k+1})$, so that $\lVert w_{k+1} \rVert < r$. Induction gives
$$ y = \sum_{k=1}^{n} 2^{-k} y_k + 2^{-n-1} w_n \qquad (n \ge 1) . $$
Since $\lVert w_n \rVert < r$, the series $\sum_k 2^{-k} y_k$ converges to $y$. Since $X$ is complete, $x = \sum_k 2^{-k} x_k$ converges, and $\lVert x \rVert \le \sum_k 2^{-k} \lVert x_k \rVert < 1$.

Step 5: the limit is in the graph. Let $s_n = \sum_{k=1}^n 2^{-k} = 1 - 2^{-n}$. The point $s_n^{-1} \sum_{k=1}^n 2^{-k} (x_k, y_k)$ is a convex combination of points of $G$, so it lies in $G$. As $n \to \infty$ it tends to $(x, y)$, and $G$ is closed. So $y \in \Phi(x)$ with $x \in B$. Hence $\frac{r}{2} B_Y \subseteq \Phi(B)$, and $0$ is an interior point of $\Phi(B)$.
:::

Step 3 uses the completeness of $Y$, through Baire, and step 4 that of $X$. For the graph of a bounded linear map onto $Y$ the theorem is the open mapping theorem (@thm:omap-open-mapping); see @exr:frdl-open-mapping.

A small case shows the role of the core. Let $\Phi(x) = [x^2, \infty)$ on $X = Y = \mathbb{R}$. The graph is the epigraph of $x^2$, and $\Phi(X) = [0, \infty)$. The core point $y_0 = 1$ is interior to $\Phi(B(0, \delta)) = [0, \infty)$. The point $0 \in \Phi(0)$ is not in the core, and it is not interior to $\Phi(X)$.

## The Attouch-Brezis theorem

For a set $S$ write $\operatorname{cone} S = \bigcup_{\lambda > 0} \lambda S$. The [[infimal-convolution|infimal convolution]] $f^* \mathbin{\square} g^*$ is exact at $z$ if the infimum in $(f^* \mathbin{\square} g^*)(z) = \inf_y \big( f^*(y) + g^*(z - y) \big)$ is attained, possibly with the value $+\infty$.

::: theorem thm:frdl-attouch-brezis (Attouch-Brezis theorem) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $X$ be a Banach space and $f, g \in \Gamma_0(X)$. Suppose that
$$ V = \operatorname{cone} (\operatorname{dom} f - \operatorname{dom} g) $$ {#eq:frdl-attouch-brezis}
is a closed linear subspace of $X$. Then
$$ \inf_{x \in X} \big( f(x) + g(x) \big) = \max_{y \in X^*} \big( -f^*(y) - g^*(-y) \big) , $$
and for every $z \in X^*$ we have $(f + g)^*(z) = (f^* \mathbin{\square} g^*)(z)$, with the infimum attained.
:::

The hypothesis on @eq:frdl-attouch-brezis is the **Attouch-Brezis condition** [@attouchbrezis1986]. For $V = X$ it says $0 \in \operatorname{core} (\operatorname{dom} f - \operatorname{dom} g)$. If $g$ is continuous at a point of $\operatorname{dom} f$, then $V = X$. So for $A = I$ and functions in $\Gamma_0$ the theorem contains @thm:frdl-fenchel-rockafellar on a Banach space.

The plan of the proof: Robinson-Ursescu, for a map built from the two epigraphs, bounds the value function above on a ball of $V$. Then @thm:frdl-stability gives a subgradient on $V$, and Hahn-Banach extends it to $X$.

::: proof
Let $S = \operatorname{dom} f - \operatorname{dom} g$, a nonempty convex subset of $V$.

Step 1: $0 \in S$. For $s \in S$, $-s \in V$ gives $\lambda > 0$ and $s' \in S$ with $-s = \lambda s'$, and $0 = \frac{1}{1 + \lambda} s + \frac{\lambda}{1 + \lambda} s' \in S$. So some $x_0$ lies in $\operatorname{dom} f \cap \operatorname{dom} g$. Also $0$ is in the core of $S$ in $V$: each $u \in V$ is $\lambda s$ with $s \in S$, so $t u \in S$ for $0 \le t \le 1/\lambda$.

Step 2: a bound on $V$. On the Banach space $E = X \times \mathbb{R} \times X \times \mathbb{R}$, with the norm $\lVert x \rVert + \lvert a \rvert + \lVert w \rVert + \lvert b \rvert$, define the set valued map into $V$
$$ \Phi(x, a, w, b) = \{ x - w \} \ \text{if } (x, a) \in \operatorname{epi} f \text{ and } (w, b) \in \operatorname{epi} g , \qquad \Phi(x, a, w, b) = \emptyset \ \text{otherwise} . $$
Here $V$ is a Banach space, being closed. The graph of $\Phi$ is convex, and closed since the epigraphs are (@prop:lcvf-closure). The range is $S$, and $0 \in \Phi(x_0, f(x_0), x_0, g(x_0))$. By step 1 and @thm:frdl-robinson-ursescu with $\delta = 1$ there is a $\rho > 0$ with this property: each $u \in V$ with $\lVert u \rVert < \rho$ is $x - w$ with $f(x) \le a < f(x_0) + 1$ and $g(w) \le b < g(x_0) + 1$.

Step 3: the dual solution. Let $v(u) = \inf_x \big( f(x) + g(x - u) \big)$ on $X$, the value function of $F(x, u) = f(x) + g(x - u)$. For $u$ as in step 2, $x - u = w$, so $v(u) \le f(x) + g(w) < f(x_0) + g(x_0) + 2$. Also $v = +\infty$ off $S$, so off $V$. Let $p = v(0)$. If $p = -\infty$, weak duality gives the value $-\infty$ at every $y$. Let $p$ be finite. Apply part 2 of @thm:frdl-stability to the restriction of $F$ to $X \times V$, with $U = V$ and $Y = V^*$. It gives $\tilde y \in V^*$ with $v(u) \ge p + \langle u, \tilde y \rangle$ for all $u \in V$. By the Hahn-Banach theorem (@thm:hahn-dominated, with the bound $\lVert \tilde y \rVert \lVert \cdot \rVert$) $\tilde y$ extends to some $y \in X^*$. Then $v(u) \ge p + \langle u, y \rangle$ on $V$, and off $V$ where $v = +\infty$, so $y \in \partial v(0)$ in $X$. By part 1 of @thm:frdl-stability, with $U = X$, and by the proof of @thm:frdl-fenchel-rockafellar with $A = I$, we get $-f^*(y) - g^*(-y) = p$.

Step 4: the sum formula. Let $z \in X^*$, and let $f_z(x) = f(x) - \langle x, z \rangle$. Then $f_z \in \Gamma_0(X)$, $\operatorname{dom} f_z = \operatorname{dom} f$, and $f_z^*(y) = f^*(y + z)$. Step 3 for $f_z$ and $g$ gives
$$ -(f + g)^*(z) = \inf_x \big( f_z(x) + g(x) \big) = \max_y \big( -f^*(y + z) - g^*(-y) \big) . $$
With $y' = y + z$ the right side is $-\min_{y'} \big( f^*(y') + g^*(z - y') \big)$.
:::

So some $y$ gives $(f + g)^*(z) = f^*(y) + g^*(z - y)$; when $(f + g)^*(z) = +\infty$, every $y$ does. Without a condition, @cor:lcvf-sum-conjugate gives only $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$.

## When the subspace is not closed

The closedness of $V$ cannot be dropped. In $\ell^2$ let
$$ M = \{ x : x_{2n} = 0 \text{ for all } n \} , \qquad N = \{ x : x_{2n} = 2^{-n} x_{2n-1} \text{ for all } n \} , $$
two closed subspaces, $f = \iota_M$ and $g = \iota_N$. Then $M \cap N = \{0\}$ and $(f + g)^* = 0$. The annihilators are $M^\perp = \{ z : z_{2n-1} = 0 \}$ and $N^\perp = \{ z : z_{2n-1} = -2^{-n} z_{2n} \}$, so $f^* \mathbin{\square} g^* = \iota_{M^\perp + N^\perp}$. Let $z_{2n-1} = 2^{-n}$ and $z_{2n} = 0$. If $z = a + b$ with $a \in M^\perp$ and $b \in N^\perp$, then $b_{2n-1} = 2^{-n}$ and $b_{2n} = -1$ for all $n$, which is not in $\ell^2$. So $(f + g)^*(z) = 0 < +\infty = (f^* \mathbin{\square} g^*)(z)$. Here $V = M + N$ is dense, as $M^\perp \cap N^\perp = \{0\}$, but not closed: the point with $x_{2n} = 1/n$ and $x_{2n-1} = 0$ would need the odd entries $2^n / n$ in $N$. The closure of $f^* \mathbin{\square} g^*$, the indicator of a dense set, is $0$, as @cor:lcvf-sum-conjugate requires.

## In finite dimension

On $\mathbb{R}^n$ closedness can be dropped, and the condition is on relative interiors (@def:cvxs-relative-interior). For a polyhedral function, one with a polyhedron (@def:cvxs-polyhedron) as epigraph, the domain itself is enough.

::: proposition prop:frdl-relative-interior (Relative interiors and polyhedral functions) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f, g \colon \mathbb{R}^n \to (-\infty, +\infty]$ be proper and convex. Suppose that one of these holds:

1. $\operatorname{ri} \operatorname{dom} f \cap \operatorname{ri} \operatorname{dom} g \ne \emptyset$;
2. $g$ is polyhedral, and $\operatorname{ri} \operatorname{dom} f \cap \operatorname{dom} g \ne \emptyset$.

Then $\inf (f + g) = \max_y \big( -f^*(y) - g^*(-y) \big)$.
:::

::: proof
Part 1. Take $x_0 \in \operatorname{ri} \operatorname{dom} f \cap \operatorname{ri} \operatorname{dom} g$, and translate so that $x_0$ moves to $0$. This adds $-\langle x_0, y \rangle$ to $f^*(y)$ and $\langle x_0, y \rangle$ to $g^*(-y)$, so their sum does not change. Then $L_f = \operatorname{aff} \operatorname{dom} f$ and $L_g = \operatorname{aff} \operatorname{dom} g$ are linear subspaces. Choose a basis $e_1, \dots, e_k$ of $L_f$ with the points $\pm e_i$ in $\operatorname{dom} f$. The convex hull of $0$ and these points contains $B(0, \rho) \cap L_f$ for some $\rho > 0$. By convexity $f$ is on the hull at most its largest value at $0$ and the points $\pm e_i$. Do the same for $g$, so that $f \le K$ on $B(0, \rho) \cap L_f$ and $g \le K$ on $B(0, \rho) \cap L_g$. The linear map $(a, b) \mapsto a - b$ from $L_f \times L_g$ onto $V = L_f + L_g$ has a linear right inverse $R$, with $\lVert R u \rVert \le c \lVert u \rVert$. For $u \in V$ with $c \lVert u \rVert < \rho$ write $R u = (a, b)$. Then $u = a - b$ and $v(u) \le f(a) + g(a - u) = f(a) + g(b) \le 2K$. Also $v = +\infty$ off $\operatorname{dom} f - \operatorname{dom} g \subseteq V$. Now step 3 of the proof of @thm:frdl-attouch-brezis applies word for word. The extension of $\tilde y$ from $V$ to $\mathbb{R}^n$ is $\tilde y \circ P$, with $P$ the orthogonal projection onto $V$.

Part 2. First take $h \colon \mathbb{R}^m \to (-\infty, +\infty]$ proper and convex, and a polyhedron $Q = \{ z : M z \le c \}$ with $\operatorname{ri} \operatorname{dom} h \cap Q \ne \emptyset$. We show that $\inf_Q h = \max_w \big( -h^*(w) - \sigma_Q(-w) \big)$, where $\sigma_Q$ is the conjugate of $\iota_Q$. Then $p = \inf_Q h < +\infty$; let $p$ be finite, since $p = -\infty$ is trivial. Write $L = \operatorname{aff} \operatorname{dom} h = \{ z : E z = e \}$, and let $Q_1 = Q \cap L$, a polyhedron with $\inf_{Q_1} h = p$.

Take $z_0 \in \operatorname{ri} \operatorname{dom} h \cap Q$ and $z_1 \in \operatorname{ri} Q_1$, which exists by @sec:cvxs-hulls. For small $t > 0$ the point $z_t = (1 - t) z_0 + t z_1$ lies in $L$ and near $z_0$, so in $\operatorname{ri} \operatorname{dom} h$. By the segment principle (@lem:cvxs-segment) in $\operatorname{aff} Q_1$, it lies in $\operatorname{ri} Q_1$. Part 1 for $h$ and $\iota_{Q_1}$ gives $w$ with $-h^*(w) - \sigma_{Q_1}(-w) = p$. Both terms are finite.

Now $\sigma_{Q_1}(-w) = s$ is the finite value of the linear program of maximizing $\langle -w, z \rangle$ subject to $M z \le c$ and $E z = e$. Write it in standard form with $z = z^+ - z^-$ and a slack vector. Then @thm:lpsx-duality gives $\lambda \ge 0$ and $\mu$ with $M^{\mathsf T} \lambda + E^{\mathsf T} \mu = -w$ and $\langle c, \lambda \rangle + \langle e, \mu \rangle = s$. Put $w' = w + E^{\mathsf T} \mu$. Since $E z = e$ on $\operatorname{dom} h$, we get $h^*(w') = h^*(w) + \langle e, \mu \rangle$. For $M z \le c$, $\langle z, -w' \rangle = \langle M z, \lambda \rangle \le \langle c, \lambda \rangle$, so $\sigma_Q(-w') \le \langle c, \lambda \rangle$. Hence
$$ -h^*(w') - \sigma_Q(-w') \ge -h^*(w) - \langle e, \mu \rangle - \langle c, \lambda \rangle = -h^*(w) - s = p , $$
and weak duality makes this an equality.

Now let $h(x, t) = f(x) + t$ on $\mathbb{R}^n \times \mathbb{R}$ and $Q = \operatorname{epi} g$. Then $\operatorname{ri} \operatorname{dom} h = \operatorname{ri} \operatorname{dom} f \times \mathbb{R}$ meets $Q$, and $\inf_Q h = \inf (f + g)$. Also $h^*(y, \tau) = f^*(y) + \iota_{\{1\}}(\tau)$ and $\sigma_Q(-y, -1) = \sup_x \big( {-\langle x, y \rangle} - g(x) \big) = g^*(-y)$. So the dual solution $(y, 1)$ gives $-f^*(y) - g^*(-y) = \inf (f + g)$.
:::

Part 1 uses no closedness, since @thm:frdl-stability needs none. In part 2 the polyhedral structure replaces $\operatorname{ri} \operatorname{dom} g$, through linear programming duality and the closedness of finitely generated cones (@prop:cvxs-cone-closed).

::: check chk:frdl-qualification
In $\mathbb{R}^2$ let $f = \iota_{\{ x_2 = 0 \}}$ and $g = \iota_{\{ x_2 \ge x_1^2 \}}$, and let $z = (1, 0)$. (a) Compute $(f + g)^*(z)$, and show that $(f^* \mathbin{\square} g^*)(z) = 0$ is not attained. (b) Which hypothesis of @thm:frdl-attouch-brezis and of @prop:frdl-relative-interior fails?
:::
