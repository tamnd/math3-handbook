---
title: Limit sets
---

The examples of @sec:pbt-cycles suggest the question of this chapter: where does a solution go as $t \to \infty$? In the plane, when the solution stays bounded, the answer is short. It goes to an equilibrium, to a closed orbit, or to a chain of equilibria joined by orbits. The tool that makes the question precise is the set of points that the solution comes back near at arbitrarily late times.

## The $\omega$-limit set

::: definition def:pbt-omega-limit (Limit sets)
Let $\boldsymbol{\xi} \in W$ be a point whose solution exists for all $t \ge 0$. The **$\omega$-limit set** $\omega(\boldsymbol{\xi})$ is the set of points $\mathbf{q}$ for which there are times $t_k \to \infty$ with $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$. When the solution exists for all $t \le 0$, the **$\alpha$-limit set** $\alpha(\boldsymbol{\xi})$ is the set of points $\mathbf{q}$ with $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$ for some times $t_k \to -\infty$.
:::

::: lean def:pbt-omega-limit
:::

Chapter 10 used the $\omega$-limit set to prove LaSalle's principle. The names come from the first and last letters of the Greek alphabet: $\alpha$ for the distant past and $\omega$ for the distant future. The $\alpha$-limit set of $\boldsymbol{\xi}$ for $\mathbf{f}$ is the $\omega$-limit set for the reversed field $-\mathbf{f}$, whose flow is $\varphi_{-t}$, so each fact about $\omega$ gives one about $\alpha$.

An equivalent form is
$$ \omega(\boldsymbol{\xi}) = \bigcap_{s \ge 0} \overline{ \{ \varphi_t(\boldsymbol{\xi}) : t \ge s \} } , $$ {#eq:pbt-omega-intersection}
since a point lies in the closure of each tail exactly when the solution comes arbitrarily close to it at arbitrarily late times. This is the definition used in Mathlib, where `omegaLimit atTop ϕ s` is the intersection over the sets of the filter `atTop` of the closures of the images.

The limit set depends only on the orbit: $\omega(\varphi_s(\boldsymbol{\xi})) = \omega(\boldsymbol{\xi})$ for each $s$, since a shift of the times $t_k$ by $s$ still tends to infinity. Three kinds of example are easy to compute.

- If $\boldsymbol{\xi}$ is an equilibrium, $\omega(\boldsymbol{\xi}) = \{ \boldsymbol{\xi} \}$. If $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$, then $\omega(\boldsymbol{\xi}) = \{ \mathbf{p} \}$.
- If $\boldsymbol{\xi}$ lies on a periodic orbit $\Gamma$, then $\omega(\boldsymbol{\xi}) = \alpha(\boldsymbol{\xi}) = \Gamma$: each point $\varphi_s(\boldsymbol{\xi})$ is the limit of $\varphi_{s + kT}(\boldsymbol{\xi})$.
- In @ex:pbt-polar, every $\boldsymbol{\xi} \ne \mathbf{0}$ has $\omega(\boldsymbol{\xi}) = \Gamma$, the unit circle. The angle runs through all values infinitely often while the radius tends to $1$. For $0 < |\boldsymbol{\xi}| < 1$ also $\alpha(\boldsymbol{\xi}) = \{ \mathbf{0} \}$, and for $|\boldsymbol{\xi}| > 1$ the solution leaves every bounded set in finite negative time, so $\alpha(\boldsymbol{\xi})$ is not defined.

When the solution is not bounded, $\omega(\boldsymbol{\xi})$ can be empty: for $x' = 1$ every solution tends to infinity. By @lem:lyap-limit-set a solution that stays in a compact set $K \subseteq W$ for $t \ge 0$ has a limit set that is nonempty, compact, contained in $K$, and invariant, and the solution tends to it. The plane is not needed for any of these facts. One more property holds in any dimension.

::: theorem thm:pbt-limit-set (Limit sets are connected) {lean="none: this library has only that the limit set is nonempty and lies in `K`, not that it is connected"}
Let the solution of $\boldsymbol{\xi}$ lie in a compact set $K \subseteq W$ for all $t \ge 0$. Then $\omega(\boldsymbol{\xi})$ is a nonempty, compact, connected and invariant subset of $K$, and $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \omega(\boldsymbol{\xi})) \to 0$ as $t \to \infty$.
:::

::: proof
All but connectedness is @lem:lyap-limit-set. Write $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ and $\Omega = \omega(\boldsymbol{\xi})$. Suppose $\Omega = A \cup B$ with $A$, $B$ nonempty, closed and disjoint. Both are compact, so $d = \operatorname{dist}(A, B) > 0$. Let $g(\mathbf{y}) = \operatorname{dist}(\mathbf{y}, A)$, a continuous function with $g = 0$ on $A$ and $g \ge d$ on $B$.

