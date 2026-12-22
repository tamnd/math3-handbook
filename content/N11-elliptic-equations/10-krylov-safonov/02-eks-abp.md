---
title: Alexandrov's maximum principle
---

## Planes from above

::: definition def:eks-contact (Upper contact set)
Let $U \subset \mathbb{R}^n$ be open and $u \colon U \to \mathbb{R}$. The **upper contact set** of $u$ is
$$ \Gamma^+ = \big\{ y \in U : \text{there is } p \in \mathbb{R}^n \text{ with } u(x) \le u(y) + p \cdot (x - y) \text{ for all } x \in U \big\} . $$ {#eq:eks-contact-set}
:::

At a point of $\Gamma^+$ a plane touches the graph from above, and it stays above the whole graph ([[supporting-hyperplane|a supporting plane]]). If $U$ is convex, these are the points where $u$ agrees with the smallest [[concave-function|concave function]] above it (@fig:eks-contact). If $u$ is differentiable at $y \in \Gamma^+$, then $u(x) - p \cdot x$ has a maximum at $y$, so $p = \nabla u(y)$. If $u$ is of class $C^2$ near $y$, then also $D^2 u(y) \le 0$, which means that no eigenvalue is positive.

::: figure fig:eks-contact {fig=n11-eks-contact width=0.9}
The function $u = 0.8 \sin \pi x + 0.33 \sin 5 \pi x - 0.25 \sin 2 \pi x$ on $(0, 1)$. The dashed line is the smallest concave function above $u$. The thick parts of the graph and of the axis are the upper contact set. The thin line is one tangent at a contact point.
:::

Alexandrov's idea is that a function with a high top must have many contact points, because many planes come to rest on it.

::: lemma lem:eks-contact (Slopes of planes)
Let $U$ be bounded and open with the diameter $d$, and let $u \in C(\bar U) \cap C^1(U)$. Let $m \ge 0$ with $u \le m$ on $\partial U$, and suppose that $M = \max_{\bar U} u - m > 0$. Then
$$ B_{M/d}(0) \subset \nabla u \big( \{ y \in \Gamma^+ : u(y) > m \} \big) . $$ {#eq:eks-slopes}
:::

::: proof
Let $u(x_0) = m + M$ with $x_0 \in U$, and let $|p| < \frac Md$. The function $v(x) = u(x) - p \cdot (x - x_0)$ has a maximum on $\bar U$ at some $y$. We have
$$ u(y) = v(y) + p \cdot (y - x_0) \ge v(x_0) - |p| \, d > m + M - M = m . $$
So $y \notin \partial U$. In $U$ the inequality $v(x) \le v(y)$ says $u(x) \le u(y) + p \cdot (x - y)$. So $y \in \Gamma^+$, and $\nabla u(y) = p$.
:::

In a picture: take a plane with a small slope $p$, start high above the graph, and lower it. It touches the graph first over a point of $U$, not over the boundary, since the slope is too small to reach down to the edge.

## The volume of the slopes

The left side of @eq:eks-slopes has the volume $\omega_n (M/d)^n$. The right side is the image of a set under the map $\nabla u$. How large can an image be?

For $\varphi \in C^1(U; \mathbb{R}^n)$, a measurable set $E \subseteq U$ and a continuous function $g \colon \mathbb{R}^n \to [0, \infty)$
$$ \int_{\varphi(E)} g(p) \, dp \le \int_E g(\varphi(x)) \, |\det D\varphi(x)| \, dx . $$ {#eq:eks-area}
To see this, let $U_0 = \{ \det D\varphi \ne 0 \}$. By @thm:cvar-sard the points outside $U_0$ have an image of measure $0$. By @thm:inverse-function each point of $U_0$ has a ball on which $\varphi$ is a diffeomorphism onto its image, and countably many such balls $V_1, V_2, \dots$ cover $U_0$. Cut $E \cap U_0$ into disjoint measurable parts $E_k \subset V_k$. On each part @thm:cvar-change-of-variables gives equality, and $\varphi(E)$ is the union of the images, up to a null set. The images are measurable by @cor:cvar-c1-measurable. They may overlap, so the sum gives only an inequality.

We use @eq:eks-area with $\varphi = \nabla u$ and $D \varphi = D^2 u$. The equation enters by an inequality between the determinant and the trace. For symmetric matrices $A$ and $M$ with $A > 0$ and $M \ge 0$
$$ \det A \, \det M \le \Big( \frac{\operatorname{tr}(AM)}{n} \Big)^n . $$ {#eq:eks-det-trace}
Indeed $A^{1/2} M A^{1/2} \ge 0$ has the determinant $\det A \det M$ and the trace $\operatorname{tr}(AM)$. The determinant is the product of the eigenvalues, the trace is their sum, and the geometric mean is at most the arithmetic mean.

::: theorem thm:eks-abp (Alexandrov maximum principle)
Let $U$ be bounded and open with the diameter $d$. Let $A$ be measurable with the bounds $a_0$ and $a_1$, and let $c \ge 0$ be measurable. Let $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ and $f_+ \in L^n(U)$ with
$$ -A : D^2 u + cu \le f \qquad \text{almost everywhere in } U . $$ {#eq:eks-subsolution}
Let $m = \max_{\partial U} u_+$. Then
$$ \max_{\bar U} u \le m + C_n \, \frac{d}{a_0} \, \Big( \int_{\{ u > m \}} f_+^n \, dx \Big)^{1/n} , \qquad C_n = \frac{1}{n \, \omega_n^{1/n}} . $$ {#eq:eks-abp}
If $u$ is of class $C^2$ in $U$, it is enough to integrate over $\{ y \in \Gamma^+ : u(y) > m \}$.
:::

This is the **Alexandrov maximum principle**, also with the names of Bakelman and Pucci. The bound has no trace of $a_1$ and no trace of the modulus of continuity of $A$, because the proof never compares $A$ at two points.

::: proof
Let $M = \max u - m > 0$, since there is nothing to show otherwise. Where $u > m \ge 0$ we have $cu \ge 0$, and so $-A : D^2 u \le f_+$ there.

*Functions of class $C^2$.* Let $E = \{ y \in \Gamma^+ : u(y) > m \}$. This set is measurable, because $\Gamma^+$ is closed in $U$: if $y_k \to y$ in $U$ with slopes $p_k = \nabla u(y_k)$, then $p_k \to \nabla u(y)$, and the inequalities pass to the limit. On $E$ the matrix $-D^2 u$ is $\ge 0$. By @lem:eks-contact, @eq:eks-area with $g = 1$, and @eq:eks-det-trace with $\det A \ge a_0^n$
$$ \omega_n \Big( \frac Md \Big)^n \le \int_E |\det D^2 u| \, dx \le \int_E \frac{1}{\det A} \Big( \frac{-A : D^2 u}{n} \Big)^n dx \le \frac{1}{(n a_0)^n} \int_E f_+^n \, dx . $$ {#eq:eks-abp-chain}
Take the root of order $n$.

*Functions in $W^{2,n}$ inside $U$.* Let $0 < \delta < \frac M4$. The set $K = \{ u \ge m + \delta \}$ is a compact subset of $U$, because $u \le m$ on $\partial U$. Choose an open $V$ with $K \subset V \Subset U$. The mollified functions $u_\varepsilon = u * \rho_\varepsilon$ converge to $u$ uniformly on $\bar V$ and in $W^{2,n}(V)$ (@prop:esb-local-approximation). Take $\varepsilon$ so small that $|u_\varepsilon - u| \le \delta$ on $\bar V$. On $\partial V$ we have $u < m + \delta$, so $u_\varepsilon \le m + 2\delta$. The maximum of $u$ lies in $K$, so $\max_{\bar V} u_\varepsilon - (m + 2\delta) \ge M - 3\delta > 0$. We use the first part for $u_\varepsilon$ in $V$, whose diameter is at most $d$, with $m + 2\delta$ in the place of $m$. At points of the new set $E_\varepsilon$ we have $u_\varepsilon > m + 2\delta$, so $u > m + \delta$. So almost everywhere on $E_\varepsilon$
$$ 0 \le -A : D^2 u_\varepsilon \le f_+ + |A : D^2 (u - u_\varepsilon)| \le f_+ + C \, |D^2 u - D^2 u_\varepsilon| $$
with $C = \sqrt n \, a_1$. Now @eq:eks-abp-chain and Minkowski's inequality give
$$ \omega_n^{1/n} \, \frac{M - 3\delta}{d} \le \frac{1}{n a_0} \Big( \lVert f_+ \rVert_{L^n(\{ u > m \})} + C \, \lVert D^2 u - D^2 u_\varepsilon \rVert_{L^n(V)} \Big) . $$
Let first $\varepsilon \to 0$ and then $\delta \to 0$.
:::

The last part shows why the space is $W^{2,n}$: the error of the mollification must go to $0$ in $L^n$. It also shows what is not needed. We do not suppose that $D^2 u$ is in $L^n$ up to the boundary, and the boundary of $U$ is arbitrary.

::: example ex:eks-ball (The ball)
Let $u = 1 - |x|^2$ in $U = B_1$. It is concave, so every point is a contact point. The slopes $\nabla u = -2x$ fill the ball $B_2$, whose volume is $2^n \omega_n$. On the other side $|\det D^2 u| = 2^n$, and the integral over $B_1$ is the same number. @eq:eks-slopes promises only the ball of radius $\frac Md = \frac12$. So @eq:eks-abp is not sharp for this function: with $A = I$ and $f = 2n$ its right side is $C_n \cdot 2 \cdot 2n \, \omega_n^{1/n} = 4$, and the maximum is $1$. In dimension $1$ the constant can be halved (@exr:eks-one-dimension).
:::

A function with two maxima shows that the contact set can have a hole (@fig:eks-slopes).

::: figure fig:eks-slopes {fig=n11-eks-slopes width=0.9}
The function $u = (1 - |x|^2)(1 + 2.2 \, x_1^2)$ in the unit disc has two maxima. (a) Its upper contact set is the disc without the white ellipse, where no plane touches from above. The two shades mark its left and right halves. (b) The slopes $\nabla u$ on the two halves, with the same shades. The small circle has the radius $\frac Md$ of @lem:eks-contact.
:::

::: example ex:eks-bumps (No bound with a small exponent)
Can another norm of $f$ replace the $L^n$ norm? Let $\varphi \in C_c^\infty(B_1)$ with $0 \le \varphi \le 1$ and $\varphi(0) = 1$, and let $u_\varepsilon(x) = \varphi(x / \varepsilon)$. Then $\max u_\varepsilon = 1$, but
$$ \lVert \Delta u_\varepsilon \rVert_{L^p(B_1)} = \varepsilon^{\frac np - 2} \, \lVert \Delta \varphi \rVert_{L^p(B_1)} \to 0 \qquad \text{for } p < \tfrac n2 . $$
So even for the Laplace operator there is no bound with $p < \frac n2$. For $-\Delta$ each $p > \frac n2$ is enough, because then $W^{2,p}$ lies in $C(\bar U)$ (@thm:esm-embedding and @thm:ecz-solvability). For a constant that depends on $A$ only by $a_0$ and $a_1$, the exponent cannot be smaller than $n$ by a fixed amount: @prop:eks-nonuniqueness excludes each $p < n$ if $\frac{a_1}{a_0}$ is large.
:::

## With a drift

::: proposition prop:eks-abp-drift (Bounded drift)
Let $U$, $A$, $c$, $u$ and $m$ be as in @thm:eks-abp, let $b \colon U \to \mathbb{R}^n$ be measurable and bounded, and let $-A : D^2 u + b \cdot \nabla u + cu \le f$ almost everywhere in $U$ with $f_+ \in L^n(U)$. Then
$$ \max_{\bar U} u \le m + C d \, \lVert f_+ \rVert_{L^n(U)} , $$ {#eq:eks-abp-drift}
where $C$ depends only on $n$, $a_0$ and $\lVert b \rVert_{L^n(U)}$.
:::

The proof is @exr:eks-drift. It uses @eq:eks-area with $g(p) = (|p|^n + \mu^n)^{-1}$. This weight makes large slopes cheap, and it is here that the general form of @eq:eks-area pays.

::: check chk:eks-abp
1. Find $\Gamma^+$ for $u(x) = |x|^2$ in $B_1$, and for $u(x) = x_1$.
2. Where does the proof of @thm:eks-abp use $c \ge 0$?
3. Use @thm:eks-abp for $-u$ to get a lower bound of $u$ if $-A : D^2 u + cu \ge f$.
4. Let $-A : D^2 u \le f$ with $u = 0$ on $\partial U$, and let $f > 0$ only on a set $E$, with $f \le 1$. Bound $u$ by $|E|$.
:::
