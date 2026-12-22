---
title: Green's identities and Green's function
---

## Two identities

In this part $U$ is bounded and has a smooth boundary, so that the divergence theorem @eq:plp-divergence holds. Let $u$ and $v$ be of class $C^2$ on an open set that contains $\bar U$. The field $v \nabla u$ has the divergence $v \Delta u + \nabla v \cdot \nabla u$. The divergence theorem gives Green's first identity
$$ \int_U (v \Delta u + \nabla v \cdot \nabla u) \, dx = \int_{\partial U} v \, \partial_\nu u \, dS . $$ {#eq:pgn-green-first}
Exchange $u$ and $v$ and subtract. The terms with two gradients cancel, and this is Green's second identity
$$ \int_U (v \Delta u - u \Delta v) \, dx = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS . $$ {#eq:pgn-green-second}

In one dimension the second identity is $\int_a^b (v u'' - u v'') \, dx = [v u' - u v']_a^b$, the identity on which N4 built its boundary value problems.

## The representation formula

We put $v(y) = \Phi(y - x)$ into the second identity. This $v$ is harmonic except at $y = x$. So we remove a small ball around $x$, as in @fig:pgn-excised. The boundary of the ball gives the value $u(x)$.

::: theorem thm:pgn-representation (Representation formula)
Let $U$ be a bounded open set in $\mathbb{R}^n$ with a smooth boundary, and let $u$ be of class $C^2$ on an open set that contains $\bar U$. Then for each $x \in U$
$$ u(x) = \int_U \Phi(y - x) \big( {-\Delta u}(y) \big) \, dy + \int_{\partial U} \Big( \Phi(y - x) \, \partial_\nu u(y) - u(y) \, \partial_\nu \Phi(y - x) \Big) \, dS(y) . $$ {#eq:pgn-representation}
Here $\partial_\nu \Phi(y - x)$ is the normal derivative with respect to $y$.
:::

::: figure fig:pgn-excised {fig=n9-pgn-excised width=0.6}
The region $U$ without a small ball around $x$. The outward normal of the remaining set points into the ball on the small sphere. As the radius $\varepsilon$ tends to $0$, the integral over the small sphere tends to $-u(x)$.
:::

::: proof
*Step 1: remove a ball.* Let $\bar B(x, \varepsilon) \subset U$ and $V_\varepsilon = U \setminus \bar B(x, \varepsilon)$. This set has a smooth boundary, which consists of $\partial U$ and the small sphere. On an open set that contains $\bar V_\varepsilon$ the function $v(y) = \Phi(y - x)$ is of class $C^2$, and $\Delta v = 0$. The second identity on $V_\varepsilon$ gives
$$ \int_{V_\varepsilon} v \Delta u \, dy = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS + \int_{\partial B(x, \varepsilon)} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS . $$

*Step 2: the small sphere.* Let $M$ be a bound for $|\nabla u|$ on $\bar U$. Since $v$ is constant on the sphere, the first term there is at most $M |\Phi(\varepsilon e_1)| \, n\omega_n \varepsilon^{n-1}$ in absolute value. This tends to $0$, as in the proof of @thm:pgn-newtonian. In the second term $\nu$ points to $x$, so $\partial_\nu v = \frac{1}{n\omega_n \varepsilon^{n-1}}$ by @eq:pgn-gradient. So the second term is $-M_u(x, \varepsilon)$, and it tends to $-u(x)$.

*Step 3: the solid integral.* The function $\Delta u$ is bounded on $\bar U$, and $v$ is integrable on $U$. By dominated convergence the integral over $V_\varepsilon$ tends to the integral over $U$. So
$$ \int_U v \Delta u \, dy = \int_{\partial U} (v \, \partial_\nu u - u \, \partial_\nu v) \, dS - u(x) , $$
which is the claim.
:::

If $u$ vanishes near $\partial U$, only the first integral remains, and the formula is @eq:pgn-delta again. If $u$ is harmonic, only the second one remains. Then $u$ is a sum of potentials of charges on the boundary and of their derivatives.

::: pitfall pit:pgn-too-many-data (The formula is not a solution)
For harmonic $u$ the formula needs $u$ and $\partial_\nu u$ on the boundary. We are not free to choose both. By @cor:plp-uniqueness the values of $u$ already determine $u$, and so they determine $\partial_\nu u$. If we put two functions that do not fit together into the right side, the result is harmonic in $U$, but it does not have these boundary values.
:::

## The Green's function

We want to remove $\partial_\nu u$, which we do not know. The idea is to replace $\Phi(y - x)$ by a function with the same singularity that is $0$ on the boundary.

::: definition def:pgn-green (Green's function of the Laplacian)
Let $U$ be a bounded open set. Suppose that for each $x \in U$ there is a function $h_x$ that is continuous on $\bar U$, harmonic on $U$, and equal to $\Phi(y - x)$ for $y \in \partial U$. Then the **Green's function of the Laplacian** for $U$ is
$$ G(x, y) = \Phi(y - x) - h_x(y) , \qquad x \in U , \ y \in \bar U , \ y \ne x . $$ {#eq:pgn-green}
:::

To be exact, this is the Green's function of $-\Delta$ with the value $0$ on the boundary. It is the temperature at $y$ from a unit source at $x$, when the boundary is kept at $0$. In electricity, $\partial U$ is a conductor at potential $0$, and $-h_x$ is the potential of the charge that $x$ draws onto it. For each $x$ the function $h_x$ solves a Dirichlet problem with continuous data. So $U$ has a Green's function as soon as the Dirichlet problem on $U$ can be solved for all continuous data. We find $G$ for a ball in @sec:pgn-ball. @sec:pgn-perron treats general sets, and @cor:pgn-green-exists gives the condition there.

::: example ex:pgn-interval (One dimension)
For $n = 1$ and $U = (0, 1)$ the function $-\frac12 |y - x|$ plays the part of $\Phi(y - x)$, since its derivative jumps by $-1$ at $x$. The harmonic functions are the affine ones, and $h_x(y) = -\frac12 (x + y) + xy$ has the right values at $y = 0$ and $y = 1$. So
$$ G(x, y) = \tfrac12 (x + y) - \tfrac12 |y - x| - xy = \min(x, y) - xy , $$
which is the tent of N4 (@ex:bvp-green-tent).
:::

Now let $\partial U$ be smooth, and suppose that $h_x$ is of class $C^2$ on an open set that contains $\bar U$. Then the second identity for $u$ and $v = h_x$ is
$$ 0 = -\int_U h_x \Delta u \, dy + \int_{\partial U} (h_x \, \partial_\nu u - u \, \partial_\nu h_x) \, dS . $$
We subtract it from @eq:pgn-representation. On $\partial U$ the function $h_x$ equals $\Phi(y - x)$, so the terms with $\partial_\nu u$ cancel. For $-\Delta u = f$ on $U$ and $u = g$ on $\partial U$ the result is
$$ u(x) = \int_U G(x, y) f(y) \, dy - \int_{\partial U} g(y) \, \partial_\nu G(x, y) \, dS(y) . $$ {#eq:pgn-green-solution}

This formula says what $u$ must be, if there is a solution $u$ that is of class $C^2$ on an open set around $\bar U$. It does not prove that there is one. For a ball and $f = 0$ we shall prove that the second integral is a solution for each continuous $g$.

::: proposition prop:pgn-symmetry (Properties of the Green's function)
Let $U$ be a bounded open set that has a Green's function $G$.

1. There is only one Green's function for $U$.
2. $G(x, y) \ge 0$. If $U$ is connected, then $G(x, y) > 0$ for all $x \ne y$ in $U$.
3. Let $\partial U$ be smooth, and let each $h_x$ be of class $C^2$ on an open set that contains $\bar U$. Then $G(x, y) = G(y, x)$ for all $x \ne y$ in $U$.
:::

@exr:pgn-symmetry asks for the proof. Part 1 follows from uniqueness for the Dirichlet problem, and part 2 from the maximum principle. Part 3 uses the second identity on $U$ without two small balls. If $U$ is not connected, a source in one component does not heat the others, and $G(x, y) = 0$ for $x$ and $y$ in different components.

The symmetry has a surprising meaning. A source at $x$ makes the point $y$ as warm as the same source at $y$ would make $x$. This holds for each shape of $U$, even if $x$ lies in a narrow corner and $y$ in the middle.

For $n \ge 3$ the function $\Phi$ is positive on $\partial U$, so $h_x \ge 0$ and
$$ 0 \le G(x, y) \le \Phi(y - x) . $$ {#eq:pgn-green-bound}
A cold wall can only lower the temperature.

::: check chk:pgn-representation
1. Put $v = 1$ into @eq:pgn-green-first. Which condition on $f$ and $h$ does it give for $-\Delta u = f$ on $U$ and $\partial_\nu u = h$ on $\partial U$?
2. Let $u$ be harmonic on an open set that contains $\bar B(x, r)$. Use @eq:pgn-representation on $B(x, r)$ to prove the mean value property again.
3. Let $U_1 \subset U_2$ be bounded sets with the Green's functions $G_1$ and $G_2$. Which one is larger, for $x \ne y$ in $U_1$?
:::
