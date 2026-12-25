---
title: The change of variables theorem
---

A map that is not linear stretches different parts of space by different amounts. But near a point $\mathbf{c}$ a map $\boldsymbol{\Phi}$ of class $C^1$ is close to its affine approximation $\mathbf{u} \mapsto \boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(\mathbf{u} - \mathbf{c})$, and by @thm:linear-change-volume this affine map multiplies volumes by $|\det J_{\boldsymbol{\Phi}}(\mathbf{c})|$. So a small cube near $\mathbf{c}$ goes to a small curved set whose volume is about $|\det J_{\boldsymbol{\Phi}}(\mathbf{c})|$ times the volume of the cube. Cut a region into small cubes, add up, and the factor $|\det J_{\boldsymbol{\Phi}}|$ enters the integral. This section makes this argument exact.

## Diffeomorphisms

::: definition def:diffeomorphism (Diffeomorphism)
Let $U$ and $V$ be open sets in $\mathbb{R}^n$. A **diffeomorphism** from $U$ onto $V$ is a bijection $\boldsymbol{\Phi} \colon U \to V$ such that $\boldsymbol{\Phi}$ is of class $C^1$ on $U$ and the inverse map $\boldsymbol{\Phi}^{-1}$ is of class $C^1$ on $V$.
:::

::: lean def:diffeomorphism
:::

::: definition def:jacobian-determinant (Jacobian determinant)
Let $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ be differentiable at $\mathbf{u}$. The **Jacobian determinant** of $\boldsymbol{\Phi}$ at $\mathbf{u}$ is $\det J_{\boldsymbol{\Phi}}(\mathbf{u})$, the determinant of its Jacobian matrix (@def:jacobian-matrix). When $\boldsymbol{\Phi}$ maps $(u, v)$ to $(x, y)$, we also write
$$ \frac{\partial(x, y)}{\partial(u, v)} = \det \begin{bmatrix} \partial x / \partial u & \partial x / \partial v \\ \partial y / \partial u & \partial y / \partial v \end{bmatrix} , $$
and in the same way in three variables.
:::

::: lean def:jacobian-determinant
:::

The Jacobian determinant of a diffeomorphism is never 0. Indeed $\boldsymbol{\Phi}^{-1}(\boldsymbol{\Phi}(\mathbf{u})) = \mathbf{u}$, so the chain rule (@thm:chain-rule-rn) gives $J_{\boldsymbol{\Phi}^{-1}}(\boldsymbol{\Phi}(\mathbf{u})) \, J_{\boldsymbol{\Phi}}(\mathbf{u}) = I$, and the determinants of the two factors have the product 1. Conversely, the inverse function theorem of Chapter 8 (@thm:inverse-function) shows how to find diffeomorphisms. Let $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ be of class $C^1$ and one to one, with a Jacobian determinant that is never 0. Then $V = \boldsymbol{\Phi}(U)$ is open, and $\boldsymbol{\Phi}$ is a diffeomorphism from $U$ onto $V$.

::: example ex:cov-polar-diffeomorphism (Polar coordinates)
The polar map $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ of @def:polar-map is of class $C^1$ and has the Jacobian determinant $r$ (@eq:chain-polar-jacobian). On the open strip $U = (0, \infty) \times (-\pi, \pi)$ it is one to one and $r > 0$. So $\mathbf{P}$ is a diffeomorphism from $U$ onto the plane without the half line $\{ (x, 0) : x \le 0 \}$. On the larger set $[0, \infty) \times [-\pi, \pi]$ it is not one to one: all points with $r = 0$ go to the origin, and $\theta = \pm\pi$ give the same points.
:::

## The theorem

