---
title: "Green's function"
---

In the first case of the alternative each right side $g$ has exactly one solution $y$, and $y$ depends linearly on $g$. This section writes that linear map as an integral operator, with a kernel built from two solutions of the homogeneous equation.

## Construction

Let $L y = y'' + p y' + q y$ with $p$, $q$ continuous on $[a, b]$, and let the conditions be separated and homogeneous:
$$ B_a y = \alpha_0 \, y(a) + \alpha_1 \, y'(a) = 0 , \qquad B_b y = \beta_0 \, y(b) + \beta_1 \, y'(b) = 0 . $$ {#eq:bvp-homogeneous-conditions}
Nonzero data $\gamma_a$, $\gamma_b$ are no loss of generality: if $w$ is any $C^2$ function with $B_a w = \gamma_a$ and $B_b w = \gamma_b$, then $y - w$ solves a problem with the right side $g - L w$ and homogeneous conditions.

::: definition def:bvp-green (Green's function)
Assume that the homogeneous problem $L y = 0$ with @eq:bvp-homogeneous-conditions has only the solution $y = 0$. A **Green's function** of the problem is a continuous function $G$ on the square $[a, b] \times [a, b]$ such that for each continuous $g$ the solution of $L y = g$ with @eq:bvp-homogeneous-conditions is
$$ y(t) = \int_a^b G(t, s) \, g(s) \, ds . $$ {#eq:bvp-green-integral}
:::

::: lean def:bvp-green
:::

There is at most one such $G$. If $G_1$ and $G_2$ both have the property, then for fixed $t$ the continuous function $H(s) = G_1(t, s) - G_2(t, s)$ has $\int_a^b H g \, ds = 0$ for each continuous $g$, and $g = H$ gives $\int_a^b H^2 \, ds = 0$, so $H = 0$.

To build $G$, let $u$ solve $L u = 0$ with $u(a) = \alpha_1$, $u'(a) = -\alpha_0$, and let $v$ solve $L v = 0$ with $v(b) = \beta_1$, $v'(b) = -\beta_0$. Then $u \ne 0$ meets the condition at $a$ and $v \ne 0$ meets the condition at $b$. If $u$ and $v$ were linearly dependent, $u$ would meet both conditions and solve the homogeneous problem, which is excluded. So the Wronskian $W = u v' - u' v$ has no zero on $[a, b]$, by @def:lvar-wronskian and @thm:lvar-abel.

::: theorem thm:bvp-green (The Green's function of a separated problem)
Under the assumption of @def:bvp-green, with $u$, $v$ and $W$ as above, the Green's function exists and is
$$ G(t, s) = \begin{cases} \dfrac{u(t) \, v(s)}{W(s)} , & a \le t \le s \le b , \\[2ex] \dfrac{u(s) \, v(t)}{W(s)} , & a \le s \le t \le b . \end{cases} $$ {#eq:bvp-green-formula}
For each $s \in (a, b)$, the function $t \mapsto G(t, s)$ solves $L y = 0$ on $[a, s]$ and on $[s, b]$, meets both conditions, is continuous at $t = s$, and its derivative jumps there by $1$:
$$ \partial_t G(s^+, s) - \partial_t G(s^-, s) = 1 . $$ {#eq:bvp-green-jump}
:::

::: proof
The two formulas agree on the diagonal, so $G$ is continuous on the square. For a continuous $g$, the integral @eq:bvp-green-integral is
$$ y(t) = v(t) A(t) + u(t) B(t) , \qquad A(t) = \int_a^t \frac{u g}{W} \, ds , \qquad B(t) = \int_t^b \frac{v g}{W} \, ds . $$
By the fundamental theorem of calculus $A' = u g / W$ and $B' = -v g / W$, so
$$ y' = v' A + u' B + \frac{v u g - u v g}{W} = v' A + u' B . $$
Differentiate again:
$$ y'' = v'' A + u'' B + \frac{v' u g - u' v g}{W} = v'' A + u'' B + g , $$
since $u v' - u' v = W$. With $L u = L v = 0$ this gives $L y = A \, L v + B \, L u + g = g$. At $t = a$ we have $A(a) = 0$, so $y(a) = B(a) u(a)$ and $y'(a) = B(a) u'(a)$, and $B_a y = B(a) \, B_a u = 0$. In the same way $B(b) = 0$ gives $B_b y = A(b) \, B_b v = 0$. So $y$ is a solution, and by @thm:bvp-alternative it is the only one.

For fixed $s$, the function $t \mapsto G(t, s)$ is a multiple of $u$ on $[a, s]$ and a multiple of $v$ on $[s, b]$, which gives the equation and the conditions. The jump of the derivative at $t = s$ is $\frac{u(s) v'(s) - u'(s) v(s)}{W(s)} = 1$.
:::

The kernel of variation of constants, @eq:lvar-green, is zero for $s > t$: the solution of an initial value problem at time $t$ depends only on the force before $t$. The Green's function of a boundary value problem is not zero on either side of the diagonal. A source at any point of the rod changes the temperature at every point.

The last part of the theorem gives a physical reading. If $g$ is concentrated near $s$, with $\int g = 1$, then $y$ is close to $G(\cdot, s)$. So $G(\cdot, s)$ is the response to a unit source at $s$: a solution of the homogeneous equation on both sides of $s$ whose slope jumps by $1$ at $s$. This was the idea of Green in 1828, for the electric potential of a unit charge near a conductor [@green1828].

## The string and the rod

Problems from physics are often written as $-y'' + q y = g$, so that a positive source gives a positive solution. For a problem in this form we also call $G$ its Green's function when @eq:bvp-green-integral gives its solution. It is $-1$ times the Green's function of $y'' - q y$ from @thm:bvp-green, and the jump in @eq:bvp-green-jump becomes $-1$.

::: example ex:bvp-green-tent (The Green's function of $-y''$)
Let $-y'' = g$ on $[0, 1]$ with $y(0) = y(1) = 0$. For $L y = y''$ the construction gives $u = -t$ and $v = 1 - t$. Constant factors in $u$ and $v$ do not change @eq:bvp-green-formula, so we may take $u = t$ and $v = t - 1$, with the Wronskian $W = t \cdot 1 - 1 \cdot (t - 1) = 1$. The Green's function of $-y''$ is $-1$ times @eq:bvp-green-formula:
$$ G_0(t, s) = \begin{cases} t (1 - s) , & t \le s , \\ s (1 - t) , & s \le t . \end{cases} $$ {#eq:bvp-green-tent}
As a function of $t$ it is a tent: it rises with slope $1 - s$ from $0$ to the value $s(1 - s)$ at $t = s$, and it falls with slope $-s$ to $0$ at $t = 1$. For $g = 1$,
$$ \int_0^1 G_0(t, s) \, ds = (1 - t) \int_0^t s \, ds + t \int_t^1 (1 - s) \, ds = \frac{t (1 - t)}{2} , $$
which is the temperature of @ex:bvp-rod. On an interval $[a, b]$ the Green's function of $-y''$ is $G_0(t, s) = \frac{(t - a)(b - s)}{b - a}$ for $t \le s$ and $\frac{(s - a)(b - t)}{b - a}$ for $s \le t$, and $\int_a^b G_0(t, s) \, ds = \frac12 (t - a)(b - t)$.
:::

@fig:bvp-green shows three of the tents, and @fig:bvp-green-3d shows $G_0$ on the whole square by its level curves. In the rod, $G_0(t, s)$ is the temperature at $t$ when a unit of heat enters at the point $s$. In a string under unit tension, it is the shape of the string under a unit point load at $s$, which explains the corner.

::: figure fig:bvp-green {fig=n4-bvp-green width=1.0}
The Green's function $G_0(t, s)$ of $-y''$ on $[0, 1]$ with $y(0) = y(1) = 0$, as a function of $t$ for $s = 0.2$, $0.5$ and $0.8$. Each graph is a tent with its corner at $t = s$, where its height is $s(1 - s)$ and its slope drops by $1$.
:::

::: figure fig:bvp-green-3d {fig=n4-bvp-green-3d width=0.6}
The level curves $G_0(t, s) = c$ on the unit square for $c = 0.02$, $0.06$, $0.1$, $0.15$, $0.2$ and $0.24$. Each curve is made of two hyperbolas $t(1 - s) = c$ and $s(1 - t) = c$ that meet with a corner on the diagonal $t = s$, where $G_0$ has its ridge. The picture is symmetric about the diagonal, since $G_0(t, s) = G_0(s, t)$.
:::

## Symmetry

The kernel $G_0$ is symmetric in $t$ and $s$. The reason is the form of the operator. An equation of second order is in self-adjoint form when it is written as
$$ L y = (P y')' + Q y , $$ {#eq:bvp-self-adjoint}
with $P$ of class $C^1$ and $P \ne 0$ on $[a, b]$, and $Q$ continuous. Each equation $y'' + p y' + q y = g$ takes this form after multiplication by $P = e^{\int p}$. For $y$ and $z$ of class $C^2$ the product rule gives Lagrange's identity
$$ (L y) z - y (L z) = \big( P (y' z - y z') \big)' . $$ {#eq:bvp-lagrange}
If $y$ and $z$ both meet the separated condition at $a$, the vectors $(y(a), y'(a))$ and $(z(a), z'(a))$ are dependent, as in the proof of @prop:bvp-kernel-dimension, so $y'(a) z(a) - y(a) z'(a) = 0$, and the same holds at $b$. Integration of @eq:bvp-lagrange gives
$$ \int_a^b (L y) \, z \, dt = \int_a^b y \, (L z) \, dt $$ {#eq:bvp-green-identity}
for all $y$, $z$ that meet @eq:bvp-homogeneous-conditions. With the inner product $\langle y, z \rangle = \int_a^b y z \, dt$ this says that $L$ is symmetric on this space of functions, as a [[symmetric-matrix]] or a [[self-adjoint-operator]] is.

::: proposition prop:bvp-green-symmetric (The Green's function is symmetric)
Let $L$ be in self-adjoint form @eq:bvp-self-adjoint, with separated conditions @eq:bvp-homogeneous-conditions, and assume that the homogeneous problem has only the solution $y = 0$. With $u$ and $v$ as above, $C = P (u v' - u' v)$ is a nonzero constant, and the solution of $L y = g$ with @eq:bvp-homogeneous-conditions is @eq:bvp-green-integral with
$$ G(t, s) = \frac{u\big( \min(t, s) \big) \, v\big( \max(t, s) \big)}{C} . $$
In particular $G(t, s) = G(s, t)$.
:::

::: proof
By @eq:bvp-lagrange with $y = u$ and $z = v$, the function $P (u' v - u v')$ has the derivative $(L u) v - u (L v) = 0$, so $C$ is constant, and $C \ne 0$ since $P \ne 0$ and $W \ne 0$. Divided by $P$, the equation $L y = g$ is $y'' + \frac{P'}{P} y' + \frac{Q}{P} y = \frac{g}{P}$, which has the same $u$, $v$ and $W$. By @thm:bvp-green its solution is
$$ y(t) = \int_a^b \frac{u(\min(t, s)) \, v(\max(t, s))}{W(s)} \, \frac{g(s)}{P(s)} \, ds , $$
and $W(s) P(s) = C$.
:::

::: lean prop:bvp-green-symmetric
:::

The map $g \mapsto y$ is the integral operator $\mathcal{G} g(t) = \int_a^b G(t, s) g(s) \, ds$ with a continuous kernel. By @thm:asc-integral-operator it is a compact operator on $C[a, b]$, and by the proposition it is symmetric: $\langle \mathcal{G} f, g \rangle = \langle f, \mathcal{G} g \rangle$. The boundary value problem $L y = g$ is thus equivalent to $y = \mathcal{G} g$, and a problem $L y + \lambda y = g$ becomes the [[integral-equation]] $y + \lambda \mathcal{G} y = \mathcal{G} g$ of the kind in @def:cmap-integral-equation. Chapter 8 builds the theory of eigenvalues on this operator.

::: check chk:bvp-green
1. Use @eq:bvp-green-tent to solve $-y'' = t$ on $[0, 1]$ with $y(0) = y(1) = 0$, and find $y(\frac12)$.
2. Write the Green's function of $-y''$ on $[0, 2]$ with Dirichlet conditions, and check its jump.
3. Is the Green's function of $y'' + t y' = g$ on $[0, 1]$, $y(0) = y(1) = 0$, symmetric? What is $P$?
:::
