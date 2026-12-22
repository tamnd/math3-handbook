---
title: Poincaré's inequalities
---

A function with a small gradient should be almost constant. How far is it from a constant, and which constant? For functions with zero boundary values the constant is $0$, and @prop:psv-poincare of N9 gives $\lVert u \rVert_{L^2} \le \frac d\pi \lVert \nabla u \rVert_{L^2}$. Without boundary values the mean is the natural candidate.

## Mean zero

::: theorem thm:esm-poincare-wirtinger (Poincaré-Wirtinger inequality)
Let $U$ be a connected Lipschitz domain and $1 \le p < \infty$. There is a constant $C$ that depends only on $U$ and $p$, such that for all $u \in W^{1,p}(U)$ the **Poincaré-Wirtinger inequality** holds:
$$ \lVert u - u_U \rVert_{L^p(U)} \le C \, \lVert \nabla u \rVert_{L^p(U)} . $$ {#eq:esm-poincare-wirtinger}
:::

::: proof
The plan: a sequence that violates the inequality would converge to a constant function with mean $0$ and norm $1$.

Suppose that there is no such $C$. Then for each $j$ there is a $u_j$ with $\lVert u_j - (u_j)_U \rVert_{L^p} > j \lVert \nabla u_j \rVert_{L^p}$. Subtract the mean and divide by the norm on the left side. The new functions $v_j$ satisfy
$$ (v_j)_U = 0 , \qquad \lVert v_j \rVert_{L^p(U)} = 1 , \qquad \lVert \nabla v_j \rVert_{L^p(U)} < \frac1j . $$
They are bounded in $W^{1,p}(U)$. By @thm:esm-rellich-kondrachov a subsequence converges in $L^p(U)$ to a function $v$, with $v_U = 0$ and $\lVert v \rVert_{L^p} = 1$. For a test function $\varphi$ we have $\int_U v \, \partial_i \varphi \, dx = \lim_j \int_U v_j \, \partial_i \varphi \, dx = - \lim_j \int_U \partial_i v_j \, \varphi \, dx = 0$. So $\nabla v = 0$ in the weak sense. Since $U$ is connected, $v$ is constant (@prop:esb-constant). Its mean is $0$, so $v = 0$, but $\lVert v \rVert_{L^p} = 1$.
:::

Both hypotheses are needed in this proof. If $U$ is the union of two separate balls, then the function that is $1$ on one ball and $-1$ on the other has the gradient $0$ and is not constant. And without an extension operator the compactness can fail.

::: example ex:esm-wirtinger (The best constant on an interval)
Let $U = (0, \pi)$ and $p = 2$. For $u \in C^1([0, \pi])$ let $f(\theta) = u(|\theta|) - u_U$ for $|\theta| \le \pi$. This function is continuous on the circle, piecewise $C^1$, and has the mean $0$. Wirtinger's inequality (@thm:fwrk-wirtinger) says $\int_{-\pi}^\pi f^2 \le \int_{-\pi}^\pi f'^2$. Both integrals are twice the integrals over $(0, \pi)$, so
$$ \int_0^\pi (u - u_U)^2 \, dx \le \int_0^\pi u'^2 \, dx , $$ {#eq:esm-wirtinger}
and by density this holds for all $u \in H^1(0, \pi)$. For $u = \cos x$ both sides are $\frac\pi2$. So the best constant is $C = 1$.
:::

For $p = 2$ the best constant has a meaning. The number $C^{-2}$ is the infimum of $\int_U |\nabla u|^2 / \int_U u^2$ over the functions with mean $0$. Chapter 8 shows that this infimum is the second eigenvalue of $-\Delta$ with the boundary condition $\frac{\partial u}{\partial \nu} = 0$, where the first eigenvalue is $0$. On $(0, \pi)$ it is $1$, with the eigenfunction $\cos x$.

## The constant sees the shape

The proof by contradiction shows that $C$ is finite. It does not say how large it is, and @fig:esm-dumbbell shows that it can be large on a harmless domain.

::: figure fig:esm-dumbbell {fig=n11-esm-dumbbell width=0.95}
Two unit squares joined by a corridor of length $1$ and width $w = \frac18$. (a) The function $u$ is $-1$ in the left room, $1$ in the right room, and linear in the corridor. (b) The graph of $u$ along the middle line. Here $\int |\nabla u|^2 = 4w = 0.5$ and $\int u^2 = 2 + \frac w3 = 2.0417$, so the quotient is $0.245$ and $C \ge 2.02$.
:::

::: example ex:esm-dumbbell (Two rooms and a corridor)
Let $U_w$ be the domain of the figure with a corridor of width $w$. The function $u$ has mean $0$ by symmetry. In the corridor its slope is $2$, so $\int |\nabla u|^2 = 4w$. There $\int u^2 = w \int_0^1 (2t - 1)^2 \, dt = \frac w3$. So
$$ C^2 \ge \frac{2 + w/3}{4 w} > \frac{1}{2w} . $$ {#eq:esm-dumbbell}
The constant tends to $\infty$ for $w \to 0$, although the diameter and the area of $U_w$ stay bounded. Heat needs a long time to pass from one room to the other.
:::

So a constant that depends only on the diameter is not possible for all domains. On convex sets it is: @exr:esm-convex finds $C = 2^{n/p} d$. For $p = 2$ the best constant that depends only on $d$ is $\frac d\pi$ [@payneweinberger1960; @bebendorf2003]. On balls we know how $C$ depends on the radius, and we can even raise the exponent on the left side.

::: corollary cor:esm-sobolev-poincare (Sobolev-Poincaré inequality on balls)
Let $1 \le p < n$. There is a constant $C$ that depends only on $n$ and $p$, such that for each ball $B = B_r(x_0)$ and all $u \in W^{1,p}(B)$
$$ \lVert u - u_B \rVert_{L^{p^*}(B)} \le C \, \lVert \nabla u \rVert_{L^p(B)} . $$ {#eq:esm-sobolev-poincare}
For $1 \le p < \infty$ there is also a $C$ that depends only on $n$ and $p$ with $\lVert u - u_B \rVert_{L^p(B)} \le C r \, \lVert \nabla u \rVert_{L^p(B)}$.
:::

::: proof
First let $B = B_1$. By @thm:esm-embedding and @thm:esm-poincare-wirtinger
$$ \lVert u - u_B \rVert_{L^{p^*}(B)} \le C \big( \lVert u - u_B \rVert_{L^p(B)} + \lVert \nabla u \rVert_{L^p(B)} \big) \le C \lVert \nabla u \rVert_{L^p(B)} . $$
For $B = B_r(x_0)$ use this for $v(y) = u(x_0 + ry)$ on $B_1$. As in @eq:esm-scaling, the left side has the factor $r^{-n/p^*}$ and the right side the factor $r^{1 - n/p}$. The two are equal. In the second inequality the factors are $r^{-n/p}$ and $r^{1 - n/p}$, and this leaves $r$.
:::

The first constant does not depend on $r$. So Chapter 9 can use the inequality on small balls and compare the results at all scales.

## Zero on a large set

::: proposition prop:esm-zero-set (Functions that vanish on a large set)
Let $U$ be a connected Lipschitz domain, let $1 \le p < \infty$, and let $C$ be the constant in @eq:esm-poincare-wirtinger. If $u \in W^{1,p}(U)$ is $0$ almost everywhere on a measurable set $Z \subset U$ with $|Z| > 0$, then
$$ \lVert u \rVert_{L^p(U)} \le C \Big( 1 + \Big( \frac{|U|}{|Z|} \Big)^{1/p} \Big) \, \lVert \nabla u \rVert_{L^p(U)} . $$ {#eq:esm-zero-set}
:::

The proof is @exr:esm-zero-set. The idea: on $Z$ we know that $|u - u_U| = |u_U|$. So the mean cannot be large if $u - u_U$ is small in $L^p$. Truncations such as $(u - k)_+$ vanish on large sets, and Chapter 9 uses this for solutions of equations with rough coefficients.

::: check chk:esm-poincare
What is the best constant for $p = 2$ on $(0, L)$? Which hypothesis of @thm:esm-poincare-wirtinger is violated on $(0, 1) \cup (2, 3)$?
:::
