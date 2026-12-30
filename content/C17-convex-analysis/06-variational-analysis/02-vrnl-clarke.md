---
title: Clarke's gradient
---

For a convex function the difference quotient $(f(x + t v) - f(x))/t$ decreases as $t \downarrow 0$, and its limit is a sublinear function of $v$. For $f(x) = -\lvert x \rvert$ at $0$ the limit is $-\lvert v \rvert$, which is not sublinear. Clarke's idea is to let the base point move too and to take the upper limit. The result is always sublinear, and the Hahn-Banach theorem then gives a set of slopes.

In this section $X$ is a real Banach space. A function $f$ is Lipschitz on an open set $U$ with the constant $L$ if $\lvert f(u) - f(u') \rvert \le L \lVert u - u' \rVert$ for $u, u' \in U$. It is locally Lipschitz if each point has an open neighborhood on which it is Lipschitz.

## The generalized directional derivative

::: definition def:vrnl-clarke-derivative (Generalized directional derivative) {lean="none: Mathlib has no generalized directional derivative of Clarke"}
Let $f$ be Lipschitz on an open neighborhood of $x \in X$. For $v \in X$,
$$ f^\circ(x; v) = \limsup_{y \to x, \ t \downarrow 0} \frac{f(y + t v) - f(y)}{t} . $$
:::

The number $f^\circ(x; v)$ is the **generalized directional derivative** of $f$ at $x$ in the direction $v$. F. H. Clarke introduced the subdifferential that we build from it in his thesis of 1973, and it first appeared in print in 1975 [@clarke1975; @ioffe2016]. We write $q(y, t; v)$ for the quotient in the definition.

::: definition def:vrnl-clarke-subdifferential (Clarke subdifferential) {lean="none: Mathlib has no Clarke subdifferential"}
Let $f$ be Lipschitz on an open neighborhood of $x \in X$. The set
$$ \partial_C f(x) = \{ \xi \in X^* : \langle v, \xi \rangle \le f^\circ(x; v) \text{ for all } v \in X \} $$
is the **Clarke subdifferential** of $f$ at $x$.
:::

::: proposition prop:vrnl-clarke-properties (Properties of the Clarke subdifferential) {lean="none: Mathlib has no Clarke subdifferential"}
Let $f$ be Lipschitz with the constant $L$ on an open set $U \subseteq X$, and let $x \in U$.

1. The function $f^\circ(x; \cdot)$ is finite, positively homogeneous and subadditive, $\lvert f^\circ(x; v) \rvert \le L \lVert v \rVert$, and $\lvert f^\circ(x; v) - f^\circ(x; w) \rvert \le L \lVert v - w \rVert$.
2. The map $(x, v) \mapsto f^\circ(x; v)$ is upper semicontinuous on $U \times X$.
3. The set $\partial_C f(x)$ is nonempty, convex, weak-star compact, and lies in the ball of radius $L$ of $X^*$. For each $v$, $f^\circ(x; v) = \max_{\xi \in \partial_C f(x)} \langle v, \xi \rangle$.
4. Let $(x_\alpha)$ be a net in $U$ with $x_\alpha \to x$ in norm, and let $\xi_\alpha \in \partial_C f(x_\alpha)$ with $\xi_\alpha \to \xi$ weak-star. Then $\xi \in \partial_C f(x)$.
5. If $x$ is a local minimizer or a local maximizer of $f$, then $0 \in \partial_C f(x)$.
6. If $U$ is convex and $f$ is convex on $U$, then $f^\circ(x; v) = f'(x; v)$ for all $v$. In this case $\partial_C f(x)$ is the subdifferential at $x$ of the function equal to $f$ on $U$ and to $+\infty$ off $U$.
7. If $f$ is [[strict-derivative|strictly differentiable]] at $x$ with the derivative $A \in X^*$, then $\partial_C f(x) = \{ A \}$.
:::

::: proof
1. For $y$ near $x$ and small $t > 0$ the points $y$ and $y + t v$ lie in $U$, so $\lvert q(y, t; v) \rvert \le L \lVert v \rVert$. Thus $f^\circ(x; v)$ is finite with $\lvert f^\circ(x; v) \rvert \le L \lVert v \rVert$. For $\lambda > 0$, $q(y, t; \lambda v) = \lambda \, q(y, \lambda t; v)$, and $\lambda t \downarrow 0$ with $t$, so $f^\circ(x; \lambda v) = \lambda f^\circ(x; v)$. For subadditivity,
$$ q(y, t; v + w) = q(y + t w, t; v) + q(y, t; w) , $$
and $y + t w \to x$ as $y \to x$ and $t \downarrow 0$. The upper limit of a sum is at most the sum of the upper limits, so $f^\circ(x; v + w) \le f^\circ(x; v) + f^\circ(x; w)$. Last, $\lvert q(y, t; v) - q(y, t; w) \rvert = \lvert f(y + t v) - f(y + t w) \rvert / t \le L \lVert v - w \rVert$.

2. The space $U \times X$ is metric, so sequences suffice. Let $(x_k, v_k) \to (x, v)$ in $U \times X$. Choose $y_k$ and $t_k$ with $\lVert y_k - x_k \rVert < 1/k$, $0 < t_k < 1/k$ and $q(y_k, t_k; v_k) \ge f^\circ(x_k; v_k) - 1/k$. By the Lipschitz bound of part 1, $q(y_k, t_k; v) \ge q(y_k, t_k; v_k) - L \lVert v_k - v \rVert$ for large $k$. As $y_k \to x$ and $t_k \downarrow 0$, the upper limit of the left side is at most $f^\circ(x; v)$. So $\limsup_k f^\circ(x_k; v_k) \le f^\circ(x; v)$.

3. Put $p = f^\circ(x; \cdot)$. If a linear functional $\xi$ has $\xi \le p$, then $\pm \xi(v) \le p(\pm v) \le L \lVert v \rVert$, so $\xi \in X^*$ with $\lVert \xi \rVert \le L$. Fix $v$, and on $M = \mathbb{R} v$ put $\varphi(s v) = s \, p(v)$. For $s \ge 0$, $\varphi(s v) = p(s v)$. For $s < 0$, $\varphi(s v) \le p(s v) = \lvert s \rvert p(-v)$, since $0 = p(0) \le p(v) + p(-v)$. By @thm:hahn-dominated some linear $F \le p$ extends $\varphi$. Then $F \in \partial_C f(x)$ and $F(v) = p(v)$, so the maximum exists and equals $p(v)$. The set $\partial_C f(x)$ is convex, and it is weak-star closed as an intersection of the weak-star closed half spaces $\{ \xi : \langle v, \xi \rangle \le p(v) \}$. It lies in the ball of radius $L$, which is weak-star compact by @thm:wtop-alaoglu, so it is weak-star compact.

4. Fix $v$ and $\varepsilon > 0$. By part 2 some neighborhood $W$ of $x$ has $f^\circ(x'; v) < f^\circ(x; v) + \varepsilon$ for $x' \in W$, and $x_\alpha \in W$ for large $\alpha$. Then $\langle v, \xi \rangle = \lim_\alpha \langle v, \xi_\alpha \rangle \le f^\circ(x; v) + \varepsilon$. As $\varepsilon$ is arbitrary, $\xi \in \partial_C f(x)$.

5. At a local minimizer, $q(x, t; v) \ge 0$ for small $t$, so $f^\circ(x; v) \ge 0 = \langle v, 0 \rangle$. At a local maximizer, take $y = x - t v$. Then $q(x - t v, t; v) = (f(x) - f(x - t v))/t \ge 0$, and again $f^\circ(x; v) \ge 0$.

6. For $y \in U$ the quotient $q(y, t; v)$ is nondecreasing in $t$ while $y + t v \in U$, by convexity. Fix $s > 0$ with $x + 2 s v \in U$. For $y$ near $x$ and $t < s$ we get $q(y, t; v) \le q(y, s; v)$, and $q(y, s; v) \to q(x, s; v)$ as $y \to x$, since $f$ is continuous on $U$. So $f^\circ(x; v) \le q(x, s; v)$ for all small $s$, and $f^\circ(x; v) \le f'(x; v)$. The choice $y = x$ gives the other inequality. Let $\tilde f$ be $f$ on $U$ and $+\infty$ off $U$. If $\langle v, \xi \rangle \le f'(x; v)$ for all $v$, then for $x + v \in U$ the monotone quotient gives $f(x + v) - f(x) \ge f'(x; v) \ge \langle v, \xi \rangle$, so $\xi \in \partial \tilde f(x)$. If $\xi \in \partial \tilde f(x)$, then $q(x, t; v) \ge \langle v, \xi \rangle$ for small $t$, so $f'(x; v) \ge \langle v, \xi \rangle$.

7. By @eq:bder-strict, $f(y + t v) - f(y) - t \langle v, A \rangle = o(t)$ as $y \to x$ and $t \downarrow 0$, for fixed $v$. So $f^\circ(x; v) = \langle v, A \rangle$. Then $\langle v, \xi \rangle \le \langle v, A \rangle$ for all $v$, with $-v$ in place of $v$ too, gives $\xi = A$.
:::

A $C^1$ function is strictly differentiable (@prop:bder-c1-strict), so part 7 holds for it. For the opening function $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ at $0$, the quotient at $y = (0, -t v_2)$ is $\lvert v_1 \rvert + \lvert v_2 \rvert$. Each quotient is at most $\lvert v_1 \rvert + \lvert v_2 \rvert$, by the triangle inequality in each coordinate. So $f^\circ(0; v) = \lvert v_1 \rvert + \lvert v_2 \rvert$, and $\partial_C f(0) = [-1, 1]^2$, as @sec:vrnl-opening said.

## A differentiable function with a large set

Let $f(x) = x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$. Then $f'(0) = 0$ and $f'(x) = 2 x \sin(1/x) - \cos(1/x)$ for $x \ne 0$. On $[-1, 1]$, $\lvert f' \rvert \le 3$, so $f$ is Lipschitz there. By the mean value theorem, $q(y, t; \pm 1) = \pm f'(c)$ for a point $c$ between $y$ and $y \pm t$, and $\lvert f'(c) \rvert \le 1 + 2 \lvert c \rvert$. So $f^\circ(0; \pm 1) \le 1$.

At $x_n = 1/((2n + 1)\pi)$ we have $f'(x_n) = 1$, and at $x_n' = 1/(2 n \pi)$ we have $f'(x_n') = -1$. Since $f'$ is continuous at these points, we can choose $t_n \in (0, 1/n)$ with $q(x_n, t_n; 1) > 1 - 1/n$ and $q(x_n', t_n; -1) > 1 - 1/n$. So $f^\circ(0; v) = \lvert v \rvert$ and
$$ \partial_C f(0) = [-1, 1] , $$
although $f'(0) = 0$. By part 7, $f$ is not strictly differentiable at $0$. So in part 7 strict differentiability cannot be weakened to differentiability.

