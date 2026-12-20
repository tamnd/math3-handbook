---
title: The implicit function theorem
---

An equation $F(x, y) = 0$ with a parameter $x$ often has a solution $y$ that moves with $x$. The implicit function theorem says when the solutions near a known one form the graph of a $C^1$ map $y = g(x)$. In this section $X$, $Y$ and $Z$ are Banach spaces, and $X \times Y$ has the norm $\max(\lVert x \rVert, \lVert y \rVert)$, which makes it a Banach space.

## Partial derivatives

Let $W \subseteq X \times Y$ be open, and let $F \colon W \to Z$. The [partial derivatives]{.idx} of $F$ at $(x, y)$ are the derivatives of the maps $x' \mapsto F(x', y)$ and $y' \mapsto F(x, y')$ at $x$ and at $y$. We write them $D_1 F(x, y) \in L(X, Z)$ and $D_2 F(x, y) \in L(Y, Z)$. If $F$ is differentiable at $(x, y)$, then the chain rule with the maps $h \mapsto (x + h, y)$ and $k \mapsto (x, y + k)$ gives
$$ DF(x, y)(h, k) = D_1 F(x, y) h + D_2 F(x, y) k . $$ {#eq:bder-partials}
If $F$ is $C^1$, then $D_1 F$ and $D_2 F$ are continuous on $W$.

## The theorem

::: theorem thm:bder-implicit-function (Implicit function theorem)
Let $W \subseteq X \times Y$ be open, let $F \colon W \to Z$ be a $C^1$ map, and let $(a, b) \in W$ with $F(a, b) = 0$. Let $D_2 F(a, b) \in L(Y, Z)$ be invertible. Then there are open sets $U_0 \ni a$ in $X$ and $W_0 \ni (a, b)$ in $X \times Y$, and a $C^1$ map $g \colon U_0 \to Y$ with $g(a) = b$, such that for $(x, y) \in W_0$
$$ F(x, y) = 0 \iff x \in U_0 \text{ and } y = g(x) . $$
The derivative of $g$ is
$$ Dg(x) = -D_2 F(x, g(x))^{-1} D_1 F(x, g(x)) . $$ {#eq:bder-implicit-derivative}
:::

::: proof
Let $\Phi(x, y) = (x, F(x, y))$ from $W$ to $X \times Z$. It is $C^1$, and by @eq:bder-partials
$$ D\Phi(a, b)(h, k) = \big( h, \; D_1 F(a, b) h + D_2 F(a, b) k \big) . $$
This map has the bounded inverse $(u, w) \mapsto \big( u, \; D_2 F(a, b)^{-1}(w - D_1 F(a, b) u) \big)$. By @thm:bder-inverse-function, $\Phi$ has a local inverse $\Psi \colon V_0 \to W_0$ at $(a, b)$, where $V_0$ is an open set that contains $\Phi(a, b) = (a, 0)$. The map $\Phi$ keeps the first coordinate, so $\Psi$ does too: $\Psi(x, z) = (x, \psi(x, z))$ for a $C^1$ map $\psi$.

Let $U_0 = \{ x \in X : (x, 0) \in V_0 \}$. It is open, it contains $a$, and we put $g(x) = \psi(x, 0)$. Then $g$ is $C^1$ and $g(a) = b$. For $(x, y) \in W_0$, $F(x, y) = 0$ means $\Phi(x, y) = (x, 0)$. Since $\Phi$ is a bijection of $W_0$ onto $V_0$ with inverse $\Psi$, this holds exactly when $(x, 0) \in V_0$ and $(x, y) = \Psi(x, 0)$, that is, when $x \in U_0$ and $y = g(x)$.

The set of invertible operators is open (@prop:bder-inverse-operators), and $x \mapsto D_2 F(x, g(x))$ is continuous. So, after we make $U_0$ smaller, $D_2 F(x, g(x))$ is invertible for $x \in U_0$. The chain rule applied to $F(x, g(x)) = 0$ gives $D_1 F(x, g(x)) + D_2 F(x, g(x)) \, Dg(x) = 0$, which is @eq:bder-implicit-derivative.
:::

::: lean thm:bder-implicit-function
:::

The formula for $Dg$ is what one gets by differentiating $F(x, g(x)) = 0$ and solving for $Dg$. The theorem guarantees that $g$ exists and is $C^1$, so the computation is legitimate. For the unit circle $F(x, y) = x^2 + y^2 - 1$ the formula gives $g'(x) = -x/y$. @fig:bder-implicit shows the two cases of the hypothesis.

::: figure fig:bder-implicit {fig=n3-bder-implicit width=0.5}
The circle $x^2 + y^2 = 1$. In the shaded box about $(0.6, 0.8)$, where $D_2 F = 2y = 1.6$, the circle is the graph of $g(x) = \sqrt{1 - x^2}$ with $g'(0.6) = -0.75$. In each box about $(1, 0)$, dashed, where $D_2 F = 0$, the circle has two points over each $x < 1$ and none over $x > 1$.
:::

## Roots of polynomials

::: example ex:bder-polynomial-roots (Roots move smoothly)
Let $p_c(x) = x^n + c_{n-1} x^{n-1} + \cdots + c_1 x + c_0$ with the coefficients $c = (c_0, \dots, c_{n-1}) \in \mathbb{R}^n$, and let $F(c, x) = p_c(x)$. Let $x_0$ be a simple root of $p_{c^0}$, so $p_{c^0}'(x_0) \ne 0$. Then $D_2 F(c^0, x_0) = p_{c^0}'(x_0)$ is invertible. By @thm:bder-implicit-function, for $c$ near $c^0$ the polynomial $p_c$ has exactly one root $x(c)$ near $x_0$, and $x(c)$ is a $C^1$ function of $c$ with
$$ \frac{\partial x}{\partial c_j} = -\frac{x^j}{p_c'(x)} . $$
@fig:bder-roots-move shows the roots of $x^3 - 3x + c$ as functions of the one coefficient $c$, with $dx/dc = -1/(3x^2 - 3)$.
:::

::: figure fig:bder-roots-move {fig=n3-bder-roots-move width=0.6}
The real roots of $x^3 - 3x + c = 0$, that is, the curve $c = 3x - x^3$ drawn with $c$ across. For $|c| < 2$ there are three simple roots, each a $C^1$ function of $c$. At $c = 1$ they are $-1.879$, $0.347$ and $1.532$. At $c = \pm 2$ two roots meet in a double root, the derivative $3x^2 - 3$ is zero, and the tangent is vertical.
:::

The same argument works for complex roots of complex polynomials, with $\mathbb{C} = \mathbb{R}^2$. A simple root moves smoothly, and a double root may split into two roots with an infinite speed, as at $c = \pm 2$.

## A parameter in an integral equation

Let $G(x, s) = s(1 - x)$ for $s \le x$ and $G(x, s) = x(1 - s)$ for $s \ge x$, and let $(K v)(x) = \int_0^1 G(x, s) v(s) \, ds$ on $C[0, 1]$. For each $v \in C[0, 1]$ the function $u = K v$ is the solution of $-u'' = v$ with $u(0) = u(1) = 0$. The operator $K$ is bounded, with $\lVert K \rVert = \max_x \int_0^1 G(x, s) \, ds = \max_x x(1 - x)/2 = 1/8$.

::: example ex:bder-integral-equation (A branch of solutions)
Consider the boundary value problem $-u'' = \lambda e^u$, $u(0) = u(1) = 0$, with a parameter $\lambda \in \mathbb{R}$. In integral form it reads $F(\lambda, u) = 0$, where
$$ F(\lambda, u) = u - \lambda K(e^u) $$
from $\mathbb{R} \times C[0, 1]$ to $C[0, 1]$. The map $u \mapsto e^u$ is $C^1$ by @prop:bder-superposition, so $F$ is $C^1$, with $D_2 F(\lambda, u) k = k - \lambda K(e^u k)$. At $(0, 0)$ we have $F = 0$ and $D_2 F(0, 0) = I$. By @thm:bder-implicit-function there is a $C^1$ branch $\lambda \mapsto u_\lambda$ of solutions for small $|\lambda|$, with $u_0 = 0$. By @eq:bder-implicit-derivative its velocity at $0$ is
$$ \frac{d u_\lambda}{d\lambda} \Big|_{\lambda = 0} = -I^{-1} \big( -K(e^0) \big) = K 1 = \frac{x (1 - x)}{2} . $$
For $\lambda = 1$ the first order guess $u_1 \approx x(1 - x)/2$ has the maximum $0.125$, and the solution found in @sec:bder-newton has the maximum $0.1405$.
:::

The branch continues as long as $D_2 F(\lambda, u_\lambda)$ stays invertible. It stops at $\lambda \approx 3.5138$, where the branch turns back. For $0 < \lambda < 3.5138$ the problem has two solutions, and for $\lambda > 3.5138$ it has none. For $\lambda = 1$ the contraction principle finds the lower solution directly (@exr:bder-bratu-contraction).

::: check chk:bder-implicit
1. Let $F(x, y) = y^3 + y - x$ on $\mathbb{R}^2$. Show that the solutions form the graph of a $C^1$ function $y = g(x)$ on all of $\mathbb{R}$, and compute $g'(0)$.
2. Where does @thm:bder-implicit-function fail for $F(x, y) = y^2 - x^3$ at the point $(0, 0)$? Is the solution set near $(0, 0)$ a graph over the $x$-axis?
3. Compute $dx/dc$ at $c = 1$ for the root $x = 0.347$ of $x^3 - 3x + c$.
:::
