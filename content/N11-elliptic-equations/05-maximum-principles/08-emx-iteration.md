---
title: Between two functions
---

## A nonlinear equation

A population of fish lives in a lake $U$. The fish swim around at random, those that reach the shore are lost, and the population grows at the rate $\mu (1 - u)$, where $u$ is the density. In a steady state
$$ -\Delta u = \mu \, u (1 - u) \ \text{ in } U , \qquad u = 0 \ \text{ on } \partial U . $$ {#eq:emx-logistic}
Is there a positive solution? In a small lake we expect that all fish are lost. The equation is not linear, but we can often guess functions below and above a solution.

Let $f \colon \mathbb{R} \to \mathbb{R}$ be Lipschitz on bounded intervals, and let $U$ be bounded. A *weak solution* of
$$ -\Delta u = f(u) \ \text{ in } U , \qquad u = 0 \ \text{ on } \partial U $$ {#eq:emx-semilinear}
is a bounded function $u \in H_0^1(U)$ with $\int_U \nabla u \cdot \nabla v \, dx = \int_U f(u) \, v \, dx$ for all $v \in H_0^1(U)$. A bounded function $\underline u \in H^1(U)$ is a *weak subsolution* of @eq:emx-semilinear if $\underline u \le 0$ on $\partial U$ and $\int_U \nabla \underline u \cdot \nabla v \, dx \le \int_U f(\underline u) \, v \, dx$ for all $v \in H_0^1(U)$ with $v \ge 0$. A *weak supersolution* $\bar u$ satisfies the opposite inequalities.

::: theorem thm:emx-iteration (A solution between a subsolution and a supersolution)
Let $U$ be bounded, let $f$ be Lipschitz on bounded intervals, and let $\underline u \le \bar u$ be a weak subsolution and a weak supersolution of @eq:emx-semilinear. Then there are weak solutions $u_{\min} \le u_{\max}$ between $\underline u$ and $\bar u$, and each weak solution $u$ with $\underline u \le u \le \bar u$ lies between $u_{\min}$ and $u_{\max}$.
:::

::: proof
*The iteration.* Let $J$ be a bounded interval that contains the values of $\underline u$ and $\bar u$, and let $K > 0$ be a Lipschitz constant of $f$ on $J$. The function $g(s) = f(s) + Ks$ is increasing on $J$, in the weak sense: $s \le t$ gives $g(s) \le g(t)$. Let $u_0 = \underline u$, and let $u_{k+1} \in H_0^1(U)$ be the weak solution of the linear equation
$$ -\Delta u_{k+1} + K u_{k+1} = g(u_k) . $$ {#eq:emx-iterates}
It exists by @thm:ewk-existence, part 2, as long as $u_k$ has its values in $J$, because then $g(u_k)$ is bounded.

*The iterates increase.* We show by induction that $\underline u \le u_k \le u_{k+1} \le \bar u$ almost everywhere. We compare with @cor:emx-solvability, part 1, for $-\Delta + K$. First let $k = 0$. In the weak sense $-\Delta \underline u + K \underline u \le g(\underline u) = -\Delta u_1 + K u_1$. On the boundary $\underline u \le u_1$, because $0 \le (\underline u - u_1)_+ \le \underline u_+ + (u_1)_-$ and the right side is in $H_0^1(U)$ (@prop:esb-zero-rules, parts 2 and 3). So $u_0 = \underline u \le u_1$. If $u_{k-1} \le u_k$, then $g(u_{k-1}) \le g(u_k)$, and comparison gives $u_k \le u_{k+1}$. If $u_k \le \bar u$, then $g(u_k) \le g(\bar u)$. The supersolution satisfies $-\Delta \bar u + K \bar u \ge g(\bar u)$, and $u_{k+1} \le \bar u$ on $\partial U$ as before. So $u_{k+1} \le \bar u$.

*The limit.* The sequence $u_k(x)$ increases and is bounded for almost all $x$, so it has a limit $u(x)$. By dominated convergence $u_k \to u$ and $g(u_k) \to g(u)$ in $L^2(U)$. For the gradients we subtract two of the equations @eq:emx-iterates and test with $u_{k+1} - u_{j+1}$:
$$ \lVert \nabla (u_{k+1} - u_{j+1}) \rVert^2 \le \lVert g(u_k) - g(u_j) \rVert \, \lVert u_{k+1} - u_{j+1} \rVert \longrightarrow 0 \qquad (j, k \to \infty) . $$
So $(u_k)$ is a Cauchy sequence in $H_0^1(U)$, and $u_k \to u$ there. In the weak form of @eq:emx-iterates each term converges. The result is $-\Delta u + K u = g(u)$, that is, $-\Delta u = f(u)$.

*The smallest solution.* Let $v$ be a weak solution with $\underline u \le v \le \bar u$. If $u_k \le v$, then $g(u_k) \le g(v)$, and comparison gives $u_{k+1} \le v$. So $u \le v$, and $u = u_{\min}$. In the same way the iteration from $u_0 = \bar u$ decreases to $u_{\max}$.
:::

This is **monotone iteration**. The number $K$, added on both sides, changes no solution, but it makes $g$ increasing. The functions $u_{\min}$ and $u_{\max}$ can be different.

The tools of N9 give two derivatives of the solution.

::: proposition prop:emx-classical (Bounded weak solutions are classical)
Let $f$ be of class $C^1$ on $\mathbb{R}$, and let $u \in H^1(U)$ be bounded with $-\Delta u = f(u)$ in $U$ in the weak sense. Then $u$ is of class $C^2$ on $U$, after a change on a null set, and the equation holds at each point.
:::

::: proof
For $n = 1$ the weak derivative of $u'$ is $-f(u)$, and two integrations give the result. Let $n \ge 2$, and let $\Phi$ be the fundamental solution of @def:pgn-phi.

*One derivative.* Let $B$ be a ball with $\bar B \subset U$, let $g = f(u)$ in $B$ and $g = 0$ outside. Then $g$ is bounded. Let $p(x) = \int \Phi(z) g(x - z) \, dz$. Let $p_j$ be the potentials of the mollified functions $g_j \to g$. Near $0$ the functions $\Phi$ and $\partial_i \Phi$ are in $L^s$ for $1 \le s < \frac{n}{n-1}$, and $g_j \to g$ in $L^q$ for all $q < \infty$. So by @eq:pgn-derivatives and Hölder's inequality $p_j$ and $\partial_i p_j$ converge uniformly on compact sets, and $p$ is of class $C^1$. By @thm:pgn-newtonian $-\Delta p_j = g_j$. We multiply by a test function and go to the limit: $-\int p \, \Delta \psi \, dx = \int g \psi \, dx$ for $\psi \in C_c^\infty(B)$. The same holds for $u$. By @thm:plp-weyl the function $u - p$ is harmonic in $B$. So $u$ is of class $C^1$ in $B$.

*Two derivatives.* Now $f(u)$ is of class $C^1$ in $B$. Let $\eta \in C_c^\infty(B)$ with $\eta = 1$ in a smaller ball $B'$. The potential of $\eta f(u)$ is of class $C^2$ by @thm:pgn-newtonian. As before, its difference from $u$ is harmonic in $B'$. So $u$ is of class $C^2$ in $B'$, and $-\Delta u = f(u)$ there.
:::

## The size of the lake

A multiple $\varepsilon \varphi_1$ of the first eigenfunction is a good subsolution, if it is bounded.

::: lemma lem:emx-bounded (The first eigenfunction is bounded)
Let $U$ be bounded and connected, and let $\varphi_1 > 0$ be the first eigenfunction. Then $\varphi_1$ is bounded.
:::

::: proof
Extend $\varphi_1$ by $0$ to a function in $H^1(\mathbb{R}^n)$. Let $\psi \in C_c^\infty(\mathbb{R}^n)$ with $\psi \ge 0$, and let $\eta = \min (\varphi_1 / \varepsilon, 1)$ with $\varepsilon > 0$. Then $\psi \eta \in H_0^1(U)$, and $\nabla \varphi_1 \cdot \nabla \eta \ge 0$. So the test with $\psi \eta$ gives $\int \eta \, \nabla \varphi_1 \cdot \nabla \psi \, dx \le \lambda_1 \int \varphi_1 \psi \eta \, dx$. For $\varepsilon \to 0$ we get $\int \nabla \varphi_1 \cdot \nabla \psi \, dx \le \lambda_1 \int \varphi_1 \psi \, dx$.

Hence each mollified function $\phi = \varphi_1 * \rho_j$ satisfies $-\Delta \phi \le \lambda_1 \phi$ on $\mathbb{R}^n$. The function $\phi(x) \, e^{\sqrt{\lambda_1} s}$ of $(x, s) \in \mathbb{R}^{n+1}$ has the Laplacian $(\Delta \phi + \lambda_1 \phi) e^{\sqrt{\lambda_1} s} \ge 0$, so it is subharmonic. Its value at $(x, 0)$ is at most its mean over the unit ball. By the Cauchy-Schwarz inequality $\phi(x) \le C \lVert \phi \rVert_{L^2(\mathbb{R}^n)} \le C \lVert \varphi_1 \rVert$, where $C$ depends only on $n$ and $\lambda_1$. For $j \to \infty$ the same bound holds for $\varphi_1$ almost everywhere.
:::

::: proposition prop:emx-logistic (The logistic equation)
Let $U$ be bounded and connected, and let $\mu > 0$. The problem @eq:emx-logistic has a weak solution $u \ge 0$, $u \ne 0$, if and only if $\mu > \lambda_1$. Such a solution is of class $C^2$ on $U$, and $0 < u < 1$.
:::

::: proof
*Small $\mu$.* By @prop:psv-first the first eigenfunction has no zero in $U$, and we choose $\varphi_1 > 0$. Let $u \ge 0$ be a weak solution. We test its equation with $\varphi_1$ and the equation of $\varphi_1$ with $u$. This gives
$$ \lambda_1 \int_U u \varphi_1 \, dx = \int_U \nabla u \cdot \nabla \varphi_1 \, dx = \mu \int_U u \varphi_1 \, dx - \mu \int_U u^2 \varphi_1 \, dx . $$ {#eq:emx-logistic-test}
If $u \ne 0$, then the last integral is positive, and $(\mu - \lambda_1) \int_U u \varphi_1 \, dx > 0$. So $\mu > \lambda_1$.

*Large $\mu$.* Let $\mu > \lambda_1$. The constant $\bar u = 1$ is a supersolution, because $f(1) = 0$ and $1 \ge 0$ on $\partial U$. Let $\underline u = \varepsilon \varphi_1$. For small $\varepsilon > 0$ we have by @lem:emx-bounded $\varepsilon \varphi_1 \le 1 - \frac{\lambda_1}{\mu}$, and then $\lambda_1 \varepsilon \varphi_1 \le \mu \, \varepsilon \varphi_1 (1 - \varepsilon \varphi_1)$. So $\varepsilon \varphi_1 \in H_0^1(U)$ is a subsolution. By @thm:emx-iteration there is a solution $u$ with $\varepsilon \varphi_1 \le u \le 1$.

*The bounds.* Let $u \ge 0$, $u \ne 0$ be a weak solution. The test function $(u - 1)_+ \in H_0^1(U)$ gives $\lVert \nabla (u - 1)_+ \rVert^2 = \mu \int_U u (1 - u) (u - 1)_+ \, dx \le 0$. So $u \le 1$. By @prop:emx-classical $u$ is of class $C^2$. We have $-\Delta u \ge 0$ and $u \ge 0$, so $u > 0$ by @cor:emx-positive. The function $w = 1 - u \ge 0$ satisfies $-\Delta w + \mu u \, w = 0$. So $w > 0$, or $w = 0$ in $U$. The second is impossible, because the constant $1$ is not in $H_0^1(U)$.
:::

In a disc of radius $r$ we have $\lambda_1 = 5.783 / r^2$. So the fish survive if and only if $r > 2.405 / \sqrt\mu$. The positive solution is also unique (@exr:emx-logistic-unique).

::: example ex:emx-logistic (Fish in a canal)
On $U = (0, 1)$ let $\mu = 20 > \pi^2$. A subsolution is $\varepsilon \sin \pi x$ with $\varepsilon \le 1 - \frac{\pi^2}{20} = 0.5065$, and a supersolution is $1$. On $[0, 1]$ the function $f(s) = 20 s (1 - s)$ has the derivative $20 - 40 s$, so $K = 20$ is a Lipschitz constant. The limit of the iterates in @fig:emx-iteration has the value $0.5887$ in the middle.
:::

::: figure fig:emx-iteration {fig=n11-emx-iteration width=0.95}
The iterates of @eq:emx-iterates for $-u'' = 20 u (1 - u)$ on $(0, 1)$ with $K = 20$. (a) From $u_0 = 0.1 \sin \pi x$ they increase. The curves are $k = 0, 2, 4, 6, 8$, and the limit is dashed. (b) From $u_0 = 1$ they decrease. The curves are $k = 0, 1, 2, 4, 8$.
:::

::: pitfall pit:emx-order (The order is necessary)
On $U = (0, 1)$ let $f(s) = 9\pi^2 s + 1$. There is no solution: the test function $\sin 3\pi x$ would give $0 = \int_0^1 \sin 3\pi x \, dx = \frac{2}{3\pi}$. But $0$ is a subsolution, and $\bar u = -\frac{9}{8\pi^2} \big( \cos \frac{4\pi}3 (x - \tfrac12) + \tfrac12 \big)$ is a supersolution. It is $0$ at both ends, and $-\bar u'' - 9\pi^2 \bar u \ge 1$, because the cosine is at least $-\frac12$. Here $\bar u < 0$ in $U$, which is the wrong order.
:::

::: check chk:emx-iteration
1. Why is $K = 0$ not allowed in the proof for $f(s) = 20 s (1 - s)$?
2. Find a constant subsolution and a constant supersolution of $-\Delta u = 1 - u^3$ in $U$ with $u = 0$ on $\partial U$. What follows?
3. For $\mu < 0$ the proof of the first part of @prop:emx-logistic fails. Where? Which sign has $f$ for $u > 1$ then?
4. Let $u$ be the solution of @eq:emx-logistic for $\mu = 20$ on $(0, 1)$. Show that $u$ is a subsolution for each larger $\mu$. What does this say about the solutions?
:::