Part 1 needs the Lipschitz bound. For $f(x) = \sqrt{\lvert x \rvert}$ on $\mathbb{R}$, $q(0, t; 1) = t^{-1/2} \to \infty$, so $f^\circ(0; 1) = +\infty$, and the definition gives no set of functionals that $f^\circ$ bounds.

## The sum rule and the mean value theorem

::: proposition prop:vrnl-clarke-sum (Sum rule for the Clarke subdifferential) {lean="none: Mathlib has no Clarke subdifferential"}
Let $f$ and $g$ be Lipschitz on an open neighborhood of $x \in X$. Then $(f + g)^\circ(x; v) \le f^\circ(x; v) + g^\circ(x; v)$ for all $v$, and
$$ \partial_C (f + g)(x) \subseteq \partial_C f(x) + \partial_C g(x) . $$
:::

::: proof
The quotient of $f + g$ is the sum of the quotients, and the upper limit of a sum is at most the sum of the upper limits. The set $K = \partial_C f(x) + \partial_C g(x)$ is the image of a product of two weak-star compact convex sets under addition, so it is convex and weak-star compact. Let $\xi \notin K$. By @thm:csep-dual-pair the dual of $(X^*, \text{weak-star})$ is $X$, so part 2 of @thm:csep-separation gives $v \in X$ with
$$ \langle v, \xi \rangle > \max_{\eta \in K} \langle v, \eta \rangle = f^\circ(x; v) + g^\circ(x; v) \ge (f + g)^\circ(x; v) , $$
by part 3 of @prop:vrnl-clarke-properties. So $\xi \notin \partial_C (f + g)(x)$.
:::

