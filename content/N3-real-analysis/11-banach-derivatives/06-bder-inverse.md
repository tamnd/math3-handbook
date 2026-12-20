---
title: The inverse function theorem
---

A bounded linear map $A$ with a bounded inverse is a bijection of $X$ onto $Y$. A $C^1$ map is close to its derivative near a point. The inverse function theorem says that the bijection survives near the point when $Df(a)$ has a bounded inverse. We solve $f(x) = y$ by the contraction principle of Chapter 8, and the proof gives explicit radii.

## Local inverses

::: definition def:bder-local-inverse (Local inverse)
Let $U \subseteq X$ be open, let $f \colon U \to Y$, and let $a \in U$. Let $U_0 \subseteq U$ be an open set that contains $a$, and let $V_0 \subseteq Y$ be an open set that contains $f(a)$, such that $f$ maps $U_0$ bijectively onto $V_0$. The inverse $g \colon V_0 \to U_0$ of this bijection is a **local inverse** of $f$ at $a$.
:::

::: lean def:bder-local-inverse
:::

A local inverse describes all solutions $x \in U_0$ of the equation $f(x) = y$ for $y \in V_0$: there is exactly one, and it is $g(y)$. Other solutions may lie outside $U_0$.

## The theorem

The idea of the proof is in @fig:bder-contraction-inverse. Let $A = Df(a)$. To solve $f(x) = y$ we replace $f$ by its linear part and correct: $x_{k+1} = x_k + A^{-1}(y - f(x_k))$. This is the iteration of the map $\varphi_y(x) = x + A^{-1}(y - f(x))$, whose fixed points are the solutions. Its derivative $I - A^{-1} Df(x)$ is small near $a$, so $\varphi_y$ is a contraction there.

::: figure fig:bder-contraction-inverse {fig=n3-bder-contraction-inverse width=0.9}
The contraction for $f(x) = x^3 + x$ near $a = 1$, where $f(a) = 2$ and $A = f'(1) = 4$. (a) The graph of $f$ and the line at height $y = 2.3$, which meets the graph in the shaded box. (b) The map $\varphi(x) = x + (2.3 - f(x))/4$ on $[0.6, 1.4]$, where $|\varphi'| \le 0.72$. The iterates from $0.6$ close in on the fixed point $1.0712$, the solution of $f(x) = 2.3$.
:::