::: theorem thm:change-of-variables (Change of variables)
Let $U$ and $V$ be open sets in $\mathbb{R}^n$, let $\boldsymbol{\Phi} \colon U \to V$ be a diffeomorphism, and let $D \subseteq U$ be compact and Jordan measurable. Then $\boldsymbol{\Phi}(D)$ is compact and Jordan measurable, and for each function $f$ that is continuous on $\boldsymbol{\Phi}(D)$,
$$ \int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$ {#eq:cov-formula}
:::

::: lean thm:change-of-variables
:::

In two variables, with $\boldsymbol{\Phi}(u, v) = (x, y)$, the formula reads
$$ \iint_{\boldsymbol{\Phi}(D)} f(x, y) \, dx \, dy = \iint_D f\big( x(u, v), y(u, v) \big) \left| \frac{\partial(x, y)}{\partial(u, v)} \right| du \, dv . $$
To use it: write the old variables as functions of the new ones, find the region $D$ of new variables that maps onto the region of integration, and replace $dx \, dy$ by $|\partial(x, y)/\partial(u, v)| \, du \, dv$.

For $n = 1$ and an increasing $\varphi$ on $[a, b]$, @eq:cov-formula is the substitution rule of N1. For a decreasing $\varphi$, the image of $[a, b]$ is $[\varphi(b), \varphi(a)]$, and the absolute value $|\varphi'| = -\varphi'$ makes up for the reversed bounds. In several variables a region has no first and last point, so the absolute value is the only form that makes sense.

The proof rests on one estimate: a small cube goes to a set that lies in a slightly enlarged copy of the parallelogram of the derivative. @fig:cov-small-box-image shows a cube and its image.

::: figure fig:cov-small-box-image {fig=n2-small-box-image width=0.9}
The map $\boldsymbol{\Phi}(u, v) = (u^2 - v^2, \, 2uv)$. (a) The square $C = [1, 1.4] \times [0.4, 0.8]$ with its centre $\mathbf{c} = (1.2, 0.6)$, cut into 16 small squares. (b) The image $\boldsymbol{\Phi}(C)$ is bounded by four arcs of parabolas, and the small squares go to small curved sets. The dashed parallelogram is $\boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c})(C - \mathbf{c})$, the image under the affine approximation at $\mathbf{c}$. Its area is $\det J_{\boldsymbol{\Phi}}(\mathbf{c}) \cdot 0.16 = 7.2 \cdot 0.16 = 1.152$, and the area of $\boldsymbol{\Phi}(C)$ is $1.169$. For smaller squares the two sets agree better.
:::

::: lemma lem:cov-near-parallelogram (Small cubes go to near parallelograms) {lean="none: the proof needs uniform bounds on the derivative of a diffeomorphism on a compact set, and it is long"}
Let $\boldsymbol{\Phi} \colon U \to V$ be a diffeomorphism, let $K \subseteq U$ be compact, and let $\varepsilon > 0$. Then there is a $\delta > 0$ with the following property. If $C \subseteq K$ is a cube with centre $\mathbf{c}$ and side less than $\delta$, then
$$ \boldsymbol{\Phi}(C) \subseteq \boldsymbol{\Phi}(\mathbf{c}) + J_{\boldsymbol{\Phi}}(\mathbf{c}) \big( (1 + \varepsilon)(C - \mathbf{c}) \big) , \qquad v\big( \boldsymbol{\Phi}(C) \big) \le (1 + \varepsilon)^n \, |\det J_{\boldsymbol{\Phi}}(\mathbf{c})| \, v(C) . $$
:::

Here $C - \mathbf{c}$ is the cube $C$ moved so that its centre is the origin, and $(1 + \varepsilon)(C - \mathbf{c})$ is that cube with each side multiplied by $1 + \varepsilon$.