The inclusion can be strict. For $f = \lvert x \rvert$ and $g = -\lvert x \rvert$ on $\mathbb{R}$, $\partial_C (f + g)(0) = \{ 0 \}$, while $\partial_C f(0) + \partial_C g(0) = [-2, 2]$.

::: theorem thm:vrnl-lebourg (Lebourg's mean value theorem) {lean="none: Mathlib has no Clarke subdifferential"}
Let $f$ be Lipschitz on an open set $U \subseteq X$ that contains the segment $[x, y]$. Then some $u$ in the open segment $(x, y)$ and some $\xi \in \partial_C f(u)$ have
$$ f(y) - f(x) = \langle y - x, \xi \rangle . $$
:::

::: proof
Put $h = y - x$ and $x_\tau = x + \tau h$. On an open interval $I \supseteq [0, 1]$ with $x_\tau \in U$ for $\tau \in I$, let
$$ g(\tau) = f(x_\tau) + \tau (f(x) - f(y)) . $$
Then $g$ is Lipschitz and $g(0) = f(x) = g(1)$. So $g$ attains its maximum or its minimum over $[0, 1]$ at some $\tau \in (0, 1)$, and $0 \in \partial_C g(\tau)$ by part 5 of @prop:vrnl-clarke-properties. Put $g_1(\tau) = f(x_\tau)$. By @prop:vrnl-clarke-sum and part 7, $0 \in \partial_C g_1(\tau) + \{ f(x) - f(y) \}$, so $c = f(y) - f(x) \in \partial_C g_1(\tau)$.

The chain rule along the segment: for $s \in \mathbb{R}$,
$$ g_1^\circ(\tau; s) = \limsup_{\sigma \to \tau, \ t \downarrow 0} \frac{f(x_\sigma + t s h) - f(x_\sigma)}{t} \le f^\circ(x_\tau; s h) , $$
since the points $x_\sigma$ are a part of the points $y \to x_\tau$ of @def:vrnl-clarke-derivative. The map $\xi \mapsto \langle h, \xi \rangle$ is weak-star continuous, so it sends $\partial_C f(x_\tau)$ onto a compact interval $[\alpha, \beta]$. By part 3, $\beta = f^\circ(x_\tau; h)$ and $-\alpha = f^\circ(x_\tau; -h)$. Now $c \le g_1^\circ(\tau; 1) \le \beta$ and $-c \le g_1^\circ(\tau; -1) \le -\alpha$. So $c = \langle h, \xi \rangle$ for some $\xi \in \partial_C f(x_\tau)$, and $u = x_\tau$ works.
:::

For $f(x) = \lvert x \rvert$ on $\mathbb{R}$, $x = -1$ and $y = 2$, the theorem asks for $\xi \in \partial_C f(u)$ with $3 \xi = 1$. Off $0$ the set $\partial_C f(u)$ is $\{ 1 \}$ or $\{ -1 \}$, so only $u = 0$ works, with $\xi = \frac13 \in [-1, 1]$.

## The formula by gradients

In $\mathbb{R}^n$ a locally Lipschitz function is differentiable at almost every point, by Rademacher's theorem, and the gradients then give the Clarke subdifferential. We write $D_f$ for the set of points where $f$ is differentiable.

::: theorem thm:vrnl-gradient-formula (Clarke's gradient formula) {lean="none: Mathlib has no Clarke subdifferential"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be locally Lipschitz, let $x \in \mathbb{R}^n$, and let $N \subseteq \mathbb{R}^n$ be a set of Lebesgue measure $0$. Then
$$ \partial_C f(x) = \operatorname{conv} \{ \lim_k \nabla f(x_k) : x_k \to x, \ x_k \in D_f \setminus N, \text{ the limit exists} \} . $$
:::

We state this theorem without proof. Schönherr and Schuricht state it in this form in Theorem 7.2 of a preprint of 2026, and they cite Clarke's book for it [@schonherrschuricht2026; @clarke1990]. The set $N$ may be any null set, so the formula does not depend on the points of differentiability that we leave out. For the opening function it gives the hull of $(\pm 1, \pm 1)$, the square that we computed by hand. For $x^2 \sin(1/x)$ the limits of $f'(x_k)$ at $0$ fill $[-1, 1]$.

::: check chk:vrnl-clarke
1. Compute $f^\circ(0; v)$ and $\partial_C f(0)$ for $f(x) = -\lvert x \rvert$ on $\mathbb{R}$.
2. Use @thm:vrnl-gradient-formula to find $\partial_C f(0)$ for $f(x) = \max(x_1, x_2)$ on $\mathbb{R}^2$.
3. Find all $u$ and $\xi$ of @thm:vrnl-lebourg for $f(x) = \lvert x \rvert$, $x = -1$ and $y = 1$.
:::
