---
title: Sensitivity and prices
---

In N2 a multiplier was the rate at which the extreme value moves with the level of the constraint (@prop:lag-multiplier-rate). That was a local statement, with a smooth curve of solutions. Duality gives a global form, with no derivatives at all. In N2 the multiplier satisfies $\nabla f = \lambda \nabla g$, and the rate is $+\lambda$. Here the Lagrange function is $f + \lambda g$, so the sign of the multiplier changes, and the rate is $-\lambda^*$ in @thm:ldual-sensitivity.

::: definition def:ldual-value-function (Optimal value function)
The **optimal value function** of the problem is
$$ p^*(u, v) = \inf \{ f(x) : x \in D , \ g_i(x) \le u_i \text{ for all } i , \ h_j(x) = v_j \text{ for all } j \} , \qquad u \in \mathbb{R}^m , \ v \in \mathbb{R}^p , $$
with $p^*(u, v) = +\infty$ when no $x$ satisfies the constraints. The number $p^*(0, 0)$ is the value $p^*$ of the problem.
:::

::: lean def:ldual-value-function
:::

A positive $u_i$ loosens the constraint $g_i \le 0$, and a negative $u_i$ tightens it. The function $p^*$ decreases in each $u_i$, since a larger $u$ allows more points.

::: proposition prop:ldual-value-convex (The optimal value function is convex)
If $f$ and the $g_i$ are convex and the $h_j$ are affine, then $p^*$ is a convex function with values in $\mathbb{R} \cup \{ \pm\infty \}$: its epigraph is convex.
:::

