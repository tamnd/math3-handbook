---
title: Pullbacks and pushouts
---

A product of $X$ and $Y$ takes all pairs. Often we want only the pairs that agree somewhere: the points $x$ and $y$ with $f(x) = g(y)$ for two maps $f \colon X \to Z$ and $g \colon Y \to Z$. This is a pullback. Its dual glues two objects along a third, and gives the wedge sums and the adjunction spaces of G1.

## Pullbacks

::: definition def:lim-pullback (Pullback and pushout)
Let $f \colon X \to Z$ and $g \colon Y \to Z$ be morphisms of a category. A **pullback square** of $f$ and $g$ is an object $P$ with morphisms $p_1 \colon P \to X$ and $p_2 \colon P \to Y$ such that $f \circ p_1 = g \circ p_2$, and such that the following holds. For each $T$ with morphisms $a \colon T \to X$ and $b \colon T \to Y$ with $f \circ a = g \circ b$, there is exactly one $u \colon T \to P$ with $p_1 \circ u = a$ and $p_2 \circ u = b$.

Dually, let $f \colon A \to B$ and $g \colon A \to C$. A **pushout square** of $f$ and $g$ is an object $S$ with morphisms $j_1 \colon B \to S$ and $j_2 \colon C \to S$ such that $j_1 \circ f = j_2 \circ g$. Also, each pair $b \colon B \to T$, $c \colon C \to T$ with $b \circ f = c \circ g$ must factor as $b = v \circ j_1$ and $c = v \circ j_2$ for exactly one $v \colon S \to T$.
:::

::: lean def:lim-pullback
:::

We write $X \times_Z Y$ for the object $P$, and call it the fibre product of $f$ and $g$. We write $B \sqcup_A C$ for the object $S$. In a drawing, a small corner mark at $P$ says that the square is a pullback. @fig:lim-pullback draws the square and a fibre product of finite sets.

::: figure fig:lim-pullback {fig=f6-lim-pullback width=0.9}
Left: the pullback square of $f \colon X \to Z$ and $g \colon Y \to Z$, with the corner mark at $X \times_Z Y$. A pair $a \colon T \to X$, $b \colon T \to Y$ with $f a = g b$ factors through it by exactly one map, dashed. Right: $X = \{0, 1, 2, 3\}$, $Y = \{0, 1, 2\}$ and $Z = \{0, 1\}$, with $f$ and $g$ the remainders mod $2$. The fibre product is the set of the pairs $(x, y)$ with $f(x) = g(y)$, the six accent points of the grid $X \times Y$. The program computes it, and checks its property against all pairs of maps from sets $T$ with at most two elements.
:::

::: example ex:lim-pullbacks (Pullbacks of sets)
1. *Fibre products.* In $\mathsf{Set}$, the set $X \times_Z Y = \{(x, y) \in X \times Y : f(x) = g(y)\}$ with the two projections is a pullback. The proof is that of @ex:lim-equalizers: it is the equalizer of $f \circ p_1$ and $g \circ p_2$ on $X \times Y$. In $\mathsf{Grp}$ it is a subgroup of the direct product, and in $\mathsf{Top}$ it is a subspace of the product space.
2. *Fibres.* Let $Y = \{z\}$ be a point of $Z$, with $g$ its inclusion. Then $X \times_Z Y$ is the set of the pairs $(x, z)$ with $f(x) = z$, a copy of the fibre $f^{-1}(z)$. This is the reason for the name.
3. *Inverse images and intersections.* Let $g$ be the inclusion of a subset $Y \subseteq Z$. Then $X \times_Z Y$ is a copy of the inverse image $f^{-1}(Y)$, with $p_1$ its inclusion. If $f$ is also an inclusion $X \subseteq Z$, the fibre product is $X \cap Y$.
4. *Products.* If $Z$ is terminal, then $f \circ a = g \circ b$ holds for all $a$ and $b$, and a pullback is a product $X \times Y$.
:::

For the parity maps of @fig:lim-pullback, the pairs $(x, y)$ with $x \equiv y \pmod 2$ are $(0, 0)$, $(0, 2)$, $(2, 0)$, $(2, 2)$, $(1, 1)$ and $(3, 1)$. In general, $|X \times_Z Y| = \sum_{z \in Z} |f^{-1}(z)| \, |g^{-1}(z)|$, here $2 \cdot 2 + 2 \cdot 1 = 6$.

