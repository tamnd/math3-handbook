---
title: Cycles and basins
---

A periodic point of $f$ (@def:orb-periodic-point) is a $z_0$ with $f^n(z_0) = z_0$ for some $n \ge 1$, and its period is the least such $n$. Its orbit $z_0, z_1, \ldots, z_{n-1}$, with $z_j = f^j(z_0)$, is a cycle of period $n$. The chain rule gives the complex form of @prop:orb-cycle-derivative,
$$ \lambda = (f^n)'(z_0) = \prod_{j=0}^{n-1} f'(z_j) = 2^n z_0 z_1 \cdots z_{n-1} , $$ {#eq:jul-multiplier}
and the product is the same for each point of the cycle. The number $\lambda$ is the multiplier of the cycle. The cycle is attracting if $|\lambda| < 1$, superattracting if $\lambda = 0$, repelling if $|\lambda| > 1$ and indifferent if $|\lambda| = 1$. By @eq:jul-multiplier a cycle is superattracting exactly when the critical point $0$ lies on it.

## The local picture

The same estimates as on the line (@thm:orb-attracting, @prop:orb-repelling) hold in $\mathbb{C}$, with a polynomial in place of a Taylor expansion. Let $g = f^n$ and $g(z_0) = z_0$. Since $g(z) - z_0$ is a polynomial that vanishes at $z_0$ with derivative $\lambda$ there,
$$ g(z) - z_0 = \lambda (z - z_0) + (z - z_0)^2 q(z) $$ {#eq:jul-local}
for a polynomial $q$. Let $Q$ bound $|q|$ on the disc $|z - z_0| \le 1$, and take $0 < r \le 1$.

- If $|\lambda| < 1$, choose $k$ with $|\lambda| < k < 1$ and $r$ with $|\lambda| + rQ \le k$. For $|z - z_0| \le r$, @eq:jul-local gives $|g(z) - z_0| \le k|z - z_0|$, so the disc is mapped into itself and $g^m(z) \to z_0$ at the rate $k^m$.
- If $|\lambda| > 1$, choose $k$ with $1 < k < |\lambda|$ and $r$ with $|\lambda| - rQ \ge k$. Then $|g(z) - z_0| \ge k|z - z_0|$ for $|z - z_0| \le r$. Every $z \ne z_0$ in the disc leaves it under iteration of $g$, since the distance to $z_0$ grows by the factor $k$ at each step while it stays.

If $|\lambda| = 1$, @eq:jul-local decides nothing, and the behaviour depends on $q$. The simplest case is $c = 1/4$, with the fixed point $\frac12$ of multiplier $1$. On the real line, $y = \frac12 - x$ satisfies $y \mapsto y - y^2$. So the orbit of $0$ rises to $\frac12$, but slowly. The Go package gives $n(\frac12 - f^n(0)) = 0.6945$, $0.9396$, $0.9914$ and $0.9989$ for $n = 10, 100, 10^3, 10^4$, so the distance falls like $1/n$, not like $k^n$. For $c = -3/4$ the fixed point $-\frac12$ has the multiplier $-1$. With $z = -\frac12 + y$ the map is $y \mapsto -y + y^2$, and two steps give $y \mapsto y - 2y^3 + y^4$. So the orbit of $0$ flips from side to side and closes in even more slowly. The Go package gives $\sqrt{2n}\,|f^n(0) + \frac12| = 1.0052$, $1.0028$ and $1.0010$ for $n = 10^3, 10^4, 10^5$. Both slow approaches return in @pit:jul-slow.

The basin of attraction of an attracting cycle is the set of $z$ whose orbit tends to the cycle, that is $\min_j |f^m(z) - z_j| \to 0$ as $m \to \infty$.

The basin of a cycle is open. If $f^m(z)$ lies in the open disc of radius $r$ about $z_j$ on which $f^n$ contracts, then so does $f^m(w)$ for all $w$ near $z$, since $f^m$ is continuous. Orbits in the basin are bounded, so an open basin lies in $K_c$ and hence in $\operatorname{int} K_c$. In particular an attracting cycle never meets $J_c$.

The point $\infty$ also attracts. By @thm:jul-escape every orbit outside $K_c$ tends to $\infty$, so the basin of infinity is
$$ A(\infty) = \{ z : f^n(z) \to \infty \} = \mathbb{C} \setminus K_c . $$
It is open, and it contains everything outside $D_R$. A set and its complement have the same boundary, so
$$ J_c = \partial K_c = \partial A(\infty) . $$ {#eq:jul-boundary}
For $c = 0$ the basin of the superattracting fixed point $0$ is the open unit disc, $A(\infty)$ is the set $|z| > 1$, and their common boundary is the circle $J_0$. In general $J_c$ separates the orbits that escape from the bounded orbits. Every point of $J_c$ is a limit of points that escape, and of points whose orbits stay bounded forever.

## The basilica and the rabbit

For $c = -1$ the critical orbit is $0, -1, 0, -1, \ldots$, a cycle of period $2$ with $\lambda = 4 \cdot 0 \cdot (-1) = 0$. It is superattracting. The fixed points solve $z^2 - z - 1 = 0$. They are $(1 \mp \sqrt5)/2$, with the multipliers $1 \mp \sqrt5$, of moduli $1.2361$ and $3.2361$, so both repel. @fig:jul-basilica shows the filled Julia set, called the basilica. Its interior is a chain of open regions, and the orbits in each region tend to the cycle.

::: figure fig:jul-basilica {fig=n10-jul-basilica panels=1 width=0.9}
The basilica $K_{-1}$, the inside of the curve $|f^{40}(z)| = 2$. Dots: the superattracting cycle $0 \to -1 \to 0$. Hollow dots: the repelling fixed points $(1 \mp \sqrt5)/2$, which lie in $J_{-1}$.
:::

For period $3$ we ask that $f^3(0) = 0$. The orbit of $0$ is $c$, $c^2 + c$, $(c^2 + c)^2 + c$, and
$$ (c^2 + c)^2 + c = c\,(c^3 + 2c^2 + c + 1) . $$
The root $c = 0$ gives a fixed point. The cubic has one real root and two complex conjugate roots. The Go package finds them by Newton's method as $c = -0.1226 \pm 0.7449 i$ and $c = -1.7549$. The first two are the rabbits, and the third is the airplane, which @sec:jul-mandelbrot meets on the real line.

@fig:jul-rabbit shows the rabbit with $\operatorname{Im} c > 0$. The cycle $0 \to c \to c^2 + c \to 0$ is superattracting, and three open regions, the head and two ears, meet at the fixed point
$$ \alpha = \tfrac12 - \sqrt{\tfrac14 - c} = -0.276338 + 0.479728 i . $$
Its multiplier $2\alpha$ has modulus $1.107251$, so $\alpha$ repels, and its argument is $0.333176$ of a turn. Near $\alpha$ the map rotates by about a third of a turn while it expands a little, and it carries each of the three regions to the next. The other fixed point $\beta = \frac12 + \sqrt{\frac14 - c}$ has a multiplier of modulus $2.727033$.

::: figure fig:jul-rabbit {fig=n10-jul-rabbit panels=1 width=0.9}
The Douady rabbit, $K_c$ for $c = -0.1226 + 0.7449 i$, where $f^3(0) = 0$. Dots: the superattracting cycle. Hollow dots: the repelling fixed points $\alpha$, where the three parts meet, and $\beta$, at the end of the right ear. The orbit of $0.2 - 0.1 i$ goes round the cycle and closes in on it.
:::

In both pictures the critical point lies on the attracting cycle. If $c$ moves a little, the cycle survives but is no longer superattracting. For $c = -11/10$ the points of period $2$ are the roots of $z^2 + z + c + 1 = z^2 + z - \frac1{10}$, as @sec:jul-mandelbrot shows. Their product is $-\frac1{10}$, so the multiplier is $4 \cdot (-\frac1{10}) = -\frac25$. The cycle attracts, and $0$ is no longer on it, but the orbit of $0$ still tends to it. This is no accident.

::: remark rem:jul-one-cycle (Fatou)
If $f_c$ has an attracting cycle, then the orbit of $0$ tends to it. Hence $f_c$ has at most one attracting cycle, since the orbit of $0$ cannot tend to two. Fatou proved this, and the last section of the chapter gives his proof [@fatou1919]. It is the complex form of @cor:logi-one-cycle, but its proof uses complex analysis in place of the Schwarzian derivative.
:::

The orbit of one point decides the fate of all. If $f^n(0) \to \infty$, then $f_c$ has no attracting cycle. If the orbit of $0$ tends to a cycle, then that cycle is the one attracting cycle. For $c = -1$ we can see it directly: the orbit of $0.3 + 0.3i$ in the basilica closes in on the cycle $0, -1$, and the program of @fig:jul-basilica checks this.

::: check chk:jul-basins
1. Find the multiplier of the fixed point $0$ of $z \mapsto z^2$ and of the cycle $0, -1$ for $c = -1$.
2. Show that the fixed points of $f_c$ have multipliers $\lambda_1, \lambda_2$ with $\lambda_1 + \lambda_2 = 2$.
3. Why is a repelling fixed point never in the basin of an attracting cycle?
:::