::: proof
Let $p^*(u, v) < s$ and $p^*(u', v') < s'$, and let $0 \le \theta \le 1$. Choose $x$ with $f(x) < s$ that satisfies the constraints with $(u, v)$, and $x'$ with $f(x') < s'$ for $(u', v')$. The point $x_\theta = (1 - \theta) x + \theta x'$ satisfies $g_i(x_\theta) \le (1 - \theta) u_i + \theta u'_i$ by convexity and $h_j(x_\theta) = (1 - \theta) v_j + \theta v'_j$ since $h_j$ is affine. Also $f(x_\theta) < (1 - \theta) s + \theta s'$. Now let $(w, s)$ and $(w', s')$ lie in the epigraph, and let $\varepsilon > 0$. Then $p^*(w) < s + \varepsilon$ and $p^*(w') < s' + \varepsilon$, so the argument gives $p^*(w_\theta) < (1 - \theta) s + \theta s' + \varepsilon$ for $w_\theta = (1 - \theta) w + \theta w'$. This holds for every $\varepsilon > 0$, so $p^*(w_\theta) \le (1 - \theta) s + \theta s'$.
:::

::: lean prop:ldual-value-convex
:::

::: theorem thm:ldual-sensitivity (Sensitivity)
Let $p^* = p^*(0, 0)$ be finite, and let $(\lambda^*, \nu^*)$ be a dual optimal pair with $q(\lambda^*, \nu^*) = p^*$. Then for all $u$ and $v$,
$$ p^*(u, v) \ge p^* - \langle \lambda^*, u \rangle - \langle \nu^*, v \rangle . $$ {#eq:ldual-sensitivity}
If moreover $p^*$ is differentiable at $(0, 0)$, then
$$ \lambda^*_i = -\frac{\partial p^*}{\partial u_i}(0, 0) , \qquad \nu^*_j = -\frac{\partial p^*}{\partial v_j}(0, 0) . $$
:::

::: proof
Let $x$ satisfy the constraints with $(u, v)$. Then
$$ p^* = q(\lambda^*, \nu^*) \le f(x) + \sum_i \lambda^*_i g_i(x) + \sum_j \nu^*_j h_j(x) \le f(x) + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle , $$
using $\lambda^* \ge 0$ and $g_i(x) \le u_i$. Take the infimum over such $x$. The statement on derivatives is @exr:ldual-sensitivity-proof.
:::

::: lean thm:ldual-sensitivity
:::

The theorem needs no convexity, only a zero gap with a dual optimal pair. Under the assumptions of @thm:ldual-strong-duality the pair exists. The inequality @eq:ldual-sensitivity says that $-(\lambda^*, \nu^*)$ is a subgradient of $p^*$ at $(0, 0)$, a convex function when the problem is convex, in the sense of @def:cvxf-subgradient. It gives two global statements about one constraint.

- When the constraint is tightened, $u_i < 0$, the value rises by at least $\lambda^*_i \lvert u_i \rvert$. A large multiplier marks a constraint that is expensive to tighten.
- When the constraint is loosened, $u_i > 0$, the value falls by at most $\lambda^*_i u_i$. A small multiplier marks a constraint that gives little when it is loosened.

The bound goes one way only. A rise can be larger than $\lambda^*_i \lvert u_i \rvert$, and a fall can be smaller than $\lambda^*_i u_i$, since @eq:ldual-sensitivity is a lower bound. @fig:ldual-sensitivity draws $p^*(u)$ for the running example.

::: figure fig:ldual-sensitivity {fig=c4-ldual-sensitivity width=0.75}
The optimal value of "minimize $x^2 + 1$ subject to $(x - 2)(x - 4) \le u$". It is $(3 - \sqrt{1 + u})^2 + 1$ for $-1 \le u \le 8$ and $1$ for $u \ge 8$, a convex function. The dashed tangent $t = 5 - 2u$ at $u = 0$ has the slope $-\lambda^* = -2$ and lies below the graph. This graph is the lower edge of the set $\mathcal{G}$ of @fig:kkt-slater-separation.
:::

## Prices

The diet problem of Chapter 1 minimizes the cost $3x + 2y$ of two foods subject to the demands @eq:cvxs-diet,
$$ 2x + y \ge 4 , \qquad x + y \ge 3 , \qquad x + 3y \ge 6 , \qquad x, y \ge 0 . $$
The cheapest diet is $(1, 2)$, with the cost $7$, and the multipliers $(1, 1, 0)$ of the three demands proved it. By @eq:ldual-lp-dual, written for inequalities, the dual problem is
$$ \text{maximize } 4 y_1 + 3 y_2 + 6 y_3 \quad \text{subject to} \quad 2 y_1 + y_2 + y_3 \le 3 , \quad y_1 + y_2 + 3 y_3 \le 2 , \quad y \ge 0 , $$
and $y^* = (1, 1, 0)$ has the value $7$. The dual has a reading of its own. A seller offers the three nutrients as pills at the prices $y_1, y_2, y_3$ a unit. The two constraints say that the pills for a kilogram of each food cost no more than the food, so the farm has no reason to keep buying food. The seller maximizes the income $4 y_1 + 3 y_2 + 6 y_3$ from one day's demand. Strong duality says that the seller's best income equals the farm's least cost.

By @thm:ldual-sensitivity the prices are rates. If the demand for $N_1$ rises from $4$ to $4 + \varepsilon$, the cheapest diet moves to $(1 + \varepsilon, 2 - \varepsilon)$ and the cost to $7 + \varepsilon$, at the price $y^*_1 = 1$. The demand for $N_3$ has the price $0$: the cheapest diet gives $x + 3y = 7$, more $N_3$ than the $6$ units needed, and a small change of this demand costs nothing. This is complementary slackness, read as economics. A nutrient that is in surplus is free. @exr:ldual-diet-range follows the price of $N_1$ as $\varepsilon$ grows.

The portfolio problem of @prop:kkt-markowitz has the return constraint $h_1(w) = \mu^{\mathsf T} w - r = 0$, and the perturbation $h_1(w) = v_1$ asks for the return $r + v_1$. So by @thm:ldual-sensitivity its multiplier is $\nu^*_1 = -\frac{d}{dr} \sigma^2(r) = -2(Ar - B)/D$, with the constants $A, B, C, D$ of that proposition, which are not the matrix $A$ and the domain $D$ of this chapter. The proof there found $\nu_1 = -2\alpha$, the same number. On the efficient frontier of @fig:kkt-markowitz, $r > B/A$ and $\nu^*_1 < 0$: each extra unit of return costs the variance $2(Ar - B)/D$.

::: check chk:ldual-sensitivity
For "minimize $x^2$ subject to $1 - x \le u$", compute $p^*(u)$ and the multiplier at $u = 0$, and check @eq:ldual-sensitivity at $u = -1$ and at $u = 2$.
:::
