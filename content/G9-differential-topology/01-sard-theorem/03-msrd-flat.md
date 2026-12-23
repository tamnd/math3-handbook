---
title: Functions that vanish on a set
---

Let $f$ be a function of class $C^k$ on the plane that vanishes on a set $A$. How small is $f$ near a point of $A$? Take $f(x, y) = y$ and let $A$ be the line $y = 0$. Then $f$ is as large as the distance from $A$, but if we walk on $A$, then $f$ is $0$. On the other hand, take $A = C \times C$ with the Cantor set $C$ of @fig:msrd-opening. A function that vanishes on this set has both partial derivatives equal to $0$ on it, because each point of $A$ is a limit of points of $A$ in both directions. By repetition $f$ and all its derivatives up to order $k$ vanish on $A$.

In general a set is a mixture. The lemma of this section, due to A. P. Morse, separates the two kinds of points [@morse1939]. We follow the form of the proof that Norton gives [@norton1986].

## The lemma

Let $B \subseteq \mathbb{R}^d$ be a compact ball of positive radius and $U \subseteq \mathbb{R}^m$ open. A $C^1$ embedding of $B$ into $U$ is a map $\psi \colon B \to U$ that extends to an injective map of class $C^1$ on a neighbourhood of $B$, with injective derivatives.

