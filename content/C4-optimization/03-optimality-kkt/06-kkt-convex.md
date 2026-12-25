---
title: Convex programs and Slater's condition
---

For a convex program the picture is cleaner than in @sec:kkt-theorem. The KKT conditions are sufficient for a global minimum, with no qualification and no second order. And a qualification of a new kind, which looks at the whole feasible set and not at one point, makes them necessary. In this section the problem @eq:kkt-problem is convex: $f$ and the $g_i$ are convex and the $h_j$ are affine.

## The conditions are sufficient

::: theorem thm:kkt-sufficient (KKT points of convex programs are minimizers)
Let @eq:kkt-problem be a convex program with differentiable $f$ and $g_i$. If $x^*$ is a KKT point, then $x^*$ is a global minimizer.
:::

::: proof
Let $(\lambda, \nu)$ be the multipliers. Since $\lambda \ge 0$ and the $h_j$ are affine, the function $\mathcal{L}(x) = \mathcal{L}(x, \lambda, \nu)$ is convex in $x$, and $\nabla \mathcal{L}(x^*) = 0$. By @thm:cvxf-first-order, $\mathcal{L}(x) \ge \mathcal{L}(x^*)$ for all $x$. For a feasible $x$,
$$ f(x) \ge f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x) = \mathcal{L}(x) \ge \mathcal{L}(x^*) = f(x^*) , $$
where the first step uses $\lambda_i g_i(x) \le 0$ and $h_j(x) = 0$, and the last uses complementary slackness.
:::

::: lean thm:kkt-sufficient
:::

The proof shows more: $x^*$ minimizes $\mathcal{L}(\cdot, \lambda, \nu)$ over all of $\mathbb{R}^n$, not only over $S$. The constraints have been moved into the objective with the right prices. Chapter 4 builds the dual problem on this idea.

## Slater's condition

The converse needs a qualification. Minimize $f(x) = x$ subject to $g(x) = x^2 \le 0$. This is a convex program whose feasible set is $\{ 0 \}$, so $x^* = 0$. But $\nabla g(0) = 0$, and $1 + \lambda \cdot 0 = 0$ has no solution. The feasible set is too thin: no point satisfies the constraint strictly.

