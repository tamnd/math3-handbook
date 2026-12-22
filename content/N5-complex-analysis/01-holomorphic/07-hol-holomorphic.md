---
title: Holomorphic functions
---

A complex derivative at one point says little: $|z|^2$ has one at $0$ and nowhere else. The functions that complex analysis studies have a complex derivative at each point of an open set. They are the main subject of this book.

::: definition def:hol-holomorphic (Holomorphic function)
Let $U \subseteq \mathbb{C}$ be open. A function $f \colon U \to \mathbb{C}$ is a **holomorphic function** on $U$ when it is complex differentiable at each point of $U$. We write $H(U)$ for the set of holomorphic functions on $U$. A function is holomorphic at a point $a$ when it is holomorphic on some disc $D(a, r)$.
:::

::: lean def:hol-holomorphic
:::

::: definition def:hol-entire (Entire function)
An **entire function** is a function that is holomorphic on all of $\mathbb{C}$.
:::

::: lean def:hol-entire
:::

Polynomials are entire, and a rational function $p/q$ is holomorphic on the open set where $q \neq 0$. The function of @ex:hol-exponential-cr is entire. By @prop:hol-rules, sums, products and compositions of holomorphic functions are holomorphic, and so are quotients where the denominator has no zero. So $H(U)$ is a ring, and a vector space over $\mathbb{C}$. The functions $\bar z$, $\operatorname{Re} z$ and $|z|$ are holomorphic on no open set, by @sec:hol-complex-derivative.

## Constant functions

A real function with derivative $0$ on an interval is constant by the mean value theorem. In the plane the interval becomes a region, and the proof goes along the paths of @prop:hol-region-polygonal.

::: theorem thm:hol-zero-derivative (Zero derivative on a region)
Let $U$ be a region and $f \in H(U)$ with $f' = 0$ on $U$. Then $f$ is constant.
:::

::: proof
Write $f = u + iv$. By @thm:hol-cauchy-riemann, $u_x + i v_x = f' = 0$ and $v_y - i u_y = f' = 0$, so all four partial derivatives of $u$ and $v$ vanish on $U$. Let $[p, q]$ be a segment in $U$ parallel to the real axis. On it $u$ is a function of $x$ with derivative $u_x = 0$, so $u(p) = u(q)$ by the mean value theorem of N1, and the same holds for $v$. For segments parallel to the imaginary axis we use $u_y = v_y = 0$. By @prop:hol-region-polygonal, any two points of $U$ are joined by a path of such segments, so $f$ takes the same value at both.
:::

::: lean thm:hol-zero-derivative
:::

The region matters: the function of @ex:hol-not-region has $f' = 0$ but is not constant. @thm:hol-zero-derivative has a list of consequences, since many conditions on a holomorphic function force its derivative to vanish.

::: proposition prop:hol-modulus-constant (Constant modulus or real part)
Let $U$ be a region and $f \in H(U)$. If $\operatorname{Re} f$ is constant, or $\operatorname{Im} f$ is constant, or $|f|$ is constant on $U$, then $f$ is constant.
:::

::: proof
Write $f = u + iv$. If $u$ is constant, then $u_x = u_y = 0$, so $v_y = 0$ and $v_x = 0$ by @eq:hol-cauchy-riemann, and $f' = u_x + i v_x = 0$. Apply @thm:hol-zero-derivative. The case of $v$ is the same.

Let $|f|^2 = u^2 + v^2 = c$ on $U$. If $c = 0$, then $f = 0$. Otherwise differentiate with respect to $x$ and $y$ and use @eq:hol-cauchy-riemann to replace $v_x$ by $-u_y$ and $v_y$ by $u_x$:
$$ u u_x - v u_y = 0, \qquad v u_x + u u_y = 0 . $$
This is a linear system for $(u_x, u_y)$ with the determinant $u^2 + v^2 = c \neq 0$. So $u_x = u_y = 0$ on $U$, and $u$ is constant by @thm:hol-zero-derivative applied as in the first case.
:::

::: lean prop:hol-modulus-constant
:::

So a holomorphic function on a region with values on a circle is constant, and @exr:hol-line-constant shows the same for values on a line. A real-valued holomorphic function on a region is constant. Holomorphic functions are rigid in a way that real differentiable functions are not.

## Harmonic real and imaginary parts

Let $f = u + iv$ be holomorphic on $U$, and suppose for the moment that $u$ and $v$ have continuous second partial derivatives. Differentiate the first equation of @eq:hol-cauchy-riemann by $x$ and the second by $y$:
$$ u_{xx} = v_{yx}, \qquad u_{yy} = -v_{xy} . $$
The mixed partial derivatives of $v$ are equal by Schwarz's theorem (@thm:schwarz), so $u_{xx} + u_{yy} = 0$. The same argument works for $v$.

::: corollary cor:hol-harmonic-parts (Real and imaginary parts are harmonic)
Let $f = u + iv \in H(U)$, and suppose that $u$ and $v$ have continuous second partial derivatives. Then $u$ and $v$ are harmonic on $U$: each is a [[harmonic-function]] in the sense of N2 (@def:harmonic), with $\Delta u = \Delta v = 0$.
:::

::: lean cor:hol-harmonic-parts
:::

Chapter 4 shows that the hypothesis on second derivatives holds for every holomorphic function: a holomorphic function has derivatives of all orders. Then the real part of each holomorphic function is harmonic. Chapter 8 goes the other way and finds, for a harmonic $u$ on a disc, a harmonic $v$ with $u + iv$ holomorphic.

::: example ex:hol-find-conjugate (A holomorphic function with a given real part)
Let $u = x^2 - y^2 + x$, which is harmonic. We look for $v$ with $v_y = u_x = 2x + 1$ and $v_x = -u_y = 2y$. The first equation gives $v = 2xy + y + g(x)$, and the second then gives $2y + g'(x) = 2y$, so $g$ is a constant $C$. Then $u + iv = z^2 + z + iC$.
:::

::: check chk:hol-holomorphic
1. On which open set is $f(z) = 1/(z^2 + 1)$ holomorphic?
2. Let $f$ be holomorphic on a region and let $f^2$ be constant. Show that $f$ is constant.
3. Is $u = x^2 + y^2$ the real part of a holomorphic function?
:::