## The pasting lemma

Pullback squares combine well. Consider two squares side by side, as in @fig:lim-pasting:
$$ \begin{array}{ccccc} A & \xrightarrow{\ a\ } & B & \xrightarrow{\ b\ } & C \\ \downarrow x & & \downarrow y & & \downarrow z \\ D & \xrightarrow{\ d\ } & E & \xrightarrow{\ e\ } & F \end{array} $$
Assume that both squares commute, $y \circ a = d \circ x$ and $z \circ b = e \circ y$. Then the outer rectangle commutes too, with top $b \circ a$ and bottom $e \circ d$.

::: proposition prop:lim-pasting (The pasting lemma)
In the diagram above, assume that the right square is a pullback. Then the left square is a pullback exactly when the outer rectangle is a pullback.
:::

::: proof
First let the left square be a pullback. Let $s \colon T \to D$ and $t \colon T \to C$ satisfy $e \circ d \circ s = z \circ t$. The pair $d \circ s$, $t$ commutes over $F$, and the right square is a pullback. So there is exactly one $m \colon T \to B$ with $y \circ m = d \circ s$ and $b \circ m = t$. The pair $s$, $m$ commutes over $E$, so there is exactly one $n \colon T \to A$ with $x \circ n = s$ and $a \circ n = m$. Then $x \circ n = s$ and $b \circ a \circ n = t$, so $n$ is a factorization. If $n'$ is another one, then $a \circ n'$ satisfies the two equations of $m$, so $a \circ n' = m$, and then $n' = n$ by the left square.

Now let the outer rectangle be a pullback. Let $s \colon T \to D$ and $m \colon T \to B$ satisfy $d \circ s = y \circ m$. Then $e \circ d \circ s = e \circ y \circ m = z \circ b \circ m$. So there is exactly one $n \colon T \to A$ with $x \circ n = s$ and $b \circ a \circ n = b \circ m$. We need $a \circ n = m$. Both $a \circ n$ and $m$ are morphisms $T \to B$, with the same composite with $b$, and with the same composite with $y$, since $y \circ a \circ n = d \circ x \circ n = d \circ s = y \circ m$. The right square is a pullback, so the factorization of the pair $(d \circ s, b \circ m)$ through $B$ is unique, and $a \circ n = m$. A second $n'$ with $x \circ n' = s$ and $a \circ n' = m$ also satisfies the equations of the rectangle, so $n' = n$.
:::

::: lean prop:lim-pasting
:::

::: figure fig:lim-pasting {fig=f6-lim-pasting width=0.85}
The pasting lemma. Left: two squares side by side, each a pullback, with the corner marks at $A$ and $B$. Right: the outer rectangle, which is then a pullback too. The program takes $300$ random maps $d \colon D \to E$, $e \colon E \to F$ and $z \colon C \to F$ of sets with at most four elements. It forms $B = E \times_F C$ and $A = D \times_E B$ as sets of pairs, and checks that $(p, (q, r)) \mapsto (p, r)$ is a bijection from $A$ to $D \times_F C$. On the same data it checks the other half: when the rectangle and the right square are pullbacks, the left square is one.
:::

The lemma needs the right square to be a pullback. Let $C = E = F$ be one point, and let $B$ be two points, with $b$ and $y$ the only maps. Let $A = D$ be one point, with $x$ the identity and $a$ either map to $B$. The outer rectangle is a pullback, since $D \times_F C$ is one point. The left square is not, since $D \times_E B$ has two points.

A first use of pullbacks: a pullback of a monomorphism is a monomorphism.

::: proposition prop:lim-mono-pullback (Pullbacks keep monomorphisms)
Let $g \colon Y \to Z$ be a monomorphism, let $f \colon X \to Z$ be any morphism, and let $(P, p_1, p_2)$ be a pullback of $f$ and $g$. Then $p_1 \colon P \to X$ is a monomorphism.
:::