::: proof
The entries of $J_{\boldsymbol{\Phi}}(\mathbf{u})^{-1}$ are continuous functions of $\mathbf{u}$, by the formula for the inverse with cofactors, so the operator norm of $J_{\boldsymbol{\Phi}}(\mathbf{u})^{-1}$ is bounded on the compact set $K$ by a number $M$. The entries of $J_{\boldsymbol{\Phi}}$ are uniformly continuous on $K$. So there is a $\delta > 0$ such that
$$ \lVert J_{\boldsymbol{\Phi}}(\mathbf{u}) - J_{\boldsymbol{\Phi}}(\mathbf{c}) \rVert \le \frac{\varepsilon}{M \sqrt{n}} \qquad \text{for } \mathbf{u}, \mathbf{c} \text{ in } K \text{ with } \lVert \mathbf{u} - \mathbf{c} \rVert < \sqrt{n} \, \delta . $$
Let $C$ have side $s < \delta$, write $T = J_{\boldsymbol{\Phi}}(\mathbf{c})$, and let
$$ \mathbf{g}(\mathbf{u}) = T^{-1} \big( \boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}) \big) - (\mathbf{u} - \mathbf{c}) . $$
Then $\mathbf{g}(\mathbf{c}) = \mathbf{0}$ and $D\mathbf{g}(\mathbf{u}) = T^{-1} \big( J_{\boldsymbol{\Phi}}(\mathbf{u}) - T \big)$, whose operator norm is at most $M \cdot \varepsilon / (M\sqrt{n}) = \varepsilon / \sqrt{n}$ on $C$. A point $\mathbf{u}$ of $C$ has $\lVert \mathbf{u} - \mathbf{c} \rVert \le \sqrt{n} \, s/2$, and the cube is convex, so the mean value inequality (@thm:mean-value-inequality) gives $\lVert \mathbf{g}(\mathbf{u}) \rVert \le \varepsilon s / 2$. Each coordinate of $\mathbf{u} - \mathbf{c}$ lies in $[-s/2, s/2]$, so each coordinate of
$$ T^{-1} \big( \boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}) \big) = (\mathbf{u} - \mathbf{c}) + \mathbf{g}(\mathbf{u}) $$
lies in $[-(1 + \varepsilon)s/2, (1 + \varepsilon)s/2]$. That is, $T^{-1}(\boldsymbol{\Phi}(\mathbf{u}) - \boldsymbol{\Phi}(\mathbf{c}))$ lies in $(1 + \varepsilon)(C - \mathbf{c})$. Apply $T$ and add $\boldsymbol{\Phi}(\mathbf{c})$ to get the inclusion. The set $\boldsymbol{\Phi}(C)$ is Jordan measurable by @lem:cov-lipschitz-content-zero, as in the proof of the theorem below. A shift does not change volumes, so @thm:linear-change-volume gives the bound on the volume.
:::

::: proof (Proof of @thm:change-of-variables)
*$\boldsymbol{\Phi}(D)$ is Jordan measurable.* The image of a compact set under a continuous map is compact. The map $\boldsymbol{\Phi}$ is continuous with a continuous inverse, so it maps the interior points of $D$ to interior points of $\boldsymbol{\Phi}(D)$, and $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(\partial D)$. The set $\partial D$ has content zero and lies in the compact set $D$, so its image has content zero by part 2 of @lem:cov-lipschitz-content-zero.

*An inequality for $f \ge 0$.* Since $D$ is compact and $U$ is open, there is an $r > 0$ such that the set $K$ of points at distance at most $r$ from $D$ lies in $U$. The set $K$ is compact. Let $h = (f \circ \boldsymbol{\Phi}) |\det J_{\boldsymbol{\Phi}}|$ on $D$ and $h = 0$ off $D$, and let $B$ be an upper bound of $f$ on $\boldsymbol{\Phi}(D)$. Let $\varepsilon > 0$. The function $|\det J_{\boldsymbol{\Phi}}|$ is uniformly continuous on $K$, so for small cubes $C$ in $K$ it varies by less than $\varepsilon$ on $C$.

