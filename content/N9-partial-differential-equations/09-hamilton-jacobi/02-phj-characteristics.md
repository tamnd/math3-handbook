---
title: Characteristics that carry the slope
---

We now consider an equation of the first order in its most general form,
$$ F(\nabla u, u, x) = 0 , $$ {#eq:phj-general}
where $F(p, z, x)$ is a real function of class $C^2$ on an open set $W \subseteq \mathbb{R}^n \times \mathbb{R} \times \mathbb{R}^n$. A solution $u$ is understood to satisfy $(\nabla u(x), u(x), x) \in W$. For the eikonal equation with the speed $c$ we can take $F = \frac12 \big( |p|^2 - c(x)^{-2} \big)$.

For a quasilinear equation the coefficients $a(x, u)$ give a direction in which the equation tells the derivative of $u$. Here a direction is not visible at first. The trick is to differentiate the equation. Let $u$ be of class $C^2$. The derivative of @eq:phj-general in $x_i$ is
$$ \sum_{j=1}^n F_{p_j} u_{x_j x_i} + F_z u_{x_i} + F_{x_i} = 0 . $$ {#eq:phj-differentiated}
This equation is linear in the second derivatives, and it is a transport equation for $u_{x_i}$ with the direction $D_pF$. So we follow this direction, and record the point, the value and the slope.

::: proposition prop:phj-characteristics (The characteristic system)
Let $u$ be a $C^2$ solution of @eq:phj-general on an open set $N \subseteq \mathbb{R}^n$, and let $x(s)$ be a solution in $N$ of $x' = D_pF(\nabla u(x), u(x), x)$. Then $z(s) = u(x(s))$ and $p(s) = \nabla u(x(s))$ satisfy, together with $x(s)$,
$$ x' = D_pF , \qquad z' = p \cdot D_pF , \qquad p' = -D_xF - pF_z , $$ {#eq:phj-system}
where the derivatives of $F$ are taken at $(p(s), z(s), x(s))$.
:::

::: proof
The first equation holds by assumption. The chain rule gives $z' = \nabla u \cdot x' = p \cdot D_pF$ and $p_i' = \sum_j u_{x_i x_j} x_j' = \sum_j u_{x_i x_j} F_{p_j}$. By the symmetry of the second derivatives and @eq:phj-differentiated this is $-F_{x_i} - F_z p_i$.
:::

The system @eq:phj-system has $2n + 1$ equations for $2n + 1$ functions, and $u$ does not appear in it. So we can solve it before we know $u$. The function $F$ is constant along each solution, because
$$ \frac{d}{ds} F(p, z, x) = D_pF \cdot (-D_xF - pF_z) + F_z \, p \cdot D_pF + D_xF \cdot D_pF = 0 . $$ {#eq:phj-constant}

::: definition def:phj-strip (Characteristic strip)
A solution $(x(s), z(s), p(s))$ of @eq:phj-system with $F(p(s), z(s), x(s)) = 0$ is a **characteristic strip** of the equation @eq:phj-general.
:::

The word strip has a geometric reason. The point $(x(s), z(s))$ runs along a curve in $\mathbb{R}^{n+1}$, and $p(s)$ is the slope of a small piece of a plane through this point. The equation $z' = p \cdot x'$ says that the curve is tangent to these planes, so the small pieces fit together to a narrow strip of a surface, as in @fig:phj-strip. A graph of a solution is woven from such strips.

::: figure fig:phj-strip {fig=n9-phj-strip width=0.8}
Characteristic strips of $u_x u_y = u$ with $u(0, y) = y^2$. The thick curve is the initial curve $z = y^2$ over the $y$ axis for $\frac12 \le y \le \frac32$. From four of its points a characteristic starts, $x = 2\eta(e^s - 1)$, $y = \frac{\eta}{2}(e^s + 1)$, $z = \eta^2 e^{2s}$, and each small piece of a plane has the slope $p(s)$.
:::

## Data on a surface

As in @sec:pfo-quasilinear the data are given on a surface $x = \gamma(y)$, $y \in V \subseteq \mathbb{R}^{n-1}$, by $u(\gamma(y)) = g(y)$. To start the system we also need the slope $q(y) = \nabla u(\gamma(y))$. The data restrict it: the derivative of $u(\gamma(y)) = g(y)$ in $y_j$ and the equation give
$$ q(y) \cdot \frac{\partial \gamma}{\partial y_j}(y) = \frac{\partial g}{\partial y_j}(y) \quad (1 \le j \le n - 1) , \qquad F(q(y), g(y), \gamma(y)) = 0 . $$ {#eq:phj-admissible}
These are $n$ equations for the $n$ components of $q(y)$. They are not linear, so they may have no solution or several ones. For $|\nabla u| = 1$ and $u = 0$ on a line there are two, the two unit normals: the front may move to either side. So the choice of the slope at one point $y_0$ belongs to the data.

::: theorem thm:phj-local (Local existence and uniqueness)
Let $n \ge 2$, let $F$ be of class $C^2$ on $W$, and let $\gamma \colon V \to \mathbb{R}^n$ and $g \colon V \to \mathbb{R}$ be of class $C^2$ on the open set $V \subseteq \mathbb{R}^{n-1}$. Let $y_0 \in V$, and let $p_0 \in \mathbb{R}^n$ satisfy @eq:phj-admissible at $y_0$ in the place of $q(y_0)$, with $(p_0, g(y_0), \gamma(y_0)) \in W$. Suppose that the $n \times n$ matrix with the columns
$$ \frac{\partial \gamma}{\partial y_1}(y_0) , \; \dots , \; \frac{\partial \gamma}{\partial y_{n-1}}(y_0) , \; D_pF\big( p_0, g(y_0), \gamma(y_0) \big) $$ {#eq:phj-noncharacteristic}
is invertible. Then there are open sets $V_0 \subseteq V$ with $y_0 \in V_0$ and $N \subseteq \mathbb{R}^n$ with $\gamma(V_0) \subseteq N$ such that exactly one $C^2$ function $u \colon N \to \mathbb{R}$ satisfies @eq:phj-general in $N$, $u(\gamma(y)) = g(y)$ for $y \in V_0$, and $\nabla u(\gamma(y_0)) = p_0$.
:::

::: proof
The proof has five steps.

1. Find the slopes $q(y)$ near $y_0$ by the implicit function theorem.
2. Solve the characteristic system from each data point, and define $u$ and a field $p$.
3. Show that $p = \nabla u$. This is the new point in comparison with @thm:pfo-local.
4. Conclude that $u$ solves the problem.
5. Prove uniqueness.

Step 1. Let $G(q, y) \in \mathbb{R}^n$ have the components $q \cdot \gamma_{y_j}(y) - g_{y_j}(y)$ for $j < n$ and $F(q, g(y), \gamma(y))$. It is of class $C^1$, because $\gamma$ and $g$ are of class $C^2$, and $G(p_0, y_0) = 0$. The derivative of $G$ in $q$ at $(p_0, y_0)$ is the transpose of the matrix @eq:phj-noncharacteristic, so it is invertible. By @thm:implicit-function there is a $C^1$ function $q$ on an open ball $V_1 \ni y_0$ with $G(q(y), y) = 0$ and $q(y_0) = p_0$. We take $V_1$ so small that the matrix @eq:phj-noncharacteristic, formed at $y$ with $q(y)$, is invertible for all $y \in V_1$.

Step 2. For $y \in V_1$ let $(X, Z, P)(y, s)$ be the solution of @eq:phj-system with the value $(\gamma(y), g(y), q(y))$ at $s = 0$. The right side of the system is of class $C^1$, since $F$ is of class $C^2$. By @cor:dep-ck, $X, Z, P$ are of class $C^1$ in $(y, s)$ near $V_1 \times \{0\}$. The derivative of $X$ at $(y_0, 0)$ is the matrix @eq:phj-noncharacteristic. By @thm:inverse-function there are an open ball $V_0 \subseteq V_1$ around $y_0$ and an $\varepsilon > 0$ such that $X$ maps $B = V_0 \times (-\varepsilon, \varepsilon)$ one to one onto an open set $N$, with an invertible derivative at each point and a $C^1$ inverse. Let
$$ u = Z \circ X^{-1} , \qquad p = P \circ X^{-1} \qquad \text{on } N . $$
Both are of class $C^1$, and $F(P, Z, X) = 0$ on $B$ by @eq:phj-constant.

Step 3. The system contains $Z_s = P \cdot X_s$. We claim that also
$$ r_j = Z_{y_j} - P \cdot X_{y_j} = 0 \qquad \text{on } B , \quad 1 \le j \le n - 1 . $$
At $s = 0$ this is the first part of @eq:phj-admissible. The derivatives $X_s$ and $Z_s$ are $C^1$ functions of $(y, s)$, by the system. So $X_{y_j}(y, s) = \gamma_{y_j}(y) + \int_0^s (X_s)_{y_j} \, d\sigma$ (@lem:li-differentiate-under), and $X_{y_j}$ has the derivative $(X_s)_{y_j}$ in $s$. The same holds for $Z$. Hence
$$ \partial_s r_j = (P \cdot X_s)_{y_j} - P_s \cdot X_{y_j} - P \cdot (X_s)_{y_j} = P_{y_j} \cdot X_s - P_s \cdot X_{y_j} . $$
We insert $X_s = D_pF$ and $P_s = -D_xF - PF_z$, and then the derivative of $F(P, Z, X) = 0$ in $y_j$:
$$ \partial_s r_j = P_{y_j} \cdot D_pF + D_xF \cdot X_{y_j} + F_z P \cdot X_{y_j} = -F_z Z_{y_j} + F_z P \cdot X_{y_j} = -F_z r_j . $$
This is a linear differential equation in $s$ with the initial value $0$, so $r_j = 0$.

Now differentiate $u(X(y, s)) = Z(y, s)$. For each of the $n$ parameters we get $\nabla u(X) \cdot \partial X = \partial Z = P \cdot \partial X$. The $n$ vectors $\partial X$ are a basis of $\mathbb{R}^n$, so $\nabla u(X) = P$, that is $\nabla u = p$ on $N$.

Step 4. Since $p$ is of class $C^1$, $u$ is of class $C^2$. At $x = X(y, s)$ we have $F(\nabla u, u, x) = F(P, Z, X) = 0$. Also $u(\gamma(y)) = Z(y, 0) = g(y)$ and $\nabla u(\gamma(y_0)) = q(y_0) = p_0$.

Step 5. Let $v$ be another $C^2$ solution on $N$ with these properties. Its slopes $\tilde q(y) = \nabla v(\gamma(y))$ satisfy $G(\tilde q(y), y) = 0$, and $\tilde q(y_0) = p_0$. The set of $y \in V_0$ with $\tilde q(y) = q(y)$ is closed in $V_0$ and not empty. It is also open: near a point $y_1$ of it, the implicit function theorem at $(q(y_1), y_1)$ says that $G(\cdot, y) = 0$ has only one solution near $q(y_1)$. Since the ball $V_0$ is connected, $\tilde q = q$. Now let $x(s)$ solve $x' = D_pF(\nabla v(x), v(x), x)$ with $x(0) = \gamma(y)$. By @prop:phj-characteristics, $(x, v(x), \nabla v(x))$ solves @eq:phj-system, with the initial value $(\gamma(y), g(y), q(y))$. By uniqueness (@lem:exu-uniqueness) it is $(X, Z, P)(y, s)$ as long as it exists. It exists for $|s| < \varepsilon$, since $x(s)$ stays in a compact subset of $N$ on each smaller interval, as in Step 4 of the proof of @thm:pfo-local. So $v(X(y, s)) = Z(y, s) = u(X(y, s))$ on $B$, and $v = u$.
:::

::: example ex:phj-product (A product of two derivatives)
Consider $u_x u_y = u$ in the plane, with $u(0, y) = y^2$. Here $F = p_1p_2 - z$, and the system is
$$ x' = p_2 , \quad y' = p_1 , \quad z' = 2p_1p_2 , \quad p_1' = p_1 , \quad p_2' = p_2 . $$
At the point $(0, \eta)$ the data give $p_2 = 2\eta$, and the equation gives $p_1p_2 = \eta^2$, so $p_1 = \frac{\eta}{2}$ for $\eta \ne 0$. The matrix @eq:phj-noncharacteristic has the columns $(0, 1)$ and $(p_2, p_1)$ and the determinant $-2\eta \ne 0$. The solution of the system is
$$ x = 2\eta (e^s - 1) , \qquad y = \tfrac{\eta}{2} (e^s + 1) , \qquad z = \eta^2 e^{2s} . $$
We solve for $\eta e^s$: the sum $\frac x2 + 2y$ is $2\eta e^s$. Therefore
$$ u = z = \big( \tfrac{x}{4} + y \big)^2 = \frac{(x + 4y)^2}{16} . $$
Check: $u_x u_y = \frac{x + 4y}{8} \cdot \frac{x + 4y}{2} = u$. The formula is a solution on the whole plane, although the theorem says nothing at $\eta = 0$.
:::

For a quasilinear equation, $F = a(x, z) \cdot p - c(x, z)$ and $D_pF = a$. The first two equations of @eq:phj-system are then $x' = a$ and $z' = a \cdot p = c$. They no longer contain $p$, and we are back at @def:pfo-characteristic-system. There $C^1$ data were enough. Here the slope is a part of the initial value, and it must be of class $C^1$ in $y$, so the data must be of class $C^2$.

::: check chk:phj-characteristics
1. Write the system @eq:phj-system for $u_{x_1} + (u_{x_2})^2 = 0$.
2. Which slopes $q$ does @eq:phj-admissible allow for $u_x^2 + u_y^2 = 4$ with $u(x, 0) = x$? With $u(x, 0) = 3x$?
3. Where was $\nabla u(\gamma(y_0)) = p_0$ used in the proof of uniqueness?
:::
