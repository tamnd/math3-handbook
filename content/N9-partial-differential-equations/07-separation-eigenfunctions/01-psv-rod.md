---
title: The rod and the string
---

## Products

Take a rod $0 < x < L$ with both ends at the temperature $0$. Is there a solution of $u_t = u_{xx}$ that keeps its shape and changes only its size? Put $u(x, t) = X(x) T(t)$, with $X$ and $T$ not zero. Then $X T' = X'' T$, and where $u \ne 0$ we can divide:
$$ \frac{T'(t)}{T(t)} = \frac{X''(x)}{X(x)} = -\lambda . $$ {#eq:psv-separated}
The left side does not depend on $x$ and the right side does not depend on $t$, so both are one constant, which we call $-\lambda$. One partial differential equation has become two ordinary ones, $-X'' = \lambda X$ and $T' = -\lambda T$. The ends ask for $X(0) = X(L) = 0$. By @prop:bvp-dirichlet-eigen this forces
$$ \lambda = \Big( \frac{k\pi}{L} \Big)^2 , \qquad X(x) = \sin \frac{k\pi x}{L} , \qquad k = 1, 2, 3, \dots , $$ {#eq:psv-rod-modes}
up to a constant factor, and $T = e^{-\lambda t}$.

::: definition def:psv-separation (Separation of variables) {lean="none: an informal description of a method, not a definition to state"}
The method of **separation of variables** for a linear equation with homogeneous boundary conditions has two parts. First find all solutions that are products of functions of fewer variables. Then write a general solution as a sum, finite or infinite, of these products.
:::

The other two model equations of @sec:pcl-models separate in the same way, with the same functions $X$.

- For the string, $u_{tt} = c^2 u_{xx}$ gives $T'' = -c^2 \lambda T$, so $T = a \cos \omega t + b \sin \omega t$ with $\omega = \frac{ck\pi}{L}$.
- For the plate, $u_{xx} + u_{yy} = 0$ with $u = X(x) Y(y)$ gives $Y'' = \lambda Y$, so $Y = a \cosh \frac{k\pi y}{L} + b \sinh \frac{k\pi y}{L}$.

Finite sums of products are easy to check. The work of this chapter is in the second part of the method: which data are sums of products, and does the infinite sum solve the problem?

## Heat in a rod

Let $g$ be continuous on $[0, L]$ with $g(0) = g(L) = 0$. We look for $u$ with
$$ u_t = u_{xx} \ \ (0 < x < L, \ t > 0) , \qquad u(0, t) = u(L, t) = 0 , \qquad u(x, 0) = g(x) . $$ {#eq:psv-rod}
The sine coefficients of $g$ and the series of products are
$$ b_k = \frac2L \int_0^L g(x) \sin \frac{k\pi x}{L} \, dx , \qquad u(x, t) = \sum_{k=1}^\infty b_k \, e^{-(k\pi/L)^2 t} \sin \frac{k\pi x}{L} \quad (t > 0) . $$ {#eq:psv-rod-series}
There is a difficulty at $t = 0$. The series $\sum_k b_k \sin \frac{k\pi x}{L}$ of a continuous function need not converge at every point. So we cannot put $t = 0$ in the formula. The maximum principle helps.

::: theorem thm:psv-rod (Heat in a rod) {lean="none: Mathlib has no solution of the heat equation on an interval by a Fourier sine series with differentiation term by term"}
Let $g$ be continuous on $[0, L]$ with $g(0) = g(L) = 0$, and let $u$ be given by @eq:psv-rod-series for $t > 0$ and by $u(x, 0) = g(x)$.

1. The function $u$ has continuous derivatives of all orders on $[0, L] \times (0, \infty)$. They may be taken term by term, and $u_t = u_{xx}$. Also $u = 0$ for $x = 0$ and $x = L$.
2. The function $u$ is continuous on $[0, L] \times [0, \infty)$.
3. Let $T > 0$. In the class of functions that are continuous on $[0, L] \times [0, T]$ with $u_t$, $u_x$, $u_{xx}$ continuous on $(0, L) \times (0, T]$, the problem @eq:psv-rod has only this solution. If $u_1$ and $u_2$ belong to the data $g_1$ and $g_2$, then $\max |u_1 - u_2| = \max |g_1 - g_2|$.
:::

::: proof
The plan: differentiate term by term for $t > 0$. For the continuity at $t = 0$ approximate $g$ by finite sums of sines, for which nothing is in doubt, and carry the approximation to later times by the maximum principle.

*Part 1.* We have $|b_k| \le 2M$ with $M = \max |g|$. Let $t \ge \tau > 0$. Each derivative of the term number $k$ is at most $2M (k\pi/L)^m e^{-(k\pi/L)^2 \tau}$ for some $m$, and the sum of these numbers over $k$ is finite. So the series and all its derived series converge uniformly on $[0, L] \times [\tau, \infty)$, and termwise differentiation is allowed. Each term solves the equation and is $0$ at both ends.

*Part 2, approximation.* Extend $g$ to an odd function on $[-L, L]$ and then to a function $G$ on $\mathbb{R}$ with the period $2L$. Since $g(0) = g(L) = 0$, $G$ is continuous. By Fejér's theorem (@thm:fejr-fejer, on the circle of length $2L$) the Fejér means of $G$ converge to $G$ uniformly. The function $G$ is odd, so its Fourier series has only sines, with the coefficients $b_k$. Its Fejér means are
$$ g_N(x) = \sum_{k=1}^{N} \Big( 1 - \frac{k}{N+1} \Big) b_k \sin \frac{k\pi x}{L} . $$ {#eq:psv-fejer}
The finite sum $v_N(x, t) = \sum_{k \le N} \big( 1 - \frac{k}{N+1} \big) b_k \, e^{-(k\pi/L)^2 t} \sin \frac{k\pi x}{L}$ is smooth on $\mathbb{R}^2$. It solves the heat equation with the values $0$ at the ends and the start $g_N$.

*Part 2, passage to later times.* For each $T > 0$ the maximum principle (@thm:pht-maximum) for $v_N - v_M$ and $v_M - v_N$ gives
$$ \max_{[0, L] \times [0, T]} |v_N - v_M| \le \max_{[0, L]} |g_N - g_M| . $$
The right side tends to $0$ as $N, M \to \infty$. So $v_N$ converges uniformly on $[0, L] \times [0, T]$, and the limit $v$ is continuous, with $v(x, 0) = \lim g_N(x) = g(x)$. Fix $t > 0$ and $x$. The term number $k$ of $v_N(x, t)$ tends to the term number $k$ of @eq:psv-rod-series as $N \to \infty$, and it is at most $2M e^{-(k\pi/L)^2 t}$ for all $N$. The sum of these bounds is finite, so the limit may be taken term by term, and $v(x, t) = u(x, t)$. Hence $u = v$ is continuous.

*Part 3.* This is @cor:pht-uniqueness-bounded for $U = (0, L)$, applied to $u_1$ and $u_2$. The maximum on the left is at least the one on the right, since $t = 0$ is included.
:::

::: example ex:psv-ice (A rod with both ends in ice)
Let $L = 1$ and $g(x) = 4x(1 - x)$, so that the largest temperature at the start is $1$. Two integrations by parts give $b_k = \frac{32}{(k\pi)^3}$ for odd $k$ and $b_k = 0$ for even $k$. The temperature in the middle is
$$ u\big( \tfrac12, t \big) = \frac{32}{\pi^3} \Big( e^{-\pi^2 t} - \frac{1}{27} e^{-9\pi^2 t} + \frac{1}{125} e^{-25\pi^2 t} - \cdots \Big) . $$
At $t = 0.1$ the first term is $0.38465$ and the second is about $-5 \cdot 10^{-6}$. So the first term is all that counts, and the middle has cooled to $0.01$ when $e^{-\pi^2 t} = 0.01 \cdot \frac{\pi^3}{32}$, that is at $t = 0.470$. In @ex:pht-rod the maximum principle gave the safe bound $t \ge 2.01$ without a series. For an iron rod of length $1$ m with the diffusivity $2.3 \cdot 10^{-5}$ m²/s, the time $0.470$ means $0.470 / (2.3 \cdot 10^{-5}) = 20400$ seconds, or $5.7$ hours.
:::

## The string

A string of length $L$ is fixed at both ends. It starts with the displacement $g$ and the speed $h$:
$$ u_{tt} = c^2 u_{xx} , \qquad u(0, t) = u(L, t) = 0 , \qquad u(x, 0) = g(x) , \quad u_t(x, 0) = h(x) . $$ {#eq:psv-string}
Here no factor makes the terms small for large $k$, so the smoothness must come from the data.

::: proposition prop:psv-string (The string with smooth data) {lean="none: Mathlib has no solution of the wave equation on an interval by a Fourier sine series with differentiation term by term"}
Let $g$ be of class $C^2$ and $h$ of class $C^1$ on $[0, L]$, with the corner conditions $g = g'' = h = 0$ at $x = 0$ and $x = L$. Let $a_k$ and $b_k$ be the sine coefficients of $g$ and $h$, and $\omega_k = \frac{ck\pi}{L}$. Then
$$ u(x, t) = \sum_{k=1}^\infty \Big( a_k \cos \omega_k t + \frac{b_k}{\omega_k} \sin \omega_k t \Big) \sin \frac{k\pi x}{L} $$ {#eq:psv-string-series}
converges absolutely and uniformly on $[0, L] \times \mathbb{R}$, is of class $C^2$ there, and solves @eq:psv-string.
:::

::: proof
Let $G$ and $H$ be the odd extensions of $g$ and $h$ with the period $2L$. By the corner conditions, $G$ is of class $C^2$ and $H$ is of class $C^1$ on $\mathbb{R}$. Integration by parts, twice for $g$ and once for $h$, shows that $k^2 a_k$ and $k b_k$ are bounded. So $\sum |a_k|$ and $\sum \frac{|b_k|}{\omega_k}$ are finite, and @eq:psv-string-series converges absolutely and uniformly.

A Fourier series that converges uniformly has as its sum the continuous function that it belongs to. So $G(x) = \sum a_k \sin \frac{k\pi x}{L}$ on $\mathbb{R}$. Let $P$ be the primitive of $H$ whose mean over a period is $0$. It is periodic because $H$ is odd, and $P(x) = -\sum b_k \frac{L}{k\pi} \cos \frac{k\pi x}{L}$. Now use $2 \sin A \cos B = \sin(A + B) + \sin(A - B)$ and $2 \sin A \sin B = \cos(A - B) - \cos(A + B)$ in each term:
$$ u(x, t) = \frac{G(x + ct) + G(x - ct)}{2} + \frac{P(x + ct) - P(x - ct)}{2c} . $$ {#eq:psv-dalembert}
The right side is of class $C^2$. Two derivatives in $t$ give $c^2$ times two derivatives in $x$. At $t = 0$ it is $G$, and its derivative in $t$ is $P' = H$. Each term of the series is $0$ at the ends.
:::

The corner conditions cannot be left out. A $C^2$ solution has $u_{tt} = 0$ at the ends, so $c^2 g'' = 0$ there. The formula @eq:psv-dalembert is d'Alembert's: the string is a sum of two waves that run to the right and to the left and come back from the ends. Every term has the frequency $\frac{\omega_k}{2\pi} = k \cdot \frac{c}{2L}$, a multiple of the lowest one. So all motions of the string have the common period $\frac{2L}{c}$, and we hear a tone with a clear pitch.

## Other ends, other rods

At an insulated end no heat flows, so $u_x = 0$. For two insulated ends the functions are $\cos \frac{k\pi x}{L}$ with $k \ge 0$ (@prop:bvp-dirichlet-eigen), and @exr:psv-insulated solves this case. For a rod whose material changes from point to point the equation is $w u_t = (p u_x)_x - q u$. Products lead to a regular Sturm-Liouville problem
$$ -(p X')' + q X = \lambda w X $$
with conditions at both ends. By @thm:strm-expansion its eigenfunctions $\varphi_k$ expand each $C^2$ function $g$ that meets these conditions, with absolute and uniform convergence, and $u = \sum c_k e^{-\lambda_k t} \varphi_k(x)$.

::: check chk:psv-rod
1. Find all products that solve $u_t = u_{xx} - u$ on $0 < x < \pi$ with $u = 0$ at both ends.
2. A rod of length $L$ needs a time $\tau$ to cool in the middle from $1$ to $0.01$. How long does a rod of the length $2L$ need, for the start of the same shape?
3. Where does the proof of @thm:psv-rod use that $g(0) = g(L) = 0$?
4. Does the series @eq:psv-string-series give a $C^2$ solution for $g(x) = x(L - x)$ and $h = 0$?
:::
