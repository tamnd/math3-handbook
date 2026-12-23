---
title: The Švarc-Milnor lemma
---

The group $\mathbb{Z}^2$ moves the plane by translations. In @ex:qiso-plane we compared it with the plane by the points $(m, n)$, which are the images of $(0, 0)$ under these translations. The same comparison works for each group that acts well on a space. We say first what "well" means.

::: definition def:qiso-proper-space (Proper metric space)
A **proper metric space** is a metric space in which each closed ball $B(x, r)$ is compact.
:::

The spaces $\mathbb{R}^n$ are proper, and so is a graph with finite valences and edges of length $1$. The open interval $(0, 1)$ is not proper, since it is a closed ball in itself. A proper space is complete, since a Cauchy sequence lies in a ball.

::: definition def:qiso-geometric-action (Geometric action)
An action of a group $G$ on a metric space $X$ is a **geometric action** if

1. each $g \in G$ acts as an isometry;
2. for each ball $B$ there are only finitely many $g \in G$ with $gB \cap B \neq \emptyset$;
3. there is a compact set $K$ with $X = \bigcup_{g \in G} gK$.
:::

Property 2 says that the action is proper, and property 3 that it is cocompact. By property 2 the stabilizer of a point is finite, but it need not be trivial. A finitely generated group acts geometrically on its Cayley graph. A finite group acts geometrically on a point.

::: theorem thm:qiso-svarc-milnor (Švarc-Milnor lemma)
Let $X$ be a proper geodesic metric space, and let the group $G$ act geometrically on $X$. Then $G$ is finitely generated. For each $x_0 \in X$ and each word metric of $G$, the map $G \to X$, $g \mapsto g x_0$, is a quasi-isometry.
:::

This theorem is called the **Švarc-Milnor lemma**. The proof cuts a geodesic into steps of length $1$ and puts a point of the orbit beside each cut (@fig:qiso-lemma).

::: figure fig:qiso-lemma {fig=g17-qiso-lemma width=0.95}
The proof for $G = \mathbb{Z}^2$ on the plane, with $x_0 = (0, 0)$ and $g = (6, 3)$. The points $p_i$ on the segment have the distance $1$ from each other, except for the last step. Beside each $p_i$ is a point $g_i x_0$ with a distance of at most $D = \frac{\sqrt2}{2}$. The long arrows are the steps $s_i$.
:::

