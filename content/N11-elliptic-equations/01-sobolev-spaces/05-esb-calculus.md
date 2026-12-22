---
title: Rules of calculus
---

## Products and compositions

Weak derivatives obey the usual rules as soon as each term has a meaning.

::: proposition prop:esb-chain (Product and chain rule)
Let $1 \le p < \infty$.

1. If $u$ and $v$ are in $W^{1,p}(U)$ and bounded, then $uv \in W^{1,p}(U)$ and $\partial_i (uv) = u \, \partial_i v + v \, \partial_i u$.
2. Let $f \in C^1(\mathbb{R})$ with $|f'| \le M$, and let $f(0) = 0$ if $U$ has infinite measure. If $u \in W^{1,p}(U)$, then $f(u) \in W^{1,p}(U)$ and $\partial_i f(u) = f'(u) \, \partial_i u$.
:::

::: proof
*Part 1.* Let $\varphi$ be a test function, and let $u_\varepsilon = u * \rho_\varepsilon$ and $v_\varepsilon = v * \rho_\varepsilon$ near its support. For these smooth functions
$$ \int_U u_\varepsilon v_\varepsilon \, \partial_i \varphi \, dx = -\int_U (u_\varepsilon \, \partial_i v_\varepsilon + v_\varepsilon \, \partial_i u_\varepsilon) \, \varphi \, dx . $$
Along a sequence $\varepsilon \to 0$ we have $u_\varepsilon \to u$ almost everywhere and $\partial_i v_\varepsilon \to \partial_i v$ in $L^p$ near the support of $\varphi$. Also $|u_\varepsilon| \le \lVert u \rVert_{L^\infty}$. So
$$ u_\varepsilon \, \partial_i v_\varepsilon - u \, \partial_i v = u_\varepsilon (\partial_i v_\varepsilon - \partial_i v) + (u_\varepsilon - u) \, \partial_i v \to 0 $$
in $L^1$ near the support of $\varphi$: the first term by the bound for $u_\varepsilon$, the second by dominated convergence. The other terms are alike. In the limit we get the claim, and the right side of the product rule is in $L^p(U)$.

*Part 2.* By @thm:esb-meyers-serrin there are smooth $u_j \to u$ in $W^{1,p}(U)$, and after a change to a subsequence $u_j \to u$ almost everywhere. By the mean value theorem $|f(u_j) - f(u)| \le M |u_j - u|$, so $f(u_j) - f(u) \to 0$ in $L^p(U)$. For the gradients
$$ f'(u_j) \nabla u_j - f'(u) \nabla u = f'(u_j) (\nabla u_j - \nabla u) + \big( f'(u_j) - f'(u) \big) \nabla u , $$
and both terms tend to $0$ in $L^p(U)$, the second by dominated convergence with the bound $2M |\nabla u|$. Now pass to the limit in @eq:esb-weak-derivative for $f(u_j)$. Finally $|f(u)| \le |f(0)| + M|u|$, which is in $L^p(U)$.
:::

## The positive part

Cutting a function at a height is the most useful operation of this book, because it needs no smoothness of the equation. For a number $t$ let $t_+ = \max(t, 0)$ and $t_- = \max(-t, 0)$, so $t = t_+ - t_-$ and $|t| = t_+ + t_-$. The function $t_+$ is not of class $C^1$. Its corner does no harm.

::: lemma lem:esb-truncation (Truncation)
Let $1 \le p < \infty$ and $u \in W^{1,p}(U)$.

1. The functions $u_+$, $u_-$ and $|u|$ are in $W^{1,p}(U)$. We have $\nabla u_+ = \nabla u$ almost everywhere on $\{u > 0\}$ and $\nabla u_+ = 0$ almost everywhere on $\{u \le 0\}$.
2. For each $c \in \mathbb{R}$ we have $\nabla u = 0$ almost everywhere on $\{u = c\}$.
3. For $k \ge 0$ the functions $\min(u, k)$ and $(u - k)_+$ are in $W^{1,p}(U)$. Their gradients are $\nabla u$ on $\{u < k\}$ and on $\{u > k\}$, and $0$ elsewhere.
:::

