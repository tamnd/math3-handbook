---
title: Quasilinear equations
---

Let the coefficients depend on the unknown function too. A quasilinear equation of the first order (@def:pcl-order-linear) for $u(x)$ with $x \in \mathbb{R}^n$ is
$$ \sum_{i=1}^{n} a_i(x, u) \, u_{x_i} = c(x, u) . $$ {#eq:pfo-quasilinear}
Time is not special here; it may be one of the variables $x_i$. We write $a = (a_1, \dots, a_n)$. Let $a$ and $c$ be of class $C^1$ on an open set $W \subseteq \mathbb{R}^n \times \mathbb{R}$.

The direction $a(x, u)$ is not known before $u$ is known. So we follow the point and the value together.

::: definition def:pfo-characteristic-system (Characteristic system)
The [characteristic system]{.idx} of @eq:pfo-quasilinear is the autonomous system
$$ x' = a(x, z) , \qquad z' = c(x, z) $$ {#eq:pfo-system}
for $(x(s), z(s)) \in W$.
:::

::: lean def:pfo-characteristic-system
:::

::: lemma lem:pfo-graph (Solutions are made of characteristics)
Let $u$ be a $C^1$ solution of @eq:pfo-quasilinear on an open set $N \subseteq \mathbb{R}^n$, and let $x(s)$ be a solution of $x' = a(x, u(x))$ in $N$. Then $(x(s), u(x(s)))$ solves the characteristic system.
:::

::: proof
Let $z(s) = u(x(s))$. Then $x' = a(x, z)$, and $z' = \sum_i u_{x_i}(x) \, a_i(x, u(x)) = c(x, u(x)) = c(x, z)$.
:::

::: lean lem:pfo-graph
:::

Geometrically, the vector $(a, c)$ in $\mathbb{R}^{n+1}$ is tangent to the graph of $u$ at each of its points. The graph is a surface woven from solutions of the system. To build it, take a curve of known points and let the system carry it, as in @fig:pfo-characteristics-3d.

::: figure fig:pfo-characteristics-3d {fig=n9-pfo-characteristics-3d width=0.8}
The graph of the solution of $u_t + uu_x = 0$ with $u(x, 0) = \frac{1}{1 + x^2}$ for $0 \le t \le 1.2$. The thick curve is the initial curve. The thin lines are characteristics: each keeps its height, and the high ones move faster in $x$.
:::

## Data on a surface

Let the values of $u$ be given on a surface of dimension $n - 1$. We describe it by a $C^1$ map $\gamma \colon V \to \mathbb{R}^n$ on an open set $V \subseteq \mathbb{R}^{n-1}$, and the values by a $C^1$ function $g \colon V \to \mathbb{R}$, with $(\gamma(y), g(y)) \in W$. We look for $u$ with
$$ u(\gamma(y)) = g(y) . $$ {#eq:pfo-data}
For $n = 2$ this is a curve with one parameter $y$.

::: definition def:pfo-noncharacteristic (Noncharacteristic data)
The data $(\gamma, g)$ are **noncharacteristic** at $y_0 \in V$ for @eq:pfo-quasilinear if the $n \times n$ matrix with the columns
$$ \frac{\partial \gamma}{\partial y_1}(y_0) , \; \dots , \; \frac{\partial \gamma}{\partial y_{n-1}}(y_0) , \; a\big( \gamma(y_0), g(y_0) \big) $$
is invertible.
:::

::: lean def:pfo-noncharacteristic
:::

So the first $n - 1$ columns span the tangent space of the surface, and the direction $a$ points out of it. The value $g(y_0)$ is part of the condition, because $a$ depends on it. For a linear equation of the first order, a surface that is characteristic in the sense of @def:pcl-characteristic-surface is one whose tangent spaces all contain $a$.

@fig:pfo-noncharacteristic shows what can go wrong for $u_x + \frac12 u_y = 0$, whose solutions are constant on the lines of slope $\frac12$. A curve that crosses these lines gives one value to each of them. A curve that follows one of them gives many values to one line, and none to the others.

::: figure fig:pfo-noncharacteristic {fig=n9-pfo-noncharacteristic width=0.95}
The characteristic lines of $u_x + \frac12 u_y = 0$. (a) The thick curve crosses each line that it meets once, and in a direction different from the line. So its values determine $u$ on these lines. (b) The thick curve is one of the lines. Its values must be constant, and they say nothing about $u$ on the other lines.
:::

::: theorem thm:pfo-local (Local existence and uniqueness) {lean="none: Mathlib has no method of characteristics for a quasilinear first-order equation"}
Let $n \ge 2$, let $a$ and $c$ be of class $C^1$ on the open set $W \subseteq \mathbb{R}^n \times \mathbb{R}$, and let $\gamma \colon V \to \mathbb{R}^n$ and $g \colon V \to \mathbb{R}$ be of class $C^1$ on the open set $V \subseteq \mathbb{R}^{n-1}$, with $(\gamma(y), g(y)) \in W$ for $y \in V$. Let the data be noncharacteristic at $y_0 \in V$. Then there are an open set $V_0 \subseteq V$ with $y_0 \in V_0$ and an open set $N \subseteq \mathbb{R}^n$ with $\gamma(V_0) \subseteq N$ such that exactly one $C^1$ function $u \colon N \to \mathbb{R}$ satisfies @eq:pfo-quasilinear in $N$, with $(x, u(x)) \in W$, and $u(\gamma(y)) = g(y)$ for all $y \in V_0$.
:::

::: proof
The proof has four steps.

1. Solve the characteristic system from each data point.
2. Show that the points $x$ reached in this way fill a neighborhood, by the inverse function theorem.
3. Define $u$ there and check the equation.
4. Prove uniqueness by following the characteristics of a second solution.

Step 1. For $y \in V$ let $s \mapsto (X(y, s), Z(y, s))$ be the maximal solution of @eq:pfo-system with $X(y, 0) = \gamma(y)$ and $Z(y, 0) = g(y)$. The flow of a $C^1$ field is of class $C^1$ on its open domain (@cor:dep-ck). The initial point $(\gamma(y), g(y))$ is a $C^1$ function of $y$. So $X$ and $Z$ are of class $C^1$ on an open set that contains $V \times \{0\}$.

Step 2. Since $X(y, 0) = \gamma(y)$ and $X_s = a(X, Z)$, the derivative of $X$ at $(y_0, 0)$ is the matrix of @def:pfo-noncharacteristic, which is invertible. By @thm:inverse-function, $X$ maps an open set around $(y_0, 0)$ one to one onto an open set, with a $C^1$ inverse. This open set contains a product $B = V_0 \times (-\varepsilon, \varepsilon)$ with $V_0$ an open ball around $y_0$. Let $N = X(B)$. It is open, since the inverse is continuous, and it contains $\gamma(V_0) = X(V_0 \times \{0\})$.

Step 3. For $x \in N$ let $(y, s) \in B$ be the point with $X(y, s) = x$, and let $u(x) = Z(y, s)$. Then $u$ is of class $C^1$, $(x, u(x)) \in W$, and $u(\gamma(y)) = Z(y, 0) = g(y)$ for $y \in V_0$. Differentiate $u(X(y, s)) = Z(y, s)$ in $s$:
$$ \sum_i u_{x_i}(X) \, a_i(X, Z) = c(X, Z) , \qquad Z = u(X) . $$
This is @eq:pfo-quasilinear at the point $X(y, s)$, and every point of $N$ has this form.

Step 4. Let $v$ be a second solution with the properties of the theorem. Fix $y \in V_0$. The field $x \mapsto a(x, v(x))$ is of class $C^1$ on $N$. Let $x(s)$ be the maximal solution of $x' = a(x, v(x))$ in $N$ with $x(0) = \gamma(y)$, on the interval $J$. By @lem:pfo-graph, $(x(s), v(x(s)))$ solves the characteristic system, and at $s = 0$ it is $(\gamma(y), g(y))$. By uniqueness (@lem:exu-uniqueness)
$$ x(s) = X(y, s) , \quad v(x(s)) = Z(y, s) \qquad \text{for } s \in J \cap (-\varepsilon, \varepsilon) . $$ {#eq:pfo-second}
Suppose $J$ ends at some $s_1$ with $0 < s_1 < \varepsilon$. By @eq:pfo-second, $x(s)$ stays for $0 \le s < s_1$ in the set $X(\{y\} \times [0, s_1])$, a compact subset of $N$. This contradicts @thm:exu-blowup. The other end is the same, so $J \supseteq (-\varepsilon, \varepsilon)$. Hence $v(X(y, s)) = Z(y, s) = u(X(y, s))$ for all $(y, s) \in B$, that is $v = u$ on $N$.
:::

The proof is also the method: solve the system, solve $x = X(y, s)$ for $(y, s)$, and put the result into $Z$.

The theorem is local for two reasons. The curves may leave $W$ or blow up, and the map $X$ may stop being one to one. @sec:pfo-breaking studies the second.

::: example ex:pfo-euler (Homogeneous functions)
Let $k$ be a real number, and consider
$$ xu_x + yu_y = ku , \qquad u(\cos \theta, \sin \theta) = g(\theta) , $$
in the plane without the origin, with $g$ of class $C^1$ and period $2\pi$. The characteristic system is $x' = x$, $y' = y$, $z' = kz$, with the solution
$$ (x, y) = e^s (\cos \theta, \sin \theta) , \qquad z = e^{ks} g(\theta) . $$
The data are noncharacteristic at every $\theta$, since the direction $(x, y)$ is normal to the circle. Here $r = e^s$, so $u = r^k g(\theta)$ in polar coordinates. These are the functions that are [[homogeneous-function|homogeneous]] of degree $k$. So the equation is Euler's identity (@prop:euler-homogeneous), and the characteristics are the rays from the origin. The method gives the identity and its converse at once.
:::

::: example ex:pfo-implicit (An implicit solution)
Let $n = 1$ and consider $u_t + a(u)u_x = 0$ with $u(x, 0) = g(x)$, where $a$ and $g$ are of class $C^1$ on $\mathbb{R}$. In the variables $(x, t)$ the direction is $(a(u), 1)$, and the data curve is $\gamma(\xi) = (\xi, 0)$. The determinant $\det \begin{pmatrix} 1 & a \\ 0 & 1 \end{pmatrix} = 1$ is never $0$, so the data are noncharacteristic at every point. The system $x' = a(z)$, $t' = 1$, $z' = 0$ gives
$$ x = \xi + a(g(\xi)) t , \qquad u = g(\xi) . $$ {#eq:pfo-lines}
Since $\xi = x - a(u)t$, the solution satisfies the implicit equation $u = g(x - a(u)t)$. For $a(u) = u$ and $g(x) = x$ we can solve it: $u = x - ut$, so $u = \frac{x}{1 + t}$. For $g(x) = -x$ we get $u = -\frac{x}{1 - t}$, which is a solution for $t < 1$ only.
:::

Suppose now that the data are characteristic at $y_0$, that the columns $\partial\gamma/\partial y_j(y_0)$ are independent, and that a $C^1$ solution exists near $\gamma(y_0)$. Then $a = \sum_j \lambda_j \, \partial\gamma/\partial y_j$ at $y_0$ with some numbers $\lambda_j$, and so
$$ c = \nabla u \cdot a = \sum_j \lambda_j \, \nabla u \cdot \frac{\partial \gamma}{\partial y_j} = \sum_j \lambda_j \frac{\partial g}{\partial y_j}(y_0) . $$
This is a condition on the data. If it fails, no $C^1$ solution exists. If the data are characteristic at every point and the condition holds, there may be infinitely many solutions (@exr:pfo-characteristic-data).

::: check chk:pfo-quasilinear
1. Write the characteristic system of $u_x + uu_y = -u$, and solve it.
2. For $yu_x + xu_y = 0$, at which points of the line $y = 1$ are data noncharacteristic? At which points of the line $y = x$?
3. Solve $u_x + u_y = u^2$ with $u(x, 0) = 1$. Where does the solution exist?
:::
