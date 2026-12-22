---
title: Ends of a string
---

## The method of reflection

A string on the half-line $x \ge 0$ has a fixed end at $x = 0$. For $x \ge ct$ d'Alembert's formula uses data on $[x - ct, x + ct] \subseteq [0, \infty)$ and gives the solution. For $x < ct$ it asks for $g$ and $h$ at negative points, where there is no string. We extend the data so that the end stays at rest by symmetry. A function $\varphi$ on $\mathbb{R}$ with $\varphi(-x) = -\varphi(x)$ is odd, and the solution for odd data is odd in $x$. So it is $0$ at $x = 0$.

::: proposition prop:pwv-reflection (Fixed ends) {lean="none: needs the uniqueness of the solution of the wave equation with fixed ends, which Mathlib does not have"}
Let $c > 0$.

1. Let $g$ be of class $C^2$ and $h$ of class $C^1$ on $[0, \infty)$. The problem
$$ u_{tt} = c^2 u_{xx} \ (x > 0, \, t > 0), \quad u(x, 0) = g(x), \quad u_t(x, 0) = h(x), \quad u(0, t) = 0 $$ {#eq:pwv-half-line}
has a solution of class $C^2$ on $[0, \infty) \times [0, \infty)$ if and only if
$$ g(0) = 0 , \qquad h(0) = 0 , \qquad g''(0) = 0 . $$ {#eq:pwv-corner}
Then there is exactly one. It is given by @eq:pwv-dalembert for $x \ge ct$, and for $0 \le x \le ct$ by
$$ u(x, t) = \frac{g(ct + x) - g(ct - x)}{2} + \frac{1}{2c} \int_{ct - x}^{ct + x} h(y) \, dy . $$ {#eq:pwv-reflected}
2. Let $L > 0$, and let $g \in C^2([0, L])$ and $h \in C^1([0, L])$. The same problem on $[0, L]$ with $u(0, t) = u(L, t) = 0$ has a solution of class $C^2$ on $[0, L] \times [0, \infty)$ if and only if $g$, $h$ and $g''$ are $0$ at both ends. Then there is exactly one. It is @eq:pwv-dalembert for the odd extensions of $g$ and $h$ with the period $2L$. It satisfies $u\big( x, t + \frac{2L}{c} \big) = u(x, t)$.
:::

::: proof
*The conditions are necessary.* Let $u$ be a solution of class $C^2$ up to the boundary. Since $u(0, t) = 0$ for all $t \ge 0$, also $u_t(0, t) = 0$ and $u_{tt}(0, t) = 0$. At $t = 0$ this gives $g(0) = 0$, $h(0) = 0$ and $c^2 g''(0) = c^2 u_{xx}(0, 0) = u_{tt}(0, 0) = 0$. The same holds at $L$.

*They are sufficient.* Let @eq:pwv-corner hold, and let $\tilde g$ and $\tilde h$ be the odd extensions. Since $g(0) = 0$, $\tilde g$ is continuous. Its derivative is the even extension of $g'$, which is continuous and differentiable from both sides at $0$ with the same value $\pm g''(0) = 0$. The second derivative is the odd extension of $g''$, which is continuous since $g''(0) = 0$. So $\tilde g \in C^2(\mathbb{R})$, and in the same way $\tilde h \in C^1(\mathbb{R})$. Let $u$ be the solution of @thm:pwv-dalembert for these data. Then $-u(-x, t)$ is a solution for the same data, and by uniqueness it equals $u(x, t)$. Hence $u(0, t) = 0$. For $0 \le x \le ct$ we have $\tilde g(x - ct) = -g(ct - x)$, and the integral of $\tilde h$ over $[x - ct, ct - x]$ is $0$. This is @eq:pwv-reflected.

*Uniqueness.* Let $u$ be a solution of class $C^2$ on $[0, \infty) \times [0, \infty)$, and extend it by $u(-x, t) = -u(x, t)$. As $u$, $u_t$, $u_{tt}$ and $u_{xx} = c^{-2}u_{tt}$ are $0$ at $x = 0$, their odd extensions are continuous. The derivatives $u_x$ and $u_{xt}$ have even extensions, which are continuous. So the extended function is of class $C^2$ on $\mathbb{R} \times [0, \infty)$, and it solves the equation with the data $\tilde g$ and $\tilde h$. By @thm:pwv-dalembert there is only one such function.

*The interval.* The extension is odd about $0$, and with the period $2L$ it is also odd about $L$. The three steps are the same, with both ends. When $t$ grows by $\frac{2L}{c}$, the values of $\tilde g$ do not change. The interval of integration grows by one period at each end, and the integral of the odd function $\tilde h$ over a period is $0$. So $u$ does not change.
:::

If the conditions fail, the formula still gives the generalized solution for data with $g(0) = 0$. The defect starts at the corner and travels into the string. For $c = 1$, $g(x) = x^2$ and $h = 0$ the formula gives $u = x^2 + t^2$ for $x \ge t$ and $u = 2xt$ for $x \le t$. These two functions have the same values and the same first derivatives on the line $x = t$. But $u_{xx}$ jumps there from $2$ to $0$.

In @fig:pwv-reflection a pulse runs to the fixed end and comes back upside down. On the whole line this is a meeting of two waves. The pulse leaves the half-line, and its mirror image with the opposite sign enters. When they meet, they cancel at $x = 0$ at each time.

::: figure fig:pwv-reflection {fig=n9-pwv-reflection width=0.9}
A pulse $u = \big( 1 - (x + t - 4)^2 \big)_+^3$ runs to the left with the speed $1$ and is reflected at the fixed end $x = 0$. The thin dashed curves for $x < 0$ show the mirror image.
:::

If the end can slide freely across the axis, no force acts there, and $u_x(0, t) = 0$. Then the even extension is the right one, and the pulse comes back with the same sign (@exr:pwv-free-end).

## A plucked string at eight times

::: example ex:pwv-plucked (A string with fixed ends)
Let $L = 1$ and $c = 1$. The string is pulled to the height $1$ at $x = \frac14$ and starts from rest, so $h = 0$ and
$$ g(x) = 4x \ \text{ for } 0 \le x \le \tfrac14 , \qquad g(x) = \tfrac43 (1 - x) \ \text{ for } \tfrac14 \le x \le 1 . $$
Then $u(x, t) = \frac12 \big( \tilde g(x + t) + \tilde g(x - t) \big)$ with the odd extension $\tilde g$ of the period $2$. For $x = \frac12$ and $t = 1$, for instance, $\tilde g(\frac32) = -g(\frac12) = -\frac23$ and $\tilde g(-\frac12) = -\frac23$. So $u = -\frac23$. Here are the heights at eight times.

| $t$ | $0$ | $\frac14$ | $\frac12$ | $\frac34$ | $1$ | $\frac54$ | $\frac32$ | $\frac74$ |
|---|---|---|---|---|---|---|---|---|
| $x = \frac14$ | $1$ | $\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $-\frac13$ | $\frac13$ |
| $x = \frac12$ | $\frac23$ | $\frac23$ | $0$ | $-\frac23$ | $-\frac23$ | $-\frac23$ | $0$ | $\frac23$ |
| $x = \frac34$ | $\frac13$ | $\frac13$ | $\frac13$ | $-\frac13$ | $-1$ | $-\frac13$ | $\frac13$ | $\frac13$ |

At $t = 2$ the string has its first shape again. At $t = 1$ it has this shape turned about its middle point, $u(x, 1) = -g(1 - x)$. The corner is now at $x = \frac34$, below the axis.
:::

The corner of $g$ splits into two corners of half the strength, which run apart with the speed $1$. Between them the slope is the mean of $4$ and $-\frac43$, which is $\frac43$. This is the straight middle piece in @fig:pwv-opening. When a corner reaches an end, it turns round.

The period $\frac{2L}{c}$ is the same for every shape and every strength of the pull. So the string has one pitch, and the shape $g$ decides only the color of the tone. Chapter 7 writes $u$ as a sum of the standing waves $\sin \frac{m\pi x}{L} \cos \frac{m\pi ct}{L}$ with $m = 1, 2, \dots$ and finds their strengths from $g$.

::: check chk:pwv-reflection
1. Which of the conditions @eq:pwv-corner does $g(x) = \sin x$, $h(x) = \cos x$ on $[0, \infty)$ break? Why can no solution of class $C^2$ exist?
2. In @ex:pwv-plucked find $u(\frac14, \frac18)$.
3. A string of length $L$ has $g = 0$. Find a time $t > 0$ at which $u(\cdot, t) = 0$ for every initial speed $h$.
:::