Cut $\mathbb{R}^n$ into a grid of cubes of a small side $s$, and let $C_1, \dots, C_m$ be the cubes that meet $D$. For small $s$ they lie in $K$ and satisfy @lem:cov-near-parallelogram. Their images cover $\boldsymbol{\Phi}(D)$, and two images meet in a set of content zero. Let $f_{\boldsymbol{\Phi}(D)}$ be $f$ on $\boldsymbol{\Phi}(D)$ and 0 elsewhere. On $\boldsymbol{\Phi}(C_i)$ it is at most $M_i$, the largest value of $f \circ \boldsymbol{\Phi}$ on $C_i \cap D$. With @prop:volume-additive and the lemma,
$$ \int_{\boldsymbol{\Phi}(D)} f = \sum_{i=1}^m \int_{\boldsymbol{\Phi}(C_i)} f_{\boldsymbol{\Phi}(D)} \le (1 + \varepsilon)^n \sum_{i=1}^m M_i \, |\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \, v(C_i) . $$
At a point $\mathbf{u}$ of $C_i \cap D$ where $f \circ \boldsymbol{\Phi}$ takes the value $M_i$, we have $|\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \le |\det J_{\boldsymbol{\Phi}}(\mathbf{u})| + \varepsilon$, so $M_i |\det J_{\boldsymbol{\Phi}}(\mathbf{c}_i)| \le \sup_{C_i} h + \varepsilon B$. The sum on the right is therefore at most $\sum_i (\sup_{C_i} h) \, v(C_i) + \varepsilon B \, v(Q)$, where $Q$ is a box that contains $K$. This is an upper sum of $h$ plus a small term. As $s \to 0$ the cubes that meet $\partial D$ have a total volume that tends to 0, as in the proof of @lem:cov-lipschitz-content-zero, and on the other cubes $h$ is uniformly continuous. So the upper sums tend to $\int_D h$, as in the proof of @thm:continuous-integrable-box. Let $s \to 0$ and then $\varepsilon \to 0$:
$$ \int_{\boldsymbol{\Phi}(D)} f \le \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$ {#eq:cov-half}

*The reverse inequality.* Apply @eq:cov-half to the diffeomorphism $\boldsymbol{\Phi}^{-1} \colon V \to U$, the compact Jordan measurable set $\boldsymbol{\Phi}(D)$, and the function $F = (f \circ \boldsymbol{\Phi}) |\det J_{\boldsymbol{\Phi}}|$ on $D$, which is continuous and not negative:
$$ \int_D F \le \int_{\boldsymbol{\Phi}(D)} (F \circ \boldsymbol{\Phi}^{-1}) \, |\det J_{\boldsymbol{\Phi}^{-1}}| . $$
At a point $\mathbf{x} = \boldsymbol{\Phi}(\mathbf{u})$ the integrand on the right is $f(\mathbf{x}) \, |\det J_{\boldsymbol{\Phi}}(\mathbf{u})| \, |\det J_{\boldsymbol{\Phi}^{-1}}(\mathbf{x})| = f(\mathbf{x})$, because the two determinants have the product 1. So $\int_D F \le \int_{\boldsymbol{\Phi}(D)} f$, and together with @eq:cov-half this is @eq:cov-formula.

*Any sign.* A continuous $f$ on the compact set $\boldsymbol{\Phi}(D)$ is bounded below by some $-B$. Apply the formula to $f + B \ge 0$ and to the constant $B$, and subtract.
:::

The proof above is complete except for one point that we only sketched: the upper sums of $h$ over the grids of cubes tend to $\int_D h$. @exr:cov-full-proof asks you to fill in this point and the other details.

## Edges that do not matter

Polar coordinates map the rectangle $[0, R] \times [0, 2\pi]$ onto the disc of radius $R$, but this map is no diffeomorphism. The whole edge $r = 0$ goes to the origin, and the edges $\theta = 0$ and $\theta = 2\pi$ go to the same segment. These bad points lie on the edge of the rectangle, a set of content zero, and they do no harm.

::: corollary cor:cov-boundary (Change of variables with a bad edge)
Let $U \subseteq \mathbb{R}^n$ be open, let $\boldsymbol{\Phi} \colon U \to \mathbb{R}^n$ be of class $C^1$, and let $D \subseteq U$ be compact and Jordan measurable. Suppose that $\boldsymbol{\Phi}$ is one to one on the interior of $D$ and that $\det J_{\boldsymbol{\Phi}} \ne 0$ there. Then $\boldsymbol{\Phi}(D)$ is Jordan measurable, and @eq:cov-formula holds for each $f$ that is continuous on $\boldsymbol{\Phi}(D)$.
:::

::: proof
Let $W$ be the interior of $D$. By the inverse function theorem, $\boldsymbol{\Phi}$ is a diffeomorphism from $W$ onto the open set $\boldsymbol{\Phi}(W)$. So the points of $\boldsymbol{\Phi}(W)$ are interior points of $\boldsymbol{\Phi}(D)$, and $\partial \boldsymbol{\Phi}(D) \subseteq \boldsymbol{\Phi}(\partial D)$, which has content zero by @lem:cov-lipschitz-content-zero. So $\boldsymbol{\Phi}(D)$ is Jordan measurable.

For each $k$, let $D_k$ be the union of the cubes of the grid of side $2^{-k}$ that lie in $W$. It is compact and Jordan measurable, and by the theorem, applied to the diffeomorphism on $W$,
$$ \int_{\boldsymbol{\Phi}(D_k)} f = \int_{D_k} (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$
A cube of the grid that meets $D$ but does not lie in $W$ meets $\partial D$. So $D \setminus D_k$ lies in the cubes that meet $\partial D$, whose total volume tends to 0 as $k \to \infty$. Their images have a total volume that also tends to 0, by the estimate in the proof of @lem:cov-lipschitz-content-zero. Both integrands are bounded, so both sides tend to the two sides of @eq:cov-formula.
:::

::: lean cor:cov-boundary
:::

## An example

The theorem is most useful when the region has a simple description in new variables, even when the integrand does not get simpler.

::: example ex:cov-hyperbolas (A region between hyperbolas)
Let $E$ be the region in the first quadrant between the hyperbolas $xy = 1$ and $xy = 2$ and between the lines $y = x$ and $y = 2x$. In the new variables $u = xy$ and $v = y/x$ it is the square $D = [1, 2]^2$. Solve for the old variables: $uv = y^2$ and $u/v = x^2$, so
$$ \boldsymbol{\Phi}(u, v) = \big( \sqrt{u/v}, \ \sqrt{uv} \big) , $$
which is a diffeomorphism from the open quadrant $u, v > 0$ onto the open quadrant $x, y > 0$, with the inverse $(x, y) \mapsto (xy, y/x)$. It is easier to find the Jacobian determinant of the inverse and to use that the two determinants have the product 1:
$$ \frac{\partial(u, v)}{\partial(x, y)} = \det \begin{bmatrix} y & x \\ -y/x^2 & 1/x \end{bmatrix} = \frac{y}{x} + \frac{y}{x} = 2v , \qquad \frac{\partial(x, y)}{\partial(u, v)} = \frac{1}{2v} . $$
So the area of $E$ is $\iint_D \frac{1}{2v} \, du \, dv = \frac12 \ln 2$, and
$$ \iint_E xy \, dA = \int_1^2 \int_1^2 \frac{u}{2v} \, du \, dv = \frac32 \cdot \frac12 \ln 2 = \frac34 \ln 2 \approx 0.520 . $$
:::

::: pitfall pit:cov-covering-twice
The map must be one to one, at least on the interior of $D$. The polar map sends $[0, 1] \times [0, 4\pi]$ onto the unit disc, but it covers the disc twice, and $\iint r \, dr \, d\theta = 2\pi$ over this rectangle is twice the area of the disc. The absolute value matters too. Without it, a map that turns the orientation over, such as $(u, v) \mapsto (v, u)$, would give negative areas.
:::

::: check chk:cov-theorem
1. Find $\partial(x, y)/\partial(u, v)$ for $x = u^2 - v^2$, $y = 2uv$.
2. Compute $\iint_E \frac{y}{x} \, dA$ for the region $E$ of @ex:cov-hyperbolas.
3. For the map $\Phi(u) = u^2$ on $[-1, 1]$, the formula would give $\int_{[0,1]} f = \int_{-1}^1 f(u^2) \, 2|u| \, du$. Check that this is false for $f = 1$, and say which hypothesis fails.
:::
