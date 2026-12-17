---
title: Dynamical systems
---

A dynamical system is a rule that moves the points of a space, applied again and again. The rule can act in steps, as a map, or continuously in time, as the flow of a differential equation. This section fixes the words for both, and it introduces the examples that the rest of the book comes back to.

## Maps and their iterates

::: definition def:orb-dynamical-system (Discrete dynamical system)
A **discrete dynamical system** is a continuous map $f \colon X \to X$ of a metric space $X$ into itself. Its iterates are $f^0 = \mathrm{id}_X$ and $f^{n+1} = f \circ f^n$ for $n \ge 0$. If $f$ is a homeomorphism, $f^{-n}$ is the $n$-th iterate of $f^{-1}$.
:::

The iterates are the function iterates of S17, and they satisfy
$$ f^{m+n} = f^m \circ f^n \qquad (m, n \ge 0) , $$ {#eq:orb-iterates}
for all integers $m$ and $n$ when $f$ is a homeomorphism. The number $n$ plays the part of time. We think of $x$ as the state now and of $f(x)$ as the state one step later, so $f^n(x)$ is the state after $n$ steps. The rule does not change with time, as for an autonomous equation of N4.

A map need not be continuous for the definitions of this chapter to make sense, and the doubling map below is not continuous as a map of $[0, 1)$. It is continuous as a map of the circle, and the circle is the right space for it. Most of the book works with maps of class $C^1$ or $C^2$ of an interval, of the circle, of the plane or of $\mathbb{R}^n$.

## The examples of the book

Five maps come back in every part of the book.

The **rotation of the circle** by $\alpha$ is $R_\alpha(x) = x + \alpha \bmod 1$, a map of the circle $\mathbb{R}/\mathbb{Z}$, which is the interval $[0, 1)$ with its ends joined. Every rotation is a homeomorphism, and $R_\alpha^n = R_{n\alpha}$. @sec:orb-circle shows that its orbits behave in two different ways, as $\alpha$ is rational or not.

The **doubling map** is $D(x) = 2x \bmod 1$ on $[0, 1)$, or on the circle. In binary, $D$ deletes the first digit after the point:
$$ D(0.b_1 b_2 b_3 \ldots) = 0.b_2 b_3 b_4 \ldots . $$ {#eq:orb-doubling-binary}
So the orbit of $x$ reads the binary digits of $x$ one by one. Two points that agree in their first $40$ digits are within $2^{-40}$ of each other, and after $40$ steps they can be anywhere. This is the sensitive dependence of N4, in its simplest form.

The **tent map** is $T(x) = 1 - |2x - 1|$ on $[0, 1]$, that is $T(x) = 2x$ for $x \le \frac12$ and $T(x) = 2 - 2x$ for $x \ge \frac12$. Its graph is a tent of height $1$. Like $D$, it stretches by the factor $2$ and covers $[0, 1]$ twice. Unlike $D$, it folds instead of cutting, so it is continuous on the interval.

The logistic map is $f_\mu(x) = \mu x (1 - x)$ on $[0, 1]$, with a parameter $0 < \mu \le 4$. It is the discrete form of the logistic equation of N1: a population of size $x_n$, as a fraction of its largest possible size, has $x_{n+1} = \mu x_n (1 - x_n)$ in the next generation. Small populations grow by the factor $\mu$, and crowding slows the growth. @fig:orb-opening shows three orbits. Chapter 7 is about the whole family.

Newton's method for a root of a function $g$ is the map
$$ N(x) = x - \frac{g(x)}{g'(x)} . $$ {#eq:orb-newton}
N1 studies it near a simple root, where it converges fast. As a dynamical system it can do much more, and for $g(x) = x^2 + 1$, which has no real root, it is chaotic (@sec:orb-conjugacy).

::: example ex:orb-logistic-fixed
The fixed points of $f_\mu$ solve $\mu x (1 - x) = x$, so they are $0$ and $p_\mu = 1 - 1/\mu$, which lies in $(0, 1)$ for $\mu > 1$. For $\mu = 2.8$ we get $p_\mu = 9/14 = 0.642857$, and the orbit of $0.2$ in @fig:orb-opening tends to it. For $\mu = 3.3$ the orbit tends to two points that $f_\mu$ swaps, and for $\mu = 3.9$ it shows no pattern.
:::

## Flows and their time-one maps

A flow moves points continuously. For an autonomous system $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ on an open set $W \subseteq \mathbb{R}^n$, N4 defines the flow $\varphi_t(\boldsymbol{\xi})$, the value at the time $t$ of the solution that starts at $\boldsymbol{\xi}$ (@def:exu-flow). It satisfies
$$ \varphi_0 = \mathrm{id} , \qquad \varphi_{t + s} = \varphi_t \circ \varphi_s , $$ {#eq:orb-flow-group}
where both sides are defined. When all solutions exist for all time, each $\varphi_t$ is a homeomorphism of $W$ with inverse $\varphi_{-t}$.

A flow gives maps: for each fixed $\tau > 0$ the map $\varphi_\tau$ is a discrete dynamical system, and by @eq:orb-flow-group its iterates are $\varphi_\tau^n = \varphi_{n\tau}$. The map $\varphi_1$ is the **time-one map** of the flow. It samples the flow at the integer times, as a stroboscope does. For the pendulum $\theta'' = -\sin \theta$ the time-one map sends the state $(\theta, \theta')$ to the state one unit of time later. It has the same equilibria as the flow, and each closed orbit of the flow is an invariant curve of the map.

Not every map is a time-one map. A flow on the line moves each point monotonically, and two solutions cannot pass each other. So the time-one map of a flow on $\mathbb{R}$ is increasing. The map $x \mapsto -x/2$ is a homeomorphism of $\mathbb{R}$ that decreases, so it is not the time-one map of any flow. Maps of the interval that are not one to one, such as the tent map and the logistic map, are further still from flows: an orbit of a flow never merges with another one. This is one reason why maps in one dimension can be chaotic, while flows need three dimensions (N4, Chapter 12).

| | discrete time | continuous time |
| --- | --- | --- |
| the rule | a map $f \colon X \to X$ | a vector field $\mathbf{f}$ |
| the state at time $n$ or $t$ | $f^n(x)$ | $\varphi_t(\boldsymbol{\xi})$ |
| a rest point | $f(p) = p$ | $\mathbf{f}(\mathbf{p}) = \mathbf{0}$ |
| a periodic motion | $f^n(x) = x$ | $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$ |
| the linear model | $x \mapsto A x$ | $\mathbf{x}' = A \mathbf{x}$ |
| stable when | the eigenvalues have modulus less than $1$ | the eigenvalues have negative real part |

The table pairs the two kinds of time. The last two rows come from Chapter 2, and they match by $e^{tA}$: the time-one map of $\mathbf{x}' = A\mathbf{x}$ is $\mathbf{x} \mapsto e^{A} \mathbf{x}$, whose eigenvalues are $e^\lambda$ for the eigenvalues $\lambda$ of $A$, and $|e^\lambda| < 1$ exactly when $\operatorname{Re} \lambda < 0$.

::: check chk:orb-systems
1. Compute $D^3(\frac15)$ and $T^3(\frac15)$.
2. Find the fixed points of $f_\mu$ for $\mu = 3.9$.
3. Why is $x \mapsto x^3$ the time-one map of a flow on $\mathbb{R}$? Find the vector field. (Hint: $\varphi_t(x) = x^{3^t}$ for $x > 0$.)
:::
