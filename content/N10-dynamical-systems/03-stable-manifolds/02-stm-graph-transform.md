---
title: The graph transform
---

Hadamard found the unstable manifold by pushing a surface forward [@hadamard1901]. Start with any surface that looks like $E^u$, a graph over $E^u$ with a small slope, and apply $f$ again and again. The images stretch along the unstable directions and flatten along the stable ones, and they converge to the unstable manifold (@fig:stm-graph-transform). This section turns that picture into a contraction.

## The setting

As in @sec:hgr-theorem we first work on all of $\mathbb{R}^n$. Let $A$ be a hyperbolic linear map with the splitting $\mathbb{R}^n = E^s \oplus E^u$, let $A_s$ and $A_u$ be its restrictions to $E^s$ and $E^u$, and fix an adapted norm with the constant $\lambda < 1$ of @thm:hgr-adapted-norm, so that
$$ \lVert A_s v \rVert \le \lambda \lVert v \rVert , \qquad \lVert A_u v \rVert \ge \lambda^{-1} \lVert v \rVert , \qquad \lVert x \rVert = \max\big( \lVert x_s \rVert, \lVert x_u \rVert \big) . $$
Let $F \colon \mathbb{R}^n \to \mathbb{R}^n$ be bounded with $F(0) = 0$ and the Lipschitz constant $\delta$, and let $f = A + F$. We assume
$$ \delta < \tfrac12 (1 - \lambda) \qquad \text{and} \qquad \delta \lVert A^{-1} \rVert < 1 . $$ {#eq:stm-small}
By @lem:hgr-perturbation-homeomorphism the second condition makes $f$ a homeomorphism of $\mathbb{R}^n$. By @prop:hgr-cutoff, a $C^1$ map near a hyperbolic fixed point at $0$ agrees near $0$ with such an $f$, for any $\delta > 0$ we like. Write $f_s$ and $f_u$ for the parts of $f$ in $E^s$ and $E^u$.

## Cones

::: definition def:stm-cone (Cones)
For $\gamma > 0$ the *unstable cone* and the *stable cone* of width $\gamma$ are
$$ C^u_\gamma = \{ v : \lVert v_s \rVert \le \gamma \lVert v_u \rVert \} , \qquad C^s_\gamma = \{ v : \lVert v_u \rVert \le \gamma \lVert v_s \rVert \} , $$
and $C^u = C^u_1$, $C^s = C^s_1$. A cone $C$ is an **invariant cone** of $f$ if $x - y \in C$ implies $f(x) - f(y) \in C$.
:::

The cone $C^u$ is the set of vectors at least as long in the unstable direction as in the stable one. It is not a convex set, but it contains $E^u$ and is symmetric under $v \mapsto -v$. Its complement is the set of the vectors with $\lVert v_u \rVert < \lVert v_s \rVert$, which lies in $C^s$. The linear map $A$ shrinks the stable part of a vector and stretches the unstable part, so it maps $C^u$ into the narrower cone $C^u_{\lambda^2}$. The next proposition says that a small perturbation keeps most of this.

::: proposition prop:stm-cone-invariant (Invariant cones)
Assume @eq:stm-small and let $\mu = \lambda^{-1} - \delta$, so that $\mu > 1$ and $\lambda + \delta < 1$. Let $x, y \in \mathbb{R}^n$, $v = x - y$ and $w = f(x) - f(y)$.

1. If $v \in C^u$, then $w \in C^u$ and $\lVert w_u \rVert \ge \mu \lVert v_u \rVert$.
2. If $w \in C^s$, then $v \in C^s$ and $\lVert w_s \rVert \le (\lambda + \delta) \lVert v_s \rVert$.
:::

::: proof
Let $v \in C^u$, so that $\lVert v \rVert = \lVert v_u \rVert$. Since $w = Av + F(x) - F(y)$ and $\lVert F(x) - F(y) \rVert \le \delta \lVert v \rVert$,
$$ \lVert w_s \rVert \le \lambda \lVert v_s \rVert + \delta \lVert v_u \rVert \le (\lambda + \delta) \lVert v_u \rVert , \qquad \lVert w_u \rVert \ge \lambda^{-1} \lVert v_u \rVert - \delta \lVert v_u \rVert = \mu \lVert v_u \rVert . $$ {#eq:stm-cone-bounds}
Now $2\delta < 1 - \lambda \le (1 - \lambda)(1 + \lambda)/\lambda = \lambda^{-1} - \lambda$, so $\lambda + \delta < \mu$. Hence $\lVert w_s \rVert < \lVert w_u \rVert$ unless $v_u = 0$, and then $v = 0$ and $w = 0$. In both cases $w \in C^u$. Also $\mu > 1$, since $\delta < \frac12(1 - \lambda) < \lambda^{-1} - 1$, and $\lambda + \delta < 1$.

For part 2, suppose $v \notin C^s$, that is $\lVert v_u \rVert > \lVert v_s \rVert$. Then $v \in C^u$ and $v_u \ne 0$, so @eq:stm-cone-bounds gives $\lVert w_s \rVert \le (\lambda + \delta) \lVert v_u \rVert < \mu \lVert v_u \rVert \le \lVert w_u \rVert$, and $w \notin C^s$. So $w \in C^s$ forces $v \in C^s$. Then $\lVert v \rVert = \lVert v_s \rVert$ and $\lVert w_s \rVert \le \lambda \lVert v_s \rVert + \delta \lVert v_s \rVert$.
:::

Part 1 says that $C^u$ is an invariant cone and that differences in it grow by the factor $\mu$. Part 2 says that differences whose images lie in $C^s$ shrink by the factor $\lambda + \delta$, so followed backwards they grow (@fig:stm-cones).

::: figure fig:stm-cones {fig=n10-stm-cones panels=2 width=1.0}
Cones for $A = \operatorname{diag}(\frac12, 2)$, with $E^s$ horizontal and $E^u$ vertical, and the maximum norm. (a) The unstable cone $C^u$ (light) and its images under twelve matrices $A + E$ with $\lVert E \rVert \le 0.2$ (dark, with their edges drawn thin), which all lie in the cone $C^u_{0.39}$ (dashed). (b) The stable cone $C^s$ and its images under the inverses of the same matrices, which all lie in $C^s_{0.45}$ (dashed).
:::

## The graph transform

Let $\Sigma$ be the set of the bounded maps $\sigma \colon E^u \to E^s$ with $\sigma(0) = 0$ and $\lVert \sigma(a) - \sigma(b) \rVert \le \lVert a - b \rVert$ for all $a, b$, with the distance $d(\sigma, \tau) = \sup_a \lVert \sigma(a) - \tau(a) \rVert$. A uniform limit of maps in $\Sigma$ lies in $\Sigma$, so $\Sigma$ is a closed subset of the Banach space of bounded continuous maps (@thm:nsp-ck-banach) and is complete. The graph of $\sigma$ is the set $\{ a + \sigma(a) : a \in E^u \}$. The difference of two of its points is $(a - b) + (\sigma(a) - \sigma(b))$, which lies in $C^u$.

::: lemma lem:stm-graph-image (The image of a graph)
Assume @eq:stm-small, and let $\sigma \in \Sigma$. The map $g(a) = f_u(a + \sigma(a))$ is a bijection of $E^u$ with $\lVert g(a) - g(b) \rVert \ge \mu \lVert a - b \rVert$, and $f$ maps the graph of $\sigma$ onto the graph of
$$ \Gamma \sigma = f_s \circ (I + \sigma) \circ g^{-1} , $$ {#eq:stm-graph-transform}
which lies in $\Sigma$ again.
:::

::: proof
The points $a + \sigma(a)$ and $b + \sigma(b)$ differ by a vector of $C^u$ with unstable part $a - b$, so part 1 of @prop:stm-cone-invariant gives $\lVert g(a) - g(b) \rVert \ge \mu \lVert a - b \rVert$, and $g$ is injective. To solve $g(a) = c$ for a given $c \in E^u$, write it as $a = A_u^{-1} \big( c - F_u(a + \sigma(a)) \big)$. The right side is a contraction in $a$ with the constant $\lambda \delta < 1$, so it has a solution by @thm:cmap-banach, and $g$ is onto. A point of $f(\text{graph } \sigma)$ is $f(a + \sigma(a)) = g(a) + f_s(a + \sigma(a))$, so with $c = g(a)$ it is $c + \Gamma\sigma(c)$, and $f(\text{graph } \sigma)$ is the graph of $\Gamma\sigma$.

Two points of this graph differ by a vector of $C^u$, by part 1 of @prop:stm-cone-invariant, so $\Gamma\sigma$ has the Lipschitz constant $1$. Since $f(0) = 0$ we have $g(0) = 0$ and $\Gamma\sigma(0) = f_s(0) = 0$. Finally $\lVert \Gamma\sigma(c) \rVert \le \lambda \sup \lVert \sigma \rVert + \sup \lVert F \rVert$, so $\Gamma\sigma$ is bounded.
:::

::: definition def:stm-graph-transform (Graph transform)
The map $\Gamma \colon \Sigma \to \Sigma$ of @eq:stm-graph-transform, which sends $\sigma$ to the map whose graph is the image under $f$ of the graph of $\sigma$, is the **graph transform** of $f$.
:::

## The unstable manifold

::: theorem thm:stm-unstable-manifold (Unstable manifold theorem)
Let $p$ be a hyperbolic fixed point of the $C^1$ diffeomorphism $f$, let $A = Df(p)$, and take the adapted norm of $A$. There are an $r > 0$, a $\mu > 1$ and a map $\sigma \colon \{ a \in E^u : \lVert a \rVert \le r \} \to E^s$ with $\sigma(0) = 0$ and the Lipschitz constant $1$ such that, for the ball $B_r = \{ x : \lVert x - p \rVert \le r \}$,
$$ W^u_{B_r}(p) = \{ p + a + \sigma(a) : \lVert a \rVert \le r \} , $$ {#eq:stm-local-graph}
and $\lVert f^{-k}(x) - p \rVert \le \mu^{-k} \lVert x - p \rVert$ for every $x \in W^u_{B_r}(p)$ and $k \ge 0$. The local stable set $W^s_{B_r}(p)$ is in the same way the graph of a map from the ball of radius $r$ in $E^s$ to $E^u$, on which $\lVert f^k(x) - p \rVert \le \mu^{-k} \lVert x - p \rVert$.
:::

We first prove a global version for $f = A + F$.

::: proposition prop:stm-global-graph (The global graph)
Assume @eq:stm-small. The graph transform is a contraction of $\Sigma$ with the constant $\lambda + 2\delta < 1$. Its fixed point $\sigma^*$ has a graph $W$ with $f(W) = W$, and $W$ is the set of the points $x$ whose backward orbit $(f^{-k}(x))_{k \ge 0}$ is bounded. For $x \in W$, $\lVert f^{-k}(x) \rVert \le \mu^{-k} \lVert x \rVert$.
:::

::: proof
Let $\sigma, \tau \in \Sigma$ with $d(\sigma, \tau) = d$, and let $c \in E^u$. Let $a = g^{-1}(c)$ for the map $g$ of $\sigma$, so that $x = a + \sigma(a)$ has $f(x) = c + \Gamma\sigma(c)$. Let $z = a + \tau(a)$, the point of the graph of $\tau$ over the same $a$, and write $f(z) = c' + \Gamma\tau(c')$. The difference $x - z = \sigma(a) - \tau(a)$ lies in $E^s$ and has norm at most $d$, so
$$ \lVert c - c' \rVert = \lVert F_u(x) - F_u(z) \rVert \le \delta d , \qquad \lVert \Gamma\sigma(c) - \Gamma\tau(c') \rVert = \lVert f_s(x) - f_s(z) \rVert \le (\lambda + \delta) d . $$
Since $\Gamma\tau$ has the Lipschitz constant $1$,
$$ \lVert \Gamma\sigma(c) - \Gamma\tau(c) \rVert \le \lVert \Gamma\sigma(c) - \Gamma\tau(c') \rVert + \lVert \Gamma\tau(c') - \Gamma\tau(c) \rVert \le (\lambda + 2\delta) \, d . $$
By @eq:stm-small, $\lambda + 2\delta < 1$, and @thm:cmap-banach gives the fixed point $\sigma^*$. Its graph $W$ satisfies $f(W) = W$ by @lem:stm-graph-image, and $0 \in W$ since $\sigma^*(0) = 0$.

Let $x \in W$. Since $f$ is injective and $f(W) = W$, the backward orbit $x_k = f^{-k}(x)$ stays in $W$. The points $x_{k+1}$ and $0$ of $W$ differ by a vector of $C^u$, so part 1 of @prop:stm-cone-invariant gives $\lVert (x_k)_u \rVert \ge \mu \lVert (x_{k+1})_u \rVert$. On $W$ the norm is the norm of the unstable part, since $\lVert \sigma^*(a) \rVert \le \lVert a \rVert$, so $\lVert x_k \rVert \le \mu^{-k} \lVert x \rVert$.

Let $x \notin W$, let $y = x_u + \sigma^*(x_u) \in W$, and let $x_k = f^{-k}(x)$, $y_k = f^{-k}(y)$. The difference $x - y$ is a nonzero vector of $E^s$, so it lies in $C^s$. By part 2 of @prop:stm-cone-invariant and induction on $k$, every $x_k - y_k$ lies in $C^s$ and $\lVert (x_k - y_k)_s \rVert \ge (\lambda + \delta)^{-k} \lVert x - y \rVert$, which is unbounded. Since $y_k \to 0$, the backward orbit of $x$ is unbounded.
:::

::: proof (of @thm:stm-unstable-manifold)
Move $p$ to $0$ and write $f(x) = Ax + F(x)$. Choose $\delta$ with @eq:stm-small. By @prop:hgr-cutoff there are a $\rho > 0$ and a bounded $\tilde F$ with the Lipschitz constant $\delta$ that agrees with $F$ on the ball of radius $\rho$. Let $\tilde f = A + \tilde F$, let $\sigma^*$ and $W$ be given by @prop:stm-global-graph for $\tilde f$, and choose $r > 0$ such that $B_r$ lies in that ball and in the domain of $f$. Let $\sigma$ be the restriction of $\sigma^*$ to the ball of radius $r$ in $E^u$.

If $x \in W \cap B_r$, then $\lVert \tilde f^{-k}(x) \rVert \le \mu^{-k} \lVert x \rVert \le r$, so the backward orbit of $x$ under $\tilde f$ stays in $B_r$, where $\tilde f = f$. It is the backward orbit under $f$, and $x \in W^u_{B_r}(0)$. Conversely, a backward orbit of $f$ that stays in $B_r$ is a backward orbit of $\tilde f$, since $\tilde f = f$ on $B_r$ and $\tilde f$ is injective. It is bounded, so $x \in W$. Hence $W^u_{B_r}(0) = W \cap B_r$. A point $a + \sigma^*(a)$ of $W$ has the norm $\lVert a \rVert$, so $W \cap B_r$ is the graph of $\sigma$, which is @eq:stm-local-graph.

For the stable set, apply this to $f^{-1}$. Its derivative $A^{-1}$ is hyperbolic with the unstable subspace $E^s$ and the stable subspace $E^u$, and the same adapted norm serves for it with the same $\lambda$.
:::

The proof is constructive: start with $\sigma_0 = 0$, whose graph is $E^u$, and apply $\Gamma$. After $k$ steps the graph is within $(\lambda + 2\delta)^k \sup \lVert \sigma_1 \rVert$ of $W$. In practice one does not compute $\Gamma\sigma$ on all of $E^u$, but pushes a short piece of $E^u$ forward, which is @alg:stm-unstable below.

::: figure fig:stm-graph-transform {fig=n10-stm-graph-transform width=0.62}
The graph transform of $f^{-1}(x, y) = (2x, \, \frac12 y + \frac72 x^2)$, whose unstable manifold at $0$ is the parabola $y = x^2$ of @prop:stm-parabola (accent). The graph $y = -x/2$ and its images under the graph transform, from light to dark, are $y = \sigma_k(x)$ with $\sigma_{k+1}(x) = \frac12 \sigma_k(x/2) + \frac78 x^2$. Arrows join a point of the first graph to its images.
:::

::: check chk:stm-graph-transform
1. For $A = \operatorname{diag}(\frac12, 2)$ and $F = 0$, find the graph transform of $\sigma(a) = ma$ with $|m| \le 1$, and its iterates.
2. In @prop:stm-cone-invariant, why is $\lVert v \rVert = \lVert v_u \rVert$ for $v \in C^u$?
3. For the map of @fig:stm-graph-transform, find $\sigma_1$ and $\sigma_2$ for $\sigma_0(x) = -x/2$, and show that $\sigma_k(x) \to x^2$.
:::
