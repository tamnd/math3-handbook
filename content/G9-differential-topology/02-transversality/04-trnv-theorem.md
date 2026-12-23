---
title: The transversality theorem
---

For a map $f \colon M \to \mathbb{R}^K$ the translates $f + \mathbf{s}$ form a transverse family. In a manifold $N$ we translate in $\mathbb{R}^K$ and push the result back to $N$. The **transversality homotopy theorem** moves $f$ everywhere. The **transversality extension theorem** keeps $f$ where it is good.

## The family

Let $N \subseteq \mathbb{R}^K$ be closed as a subset, with the retraction $\rho \colon U \to N$ of @lem:trnv-retraction. Let $f \colon X \to N$ be smooth and let $\delta \colon X \to (0, \infty)$ be continuous. Take the smooth $\eta > 0$ of @eq:trnv-eta: if $|u - f(x)| \leq \eta(x)$, then $u \in U$ and $|\rho(u) - f(x)| < \delta(x)$. Let $B$ be the open unit ball of $\mathbb{R}^K$ and
$$ F \colon X \times B \to N , \qquad F(x, \mathbf{s}) = \rho\bigl( f(x) + \eta(x) \mathbf{s} \bigr) . $$ {#eq:trnv-family}
Then $F(x, \mathbf{0}) = f(x)$. For a fixed $x$ the map $\mathbf{s} \mapsto F(x, \mathbf{s})$ is a submersion, since it is a similarity followed by $\rho$. So $F$ and $\partial F$ are submersions, and they are transverse to every submanifold of $N$.

::: theorem thm:trnv-homotopy (Transversality homotopy theorem) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $f \colon X \to N$ be smooth and let $Z_1, Z_2, \dots$ be finitely or countably many submanifolds of $N$. Let $\delta \colon X \to (0, \infty)$ be continuous. There is a smooth map $g \colon X \to N$, smoothly homotopic to $f$ by a homotopy $H$ with $|H(x, t) - f(x)| < \delta(x)$, such that $g$ and $\partial g$ are transverse to each $Z_i$.
:::

::: proof
By @thm:trnv-parametric the maps $F(\cdot, \mathbf{s})$ and $\partial F(\cdot, \mathbf{s})$ are transverse to each $Z_i$ for almost every $\mathbf{s} \in B$. Choose one such $\mathbf{s}$ and put $g = F(\cdot, \mathbf{s})$ and $H(x, t) = F(x, h(t) \mathbf{s})$ with the step $h$ of @lem:pou-step.
:::

A continuous $f$ first becomes smooth by @thm:trnv-whitney-approximation. The submanifolds $Z_i$ need not be closed and may meet each other.

## Keeping what is good

In many proofs a map is good on a closed set $C$ already, often on the boundary, and must not change there. First we need to know that it is good near $C$.

::: lemma lem:trnv-open-points (Good points form an open set) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $Z \subseteq N$ be a submanifold that is a closed subset, and let $f \colon X \to N$ be smooth. The set of the points of $X$ at which $f$ is transverse to $Z$ is open in $X$. The set of the points of $\partial X$ at which $\partial f$ is transverse to $Z$ is open in $\partial X$.
:::

::: proof
Let $f$ be transverse to $Z$ at $x$. If $f(x) \notin Z$, then $f$ misses $Z$ near $x$, since $Z$ is closed. If $f(x) \in Z$, take a submersion $\Phi \colon V \to \mathbb{R}^k$ with $Z \cap V = \Phi^{-1}(\mathbf{0})$ as in the proof of @thm:trnv-preimage-boundary. There $f$ is transverse to $Z$ at a point $x'$ of $f^{-1}(Z \cap V)$ exactly if $d(\Phi \circ f)_{x'}$ has the rank $k$. A linear map that is onto stays onto after a small change, so this holds for all $x'$ near $x$. The claim for $\partial f$ is the same claim for the manifold $\partial X$.
:::

::: theorem thm:trnv-extension (Transversality extension theorem) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $Z \subseteq N$ be a submanifold that is a closed subset, let $C \subseteq X$ be closed, and let $f \colon X \to N$ be smooth. Suppose that $f$ is transverse to $Z$ at the points of $C$, and $\partial f$ at the points of $C \cap \partial X$. Let $\delta \colon X \to (0, \infty)$ be continuous. There are a smooth $g \colon X \to N$ and a smooth homotopy $H$ from $f$ to $g$ with $|H(x, t) - f(x)| < \delta(x)$, such that

1. $g \pitchfork Z$ and $\partial g \pitchfork Z$;
2. $H(x, t) = f(x)$ for all $t$ and all $x$ in a neighbourhood of $C$, so $g = f$ there.
:::

@fig:trnv-extension shows the method on an interval: the push is switched off near $C$.

