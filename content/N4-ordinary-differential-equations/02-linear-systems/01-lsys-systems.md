---
title: Systems and equations of higher order
---

A system of differential equations of first order has several unknown functions $x_1, \dots, x_n$ of one variable $t$, and gives the derivative of each as a function of $t$ and all the unknowns. We collect the unknowns into a vector $\mathbf{x}(t) \in \mathbb{R}^n$ and write the system as $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$. The derivative of a vector function is taken entry by entry. This chapter treats the systems in which $\mathbf{f}$ is affine in $\mathbf{x}$ with a constant matrix.

::: definition def:lsys-linear-system (Linear system with constant coefficients)
Let $A$ be a real $n \times n$ matrix and let $\mathbf{b}$ be a continuous function from an interval $J$ to $\mathbb{R}^n$. The system
$$ \mathbf{x}'(t) = A\mathbf{x}(t) + \mathbf{b}(t) \qquad (t \in J) $$ {#eq:lsys-system}
is a **linear system with constant coefficients**. A solution is a differentiable function $\mathbf{x} \colon J \to \mathbb{R}^n$ that satisfies @eq:lsys-system at each $t \in J$. The system is homogeneous if $\mathbf{b} = \mathbf{0}$, and $\mathbf{b}$ is the forcing term.
:::

::: lean def:lsys-linear-system
:::

Two facts follow from the linearity. The solutions of the homogeneous system $\mathbf{x}' = A\mathbf{x}$ form a vector space, since a combination $c\mathbf{x} + d\mathbf{y}$ of solutions is again a solution. If $\mathbf{x}_p$ is one solution of @eq:lsys-system, then the solutions of @eq:lsys-system are exactly the functions $\mathbf{x}_p + \mathbf{y}$ with $\mathbf{y}$ a solution of the homogeneous system: the difference of two solutions of @eq:lsys-system solves $\mathbf{y}' = A\mathbf{y}$. So the work splits into two parts, the homogeneous system and one particular solution. This is the same split as for one linear equation in N1.

## Equations of higher order

