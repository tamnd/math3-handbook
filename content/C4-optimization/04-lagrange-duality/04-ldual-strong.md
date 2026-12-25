---
title: Strong duality
---

When $d^* = p^*$, the problem has **strong duality**: the best lower bound from the prices is the optimal value. Weak duality holds for every problem, but strong duality does not. This section proves it for convex problems with a Slater point, and gives two examples where it fails.

## The picture

Look again at the proof of @thm:kkt-convex-slater. It worked in the space of the pairs $(u, t)$, with the set
$$ \mathcal{G} = \{ (u, t) \in \mathbb{R}^m \times \mathbb{R} : g(x) \le u \text{ and } f(x) \le t \text{ for some } x \} . $$
For one constraint, a price $\lambda \ge 0$ gives the lines $t + \lambda u = c$ of slope $-\lambda$. The value $q(\lambda) = \inf_x ( f(x) + \lambda g(x) )$ is the largest $c$ such that $\mathcal{G}$ lies on or above the line, so $q(\lambda)$ is the height where the highest such line meets the axis $u = 0$. The dual problem looks for the line that meets the axis highest. The primal value $p^*$ is the lowest point of $\mathcal{G}$ on the axis. Strong duality says that some line, or a sequence of lines, reaches up to $(0, p^*)$.

When $\mathcal{G}$ is convex, the supporting hyperplane theorem puts a line through the boundary point $(0, p^*)$ with all of $\mathcal{G}$ above it. The only danger is a vertical line, which has no slope $-\lambda$. Slater's condition puts a point of $\mathcal{G}$ strictly to the left of the axis, and a vertical line through $(0, p^*)$ with $\mathcal{G}$ on its right cannot exist. This was the proof of @thm:kkt-convex-slater, and its result is strong duality.

## The theorem

::: theorem thm:ldual-strong-duality (Strong duality for convex problems) {lean="none: Mathlib has no strong duality theorem for convex programs"}
Let $f, g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}$ be convex, let the equality constraints be $Ax = b$ for a $p \times n$ matrix $A$, and let some $\bar x$ with $A \bar x = b$ have $g_i(\bar x) < 0$ for all $i$. If $p^*$ is finite, then $d^* = p^*$, and the dual problem has an optimal pair.
:::

::: proof
The proof has four steps, the four steps of @thm:kkt-convex-slater, now with the equations.

1. *Fewer equations.* If the rows of $A$ are dependent, drop rows one at a time until the rest are independent. The feasible set does not change, since $A \bar x = b$ is consistent. A dual pair of the smaller problem becomes a dual pair of the full problem with the price $0$ on the dropped rows and the same value of $q$. So assume that the rows of $A$ are independent.
2. *Separation.* The set $\mathcal{G}$ of the triples $(u, v, t)$ with $g(x) \le u$, $Ax - b = v$ and $f(x) \le t$ for some $x$ is convex, since the $g_i$ and $f$ are convex and $Ax - b$ is affine. It does not meet the convex set of the points $(0, 0, s)$ with $s < p^*$. By @prop:cvxs-disjoint-separation, there is $(\lambda, \nu, \mu) \ne 0$ with
$$ \langle \lambda, u \rangle + \langle \nu, v \rangle + \mu t \ge \mu p^* \quad \text{for all } (u, v, t) \in \mathcal{G} , $$
after $s \to p^*$, as in step 2 of @thm:kkt-convex-slater. Since $\mathcal{G}$ contains, with each point, all points with larger $u$ and larger $t$, also $\lambda \ge 0$ and $\mu \ge 0$.
3. *Not vertical.* Suppose $\mu = 0$. The point $\bar x$ gives $(g(\bar x), 0, f(\bar x)) \in \mathcal{G}$, so $\langle \lambda, g(\bar x) \rangle \ge 0$. With $\lambda \ge 0$ and $g(\bar x) < 0$, this forces $\lambda = 0$. Then $\langle \nu, Ax - b \rangle \ge 0$ for all $x$. An affine function of $x$ that is bounded below is constant, so $A^{\mathsf T} \nu = 0$, and $\nu = 0$ since the rows of $A$ are independent. This contradicts $(\lambda, \nu, \mu) \ne 0$. So $\mu > 0$.
4. *A dual optimal pair.* Put $\lambda^* = \lambda / \mu \ge 0$ and $\nu^* = \nu / \mu$. Every $x$ gives the point $(g(x), Ax - b, f(x))$ of $\mathcal{G}$, so $\mathcal{L}(x, \lambda^*, \nu^*) \ge p^*$. Hence $q(\lambda^*, \nu^*) \ge p^*$. By weak duality $q(\lambda^*, \nu^*) \le d^* \le p^*$, so all three are equal, and $(\lambda^*, \nu^*)$ is dual optimal.
:::

This is the second half of the milestone of this book. For convex problems with a Slater point, the minimum of the primal equals the maximum of the dual. The multipliers of Chapter 3 are the solutions of the dual, and the dual can be solved in their place. For affine inequality constraints the strict inequality $g_i(\bar x) < 0$ is not needed: a feasible point is enough [@boyd2004, Section 5.2.3]. In particular, a linear program with a finite value always has strong duality, which Chapter 5 proves by the simplex method.