The solution comes near $A$ and near $B$ at arbitrarily late times. So there are times $s_1 < t_1 < s_2 < t_2 < \cdots \to \infty$ with $g(\mathbf{x}(s_k)) < d/2$ and $g(\mathbf{x}(t_k)) > d/2$. By the intermediate value theorem there is a $\tau_k \in (s_k, t_k)$ with $g(\mathbf{x}(\tau_k)) = d/2$. The points $\mathbf{x}(\tau_k)$ lie in $K$, so a subsequence converges to some $\mathbf{q}$. Then $\mathbf{q} \in \Omega$ and $g(\mathbf{q}) = d/2$. But $g = 0$ on $A$ and $g \ge d$ on $B$, so $\mathbf{q} \notin A \cup B = \Omega$. This is a contradiction.
:::

Compactness matters. In @exr:pbt-connected a solution in the strip $|x| < 1$ winds around ever longer loops that reach further up and down the strip. Its $\omega$-limit set is the pair of lines $x = \pm 1$, which is not connected. The solution there is not bounded.

## Three pictures

@fig:pbt-omega shows the three kinds of limit set that occur in the plane. On the left the solution spirals to a stable focus, and $\omega(\boldsymbol{\xi})$ is a point. In the middle it spirals to a limit cycle. On the right it spirals outwards towards the boundary of the square $Q = [0, \pi]^2$, and the limit set is the whole boundary: four saddles at the corners and the four sides that join them.

::: figure fig:pbt-omega {fig=n4-pbt-omega panels=3 width=1.0}
Three $\omega$-limit sets (accent). (a) A stable focus: a point. (b) The limit cycle of @ex:pbt-polar. (c) For @eq:pbt-saddle-cycle with $\varepsilon = 0.1$ the solution from $(\pi/2, 1.2)$ winds out towards the boundary of the square, a cycle of four saddles and four orbits.
:::

The system in panel (c) is
$$ \mathbf{x}' = J \nabla H - \varepsilon H \nabla H , \qquad H(x, y) = \sin x \sin y , \qquad J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , $$ {#eq:pbt-saddle-cycle}
with $\varepsilon > 0$. Its first part is a Hamiltonian system that keeps $H$ constant, and its second part pushes $H$ down where $H > 0$:
$$ \frac{d}{dt} H(\mathbf{x}) = \nabla H \cdot J \nabla H - \varepsilon H \lVert \nabla H \rVert^2 = -\varepsilon H \lVert \nabla H \rVert^2 , $$
since $\mathbf{v} \cdot J \mathbf{v} = 0$. The sides of $Q$ are invariant. On the side $x = 0$, for example, $H = 0$ and $\nabla H = (\sin y, 0)$, so $\mathbf{x}' = (0, -\sin y)$, which is tangent to the side. Inside $Q$ the function $H$ is positive, with its only critical point at the center $\mathbf{c} = (\pi/2, \pi/2)$, where $H = 1$.

Take $\boldsymbol{\xi}$ in the interior of $Q$ with $\boldsymbol{\xi} \ne \mathbf{c}$. The solution stays in the compact set $Q$, since it cannot cross the invariant sides, and $H$ decreases along it to a limit $L \ge 0$. As in the proof of @thm:lyap-lasalle, $H = L$ on $\omega(\boldsymbol{\xi})$, and $\frac{d}{dt} H = 0$ along the solutions in $\omega(\boldsymbol{\xi})$, since that set is invariant. So each point of $\omega(\boldsymbol{\xi})$ has $H \lVert \nabla H \rVert^2 = 0$. If $L > 0$, the limit set would be in $\{ \nabla H = 0 \} \cap Q^\circ = \{ \mathbf{c} \}$, which has $H = 1 > H(\boldsymbol{\xi})$; this is impossible. So $L = 0$ and $\omega(\boldsymbol{\xi}) \subseteq \partial Q$. The computation in @fig:pbt-omega shows that it is all of $\partial Q$. The solution follows each side close to the separatrices, runs past each corner, and comes back near every point of the boundary once per turn. The limit set contains the four saddles $(0,0)$, $(\pi, 0)$, $(\pi, \pi)$, $(0, \pi)$ and is not a periodic orbit. This is why the Poincaré-Bendixson theorem of @sec:pbt-theorem must exclude equilibria.

::: check chk:pbt-limit-sets
1. For the linear system $x' = -y$, $y' = x$, what is $\omega(\boldsymbol{\xi})$ for $\boldsymbol{\xi} = (1, 0)$?
2. For $x' = -x$, $y' = y$, which points have an $\omega$-limit set, and what is it?
3. Can the $\omega$-limit set of a bounded solution be the union of two distinct equilibria and nothing else?
:::
