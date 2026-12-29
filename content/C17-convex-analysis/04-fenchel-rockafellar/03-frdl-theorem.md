---
title: The Fenchel-Rockafellar theorem
---

Return to the parabola of the chapter opening, $f(x) = \frac12 (x - 2)^2$, and to $g(x) = \lvert x \rvert$. The conjugates are $f^*(y) = 2y + \frac12 y^2$ and $g^* = \iota_{[-1, 1]}$. So the dual value $-f^*(y) - g^*(-y)$ is $-2y - \frac12 y^2$ on $[-1, 1]$, and $-\infty$ off it. Its maximum $\frac32$, at $y = -1$, is the primal value $f(1) + g(1)$. At the slope $-\frac12$ the value is only $\frac78$ (@fig:frdl-fenchel). This section proves the equality for a composite problem in normed spaces.

In this section $X$ and $Z$ are normed spaces, $A \colon X \to Z$ is a continuous linear map, and $A^* \colon Z^* \to X^*$ is its adjoint, $\langle x, A^* y \rangle = \langle A x, y \rangle$. Conjugates are taken in the dual pairs $(X, X^*)$ and $(Z, Z^*)$.

## The theorem

::: theorem thm:frdl-fenchel-rockafellar (Fenchel-Rockafellar duality) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f \colon X \to (-\infty, +\infty]$ and $g \colon Z \to (-\infty, +\infty]$ be proper and convex. Put
$$ p = \inf_{x \in X} \big( f(x) + g(A x) \big) , \qquad d = \sup_{y \in Z^*} \big( -f^*(A^* y) - g^*(-y) \big) . $$ {#eq:frdl-fr-values}
Then $d \le p$. Suppose that there is an $x_0 \in \operatorname{dom} f$ such that $g$ is finite and continuous at $A x_0$. Then $d = p$, and the supremum $d$ is a maximum. If $p$ is finite, a maximizer $\bar y$ satisfies $-f^*(A^* \bar y) - g^*(-\bar y) = p$. If $p = -\infty$, then every $y$ gives the value $-\infty$.
:::

::: proof
Take the perturbation function $F(x, u) = f(x) + g(A x - u)$ on $X \times Z$, with $U = Z$ and $Y = Z^*$. Then $F(x, 0) = f(x) + g(A x)$, and $F$ is convex, since $(x, u) \mapsto A x - u$ is linear. For fixed $x$ the map $u \mapsto w = A x - u$ is a bijection of $Z$. So
$$ F^*(0, y) = \sup_{x, w} \big( \langle A x - w, y \rangle - f(x) - g(w) \big) = f^*(A^* y) + g^*(-y) . $$
The two suprema split, since $\langle A x, y \rangle = \langle x, A^* y \rangle$ and both are $> -\infty$. So the dual problem of @def:frdl-perturbation-function is the problem $d$ of @eq:frdl-fr-values, and $d \le p$ by @prop:frdl-value-biconjugate.

Now let $x_0$ be as in the hypothesis. Then $p \le f(x_0) + g(A x_0) < +\infty$. If $p = -\infty$, then $d \le p$ forces the value $-\infty$ at every $y$. Let $p$ be finite. Continuity of $g$ at $A x_0$ gives an $r > 0$ with $g(w) \le g(A x_0) + 1$ for $\lVert w - A x_0 \rVert < r$. So for $\lVert u \rVert < r$, $F(x_0, u) = f(x_0) + g(A x_0 - u) \le f(x_0) + g(A x_0) + 1$. Part 2 of @thm:frdl-stability gives $\partial v(0) \ne \emptyset$. By part 1 every $\bar y \in \partial v(0)$ has the dual value $p$.
:::

The equality $d = p$ with an attained dual value is **Fenchel-Rockafellar duality**. Continuity of $g$ only makes $F(x_0, \cdot)$ bounded above near $0$, and no completeness or closedness is needed. The roles differ: $g$ must be continuous at $A x_0$, while $x_0$ is only in $\operatorname{dom} f$.

With $A = I$ the theorem is [[fenchel-duality|Fenchel duality]] on a normed space: $\inf (f + g) = \max_y (-f^*(y) - g^*(-y))$.

::: corollary cor:frdl-optimality (Optimality conditions) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f$ and $g$ be proper and convex, and let $\bar x \in X$ and $\bar y \in Z^*$. These are equivalent:

1. $\bar x$ is a primal solution, $\bar y$ is a dual solution, and $p = d$ is finite;
2. $A^* \bar y \in \partial f(\bar x)$ and $-\bar y \in \partial g(A \bar x)$.

No qualification condition is needed.
:::

::: proof
Since $\langle \bar x, A^* \bar y \rangle + \langle A \bar x, -\bar y \rangle = 0$,
$$ f(\bar x) + g(A \bar x) + f^*(A^* \bar y) + g^*(-\bar y) = \big[ f(\bar x) + f^*(A^* \bar y) - \langle \bar x, A^* \bar y \rangle \big] + \big[ g(A \bar x) + g^*(-\bar y) - \langle A \bar x, -\bar y \rangle \big] . $$
By Fenchel-Young each bracket is in $[0, +\infty]$, and by @prop:cvsd-inverse it is $0$ exactly when the matching relation of 2 holds. So 2 holds exactly when the primal value at $\bar x$ equals the dual value at $\bar y$. By weak duality this is 1.
:::

For the opening problem take $X = \mathbb{R}^4$, $Z = \mathbb{R}^3$, $f(u) = \frac12 \lVert u - b \rVert^2$, $g = \lambda \lVert \cdot \rVert_1$ and $A = D$. Here $f^*(w) = \langle b, w \rangle + \frac12 \lVert w \rVert^2$ and $g^*$ is the indicator of $\{ \lVert y \rVert_\infty \le \lambda \}$. With $y = -p$ the dual value is $\frac12 \lVert b \rVert^2 - \frac12 \lVert b - D^{\mathsf T} p \rVert^2$, the function $Q$ of @eq:frdl-opening-dual. The relations of @cor:frdl-optimality read $-D^{\mathsf T} p = \bar u - b$ and $p \in \lambda \, \partial \lVert \cdot \rVert_1 (D \bar u)$, which are @eq:frdl-opening-relations. Since $g$ is continuous, an exact certificate $p$ exists for every $b$ and $\lambda \ge 0$.

## Distance to a convex set

The support function of a set $C \subseteq X$ is $\sigma_C(y) = \sup_{c \in C} \langle c, y \rangle$ for $y \in X^*$. It is the conjugate of $\iota_C$.

::: corollary cor:frdl-distance (Distance as a maximum) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $C \subseteq X$ be nonempty and convex, and let $x_0 \in X$. Then
$$ \operatorname{dist}(x_0, C) = \max_{y \in X^*, \, \lVert y \rVert \le 1} \big( \langle x_0, y \rangle - \sigma_C(y) \big) , $$ {#eq:frdl-distance}
and the maximum is attained.
:::

::: proof
Take $Z = X$, $A = I$, $f = \iota_C$ and $g(x) = \lVert x_0 - x \rVert$. Then $p = \operatorname{dist}(x_0, C)$ is finite, and $g$ is continuous everywhere. With $w = x - x_0$,
$$ g^*(z) = \langle x_0, z \rangle + \sup_{w} \big( \langle w, z \rangle - \lVert w \rVert \big) = \langle x_0, z \rangle + \iota_{\{ \lVert z \rVert \le 1 \}}(z) . $$
So $-f^*(y) - g^*(-y) = \langle x_0, y \rangle - \sigma_C(y)$ for $\lVert y \rVert \le 1$, and $-\infty$ otherwise. Apply @thm:frdl-fenchel-rockafellar.
:::

For the ball $C = \{ \lVert c \rVert \le r \}$ and $\lVert x_0 \rVert > r$, $\sigma_C(y) = r \lVert y \rVert$, and a norming $y$ for $x_0$ (@thm:hahn-norming) gives the distance $\lVert x_0 \rVert - r$. For a subspace $M$, $\sigma_M$ is the indicator of the annihilator $M^\perp$, and @eq:frdl-distance is @prop:hahn-distance.

The dual maximum exists, but a nearest point may not. In $c_0$ let $a = (2^{-n})_{n \ge 1} \in \ell^1 = c_0^*$ and $C = \{ x : \sum_n 2^{-n} x_n = 1 \}$. Each $x \in C$ has $1 = \sum_n 2^{-n} x_n \le \lVert x \rVert_\infty$, with equality only if all $x_n = 1$, which is not in $c_0$. The points with $N$ ones and then zeros, scaled into $C$, have norms $1/(1 - 2^{-N}) \to 1$. So $\operatorname{dist}(0, C) = 1$, and no point of $C$ attains it. On the dual side $\sigma_C(y)$ is finite only for $y = t a$, where it is $t$. The maximum of $-t$ over $\lvert t \rvert \lVert a \rVert_1 \le 1$ is $1$, at $y = -a$.

## When the qualification fails

Let $f(x) = -\sqrt{x}$ for $x \ge 0$ and $f = +\infty$ for $x < 0$, and let $g = \iota_{(-\infty, 0]}$, on $X = Z = \mathbb{R}$ with $A = I$. Only $x = 0$ is feasible, so $p = 0$. The function $g$ is finite and continuous only on $(-\infty, 0)$, which misses $\operatorname{dom} f$, so the theorem does not apply. Here $f^*(y) = 1/(4 \lvert y \rvert)$ for $y < 0$, $f^* = +\infty$ for $y \ge 0$, and $g^*(z) = 0$ for $z \ge 0$, $+\infty$ for $z < 0$. So the dual value is $-1/(4 \lvert y \rvert)$ for $y < 0$ and $-\infty$ otherwise. Hence $d = 0 = p$, but no $y$ attains it. The value function $v(u) = \inf \{ -\sqrt{x} : 0 \le x \le u \} = -\sqrt{u}$ has an infinite slope at $0$, so $\partial v(0) = \emptyset$, as part 1 of @thm:frdl-stability predicts.

::: check chk:frdl-theorem
In the Euclidean plane let $C$ be the closed unit ball and $x_0 = (3, 4)$. (a) Compute $\operatorname{dist}(x_0, C)$ from @eq:frdl-distance, and find the maximizer $y$. (b) Check the relations of @cor:frdl-optimality at the nearest point.
:::
