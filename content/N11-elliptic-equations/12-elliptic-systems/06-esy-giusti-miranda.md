---
title: Smooth nonlinear systems
---

## Is the jump of the coefficients to blame?

In De Giorgi's example the coefficients have a singular point at $0$, and the solution is singular at the same place. One could hope that systems with smooth coefficients have smooth solutions. For linear systems this is @thm:esy-linear. But in applications the coefficients depend on the solution itself. The conductivity depends on the temperature, and the stiffness on the state of the material. Then the coefficients are as rough as the solution.

For one equation Chapter 9 solves the problem: the solution is Hölder continuous, so the coefficients are too, and then @thm:esc-divergence applies. For systems this argument has no first step. In the same year as De Giorgi, Giusti and Miranda found a system that shows this [@giustimiranda1968].

::: proposition prop:esy-giusti-miranda (A smooth system with a singular solution)
Let $n = N \ge 3$, and for $z \in \mathbb{R}^n$ let
$$ B(z) = I + \frac{4}{n - 2} \, \frac{z \otimes z}{1 + |z|^2} , \qquad A(z) \xi = \xi + (B(z) : \xi) \, B(z) . $$ {#eq:esy-gm-system}
The coefficients of $A$ are bounded and smooth functions of $z$, and $A$ satisfies the Legendre condition with $a_0 = 1$. The function $u(x) = \frac{x}{|x|}$ is in $H^1(B_1; \mathbb{R}^n)$, and it is a weak solution of
$$ \operatorname{div} \big( A(u) \nabla u \big) = 0 \qquad \text{in } B_1 . $$ {#eq:esy-gm-equation}
:::

@exr:esy-giusti-miranda-proof asks for the proof. It is the calculation of the last section for $\gamma = 1$. At $z = u(x)$ we have $|z| = 1$, and so $B(u(x)) = I + \frac{2}{n-2} \, \omega \otimes \omega$. For a matrix $pI + q \, \omega \otimes \omega$ in place of $B$ the divergence of the flux is $0$ if and only if
$$ 1 + p^2 = (n - 2) \, p q . $$ {#eq:esy-gm-condition}
The choice $p = 1$ gives $q = \frac{2}{n-2}$. The factor $\frac{1}{1 + |z|^2}$ is $\frac12$ on the unit sphere, and it keeps the coefficients bounded and smooth for all other $z$.

::: figure fig:esy-hedgehog {fig=n11-esy-hedgehog width=0.95}
The field $u = \frac{x}{|x|}$. (a) On a plane through $0$: all arrows have the length $1$. (b) The first component $u^1 = \cos\theta$ on this plane as a function of the angle $\theta$. It takes the same values on every small circle around $0$, so $u$ has no limit at $0$.
:::

::: example ex:esy-hedgehog-energy (The energy of the hedgehog)
Let $n = 3$. By @eq:esy-dg-gradient with $\gamma = 1$ we have $\nabla u = \frac1r (I - \omega \otimes \omega)$ and $|\nabla u|^2 = \frac{2}{r^2}$. So
$$ \int_{B_r} |\nabla u|^2 \, dx = \int_0^r \frac{2}{s^2} \, 4\pi s^2 \, ds = 8\pi r . $$ {#eq:esy-hedgehog-energy}
The energy in the ball $B_r$ goes to $0$, but only as fast as $r$. For a function with a bounded gradient it is at most $C r^3$. Remember the quotient $\frac1r \int_{B_r} |\nabla u|^2 \, dx$: it is $8\pi$ for every ball around the singular point.
:::

## A singular point, not a singular theory

The function $\frac{x}{|x|}$ is bounded, and it is smooth except at one point. In De Giorgi's example too the solution is smooth except at one point. Can the bad points fill a line, a surface, or a whole ball? The next section answers this for systems of the form @eq:esy-gm-equation: they form a small set.

The paper of Giusti and Miranda starts from the integral $\int \big( |\nabla v|^2 + (B(v) : \nabla v)^2 \big) \, dx$. If its derivative at $u$ is $0$, then $u$ satisfies @eq:esy-gm-equation with one more term, which comes from the derivative of $B(v)$ in $v$. For $u = \frac{x}{|x|}$ this term is $0$ too. Indeed, for $|z| = 1$ the derivative of $B$ at $z$ in a direction $h$ is a combination of $h \otimes z + z \otimes h$ and $z \otimes z$, and both have the product $0$ with $I - z \otimes z$. So a smooth variational integral has a singular critical point.

Even integrals $\int G(\nabla v) \, dx$ with a smooth and uniformly convex $G$, for which @thm:edg-smooth answers Hilbert's question in the case $N = 1$, can have minimizers that are not smooth. Šverák and Yan found minimizers of this kind that are not Lipschitz continuous [@sverakyan2002]. Mooney and Savin have examples in low dimensions [@mooneysavin2016].

::: check chk:esy-giusti-miranda
1. Compute $|\nabla u|^2$ for $u = \frac{x}{|x|}$ in $\mathbb{R}^n$. For which $n$ is the energy in $B_1$ finite?
2. Verify @eq:esy-gm-condition for the matrix $B$ of @prop:esy-giusti-miranda.
3. Find an upper bound $a_1$ for the system @eq:esy-gm-system that holds for all $z$.
4. Why does @thm:esy-linear not apply to @eq:esy-gm-equation with the coefficients $A(u(x))$?
:::
