---
title: Hölder spaces
---

## The scale of spaces

The right spaces for this chapter are the **Hölder spaces** $C^{m,\gamma}(\bar U)$ of @def:esm-holder-space. A function in $C^{m,\gamma}(\bar U)$ has $m$ bounded derivatives, and $\partial^\alpha u$ with $|\alpha| = m$ is [[holder-continuous|Hölder continuous]] with the exponent $\gamma$. We write $[D^2 u]_\gamma$ for the largest of the seminorms $[\partial_{ij} u]_\gamma$, and $[u]_{\gamma; E}$ if the supremum is taken over points of a set $E$. In the same way $C^m(\bar U)$ is the space of the functions whose derivatives up to the order $m$ extend continuously to $\bar U$, with the sum of the suprema as the norm.

The seminorm knows about scales. For $v(x) = u(rx)$
$$ [v]_\gamma = r^\gamma \, [u]_\gamma , \qquad [D^2 v]_\gamma = r^{2+\gamma} \, [D^2 u]_\gamma , $$ {#eq:esc-seminorm-scaling}
where the seminorms on the left belong to the smaller or larger domain. All estimates of this chapter are proved on the unit ball and moved to other balls by this rule. @fig:esc-spaces shows how the spaces lie in each other.

::: figure fig:esc-spaces {fig=n11-esc-spaces width=0.8}
Spaces of functions on the unit ball, from the largest to the smallest. Next to each frame stands a function that lies in the larger space and not in the next smaller one.
:::

::: proposition prop:esc-rules (Rules in Hölder spaces)
Let $U$ be bounded and $0 < \gamma \le 1$.

1. $C^{m,\gamma}(\bar U)$ is a Banach space.
2. $[uv]_\gamma \le \sup |u| \, [v]_\gamma + \sup |v| \, [u]_\gamma$, and $\lVert uv \rVert_{C^{0,\gamma}} \le \lVert u \rVert_{C^{0,\gamma}} \lVert v \rVert_{C^{0,\gamma}}$. If $|u| \ge \delta > 0$, then $\big[ \frac1u \big]_\gamma \le \delta^{-2} [u]_\gamma$.
3. For $0 < \beta < \gamma$ we have $[u]_\beta \le \big( 2 \sup |u| \big)^{1 - \beta/\gamma} \, [u]_\gamma^{\beta/\gamma}$.
4. If $u_j$ are bounded in $C^{0,\gamma}(\bar U)$ and converge at each point to $u$, then $u \in C^{0,\gamma}(\bar U)$, and $[u]_\gamma \le \liminf_j [u_j]_\gamma$.
:::

::: proof
Part 4: let $j \to \infty$ in $|u_j(x) - u_j(y)| \le [u_j]_\gamma |x - y|^\gamma$ along a subsequence for which the seminorms converge to the lower limit.

Part 1: a Cauchy sequence $u_j$ converges with its derivatives up to the order $m$ uniformly to a function $u \in C^m(U)$. For $|\alpha| = m$ and fixed $j$ apply part 4 to $\partial^\alpha u_j - \partial^\alpha u_k$ as $k \to \infty$. So $[\partial^\alpha u_j - \partial^\alpha u]_\gamma$ is small for large $j$.

Part 2: write $u(x)v(x) - u(y)v(y) = u(x)(v(x) - v(y)) + v(y)(u(x) - u(y))$, and $\frac{1}{u(x)} - \frac{1}{u(y)} = \frac{u(y) - u(x)}{u(x)u(y)}$. The second claim follows since $\sup |uv| \le \sup |u| \sup |v|$.

Part 3: $|u(x) - u(y)| = |u(x) - u(y)|^{1 - \beta/\gamma} \, |u(x) - u(y)|^{\beta/\gamma} \le (2 \sup |u|)^{1 - \beta/\gamma} \, [u]_\gamma^{\beta/\gamma} \, |x - y|^\beta$.
:::

Smooth functions are not dense in $C^{0,\gamma}(\bar U)$ (@exr:esc-not-dense). So we cannot prove a theorem for smooth functions and pass to the limit in the norm. Part 4 is the replacement: bounds survive a limit, and convergence in the norm is not needed.

## Compactness and interpolation

::: proposition prop:esc-compact (Compact embeddings)
Let $U$ be a Lipschitz domain, $m \ge 0$ and $0 < \beta < \gamma \le 1$. Each sequence that is bounded in $C^{m,\gamma}(\bar U)$ has a subsequence that converges in $C^{m,\beta}(\bar U)$, and so also in $C^m(\bar U)$.
:::

::: proof
Let $|\alpha| < m$. The functions $\partial^\alpha u_j$ and their gradients are bounded. So $\partial^\alpha u_j$ is bounded in $W^{1,p}(U)$ for each $p$, and for $p > n$ in some $C^{0,\gamma'}(\bar U)$ by @thm:esm-embedding. For $|\alpha| = m$ the functions are bounded in $C^{0,\gamma}(\bar U)$. In both cases they are bounded and equicontinuous on the compact set $\bar U$. By @thm:asc-arzela-ascoli a subsequence converges uniformly, for all $|\alpha| \le m$ at once. The limits of the derivatives are the derivatives of the limit $u$. Apply part 3 of @prop:esc-rules to $\partial^\alpha u_j - \partial^\alpha u$ with $|\alpha| = m$: the supremum goes to $0$ and the seminorm $[\cdot]_\gamma$ is bounded. So $[\partial^\alpha u_j - \partial^\alpha u]_\beta \to 0$.
:::

The next lemma says that $\nabla u$ and $D^2 u$ are between $u$ and $[D^2 u]_\gamma$. They can be bounded by a small multiple of the higher one and a large multiple of the lower one.

::: lemma lem:esc-interpolation (Interpolation)
1. Let $G$ be the ball $B_1$ or the half-ball $B_1^+ = \{ x \in B_1 : x_n > 0 \}$, and let $G_r = rG$. There is a constant $C$ that depends only on $n$ and $\gamma$, such that for $0 < \delta \le r$ and all $u \in C^{2,\gamma}(\bar G_r)$
$$ \sup_{G_r} |\nabla u| \le \delta^{1+\gamma} [D^2 u]_\gamma + \frac{C}{\delta} \sup_{G_r} |u| , \qquad \sup_{G_r} |D^2 u| \le \delta^\gamma [D^2 u]_\gamma + \frac{C}{\delta^2} \sup_{G_r} |u| . $$ {#eq:esc-interpolation}
2. Let $U$ be a Lipschitz domain. For each $\varepsilon > 0$ there is a constant $C_\varepsilon$ with $\lVert u \rVert_{C^2(\bar U)} \le \varepsilon [D^2 u]_\gamma + C_\varepsilon \sup_U |u|$ for all $u \in C^{2,\gamma}(\bar U)$.
:::

::: proof
*Part 2.* Suppose that it is false for some $\varepsilon$. Then there are $u_j$ with $\lVert u_j \rVert_{C^2(\bar U)} = 1$ and $1 > \varepsilon [D^2 u_j]_\gamma + j \sup |u_j|$. So $u_j$ is bounded in $C^{2,\gamma}(\bar U)$. By @prop:esc-compact a subsequence converges in $C^2(\bar U)$ to some $u$ with $\lVert u \rVert_{C^2(\bar U)} = 1$. But $\sup |u_j| < \frac1j$, so $u = 0$. This is a contradiction.

*Part 1.* For $\delta = r = 1$ use part 2 on $U = G$ with a small $\varepsilon$ that depends only on $n$. With @eq:esc-seminorm-scaling the inequalities follow for $\delta = r$ and each $r > 0$, also on the translates of $G_r$. Now let $\delta < r$ and $x \in G_r$. The set $G_r$ is convex. So it contains the set $G' = \{ x + \frac\delta r (y - x) : y \in G_r \}$, which is a translate of $G_\delta$ with $x \in G'$. The inequality for $G'$ gives the bound at $x$.
:::

The proof of part 2 gives no value for $C_\varepsilon$. For an interval one can compute one (@exr:esc-interpolation-line). Part 1 needs no value either, because scaling shows how $C_\varepsilon$ grows as $\varepsilon \to 0$.

::: check chk:esc-spaces
1. For which $\gamma$ and $m$ is $|x|^{5/2}$ in $C^{m,\gamma}(\bar B_1)$?
2. Suppose that $[u]_\gamma < \infty$ with some $\gamma > 1$ on a connected open set. What is $u$?
3. Check that the two inequalities @eq:esc-interpolation have the right scaling under $u(x) \to u(\lambda x)$.
4. Which part of the proof of @prop:esc-compact fails for $\beta = \gamma$?
:::
