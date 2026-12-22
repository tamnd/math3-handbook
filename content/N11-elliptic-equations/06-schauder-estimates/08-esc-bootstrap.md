---
title: More derivatives, and nonlinear terms
---

## Smooth data, smooth solutions

If the data have $k$ more derivatives, we differentiate the equation $k$ times. The derivative of a solution solves an equation of the same kind, and the estimate applies again.

::: theorem thm:esc-higher (Higher derivatives)
Let $k \ge 0$ be an integer. Let $L$ be uniformly elliptic on $U$ with coefficients in $C^{k,\gamma}(\bar U)$, and let $f \in C^{k,\gamma}(\bar U)$.

1. If $u \in C^2(U)$ is bounded and $Lu = f$ in $U$, then $u \in C^{k+2,\gamma}(\bar V)$ for each open $V \Subset U$.
2. Let $U$ be bounded with a boundary of class $C^{k+2,\gamma}$ and let $G \in C^{k+2,\gamma}(\bar U)$. If $u \in C^2(\bar U)$, $Lu = f$ in $U$ and $u = G$ on $\partial U$, then $u \in C^{k+2,\gamma}(\bar U)$.

In both cases the norm of $u$ is at most $C \big( \sup_U |u| + \lVert f \rVert_{C^{k,\gamma}} \big)$, in case 2 with the additional term $\lVert G \rVert_{C^{k+2,\gamma}}$. Here $C$ does not depend on $u$, $f$ and $G$.
:::

::: proof
For $k = 0$ these are @eq:esc-interior-set and @thm:esc-global. Let $k \ge 1$, and let the theorem hold for $k - 1$.

