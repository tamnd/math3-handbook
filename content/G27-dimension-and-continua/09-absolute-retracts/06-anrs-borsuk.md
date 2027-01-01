---
title: Borsuk's homotopy extension theorem
---

A CW pair has the homotopy extension property for all target spaces. For ANR targets the same holds for each closed set of a metrizable space.

::: theorem thm:anrs-homotopy-extension (Borsuk's homotopy extension theorem) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Let $X$ be metrizable, let $A \subseteq X$ be closed and let $Y$ be an ANR. Let $f \colon X \to Y$ be a map and let $h \colon A \times I \to Y$ be a homotopy with $h(a, 0) = f(a)$ for $a \in A$. Then there is a homotopy $H \colon X \times I \to Y$ with $H(x, 0) = f(x)$ for $x \in X$ and $H = h$ on $A \times I$.
:::

This result is **Borsuk's homotopy extension theorem**. The proof has a plan in four lines. The set $Z = X \times \{ 0 \} \cup A \times I$ is closed, and $f$ and $h$ form one map on it. Since $Y$ is an ANR, this map extends to an open set $U \supseteq Z$. By compactness of $I$ there is an open set $N \supseteq A$ with $N \times I \subseteq U$. A function $u$ that is $1$ on $A$ and $0$ off $N$ slows the time down outside $A$.

::: proof
The space $X \times I$ is metrizable, and $Z$ is closed in it as the union of two closed sets. Let $g = f$ on $X \times \{ 0 \}$ and $g = h$ on $A \times I$. The two maps agree on $A \times \{ 0 \}$, so $g \colon Z \to Y$ is continuous (@thm:tmap-pasting). By @thm:anrs-ar-ae the map $g$ extends to $G \colon U \to Y$ on an open set $U$ of $X \times I$ with $Z \subseteq U$.

For each $a \in A$ the set $\{ a \} \times I$ lies in $U$, so the tube lemma (@thm:tcpt-tube) gives an open set $N_a \ni a$ with $N_a \times I \subseteq U$. Let $N$ be the union of the sets $N_a$. Then $N$ is open, $A \subseteq N$ and $N \times I \subseteq U$ (@fig:anrs-borsuk).

Fix a metric $d$ on $X$ and let
$$ u(x) = \frac{d(x, X \setminus N)}{d(x, A) + d(x, X \setminus N)} \qquad (x \in X) . $$
The denominator is positive, since the closed sets $A$ and $X \setminus N$ are disjoint. If $A = \emptyset$ take $u = 0$, and if $N = X$ take $u = 1$. Then $u \colon X \to I$ is continuous, $u = 1$ on $A$ and $u = 0$ on $X \setminus N$.

Put $H(x, s) = G(x, u(x) s)$. The point $(x, u(x) s)$ lies in $U$: for $x \in N$ since $N \times I \subseteq U$, and for $x \notin N$ since $(x, 0) \in Z$. So $H$ is a continuous map $X \times I \to Y$. We have $H(x, 0) = G(x, 0) = f(x)$, and for $a \in A$ we have $H(a, s) = G(a, s) = h(a, s)$.
:::

::: figure fig:anrs-borsuk {fig=g27-anrs-borsuk width=0.85}
The product $X \times I$ with $X$ an interval drawn across and $I$ drawn upwards. The closed set $Z = X \times \{ 0 \} \cup A \times I$ is dark, the open set $U$ on which the map extends is light grey, and the tube $N \times I$ round $A \times I$ is shaded. The dashed curve is the graph of $u$. The extension $H$ follows $G$ at the height $u(x) s$, which is $0$ outside $N$.
:::

Compare @thm:cw-hep. There the pair $(X, A)$ is a CW pair and $Y$ is any space. Here $A$ is any closed set of a metrizable space, for example $\{ 0 \} \cup \{ 1/n : n \ge 1 \} \subseteq I$, which is no subcomplex of a CW structure on $I$. The price is that $Y$ must be an ANR.

The same retraction $r \colon W \to Y$ as in @sec:anrs-examples shows that maps into an ANR that are close are homotopic. For an open cover $\mathcal{V}$ of $Y$, two maps $f, g \colon T \to Y$ are $\mathcal{V}$-close when for each $t \in T$ some member of $\mathcal{V}$ contains both $f(t)$ and $g(t)$.

::: proposition prop:anrs-close-maps (Close maps are homotopic) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Let $Y$ be an ANR.

1. There is an open cover $\mathcal{V}$ of $Y$ such that for each space $T$, any two $\mathcal{V}$-close maps $f, g \colon T \to Y$ are homotopic.
2. If $Y$ is compact with a metric $d$, then there is $\varepsilon > 0$ such that any two maps $f, g \colon T \to Y$ with $d(f(t), g(t)) < \varepsilon$ for all $t \in T$ are homotopic.
:::

::: proof
For $Y = \emptyset$ take $\mathcal{V} = \emptyset$ and $\varepsilon = 1$. Otherwise, as in the proof of @prop:anrs-locally-contractible, take $Y \subseteq W \subseteq C$ with a retraction $r \colon W \to Y$, where $j$ is the isometry of @thm:anrs-ar-ae for the metric $d$. For each $y \in Y$ choose $\varepsilon_y > 0$ with $B_C(y, \varepsilon_y) \subseteq W$, and let $V_y = Y \cap B_C(y, \varepsilon_y)$.

*Part 1.* Let $\mathcal{V} = (V_y)_{y \in Y}$. If $f(t)$ and $g(t)$ lie in $V_y$, then the segment between them lies in the convex ball $B_C(y, \varepsilon_y) \subseteq W$. So $H(t, s) = r((1 - s) f(t) + s g(t))$ is defined, and it is continuous as a composite of maps. It is a homotopy from $r \circ f = f$ to $r \circ g = g$.

*Part 2.* Since $Y$ is compact, the cover $\mathcal{V}$ has a Lebesgue number $\varepsilon > 0$ (@thm:cpt-lebesgue-number). If $d(f(t), g(t)) < \varepsilon$, then the set $\{ f(t), g(t) \}$ has diameter less than $\varepsilon$, so it lies in a member of $\mathcal{V}$. Now apply part 1.
:::

::: check chk:anrs-borsuk
1. Let $Y$ be an ANR, $A \subseteq X$ closed and $f, f' \colon A \to Y$ homotopic maps. Show that if $f$ extends over $X$, then so does $f'$.
2. In the proof, why must $u$ be $0$ outside $N$?
3. Which $\varepsilon$ does part 2 of @prop:anrs-close-maps give for $Y = S^1 \subseteq \mathbb{R}^2$ with the distance of $\mathbb{R}^2$, if you use the straight segment and $x \mapsto x / |x|$ in place of $r$?
:::
