---
title: Conservative fields
---

This section asks which fields are gradients. Each gradient passes a test with partial derivatives, and on a set without holes each field that passes the test is a gradient. The next section shows a field that passes the test on a set with a hole and is not a gradient.

## Potentials and path independence

::: definition def:conservative-field (Conservative field)
Let $U \subseteq \mathbb{R}^n$ be open and let $\mathbf{F} \colon U \to \mathbb{R}^n$ be continuous. The field $\mathbf{F}$ is a **conservative field** if there is a function $f \colon U \to \mathbb{R}$ of class $C^1$ with $\nabla f = \mathbf{F}$ on $U$. Such a function $f$ is a **potential function** of $\mathbf{F}$, or a potential for short. We also say that $\mathbf{F}$ is a gradient field.
:::

::: lean def:conservative-field
:::

If $f$ is a potential, so is $f + c$ for each constant $c$. On a path-connected open set there are no others. If $f$ and $g$ are potentials, then $\nabla(f - g) = \mathbf{0}$, and by @thm:gradient-theorem $f - g$ has the same value at the two ends of each piecewise smooth curve in $U$. The next lemma gives such a curve between each two points.

::: lemma lem:li-polygonal (Polygonal paths)
Let $U \subseteq \mathbb{R}^n$ be open and path-connected. Then each two points of $U$ are joined by a polygonal path in $U$, made of finitely many segments.
:::

::: proof
Let $\mathbf{p}, \mathbf{q} \in U$ and let $\boldsymbol{\gamma} \colon [0, 1] \to U$ be a path from $\mathbf{p}$ to $\mathbf{q}$ (@def:path-connected). Let $S$ be the set of $s \in [0, 1]$ such that $\boldsymbol{\gamma}(s)$ is joined to $\mathbf{p}$ by a polygonal path in $U$. Then $0 \in S$. Let $s^* = \sup S$.

The point $\boldsymbol{\gamma}(s^*)$ lies in the open set $U$, so a ball $B = B(\boldsymbol{\gamma}(s^*), r)$ lies in $U$. Since $\boldsymbol{\gamma}$ is continuous, there is $\delta > 0$ with $\boldsymbol{\gamma}(s) \in B$ for all $s \in [0, 1]$ with $|s - s^*| < \delta$. By the definition of the supremum there is $s_1 \in S$ with $s_1 > s^* - \delta$, so $\boldsymbol{\gamma}(s_1) \in B$. Now let $s \in [0, 1]$ with $|s - s^*| < \delta$. Go along a polygonal path from $\mathbf{p}$ to $\boldsymbol{\gamma}(s_1)$, and then along the segment from $\boldsymbol{\gamma}(s_1)$ to $\boldsymbol{\gamma}(s)$. The segment lies in the ball $B$, since a ball is convex, and so in $U$. So $s \in S$.

If $s^* < 1$, this gives points of $S$ larger than $s^*$, which is not possible. So $s^* = 1$, and the argument with $s = 1$ shows $1 \in S$. So $\mathbf{q} = \boldsymbol{\gamma}(1)$ is joined to $\mathbf{p}$ by a polygonal path in $U$.
:::

::: lean lem:li-polygonal
:::

A field $\mathbf{F}$ on $U$ has path-independent line integrals if $\int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$ for each two piecewise smooth curves $\boldsymbol{\gamma}_1$ and $\boldsymbol{\gamma}_2$ in $U$ with the same start and the same end.

::: theorem thm:conservative-iff-path-independent (Conservative fields and path independence) {lean="none: this library has only that statement 1 gives the statements 2 and 3, for curves of class C^1, not the converse"}
Let $U \subseteq \mathbb{R}^n$ be open and path-connected, and let $\mathbf{F} \colon U \to \mathbb{R}^n$ be continuous. The following three statements are equivalent.

1. $\mathbf{F}$ is conservative.
2. $\mathbf{F}$ has path-independent line integrals in $U$.
3. $\oint_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = 0$ for each closed piecewise smooth curve $\boldsymbol{\gamma}$ in $U$.
:::

::: proof
1 implies 2. This is @thm:gradient-theorem: both integrals are $f(\text{end}) - f(\text{start})$.

2 implies 3. A closed curve $\boldsymbol{\gamma}$ from $\mathbf{p}$ to $\mathbf{p}$ has the same ends as the constant curve at $\mathbf{p}$, whose velocity is $\mathbf{0}$. So its line integral is 0.

3 implies 2. Let $\boldsymbol{\gamma}_1$ and $\boldsymbol{\gamma}_2$ run from $\mathbf{p}$ to $\mathbf{q}$. The joined curve $\boldsymbol{\gamma}_1 + (-\boldsymbol{\gamma}_2)$ is closed. By @prop:li-rules and @thm:line-integral-reparametrization its line integral is $\int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} - \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$, and by 3 it is 0.

