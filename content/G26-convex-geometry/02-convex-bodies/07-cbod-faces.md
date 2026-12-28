---
title: Faces, normals and exposed points
---

## The face as a derivative

The face $F(K, u)$ from @def:cbod-support-function is compact, convex and not empty, so it is a convex body with its own support function. That support function is a derivative of $h_K$.

::: proposition prop:cbod-face-support (Support function of a face) {lean="none: Mathlib does not have the support function of a convex body"}
Let $K$ be a convex body and $u \ne 0$. For all $v \in \mathbb{R}^n$,
$$ h_{F(K, u)}(v) = h_K'(u; v) = \lim_{t \downarrow 0} \frac{h_K(u + tv) - h_K(u)}{t} . $$ {#eq:cbod-face-support}
:::

::: proof
The limit exists by @prop:cbod-directional. Write $h = h_K$. If $x \in F(K, u)$ and $t > 0$, then $h(u + tv) \ge \langle x, u + tv \rangle = h(u) + t\langle x, v \rangle$. So $h'(u; v) \ge \langle x, v \rangle$, and the maximum over $x$ gives $h'(u; v) \ge h_{F(K, u)}(v)$.

For the other inequality take $t > 0$ so small that $u + tv \ne 0$, and a point $x_t \in F(K, u + tv)$. Then
$$ h(u + tv) = \langle x_t, u \rangle + t \langle x_t, v \rangle \le h(u) + t \langle x_t, v \rangle . $$
Take $t_k \downarrow 0$ such that $x_{t_k}$ converges to a point $x \in K$. Then $\langle x, u \rangle = \lim h(u + t_k v) = h(u)$, since $h$ is continuous, so $x \in F(K, u)$. The last display gives $h'(u; v) \le \langle x, v \rangle \le h_{F(K, u)}(v)$.
:::

::: corollary cor:cbod-face-sum (Faces of a sum) {lean="none: Mathlib does not have the support function of a convex body"}
For convex bodies $K$ and $L$ and $u \ne 0$, $F(K + L, u) = F(K, u) + F(L, u)$.
:::

::: proof
By @prop:cbod-support-rules, $h_{K + L} = h_K + h_L$, so the directional derivatives add. By @eq:cbod-face-support the two sides have the same support function, and @thm:cbod-support gives equality.
:::

In the plane this is the rule of @ex:cbod-triangle-hexagon. An edge of $K + L$ with outer normal $u$ is the sum of the faces in the direction $u$, and each face is an edge or a corner.

::: corollary cor:cbod-gradient (Smooth points of the support function) {lean="none: Mathlib does not have the support function of a convex body"}
Let $K$ be a convex body and $u \ne 0$. Then $h_K$ has a derivative at $u$ if and only if $F(K, u)$ is a single point $x$, and then $\nabla h_K(u) = x$. The set of unit vectors $u$ where this fails has the measure $\sigma = 0$.
:::

::: proof
If $F(K, u) = \{x\}$, then $h_K'(u; v) = \langle x, v \rangle$ for all $v$. In particular the two one-sided partial derivatives in each coordinate agree, so all partial derivatives exist. By @thm:cbod-differentiable-ae, part 1, $h_K$ has a derivative at $u$, and it is $x$. Conversely, if $h_K$ has a derivative at $u$, then $h_{F(K, u)}(v) = \langle \nabla h_K(u), v \rangle$, which is the support function of the point $\nabla h_K(u)$. By @thm:cbod-support, $F(K, u) = \{\nabla h_K(u)\}$.

By @thm:cbod-differentiable-ae, part 2, the set $N$ of points where $h_K$ has no derivative is a Borel null set. Since $F(K, \lambda u) = F(K, u)$ for $\lambda > 0$, $N$ is a cone. By @thm:cvar-polar, $\operatorname{vol}(N \cap B) = \frac1n \sigma(N \cap S^{n-1})$, so $\sigma(N \cap S^{n-1}) = 0$.
:::

## Normal cones

::: definition def:cbod-normal-cone (Normal cone) {lean="none: Mathlib has no normal cone of a convex set"}
The *normal cone* of a convex body $K$ at a point $x \in K$ is $N(K, x) = \{ u : \langle x, u \rangle = h_K(u) \}$. For $u \ne 0$ the condition says that $x \in F(K, u)$.
:::

The set $N(K, x)$ is a closed convex cone. It is $\{0\}$ when $x$ is an interior point. At a corner of a polygon it is the angle between the outer normals of the two edges at the corner. At a point where the boundary is smooth it is a ray.

::: example ex:cbod-ellipse-normals (Normals of an ellipse)
Let $K = \{ x : x_1^2/a^2 + x_2^2/b^2 \le 1 \}$. By @ex:cbod-support-examples, $h_K(u) = (a^2 u_1^2 + b^2 u_2^2)^{1/2}$, which has a derivative at each $u \ne 0$. By @cor:cbod-gradient, $F(K, u)$ is the single point $\nabla h_K(u) = (a^2 u_1, b^2 u_2)/h_K(u)$. Solve for $u$: a boundary point $x$ has the normal cone $N(K, x) = \{ \lambda (x_1/a^2, x_2/b^2) : \lambda \ge 0 \}$. For $a \ne b$ this normal line passes through the centre only at the four ends of the axes.
:::

## Exposed points and Straszewicz' theorem

