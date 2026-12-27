---
title: Integrals and Poisson's theorem
---

A first integral is a function that is constant along every solution. The bracket finds the integrals by algebra.

## The rate of change

::: proposition prop:cano-first-integral (Rate of change along a flow) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $H$ and $f$ be smooth functions on $\mathbb{R} \times N$, that is, functions of $(t, z)$. Along each solution $z(t)$ of Hamilton's equations for $H$,
$$ \frac{d}{dt}f(t, z(t)) = \Bigl( \frac{\partial f}{\partial t} + \{f, H\} \Bigr)(t, z(t)) . $$ {#eq:cano-rate}
Here the bracket is taken at a fixed time. So $f$ is constant along all solutions if and only if $\partial f/\partial t + \{f, H\} = 0$. If $f$ and $H$ do not depend on $t$, then $f$ is a [[first-integral|first integral]] of $X_H$ if and only if $\{f, H\} = 0$.
:::

::: proof
The chain rule gives $\partial f/\partial t + df(X_H)$, and $df(X_H) = \{f, H\}$ by @eq:cano-bracket-derivative. Through every $(t, z)$ there is a solution, defined at least for a short time. So the derivative is $0$ along all solutions exactly when the right side is $0$ at every point.
:::

The condition $\{f, H\} = 0$ is symmetric. If $f$ is an integral for $H$, then $H$ is an integral for $f$: the flow of $X_f$ keeps the energy. This is another form of the link between symmetries and integrals of @thm:symn-noether.

::: theorem thm:cano-poisson-theorem (Poisson's theorem) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $f$ and $g$ be constant along all solutions for $H$, where $f$, $g$ and $H$ may depend on $t$. Then $\{f, g\}$ is constant along all solutions.
:::

::: proof
By @prop:cano-first-integral, $\partial f/\partial t = -\{f, H\}$ and $\partial g/\partial t = -\{g, H\}$. The derivative in $t$ commutes with those in @eq:cano-bracket-coordinates. In canonical coordinates, with @eq:cano-jacobi-derivation in the last step,
$$ \frac{\partial}{\partial t}\{f, g\} = \Bigl\{ \frac{\partial f}{\partial t}, g \Bigr\} + \Bigl\{ f, \frac{\partial g}{\partial t} \Bigr\} = -\{\{f, H\}, g\} - \{f, \{g, H\}\} = -\{\{f, g\}, H\} . $$
So $\{f, g\}$ satisfies the condition of @prop:cano-first-integral. On a manifold without given canonical coordinates, note that $X_{\partial f/\partial t} = \partial X_f/\partial t$, since $\omega$ does not depend on $t$. So the first step holds there too.
:::

This is **Poisson's theorem**. It does not promise that $\{f, g\}$ is new. For a free particle $H = \frac1{2m}p^2$ the functions $p$ and $f = q - tp/m$ are constant along the solutions. Their bracket is $\{f, p\} = 1$. In other cases the bracket is $0$ or a function of $f$ and $g$. The best case is the next one.

## Angular momentum

Let $N = \mathbb{R}^3 \times \mathbb{R}^3$ with $\omega = \sum dq^i \wedge dp_i$, and write $\mathbf{q}$ and $\mathbf{p}$ for the two vectors. The angular momentum is $\mathbf{M} = \mathbf{q} \times \mathbf{p}$, with the components $M_1 = q^2p_3 - q^3p_2$ and so on in cyclic order. Let $\varepsilon_{ijk}$ be $1$ or $-1$ if $(i, j, k)$ is an even or odd permutation of $(1, 2, 3)$, and $0$ otherwise.

::: proposition prop:cano-angular-brackets (Brackets with the angular momentum)
For $i, j \in \{1, 2, 3\}$,
$$ \{M_i, q^j\} = \sum_k \varepsilon_{ijk}\,q^k , \qquad \{M_i, p_j\} = \sum_k \varepsilon_{ijk}\,p_k , \qquad \{M_i, M_j\} = \sum_k \varepsilon_{ijk}\,M_k . $$ {#eq:cano-angular}
If $f$ is a smooth function of $\lvert\mathbf{q}\rvert^2$, $\lvert\mathbf{p}\rvert^2$ and $\mathbf{q} \cdot \mathbf{p}$, then $\{M_i, f\} = 0$ for $i = 1, 2, 3$. In particular $\{M_i, \lvert\mathbf{M}\rvert^2\} = 0$.
:::

::: lean prop:cano-angular-brackets
:::

You prove this in @exr:cano-angular. Written out, $\{M_1, M_2\} = M_3$, $\{M_2, M_3\} = M_1$ and $\{M_3, M_1\} = M_2$.

::: example ex:cano-angular-point (The brackets at a point)
We compute $\{M_1, M_2\}$ with @eq:cano-bracket-coordinates. We have $M_1 = q^2p_3 - q^3p_2$ and $M_2 = q^3p_1 - q^1p_3$. The only pair of variables that both contain is $q^3$ and $p_3$, so
$$ \{M_1, M_2\} = \frac{\partial M_1}{\partial q^3}\frac{\partial M_2}{\partial p_3} - \frac{\partial M_1}{\partial p_3}\frac{\partial M_2}{\partial q^3} = (-p_2)(-q^1) - q^2p_1 = M_3 . $$
At $\mathbf{q} = (1, 2, 0)$ and $\mathbf{p} = (0, 1, 3)$ we get $\mathbf{M} = (6, -3, 1)$, so $\{M_1, M_2\} = 1$ there. At this point the flow of $M_1$ changes $M_2$ at the rate $X_{M_1}M_2 = \{M_2, M_1\} = -1$.
:::

@fig:cano-angular shows the meaning. Along the flow of $M_3$ the vector $\mathbf{M}$ has the rate $\{\mathbf{M}, M_3\} = (-M_2, M_1, 0) = \mathbf{e}_3 \times \mathbf{M}$. So this flow turns $\mathbf{M}$ about the third axis, and $\lvert\mathbf{M}\rvert$ does not change.

::: figure fig:cano-angular {fig=c8-cano-angular width=0.95}
(a) The brackets of the components of $\mathbf{M}$. The bracket of two components along an arrow is the third one, and against the arrow it is minus the third one. (b) The sphere $\lvert\mathbf{M}\rvert^2 = 46$ with the vector $\mathbf{M} = (6, -3, 1)$. The flow of $M_3$ moves $\mathbf{M}$ along the circle, in the direction $\mathbf{e}_3 \times \mathbf{M} = (3, 6, 0)$.
:::

By Poisson's theorem there is no system in space for which exactly two components of $\mathbf{M}$ are integrals. If $M_1$ and $M_2$ are integrals, then $M_3 = \{M_1, M_2\}$ is one too.

## The algebra of the Kepler problem

Let $H = \frac1{2m}\lvert\mathbf{p}\rvert^2 - k/\lvert\mathbf{q}\rvert$ with $m, k > 0$. The Runge-Lenz vector of @def:nwtn-runge-lenz is, with $\mathbf{x}' = \mathbf{p}/m$,
$$ \mathbf{A} = \frac1m\,\mathbf{p} \times \mathbf{M} - k\frac{\mathbf{q}}{\lvert\mathbf{q}\rvert} . $$ {#eq:cano-lenz}
It is constant along every motion (@thm:nwtn-runge-lenz). Ellipses belong to $H < 0$. On the open set $N_- = \{\mathbf{q} \ne \mathbf{0}, \; H < 0\}$ we put
$$ \mathbf{D} = \sqrt{\frac{m}{-2H}}\;\mathbf{A} . $$ {#eq:cano-scaled-lenz}

::: proposition prop:cano-kepler-algebra (The integrals of the Kepler problem)
On $\{\mathbf{q} \ne \mathbf{0}\}$,
$$ \{M_i, A_j\} = \sum_k \varepsilon_{ijk}A_k , \qquad \{A_i, A_j\} = -\frac{2H}{m}\sum_k \varepsilon_{ijk}M_k . $$ {#eq:cano-lenz-brackets}
On $N_-$ the six functions $M_i$, $D_i$ are integrals, they are linearly independent, and
$$ \{M_i, M_j\} = \sum_k \varepsilon_{ijk}M_k , \quad \{M_i, D_j\} = \sum_k \varepsilon_{ijk}D_k , \quad \{D_i, D_j\} = \sum_k \varepsilon_{ijk}M_k . $$ {#eq:cano-so4}
Their span is a Lie algebra under the bracket, and it is isomorphic to the Lie algebra $\mathfrak{so}(4)$ of the skew $4 \times 4$ matrices, the Lie algebra of $SO(4)$.
:::

::: lean prop:cano-kepler-algebra
:::

You prove this in @exr:cano-kepler-algebra. The rotations of space explain only $\mathbf{M}$. The other three integrals have no such simple source (@prop:symn-not-from-space), and so one speaks of a hidden symmetry. The combinations $\mathbf{B}^\pm = \frac12(\mathbf{M} \pm \mathbf{D})$ separate the algebra: by @eq:cano-so4
$$ \{B^\pm_i, B^\pm_j\} = \sum_k \varepsilon_{ijk}B^\pm_k , \qquad \{B^+_i, B^-_j\} = 0 . $$
These are two copies of the algebra of $\mathbf{M}$ that commute with each other. The statement is about brackets. It does not say that the group $SO(4)$ acts on all of $N_-$. The orbits with $\mathbf{M} = \mathbf{0}$ run into the center in a finite time, so the flow of $H$ is not complete there.

::: check chk:cano-integrals
1. Use brackets to show that $H = \frac1{2m}(p_1^2 + p_2^2) + U(q^1 - q^2)$ has the integral $p_1 + p_2$.
2. For $H = \frac12(p_1^2 + p_2^2 + (q^1)^2 + (q^2)^2)$ let $f = p_1p_2 + q^1q^2$ and $g = q^1p_2 - q^2p_1$. Show that both are integrals, and compute $\{f, g\}$.
3. Show that $\lvert\mathbf{D}\rvert^2 + \lvert\mathbf{M}\rvert^2 = mk^2/(-2H)$. Use $\lvert\mathbf{A}\rvert = ke$ and the formula for $e$ in @eq:nwtn-p-e.
:::