::: theorem thm:bder-inverse-function (Inverse function theorem)
Let $X$ and $Y$ be Banach spaces, let $U \subseteq X$ be open, and let $f \colon U \to Y$ be a $C^1$ map. Let $a \in U$, and let $Df(a)$ be invertible. Then $f$ has a local inverse $g \colon V_0 \to U_0$ at $a$. The map $g$ is $C^1$, and
$$ Dg(y) = Df(g(y))^{-1} \qquad \text{for } y \in V_0 . $$ {#eq:bder-inverse-derivative-g}
:::

::: proof
*Step 1: the radius.* Let $A = Df(a)$ and $\beta = \lVert A^{-1} \rVert$. Since $Df$ is continuous and $U$ is open, there is $r > 0$ such that the closed ball $\bar B = \bar B(a, r)$ lies in $U$ and
$$ \lVert Df(x) - A \rVert \le \frac{1}{2\beta} \qquad \text{for } x \in \bar B . $$ {#eq:bder-inverse-radius}

*Step 2: the contraction.* For $y \in Y$ let $\varphi_y(x) = x + A^{-1}(y - f(x))$ on $U$. Since $A^{-1}$ is injective, $\varphi_y(x) = x$ exactly when $f(x) = y$. The derivative is $D\varphi_y(x) = I - A^{-1} Df(x) = A^{-1}(A - Df(x))$, of norm at most $\beta / (2\beta) = \frac12$ on $\bar B$. The ball is convex, so @thm:bder-mean-value gives
$$ \lVert \varphi_y(x) - \varphi_y(x') \rVert \le \tfrac12 \lVert x - x' \rVert \qquad \text{for } x, x' \in \bar B . $$

*Step 3: a lower bound.* For $x, x' \in \bar B$ we have $x - x' = \varphi_y(x) - \varphi_y(x') + A^{-1}(f(x) - f(x'))$, so $\lVert x - x' \rVert \le \frac12 \lVert x - x' \rVert + \beta \lVert f(x) - f(x') \rVert$. Hence
$$ \lVert x - x' \rVert \le 2 \beta \, \lVert f(x) - f(x') \rVert \qquad \text{for } x, x' \in \bar B . $$ {#eq:bder-inverse-lower}
In particular $f$ is injective on $\bar B$.

*Step 4: the solutions.* Let $V_0 = B(f(a), r / (2\beta))$, and let $y \in V_0$. For $x \in \bar B$,
$$ \lVert \varphi_y(x) - a \rVert \le \lVert \varphi_y(x) - \varphi_y(a) \rVert + \lVert \varphi_y(a) - a \rVert \le \tfrac12 r + \beta \lVert y - f(a) \rVert < r . $$
So $\varphi_y$ maps $\bar B$ into the open ball $B(a, r)$. The closed ball $\bar B$ is a closed subset of a Banach space, so it is complete, and @thm:cmap-banach gives a fixed point $x \in \bar B$. It lies in $B(a, r)$, since $x = \varphi_y(x)$. So each $y \in V_0$ equals $f(x)$ for exactly one $x \in \bar B$, and this $x$ lies in $B(a, r)$. Let $U_0 = B(a, r) \cap f^{-1}(V_0)$. It is open, since $f$ is continuous, and it contains $a$. The map $f$ is a bijection of $U_0$ onto $V_0$, and we let $g \colon V_0 \to U_0$ be its inverse. By @eq:bder-inverse-lower, $\lVert g(y) - g(y') \rVert \le 2\beta \lVert y - y' \rVert$, so $g$ is continuous.

*Step 5: the derivative of $g$.* Let $y \in V_0$ and $x = g(y)$. By @eq:bder-inverse-radius and @prop:bder-inverse-operators, $B = Df(x)$ is invertible with $\lVert B^{-1} \rVert \le 2\beta$. For small $k$ let $h = g(y + k) - x$, so that $f(x + h) = y + k$ and $\lVert h \rVert \le 2\beta \lVert k \rVert$. Let $r_x$ be the remainder of $f$ at $x$. Then
$$ g(y + k) - g(y) - B^{-1} k = h - B^{-1}\big( f(x + h) - f(x) \big) = -B^{-1} r_x(h) . $$
Let $\varepsilon > 0$. For small $k$, $h$ is small, $\lVert r_x(h) \rVert \le \varepsilon \lVert h \rVert$, and the right side has norm at most $2\beta \varepsilon \cdot 2\beta \lVert k \rVert$. So $g$ is differentiable at $y$ with $Dg(y) = B^{-1}$, which is @eq:bder-inverse-derivative-g.

*Step 6: continuity.* The map $Dg$ is the composition of $g$, of $Df$ and of the inversion $B \mapsto B^{-1}$. All three are continuous, the last by @prop:bder-inverse-operators. So $g$ is $C^1$.
:::

::: lean thm:bder-inverse-function
:::

The proof gives the radii from two numbers: the norm $\beta$ of $A^{-1}$, and a radius on which $Df$ stays within $1/(2\beta)$ of $A$. @fig:bder-inverse-balls shows them for the complex square.

::: figure fig:bder-inverse-balls {fig=n3-bder-inverse-balls width=0.8}
The radii of the proof for $f(z) = z^2$ on $\mathbb{C} = \mathbb{R}^2$ at $a = 1 + 0.5i$. Here $Df(p) h = 2 p h$, $\beta = 1/|2a| = 1/\sqrt5$ and $\lVert Df(p) - Df(a) \rVert = 2 |p - a|$, so $r = \sqrt5 / 4$. (a) The ball $B(a, r)$ and, shaded, the set $U_0$. (b) The image $f(B(a, r))$ and the ball $V_0$ of radius $r/(2\beta) = 5/8$ about $f(a) = 0.75 + i$, dashed.
:::

The theorem gives a local inverse, not a global one, even when $Df(x)$ is invertible for all $x$.

::: pitfall
The exponential $f(z) = e^z$ on $\mathbb{C} = \mathbb{R}^2$ has the derivative $h \mapsto e^z h$, which is invertible at each $z$. So $f$ has a local inverse at each point, a branch of the logarithm. But $f$ is not injective, since $e^{z + 2\pi i} = e^z$. A global inverse needs more. For instance, if $f$ is $C^1$ on all of $X$ and $\lVert Df(x) - A \rVert \le 1/(2 \lVert A^{-1} \rVert)$ for all $x$ and one invertible $A$, then $f$ is a bijection of $X$ onto $Y$ (@exr:bder-global-inverse).
:::

## A differential equation

The theorem applies to maps between spaces of functions. It solves a nonlinear equation near a known solution when the linearized equation has a bounded inverse.

::: example ex:bder-riccati (A Riccati equation)
Let $X = \{ u \in C^1[0, 1] : u(0) = 0 \}$ with the norm $\lVert u \rVert_{C^1} = \lVert u \rVert_\infty + \lVert u' \rVert_\infty$. It is a closed subspace of the Banach space $C^1[0, 1]$ of @prop:nsp-derivative-limit, so it is complete. Let $Y = C[0, 1]$, and let
$$ F(u) = u' + u^2 . $$
The map $u \mapsto u'$ is bounded and linear, and $u \mapsto u^2$ is the bounded bilinear product of @ex:bder-linear-bilinear. So $F$ is $C^1$ with $DF(u) h = h' + 2 u h$. At $u = 0$ the derivative $DF(0) h = h'$ has the inverse $c \mapsto \int_0^x c$, and $\lVert \int_0^x c \rVert_{C^1} \le 2 \lVert c \rVert_\infty$. By @thm:bder-inverse-function, for each $c \in C[0, 1]$ with small max norm the problem
$$ u' + u^2 = c , \qquad u(0) = 0 $$
has exactly one solution $u$ near $0$ in $X$, and $u$ depends on $c$ as a $C^1$ map. For a constant $c > 0$ the solution is $u(x) = \sqrt{c} \tanh(\sqrt{c} \, x)$. For a constant $c < 0$ it is $u(x) = -\sqrt{|c|} \tan(\sqrt{|c|} \, x)$, which exists on $[0, 1]$ only for $c > -\pi^2/4$. For $c \le -\pi^2/4$ there is no solution on $[0, 1]$. So the theorem is local in $c$ too.
:::

::: check chk:bder-inverse
1. Let $f(x) = x^3 + x$ near $a = 1$, as in @fig:bder-contraction-inverse. Compute $g'(2)$ for the local inverse $g$.
2. Let $f(x) = x^2$ on $\mathbb{R}$. Where does the theorem give a local inverse? Is there a local inverse at $0$?
3. For the Riccati map $F$ of @ex:bder-riccati, compute $DG(0)$ for the local inverse $G$ of $F$ at $0$.
:::