::: proof
The set $K$ of property 3 is compact, so it lies in a ball $B(x_0, D)$. Then each point of $X$ has a distance of at most $D$ from the orbit $G x_0$. Let
$$ S = \{ s \in G : s \neq 1, \; d(x_0, s x_0) \leq 2D + 1 \} . $$ {#eq:qiso-set}
For $s \in S$ the ball $B = B(x_0, 2D + 1)$ meets $sB$ in $s x_0$. So $S$ is finite by property 2.

Let $g \in G$ and $d = d(x_0, g x_0)$. If $d = 0$, then $g \in S \cup \{ 1 \}$. Let $d > 0$, and let $n$ be the integer with $d \leq n < d + 1$. On a geodesic from $x_0$ to $g x_0$ there are points $x_0 = p_0, p_1, \dots, p_n = g x_0$ with $d(p_{i-1}, p_i) \leq 1$. Choose $g_i \in G$ with $d(p_i, g_i x_0) \leq D$, where $g_0 = 1$ and $g_n = g$. Let $s_i = g_{i-1}^{-1} g_i$. Since $g_{i-1}$ acts as an isometry,
$$ d(x_0, s_i x_0) = d(g_{i-1} x_0, g_i x_0) \leq D + 1 + D . $$
So $s_i \in S \cup \{ 1 \}$ and $g = s_1 s_2 \cdots s_n$. Hence $S$ generates $G$, and $|g|_S \leq d(x_0, g x_0) + 1$ in both cases.

In the other direction, let $g = s_1 \cdots s_m$ with $m = |g|_S$ and $s_i \in S \cup S^{-1}$. The points $x_0, s_1 x_0, s_1 s_2 x_0, \dots$ have steps of length at most $2D + 1$, so $d(x_0, g x_0) \leq (2D + 1) |g|_S$. Both estimates together give
$$ |g^{-1}h|_S - 1 \leq d(g x_0, h x_0) \leq (2D + 1) \, |g^{-1}h|_S \qquad \text{for all } g, h \in G , $$ {#eq:qiso-orbit}
because $d(g x_0, h x_0) = d(x_0, g^{-1}h x_0)$. So the orbit map is a quasi-isometry with the constants $L = 2D + 1$ and $C = \max(1, D)$ for the metric of $S$. For another finite generating set use part 1 of @prop:qiso-first.
:::

Look where each hypothesis enters. The geodesic gives the steps, and so the finite generation: it is a result, not an assumption. Isometries move each step back to $x_0$. Property 2 makes $S$ finite. Property 3 puts the orbit near each point. That $X$ is proper was not used in the proof, because our property 2 speaks of balls. In a proper space property 3 is easy to check: it holds exactly if some closed ball meets each orbit.

::: example ex:qiso-hypotheses (What can go wrong)
The group $\mathbb{Z}$ acts on the plane by $n \cdot (x, y) = (x + n, y)$. Properties 1 and 2 hold, but no compact set meets each orbit, and the orbit of $(0, 0)$ is not near $(0, y)$ for large $y$. The group $\mathbb{R}$, seen without its topology, acts on the line by translations. Properties 1 and 3 hold, and 2 does not. This group is not finitely generated, since it is not countable.
:::

## The universal cover of a compact space

The main source of geometric actions is topology. The fundamental group acts on the universal cover, and we need a metric there. The length of a path $c \colon [0, 1] \to Y$ in a metric space is the supremum of the sums $\sum_i d(c(t_{i-1}), c(t_i))$ for $0 = t_0 < t_1 < \dots < t_n = 1$. It can be infinite.

::: corollary cor:qiso-universal-cover (Universal covers of compact spaces)
Let $Y$ be a compact geodesic space with a universal cover $q \colon X \to Y$. Define the length of a path $c$ in $X$ as the length of $q \circ c$, and let $d(x, x')$ be the infimum of the lengths of all paths from $x$ to $x'$. Then

1. $d$ is a metric for the topology of $X$, and $q$ is an isometry on each ball of a fixed radius;
2. $X$ is a proper geodesic space;
3. the deck group, which is isomorphic to $\pi_1(Y)$, acts geometrically on $X$.

So $\pi_1(Y)$ is finitely generated and quasi-isometric to $X$.
:::

::: proof
*A scale.* Write $B^\circ$ for open balls. They are path-connected in $Y$, since they contain a geodesic from the centre to each point. $Y$ is compact, so there is $\epsilon > 0$ such that each ball $B^\circ(y, \epsilon)$ is evenly covered. For $x \in X$ and $y = q(x)$ there is exactly one section $\sigma_x \colon B^\circ(y, \epsilon) \to X$ of $q$ with $\sigma_x(y) = x$, and its image is open in $X$.

Let $c$ be a path from $x$ to $x'$ of length less than $\epsilon$. Then $q \circ c$ stays in $B^\circ(y, \epsilon)$, so $c = \sigma_x \circ q \circ c$ by the unique lifting of paths, and $x' = \sigma_x(q(x'))$. In the other direction, let $d(y, y') < \epsilon$. The geodesic from $y$ to $y'$ has a lift to a path from $x$ to $\sigma_x(y')$ of the same length. Since paths in $Y$ are never shorter than the distance of their ends, we get
$$ d(x, x') < \epsilon \implies x' = \sigma_x(q(x')) \text{ and } d(x, x') = d(q(x), q(x')) , $$ {#eq:qiso-sheet}
and $\sigma_x$ maps $B^\circ(y, r)$ onto $B^\circ(x, r)$ for $r \leq \epsilon$.

*1.* The points at a finite distance from $x$ are a set that is open and has an open complement, by the balls just found. $X$ is connected, so $d$ is finite. It is symmetric and satisfies the triangle inequality. If $d(x, x') = 0$, then $x' = \sigma_x(q(x)) = x$ by @eq:qiso-sheet. The balls $\sigma_x(B^\circ(y, r))$ are a basis of neighbourhoods of $x$, so $d$ gives the topology of $X$. Two points of $B^\circ(x, \frac{\epsilon}{2})$ have a distance less than $\epsilon$, so $q$ keeps it.

*2.* The ball $B(x, \frac{\epsilon}{2})$ is the image under $\sigma_x$ of a closed ball in $Y$, so it is compact. Suppose that $B(x, R)$ is compact. Cover it by finitely many balls $B(z_i, \frac{\epsilon}{8})$ with $z_i \in B(x, R)$. Let $R < d(x, w) \leq R + \frac{\epsilon}{4}$. Take a path from $x$ to $w$ of length at most $R + \frac{3\epsilon}{8}$, and on it a point $z$ with $d(x, z) = R$. The part from $z$ to $w$ has a length of at most $\frac{3\epsilon}{8}$. If $z \in B(z_i, \frac{\epsilon}{8})$, then $w \in B(z_i, \frac{\epsilon}{2})$. So $B(x, R + \frac{\epsilon}{4})$ is a closed subset of a finite union of compact sets, and it is compact. By induction all balls are compact.

Let $d = d(x, x')$. For each $n$ take a path from $x$ to $x'$ of length less than $d + \frac1n$, and on it a point $m_n$ with $d(x, m_n) = \frac{d}{2}$. Then $d(m_n, x') \leq \frac{d}{2} + \frac1n$. A subsequence converges to a point $m$ with the distance $\frac{d}{2}$ from both ends. Repeat this with the two halves, and so on. We get points $\gamma(t)$ for all dyadic numbers $t \in [0, 1]$, and $d(\gamma(s), \gamma(t)) = |s - t| \, d$ by the triangle inequality. $X$ is complete, so $\gamma$ extends to $[0, 1]$, and it is a geodesic.

*3.* The balls of $Y$ are path-connected, so $Y$ is locally path-connected. The deck group $G$ is isomorphic to $\pi_1(Y)$ and transitive on each fibre (@thm:covr-deck-group). It preserves $q$, so it preserves lengths and $d$. Let $D$ be the diameter of $Y$ and $x_0 \in X$. For $x \in X$ the lift of a geodesic from $q(x)$ to $q(x_0)$ ends at a point $g x_0$ with $d(x, g x_0) \leq D$. So the compact ball $B(x_0, D)$ meets each orbit. Let $B = B(x, R)$ and $gB \cap B \neq \emptyset$. Then $d(x, gx) \leq 2R$. Different $g$ give different points $gx$ in one fibre, since a deck transformation with a fixed point is the identity. By @eq:qiso-sheet the points of a fibre have distances of at least $\epsilon$. A compact ball contains only finitely many such points, so property 2 holds. The rest is @thm:qiso-svarc-milnor.
:::

A compact connected Riemannian manifold, with its distance, is a compact geodesic space; G8 proves this. So its fundamental group is finitely generated and quasi-isometric to its universal cover. For the flat torus $\mathbb{R}^2/\mathbb{Z}^2$ this is @ex:qiso-plane. The next section does it for the other closed orientable surfaces, and it needs neither this corollary nor G8.

::: check chk:qiso-svarc-milnor
1. Which $D$, $S$ and $L$ does the proof of @thm:qiso-svarc-milnor give for $\mathbb{Z}$ on $\mathbb{R}$ and $x_0 = 0$, with the least $D$?
2. The circle has the diameter $\pi$ for the arc length. Find the largest $\epsilon$ that works in the proof of @cor:qiso-universal-cover.
3. Is the infinite cyclic group quasi-isometric to the universal cover of a compact annulus?
:::
