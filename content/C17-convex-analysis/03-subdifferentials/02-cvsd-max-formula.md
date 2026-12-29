---
title: Subgradients and the max formula
---

The function $\lvert t \rvert$ on $\mathbb{R}$ has no derivative at $0$, but each line $s t$ with $\lvert s \rvert \le 1$ lies below its graph and touches it at $0$. The set of these slopes replaces the derivative. This section defines it on a locally convex space, and shows that continuity at a point gives a nonempty compact set of slopes and a formula for the one-sided derivatives.

## The subdifferential

::: definition def:cvsd-subdifferential (Subdifferential) {lean="none: Mathlib has no subdifferential of an extended real valued function on a locally convex space"}
Let $X$ be a locally convex space, let $f \colon X \to (-\infty, +\infty]$, and let $x \in \operatorname{dom} f$. A [[subgradient]] of $f$ at $x$ is a $y \in X^*$ with
$$ f(u) \ge f(x) + \langle u - x, y \rangle \qquad \text{for all } u \in X . $$ {#eq:cvsd-subgradient}
The [[subdifferential]] $\partial f(x)$ is the set of these $y$. For $x \notin \operatorname{dom} f$ we put $\partial f(x) = \emptyset$, and $\operatorname{dom} \partial f = \{ x : \partial f(x) \ne \emptyset \}$.
:::

For each $u$ the condition @eq:cvsd-subgradient defines a weak-star closed half-space of $X^*$, or all of $X^*$ when $f(u) = +\infty$. So $\partial f(x)$ is convex and weak-star closed. By @eq:cvsd-subgradient, $x$ minimizes $f$ if and only if $0 \in \partial f(x)$.

For a convex set $C$ and $x \in C$, the set $\partial \iota_C(x)$ is the [[normal-cone|normal cone]] $N_C(x) = \{ y : \langle u - x, y \rangle \le 0 \text{ for all } u \in C \}$.

::: example ex:cvsd-norm (The subdifferential of a norm)
Let $X$ be a normed space. Then $\partial \lVert \cdot \rVert (0) = \overline{B}_{X^*}$, and for $x \ne 0$
$$ \partial \lVert \cdot \rVert (x) = \{ y \in X^* : \lVert y \rVert = 1 , \ \langle x, y \rangle = \lVert x \rVert \} . $$ {#eq:cvsd-norm}
At $x = 0$ the condition reads $\lVert u \rVert \ge \langle u, y \rangle$ for all $u$, that is, $\lVert y \rVert \le 1$. Let $x \ne 0$. If $\lVert y \rVert \le 1$ and $\langle x, y \rangle = \lVert x \rVert$, then $\lVert x \rVert + \langle u - x, y \rangle = \langle u, y \rangle \le \lVert u \rVert$. Conversely let $y \in \partial \lVert \cdot \rVert(x)$. The test points $u = 0$ and $u = 2x$ give $\langle x, y \rangle \ge \lVert x \rVert$ and $\langle x, y \rangle \le \lVert x \rVert$. Then $u = x + w$ gives $\langle w, y \rangle \le \lVert x + w \rVert - \lVert x \rVert \le \lVert w \rVert$, so $\lVert y \rVert \le 1$, and $\langle x, y \rangle = \lVert x \rVert$ gives $\lVert y \rVert = 1$. By @thm:hahn-norming the set @eq:cvsd-norm is not empty.
:::

## Directional derivatives

Let $f$ be convex, $x \in \operatorname{dom} f$ and $d \in X$. For $0 < s < t$ the point $x + s d$ is the convex combination $(1 - \frac st) x + \frac st (x + t d)$, so
$$ \frac{f(x + s d) - f(x)}{s} \le \frac{f(x + t d) - f(x)}{t} . $$ {#eq:cvsd-quotients}
The quotients decrease as $t \downarrow 0$, and the one-sided directional derivative
$$ f'(x; d) = \lim_{t \downarrow 0} \frac{f(x + t d) - f(x)}{t} = \inf_{t > 0} \frac{f(x + t d) - f(x)}{t} $$
exists in $[-\infty, +\infty]$. It is positively homogeneous in $d$. By @eq:cvsd-subgradient, a $y \in X^*$ lies in $\partial f(x)$ if and only if $\langle d, y \rangle \le f'(x; d)$ for all $d$: one direction takes the limit, and the other takes $t = 1$ in the infimum.

## The max formula

::: theorem thm:cvsd-max-formula (Max formula) {lean="none: Mathlib has no subdifferential on a normed space; its Hahn-Banach step is exists_extension_of_le_sublinear"}
Let $X$ be a normed space, and let $f \colon X \to (-\infty, +\infty]$ be convex, finite at $x$ and continuous at $x$. Then:

1. There are $r > 0$ and $L \ge 0$ such that $f$ is finite on $B(x, r)$ and $L$-Lipschitz there.
2. The function $p(d) = f'(x; d)$ is finite, sublinear, and $\lvert p(d) \rvert \le L \lVert d \rVert$.
3. $\partial f(x)$ is nonempty, convex, weak-star compact, and $\partial f(x) \subseteq L \, \overline{B}_{X^*}$.
4. For each $d \in X$ we have $f'(x; d) = \max \{ \langle d, y \rangle : y \in \partial f(x) \}$, and the maximum is attained.
:::

::: proof
(1) Continuity at $x$ gives $\delta > 0$ with $f \le f(x) + 1$ on $B(x, \delta)$. By @thm:lcvf-lipschitz, $x \in \operatorname{int} \operatorname{dom} f$ and $f$ is Lipschitz on a ball $B(x, r)$, with a constant $L$.

(2) For $t < r / \lVert d \rVert$ the quotient in @eq:cvsd-quotients lies in $[-L \lVert d \rVert, L \lVert d \rVert]$, so the limit $p(d)$ is finite and $\lvert p(d) \rvert \le L \lVert d \rVert$. For subadditivity write $x + t(d + e) = \frac12 (x + 2 t d) + \frac12 (x + 2 t e)$. Convexity gives
$$ \frac{f(x + t(d + e)) - f(x)}{t} \le \frac{f(x + 2 t d) - f(x)}{2t} + \frac{f(x + 2 t e) - f(x)}{2t} , $$
and $t \downarrow 0$ gives $p(d + e) \le p(d) + p(e)$. With $p(t d) = t p(d)$ for $t > 0$, the function $p$ is sublinear. Also $0 = p(0) \le p(d) + p(-d)$.

(3) and (4). Fix $d \in X$. On the line $\mathbb{R} d$ let $\ell_0(t d) = t p(d)$. Then $\ell_0 \le p$ there: for $t \ge 0$ both sides agree, and for $t < 0$ we get $t p(d) = \lvert t \rvert (-p(d)) \le \lvert t \rvert p(-d) = p(t d)$. By @thm:hahn-dominated there is a linear $\ell$ on $X$ with $\ell = \ell_0$ on $\mathbb{R} d$ and $\ell \le p$ on $X$. Then $\ell(w) \le L \lVert w \rVert$ and $-\ell(w) = \ell(-w) \le L \lVert w \rVert$, so $\ell \in X^*$ with $\lVert \ell \rVert \le L$. As $\ell \le p = f'(x; \cdot)$, the remark after the definition of $f'(x; d)$ gives $\ell \in \partial f(x)$, and $\langle d, \ell \rangle = p(d)$. Each $y \in \partial f(x)$ has $\langle d, y \rangle \le p(d)$, so $p(d)$ is the maximum, and it is attained. The same bound $\langle w, y \rangle \le p(w) \le L \lVert w \rVert$ gives $\partial f(x) \subseteq L \, \overline{B}_{X^*}$. This ball is weak-star compact by @thm:wtop-alaoglu, and $\partial f(x)$ is weak-star closed in it, so it is weak-star compact.
:::

So continuity at one point gives two facts: $f$ is Lipschitz near $x$, and the subgradients at $x$ form a nonempty bounded set. Both fail for the function of @sec:cvsd-opening. The theorem needs no completeness. On a Banach space each $f \in \Gamma_0(X)$ is continuous on $\operatorname{int} \operatorname{dom} f$ by @thm:lcvf-core, so there the theorem applies at each interior point of the domain.

::: corollary cor:cvsd-gateaux (Gâteaux derivatives) {lean="none: Mathlib has no subdifferential of a convex function on a normed space"}
Let $f$ be as in @thm:cvsd-max-formula. Then $f$ is Gâteaux differentiable at $x$ if and only if $\partial f(x)$ has exactly one element. In this case $\partial f(x) = \{ y \}$, where $y$ is the Gâteaux derivative.
:::

::: proof
If $\partial f(x) = \{ y \}$, the max formula gives $f'(x; d) = \langle d, y \rangle$ for each $d$. The limit from the left in direction $d$ is $-f'(x; -d) = \langle d, y \rangle$ as well, so the two-sided limit of @def:bder-gateaux exists and equals the bounded linear map $y$. Conversely, let $f'(x; \cdot) = y$ be linear and bounded. Each $w \in \partial f(x)$ has $\langle d, w \rangle \le \langle d, y \rangle$ for all $d$. With $-d$ in place of $d$ this gives $w = y$.
:::

## The norm of $C[0, 1]$

Let $X = C[0, 1]$ with the max norm, let $u \ne 0$, and let $M = \{ t : \lvert u(t) \rvert = \lVert u \rVert \}$ and $s(t) = \operatorname{sign} u(t)$ for $t \in M$. We write $\delta_t$ for the functional $v \mapsto v(t)$, so that $\lVert \delta_t \rVert = 1$. We claim
$$ \lVert \cdot \rVert'(u; d) = \max_{t \in M} s(t) d(t) . $$ {#eq:cvsd-max-norm}
For $t \in M$ we have $\lVert u + \tau d \rVert \ge s(t)(u(t) + \tau d(t)) = \lVert u \rVert + \tau s(t) d(t)$, which gives "$\ge$". For "$\le$" let $\tau_k \downarrow 0$, and choose $t_k$ with $\lvert u(t_k) + \tau_k d(t_k) \rvert = \lVert u + \tau_k d \rVert$. A subsequence has $t_k \to t^*$, and then $\lvert u(t^*) \rvert = \lVert u \rVert$, so $t^* \in M$. For large $k$ the numbers $u(t_k)$ and $u(t_k) + \tau_k d(t_k)$ have the sign $s(t^*)$, so
$$ \lVert u + \tau_k d \rVert = s(t^*) \bigl( u(t_k) + \tau_k d(t_k) \bigr) \le \lVert u \rVert + \tau_k s(t^*) d(t_k) . $$
The quotients are then at most $s(t^*) d(t_k)$, which tends to $s(t^*) d(t^*)$.

Let $K$ be the weak-star closed convex hull of the functionals $s(t) \delta_t$ with $t \in M$. Its support function on the pair $(X^*, X)$ is the right side of @eq:cvsd-max-norm, by part 1 of @prop:csep-support-function. By the max formula the weak-star closed convex set $\partial \lVert \cdot \rVert (u)$ has the same support function. So part 3 of @prop:csep-support-function, for the pair $(X^*, X)$, gives $\partial \lVert \cdot \rVert (u) = K$.

Take $u(t) = \cos 2 \pi t$. Then $M = \{ 0, \frac12, 1 \}$ with the signs $1, -1, 1$. The convex hull of three points is compact, so it is weak-star closed, and
$$ \partial \lVert \cdot \rVert (u) = \{ \lambda_1 \delta_0 - \lambda_2 \delta_{1/2} + \lambda_3 \delta_1 : \lambda_i \ge 0 , \ \lambda_1 + \lambda_2 + \lambda_3 = 1 \} . $$
For $d(t) = t$ the max formula gives $\max(0, -\frac12, 1) = 1$, attained at $\delta_1$. The set has more than one point, so the norm is not Gâteaux differentiable at $u$.

## Subgradients of the conjugate

::: proposition prop:cvsd-inverse (Subgradients and conjugates) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $X$ be a normed space, let $f \colon X \to (-\infty, +\infty]$ be proper, and let $x \in X$ and $y \in X^*$.

1. $y \in \partial f(x)$ if and only if $f(x) + f^*(y) = \langle x, y \rangle$.
2. If $f \in \Gamma_0(X)$, then $y \in \partial f(x)$ if and only if $x \in \partial f^*(y)$. Here $f^*$ is a function on the Banach space $X^*$, so $\partial f^*(y) \subseteq X^{**}$, and we read $x$ in $X^{**}$ by the canonical embedding.
:::

::: proof
(1) The condition @eq:cvsd-subgradient says $\langle u, y \rangle - f(u) \le \langle x, y \rangle - f(x)$ for all $u$, that is, $f^*(y) \le \langle x, y \rangle - f(x)$. The Fenchel-Young inequality gives the reverse.

(2) The statement $x \in \partial f^*(y)$ says $\langle x, v \rangle - f^*(v) \le \langle x, y \rangle - f^*(y)$ for all $v \in X^*$. The supremum over $v$ of the left side is $f^{**}(x)$ for the dual pair $(X, X^*)$. By @thm:lcvf-fenchel-moreau, $f^{**}(x) = f(x)$, so the condition is $f(x) + f^*(y) \le \langle x, y \rangle$. By part 1 this is $y \in \partial f(x)$.
:::

In a nonreflexive space $\partial f^*(y)$ can contain elements of $X^{**}$ outside $X$, and part 2 says nothing about them (@exr:cvsd-support-subdifferential).

## Where the formula fails

Let $f(t) = -\sqrt t$ for $t \ge 0$ and $f(t) = +\infty$ for $t < 0$. Then $f \in \Gamma_0(\mathbb{R})$ and $f(0) = 0$, but $f'(0; 1) = \lim_{t \downarrow 0} -t^{-1/2} = -\infty$. A slope $y$ at $0$ would need $-\sqrt t \ge y t$ for all $t > 0$, which fails for small $t$. So $\partial f(0) = \emptyset$. The function is finite at $0$ and not continuous there, since it is $+\infty$ on the left. For the indicator of $[0, 1]$ at $0$, the subdifferential is $(-\infty, 0]$: nonempty, but not bounded.

::: check chk:cvsd-max-formula
1. Find $\partial f(0)$ for $f(t) = \max(t, 2t)$ on $\mathbb{R}$, and check the max formula at $d = \pm 1$.
2. Find $\partial \lVert \cdot \rVert_1 (1, 0)$ in $\mathbb{R}^2$.
3. Let $u(t) = t$ in $C[0, 1]$. Find $\partial \lVert \cdot \rVert (u)$. Is the norm Gâteaux differentiable at $u$?
:::