An equation of order $n$ gives the $n$th derivative of one unknown function:
$$ y^{(n)} = F(t, y, y', \dots, y^{(n-1)}) . $$ {#eq:lsys-order-n}
It becomes a system of first order when we take the derivatives of $y$ as new unknowns. Put $x_1 = y$, $x_2 = y'$, ..., $x_n = y^{(n-1)}$. Then
$$ x_1' = x_2, \quad x_2' = x_3, \quad \dots, \quad x_{n-1}' = x_n, \quad x_n' = F(t, x_1, \dots, x_n) . $$ {#eq:lsys-reduction}
If $y$ solves @eq:lsys-order-n, then $\mathbf{x} = (y, y', \dots, y^{(n-1)})$ solves @eq:lsys-reduction. If $\mathbf{x}$ solves @eq:lsys-reduction, then the first $n - 1$ equations say that $x_k = x_1^{(k-1)}$, and the last one says that $y = x_1$ solves @eq:lsys-order-n. So the two problems have the same solutions. The initial values $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$ of the equation are the initial vector $\mathbf{x}(t_0)$ of the system.

For a linear equation with constant coefficients,
$$ y^{(n)} + a_{n-1} y^{(n-1)} + \dots + a_1 y' + a_0 y = g(t) , $$ {#eq:lsys-linear-order-n}
the system is linear, $\mathbf{x}' = C\mathbf{x} + g(t)\mathbf{e}_n$, with the [companion matrix]{.idx}
$$ C = \begin{bmatrix} 0 & 1 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \cdots & 0 \\ \vdots & & & \ddots & \vdots \\ 0 & 0 & 0 & \cdots & 1 \\ -a_0 & -a_1 & -a_2 & \cdots & -a_{n-1} \end{bmatrix} . $$ {#eq:lsys-companion}
So every result on linear systems gives a result on linear equations of order $n$. @sec:lsys-order-n uses this in detail.

## Springs, circuits and coupled masses

::: example ex:lsys-spring (The mass on a spring)
A mass $m$ hangs on a spring with the constant $k > 0$. The friction is $c \ge 0$ times the velocity, and an outer force $f(t)$ acts on the mass. Let $y$ be the distance from the rest position. Newton's law gives
$$ m y'' + c y' + k y = f(t) . $$ {#eq:lsys-spring}
With $\mathbf{x} = (y, y')$ this is the system
$$ \mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -k/m & -c/m \end{bmatrix} \mathbf{x} + \begin{bmatrix} 0 \\ f(t)/m \end{bmatrix} . $$
The matrix has the trace $-c/m$ and the determinant $k/m$. A1 used this system in @ex:dyn-spring to show that any friction brings the free spring to rest.
:::

::: example ex:lsys-rlc (The RLC circuit)
A resistor $R$, a coil $L$ and a capacitor $C$ sit in a loop with a source of voltage $E(t)$. Let $q$ be the charge on the capacitor, so that $i = q'$ is the current. The voltages across the three elements are $Ri$, $Li'$ and $q/C$, and by Kirchhoff's law their sum is $E(t)$:
$$ L q'' + R q' + \frac{1}{C} q = E(t) . $$ {#eq:lsys-rlc}
This is @eq:lsys-spring with other names. The coil plays the mass, the resistor the friction, $1/C$ the spring constant and the voltage the force. Every statement about springs in this chapter is also a statement about circuits.
:::

::: example ex:lsys-coupled (Two coupled masses)
Two masses $m$ hang on springs with the constant $k$, and a third spring with the constant $\kappa$ joins them. Let $x_1$ and $x_2$ be their distances from rest. The coupling spring is stretched by $x_2 - x_1$, and it pulls the first mass with the force $\kappa(x_2 - x_1)$ and the second with the opposite force. So
$$ m x_1'' = -k x_1 + \kappa (x_2 - x_1), \qquad m x_2'' = -k x_2 - \kappa (x_2 - x_1) . $$ {#eq:lsys-coupled}
As a system of first order this has four unknowns $(x_1, x_2, x_1', x_2')$. The sum $u = x_1 + x_2$ and the difference $v = x_1 - x_2$ separate it:
$$ m u'' = -k u, \qquad m v'' = -(k + 2\kappa) v . $$
These are two springs without coupling, with the angular frequencies $\omega_1 = \sqrt{k/m}$ and $\omega_2 = \sqrt{(k + 2\kappa)/m}$. The solutions with $v = 0$, in which the masses move together, and with $u = 0$, in which they move against each other, are the two [normal modes]{.idx} of the system. Every solution is a sum of the two normal modes.
:::

In @fig:lsys-opening we have $m = k = 1$ and $\kappa = 0.1$, so $\omega_1 = 1$ and $\omega_2 = \sqrt{1.2}$. The initial values $x_1(0) = 1$, $x_2(0) = 0$ and zero velocities give $u = \cos t$ and $v = \cos \omega_2 t$. With $\delta = (\omega_2 - 1)/2$ and $\sigma = (\omega_2 + 1)/2$, the sum and difference formulas for the cosine give
$$ x_1 = \frac{\cos t + \cos \omega_2 t}{2} = \cos(\delta t) \cos(\sigma t), \qquad x_2 = \frac{\cos t - \cos \omega_2 t}{2} = \sin(\delta t) \sin(\sigma t) . $$
Each mass swings with the angular frequency $\sigma \approx 1.05$, inside a slow envelope. The first mass comes to rest when $\delta t = \pi/2$, that is at $t \approx 33$. The weaker the coupling, the slower the exchange.

The separation by $u$ and $v$ is a change of basis that makes the matrix of the system diagonal. The next sections do this for every matrix, and they also treat the matrices that can not be made diagonal.

::: pitfall pit:lsys-order-n-initial
An equation of order $n$ needs $n$ initial values. The value $y(t_0)$ does not fix a solution of $y'' = -y$: both $\cos t$ and $\cos t + \sin t$ start at $1$. In the language of the system, the initial value is the vector $(y(t_0), y'(t_0))$, a point of the plane, not a number.
:::

::: check chk:lsys-systems
1. Write $y'' + t y' - y = \sin t$ as a system of first order. Is it linear? Does it have constant coefficients?
2. What is the companion matrix of $y''' - 2y'' + y = 0$?
3. In @ex:lsys-coupled, which initial values give a pure normal mode in which the masses move against each other?
:::
