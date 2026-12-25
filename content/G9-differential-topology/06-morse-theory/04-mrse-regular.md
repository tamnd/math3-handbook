---
title: Between critical values
---

Water that rises past no critical point changes nothing. The proof pushes the lower part up along a vector field on which $f$ grows. The same field gives two discs at each critical point, and later chapters use them all the time.

## Fields that point upwards

::: definition def:mrse-gradient-like (Gradient-like vector field) {lean="none: Mathlib has no Morse functions"}
Let $f$ be a Morse function on a manifold $X$. A **gradient-like vector field** for $f$ is a smooth vector field $\xi$ on $X$ with two properties.

1. $\xi f > 0$ at each point that is not critical.
2. At each critical point there is a Morse chart @eq:mrse-normal-form in which $\xi = (-x_1, \dots, -x_\lambda, x_{\lambda+1}, \dots, x_n)$ near the origin.
:::

In the chart of property 2 the gradient of $f$ for the Euclidean metric is $2\xi$. The gradient for any Riemannian metric has property 1 too. Property 2 is a convenience: with it we know the flow near a critical point exactly. We write $\theta_t$ for the flow of $\xi$. Near a critical point, with $\mathbf{x} \in \mathbb{R}^\lambda$ for the first $\lambda$ coordinates and $\mathbf{y} \in \mathbb{R}^{n-\lambda}$ for the others,
$$ \theta_t(\mathbf{x}, \mathbf{y}) = (e^{-t}\mathbf{x}, e^t \mathbf{y}) , \qquad f = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 , \qquad \xi f = 2|\mathbf{x}|^2 + 2|\mathbf{y}|^2 . $$ {#eq:mrse-local-flow}

::: lemma lem:mrse-gradient-like (Gradient-like fields exist) {lean="none: Mathlib has no Morse functions"}
Each Morse function $f$ on $X$ with finitely many critical points has a gradient-like vector field.
:::

::: proof
At each critical point $p_i$ take a Morse chart with the domain $U_i$, and in it a closed ball $B_i$ around $p_i$. Make the $U_i$ so small that they are disjoint. On $U_i$ let $\xi_i$ be the field of property 2. Each noncritical point $q$ has an open neighbourhood $O_q$ that misses all $B_i$, with a field $\xi_q$ on $O_q$ such that $\xi_q f > 0$. For this take a chart in which some partial derivative of $f$ at $q$ is not $0$, and the coordinate field with the correct sign. This works at boundary points too. Let $\xi$ be the sum of these fields with a partition of unity subordinate to all $U_i$ and $O_q$ as weights. On $B_i$ only one weight is not $0$, so $\xi = \xi_i$ there. At a noncritical point $\xi f$ is a sum of terms that are at least $0$, and one of them is positive.
:::

If $f$ is constant on each component of $\partial X$, then $\xi$ is never tangent to the boundary, since $\xi f > 0$ there. So for the functions of @cor:mrse-cobordism the field points inward along $V$ and outward along $V'$.

## The product structure

For a function $f$ on $X$ we write $X_a$ for the set $\{ f \leq a \}$. If $a$ is a regular value, we call it a **sublevel manifold**: for $\partial X = \emptyset$ it is a manifold with the boundary $f^{-1}(a)$ by @prop:msrd-sublevel.

::: theorem thm:mrse-regular-interval (No critical value, no change) {lean="none: Mathlib has no deformation of sublevel sets by a flow"}
Let $f \colon X \to \mathbb{R}$ be smooth and $a < b$. Suppose that $W = f^{-1}([a, b])$ is compact and contains no critical point of $f$.

1. Let $\partial X = \emptyset$, or let $\partial X \cap W$ be a union of components of $\partial X$. In the second case let each of these components have one of two properties: $f = a$ on it and $f \geq a$ near it, or $f = b$ on it and $f \leq b$ near it. Then there is a diffeomorphism $\Phi \colon f^{-1}(a) \times [a, b] \to W$ with $\Phi(q, a) = q$ and $f(\Phi(q, t)) = t$, and $X_a$ is a [[deformation-retraction|deformation retract]] of $X_b$.
2. Let $U$ be a neighbourhood of $W$ with $U \cap \partial X = \emptyset$. Then there is a diffeomorphism of $X$ that maps $X_a$ onto $X_b$ and is the identity outside $U$.

If $\xi$ is a gradient-like field for $f$, we can choose $\Phi$ such that the curves $t \mapsto \Phi(q, t)$ run along flow lines of $\xi$.
:::

::: proof
Let $\xi$ be a gradient-like field, or any field with $\xi f > 0$ on $W$, for example a gradient. On a neighbourhood of $W$ we have $\xi f > 0$, and there we put $\eta = \xi/(\xi f)$. Then $\eta f = 1$: along $\eta$ the value of $f$ grows with speed $1$.

*Part 1 for $\partial X \cap W = \emptyset$.* Take a smooth function $\beta \colon X \to [0, 1]$ with $\beta = 1$ on a neighbourhood of $W$. Let its support be compact and lie inside the neighbourhood where $\xi f > 0$ and inside $X \setminus \partial X$. The field $\beta\eta$, continued by $0$, has compact support in $X \setminus \partial X$. So it is complete (@thm:vff-compact-complete). Let $\sigma_t$ be its flow. While a curve is in $W$, the value of $f$ grows with speed $1$. So the curve from $q \in f^{-1}(a)$ stays in $W$ for $0 \leq t \leq b - a$, and backwards the curve from $p \in W$ reaches the level $a$ after the time $f(p) - a$. Hence
$$ \Phi(q, t) = \sigma_{t-a}(q) , \qquad \Phi^{-1}(p) = \bigl( \sigma_{a - f(p)}(p), f(p) \bigr) $$ {#eq:mrse-phi}
are smooth maps that are inverse to each other.

*Part 1 with a boundary.* The set $W$ is a compact manifold with the boundary $f^{-1}(a) \sqcup f^{-1}(b)$. Near a point on the boundary of $X$ this is the assumption. Near the other points it is the argument of @prop:msrd-sublevel. Let $D$ be the double of $W$ (@def:tubn-double), a closed manifold that contains $W$ as a submanifold with boundary. With charts and a partition of unity, extend $f|_W$ and $\eta|_W$ to a smooth function and a smooth field on $D$. The field is complete. At a point of $f^{-1}(a)$ we have $df \neq 0$ and $f \geq a$ on $W$. So near this point $W$ is the set $f \geq a$ in $D$. A curve of $\eta$ that starts there has $f' = 1$ at the start, so it enters $W$. In $W$ the value of $f$ grows with speed $1$, so the curve stays in $W$ until it reaches the level $b$. Backwards the same holds with $b$ and $a$ exchanged. So @eq:mrse-phi gives the diffeomorphism again.

*The retraction.* Let $r_s(p) = p$ for $p \in X_a$ and $r_s(\Phi(q, t)) = \Phi(q, (1 - s)t + sa)$. The two formulas agree on $f^{-1}(a)$, and $X_a$ and $W$ are closed. So $r_s$ is continuous. It is the identity for $s = 0$, it fixes $X_a$, and $r_1$ maps $X_b$ to $X_a$.

*Part 2.* Choose $\beta$ as before, with its support in $U$ too. Along the flow $\sigma_t$ of $\beta\eta$ the value of $f$ grows with a speed in $[0, 1]$. So $\sigma_{b-a}$ maps $X_a$ into $X_b$. Backwards, a point of $W$ loses the value with speed $1$ until it is on the level $a$, and then $f$ does not grow. So $\sigma_{a-b}$ maps $X_b$ into $X_a$. Hence $\sigma_{b-a}(X_a) = X_b$.
:::

The compactness of $W$ is needed. Take out one point $q$ of a level between $a$ and $b$. There is still no critical point, but the flow line that ends at $q$ does not reach the level $b$. @fig:mrse-flow (a) shows $W$ with its flow lines.

::: figure fig:mrse-flow {fig=g9-mrse-flow width=0.95}
Flow lines of a gradient-like field on the torus. (a) Between the two saddle points no critical value lies in $[a, b]$, and the flow lines give the product structure. (b) A Morse chart at a saddle point $p$, with the descending disc, here a segment that ends on the level $a$, and the ascending disc, which ends on the level $b$.
:::

::: example ex:mrse-cobordism-product (A cobordism without critical points)
Let $X$ be compact with $\partial X = V \sqcup V'$, and suppose that the function $f$ of @cor:mrse-cobordism has no critical point. Then $W = X$ for $a = 0$ and $b = 1$, and $X$ is diffeomorphic to $V \times [0, 1]$. In particular $V \cong V'$. So to show that a manifold is a product, it is enough to remove the critical points of one function. Chapter 9 does this.
:::

## The two discs of a critical point

::: definition def:mrse-discs (Descending and ascending disc) {lean="none: Mathlib has no Morse functions"}
Let $f$ be a Morse function on $X$ with a gradient-like field $\xi$, and let $p$ be a critical point with the value $c$. Let $a < c < b$ be such that $f^{-1}([a, b])$ is compact, does not meet $\partial X$ or meets it only as in part 1 of @thm:mrse-regular-interval, and contains critical points on the level $c$ only.

- The **descending disc** $D_-(p)$ down to the level $a$ is the set of $p$ and of all $q \in f^{-1}([a, c])$ with $\theta_t(q) \to p$ for $t \to \infty$.
- The **ascending disc** $D_+(p)$ up to the level $b$ is the set of $p$ and of all $q \in f^{-1}([c, b])$ with $\theta_t(q) \to p$ for $t \to -\infty$.
:::

::: proposition prop:mrse-discs (The discs are discs) {lean="none: Mathlib has no Morse functions"}
Let $p$ have the index $\lambda$ and let $n = \dim X$.

1. $D_-(p)$ is the image of a smooth embedding $D^\lambda \to X$ that maps the centre to $p$ and $S^{\lambda-1}$ to an embedded sphere $S_-(p)$ in $f^{-1}(a)$. Only the points of $S_-(p)$ lie on the level $a$. In the same way $D_+(p)$ is an embedded disc of dimension $n - \lambda$, whose boundary sphere $S_+(p)$ lies in $f^{-1}(b)$.
2. The two discs meet only in $p$, and there they are transverse. The Hessian is negative definite on $T_pD_-(p)$ and positive definite on $T_pD_+(p)$.
3. Discs of the same kind that belong to different critical points on the level $c$ are disjoint.
:::

::: proof
Take a Morse chart at $p$ as in @eq:mrse-local-flow, and $\varepsilon > 0$ such that it contains the ball $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$ and $c - \varepsilon > a$. A flow line that tends to $p$ for $t \to \infty$ is in this ball from some time on. By @eq:mrse-local-flow it has $\mathbf{y} = \mathbf{0}$ there. So for $f \geq c - \varepsilon$ the descending disc is the set $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$, and all other points of it lie on the flow lines through the sphere $|\mathbf{x}|^2 = \varepsilon$.

Now follow these lines down. For a unit vector $u \in \mathbb{R}^\lambda$ and $0 < s \leq \sqrt{c - a}$ let $\Psi(su)$ be the point on the flow line through $(\sqrt{\varepsilon}\, u, \mathbf{0})$ with the value $c - s^2$, and let $\Psi(\mathbf{0}) = p$. For $s^2 \leq \varepsilon$ this is the point $(su, \mathbf{0})$ of the chart, so $\Psi$ is a smooth embedding near the centre. For $s^2 > \varepsilon/2$ we have $\Psi(su) = \Phi\bigl(\Sigma(u), c - s^2\bigr)$, where $\Phi$ is the diffeomorphism of @thm:mrse-regular-interval for the levels from $a$ to $c - \varepsilon/2$, along the flow lines of $\xi$. Here $\Sigma(u) \in f^{-1}(a)$ is the point below $(\sqrt{\varepsilon}\, u, \mathbf{0})$. The map $\Sigma$ is an embedding of the sphere, since moving along the flow lines from a level to a lower one is a diffeomorphism. So $\Psi$ is an injective immersion of a compact disc, hence an embedding. Its image is $D_-(p)$. For $D_+(p)$ replace $f$ by $-f$ and $\xi$ by $-\xi$.

On $D_-(p)$ we have $f \leq c$ and on $D_+(p)$ we have $f \geq c$, each with equality only at $p$. So part 2 can be read off in the chart: the tangent spaces at $p$ are the spaces $\mathbf{y} = \mathbf{0}$ and $\mathbf{x} = \mathbf{0}$. A flow line has at most one limit for $t \to \infty$, and this gives part 3.
:::

For a critical point of index $0$ the descending disc is the point $p$, and $S_-(p)$ is empty. For index $n$ it is a neighbourhood of $p$. @fig:mrse-flow (b) shows the case $n = 2$, $\lambda = 1$. Chapter 7 makes the descending disc thick, and Chapter 9 moves $S_-(p)$ in the level until it meets the ascending sphere of another critical point in one point.

## Two critical points

::: theorem thm:mrse-reeb (Reeb's sphere theorem) {lean="none: Mathlib has no Morse functions"}
Let $M$ be a closed manifold of dimension $n$ that has a Morse function with exactly two critical points. Then $M$ is homeomorphic to $S^n$.
:::

This is **Reeb's sphere theorem**.

::: proof
For $n = 0$ the manifold $M$ consists of two points, and so does $S^0$. Let $n \geq 1$. Then $f$ is not constant, so the critical points are a minimum $p$ and a maximum $q$, with $f(p) = a$ and $f(q) = b$. Their indices are $0$ and $n$.

In a Morse chart at $p$ we have $f = a + |\mathbf{y}|^2$. The complement of the chart domain is compact, and $f > a$ on it. So for small $\varepsilon > 0$ the set $M_{a+\varepsilon}$ lies in the chart, and it is the disc $|\mathbf{y}|^2 \leq \varepsilon$. In the same way $\{ f \geq b - \varepsilon \}$ is a disc $D_2$. By @thm:mrse-regular-interval the set $D_1 = M_{b-\varepsilon}$ is diffeomorphic to $M_{a+\varepsilon}$, so it is a disc too. Hence $M = D_1 \cup D_2$, and the two discs (@fig:mrse-reeb) meet exactly in their common boundary $f^{-1}(b - \varepsilon)$.

Let $g_1 \colon D_1 \to D^n$ and $g_2 \colon D_2 \to D^n$ be diffeomorphisms. The map $h = g_1 \circ g_2^{-1}$ on $S^{n-1}$ is a diffeomorphism of $S^{n-1}$. Extend it to the cone: let $H(tu) = t\,h(u)$ for $u \in S^{n-1}$ and $0 \leq t \leq 1$. This is a homeomorphism of $D^n$. Then $g_1$ on $D_1$ and $H \circ g_2$ on $D_2$ agree on $D_1 \cap D_2$. We regard the first disc as the lower half of $S^n$ and the second as the upper half. So the two maps together are a continuous bijection of the compact space $M$ onto $S^n$, and hence a homeomorphism.
:::

::: figure fig:mrse-reeb {fig=g9-mrse-reeb width=0.9}
The proof of @thm:mrse-reeb. (a) Two discs with a diffeomorphism $h$ between their boundaries. (b) The extension $H(tu) = t\,h(u)$ of $h$ to the disc. The images of the radii are straight, and the image of the grid has a corner at the centre in general.
:::

The map $H$ is smooth away from the centre. At the centre it has a derivative only if $h$ is the restriction of a linear map. So the theorem says "homeomorphic" and not "diffeomorphic", and this is not a gap of the proof. Section 10.3 has functions with two critical points on manifolds of dimension $7$ that are not diffeomorphic to $S^7$. The theorem remains true if the two critical points may be degenerate, but then the Morse lemma does not show that $M_{a+\varepsilon}$ is a disc, and the proof is harder [@milnor1963, Section 4].

::: check chk:mrse-regular
1. Which gradient-like field belongs to $f(x, y) = x^2 - y^2$? Is the gradient of $f$ gradient-like in the sense of @def:mrse-gradient-like?
2. Let $M = \mathbb{R}^2 \setminus \{ \mathbf{0} \}$ and $f(x, y) = x$. Are $M_{-1}$ and $M_1$ diffeomorphic? What does @thm:mrse-regular-interval need that fails here?
3. What are the descending discs of the four critical points of the standing torus, up to the next lower critical level?
:::