::: definition def:cbod-exposed (Exposed face and exposed point) {lean="none: Mathlib has IsExposed and Set.exposedPoints"}
An **exposed face** of a convex body $K$ is a set $F(K, u)$ with $u \ne 0$. A point $x \in K$ is an **exposed point** if $\{x\} = F(K, u)$ for some $u \ne 0$. We write $\operatorname{exp} K$ for the set of exposed points.
:::

An exposed point is an extreme point (@sec:cvxh-extreme), as in @exr:cvxh-exposed. Let $\{x\} = F(K, u)$ and $x = \frac12(y + z)$ with $y, z \in K$. Then $\langle y, u \rangle$ and $\langle z, u \rangle$ are at most $h_K(u)$ and have the mean $h_K(u)$, so both lie in $F(K, u)$, and $y = z = x$. The converse fails (@fig:cbod-exposed).

::: example ex:cbod-stadium (A stadium)
Let $K = \operatorname{conv}\big( B((-1, 0), 1) \cup B((1, 0), 1) \big) = [-1, 1] \times \{0\} + B$, with $h_K(u) = |u_1| + |u|$. Its boundary consists of two segments on the lines $x_2 = \pm 1$ and two half circles. The point $p = (1, 1)$ is extreme: if $p = \frac12(y + z)$ with $y, z \in K$, then $y_2 = z_2 = 1$, and $K \cap \{x_2 = 1\} = [-1, 1] \times \{1\}$ forces $y = z = p$. But $\langle p, u \rangle = u_1 + u_2$ equals $|u_1| + |u|$ only if $u_1 = 0$ and $u_2 \ge 0$. So $N(K, p)$ is the ray of $e_2$, and the only exposed face that holds $p$ is the segment $F(K, e_2) = [-1, 1] \times \{1\}$. The four points $(\pm 1, \pm 1)$ are extreme and not exposed.

An exposed face of an exposed face need not be an exposed face of $K$. Here $F(F(K, e_2), e_1) = \{(1, 1)\}$, and this set is not $F(K, u)$ for any $u$.
:::

::: figure fig:cbod-exposed {fig=g26-cbod-exposed width=0.75}
The stadium $[-1, 1] \times \{0\} + B$. The four hollow points $(\pm 1, \pm 1)$, where a segment meets a half circle, are extreme but not exposed. The only supporting line through $(1, 1)$ is the line $x_2 = 1$, and it touches the whole upper segment. Each other point of the half circles is exposed.
:::

::: pitfall pit:cbod-faces-exposed
Some books call a convex subset $F$ of $K$ a face if each segment of $K$ whose relative interior meets $F$ lies in $F$. Each exposed face is a face in this sense, but not conversely: $\{(1, 1)\}$ is a face of the stadium and not an exposed face.
:::

In the stadium the exposed points are dense in the extreme points. **Straszewicz' theorem** says this for each body [@straszewicz1935].

::: theorem thm:cbod-straszewicz (Straszewicz' theorem) {lean="none: Mathlib does not have Straszewicz' theorem"}
Let $K$ be a convex body. Then $K = \operatorname{conv}(\overline{\operatorname{exp} K})$, so $K$ is the closure of the convex hull of its exposed points, and each extreme point of $K$ is a limit of exposed points.
:::

::: proof
First, a point $x \in K$ farthest from a point $c$ is exposed. If $x = c$, then $K = \{c\}$. Otherwise let $u = x - c$. For $y \in K$, the Cauchy-Schwarz inequality gives $\langle y - c, u \rangle \le |y - c| |u| \le |u|^2 = \langle x - c, u \rangle$, so $x \in F(K, u)$. If $y \in F(K, u)$, then equality holds throughout, so $y - c = u$ and $y = x$.

Let $E = \overline{\operatorname{exp} K} \subseteq K$, a compact set, and $M = \operatorname{conv} E$. By @cor:cvxh-hull-compact $M$ is compact, and $M \subseteq K$. Let $x \in K \setminus M$. By @thm:cvxh-separation there is a unit vector $u$ with $\alpha = \langle x, u \rangle > \beta = \max_M \langle \cdot, u \rangle$. Let $D$ be the diameter of $K$, $t > D^2 / (2(\alpha - \beta))$ and $c = x - tu$. A point $y \in K$ farthest from $c$ is exposed, so $y \in M$ and
$$ |y - c|^2 = |y - x|^2 + 2t \langle y - x, u \rangle + t^2 \le D^2 + 2t(\beta - \alpha) + t^2 < t^2 = |x - c|^2 . $$
This contradicts the choice of $y$. So $K = M$.

Let $x$ be an extreme point of $K$. Then $x = \sum_{i=1}^m \lambda_i z_i$ with $z_i \in E$ and $\lambda_i > 0$. If $m = 1$, then $x = z_1$. If $m \ge 2$, then $x = \lambda_1 z_1 + (1 - \lambda_1) y$ with $y = \sum_{i \ge 2} \lambda_i z_i / (1 - \lambda_1) \in K$, and $x$ extreme gives $z_1 = x$. So $x \in E$. Finally, a convex combination of limits of exposed points is a limit of convex combinations of exposed points. So $M \subseteq \overline{\operatorname{conv}(\operatorname{exp} K)} \subseteq M$, since $M$ is closed.
:::

::: check chk:cbod-faces

1. Find $F(C, u)$ for the square $C = [-1, 1]^2$ and $u = (1, 0)$ and $u = (1, 1)$.
2. Is the corner $(1, 0)$ of the half-disc $D^+$ an exposed point?
3. Find $\nabla h_B(u)$ for $u \ne 0$, and check @cor:cbod-gradient for the ball.
:::
