---
title: One equation, many solutions
---

The simplest partial differential equation is $u_x = 0$ for a function $u(x, y)$ on the plane. For each fixed $y$ the function $x \mapsto u(x, y)$ has derivative $0$, so it is constant. The constant can depend on $y$, so
$$ u(x, y) = g(y) $$
with any function $g$. The ordinary equation $u' = 0$ has a free constant in its solution. Here the solution has a free function. To select one solution you must give $u$ on a line that crosses every horizontal line, such as the $y$-axis. Values of $u$ on the $x$-axis do not help. They must all be equal, and then they give $g(0)$ and nothing more.

The argument needs each horizontal line to meet the domain in one interval. On a domain with a slit the values on the two sides of the slit can be different.

::: example ex:pcl-free-functions (Two free functions)
Let $u$ be of class $C^2$ on the plane with $u_{xx} = 0$. For fixed $y$ the function $x \mapsto u(x, y)$ is affine, so $u(x, y) = x g(y) + h(y)$. Here $h(y) = u(0, y)$ and $g(y) = u_x(0, y)$. The data that fix $u$ are the values of $u$ and of $u_x$ on the $y$-axis. As a rule of thumb, an equation of order $m$ in two variables has $m$ free functions of one variable in its solution.
:::

The rule is a guide, not a theorem. It counts the free functions, and does not say that each choice of data is a good one. Section 1.5 shows that $u$ and $u_y$ on a line are bad data for the Laplace equation.

## Order and linearity

For a [[multi-index]] $\alpha = (\alpha_1, \dots, \alpha_n)$ write $D^\alpha u = \partial_{x_1}^{\alpha_1} \cdots \partial_{x_n}^{\alpha_n} u$ and $|\alpha| = \alpha_1 + \dots + \alpha_n$. Write $D^k u$ for the list of all derivatives $D^\alpha u$ with $|\alpha| = k$.

::: definition def:pcl-order-linear (Order, linear, semilinear, quasilinear)
Let $U \subseteq \mathbb{R}^n$ be open and $m \ge 1$. A partial differential equation on $U$ is an equation
$$ F(x, u, Du, \dots, D^m u) = 0 , \qquad x \in U , $$
for an unknown function $u$ on $U$, with a given function $F$. Its **order** is the largest $m$ for which a derivative of order $m$ of $u$ occurs in it. A classical solution is a function $u \in C^m(U)$ for which the equation holds at each point of $U$.

1. The equation is linear if it has the form $\sum_{|\alpha| \le m} a_\alpha(x) D^\alpha u = f(x)$. It is homogeneous if also $f = 0$.
2. It is semilinear if it has the form $\sum_{|\alpha| = m} a_\alpha(x) D^\alpha u + H(x, u, \dots, D^{m-1} u) = 0$.
3. It is **quasilinear** if it is linear in the derivatives of order $m$: these have coefficients $a_\alpha(x, u, \dots, D^{m-1} u)$, and the other terms contain derivatives of order at most $m - 1$.
4. It is fully nonlinear if it is not quasilinear.
:::

Each class contains the one before it. A linear equation is semilinear, and a semilinear equation is quasilinear.

::: example ex:pcl-linearity (Four equations)
The equation $x u_{xx} + y^2 u_y = u$ is linear, homogeneous and of order $2$; the coefficients can be any functions of $x$ and $y$. The equation $u_t = u_{xx} + u^2$ is semilinear of order $2$, since the square contains no derivative of order $2$. The equation $u_t + u u_x = 0$ is quasilinear of order $1$ and not semilinear, since the coefficient of $u_x$ contains $u$. The equation $u_x^2 + u_y^2 = 1$ is fully nonlinear of order $1$.
:::

Write a linear equation as $Lu = f$. If $Lu = f$ and $Lv = g$, then $L(\alpha u + \beta v) = \alpha f + \beta g$ for all constants $\alpha$ and $\beta$. So the solutions of $Lu = 0$ form a vector space, and two solutions of $Lu = f$ differ by a solution of $Lu = 0$. To show that a linear problem has at most one solution, it is enough to show that zero data give only the solution $0$.

::: check chk:pcl-opening
1. Find all $u \in C^1(\mathbb{R}^2)$ with $u_y = 2y$. Which data on the line $y = x$ select one of them?
2. What are the order and the class of $u_t + u_{xxx} + u u_x = 0$?
3. The functions $u$ and $v$ solve $u_t + u u_x = 0$. Must $u + v$ solve it?
:::
