---
title: Perturbations and the value function
---

Minimize $x^2$ over the real numbers $x \ge 1$. The answer is $1$. Now move the constraint: for a real $u$, minimize $x^2$ over $x \ge 1 - u$. The least value is $v(u) = \max(1 - u, 0)^2$. The slope $v'(0) = -2$ tells how fast the answer moves with the constraint; up to sign, it is the multiplier. In general we embed a problem in a family, and the dual problem is the conjugate of the value of the family.

In this section $X$ is a real vector space, and $(U, Y)$ is a dual pair (@def:csep-dual-pair). On $U$ we use any locally convex topology with the dual $Y$, such as $\sigma(U, Y)$. They all have the same closed convex sets (@cor:csep-mazur).

## The dual of a perturbed problem

::: definition def:frdl-perturbation-function (Perturbation function, value function and dual problem) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
A **perturbation function** of the problem of minimizing $\varphi \colon X \to \overline{\mathbb{R}}$ is a function $F \colon X \times U \to \overline{\mathbb{R}}$ with $F(x, 0) = \varphi(x)$ for all $x$. The primal value and the value function are $p = \inf_{x \in X} F(x, 0)$ and $v(u) = \inf_{x \in X} F(x, u)$. For $y \in Y$ put
$$ F^*(0, y) = \sup_{x \in X, \, u \in U} \big( \langle u, y \rangle - F(x, u) \big) . $$ {#eq:frdl-partial-conjugate}
The dual problem is to maximize $-F^*(0, y)$ over $y \in Y$, and its value is $d = \sup_{y \in Y} \big( -F^*(0, y) \big)$. A $y$ with $-F^*(0, y) = d$ is a dual solution.
:::

So $p = v(0)$. The rules of @def:lcvf-conjugate apply: $t - (\pm\infty) = \mp\infty$ and $\sup \emptyset = -\infty$. If $X$ is in a dual pair $(X, X')$, then $F^*(0, y)$ is the conjugate of $F$ at $(0, y) \in X' \times Y$. No topology on $X$ is needed.

In the small case above, $X = U = Y = \mathbb{R}$ and $F(x, u) = x^2 + \iota_{[1 - u, \infty)}(x)$. For $y > 0$ let $u \to \infty$: then $F^*(0, y) = +\infty$. For $y \le 0$ the best $u$ is $1 - x$, so $F^*(0, y) = \sup_{x} \big( (1 - x) y - x^2 \big) = y + \frac{y^2}{4}$. The dual value $-y - y^2/4$ has its maximum $1$ at $y = -2$. So $d = p = 1$, and the dual solution is $v'(0) = -2$.

::: proposition prop:frdl-value-biconjugate (The dual is the biconjugate of the value) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
For every perturbation function $F$, $v^*(y) = F^*(0, y)$ for all $y \in Y$. Hence $d = v^{**}(0) \le v(0) = p$.
:::

::: proof
For real $t$, $s \mapsto t - s$ is a decreasing bijection of $\overline{\mathbb{R}}$, so $t - \inf_x F(x, u) = \sup_x (t - F(x, u))$. With $t = \langle u, y \rangle$ this gives
$$ v^*(y) = \sup_{u} \big( \langle u, y \rangle - v(u) \big) = \sup_{u} \sup_{x} \big( \langle u, y \rangle - F(x, u) \big) = F^*(0, y) . $$
Then $d = \sup_y \big( \langle 0, y \rangle - v^*(y) \big) = v^{**}(0)$, and $v^{**} \le v$ by fact 5 after @def:lcvf-conjugate.
:::

The inequality $d \le p$ is weak duality. Directly, $-F^*(0, y) \le F(x, 0) - \langle 0, y \rangle = F(x, 0)$ for all $x$ and $y$.

Convexity passes from $F$ to $v$. Since $v(u) < t$ exactly when $F(x, u) < t$ for some $x$, the strict epigraph $\{ (u, t) : v(u) < t \}$ of $v$ is the image of that of $F$ under $(x, u, t) \mapsto (u, t)$. A strict epigraph is convex exactly when the epigraph is: move the second coordinate by a small $\varepsilon$. Hence $v$ is convex if $F$ is, also when $v$ takes the value $-\infty$.

## When the values are equal

By @prop:frdl-value-biconjugate the gap $p - d$ is the gap between $v(0)$ and $v^{**}(0)$, and Chapter 2 says when these agree. So we read $v$ near $0$.

::: proposition prop:frdl-no-gap (No gap and the value function) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $F$ be convex. If $v(u_1) = -\infty$ for some $u_1$, then $d = -\infty$. Moreover:

1. If $p = -\infty$, then $d = p$.
2. If $p$ is finite, then $d = p$ exactly when $v$ is lower semicontinuous at $0$.
3. If $p = +\infty$, then $d = p$ exactly when $v$ is lower semicontinuous at $0$ and has a continuous affine minorant.
:::

::: proof
If $v(u_1) = -\infty$, then $v^* \equiv +\infty$ by fact 2 after @def:lcvf-conjugate, so $d = -\infty$. Part 1 follows from $d \le p$.

By @eq:lcvf-closure, $v$ is lower semicontinuous at $0$ exactly when $\operatorname{cl} v(0) = v(0)$. Since $\operatorname{epi} v$ is convex, $\operatorname{cl} v$ is the same for all our topologies on $U$. Every continuous affine minorant of $v$ is lower semicontinuous, so it lies below $\operatorname{cl} v$ (@prop:lcvf-closure). Hence $v^* = (\operatorname{cl} v)^*$, and
$$ v^{**} \le \operatorname{cl} v \le v , $$ {#eq:frdl-closure-chain}
since $v^{**}$ is a supremum of continuous affine minorants of $v$.

Part 2. Let $v$ be lower semicontinuous at $0$. Then $\operatorname{cl} v(0) = p$ is finite, so the closed convex function $\operatorname{cl} v$ never takes the value $-\infty$ (@prop:lcvf-improper). So $\operatorname{cl} v \in \Gamma_0(U)$, and the Fenchel-Moreau theorem (@thm:lcvf-fenchel-moreau) gives $v^{**} = (\operatorname{cl} v)^{**} = \operatorname{cl} v$. At $0$ this reads $d = p$. Conversely, if $d = p$, then @eq:frdl-closure-chain at $0$ gives $\operatorname{cl} v(0) = v(0)$.

Part 3. Suppose that $d = +\infty$. Then $\operatorname{cl} v(0) = +\infty = v(0)$ by @eq:frdl-closure-chain. Also $v^*(y) < +\infty$ for some $y$, and $u \mapsto \langle u, y \rangle - v^*(y)$ is a continuous affine minorant of $v$ (any continuous affine function if $v^*(y) = -\infty$, since then $v \equiv +\infty$). Conversely, let $v$ be lower semicontinuous at $0$ with a continuous affine minorant. By @cor:lcvf-closed-hull, $v^{**}$ is the largest lower semicontinuous convex minorant of $v$. This is $\operatorname{cl} v$, which is convex. So $d = \operatorname{cl} v(0) = v(0) = +\infty$.
:::

Part 3 needs the affine minorant. Let $F(x, u) = x$ for $x \in \mathbb{R}$ and $u \ge 1$, and $F(x, u) = +\infty$ for $u < 1$. Then $v = -\infty$ on $[1, \infty)$ and $v = +\infty$ elsewhere. So $v$ is lower semicontinuous at $0$, but $p = +\infty$ and $d = -\infty$.

The proposition asks for convex $F$, not $F \in \Gamma_0$. This chapter never uses $F^{**} = F$, which is needed to see the primal problem as the dual of the dual [@ekelandtemam1999, Chapter III]. @fig:frdl-value shows a gap from a closed convex $F$, so closedness of $F$ does not close the gap.

::: figure fig:frdl-value {fig=c17-frdl-value width=0.95}
(a) The value function of @ex:frdl-gap: $v = +\infty$ for $u < 0$, $v(0) = 1$ and $v = 0$ for $u > 0$. Its biconjugate is $0$ on $[0, \infty)$, so $d = 0 < 1 = p$. (b) The value $v(u) = \max(1 - u, 0)^2$ of the small case, and the line $1 - 2u$ that touches it at $0$.
:::

::: example ex:frdl-gap (A closed convex problem with a gap)
Let $Q = [0, \infty)^2$, and let $f(x) = e^{-\sqrt{x_1 x_2}}$ on $Q$ and $f = +\infty$ off $Q$. We claim $f \in \Gamma_0(\mathbb{R}^2)$.

The function $\psi(x) = \sqrt{x_1 x_2}$ is concave on $Q$. Indeed, for $x, x' \in Q$ and $\theta \in [0, 1]$, the square of $\psi(\theta x + (1 - \theta) x')$ is
$$ \theta^2 x_1 x_2 + (1 - \theta)^2 x_1' x_2' + \theta (1 - \theta) (x_1 x_2' + x_1' x_2) , $$
and $x_1 x_2' + x_1' x_2 \ge 2 \sqrt{x_1 x_2 x_1' x_2'}$. So this square is at least $\big( \theta \psi(x) + (1 - \theta) \psi(x') \big)^2$. The function $s \mapsto e^{-s}$ is convex and decreasing, so
$$ f(\theta x + (1 - \theta) x') \le e^{-(\theta \psi(x) + (1 - \theta) \psi(x'))} \le \theta f(x) + (1 - \theta) f(x') . $$
So $f$ is convex, and it is lower semicontinuous, being continuous on the closed set $Q$.

Perturb the constraint $x_1 = 0$: let $F(x, u) = f(x) + \iota_{\{0\}}(x_1 - u)$ on $\mathbb{R}^2 \times \mathbb{R}$. Then $F$ is convex and lower semicontinuous. For $u < 0$ no point of $Q$ has $x_1 = u$, so $v(u) = +\infty$. At $u = 0$ every feasible $x$ has $f(x) = e^0 = 1$, so $v(0) = 1$. For $u > 0$ let $x_2 \to \infty$: then $v(u) = 0$, and no $x$ attains it. So
$$ v^*(y) = \max \Big( {-1}, \sup_{u > 0} u y \Big) = \begin{cases} 0 , & y \le 0 , \\ +\infty , & y > 0 . \end{cases} $$
Hence $d = 0 < 1 = p$, and every $y \le 0$ is a dual solution. As part 2 of @prop:frdl-no-gap predicts, $v$ is not lower semicontinuous at $0$.
:::

## Dual solutions and stability

A dual solution measures how the value changes when the problem moves. The next theorem makes this exact, and it gives the standard way to rule out a gap.

::: theorem thm:frdl-stability (Dual solutions and stability) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $F$ be a perturbation function with $p$ finite.

1. A vector $y \in Y$ has $-F^*(0, y) = p$ exactly when $y \in \partial v(0)$, that is, when $v(u) \ge v(0) + \langle u, y \rangle$ for all $u \in U$. So $\partial v(0) \ne \emptyset$ exactly when $d = p$ and the dual problem has a solution, and then $\partial v(0)$ is the set of the dual solutions.
2. Let $U$ be a normed space and $Y = U^*$. Let $F$ be convex, and let $v$ be bounded above on a ball around $0$. For example, let $u \mapsto F(x_0, u)$ be bounded above near $0$ for some $x_0$. Then $\partial v(0) \ne \emptyset$. So $d = p$, and the dual problem has a solution.
:::

::: proof
Part 1. By @prop:frdl-value-biconjugate, $-F^*(0, y) \ge p$ means $\langle u, y \rangle - v(u) \le -v(0)$ for all $u$. This is the subgradient inequality. By weak duality $-F^*(0, y) \le p$, so $\ge$ is the same as $=$.

Part 2. Let $v \le M$ on $B(0, r)$. First, $v > -\infty$: if $v(u_1) = -\infty$, take $s > 0$ with $w = -s u_1 \in B(0, r)$. Then $0 = \frac{1}{1 + s} w + \frac{s}{1 + s} u_1$. The points $(w, M + 1)$ and $(u_1, -N)$ lie in the strict epigraph of $v$ for every real $N$, and this set is convex. So $v(0) < (M + 1 - s N)/(1 + s)$ for all $N$, which contradicts $v(0) = p \in \mathbb{R}$.

So $v \colon U \to (-\infty, +\infty]$ is convex and bounded above near $0$. By @thm:lcvf-lipschitz, $0 \in \operatorname{int} \operatorname{dom} v$ and $v$ is continuous at $0$. The max formula (@thm:cvsd-max-formula) gives $\partial v(0) \ne \emptyset$, and part 1 finishes the proof.
:::

Part 2 asks only of the primal problem that one point $x_0$ stays feasible, with a bounded cost, under all small perturbations. The Slater condition of C4 (@thm:kkt-convex-slater) is a case of it (@sec:frdl-lagrange).

::: check chk:frdl-perturbation
Let $F(x, u) = x^2 + \iota_{\{0\}}(x - 1 - u)$ on $\mathbb{R} \times \mathbb{R}$. (a) Compute $p$, $v$ and $-F^*(0, y)$. (b) Find the dual solution and check that it is $v'(0)$.
:::