::: proof
*Part 1.* For $\varepsilon > 0$ let $f_\varepsilon(t) = \sqrt{t^2 + \varepsilon^2} - \varepsilon$ for $t > 0$ and $f_\varepsilon(t) = 0$ for $t \le 0$. This is of class $C^1$ with $f_\varepsilon(0) = 0$ and $0 \le f_\varepsilon' < 1$. By @prop:esb-chain
$$ \int_U f_\varepsilon(u) \, \partial_i \varphi \, dx = -\int_{\{u > 0\}} \frac{u}{\sqrt{u^2 + \varepsilon^2}} \, \partial_i u \, \varphi \, dx . $$
As $\varepsilon \to 0$, $f_\varepsilon(u) \to u_+$ and the fraction tends to $1$. The integrands are at most $|u \, \partial_i \varphi|$ and $|\varphi \, \partial_i u|$. So $u_+$ has the weak derivative $\mathbf{1}_{\{u > 0\}} \partial_i u$. Then use $u_- = (-u)_+$ and $|u| = u_+ + u_-$.

*Part 2.* For $c = 0$ part 1 gives $\nabla u = \nabla u_+ - \nabla u_- = \mathbf{1}_{\{u \ne 0\}} \nabla u$. For another $c$ use this for $u - c$ on balls $B \Subset U$, where constants are in $W^{1,p}$.

*Part 3.* On each ball $B \Subset U$ part 1 for $u - k$ gives the gradient of $(u - k)_+$. Since $0 \le (u - k)_+ \le u_+$, this function is in $L^p(U)$. And $\min(u, k) = u - (u - k)_+$.
:::

@fig:esb-truncation shows the operations. By part 2 it does not matter in part 3 on which side we count the set $\{u = k\}$.

::: figure fig:esb-truncation {fig=n11-esb-truncation width=0.95}
A function $u$ on an interval, its positive part $u_+$, and the two pieces $\min(u, k)$ and $(u - k)_+$ of a cut at the height $k$. The energy of $u$ is the sum of the energies of the two pieces.
:::

::: example ex:esb-split (Energy splits at a height)
For $u \in H^1(U)$ and $k \ge 0$ let $v = \min(u, k)$ and $w = (u - k)_+$. Then $u = v + w$, and $\nabla v \cdot \nabla w = 0$ almost everywhere, since at each point one of the two is $0$. So $\int |\nabla u|^2 = \int |\nabla v|^2 + \int |\nabla w|^2$. Chapter 9 uses this at infinitely many heights.
:::

## Lipschitz functions and changes of variables

::: proposition prop:esb-lipschitz (Lipschitz functions)
1. Let $u$ be Lipschitz on each compact subset of $U$. Then $u$ has a weak gradient, and it is equal to the classical gradient almost everywhere. If $|u(x) - u(y)| \le L|x - y|$ on $U$, then $|\nabla u| \le L$ almost everywhere.
2. Let $B$ be a ball. A function $u \in L^\infty(B)$ is in $W^{1,\infty}(B)$ if and only if it agrees almost everywhere with a Lipschitz function. The smallest Lipschitz constant is the supremum of $|\nabla u|$, up to null sets.
:::

::: proof
*Part 1.* Let $\varphi$ be a test function. After multiplication by a cutoff function for the support of $\varphi$, extended by $0$, $u$ is a Lipschitz function on $\mathbb{R}^n$. By Rademacher's theorem (@prop:phj-rademacher) the quotients $\frac{u(x + h e_i) - u(x)}{h}$ converge to $\partial_i u(x)$ for almost every $x$. They are bounded by the Lipschitz constant. A shift of the variable gives
$$ \int \frac{u(x + he_i) - u(x)}{h} \, \varphi(x) \, dx = -\int u(x) \, \frac{\varphi(x) - \varphi(x - he_i)}{h} \, dx , $$
and for $h \to 0$ dominated convergence gives @eq:esb-weak-derivative. At a point where $u$ is differentiable, $|\nabla u|$ is the slope in the direction of $\nabla u$, so it is at most $L$.

