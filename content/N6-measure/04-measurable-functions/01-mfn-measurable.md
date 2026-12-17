---
title: Measurable maps
---

To measure the steps of the staircase in @fig:mfn-opening we must measure the sets where $f$ lies between two heights. This section asks for that, and shows that a few such sets are enough.

## A worked case

Let $f$ on $[0, 3)$ take the value $1$ on $[0, 1)$, the value $3$ on $[1, 2)$ and the value $2$ on $[2, 3)$. For a set $B$ of heights, the [[preimage|preimage]] $f^{-1}(B) = \{x : f(x) \in B\}$ is the union of the pieces whose value lies in $B$. So $f^{-1}([2, 5]) = [1, 3)$, $f^{-1}(\{1\}) = [0, 1)$ and $f^{-1}((3.5, 4)) = \emptyset$. Each preimage is one of the $8$ unions of the three pieces, and each is a Borel set.

The sets $\{f > t\} = f^{-1}((t, \infty))$ are fewer:
$$ \{f > t\} = \begin{cases} [0, 3) & t < 1, \\ [1, 3) & 1 \le t < 2, \\ [1, 2) & 2 \le t < 3, \\ \emptyset & t \ge 3. \end{cases} $$
They do not give each union of pieces directly, but the others follow by set operations. For example $f^{-1}(\{1\}) = \{f > 0\} \setminus \{f > 1\}$, and $f^{-1}(\{2\}) = [2, 3) = \{f > 1\} \setminus \{f > 2\}$. We now show that this always works.

## Measurable maps

::: definition def:mfn-measurable (Measurable map)
Let $(X, \mathcal{A})$ and $(Y, \mathcal{B})$ be measurable spaces. A map $f : X \to Y$ is a **measurable map** if $f^{-1}(B) \in \mathcal{A}$ for every $B \in \mathcal{B}$. When $Y = \mathbb{R}$ with the Borel sets, we call $f$ a measurable function. When $X$ is a topological space with its Borel sets $\mathcal{B}(X)$ and $Y = \mathbb{R}$, we say that $f$ is **Borel measurable**.
:::

So measurability depends on the two σ-algebras. If the σ-algebra on $X$ is the power set, every map is measurable. If it is $\{\emptyset, X\}$, only the constant real functions are measurable. The [[indicator-function|indicator]] $\mathbf{1}_E$ of a set $E \subseteq X$ is measurable exactly when $E \in \mathcal{A}$: its preimages are $\emptyset$, $E$, $E^c$ and $X$.

The fact we use most is that preimages respect the operations of a σ-algebra:
$$ f^{-1}(Y \setminus B) = X \setminus f^{-1}(B), \qquad f^{-1}\Big(\bigcup_n B_n\Big) = \bigcup_n f^{-1}(B_n) . $$
Hence for any map $f : X \to Y$ the family $\{B \subseteq Y : f^{-1}(B) \in \mathcal{A}\}$ is a σ-algebra on $Y$. This gives the test that we use most.

::: proposition prop:mfn-test-sets (Generators are enough)
Let $f : X \to Y$ be a map of measurable spaces, and let $\mathcal{B} = \sigma(\mathcal{C})$ for a family $\mathcal{C}$ of subsets of $Y$. Then $f$ is measurable if and only if $f^{-1}(C) \in \mathcal{A}$ for each $C \in \mathcal{C}$. In particular a function $f : X \to \mathbb{R}$ is measurable if and only if $\{f > t\} \in \mathcal{A}$ for each rational $t$, and the same holds with $\{f \ge t\}$, $\{f < t\}$ or $\{f \le t\}$ in place of $\{f > t\}$.
:::

::: proof
The family $\mathcal{D} = \{B : f^{-1}(B) \in \mathcal{A}\}$ is a σ-algebra on $Y$. If it contains $\mathcal{C}$, then it contains $\sigma(\mathcal{C}) = \mathcal{B}$ by @def:salg-generated. For real functions, the half-lines $(-\infty, t]$ with rational $t$ generate $\mathcal{B}(\mathbb{R})$ by @prop:salg-borel-generators. Their complements $(t, \infty)$ generate the same σ-algebra. So the sets $\{f > t\}$ are enough, and so are the sets $\{f \le t\}$. For the other two forms, note that $\{f \ge t\} = \bigcap_{k} \{f > t - 1/k\}$ and $\{f < t\} = \{f \ge t\}^c$, and conversely $\{f > t\} = \bigcup_k \{f \ge t + 1/k\}$.
:::