2 implies 1. Fix a point $\mathbf{x}_0 \in U$. For $\mathbf{x} \in U$ let
$$ f(\mathbf{x}) = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} , $$ {#eq:li-potential-path}
where $\boldsymbol{\gamma}$ is any piecewise smooth curve in $U$ from $\mathbf{x}_0$ to $\mathbf{x}$. Such a curve exists by @lem:li-polygonal, and by 2 the value does not depend on the choice. We show that $\partial f / \partial x_i = F_i$.

Let $\mathbf{x} \in U$ and choose $r > 0$ with $B(\mathbf{x}, r) \subseteq U$. For $0 < |h| < r$ the segment $\boldsymbol{\sigma}(t) = \mathbf{x} + t h \mathbf{e}_i$, $0 \le t \le 1$, lies in the ball. A curve from $\mathbf{x}_0$ to $\mathbf{x}$, followed by $\boldsymbol{\sigma}$, runs from $\mathbf{x}_0$ to $\mathbf{x} + h\mathbf{e}_i$. So
$$ f(\mathbf{x} + h \mathbf{e}_i) - f(\mathbf{x}) = \int_{\boldsymbol{\sigma}} \mathbf{F} \cdot d\mathbf{r} = \int_0^1 \mathbf{F}(\mathbf{x} + t h \mathbf{e}_i) \cdot h \mathbf{e}_i \, dt = h \int_0^1 F_i(\mathbf{x} + t h \mathbf{e}_i) \, dt . $$
Let $\varepsilon > 0$. Since $F_i$ is continuous at $\mathbf{x}$, there is $\delta \in (0, r)$ with $|F_i(\mathbf{y}) - F_i(\mathbf{x})| < \varepsilon$ for $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$. For $0 < |h| < \delta$ we get
$$ \Big| \frac{f(\mathbf{x} + h\mathbf{e}_i) - f(\mathbf{x})}{h} - F_i(\mathbf{x}) \Big| = \Big| \int_0^1 \big( F_i(\mathbf{x} + t h \mathbf{e}_i) - F_i(\mathbf{x}) \big) \, dt \Big| \le \varepsilon . $$
So $\partial f / \partial x_i (\mathbf{x}) = F_i(\mathbf{x})$. The partial derivatives of $f$ are continuous, so $f$ is of class $C^1$ (@def:class-c1-rn), and $\nabla f = \mathbf{F}$.
:::

The proof of "2 implies 1" is the proof of the first fundamental theorem (@thm:ftc-first) in several variables. @fig:li-path-independence compares a field that has path-independent line integrals with one that does not.

::: figure fig:li-path-independence {fig=n2-path-independence width=0.9}
Two curves from $O = (0, 0)$ to $P = (1, 2)$: the segment $\boldsymbol{\gamma}_1$, and the path $\boldsymbol{\gamma}_2$ along the $x$-axis to $(1, 0)$ and then up. On the left $\mathbf{F} = (y, x)$, the gradient of $xy$, and both line integrals are $2$. On the right $\mathbf{F} = (-y, x)$, and the line integral along $\boldsymbol{\gamma}_1$ is $0$, but along $\boldsymbol{\gamma}_2$ it is $2$.
:::

## The test with partial derivatives

If $\mathbf{F} = \nabla f$ is of class $C^1$, then $f$ is of class $C^2$, and Schwarz's theorem (@thm:schwarz) gives
$$ \frac{\partial F_j}{\partial x_i} = \frac{\partial^2 f}{\partial x_i \, \partial x_j} = \frac{\partial^2 f}{\partial x_j \, \partial x_i} = \frac{\partial F_i}{\partial x_j} . $$
This is a test that we can apply without knowing $f$.

::: definition def:closed-field (Closed field)
Let $U \subseteq \mathbb{R}^n$ be open. A vector field $\mathbf{F} \colon U \to \mathbb{R}^n$ of class $C^1$ is a **closed field** if
$$ \frac{\partial F_i}{\partial x_j} = \frac{\partial F_j}{\partial x_i} \quad \text{on } U \text{ for all } i, j . $$ {#eq:li-closed}
In the plane, with $\mathbf{F} = (P, Q)$, the condition is $\partial P / \partial y = \partial Q / \partial x$.
:::

::: lean def:closed-field
:::

::: proposition prop:li-conservative-closed (Conservative fields are closed)
A conservative field of class $C^1$ is closed.
:::

::: proof
This is the computation before @def:closed-field.
:::

::: lean prop:li-conservative-closed
:::

The name "closed" comes from the language of differential forms, which N3 introduces, and has nothing to do with closed sets. In $\mathbb{R}^3$, with $\mathbf{F} = (P, Q, R)$, there are three conditions: $\partial P / \partial y = \partial Q / \partial x$, $\partial P / \partial z = \partial R / \partial x$ and $\partial Q / \partial z = \partial R / \partial y$.

::: example ex:li-test (Using the test)
The rotation field $(-y, x)$ has $\partial P / \partial y = -1$ and $\partial Q / \partial x = 1$. It is not closed, so it is not conservative. This agrees with @fig:li-path-independence and with the value $2\pi$ around the circle in @ex:li-circle.

The field $\mathbf{F}(x, y, z) = (yz, \, xz + 2y, \, xy)$ on $\mathbb{R}^3$ is closed: $\partial P / \partial y = z = \partial Q / \partial x$, $\partial P / \partial z = y = \partial R / \partial x$ and $\partial Q / \partial z = x = \partial R / \partial y$. To find a potential, integrate $P$ in $x$: $f = xyz + g(y, z)$. Then $\partial f / \partial y = xz + \partial g / \partial y$ must be $xz + 2y$, so $g = y^2 + k(z)$. Then $\partial f / \partial z = xy + k'(z)$ must be $xy$, so $k$ is a constant. So $f(x, y, z) = xyz + y^2$ is a potential.
:::

## Star-shaped sets

The converse of @prop:li-conservative-closed holds on sets without holes. The simplest class of such sets is the next one.

::: definition def:star-shaped (Star-shaped set)
A set $U \subseteq \mathbb{R}^n$ is **star-shaped** with respect to a point $\mathbf{c} \in U$ if the segment from $\mathbf{c}$ to $\mathbf{x}$ lies in $U$ for each $\mathbf{x} \in U$.
:::

::: lean def:star-shaped
:::

A [[convex-set|convex set]] is star-shaped with respect to each of its points. So balls, boxes and $\mathbb{R}^n$ are star-shaped. The plane without a half line, such as $\mathbb{R}^2 \setminus \{(x, 0) : x \le 0\}$, is star-shaped with respect to $(1, 0)$ but not convex. A ring is not star-shaped (@fig:li-star-shaped).

::: figure fig:li-star-shaped {fig=n2-star-shaped width=0.85}
(a) The inside of a five-pointed star is star-shaped with respect to its centre $\mathbf{c}$: the segment from $\mathbf{c}$ to each point of the star stays in the star. It is not convex. (b) A ring is not star-shaped. For each point $\mathbf{c}$ of the ring there is a point $\mathbf{x}$ on the other side of the hole, and the segment from $\mathbf{c}$ to $\mathbf{x}$ crosses the hole.
:::

The proof of the converse differentiates an integral along the segments from $\mathbf{c}$ with respect to the end point, a variable that is not the variable of integration.

::: lemma lem:li-differentiate-under (Differentiation under the integral) {lean="none: the proof needs a bound of the partial derivative near each point from its continuity, and it is long"}
Let $V \subseteq \mathbb{R}^n$ be open and let $\varphi \colon [0, 1] \times V \to \mathbb{R}$ be continuous. Suppose that the partial derivative $\partial \varphi / \partial x_i$ with respect to the $i$-th coordinate of $\mathbf{x} \in V$ exists and is continuous on $[0, 1] \times V$. Then $h(\mathbf{x}) = \int_0^1 \varphi(t, \mathbf{x}) \, dt$ has the partial derivative
$$ \frac{\partial h}{\partial x_i}(\mathbf{x}) = \int_0^1 \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) \, dt , $$ {#eq:li-differentiate-under}
and this is a continuous function of $\mathbf{x}$ on $V$.
:::

::: proof
Fix $\mathbf{x} \in V$ and choose $r > 0$ such that the closed ball $\bar B$ of radius $r$ around $\mathbf{x}$ lies in $V$. The set $K = [0, 1] \times \bar B$ is closed and bounded in $\mathbb{R}^{n+1}$, so $\psi = \partial \varphi / \partial x_i$ is uniformly continuous on $K$ by @thm:uniform-continuity-rn. Let $\varepsilon > 0$. There is $\delta \in (0, r)$ such that $|\psi(t, \mathbf{y}) - \psi(t, \mathbf{x})| < \varepsilon$ for all $t \in [0, 1]$ and all $\mathbf{y}$ with $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$. This $\delta$ does not depend on $t$.

Let $0 < |s| < \delta$ and fix $t$. The function $u \mapsto \varphi(t, \mathbf{x} + u \mathbf{e}_i)$ is differentiable on an interval that contains $0$ and $s$, with the derivative $\psi(t, \mathbf{x} + u \mathbf{e}_i)$. By the mean value theorem (@thm:mean-value) there is a number $u$ between 0 and $s$ with
$$ \frac{\varphi(t, \mathbf{x} + s\mathbf{e}_i) - \varphi(t, \mathbf{x})}{s} = \psi(t, \mathbf{x} + u \mathbf{e}_i) . $$
Since $|u| < \delta$, the right side differs from $\psi(t, \mathbf{x})$ by less than $\varepsilon$. This holds for each $t$. The left side and $\psi(t, \mathbf{x})$ are continuous in $t$, so we can integrate over $[0, 1]$ and get
$$ \Big| \frac{h(\mathbf{x} + s\mathbf{e}_i) - h(\mathbf{x})}{s} - \int_0^1 \psi(t, \mathbf{x}) \, dt \Big| \le \varepsilon . $$
This proves @eq:li-differentiate-under. For the continuity, $\big| \int_0^1 \psi(t, \mathbf{y}) \, dt - \int_0^1 \psi(t, \mathbf{x}) \, dt \big| \le \varepsilon$ for $\lVert \mathbf{y} - \mathbf{x} \rVert < \delta$, by the same choice of $\delta$.
:::

::: theorem thm:poincare-lemma (Closed fields on star-shaped sets) {lean="none: the proof needs differentiation under the integral, which this library has not stated yet"}
Let $U \subseteq \mathbb{R}^n$ be open and star-shaped with respect to $\mathbf{c}$, and let $\mathbf{F} \colon U \to \mathbb{R}^n$ be a closed field. Then $\mathbf{F}$ is conservative, and
$$ f(\mathbf{x}) = \int_0^1 \mathbf{F}\big( \mathbf{c} + t(\mathbf{x} - \mathbf{c}) \big) \cdot (\mathbf{x} - \mathbf{c}) \, dt $$ {#eq:li-poincare}
is a potential. It is the line integral of $\mathbf{F}$ along the segment from $\mathbf{c}$ to $\mathbf{x}$.
:::

::: proof
After a translation we may take $\mathbf{c} = \mathbf{0}$. Then $t\mathbf{x} \in U$ for $\mathbf{x} \in U$ and $0 \le t \le 1$, and
$$ f(\mathbf{x}) = \int_0^1 \varphi(t, \mathbf{x}) \, dt , \qquad \varphi(t, \mathbf{x}) = \sum_{j=1}^n F_j(t\mathbf{x}) \, x_j . $$
The function $\varphi$ is continuous on $[0, 1] \times U$. By the chain rule and the product rule its partial derivative with respect to $x_i$ is
$$ \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) = \sum_{j=1}^n t \, \frac{\partial F_j}{\partial x_i}(t\mathbf{x}) \, x_j + F_i(t\mathbf{x}) , $$
which is continuous on $[0, 1] \times U$. Now we use that $\mathbf{F}$ is closed: $\partial F_j / \partial x_i = \partial F_i / \partial x_j$. So
$$ \frac{\partial \varphi}{\partial x_i}(t, \mathbf{x}) = F_i(t\mathbf{x}) + t \sum_{j=1}^n \frac{\partial F_i}{\partial x_j}(t\mathbf{x}) \, x_j = \frac{d}{dt} \big( t \, F_i(t\mathbf{x}) \big) , $$
where the last step is the product rule and the chain rule in $t$. By @lem:li-differentiate-under and the second fundamental theorem (@thm:ftc-second),
$$ \frac{\partial f}{\partial x_i}(\mathbf{x}) = \int_0^1 \frac{d}{dt} \big( t \, F_i(t\mathbf{x}) \big) \, dt = 1 \cdot F_i(\mathbf{x}) - 0 \cdot F_i(\mathbf{0}) = F_i(\mathbf{x}) . $$
The lemma also says that these partial derivatives are continuous. So $f$ is of class $C^1$ with $\nabla f = \mathbf{F}$.
:::

This theorem is a case of the Poincaré lemma. For the field of @ex:li-test, @eq:li-poincare with $\mathbf{c} = \mathbf{0}$ gives
$$ f(x, y, z) = \int_0^1 \big( t^2 yz \cdot x + (t^2 xz + 2ty) \cdot y + t^2 xy \cdot z \big) \, dt = xyz + y^2 , $$
the same potential.

::: pitfall pit:li-closed-not-enough
A closed field need not be conservative if the set is not star-shaped. The angle field of the next section is closed on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, but its line integral around the unit circle is $2\pi$, not 0. So before you conclude "closed, so conservative", check the set.
:::

::: check chk:li-conservative
1. Is $(e^y, \, x e^y + 1)$ conservative on $\mathbb{R}^2$? If yes, find a potential.
2. Is $(x^2 y, \, x y^2)$ conservative on $\mathbb{R}^2$?
3. Is the set $\{(x, y) : y > x^2\}$ star-shaped? Is it convex?
:::