*Part 1.* We know that $u$ is in $C^{k+1,\gamma}$ on compact subsets, with a bound. Let $v = \partial_l u$. If $v$ is of class $C^2$, then
$$ L v = \partial_l f + \sum_{i,j} (\partial_l a_{ij}) \, \partial_{ij} u - (\partial_l b) \cdot \nabla u - (\partial_l c) \, u . $$ {#eq:esc-derivative-equation}
The right side is in $C^{k-1,\gamma}$ on compact subsets. By the theorem for $k - 1$ we get $v \in C^{k+1,\gamma}$, and so $u \in C^{k+2,\gamma}$. For $k \ge 2$ the function $v$ is of class $C^2$ by the induction hypothesis.

For $k = 1$ use difference quotients. Let $v_h = D_l^h u$, and let $g^h(x) = g(x + h e_l)$. By @lem:edq-rules
$$ L v_h = D_l^h f + \sum_{i,j} (D_l^h a_{ij}) \, (\partial_{ij} u)^h - (D_l^h b) \cdot (\nabla u)^h - (D_l^h c) \, u^h . $$
For $g \in C^{1,\gamma}$ we have $D_l^h g(x) = \int_0^1 \partial_l g(x + \tau h e_l) \, d\tau$. So the norm of $D_l^h g$ in $C^{0,\gamma}$ is at most the norm of $\partial_l g$ on a slightly larger set. The right side is therefore bounded in $C^{0,\gamma}$ on compact subsets, for all small $h$, and so is $\sup |v_h|$. By @eq:esc-interior-set the functions $v_h$ are bounded in $C^{2,\gamma}$ on each ball in $U$. By @prop:esc-compact a sequence $v_{h_j}$ with $h_j \to 0$ converges in $C^2$ of the ball, and the limit is $\partial_l u$. So $\partial_l u$ is of class $C^2$.

*Part 2.* As in the proof of @thm:esc-global, let $G = 0$ and flatten the boundary. The coefficients @eq:esc-flat-operator contain at most two derivatives of $\Psi$, so they are in $C^{k,\gamma}$. Let $w$ be the solution in the half-ball. We show by induction on $k$: if $w \in C^2(\bar B_1^+)$ is $0$ on the flat side, and $\tilde L w = \tilde f$ with $\tilde f$ and the coefficients in $C^{k,\gamma}(\bar B_1^+)$, then $w \in C^{k+2,\gamma}(\bar B_{1/2}^+)$, with a bound by $\sup |w|$ and the norm of $\tilde f$. By a change of scale and a cover the same holds for $\bar B_s^+$ with each $s < 1$. For $k = 0$ this is @lem:esc-half-ball. Let $k \ge 1$. For $l < n$ the functions $\partial_l w$ and $D_l^h w$ are $0$ on the flat side. So the argument of part 1 works for them, with @lem:esc-half-ball in place of the interior estimate and the claim for $k - 1$ in place of the theorem. It gives $\partial_l w \in C^{k+1,\gamma}$ in a smaller half-ball. All terms on the right side of @eq:esc-last are now in $C^{k,\gamma}$, so $\partial_{nn} w$ is too. Hence $w \in C^{k+2,\gamma}$.
:::

If the coefficients, $f$, $G$ and the boundary are smooth, the theorem holds for all $k$, and $u \in C^\infty(\bar U)$. As in @cor:edq-smooth, nothing is lost at any step: $k$ derivatives of $f$ give $k + 2$ derivatives of $u$.

## Climbing a ladder

The real strength shows if the right side depends on the solution.

::: proposition prop:esc-semilinear (Bounded solutions are smooth)
Let $f \in C^\infty(\mathbb{R})$, and let $u \in H^1(U)$ be a bounded weak solution of $-\Delta u = f(u)$ in $U$. Then $u \in C^\infty(U)$, after a change on a null set.
:::

::: proof
*First step.* The function $f(u)$ is bounded. By @thm:esc-divergence with $A = I$ and $F = 0$, applied on small balls, $u$ is of class $C^{1,\gamma}$ on each $V \Subset U$. By @prop:emx-classical $u$ is of class $C^2$, and the equation holds at each point.

*The next steps.* Suppose that $u \in C^{m,\gamma}(\bar V)$ for each $V \Subset U$, with some $m \ge 1$. By the chain rule and @prop:esc-rules $f(u)$ has the same property. By @thm:esc-higher with $k = m$ we get $u \in C^{m+2,\gamma}(\bar V)$ for each $V \Subset U$. So $m$ can be replaced by $m + 2$, and we start again.
:::

This is **bootstrapping**: a little smoothness of $u$ makes the right side $f(u)$ smoother, the equation gives $u$ two more derivatives, and these go back into the right side. The ladder is
$$ L^\infty \to C^{1,\gamma} \to C^{3,\gamma} \to C^{5,\gamma} \to \dots . $$
Each step is an application of a linear theorem. The first step is the one that needs care, because it starts with no smoothness at all.

::: pitfall pit:esc-unbounded (The first step needs a bound)
Let $n \ge 3$ and $u = -2 \log |x|$ in $B_1$. Then $-\Delta u = \frac{2(n-2)}{|x|^2} = 2(n-2) \, e^u$, and $u \in H^1(B_1)$ is a weak solution (@chk:esc-bootstrap). The function $f(s) = 2(n-2) e^s$ is smooth. But $u$ is not even bounded. Bootstrapping starts only if $f(u)$ is in a space from which the linear theory gives something better. Chapter 8 returns to this for $f(u) = |u|^{p-1} u$.
:::

For equations whose coefficients depend on $\nabla u$ the ladder has one more broken rung at the bottom. Freezing asks for Hölder continuous coefficients, so $\nabla u$ must be Hölder continuous before the first step. Chapter 9 supplies this step by a new idea, and Chapter 11 puts the parts together.

::: check chk:esc-bootstrap
1. Prove the claims in @pit:esc-unbounded. Where is $n \ge 3$ used?
2. Let $f(s) = |s|^{1/2}$. How smooth does the ladder make a bounded solution $u$ near a point with $u \ne 0$, and near a point with $u = 0$?
3. In the proof of part 2 of @thm:esc-higher, why does $D_n^h w$ not work?
4. Let $u$ be a bounded weak solution of $-\Delta u = \lambda u$. How many steps lead to $C^{10}$?
:::