::: figure fig:trnv-extension {fig=g9-trnv-extension width=1.0}
A function $f$ on an interval $X$ with $Z = \{0\}$. (a) On $C$ the graph crosses the level $0$ at an angle. Outside $C$ it touches the level at one point. (b) The factor $\gamma$ is $0$ near $C$ and $1$ at a distance from $C$. (c) The function $g = f + s\gamma^2$ equals $f$ near $C$ and is transverse to $Z$ everywhere. The dashed curve is the graph of $f$.
:::

::: proof
By @lem:trnv-open-points the set $T$ of the points at which $f$ is transverse to $Z$ is open. The set $L$ of the points of $\partial X$ at which $\partial f$ is not transverse is closed in $\partial X$, so it is closed in $X$. Hence $O = T \setminus L$ is open, and $C \subseteq O$. Choose a smooth $\gamma \colon X \to [0, 1]$ that is $0$ on a neighbourhood of $C$ and $1$ on the closed set $X \setminus O$. With $F$ from @eq:trnv-family let
$$ G(x, \mathbf{s}) = F(x, \gamma(x)^2 \mathbf{s}) . $$ {#eq:trnv-family-fixed}
We show that $G$ and $\partial G$ are transverse to $Z$ on $X \times B$. If $\gamma(x) \neq 0$, then $\mathbf{s} \mapsto G(x, \mathbf{s})$ is a submersion, so $G$ and $\partial G$ are transverse at $(x, \mathbf{s})$ to every submanifold. If $\gamma(x) = 0$, then the derivative of $\gamma^2$ at $x$ is $0$, so $dG$ at $(x, \mathbf{s})$ sends $(v, \mathbf{w})$ to $df_x(v)$. Such an $x$ lies in $O$. So $f$ is transverse to $Z$ at $x$, and so is $\partial f$ if $x \in \partial X$. Hence $G$, and $\partial G$ in the second case, are transverse to $Z$ at $(x, \mathbf{s})$.

By @thm:trnv-parametric some $\mathbf{s} \in B$ gives $g = G(\cdot, \mathbf{s})$ with $g \pitchfork Z$ and $\partial g \pitchfork Z$. The homotopy is $H(x, t) = G(x, h(t) \mathbf{s})$. Where $\gamma = 0$, it is constant.
:::

::: corollary cor:trnv-fixed-boundary (The boundary stays fixed) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $Z \subseteq N$ be a submanifold that is a closed subset, and let $f \colon X \to N$ be smooth with $\partial f \pitchfork Z$. Then $f$ is smoothly homotopic to a map $g$ with $g \pitchfork Z$, by a homotopy that is constant near $\partial X$.
:::

::: proof
At a point of $\partial X$ the map $f$ is transverse to $Z$ since $\partial f$ is. So @thm:trnv-extension applies with $C = \partial X$.
:::

::: example ex:trnv-not-closed (Why $Z$ must be closed)
The function $f(x) = e^{-1/x^2} \sin(1/x)$, with $f(0) = 0$, is smooth on $\mathbb{R}$. It has local maxima with positive values as near $0$ as we like, and their values tend to $0$. Let $Z \subset \mathbb{R}$ be the set of these values. Its only limit point $0$ is not in $Z$, so $Z$ is a submanifold of dimension $0$, but it is not closed. Let $C = \{0\}$. Since $f(0) \notin Z$, the map $f$ is transverse to $Z$ at the points of $C$. But $f$ is not transverse to $Z$ at points as near $0$ as we like. So no map that agrees with $f$ near $C$ is transverse to $Z$. The first theorem of this section still applies: some map near $f$ is transverse to $Z$, and it differs from $f$ at points as near $0$ as we like.
:::

::: pitfall pit:trnv-homotopy-members (A transverse homotopy can pass through bad maps)
A homotopy $H$ can be transverse to $Z$ as a map on $X \times [0, 1]$ although some map $H(\cdot, t)$ is not. Take $H(x, t) = x^2 - \tfrac12 + t$ on $\mathbb{R}$ and $Z = \{0\}$. The derivative in $t$ is $1$, so $H \pitchfork Z$. But $H(x, \tfrac12) = x^2$ is not transverse to $Z$. This is the line of @fig:trnv-opening that moves through the vertex of the parabola. A count of points can change along such a homotopy, here from $2$ to $0$.
:::

::: check chk:trnv-theorem
1. Let $f \colon S^1 \to N$ be smooth and let $Z \subset N$ have codimension $2$. What does @thm:trnv-homotopy give?
2. Why does the proof of @thm:trnv-extension use $\gamma^2$ and not $\gamma$?
3. Let $f, g \colon M \to N$ be smooth maps that are both transverse to $Z$ and homotopic, and let $Z$ be closed. Find a homotopy that is transverse to $Z$ as a map on $M \times [0, 1]$.
:::