::: lemma lem:msrd-flat (Morse's decomposition lemma) {lean="none: Mathlib has no decomposition lemma of this kind"}
Let $m, k \geq 0$ be integers, let $U \subseteq \mathbb{R}^m$ be open and $A \subseteq U$ any subset. Then there are a countable set $A_0$ and at most countably many sets $A_1, A_2, \dots$ with $A = A_0 \cup A_1 \cup A_2 \cup \cdots$. For each $i \geq 1$ there is a $C^1$ embedding $\psi_i \colon B_i \to U$ of a compact ball $B_i$ of dimension $m_i$ with $1 \leq m_i \leq m$ and $A_i \subseteq \psi_i(B_i)$. They have this property. Let $f \colon U \to \mathbb{R}$ be of class $C^k$ and $f = 0$ on $A$. Then for each $i$ and each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ |f(\psi_i(x))| \leq \varepsilon |x - y|^k \qquad \text{for all } x, y \in B_i \text{ with } \psi_i(y) \in A_i \text{ and } |x - y| < \delta . $$ {#eq:msrd-flat}
:::

This is **Morse's decomposition lemma**. The pieces depend on $A$ and $k$, but not on $f$. In @fig:msrd-flat a piece lies on a curve.

::: figure fig:msrd-flat {fig=g9-msrd-flat width=0.95}
(a) A set $A$ with a part in a curve $\psi(B)$. (b) A function $f$ with $f = 0$ on $A$, along the curve. Near each point $y$ of the piece the graph stays between $-\varepsilon|x - y|^k$ and $\varepsilon|x - y|^k$.
:::

::: proof
The proof removes one dimension or one derivative at a time. At some points of $A$ a function that vanishes on $A$ has a derivative that is not $0$. There $A$ lies in a graph, and we lose one dimension. At the other points all first derivatives vanish, and we lose one derivative.

Let $P(m, k)$ be the claim for the numbers $m$ and $k$ and for all $U$ and $A$. For $k = 0$ we read $|x - y|^0$ as $1$.

*The case $m = 0$.* Then $U$ has at most one point, and $A_0 = A$.

*The case $k = 0$, $m \geq 1$.* The open set $U$ is a union of countably many compact balls $B_i \subseteq U$. Let $\psi_i$ be the inclusion and $A_i = A \cap B_i$. A continuous function $f$ is uniformly continuous on $B_i$, and $f(y) = 0$ for $y \in A_i$. This is @eq:msrd-flat.

*The step.* Let $m, k \geq 1$, and suppose that $P(m-1, k)$ and $P(m, k-1)$ hold. Let $\mathcal{F}$ be the set of the functions of class $C^k$ on $U$ that vanish on $A$. Let $A'$ be the set of the points $p \in A$ with $dg_p \neq 0$ for some $g \in \mathcal{F}$, and let $A'' = A \setminus A'$. We decompose both.

*Points of $A'$.* Let $p \in A'$ and take $g \in \mathcal{F}$ with $dg_p \neq 0$. All points of $A$ are zeros of $g$. If $m = 1$, then $g$ is injective near $p$, so $p$ is an isolated point of $A$. The set of the isolated points of $A$ is countable, because $\mathbb{R}$ is second countable, and we put these points into $A_0$. Let $m \geq 2$. By the implicit function theorem (@thm:implicit-function) there are a neighbourhood $V$ of $p$ in $U$, an open set $W \subseteq \mathbb{R}^{m-1}$ and a function $h \colon W \to \mathbb{R}$ of class $C^k$ for which the following holds. After a permutation of the coordinates, the zeros of $g$ in $V$ are the points $(w, h(w))$ with $w \in W$. So $\varphi(w) = (w, h(w))$ is an injective map $W \to U$ of class $C^k$ with an injective derivative, and $A \cap V \subseteq \varphi(W)$. Each subset of $\mathbb{R}^m$ is a [[lindelof-space|Lindelöf space]]. So countably many of these sets $V$ cover $A'$, and it is enough to decompose one set $A \cap V$.

Now apply $P(m-1, k)$ to $W$ and the set $E = \varphi^{-1}(A)$. It gives a countable set $E_0$, pieces $E_i$ and $C^1$ embeddings $\chi_i \colon B_i \to W$. We take $\varphi(E_0)$ as a countable set, the pieces $\varphi(E_i) \subseteq A$ and the maps $\psi_i = \varphi \circ \chi_i$. The map $\chi_i$ extends to a neighbourhood of $B_i$, and a smaller neighbourhood goes into $W$. So $\psi_i$ is a $C^1$ embedding.

Let $f \in \mathcal{F}$. Then $f \circ \varphi$ is of class $C^k$ on $W$ and vanishes on $E$. So @eq:msrd-flat holds for $f \circ \varphi$, $\chi_i$ and $E_i$. We have $(f \circ \varphi)(\chi_i(x)) = f(\psi_i(x))$. As $\varphi$ is injective, $\chi_i(y) \in E_i$ means the same as $\psi_i(y) \in \varphi(E_i)$. So this is the estimate @eq:msrd-flat for $f$, $\psi_i$ and the piece $\varphi(E_i)$.

*Points of $A''$.* Apply $P(m, k-1)$ to $U$ and the set $A''$. It gives a countable set and pieces $D_i \subseteq A''$ with $C^1$ embeddings $\psi_i \colon B_i \to U$. We show that these pieces also satisfy @eq:msrd-flat for the exponent $k$. Let $f \in \mathcal{F}$. By the definition of $A''$ the partial derivatives $\partial_1 f, \dots, \partial_m f$ vanish on $A''$. They are of class $C^{k-1}$. Let $\varepsilon > 0$. For each $i$ there is a $\delta > 0$ with
$$ |\partial_j f(\psi_i(z))| \leq \varepsilon |z - y|^{k-1} \qquad \text{for } z, y \in B_i, \ \psi_i(y) \in D_i, \ |z - y| < \delta \text{ and all } j . $$ {#eq:msrd-flat-gradient}
Let $x, y \in B_i$ with $\psi_i(y) \in D_i$ and $|x - y| < \delta$. The ball $B_i$ is convex, so the points $z_t = y + t(x - y)$ with $0 \leq t \leq 1$ lie in $B_i$, and $|z_t - y| = t|x - y|$. The function $F(t) = f(\psi_i(z_t))$ is of class $C^1$. Let $\Lambda$ be the maximum of the norm of the derivative of $\psi_i$ on $B_i$. By the chain rule and @eq:msrd-flat-gradient,
$$ |F'(t)| \leq \sqrt{m} \, \varepsilon |z_t - y|^{k-1} \cdot \Lambda |x - y| \leq \sqrt{m} \, \Lambda \varepsilon |x - y|^k . $$ {#eq:msrd-flat-integral}
Since $F(0) = f(\psi_i(y)) = 0$, integration from $0$ to $1$ gives $|f(\psi_i(x))| \leq \sqrt{m} \, \Lambda \varepsilon |x - y|^k$. The factor $\sqrt{m} \, \Lambda$ depends only on $m$ and $i$, and $\varepsilon$ is arbitrary. This is @eq:msrd-flat.

By induction on $m$, and for each $m$ on $k$, the lemma holds.
:::

::: pitfall pit:msrd-c1-parameter (The embeddings are only of class C¹)
Taylor's formula for $f \circ \psi_i$ does not prove @eq:msrd-flat. The map $\psi_i$ is a composition of graphs whose classes run from $C^k$ down to $C^1$. So $f \circ \psi_i$ is in general only of class $C^1$. The proof takes one derivative at a time and uses the chain rule only once for each.
:::

::: example ex:msrd-flat-mixture (A comb)
Let $A = C \times \mathbb{R}$ with a Cantor set $C$. A function $f$ of class $C^1$ that vanishes on $A$ has $\partial_y f = 0$ on $A$, since $A$ consists of vertical lines. It also has $\partial_x f = 0$ on $A$, since no point of $C$ is isolated. So $A' = \varnothing$, and the pieces are discs in the plane. Each line would be a natural piece, but there are uncountably many lines.
:::

::: check chk:msrd-flat
1. Let $A$ be the union of the two coordinate axes in $\mathbb{R}^2$ and $k = 1$. Find $A'$ and $A''$.
2. Let $m = 1$ and $k = 2$. Describe the pieces for $A = K$ and for $A = \mathbb{Z}$.
3. Where does the proof use that the balls $B_i$ are convex?
:::
