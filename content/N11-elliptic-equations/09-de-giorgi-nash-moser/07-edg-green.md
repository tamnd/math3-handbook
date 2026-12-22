---
title: "The Green's function of a rough operator"
---

## A point charge in a rough medium

Hölder continuity compares two values of a solution. Here is a result of the same kind for a point source. The matrix $A$ is symmetric in this section, and $n \ge 3$. We state the results and do not prove them. No later chapter uses them.

::: example ex:edg-green-constant (A constant matrix)
Let $A$ be a constant, symmetric and positive definite matrix. The substitution $x = A^{1/2} y$ turns $\operatorname{div}(A \nabla u)$ into the Laplacian in $y$. So the fundamental solution of $-\operatorname{div}(A \nabla)$ on $\mathbb{R}^n$ is
$$ \Phi_A(x) = \frac{1}{n (n - 2) \, \omega_n \sqrt{\det A}} \, \big( A^{-1} x \cdot x \big)^{\frac{2 - n}{2}} . $$ {#eq:edg-constant-green}
Its level surfaces are ellipsoids. If $a_0 |\xi|^2 \le A \xi \cdot \xi \le a_1 |\xi|^2$, then $\frac{|x|^2}{a_1} \le A^{-1} x \cdot x \le \frac{|x|^2}{a_0}$. So $\Phi_A$ lies between two multiples of $|x|^{2-n}$, and the factors depend only on $n$, $a_0$ and $a_1$.
:::

For a matrix that changes from point to point there is no formula. But the two bounds survive.

::: remark rem:edg-green (Bounds for the Green's function)
Let $U$ be bounded and connected. There is one function $G_A(x, y) > 0$ for $x \ne y$ in $U$ such that for each bounded $f$ the weak solution $u \in H_0^1(U)$ of $-\operatorname{div}(A \nabla u) = f$ is $u(x) = \int_U G_A(x, y) f(y) \, dy$. It is symmetric, and for $x \ne y$ in $U$
$$ c \, |x - y|^{2 - n} \le G_A(x, y) \le C \, |x - y|^{2 - n} , \qquad \text{the left inequality if } |x - y| \le \tfrac12 \operatorname{dist}(y, \partial U) . $$ {#eq:edg-green}
The constants $c, C > 0$ depend only on $n$, $a_0$ and $a_1$. Littman, Stampacchia and Weinberger proved bounds of this kind in 1963 [@littman1963]. In the form @eq:edg-green they are in the paper of Grüter and Widman [@gruterwidman1982].
:::

The Hölder exponent of $u$ depends on $A$, and it can be tiny. The exponent $2 - n$ of the singularity does not depend on $A$ at all. Here is the reason. The flux of a unit charge through each small sphere around $y$ is $1$, and Harnack's inequality makes $G_A(\cdot, y)$ constant up to a bounded factor on each sphere $\{ |x - y| = r \}$. If its size there is $s(r)$, then the energy between the radii $r$ and $2r$ is about $r^{n-2} s(r)^2$. The same energy is the drop of $G_A$ times the flux, so it is about $s(r)$. The two agree if $s(r)$ is about $r^{2-n}$.

## The same regular points

A boundary point $x_0 \in \partial U$ is *regular* for $-\operatorname{div}(A \nabla)$ if the solution takes the value $g(x_0)$ at $x_0$ for each continuous $g$. By Wiener's criterion (@rem:pgn-wiener) the regular points for $\Delta$ are determined by the capacities of the sets $E_j = \{ y \notin U : |y - x_0| \le 2^{-j} \}$. For a compact set $E$ let
$$ \operatorname{cap}_A(E) = \inf \int_{\mathbb{R}^n} A \nabla v \cdot \nabla v \, dx , $$
where $v$ runs through the functions in $C_c^\infty(\mathbb{R}^n)$ with $v \ge 1$ on $E$. For $A = I$ this is the capacity of N9 in the form of an energy, and
$$ a_0 \operatorname{cap}(E) \le \operatorname{cap}_A(E) \le a_1 \operatorname{cap}(E) . $$ {#eq:edg-capacity}
So Wiener's series for $\operatorname{cap}_A$ and for $\operatorname{cap}$ converge or diverge together. Another theorem in [@littman1963] says that Wiener's criterion holds for $-\operatorname{div}(A \nabla)$ too. So *a point is regular for $-\operatorname{div}(A \nabla)$ if and only if it is regular for $\Delta$*. If a room of a certain shape has no cold spot with one material, it has none with any mixture of materials.

A thick complement is much more than Wiener needs. If $|E_j| \ge \theta \, 2^{-jn}$, then @thm:esm-sobolev for the functions $v$ gives $\operatorname{cap}(E_j) \ge c \, |E_j|^{(n-2)/n} \ge c' \, 2^{-j(n-2)}$, and each term of the series is at least $c'$.

## Nash's way

Nash found the theorem on Hölder continuity by a different way, through the heat equation $\partial_t u = \operatorname{div}(A \nabla u)$. Let $u$ be its solution on $\mathbb{R}^n$ whose heat starts at one point: $u \ge 0$ and $\int u \, dx = 1$ for all $t > 0$. Let $E(t) = \int u^2 \, dx$. Then
$$ E'(t) = -2 \int A \nabla u \cdot \nabla u \, dx \le -2 a_0 \lVert \nabla u \rVert^2 . $$
Nash's inequality $\lVert v \rVert^{2 + 4/n} \le C \lVert \nabla v \rVert^2 \, \lVert v \rVert_{L^1}^{4/n}$ turns this into $E' \le -c E^{1 + 2/n}$. So $E(t) \le C t^{-n/2}$. This is the decay of the heat kernel, for each measurable $A$. @exr:edg-nash proves these steps. The hard part of Nash's paper is a lower bound: the heat does not stay in a thin set. From this bound he derived that $u$ is Hölder continuous.

Aronson completed the picture in 1967 [@aronson1967]. Let $p_t(x, y)$ be the temperature at $x$ at the time $t$, if a unit of heat starts at $y$. Then
$$ c \, t^{-n/2} e^{-|x - y|^2 / (ct)} \le p_t(x, y) \le C \, t^{-n/2} e^{-|x - y|^2 / (Ct)} . $$ {#eq:edg-aronson}
So heat spreads through each rough medium as through a uniform one, up to constants. The potential of a charge that stays is the sum over all times of the heat that a point source gives. For each $b > 0$
$$ \int_0^\infty t^{-n/2} e^{-b r^2 / t} \, dt = b^{1 - n/2} \, \Gamma \big( \tfrac n2 - 1 \big) \, r^{2 - n} , $$ {#eq:edg-time-integral}
which one sees with $s = b r^2 / t$. So @eq:edg-aronson gives the two bounds $r^{2-n}$ of @eq:edg-green on the whole space.

::: check chk:edg-green
1. In @eq:edg-constant-green let $A = 4I$ and $n = 3$. Compare $\Phi_A$ with $\Phi$.
2. Why does the left inequality in @eq:edg-green need a condition on $y$?
3. Which power of $t$ does $E' = -c E^{1 + 2/n}$ give for large $t$, if $n = 3$?
4. Does @eq:edg-capacity show that the tip of Lebesgue's spine is irregular for each $A$?
:::