::: definition def:kkt-slater (Slater's condition)
A convex program satisfies **Slater's condition** if it has a **Slater point**: a point $\bar x$ with $g_i(\bar x) < 0$ for all $i$ and $h_j(\bar x) = 0$ for all $j$.
:::

::: lean def:kkt-slater
:::

Slater's condition is a property of the problem as a whole, and it is easy to check: one point is enough. For the opening problem, $(0, 0)$ is a Slater point. For the portfolio problem @eq:kkt-markowitz with the inequalities $-w_i \le 0$, a Slater point is a portfolio with all $w_i > 0$ and the mean return $r$. There is one when $r$ lies strictly between the smallest and the largest $\mu_i$.

::: theorem thm:kkt-convex-slater (KKT theorem for convex programs) {lean="none: Mathlib has no strong duality theorem for convex programs"}
Let $f, g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}$ be convex, with no equality constraints, let Slater's condition hold, and let $p^*$ be finite. Then there is a $\lambda^* \ge 0$ with
$$ \inf_{x \in \mathbb{R}^n} \Big( f(x) + \sum_{i=1}^m \lambda^*_i g_i(x) \Big) = p^* . $$ {#eq:kkt-slater-value}
If $x^*$ is a minimizer, then $\lambda^*_i g_i(x^*) = 0$ for all $i$ and $x^*$ minimizes $\mathcal{L}(\cdot, \lambda^*)$. If moreover $f$ and the $g_i$ are differentiable, then $x^*$ is a KKT point with the multipliers $\lambda^*$.
:::

::: proof
The proof has four steps. Write $g(x) = (g_1(x), \dots, g_m(x))$, and $u \le v$ for vectors entry by entry.

1. *A convex set.* Let $\mathcal{G} = \{ (u, t) \in \mathbb{R}^m \times \mathbb{R} : g(x) \le u \text{ and } f(x) \le t \text{ for some } x \}$. It is convex: if $x$ serves $(u, t)$ and $x'$ serves $(u', t')$, then the convexity of $f$ and the $g_i$ shows that $(1 - s) x + s x'$ serves $(1 - s)(u, t) + s (u', t')$. The set $B = \{ (0, t) : t < p^* \}$ is convex too, and it does not meet $\mathcal{G}$. A point $(0, t)$ of $\mathcal{G}$ with $t < p^*$ would come from a feasible $x$ with $f(x) < p^*$.
2. *A separating hyperplane.* By @prop:cvxs-disjoint-separation there is $(\lambda, \lambda_0) \ne 0$ with $\lambda_0 s \le \langle \lambda, u \rangle + \lambda_0 t$ for all $s < p^*$ and $(u, t) \in \mathcal{G}$. The set $\mathcal{G}$ contains, with each point, all points with larger $u$ and larger $t$. So $\lambda \ge 0$ and $\lambda_0 \ge 0$, since otherwise the right side would be unbounded below. Let $s \to p^*$ to get $\langle \lambda, u \rangle + \lambda_0 t \ge \lambda_0 p^*$ on $\mathcal{G}$.
3. *The hyperplane is not vertical.* If $\lambda_0 = 0$, then $\lambda \ne 0$ and $\langle \lambda, u \rangle \ge 0$ on $\mathcal{G}$. The Slater point $\bar x$ gives $(g(\bar x), f(\bar x)) \in \mathcal{G}$, and $\langle \lambda, g(\bar x) \rangle < 0$ since $\lambda \ge 0$, $\lambda \ne 0$ and $g(\bar x) < 0$. This is a contradiction, so $\lambda_0 > 0$.
4. *The multipliers.* Put $\lambda^* = \lambda / \lambda_0 \ge 0$. For each $x$, the point $(g(x), f(x))$ lies in $\mathcal{G}$, so $f(x) + \langle \lambda^*, g(x) \rangle \ge p^*$. For a feasible $x$ the left side is at most $f(x)$, and the infimum of $f$ over $S$ is $p^*$. This proves @eq:kkt-slater-value. For a minimizer $x^*$, $p^* \le f(x^*) + \langle \lambda^*, g(x^*) \rangle \le f(x^*) = p^*$. So $\langle \lambda^*, g(x^*) \rangle = 0$, which gives $\lambda^*_i g_i(x^*) = 0$ term by term, and $x^*$ attains the infimum @eq:kkt-slater-value. If the functions are differentiable, Fermat's rule at this unconstrained minimizer of $\mathcal{L}(\cdot, \lambda^*)$ gives the first line of @eq:kkt-conditions.
:::

@fig:kkt-slater-separation draws the proof for one variable. The slope of the separating line is $-\lambda^*$, and Slater's condition keeps the line from being vertical. Affine equality constraints $Ax = b$ can be added, with $\mathcal{G}$ in $\mathbb{R}^m \times \mathbb{R}^p \times \mathbb{R}$ and a Slater point that satisfies the equations. Step 3 then also needs the rows of $A$ to be independent. S. Boyd and L. Vandenberghe give the details [@boyd2004, Section 5.3.2].

::: figure fig:kkt-slater-separation {fig=c4-kkt-slater-separation width=0.75}
The problem "minimize $x^2 + 1$ subject to $(x - 2)(x - 4) \le 0$", with $p^* = 5$ at $x^* = 2$. The curve is the set of the pairs $(g(x), f(x))$ for $0 \le x \le 3$, and the tinted set $\mathcal{G}$ lies above and to the right of it. The line $t = 5 - 2u$ through $(0, 5)$ supports $\mathcal{G}$, and its slope gives $\lambda^* = 2$.
:::

Compare this with @thm:kkt-licq. There the multipliers came from a local linearization at $x^*$. Here they come from a global separation, and they exist even when the functions are not differentiable. The theorem is the first half of the milestone of this book. Chapter 4 reads @eq:kkt-slater-value as strong duality: the best lower bound $\inf_x \mathcal{L}(x, \lambda)$ over all $\lambda \ge 0$ equals $p^*$.

One more consequence: the multipliers belong to the problem, not to one minimizer.

::: proposition prop:kkt-multipliers-independent (The multipliers do not depend on the minimizer)
Let @eq:kkt-problem be a convex program with differentiable functions. If $(\lambda^*, \nu^*)$ are multipliers for one KKT point $x^*$, they are multipliers for every minimizer.
:::

::: proof
By the proof of @thm:kkt-sufficient, $x^*$ minimizes $\mathcal{L}(\cdot) = \mathcal{L}(\cdot, \lambda^*, \nu^*)$ over $\mathbb{R}^n$, with the value $\mathcal{L}(x^*) = f(x^*) = p^*$. Let $x^{**}$ be another minimizer. Then $p^* \le \mathcal{L}(x^{**}) = p^* + \sum_i \lambda^*_i g_i(x^{**}) \le p^*$, so each $\lambda^*_i g_i(x^{**}) = 0$ and $x^{**}$ also minimizes $\mathcal{L}$. Fermat's rule gives $\nabla \mathcal{L}(x^{**}) = 0$.
:::

::: lean prop:kkt-multipliers-independent
:::

::: check chk:kkt-convex
For "minimize $x^2 + 1$ subject to $(x - 2)(x - 4) \le 0$", find a Slater point and the multiplier at $x^* = 2$. Check that $x^2 + 1 + 2 (x - 2)(x - 4)$ has the minimum $5$ on $\mathbb{R}$.
:::