@fig:mfn-preimage shows the test for a function of two variables. The set $\{f > t\}$ is the part of the plane over which the graph lies above the height $t$. For a continuous $f$ it is the open region inside a level curve.

::: figure fig:mfn-preimage {fig=n6-mfn-preimage width=0.95}
Left: the graph of $f(x, y) = e^{-(x^2 + 2y^2)} + 0.6 e^{-((x - 1.8)^2 + y^2)/0.3}$ along the line $y = 0$, cut by the height $t = 0.5$. Right: the set $\{f > 0.5\}$ in the plane, the inside of the level curve $f = 0.5$, which here has two pieces.
:::

## Continuous and monotone functions

::: proposition prop:mfn-continuous-borel (Continuous maps are Borel measurable)
Let $X$ and $Y$ be topological spaces with their Borel σ-algebras. Every continuous map $f : X \to Y$ is measurable. Every monotone function $f : \mathbb{R} \to \mathbb{R}$ is Borel measurable.
:::

::: proof
For an open set $U \subseteq Y$, the preimage $f^{-1}(U)$ is open in $X$, so it is a Borel set. The open sets generate $\mathcal{B}(Y)$, so @prop:mfn-test-sets applies. If $f$ is increasing and $f(x) > t$, then $f(y) > t$ for all $y \ge x$. So $\{f > t\}$ is empty, all of $\mathbb{R}$, or a half-line $(a, \infty)$ or $[a, \infty)$. Each of these is a Borel set. For decreasing $f$ use $-f$, whose sets $\{-f > t\} = \{f < -t\}$ give the claim by the same test.
:::

So the [[continuous-function|continuous functions]] of N1 are Borel measurable. An increasing function can jump at infinitely many points and still be Borel measurable.

Measurable maps compose as continuous maps do.

::: proposition prop:mfn-composition (Compositions)
Let $f : X \to Y$ and $g : Y \to Z$ be measurable maps of measurable spaces. Then $g \circ f : X \to Z$ is measurable. In particular, if $f : X \to \mathbb{R}$ is measurable and $g : \mathbb{R} \to \mathbb{R}$ is Borel measurable, then $g \circ f$ is measurable.
:::

::: proof
For a measurable $C \subseteq Z$, the set $g^{-1}(C)$ is measurable in $Y$, and $(g \circ f)^{-1}(C) = f^{-1}(g^{-1}(C))$ is measurable in $X$.
:::

So $|f|$, $f^2$, $e^f$ and $\arctan f$ are measurable when $f$ is.

Maps into $\mathbb{R}^n$ reduce to their coordinates. A map $F = (f_1, \dots, f_n) : X \to \mathbb{R}^n$ is measurable for $\mathcal{B}(\mathbb{R}^n)$ if and only if each $f_i$ is measurable. One direction holds since each coordinate is $f_i = \pi_i \circ F$ with the continuous projection $\pi_i$. For the other, the boxes $(a_1, b_1] \times \dots \times (a_n, b_n]$ generate $\mathcal{B}(\mathbb{R}^n)$ by @prop:salg-dyadic, and $F^{-1}$ of such a box is $\bigcap_i \{a_i < f_i \le b_i\}$.

::: check chk:mfn-measurable
1. Let $X = \{1, 2, 3, 4\}$ with the σ-algebra $\{\emptyset, \{1, 2\}, \{3, 4\}, X\}$. Which of the functions $f = \mathbf{1}_{\{1\}}$, $g = 5 \cdot \mathbf{1}_{\{3, 4\}}$ and $h(x) = x$ are measurable?
2. Find the sets $\{f > t\}$ for $f(x) = x^2$ on $\mathbb{R}$, and check that each is a Borel set.
3. Let $E \subseteq \mathbb{R}$ be a set that is not Borel. Is $\mathbf{1}_E$ Borel measurable? Is $\mathbf{1}_E - \mathbf{1}_E$?
:::
