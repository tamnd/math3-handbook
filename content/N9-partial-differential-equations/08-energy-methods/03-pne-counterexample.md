---
title: "What Dirichlet's principle hides"
---

Riemann used the principle to prove that a harmonic function with given boundary values exists: take the function with the least Dirichlet integral. This has two gaps. The integral may be infinite for all functions with these boundary values. And if it is finite, its values have an infimum, but nothing says that some function attains it.

## Continuous data with infinite integrals

::: proposition prop:pne-hadamard (Hadamard's example) {lean="none: needs a series of harmonic functions on the disc with a nonintegrable Dirichlet integral, a computation with Fourier series of the boundary not done here"}
Let $B$ be the unit disc, and let $g(\theta) = \sum_{n=1}^\infty n^{-2} \sin(n! \, \theta)$ on its boundary.

1. The function $g$ is continuous. The function $u(r, \theta) = \sum_{n=1}^\infty n^{-2} \, r^{n!} \sin(n! \, \theta)$ is continuous on $\bar B$, harmonic in $B$, and equal to $g$ on $\partial B$.
2. For $0 < \rho < 1$ the Dirichlet integral of $u$ over the disc $r < \rho$ is $\pi \sum_{n=1}^\infty n! \, n^{-4} \rho^{2 \cdot n!}$, which tends to $\infty$ as $\rho \to 1$.
3. Each $v \in C(\bar B) \cap C^1(B)$ with $v = g$ on $\partial B$ has $D(v) = \infty$.
:::

::: proof
*Part 1.* The terms are at most $n^{-2}$ in absolute value for all $r \le 1$. So both series converge uniformly, and the sums are continuous. Each term is harmonic, being the imaginary part of $n^{-2} (x + iy)^{n!}$. A uniform limit of harmonic functions has the mean value property, so it is harmonic (@thm:plp-converse).

*Part 2.* For $r \le \rho$ the derived series converge uniformly. The functions $\sin m\theta$ with different $m$ are orthogonal on $(0, 2\pi)$, and so are the $\cos m\theta$. So the integral is the sum of the integrals of the terms, and by the computation in @ex:pne-disc the term $r^m \sin m\theta$ gives $\pi m \rho^{2m}$. For each $N$ the sum is at least its first $N$ terms, which tend to $\pi \sum_{n \le N} n! \, n^{-4}$ as $\rho \to 1$. This is as large as we like, because $n! \, n^{-4} \to \infty$.

*Part 3.* For $m \ge 1$ let $b_m(r) = \frac1\pi \int_0^{2\pi} v(r, \theta) \sin m\theta \, d\theta$. This is continuous on $[0, 1]$ with $b_m(0) = 0$, and $b_m(1)$ is the sine coefficient of $g$. For $0 < r < 1$ we have $b_m' = \frac1\pi \int_0^{2\pi} v_r \sin m\theta \, d\theta$, and by parts $m b_m = \frac1\pi \int_0^{2\pi} v_\theta \cos m\theta \, d\theta$. By Bessel's inequality, for each $M$,
$$ \int_0^{2\pi} \Big( v_r^2 + \frac{v_\theta^2}{r^2} \Big) r \, d\theta \ge \pi \sum_{m=1}^{M} \Big( r \, b_m'^2 + \frac{m^2 b_m^2}{r} \Big) \ge \pi \sum_{m=1}^M 2m \, b_m b_m' = \pi \sum_{m=1}^M m \, (b_m^2)' . $$
Integrate over $\varepsilon < r < 1 - \varepsilon$ and let $\varepsilon \to 0$. So
$$ D(v) \ge \pi \sum_{m=1}^{M} m \, b_m(1)^2 . $$ {#eq:pne-fourier-bound}
For $M = N!$ the right side is $\pi \sum_{n \le N} n! \, n^{-4}$, which is not bounded.
:::

@fig:pne-hadamard shows the function $g$ and the growth of the integral.

::: figure fig:pne-hadamard {fig=n9-pne-hadamard width=0.95}
(a) The partial sums of $g$ with $3$ and with $5$ terms for $0 \le \theta \le \pi$. The later terms change the sum by less than $\sum_{n > 5} n^{-2} < 0.182$. (b) The Dirichlet integral of the partial sum of $u$ with $N$ terms over the whole disc, divided by $\pi$, for $N = 1, \dots, 10$, on a logarithmic scale.
:::

So the Dirichlet problem for $g$ has a solution, and Dirichlet's principle cannot find it. Hadamard published this argument with the frequencies $2^{2p}$ and the coefficients $2^{-p}$ [@hadamard1906b]. The function $g$ is continuous, but its graph is so rough that a membrane over it would need infinite energy.

## An infimum that is not attained

Weierstrass pointed at the second gap. Let $J(v) = \int_{-1}^1 x^2 v'(x)^2 \, dx$ for all $v$ of class $C^1$ on $[-1, 1]$ with $v(-1) = 0$ and $v(1) = 1$. Functions that climb from $0$ to $1$ in a thin layer around $x = 0$ make $J(v)$ as small as we like, because $x^2$ is small there. So the infimum is $0$. But $J(v) = 0$ forces $v' = 0$, and then $v(-1) = v(1)$. @exr:pne-weierstrass has the computation, and an inequality with which Hilbert closed the gap for Dirichlet's integral.

## The minimum in the energy space

Today one closes the gap with a complete space. Let $U$ be bounded, open and not empty, with any boundary. The energy space $V(U)$ of @def:psv-energy consists of limits of test functions, and with $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$ it is a Hilbert space, by Poincaré's inequality (@prop:psv-poincare). There $D(v) = D(v, v)$.

::: theorem thm:pne-weak (The least energy) {lean="none: Mathlib has no Sobolev space H^1_0 with the Riesz representation of the Dirichlet form"}
Let $U$ be bounded, open and not empty, and let $f \in L^2(U)$. For $v \in V(U)$ let $J(v) = \frac12 D(v) - \int_U f v \, dx$.

1. There is exactly one $u \in V(U)$ with $D(u, v) = \int_U f v \, dx$ for all $v \in V(U)$.
2. For all $v \in V(U)$ we have $J(v) = J(u) + \frac12 D(v - u)$. So $J$ has a minimum on $V(U)$, and $u$ is the only function that attains it.
3. The function $u$ solves $-\Delta u = f$ in the sense that
$$ -\int_U u \, \Delta\psi \, dx = \int_U f \psi \, dx \qquad \text{for all } \psi \in C_c^\infty(U) . $$ {#eq:pne-weak}
:::

::: proof
The plan: read $\int_U f v \, dx$ as a functional on a Hilbert space, and represent it.

*Part 1.* The map $\ell(v) = \int_U f v \, dx$ is linear on $V(U)$. By the Cauchy-Schwarz inequality and @eq:psv-poincare, $|\ell(v)| \le \lVert f \rVert \lVert v \rVert \le \frac d\pi \lVert f \rVert D(v)^{1/2}$, where $U$ lies between two parallel planes at the distance $d$. So $\ell$ is bounded. By the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) there is exactly one $u \in V(U)$ with $D(u, v) = \ell(v)$ for all $v$.

*Part 2.* Let $\varphi = v - u \in V(U)$. Then $J(u + \varphi) = J(u) + D(u, \varphi) - \ell(\varphi) + \frac12 D(\varphi)$, and the two terms in the middle cancel. If $D(\varphi) = 0$, then $\varphi = 0$ by @eq:psv-poincare.

*Part 3.* Test functions are in $V(U)$. For $v = \psi$ part 1 gives $\int_U \nabla u \cdot \nabla\psi \, dx = \int_U f \psi \, dx$. By @eq:psv-gradient, with $\partial_i \psi$ in place of $\psi$, the left side is $-\int_U u \, \Delta\psi \, dx$.
:::

This is existence, for every bounded open set. The price is a weaker meaning. We do not claim that $u$ has second derivatives, or that $u(x) \to 0$ at each boundary point. The value $0$ on $\partial U$ is only in the statement $u \in V(U)$. If $f = 0$ on an open $W \subseteq U$, then $u$ is harmonic there after a change on a null set, by Weyl's lemma (@thm:plp-weyl). And a classical solution is found again: let $u_0 \in C^2(U) \cap C(\bar U)$ with $-\Delta u_0 = f$, $u_0 = 0$ on $\partial U$ and $D(u_0) < \infty$. Then $u_0 \in V(U)$ by @prop:psv-classical. By parts $D(u_0, \psi) = \int_U f \psi \, dx$ for test functions $\psi$, and by limits for all $v \in V(U)$. So $u_0 = u$.

Boundary values come in through one known function. Let $G$ be of class $C^2$ on $\bar U$, and let $w$ be the solution in $V(U)$ for the source $\Delta G$. Then $D(w, \varphi) = -D(G, \varphi)$ for all $\varphi \in V(U)$, and as in @eq:pne-expand the function $G + w$ has the least Dirichlet integral in the class $G + V(U)$. So, with boundary values in this weaker sense, Riemann's plan works as soon as one such function $G$ has the given boundary values.

::: check chk:pne-counterexample
1. For which $s > 0$ does the function $\sum_{k=1}^\infty 2^{-sk} \, r^{2^k} \cos(2^k \theta)$ have a finite Dirichlet integral on the unit disc?
2. Let $f = 1$ and $U = (0, 1)$. Find $u$ and the least value of $J$.
3. Where does the proof of @thm:pne-weak use that $V(U)$ is complete?
:::
