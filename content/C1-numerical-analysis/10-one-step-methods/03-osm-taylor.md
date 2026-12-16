---
title: Taylor methods
---

Euler's method is the [[taylor-polynomial|Taylor polynomial]] of degree 1 of the solution: $y(t + h) \approx y(t) + h y'(t)$, with $y'(t) = f(t, y(t))$. A Taylor polynomial of higher degree gives a method of higher order, if we can compute the higher derivatives of $y$ from $f$.

## Derivatives along a solution

Let $y$ solve $y' = f(t, y)$, and let $f$ have continuous partial derivatives. By the chain rule,
$$ y'' = \frac{\partial f}{\partial t} + \frac{\partial f}{\partial y} \, f , $$
where $\partial f / \partial y$ is the Jacobian matrix, and all functions are taken at $(t, y(t))$. In general, define functions $f^{[k]}$ on $[t_0, T] \times \mathbb{R}^{n}$ by
$$ f^{[0]} = f , \qquad f^{[k + 1]} = \frac{\partial f^{[k]}}{\partial t} + \frac{\partial f^{[k]}}{\partial y} \, f . $$ {#eq:osm-total-derivative}
Then $y^{(k + 1)}(t) = f^{[k]}(t, y(t))$, by induction and the chain rule: if $y^{(k + 1)} = f^{[k]}(t, y)$, then $y^{(k + 2)} = \partial_t f^{[k]} + (\partial_y f^{[k]}) \, y'$, and $y' = f$.

::: definition def:osm-taylor (Taylor method)
The **Taylor method** of order $p$ is the one-step method with
$$ \Phi(t, y; h) = \sum_{k = 1}^{p} \frac{h^{k - 1}}{k!} f^{[k - 1]}(t, y) , \qquad y_{n + 1} = y_n + h f(t_n, y_n) + \frac{h^{2}}{2} f^{[1]}(t_n, y_n) + \dots + \frac{h^{p}}{p!} f^{[p - 1]}(t_n, y_n) . $$ {#eq:osm-taylor}
:::

For $p = 1$ it is Euler's method.

::: proposition prop:osm-taylor-order (Order of Taylor methods)
If $f$ has continuous partial derivatives of all orders up to $p$ on $[t_0, T] \times \mathbb{R}^{n}$, the Taylor method of order $p$ has order $p$.
:::

::: proof
The solution $y$ has $p + 1$ continuous derivatives, with $y^{(k)} = f^{[k - 1]}(t, y)$. By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), for each component $i$
$$ y_i(t_n + h) = \sum_{k = 0}^{p} \frac{h^{k}}{k!} y_i^{(k)}(t_n) + \frac{h^{p + 1}}{(p + 1)!} y_i^{(p + 1)}(\xi_i) . $$
The sum up to $k = p$ is $y_i(t_n) + h \Phi_i(t_n, y(t_n); h)$. So $\lvert \tau_{n + 1} \rvert \le h^{p + 1} \max \lvert y^{(p + 1)} \rvert / (p + 1)!$ in the max norm, and the maximum over the compact interval $[t_0, T]$ is finite.
:::

Example: for $y' = y^{2}$ we have $f^{[1]} = 2 y \cdot y^{2} = 2 y^{3}$, and by induction $f^{[k]} = (k + 1)! \, y^{k + 2}$. The Taylor method of order $p$ is
$$ y_{n + 1} = y_n + h y_n^{2} + h^{2} y_n^{3} + \dots + h^{p} y_n^{p + 1} . $$
From $y_0 = 1$ with $h = 0.1$, the order 2 method gives $y_1 = 1.11$ and the order 4 method gives $y_1 = 1.1111$. The solution $1/(1 - t)$ has $y(0.1) = 1.1111\ldots$, so the local errors are $1.1 \cdot 10^{-3}$ and $1.1 \cdot 10^{-5}$, close to $h^{3}$ and $h^{5}$.

## Why Taylor methods are rarely used

For the scalar equation the next derivative is already long:
$$ f^{[2]} = f_{tt} + 2 f_{ty} f + f_{yy} f^{2} + f_y (f_t + f_y f) . $$
The number of terms grows fast with $k$, and for a system each term is a vector built from Jacobians and higher derivative tensors of $f$. A program for a Taylor method of high order therefore needs code for these derivatives. It cannot work with a black box that only returns $f(t, y)$, which is what most programs offer.

There is a way around the formulas. [Automatic differentiation]{.idx} computes the Taylor coefficients of $y(t_n + s) = \sum_{k} a_k s^{k}$ directly from the program for $f$, by rules for sums, products and the standard functions [@griewank2008]. For $y' = y^{2}$ the rule for a product gives
$$ (k + 1) \, a_{k + 1} = \sum_{j = 0}^{k} a_j a_{k - j} , \qquad a_0 = y_n , $$
so the coefficients up to degree $p$ cost $O(p^{2})$ operations, and no formula for $f^{[k]}$ is needed. Taylor methods of order 20 or 30 computed this way are used where high accuracy is needed, for example for long orbits in celestial mechanics, and in interval methods that prove bounds for solutions. For most problems, the Runge-Kutta methods of the next section reach high order with values of $f$ and nothing else.

::: check chk:osm-taylor
1. Write the Taylor method of order 2 for $y' = -y + t$.
2. For $y' = y$, show that the Taylor method of order $p$ gives $y_{n + 1} = (1 + h + \dots + h^{p}/p!) \, y_n$.
3. For $y' = y^{2}$, compute $a_3$ from the recursion and compare with $f^{[2]} / 3!$.
:::