::: proof
Let $u, u' \colon T \to P$ satisfy $p_1 \circ u = p_1 \circ u'$. Then
$$ g \circ p_2 \circ u = f \circ p_1 \circ u = f \circ p_1 \circ u' = g \circ p_2 \circ u' . $$
Since $g$ is a monomorphism, $p_2 \circ u = p_2 \circ u'$. So $u$ and $u'$ are two factorizations of the pair $(p_1 \circ u, p_2 \circ u)$ through $P$, and they are equal.
:::

::: lean prop:lim-mono-pullback
:::

In $\mathsf{Set}$ this says that the inverse image of a subset is a subset, as in @ex:lim-pullbacks. The dual statement says that a pushout of an epimorphism is an epimorphism.

## Pushouts

A pushout glues $B$ and $C$ along the images of $A$. The constructions of @sec:lim-equalizers compute it: it is the coequalizer of $\iota_1 \circ f$ and $\iota_2 \circ g$, two morphisms from $A$ to the coproduct $B \sqcup C$.

::: example ex:lim-pushouts (Pushouts of sets, spaces and groups)
1. *Sets.* In $\mathsf{Set}$, $B \sqcup_A C$ is the quotient of $B \sqcup C$ by the equivalence relation generated by $f(a) \sim g(a)$ for $a \in A$. If $f$ and $g$ are inclusions of a common subset $A$, it is the union of $B$ and $C$ with $A$ counted once.
2. *Wedge sums.* Let $X$ and $Y$ be spaces with points $x_0$ and $y_0$, and let $A = \{\ast\}$ map to $x_0$ and to $y_0$. The pushout in $\mathsf{Top}$ is the quotient of $X \sqcup Y$ that glues $x_0$ to $y_0$. This is the [[wedge-sum|wedge sum]] $X \vee Y$ (G1, @def:spq-wedge). For two circles it is the figure eight of @fig:lim-pushout.
3. *Adjunction spaces.* Let $A \subseteq X$ be closed, and let $f \colon A \to Y$ be continuous. The pushout of the inclusion $A \to X$ and of $f$ is the quotient of $X \sqcup Y$ by $a \sim f(a)$. This is the [[adjunction-space|adjunction space]] $X \cup_f Y$ (G1, @def:spq-adjunction). Attaching a disc to a space along its boundary circle is a pushout of this kind.
4. *Groups.* Let $f \colon H \to G$ and $g \colon H \to K$ be homomorphisms. The pushout in $\mathsf{Grp}$ is the quotient of the free product $G \ast K$ by the normal closure of the elements $f(h) g(h)^{-1}$. It is the free product of $G$ and $K$ amalgamated over $H$, written $G \ast_H K$. If $H$ is trivial, it is $G \ast K$.
:::

The pushout of groups is the algebra of gluing. Van Kampen's theorem in G5 says that the fundamental group of a union of two path-connected open sets is a pushout of this kind, when their intersection is path-connected and contains the base point. For the figure eight it gives the free group on two generators, $\mathbb{Z} \ast \mathbb{Z}$.

The function `Pushout` of the package `finlim` numbers the elements of $B$ as $0, \dots, |B| - 1$ and those of $C$ after them. It joins the classes of $f(a)$ and $|B| + g(a)$ for each $a \in A$. The test `TestPushout` glues two sets of two points at one point, and finds three points, the wedge of two finite sets. It also glues the points $0$ and $2$ of $\{0, 1, 2\}$ to a one-point set, finds two classes, and checks that the general colimit of @sec:lim-general gives the same number on this span.

::: check chk:lim-pullbacks
1. Let $f, g \colon \mathbb{Z} \to \mathbb{Z}/3$ both be the reduction mod $3$. Describe $\mathbb{Z} \times_{\mathbb{Z}/3} \mathbb{Z}$ as a subset of $\mathbb{Z}^2$.
2. Compute $|X \times_Z Y|$ for $X = \{0, \dots, 5\}$, $Y = \{0, \dots, 3\}$, $Z = \{0, 1, 2\}$ and $f$, $g$ the remainders mod $3$.
3. Find the pushout in $\mathsf{Set}$ of the two inclusions of $\{1\}$ into $\{1, 2\}$ and into $\{1, 3\}$.
:::
