---
title: Exact equations
---

Many equations of first order arrive in the form
$$ M(t, y) + N(t, y) \, y' = 0 , $$ {#eq:foe-mn-form}
often written $M \, dt + N \, dy = 0$. Where $N \ne 0$ this is $y' = -M/N$, an equation in the normal form @eq:foe-normal-form. The form @eq:foe-mn-form has an advantage: the pair $(M, N)$ is a vector field on a set of the $(t, y)$-plane, and the theory of conservative fields of N2 applies to it.

Suppose that $F(t, y)$ is a function of class $C^1$, and $y$ is a differentiable function. By the chain rule,
$$ \frac{d}{dt} F(t, y(t)) = F_t(t, y(t)) + F_y(t, y(t)) \, y'(t) . $$ {#eq:foe-chain}
If $F_t = M$ and $F_y = N$, the right side is the left side of @eq:foe-mn-form. So the equation says that $F$ is constant along the solution.

::: definition def:foe-exact (Exact equation)
Let $U$ be an open set of the plane, and let $M, N \colon U \to \mathbb{R}$ be continuous. The equation $M + N y' = 0$ is an **exact equation** on $U$ if there is a function $F \colon U \to \mathbb{R}$ of class $C^1$ with
$$ F_t = M \qquad\text{and}\qquad F_y = N \qquad \text{on } U . $$
Such a function $F$ is a potential of the equation.
:::

::: lean def:foe-exact
:::

In the language of N2, the equation is exact if the field $(M, N)$ is a [[conservative-field]], and then $F$ is a [[potential-function]] of it (@def:conservative-field). The solutions lie on the level curves of the potential.

::: proposition prop:foe-exact-levels (Solutions of an exact equation)
Let $M + N y' = 0$ be exact on $U$ with the potential $F$.

1. A differentiable function $y$ on an interval $J$, with its graph in $U$, solves the equation if and only if $F(t, y(t))$ is constant on $J$.
2. Let $(t_0, y_0) \in U$ with $N(t_0, y_0) \ne 0$. There is an open interval $I$ around $t_0$ and exactly one solution $y$ on $I$ with $y(t_0) = y_0$. Its graph is the part of the level set $F = F(t_0, y_0)$ near $(t_0, y_0)$.
:::

::: proof
Part 1 follows from @eq:foe-chain: the derivative of $t \mapsto F(t, y(t))$ is $M + N y'$, and a function on an interval is constant if and only if its derivative is zero. For part 2, apply the implicit function theorem (@thm:implicit-function-two-variables) to $G = F - F(t_0, y_0)$, with $G_y(t_0, y_0) = N(t_0, y_0) \ne 0$. It gives intervals $I \ni t_0$ and $K \ni y_0$ and a $C^1$ function $\varphi \colon I \to K$ such that the level set in $I \times K$ is the graph of $\varphi$. By part 1, $\varphi$ is a solution. If $y$ is a second solution with $y(t_0) = y_0$, then $y(t) \in K$ for $t$ near $t_0$, and $F(t, y(t)) = F(t_0, y_0)$ by part 1. So $y(t) = \varphi(t)$ near $t_0$.
:::

::: lean prop:foe-exact-levels
:::

The proof of uniqueness used no Lipschitz condition. It used the potential, which is a conserved quantity. Chapter 3 calls such a function a first integral, and finds the orbits of the pendulum in this way.

## The test for exactness

If the equation is exact and $F$ is of class $C^2$, then $M_y = F_{ty}$ and $N_t = F_{yt}$, and the two are equal. On a star-shaped set the converse holds.

