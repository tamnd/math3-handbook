---
title: Harmonic conjugates
---

In N2 a function $u$ of class $C^2$ on an open set $U \subseteq \mathbb{R}^2$ is harmonic when $\Delta u = u_{xx} + u_{yy} = 0$ (@def:harmonic). We identify $\mathbb{R}^2$ with $\mathbb{C}$ and write $u(z) = u(x, y)$ for $z = x + iy$. In this chapter harmonic functions are real valued.

Chapter 1 found harmonic functions among the parts of holomorphic functions (@cor:hol-harmonic-parts). This section turns the question around: which harmonic functions are real parts?

## Real parts are harmonic

::: definition def:harm-conjugate (Harmonic conjugate)
Let $u$ be harmonic on an open set $U$. A harmonic function $v$ on $U$ is a **harmonic conjugate** of $u$ when $u + iv$ is holomorphic on $U$.
:::

::: lean def:harm-conjugate
:::

By the Cauchy-Riemann equations, $v$ is a harmonic conjugate of $u$ exactly when $u_x = v_y$ and $u_y = -v_x$ on $U$.

::: theorem thm:harm-real-part (Real and imaginary parts)
Let $f = u + iv$ be holomorphic on an open set $U$. Then $u$ and $v$ are harmonic on $U$, $v$ is a harmonic conjugate of $u$, and $-u$ is a harmonic conjugate of $v$.
:::

::: proof
By @thm:cif-analytic, $f$ has derivatives of all orders, so $u$ and $v$ are of class $C^\infty$. Then @cor:hol-harmonic-parts shows that they are harmonic. The function $-if = v - iu$ is holomorphic, so $-u$ is a harmonic conjugate of $v$.
:::

::: lean thm:harm-real-part
:::

A harmonic conjugate on a region is unique up to an added constant. If $v_1$ and $v_2$ are harmonic conjugates of $u$, then $(u + iv_1) - (u + iv_2) = i(v_1 - v_2)$ is holomorphic with real part $0$, so it is constant by @prop:hol-modulus-constant.

The real and imaginary parts of a holomorphic function meet at right angles. The Cauchy-Riemann equations give $\nabla u \cdot \nabla v = u_x v_x + u_y v_y = -u_x u_y + u_y u_x = 0$. So where $f' \ne 0$, the level curves of $u$ cross the level curves of $v$ at right angles.

## Existence on simply connected regions

::: theorem thm:harm-conjugate-exists (Existence of a harmonic conjugate) {lean="none: this library has the statement only for a disc, not for a simply connected region"}
Let $U$ be a simply connected region and $u$ harmonic on $U$. Then $u$ has a harmonic conjugate on $U$. So $u = \operatorname{Re} f$ for a holomorphic function $f$ on $U$, and $f$ is unique up to an added imaginary constant.
:::

::: proof
Put $g = u_x - i u_y$. Its real part $u_x$ and imaginary part $-u_y$ have continuous partial derivatives, and they satisfy the Cauchy-Riemann equations:
$$ (u_x)_x = u_{xx} = -u_{yy} = (-u_y)_y , \qquad (u_x)_y = u_{xy} = u_{yx} = -(-u_y)_x . $$
By @thm:hol-cr-sufficient, $g$ is holomorphic on $U$. By @thm:cint-simply-connected, $g$ has a primitive $F = U_1 + iV_1$ on $U$. The Cauchy-Riemann equations for $F$ give $F' = \partial_x U_1 - i \, \partial_y U_1$. From $F' = g$ we get $\nabla U_1 = \nabla u$, so $U_1 - u$ is a constant $c$ on the region $U$. Then $f = F - c$ is holomorphic with $\operatorname{Re} f = u$, and $v = \operatorname{Im} f$ is a harmonic conjugate.
:::

The proof is a recipe. The derivative of the wanted $f$ is $u_x - iu_y$, and $f$ is a primitive of it. In @ex:hol-find-conjugate we found the same primitive by integration in $x$ and in $y$.

A disc is star-shaped, so the theorem applies on each disc. Each harmonic function is therefore the real part of a holomorphic function near each point. With @thm:cif-analytic this gives a fact that is not clear from the definition: each harmonic function is of class $C^\infty$.

::: example ex:harm-conjugate-polynomial (A cubic)
Let $u = x^3 - 3xy^2$, so $\Delta u = 6x - 6x = 0$. Then $g = u_x - iu_y = 3x^2 - 3y^2 + 6ixy = 3z^2$, a primitive is $z^3$, and $v = 3x^2 y - y^3$. Indeed $z^3 = (x^3 - 3xy^2) + i(3x^2 y - y^3)$.
:::

## The logarithm of the modulus

The hypothesis on $U$ is needed. The function $u = \log |z| = \frac{1}{2} \log(x^2 + y^2)$ is harmonic on $\mathbb{C} \setminus \{0\}$. It is the real part of the principal logarithm on the slit plane (@def:cps-principal-log). But it has no harmonic conjugate on the whole punctured plane.

::: example ex:harm-log-modulus (No conjugate for $\log |z|$)
Suppose that $v$ is a harmonic conjugate of $\log |z|$ on $\mathbb{C} \setminus \{0\}$, and put $f = \log |z| + iv$. As in the proof above,
$$ f'(z) = u_x - iu_y = \frac{x - iy}{x^2 + y^2} = \frac{\bar z}{|z|^2} = \frac{1}{z} . $$
So $f$ is a primitive of $1/z$ on the punctured plane, and $\oint_{|z| = 1} dz/z = 0$. But this integral is $2\pi i$ by @prop:cint-circle-powers. So no such $v$ exists.
:::

On each slit plane the function $\arg z$, with a continuous choice of the argument, is a harmonic conjugate of $\log |z|$. Around the origin $\arg z$ grows by $2\pi$, and no continuous choice exists on the whole punctured plane. @fig:harm-conjugate shows the level curves of both functions.

::: figure fig:harm-conjugate {fig=n5-harm-conjugate width=0.45}
The level curves of $\log |z|$, the circles $|z| = 0.5, 1, 1.5, 2$, and of $\arg z$, the rays at the angles $k\pi/6$. They cross at right angles. On the slit plane without the negative real axis, drawn dashed, $\operatorname{Arg} z$ is a harmonic conjugate of $\log |z|$. Across the slit it jumps by $2\pi$.
:::

A conjugate can exist on a region that is not simply connected. On $\mathbb{C} \setminus \{0\}$ the function $u = x/(x^2 + y^2) = \operatorname{Re}(1/z)$ has the conjugate $-y/(x^2 + y^2)$. The theorem gives a condition that is sufficient, not one that is necessary.

::: check chk:harm-conjugates
1. Find a harmonic conjugate of $u = e^x \cos y$ on $\mathbb{C}$.
2. Is $u = x^2 + y^2$ the real part of a holomorphic function on a disc?
3. Show that $\log |z - 1| - \log |z + 1|$ has a harmonic conjugate on the plane without the segment $[-1, 1]$ of the real axis. Hint: where does $(z - 1)/(z + 1)$ take values in $(-\infty, 0]$?
:::
