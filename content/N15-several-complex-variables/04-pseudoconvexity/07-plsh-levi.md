---
title: The Levi condition
---

At a smooth boundary we can read pseudoconvexity from second derivatives. We return to the number $c$ of Section 4.1.

::: definition def:plsh-defining (Defining function of a boundary) {lean="none: not in Mathlib"}
Let $\Omega \subsetneq \mathbb{C}^n$ be open, $p \in \partial\Omega$ and $k \ge 2$. A real function $\rho \in C^k(U)$ on an open neighborhood $U$ of $p$ is a **defining function of the boundary** near $p$ if
$$ \Omega \cap U = \{ z \in U : \rho(z) < 0 \} \qquad \text{and} \qquad d\rho \ne 0 \text{ at each point of } U . $$ {#eq:plsh-defining}
If there is one for each $p \in \partial\Omega$, then $\Omega$ has a *boundary of class $C^k$*. Write $\rho_j = \partial_j \rho$. A vector $w \in \mathbb{C}^n$ is a *complex tangent vector* at $p$ if
$$ \sum_{j=1}^n \rho_j(p) \, w_j = 0 . $$ {#eq:plsh-tangent}
:::

Since $d\rho \ne 0$, we have $\partial\Omega \cap U = \{ \rho = 0 \}$. The complex tangent vectors form a complex subspace of dimension $n - 1$. The real tangent space of $\partial\Omega$ at $p$ has dimension $2n - 1$, and the complex tangent vectors are the $w$ for which $w$ and $iw$ both lie in it.

::: lemma lem:plsh-change (Change of the defining function) {lean="none: not in Mathlib"}
Let $\rho$ and $\tilde\rho$ be defining functions of the boundary near $p$. Then there is a number $h > 0$ with $\tilde\rho_j(p) = h \rho_j(p)$ for all $j$, and
$$ L_{\tilde\rho}(p; w) = h \, L_\rho(p; w) \qquad \text{for each complex tangent vector } w \text{ at } p . $$ {#eq:plsh-change}
:::

::: proof
By @thm:inverse-function and @rem:inv-ck there are real coordinates $(x, s)$ of class $C^2$ near $p$ with $s = \rho$. In them $\tilde\rho(x, 0) = 0$. So $\tilde\rho = h \rho$ with $h(x, s) = \int_0^1 \partial_s \tilde\rho(x, \theta s) \, d\theta$, which is of class $C^1$. Since $d\tilde\rho \ne 0$, and since both functions are negative on the same side, $h > 0$ at $p$. We have $\bar\partial_k \tilde\rho = h \, \bar\partial_k \rho + \rho \, \bar\partial_k h$. The function $\bar\partial_k h$ is continuous and $\rho(p) = 0$, so the last product has at $p$ the derivative $\partial_j \rho(p) \, \bar\partial_k h(p)$. Hence at $p$
$$ \tilde\rho_{j \bar k} = h \rho_{j \bar k} + \partial_j h \, \bar\partial_k \rho + \partial_j \rho \, \bar\partial_k h . $$
Multiply by $w_j \bar w_k$ and take the sum. By @eq:plsh-tangent the last two terms give 0.
:::

We say that $\Omega$ satisfies the *Levi condition* at $p$ if $L_\rho(p; w) \ge 0$ for all complex tangent vectors $w$ at $p$. By the lemma it does not matter which $\rho$ we take. For the domain @eq:plsh-model the tangent vectors at 0 are $(s, 0)$, and the Levi form there is $c \lvert s \rvert^2$. The number $\alpha$ does not occur. @fig:plsh-levi shows the two signs.

::: figure fig:plsh-levi {fig=n15-plsh-levi width=0.95 panels=2}
The domain $\operatorname{Re} w + c \lvert z \rvert^2 < 0$ in the plane of $\lvert z \rvert$ and $\operatorname{Re} w$, for $\operatorname{Im} w = 0$. The horizontal segments are discs with fixed $w$. Left: $c = 1$. The disc through the boundary point 0 lies outside. Right: $c = -1$. Discs in the domain move up to the point 0, while their boundary circles stay inside.
:::

## The distance function is smooth near the boundary

::: lemma lem:plsh-distance (Signed distance) {lean="none: not in Mathlib"}
Let $\Omega \subsetneq \mathbb{C}^n$ have a boundary of class $C^k$, $k \ge 2$. Let $s(z)$ be the distance of $z$ to $\partial\Omega$ if $z \notin \Omega$, and minus this distance if $z \in \Omega$. Then $s \in C^k(W)$ for an open set $W \supseteq \partial\Omega$, and the gradient of $s$ has length 1 on $W$. So $s$ is a defining function of the boundary near each $p \in \partial\Omega$, and $d_\Omega = -s$ on $\Omega \cap W$.
:::

::: proof
Let $\nu(q)$ be the outer unit normal vector at $q \in \partial\Omega$, the gradient of $\rho$ divided by its length. It is of class $C^{k-1}$. Near $p \in \partial\Omega$ let $x(u)$, $u \in \mathbb{R}^{2n-1}$, be a parametrization of $\partial\Omega$ of class $C^k$. The map
$$ \Phi(u, \sigma) = x(u) + \sigma \, \nu(x(u)) $$ {#eq:plsh-normal-map}
is of class $C^{k-1}$, and its derivative is invertible for $\sigma = 0$. By @thm:inverse-function and @rem:inv-ck it has near $p$ an inverse $z \mapsto (u(z), \sigma(z))$ of class $C^{k-1}$. Let $z$ be near $p$, and let $q$ be a point of $\partial\Omega$ with the least distance to $z$. Then $\lvert q - p \rvert \le 2 \lvert z - p \rvert$, so $q = x(u)$ with $u$ near $u(p)$. The function $\lvert z - x(u) \rvert^2$ has a minimum there, so $z - q$ is orthogonal to the tangent space. Hence $z = \Phi(u, \sigma)$ with $\lvert \sigma \rvert = \lvert z - q \rvert$. The sign of $\sigma$ is the sign of $\rho$, because $\rho$ increases along $\nu$. So $s = \sigma$ near $p$, and $s$ is of class $C^{k-1}$.

We have lost one derivative, and we get it back from the gradient. The function $s$ satisfies $\lvert s(z) - s(z') \rvert \le \lvert z - z' \rvert$ for near points, since a segment from $\Omega$ to the complement meets $\partial\Omega$. So its gradient has length at most 1. Along the line $\sigma \mapsto \Phi(u, \sigma)$ in the direction of the unit vector $\nu$ the derivative of $s$ is 1. Hence the gradient of $s$ at $z$ is $\nu(x(u(z)))$. This is of class $C^{k-1}$ in $z$, so $s$ is of class $C^k$.
:::

## The theorem

::: theorem thm:plsh-levi (Levi condition) {lean="none: not in Mathlib"}
Let $\Omega \subsetneq \mathbb{C}^n$ be open, bounded or not, with a boundary of class $C^2$. Then $\Omega$ is pseudoconvex if and only if for each $p \in \partial\Omega$ and one (so each) defining function $\rho$ of the boundary near $p$
$$ \sum_{j, k = 1}^n \rho_{j \bar k}(p) \, w_j \bar w_k \ge 0 \qquad \text{for all } w \in \mathbb{C}^n \text{ with } \sum_{j=1}^n \rho_j(p) \, w_j = 0 . $$ {#eq:plsh-levi-condition}
:::

One direction is a limit: the Levi form of $-\log d_\Omega$ at points $z \to p$. In the other direction the condition holds on $\partial\Omega$ only, and we need an inequality at points inside. If the inequality fails at $z$, we take the small disc through $z$ on which it fails, and move it by a vector to the nearest boundary point. The new disc touches $\partial\Omega$ from inside, and the Levi condition forbids this.

::: proof
Let $W$ and $s$ be as in @lem:plsh-distance. By @lem:plsh-change we can use $\rho = s$ at each $p$.

**Pseudoconvexity implies the condition.** By @thm:plsh-pseudoconvex $-\log(-s) = -\log d_\Omega$ is plurisubharmonic on $\Omega \cap W$. By @eq:plsh-levi-chi, for $z \in \Omega \cap W$ and $w \in \mathbb{C}^n$,
$$ \frac{1}{d_\Omega(z)} \, L_s(z; w) + \frac{1}{d_\Omega(z)^2} \, \Bigl\lvert \sum_j s_j(z) \, w_j \Bigr\rvert^2 \ge 0 . $$ {#eq:plsh-log-distance}
Let $w$ be a complex tangent vector at $p$. For $z \in \Omega$ near $p$ let $w(z)$ be the orthogonal projection of $w$ to the space of all $w'$ with $\sum_j s_j(z) w_j' = 0$. Then $L_s(z; w(z)) \ge 0$ by @eq:plsh-log-distance. For $z \to p$ we have $w(z) \to w$, and so $L_s(p; w) \ge 0$.

**The condition implies pseudoconvexity.** By part 1 of @cor:plsh-local it is enough that $-\log d_\Omega$ is plurisubharmonic on $\Omega \cap W$. Suppose that it is not. By @prop:plsh-levi-form there are $z \in \Omega \cap W$ and $w \in \mathbb{C}^n$ such that $c = \partial_\tau \bar\partial_\tau \log d_\Omega(z + \tau w)$ is positive at $\tau = 0$. Taylor's formula (@thm:taylor-second-order-rn) gives numbers $A, B \in \mathbb{C}$ with
$$ \log d_\Omega(z + \tau w) = \log d_\Omega(z) + \operatorname{Re}(A \tau + B \tau^2) + c \lvert \tau \rvert^2 + o(\lvert \tau \rvert^2) . $$ {#eq:plsh-taylor}
Let $z_0 \in \partial\Omega$ with $\lvert z_0 - z \rvert = d_\Omega(z)$, and put
$$ \gamma(\tau) = z + \tau w + (z_0 - z) \, e^{A \tau + B \tau^2} . $$ {#eq:plsh-touching}
This is holomorphic in $\tau$ with $\gamma(0) = z_0$. The point $z + \tau w$ has the distance $d_\Omega(z + \tau w)$ to the complement, and $\gamma(\tau)$ is at the distance $d_\Omega(z) \, \lvert e^{A \tau + B \tau^2} \rvert$ from it. By @eq:plsh-taylor the first number is the second one times $e^{c \lvert \tau \rvert^2 + o(\lvert \tau \rvert^2)}$. So with $c' = \frac12 c \, d_\Omega(z) > 0$ we have $\gamma(\tau) \in \Omega$ and $d_\Omega(\gamma(\tau)) \ge c' \lvert \tau \rvert^2$ for all small $\tau \ne 0$. The function $g(\tau) = s(\gamma(\tau))$ is of class $C^2$ near 0 with $g(0) = 0$ and $g(\tau) \le -c' \lvert \tau \rvert^2$. It has a maximum at 0, so $\partial_\tau g(0) = \sum_j s_j(z_0) \gamma_j'(0) = 0$. Hence $\gamma'(0)$ is a complex tangent vector at $z_0$. The means of $g$ over small circles give $\partial_\tau \bar\partial_\tau g(0) \le -c'$. By @eq:plsh-levi-map this number is $L_s(z_0; \gamma'(0))$, which is $\ge 0$ by the Levi condition. This is a contradiction.
:::

::: example ex:plsh-spheres (A sphere from its two sides)
For the ball $\lvert z \rvert < R$ take $\rho = \lvert z \rvert^2 - R^2$ with $L_\rho = \lvert w \rvert^2$. The condition holds, and the form is positive for $w \ne 0$. The outside $\lvert z \rvert > R$ has the defining function $R^2 - \lvert z \rvert^2$ with the form $-\lvert w \rvert^2$. For $n \ge 2$ there are complex tangent vectors $w \ne 0$, so the condition is false at each point. This is the result of Section 4.1 for the inner sphere of the shell. For $n = 1$ the only complex tangent vector is 0, so the condition is empty, and it holds for each boundary of class $C^2$ in $\mathbb{C}$.
:::

## Strongly pseudoconvex points

::: definition def:plsh-strong (Strongly pseudoconvex) {lean="none: not in Mathlib"}
Let $\Omega$ have a boundary of class $C^2$ near $p \in \partial\Omega$. The point $p$ is *strongly pseudoconvex* if $L_\rho(p; w) > 0$ for all complex tangent vectors $w \ne 0$ at $p$. A **strongly pseudoconvex domain** is a bounded open set with a boundary of class $C^2$ such that all its boundary points are strongly pseudoconvex.
:::

By @lem:plsh-change this does not depend on $\rho$, and by @thm:plsh-levi a strongly pseudoconvex domain is pseudoconvex. If a pseudoconvex domain has a boundary of class $C^2$, then its boundary points that are not strongly pseudoconvex are called *weakly pseudoconvex*, or *weak points*.

::: lemma lem:plsh-strong (A strictly plurisubharmonic defining function) {lean="none: not in Mathlib"}
Let $\Omega$ have a boundary of class $C^k$, $k \ge 2$.

1. If $p \in \partial\Omega$ is strongly pseudoconvex and $\rho$ is a defining function near $p$, then for each large $A$ the function $\rho + A \rho^2$ is a defining function near $p$ whose Levi form is positive definite near $p$.
2. If $\Omega$ is a strongly pseudoconvex domain, then there are a neighborhood $W$ of $\partial\Omega$ and one function $\rho \in C^k(W)$ that is strictly plurisubharmonic on $W$ and is a defining function near each boundary point.
:::

::: proof
*Part 1.* Near $p$ the function $\rho + A \rho^2 = \rho (1 + A \rho)$ has the sign of $\rho$. By @eq:plsh-levi-chi its Levi form at $p$ is $L_\rho(p; w) + 2A \, \lvert \sum_j \rho_j(p) w_j \rvert^2$. On the compact set of all $w$ with $\lvert w \rvert = 1$ and $L_\rho(p; w) \le 0$ the second term has a positive minimum, since these $w$ are not complex tangent vectors. So the form is positive definite for all large $A$, and then also at all points near $p$.

*Part 2.* Take $\rho = s$ from @lem:plsh-distance, and repeat the argument on the compact set of all $(p, w)$ with $p \in \partial\Omega$, $\lvert w \rvert = 1$ and $L_s(p; w) \le 0$.
:::

::: proposition prop:plsh-narasimhan (Convex in other coordinates) {lean="none: not in Mathlib"}
Let $p \in \partial\Omega$ be a strongly pseudoconvex point. Then there are an open neighborhood $U$ of $p$, a biholomorphic map $\Psi$ from $U$ to a ball $B$, and a real function $\tilde\rho \in C^2(B)$ with positive definite real Hessian matrices, such that $\Psi(\Omega \cap U) = \{ \zeta \in B : \tilde\rho(\zeta) < 0 \}$. In particular $\Psi(\Omega \cap U)$ is convex.
:::

::: proof
Let $p = 0$, and take a defining function $\rho$ as in part 1 of the lemma. Taylor's formula at 0 is
$$ \rho(z) = \operatorname{Re} \Bigl( 2 \sum_j \rho_j z_j + \sum_{j, k} \rho_{jk} z_j z_k \Bigr) + L_\rho(0; z) + o(\lvert z \rvert^2) , $$ {#eq:plsh-second-order}
where $\rho_j = \partial_j \rho(0)$ and $\rho_{jk} = \partial_j \partial_k \rho(0)$. We may assume $\rho_1 \ne 0$. Let $\zeta_1$ be the holomorphic polynomial in the large brackets, and let $\zeta_j = z_j$ for $j \ge 2$. The complex derivative of this map $\Psi$ at 0 has the determinant $2 \rho_1 \ne 0$. By @thm:hsev-inverse $\Psi$ is biholomorphic near 0. Let $M$ be the derivative of $\Psi^{-1}$ at 0. Then $\tilde\rho = \rho \circ \Psi^{-1}$ satisfies $\tilde\rho(\zeta) = \operatorname{Re} \zeta_1 + L_\rho(0; M \zeta) + o(\lvert \zeta \rvert^2)$. So the Hessian matrix of $\tilde\rho$ at 0 is the matrix of the real quadratic form $2 L_\rho(0; M \zeta)$, which is positive definite. By continuity it is positive definite on a small ball $B$ around 0. By @prop:ext-convex-hessian $\tilde\rho$ is convex on $B$. Let $U = \Psi^{-1}(B)$.
:::

::: example ex:plsh-ellipsoid (An ellipsoid with weak points)
Let $E = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ with $\rho = \lvert z \rvert^2 + \lvert w \rvert^4 - 1$. For a vector $(s, t)$ the Levi form is $\lvert s \rvert^2 + 4 \lvert w \rvert^2 \lvert t \rvert^2 \ge 0$, so $E$ is pseudoconvex. The complex tangent vectors at a boundary point satisfy
$$ \bar z s + 2 \lvert w \rvert^2 \bar w t = 0 , \qquad \text{so} \quad (s, t) = \lambda \, (-2 \lvert w \rvert^2 \bar w , \bar z) . $$
Let $x = \lvert w \rvert^2$, so that $\lvert z \rvert^2 = 1 - x^2$. For $\lambda = 1$ the form is $4x^3 + 4x(1 - x^2) = 4x$ and the square of the length is $1 - x^2 + 4x^3$. So at the unit vectors
$$ L_\rho = \frac{4x}{1 - x^2 + 4x^3} , \qquad 0 \le x \le 1 . $$ {#eq:plsh-ellipsoid}
This is 0 exactly for $x = 0$. The points $(z, 0)$ with $\lvert z \rvert = 1$ are not strongly pseudoconvex, and all other boundary points are. See @fig:plsh-ellipsoid.
:::

::: figure fig:plsh-ellipsoid {fig=n15-plsh-ellipsoid width=0.95 panels=2}
Left: the domain $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The marked point stands for the circle of weak points. Right: the Levi form at unit complex tangent vectors as a function of $x = \lvert w \rvert^2$. It is 0 at $x = 0$ and 1 at $x = 1$, with a maximum of about 1.614 near $x = 0.545$.
:::

::: example ex:plsh-triangle (A domain without a smooth boundary)
The Hartogs triangle $T$ of @eq:dhol-triangle is a domain of holomorphy, so it is pseudoconvex. But no real function $\rho$ of class $C^1$ near 0 satisfies $T \cap U = \{ \rho < 0 \}$ and $d\rho(0) \ne 0$. If it did, there would be $h$ with $d\rho(0) h < 0$. Then $\epsilon h \in T$ for small $\epsilon > 0$, and so $-\epsilon h \in T$, because $T = -T$. But $d\rho(0)(-h) > 0$ gives $-\epsilon h \notin T$. So @thm:plsh-levi does not apply to $T$.
:::

## Two results without proof

At a weak point @prop:plsh-narasimhan can fail. Kohn and Nirenberg studied an example in 1973 [@kohnnirenberg1973]. In the form of Kolář [@kolar2007] it is
$$ D = \Bigl\{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w > \lvert z \rvert^8 + \tfrac{15}{7} \lvert z \rvert^2 \operatorname{Re} z^6 \Bigr\} . $$ {#eq:plsh-kohn-nirenberg}
The Levi form at tangent vectors is $\bigl( 16 \lvert z \rvert^6 + 15 \operatorname{Re} z^6 \bigr) \lvert s \rvert^2 \ge \lvert z \rvert^6 \lvert s \rvert^2$, so $D$ is pseudoconvex, and only the points with $z = 0$ are weak. *Stated*: no function $h$ that is holomorphic near 0 has a zero set that meets $\overline D$ in the point 0 only. So no biholomorphic change of coordinates makes $D$ strictly convex near 0.

The second result is global. By @thm:plsh-exhaustion each pseudoconvex domain has a strictly plurisubharmonic function that goes to $\infty$ at the boundary. *Stated*: let $\Omega$ be bounded and pseudoconvex with a boundary of class $C^2$. Then there are a function $\rho < 0$ on $\Omega$ that is a defining function near the whole boundary, and an $\eta$ with $0 < \eta < 1$, such that $-(-\rho)^\eta$ is strictly plurisubharmonic on $\Omega$. This is a bounded exhaustion, with the value 0 at the boundary. Diederich and Fornaess proved it in 1977 [@diederichfornaess1977]. Nothing in this book rests on these two results.

::: check chk:plsh-levi
1. Find the complex tangent vectors at the point $(1, 0)$ of the sphere in $\mathbb{C}^2$, and compare them with the line in Section 4.1.
2. In the proof of @thm:plsh-levi, where do we use that the boundary is of class $C^2$, and not only of class $C^1$?
3. Let $\Omega \subset \mathbb{C}^2$ be given by $\operatorname{Re} w < 0$. Is it pseudoconvex? Are its boundary points strongly pseudoconvex?
:::