*Part 2.* One direction is part 1. Let $u \in W^{1,\infty}(B)$ with $|\nabla u| \le L$ almost everywhere. On a smaller ball with the same center $|\nabla (u * \rho_\varepsilon)| = |(\nabla u) * \rho_\varepsilon| \le L$ for small $\varepsilon$. A ball is convex, so $u * \rho_\varepsilon$ has the Lipschitz constant $L$ there. For $\varepsilon \to 0$ we get $|u(x) - u(y)| \le L|x - y|$ for all $x, y$ outside a null set. So $u$ agrees with a Lipschitz function almost everywhere.
:::

The ball can be replaced by any convex open set, but not by any open set. In the slit disc of @pit:esb-boundary-smooth the gradient of $u$ is bounded, and near the slit $u$ is close to $0$ on one side and to $2\pi$ on the other.

To flatten a boundary, or to reflect a function, we change variables by maps that have corners. A bijection $\Phi \colon V \to U$ between open sets is a **bi-Lipschitz map** if there is a constant $M \ge 1$ with
$$ \frac1M |x - y| \le |\Phi(x) - \Phi(y)| \le M |x - y| \qquad \text{for all } x, y \in V . $$

::: proposition prop:esb-change (Change of variables)
Let $\Phi \colon V \to U$ be a bi-Lipschitz map with the constant $M$, let $1 \le p < \infty$ and $u \in W^{1,p}(U)$. Then $u \circ \Phi \in W^{1,p}(V)$, with $\nabla(u \circ \Phi) = D\Phi^T \, (\nabla u \circ \Phi)$ almost everywhere, and $\lVert u \circ \Phi \rVert_{W^{1,p}(V)} \le C \lVert u \rVert_{W^{1,p}(U)}$. The constant $C$ depends only on $n$, $p$ and $M$.
:::

::: proof
*Measure.* A cube of side $s$ in $U$ lies in a ball of radius $\sqrt n \, s$ with its center in the cube. So the image of the cube under $\Phi^{-1}$ lies in a ball of radius $\sqrt n M s$. Lipschitz maps keep null sets (@thm:cvar-lipschitz-null). By coverings with small cubes $|\Phi^{-1}(A)| \le C_1 |A|$ for each measurable $A \subseteq U$, with $C_1 = \omega_n n^{n/2} M^n$. It follows for step functions and then for all measurable $g \ge 0$ that $\int_V g \circ \Phi \, dx \le C_1 \int_U g \, dx$.

*Smooth functions.* Let $u \in C^\infty(U) \cap W^{1,p}(U)$. Then $u \circ \Phi$ is Lipschitz on compact subsets of $V$. The components of $\Phi$ are Lipschitz, so $\Phi$ is differentiable almost everywhere. There the classical chain rule gives the formula, and by @prop:esb-lipschitz this is the weak gradient. The entries of $D\Phi$ are at most $M$, and the first step gives the estimate.

*All functions.* Let $u_j \to u$ in $W^{1,p}(U)$ with such $u_j$. By the estimate $(u_j \circ \Phi)$ is a Cauchy sequence in $W^{1,p}(V)$. By the first step $u_j \circ \Phi \to u \circ \Phi$ and $\nabla u_j \circ \Phi \to \nabla u \circ \Phi$ in $L^p(V)$. So the formula and the estimate hold for $u$.
:::

::: check chk:esb-calculus
1. Let $u \in H^1(U)$. Which function is $\nabla (u^2)$, and in which space is it, if $u$ is bounded?
2. Compute the weak derivative of $(\sin x)_+$ on $(-\pi, \pi)$.
3. Let $u \in H^1(U)$ with $\int_U \nabla u \cdot \nabla u_- \, dx \ge 0$. What follows for $\nabla u_-$?
:::