## The KKT conditions as a zero gap

With strong duality, the optimal pairs are the KKT points of Chapter 3. Part 1 of the next statement holds for any problem whose functions are differentiable, convex or not. Part 2 needs convexity.

::: proposition prop:ldual-kkt-gap (The KKT conditions and the gap)
Let $f$, $g_i$ and $h_j$ be differentiable on $\mathbb{R}^n$.

1. If $x^*$ is primal optimal, $(\lambda^*, \nu^*)$ is dual optimal and $p^* = d^*$, then $x^*$ is a KKT point with the multipliers $(\lambda^*, \nu^*)$.
2. If the problem is convex and $x^*$ is a KKT point with the multipliers $(\lambda^*, \nu^*)$, then $x^*$ is primal optimal, $(\lambda^*, \nu^*)$ is dual optimal and $p^* = d^*$.
:::

::: proof
For 1, the chain
$$ f(x^*) = q(\lambda^*, \nu^*) \le \mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*) + \sum_i \lambda^*_i g_i(x^*) \le f(x^*) $$
is an equality. So $\sum_i \lambda^*_i g_i(x^*) = 0$, which gives complementary slackness term by term, and $x^*$ minimizes $\mathcal{L}(\cdot, \lambda^*, \nu^*)$ over $\mathbb{R}^n$. By Fermat's rule its gradient is $0$ at $x^*$. Feasibility and $\lambda^* \ge 0$ hold by assumption. For 2, the proof of @thm:kkt-sufficient showed that $x^*$ minimizes $\mathcal{L}(\cdot, \lambda^*, \nu^*)$, with the value $f(x^*)$. So $q(\lambda^*, \nu^*) = f(x^*)$, and @cor:ldual-certificate finishes the proof.
:::

::: lean prop:ldual-kkt-gap
:::

So for a convex differentiable problem with a Slater point, there are three ways to say the same thing. The point $x^*$ and the pair $(\lambda^*, \nu^*)$ satisfy the KKT conditions. They form a saddle point of the Lagrange function. They solve the primal and the dual with no gap. Chapters 9 and 10 build methods on each of the three.

## When the gap is positive

Without convexity, or without a Slater point, the gap can be positive.

::: proposition prop:ldual-positive-gap (Two problems with a positive gap)
1. The problem "minimize $(x^2 - 1)^2 - 2x$ subject to $x \le 0$" on $\mathbb{R}$ has $p^* = 1$ and $d^* = 0$.
2. The problem "minimize $e^{-x}$ subject to $x^2 / y \le 0$" on $D = \{ (x, y) : y > 0 \}$ is convex and has $p^* = 1$ and $d^* = 0$.
:::

::: proof
1. The derivative $f'(x) = 4x^3 - 4x - 2$ is negative for $x \le 0$, since $4x(x^2 - 1) \le \frac{8}{3\sqrt3} < 2$ there. So $f$ decreases on $(-\infty, 0]$, and $p^* = f(0) = 1$. For the dual,
$$ q(\lambda) = \inf_x \big( (x^2 - 1)^2 + (\lambda - 2) x \big) \le \min \big( \lambda - 2, \ 2 - \lambda \big) = -\lvert \lambda - 2 \rvert , $$
from $x = 1$ and $x = -1$. At $\lambda = 2$ the function $(x^2 - 1)^2$ has the infimum $0$. So $d^* = q(2) = 0$.
2. The function $x^2 / y$ is convex on $D$, as the perspective of $x^2$ (@prop:cvxf-perspective). A feasible point has $x = 0$, so $p^* = e^0 = 1$. For $\lambda \ge 0$, take $x = t$ and $y = t^3$ with $t \to \infty$. Then $e^{-t} + \lambda / t \to 0$, and the Lagrange function is positive, so $q(\lambda) = 0$ and $d^* = 0$.
:::

::: lean prop:ldual-positive-gap
:::

@fig:ldual-gap shows the first problem. The set $\mathcal{G}$, here the set of the pairs $(x, f(x))$, is not convex, and the best line touches it at two points on both sides of the axis. In the second problem the set $\mathcal{G}$ is convex, but no point of the domain has $x^2 / y < 0$. The set $\mathcal{G}$ does not reach to the left of the axis, and the separating line is vertical.

::: figure fig:ldual-gap {fig=c4-ldual-gap width=0.75}
The curve of the pairs $(u, t) = (x, (x^2 - 1)^2 - 2x)$ for $-1.6 \le x \le 1.6$, with the feasible part $u \le 0$ in the accent colour. Its lowest point on the axis is $(0, 1) = (0, p^*)$. The dashed line $t = -2u$ touches the curve at $u = -1$ and $u = 1$ and meets the axis at $d^* = 0$. The gap is $1$.
:::

::: check chk:ldual-strong
For "minimize $x$ subject to $x^2 \le 0$", compute $q(\lambda)$ for $\lambda > 0$ and find $d^*$. Is the gap positive? Is there a dual optimal $\lambda$?
:::