::: theorem thm:foe-exact-test (The test for exactness)
Let $U$ be an open set of the plane that is [[star-shaped]], such as a disc or an open rectangle, and let $M$ and $N$ be of class $C^1$ on $U$. The equation $M + N y' = 0$ is exact on $U$ if and only if
$$ \frac{\partial M}{\partial y} = \frac{\partial N}{\partial t} \qquad \text{on } U . $$ {#eq:foe-exact-test}
:::

::: proof
Suppose the equation is exact with the potential $F$. Then $F_t = M$ and $F_y = N$ are of class $C^1$, so $F$ is of class $C^2$, and Schwarz's theorem (@thm:schwarz) gives $M_y = F_{ty} = F_{yt} = N_t$. Conversely, suppose @eq:foe-exact-test holds. Then $(M, N)$ is a [[closed-field]] on $U$ (@def:closed-field). By the Poincaré lemma (@thm:poincare-lemma) a closed field on a star-shaped set is conservative. A potential of the field is a potential of the equation.
:::

On a rectangle that contains the point $(t_0, y_0)$ there is a simpler formula for the potential. One integrates $M$ along the horizontal segment from $(t_0, y_0)$ to $(t, y_0)$, and then $N$ along the vertical segment from $(t, y_0)$ to $(t, y)$:
$$ F(t, y) = \int_{t_0}^{t} M(s, y_0) \, ds + \int_{y_0}^{y} N(t, s) \, ds . $$ {#eq:foe-rectangle-potential}
@exr:foe-exact-test-proof proves that $F_t = M$ and $F_y = N$.

::: example ex:foe-exact-cubic (An exact equation)
Consider $(2ty + 1) + (t^2 + 3y^2) y' = 0$ on the whole plane. Here $M_y = 2t = N_t$, so the equation is exact. Formula @eq:foe-rectangle-potential with $(t_0, y_0) = (0, 0)$ gives
$$ F(t, y) = \int_0^t 1 \, ds + \int_0^y (t^2 + 3s^2) \, ds = t + t^2 y + y^3 . $$
The solution with $y(0) = 1$ satisfies $t^2 y + t + y^3 = 1$. For each $t$ the function $y \mapsto t + t^2 y + y^3$ is strictly increasing, from $-\infty$ to $\infty$. So each level set is the graph of a function on the whole $t$-axis, as @fig:foe-exact-levels shows. The level $F = 0$ passes through the origin, where $N = 0$. There its tangent is vertical, and the function is not differentiable at $t = 0$. Every other level avoids the origin and gives a solution on the whole line.
:::

::: figure fig:foe-exact-levels {fig=n4-foe-exact-levels width=0.8}
The level curves $t^2 y + t + y^3 = C$ for $C = -3, \dots, 3$ of the potential of @ex:foe-exact-cubic, with the field of slopes $-M/N$ in grey. The level $C = 1$ (accent) is the solution with $y(0) = 1$. The level $C = 0$ has a vertical tangent at the origin, where $N = 0$.
:::

::: pitfall pit:foe-exact-local (The test is local)
On a set that is not star-shaped the test can hold for an equation that is not exact. On the plane without the origin, take
$$ M = \frac{-y}{t^2 + y^2} , \qquad N = \frac{t}{t^2 + y^2} , $$
the [[angle-field]] of N2 (@def:angle-field). Then $M_y = N_t$, but the field has no potential on the punctured plane, since its integral around the unit circle is $2\pi$. On each half-plane the equation is exact. On $t > 0$ the potential is $\arctan(y/t)$, the polar angle, and the solutions are the rays $y = ct$. The theorem gives a potential on each star-shaped piece. The pieces need not fit together.
:::

## Integrating factors

An equation that is not exact can become exact after a multiplication. A function $\mu$ with no zeros is an integrating factor of $M + N y' = 0$ if $\mu M + \mu N y' = 0$ is exact. The two equations have the same solutions, since $\mu \ne 0$. For a linear equation this is the [[integrating-factor]] of N1. In general, $\mu$ must satisfy $(\mu M)_y = (\mu N)_t$, a partial differential equation for $\mu$ that is no easier than the original equation. Two cases are easy: $\mu$ depends only on $t$, or only on $y$.

::: proposition prop:foe-integrating-factor (Integrating factors in one variable)
Let $M$ and $N$ be of class $C^1$ on an open rectangle $U$.

1. If $N \ne 0$ on $U$ and $(M_y - N_t)/N = p(t)$ depends only on $t$, then $\mu(t) = e^{P(t)}$, with $P' = p$, is an integrating factor.
2. If $M \ne 0$ on $U$ and $(N_t - M_y)/M = q(y)$ depends only on $y$, then $\mu(y) = e^{Q(y)}$, with $Q' = q$, is an integrating factor.
:::

::: proof
In case 1, $\mu$ does not depend on $y$, and $\mu' = p \mu$. So
$$ (\mu M)_y = \mu M_y , \qquad (\mu N)_t = \mu' N + \mu N_t = \mu \big( (M_y - N_t) + N_t \big) = \mu M_y . $$
The two are equal, and @thm:foe-exact-test applies on the rectangle. Case 2 is the same computation with the roles of $t$ and $y$ exchanged: $(\mu M)_y = \mu' M + \mu M_y = \mu (N_t - M_y) + \mu M_y = \mu N_t = (\mu N)_t$.
:::

::: example ex:foe-linear-exact (Linear equations)
The linear equation $y' + a(t) y = b(t)$ is $M + N y' = 0$ with $M = a(t) y - b(t)$ and $N = 1$. Here $(M_y - N_t)/N = a(t)$, so $\mu = e^{A(t)}$ with $A' = a$, the integrating factor of N1. After the multiplication, the potential is $F = e^{A(t)} y - \int e^{A(t)} b(t) \, dt$, and $F = C$ is the formula @eq:foe-linear-solution.
:::

::: example ex:foe-mu-t (A factor in t)
Consider $(3ty + y^2) + (t^2 + ty) y' = 0$ for $t > 0$ and $y > 0$. Then $M_y = 3t + 2y$ and $N_t = 2t + y$, so the equation is not exact. But
$$ \frac{M_y - N_t}{N} = \frac{t + y}{t(t + y)} = \frac{1}{t} , $$
so $\mu = e^{\ln t} = t$. The equation $(3t^2 y + t y^2) + (t^3 + t^2 y) y' = 0$ is exact, with the potential $F = t^3 y + \tfrac12 t^2 y^2$. Its solutions satisfy $t^3 y + \tfrac12 t^2 y^2 = C$. This is a quadratic equation for $y$, and its positive root is $y = -t + \sqrt{t^2 + 2C/t^2}$.
:::

Euler studied integrating factors at length, and found them for many classes of equations (see the notes). An integrating factor always exists near a point where $N \ne 0$. If $F$ is a $C^1$ function with $F_y \ne 0$ that is constant along each solution, then @eq:foe-chain gives $F_t = F_y M/N$, so $\mu = F_y/N$ is one. But to find $F$ one must first solve the equation, so this fact gives no method.

::: check chk:foe-exact
1. Is $(y \cos t + 2t) + (\sin t - 1) y' = 0$ exact? If so, find a potential.
2. Find an integrating factor $\mu(y)$ for $y + (2t - y e^y) y' = 0$.
3. Why does the solution of @ex:foe-exact-cubic with $y(0) = 1$ exist for all $t$?
:::
