---
title: Directional derivatives are not enough
---

A function of one variable is differentiable at a point if its difference quotients have a limit. In several variables you can look along each line through the point. Suppose that every such line gives a derivative. Is the function differentiable?

::: example ex:lipf-slopes (Slopes that are not linear)
Let $g(x, y) = \frac{x^2 y}{x^2 + y^2}$ and $g(0, 0) = 0$. For every real $t$ and every vector $v$ we have $g(tv) = t \, g(v)$. So the restriction of $g$ to each line through $0$ is linear, and the derivative at $0$ in the direction $v$ exists and is equal to $g(v)$.

These numbers are not linear in $v$. The slope is $0$ in the directions $(1, 0)$ and $(0, 1)$, so a derivative at $0$ would have to be the zero map. But $g(1, 1) = \frac12$. The function is not differentiable at $0$.

Is $g$ too wild for calculus? Away from $0$ its partial derivatives are
$$ \partial_x g = \frac{2xy^3}{(x^2 + y^2)^2} , \qquad \partial_y g = \frac{x^2 (x^2 - y^2)}{(x^2 + y^2)^2} . $$ {#eq:lipf-slopes-gradient}
Since $2|xy| \le x^2 + y^2$, neither is larger than $1$ in absolute value. So $|\nabla g| \le \sqrt2$ away from $0$. By the mean value theorem $|g(p) - g(q)| \le \sqrt2 \, |p - q|$ if the segment from $p$ to $q$ does not contain $0$. The other pairs are limits of such pairs, and $g$ is continuous. So the bound holds for all $p$ and $q$.
:::

The number $\sqrt2$ is a constant for which the bound holds. It is not the smallest one: @exr:lipf-opening-constant shows that the smallest constant is $1$. @fig:lipf-opening shows the function and its slopes.

::: definition def:lipf-constant (Lipschitz constant)
Let $A$ be a subset of a metric space with the distance $d$. A map $f \colon A \to \mathbb{R}^N$ is **Lipschitz** if there is a number $L \ge 0$ with
$$ |f(a) - f(b)| \le L \, d(a, b) \qquad \text{for all } a, b \in A . $$ {#eq:lipf-constant}
We then say that $f$ has the constant $L$. The smallest such $L$ is $\operatorname{Lip}(f)$, the supremum of the quotients $\frac{|f(a) - f(b)|}{d(a, b)}$ over $a \ne b$. If $A$ has at most one point, then $\operatorname{Lip}(f) = 0$.
:::

N3 studied [[lipschitz-map|Lipschitz maps]] between metric spaces. Here the question is how close they are to linear maps.

One bad point does no harm to an integral. But the bad points can also be dense.

::: example ex:lipf-sum (A dense set of corners)
Let $q_1, q_2, \dots$ be the rational numbers of $[0, 1]$, each of them once, and let
$$ f(x) = \sum_{j=1}^{\infty} 2^{-j} |x - q_j| . $$ {#eq:lipf-sum}
Each term has the constant $2^{-j}$, so $f$ has the constant $\sum_j 2^{-j} = 1$. For $x > 1$ the slope is $1$, so $\operatorname{Lip}(f) = 1$.

The quotient $\frac{f(x+h) - f(x)}{h}$ is a sum of terms of size at most $2^{-j}$, so we can pass to the limit in each term (@thm:mct-dominated for the counting measure). If $x$ is not one of the $q_j$, then $f$ is differentiable at $x$, and
$$ f'(x) = \sum_{j=1}^{\infty} 2^{-j} \operatorname{sign}(x - q_j) . $$
At $x = q_k$ the term with the index $k$ has the slopes $2^{-k}$ on the right and $-2^{-k}$ on the left. So the two derivatives of $f$ from the sides differ by $2 \cdot 2^{-k}$, and $f$ has a corner at each rational number of $[0, 1]$. @fig:lipf-sum shows this.
:::

::: figure fig:lipf-sum {fig=n20-lipf-sum width=0.95}
The function of @ex:lipf-sum with the order $0, 1, \frac12, \frac13, \frac23, \frac14, \frac34, \frac15, \dots$ of the rational numbers. (a) The sums of the first $1$, $3$ and $11$ terms; the last curve differs from $f$ by at most $2^{-11}$ on $[0, 1]$. (b) The derivative of the sum of $11$ terms jumps at each of the $11$ points, by $2 \cdot 2^{-k}$ at $q_k$.
:::

The corners of $f$ are dense, but they form a countable set, a set of measure $0$. Can a Lipschitz function have more bad points? A first idea is to sum more functions with corners. A sum of finite total slope has room for countably many corners only. The answer to the general question is Rademacher's theorem in @sec:lipf-rademacher: the bad set of a Lipschitz map has measure $0$. In @sec:lipf-null-sets we see that on the line nothing more can be said.

::: check chk:lipf-opening
1. Which linear map would be the derivative of $g$ at $0$ if it existed? Which point shows that it is not?
2. Is $x \mapsto \sqrt{|x|}$ Lipschitz on $[-1, 1]$? Is it Lipschitz on $[1, \infty)$?
3. What is $f'(x)$ in @ex:lipf-sum for $x < 0$?
:::
