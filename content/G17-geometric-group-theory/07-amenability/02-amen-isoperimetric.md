---
title: The isoperimetric constant
---

From here on $S$ is a finite symmetric generating set of $G$. It may contain elements of order $2$, and it may contain $1$. For $x \in F$ and $y \notin F$ an edge joins $x$ and $y$ exactly if $y = xs$ for some $s \in S$, and then $s = x^{-1}y$ is unique. So
$$ |\partial F| = \big| \{ (x, s) : x \in F, \ s \in S, \ xs \notin F \} \big| = \sum_{s \in S} |Fs \setminus F| . $$ {#eq:amen-count}
The last form holds since $x \mapsto xs$ is a bijection from $\{ x \in F : xs \notin F \}$ to $Fs \setminus F$. An element $s$ of order $2$ gives one edge at each vertex, and $s = 1$ gives none.

::: definition def:amen-constant (Isoperimetric constant)
The **isoperimetric constant of a group** $G$ for $S$ is
$$ h(G, S) = \inf \Big\{ \frac{|\partial F|}{|F|} : F \subseteq G \text{ finite and nonempty} \Big\} . $$ {#eq:amen-constant}
:::

::: definition def:amen-group (Amenable group)
An **amenable finitely generated group** is a finitely generated group $G$ with $h(G, S) = 0$ for one finite symmetric generating set $S$.
:::

@thm:amen-invariant will show that the choice of $S$ is not important. For a finite group take $F = G$. No edge leaves this set, so $h(G, S) = 0$ and $G$ is amenable. In an infinite group each finite nonempty set has an edge that leaves it, since the Cayley graph is connected. Then $h(G, S) = 0$ means that there are finite sets $F_n$ with $|\partial F_n| / |F_n| \to 0$.

::: example ex:amen-first (Lattices and free groups)
By @ex:amen-square the group $\mathbb{Z}^2$ is amenable. For $F_2$ and the basis $a, b$ @prop:amen-tree-boundary gives $|\partial F| / |F| = 2 + 2c/|F| > 2$ for each $F$, and connected sets come as near to $2$ as we want. So $h = 2$. The infimum is not reached by a finite set.
:::

::: example ex:amen-lamplighter (The lamplighter group)
The elements of $L_2$ are pairs $(A, p)$ of a finite set $A$ of burning lamps and the position $p$ of the lamplighter (@def:wmet-lamplighter). Take $S = \{ a, t, t^{-1} \}$, where $a$ switches the lamp at $p$ and $t$ and $t^{-1}$ move one step. Let $F_n$ contain all $(A, p)$ with $A \subseteq \{ 0, \dots, n - 1 \}$ and $0 \leq p < n$. It has $n2^n$ elements. The generator $a$ does not leave $F_n$. The generator $t$ leaves it only from $p = n - 1$, and $t^{-1}$ only from $p = 0$. So $2 \cdot 2^n$ edges leave $F_n$, and the ratio is $\frac2n$ (@fig:amen-lamplighter). The group is amenable, although it has exponential growth (@ex:grow-lamplighter).
:::

::: figure fig:amen-lamplighter {fig=g17-amen-lamplighter width=1.0}
The set $F_3$ in the lamplighter group. A column is a set $A$ of burning lamps, and a row is a position $p$. The edges inside a column are steps, and the arcs in a row belong to the switch $a$. The dashed edges leave the set: one up and one down in each of the eight columns, so $16$ for $24$ elements.
:::

## Boundaries and neighbourhoods

For $m \geq 1$ let $N_m(F)$ be the set of the points at a distance of at most $m$ from $F$, and let $b(m) = |B(m)|$.

::: lemma lem:amen-thick (Edges and points)
Let $F \subseteq G$ be finite and nonempty, and let $m \geq 1$. Then
$$ \frac{|\partial F|}{|S|} \leq |N_1(F) \setminus F| \qquad \text{and} \qquad |N_m(F) \setminus F| \leq b(m) \, |\partial F| . $$
:::

::: proof
Each edge of $\partial F$ ends in a point of $N_1(F) \setminus F$, and a point has at most $|S|$ edges. This is the first inequality. For the second one let $y \in N_m(F) \setminus F$. A path of at most $m$ steps leads from a point of $F$ to $y$. It leaves $F$ for the last time on an edge of $\partial F$. Let $z \notin F$ be the end of this edge. Then $y = zg$ with $g \in B(m)$. So $y$ is determined by an edge of $\partial F$ and an element of $B(m)$.
:::

::: theorem thm:amen-invariant (Amenability is a quasi-isometry invariant)
Let $G$ and $H$ be finitely generated groups with finite symmetric generating sets $S$ and $T$. If $G$ and $H$ are quasi-isometric and $h(H, T) = 0$, then $h(G, S) = 0$. In particular, whether $h(G, S) = 0$ does not depend on $S$.
:::

::: proof
Let $f \colon G \to H$ be a quasi-isometry with the constants $(L, C)$, where $C \geq 1$ is an integer. Let $F \subseteq H$ be finite and nonempty. Put
$$ E = \{ x \in G : d(f(x), F) \leq C \} . $$

*The set $E$ is not small.* For each $y \in F$ there is $x \in G$ with $d(f(x), y) \leq C$, and this $x$ is in $E$. One $x$ is used for at most $b_H(C)$ points $y$. So $|E| \geq |F| / b_H(C)$, and $E$ is not empty.

*Fibres.* If $f(x) = f(x')$, then $d(x, x') \leq LC$ by the lower bound for a quasi-isometry. So each point of $H$ has at most $b_G(LC)$ preimages. In particular, $E$ is finite.

*The boundary.* Let $x \in E$ and $s \in S$ with $xs \notin E$. Then $f(xs) \notin F$. The distance of $f(x)$ and $f(xs)$ is at most $L + C$, so $f(xs)$ lies in $N_m(F) \setminus F$ for each integer $m \geq L + 2C$. For a fixed $s$ the point $xs$ determines $x$. With the fibres and @lem:amen-thick we get
$$ |\partial E| \leq |S| \, b_G(LC) \, |N_m(F) \setminus F| \leq |S| \, b_G(LC) \, b_H(m) \, |\partial F| . $$
Together, $|\partial E| / |E| \leq K \, |\partial F| / |F|$ with a constant $K$ that does not depend on $F$. So $h(G, S) \leq K \, h(H, T)$, which proves the first claim.

For two generating sets $S$ and $S'$ of $G$ the identity is a quasi-isometry between the two word metrics (@prop:qiso-first).
:::

So a subgroup $H$ of finite index in $G$ is amenable exactly if $G$ is, and the same holds for $G$ and $G/N$ with a finite normal subgroup $N$ (@prop:qiso-first). No group that is quasi-isometric to $\mathbb{Z}^n$ is quasi-isometric to a free group of rank $2$. The proof uses little about groups: finite balls whose size depends on the radius only.

::: proposition prop:amen-growth (Slow growth)
Let $\omega$ be the growth rate of $G$ for $S$. Then $\omega \geq 1 + h(G, S)/|S|$. So a finitely generated group of subexponential growth is amenable.
:::

::: proof
An edge that leaves the ball $B(n)$ ends in a point of length $n + 1$. So @lem:amen-thick gives $b(n + 1) - b(n) \geq |\partial B(n)| / |S| \geq b(n) \, h/|S|$, where $h = h(G, S)$. By induction $b(n) \geq (1 + h/|S|)^n$. If the growth is subexponential, then $\omega = 1$ and $h = 0$.
:::

So all finitely generated abelian groups are amenable, and also the Heisenberg group and Grigorchuk's group $\mathfrak{G}$, which has intermediate growth (@thm:grow-intermediate). The converse of @prop:amen-growth is false: the lamplighter group has exponential growth, and its balls are not the sets with a small ratio. For $F_2$ the bound says $\omega \geq \frac32$, and the truth is $\omega = 3$.

::: pitfall
A small ratio is a property of well-chosen sets. In $L_2$ the ratio $|\partial B(n)| / |B(n)|$ does not go to $0$, since $b(n + 1) - b(n) \leq |\partial B(n)|$ and $b(n) \geq \omega^n$ with $\omega > 1$. To show that a group is not amenable you must treat all finite sets.
:::

::: check chk:amen-isoperimetric
1. Let $S' = S \cup \{ 1 \}$. Compare $h(G, S')$ and $h(G, S)$.
2. Give a finite set $F$ in $\mathbb{Z} \times \mathbb{Z}/2$ with $|\partial F| / |F| = \frac1n$ for the generators $(\pm 1, 0)$ and $(0, 1)$.
3. Why does the proof of @thm:amen-invariant use the set $E$ and not the preimage $f^{-1}(F)$?
:::
