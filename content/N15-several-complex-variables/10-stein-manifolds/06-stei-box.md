---
title: Theorems A and B for boxes
---

We prove both theorems of Cartan first near a closed box $K$ in $\mathbb{C}^m$. The induction runs over the dimension of $K$ as a real box. This is possible since $K$ may have sides of length $0$. A box of dimension $0$ is a point, and near a point a coherent sheaf has finitely many generators by definition.

## Cohomology near a compact set

Let $K$ be a compact set in a Hausdorff space and $\mathcal{F}$ a sheaf of abelian groups on a neighborhood of $K$. The open sets $U \supseteq K$ on which $\mathcal{F}$ is defined form a directed system, and we put
$$ H^q(K, \mathcal{F}) = \operatorname{colim}_{U \supseteq K} H^q(U, \mathcal{F}) . $$ {#eq:stei-colimit}
So an element of $H^0(K, \mathcal{F})$ is a section on some neighborhood of $K$, and two sections are equal if they agree on a smaller neighborhood. A class in $H^q(K, \mathcal{F})$ is $0$ if it is $0$ on some neighborhood of $K$. A short exact sequence of sheaves near $K$ gives a long exact sequence of these groups, since a filtered colimit keeps exactness (@prop:lexh-filtered). In this chapter $H^q(K, \mathcal{F})$ always means the colimit, and we do not need the cohomology of the space $K$ itself.

::: lemma lem:stei-near (Mayer-Vietoris near compact sets) {lean="none: rests on sheaf cohomology of a topological space, which Mathlib does not have in this form"}
Let $K'$ and $K''$ be compact sets in a Hausdorff space and $\mathcal{F}$ a sheaf of abelian groups near $K' \cup K''$. There is a long exact sequence
$$ \cdots \to H^{q - 1}(K' \cap K'', \mathcal{F}) \to H^q(K' \cup K'', \mathcal{F}) \to H^q(K', \mathcal{F}) \oplus H^q(K'', \mathcal{F}) \to H^q(K' \cap K'', \mathcal{F}) \to \cdots . $$ {#eq:stei-near}
The second map is given by the two restrictions, and the third by their difference.
:::

::: proof
All open sets in this proof lie in the open set on which $\mathcal{F}$ is given. Let $U' \supseteq K'$ and $U'' \supseteq K''$ be open. By @thm:drvf-mayer-vietoris there is such a sequence for $U' \cup U''$, $U'$, $U''$ and $U' \cap U''$. Take the colimit over all pairs $(U', U'')$. It is exact by @prop:lexh-filtered. The sets $U' \cup U''$ are all neighborhoods of $K' \cup K''$, since $U' = U''$ is allowed. It remains to see that each open $W \supseteq K' \cap K''$ contains $U' \cap U''$ for some pair. The sets $K' \setminus W$ and $K'' \setminus W$ are compact and disjoint. So they have disjoint open neighborhoods $V'$ and $V''$. Put $U' = W \cup V'$ and $U'' = W \cup V''$. Then $U' \cap U'' = W$.
:::

## The dimension bounds the degree

The *dimension* of a closed box is the number of its sides with positive length. It is at most $2m$ in $\mathbb{C}^m$.

::: lemma lem:stei-slices (Slices of a box) {lean="none: rests on lem:stei-near"}
Let $K$ be a closed box of dimension $d$.

1. Let $\mathcal{F}$ be a sheaf of abelian groups near $K$. Then $H^q(K, \mathcal{F}) = 0$ for $q > d$.
2. Let $M$ be an abelian group. Then $H^q(K, M) = 0$ for all $q \ge 1$, for the constant sheaf with the stalks $M$.
:::

::: proof
We use induction on $d$. If $d = 0$, then $K$ is a point, and each class of positive degree is $0$ near this point by @prop:drvf-locally-zero. Let $d \ge 1$, and let $x$ be a real coordinate that has an interval $[a, b]$ with $a < b$ on $K$. Let $\alpha \in H^q(K, \mathcal{F})$, with $q > d$ in part 1 and $q \ge 1$ in part 2.

For $t \in [a, b]$ let $K_t = \{x = t\} \cap K$, a box of dimension $d - 1$. By induction $\alpha$ is $0$ near $K_t$. This holds in part 1 since $q > d - 1$. A neighborhood of the compact set $K_t$ contains all points of $K$ with $|x - t| < \delta_t$, for some $\delta_t > 0$. Finitely many of these open intervals cover $[a, b]$. So there are $a = t_0 < t_1 < \dots < t_k = b$ such that $\alpha$ is $0$ near each slab $S_j = \{t_{j - 1} \le x \le t_j\} \cap K$, as in @fig:stei-slices.

Let $L_j = S_1 \cup \dots \cup S_j$. We show by induction on $j$ that $\alpha$ is $0$ near $L_j$. For $j = 1$ we know this. Let $j \ge 2$. We have $L_j = L_{j - 1} \cup S_j$ and $L_{j - 1} \cap S_j = K_t$ with $t = t_{j - 1}$. By @lem:stei-near the sequence
$$ H^{q - 1}(L_{j - 1}, \mathcal{F}) \oplus H^{q - 1}(S_j, \mathcal{F}) \to H^{q - 1}(K_t, \mathcal{F}) \to H^q(L_j, \mathcal{F}) \to H^q(L_{j - 1}, \mathcal{F}) \oplus H^q(S_j, \mathcal{F}) $$
is exact. The class of $\alpha$ in $H^q(L_j, \mathcal{F})$ goes to $0$ on the right. So it is enough that the first map is onto. In part 1 its target is $0$, since $q - 1 > d - 1$. In part 2 the target is $0$ for $q \ge 2$. For $q = 1$ it is $H^0(K_t, M)$. Since $K_t$ is connected, a locally constant function near $K_t$ is constant near $K_t$, and a constant extends to $S_j$. So the first map is onto. For $j = k$ we get $\alpha = 0$.
:::

::: figure fig:stei-slices {fig=n15-stei-slices width=1.0 panels=2}
The induction on the dimension. Left: near each slice $K_t$ the claim is known, and it holds on a slab around the slice. Right: finitely many slabs cover the box, and two neighbors meet in a slice of smaller dimension.
:::

## The two theorems

Let $\mathcal{F}$ be a coherent sheaf on a neighborhood of a closed box $K \subseteq \mathbb{C}^m$. We say that the sections $s_1, \dots, s_p$ *generate* $\mathcal{F}$ near $K$ if they generate the stalk $\mathcal{F}_x$ at each point $x$ of a neighborhood of $K$. It is enough to know this for $x \in K$, by @lem:ochr-near.

::: theorem thm:stei-box (Theorems A and B for boxes) {lean="none: Mathlib has no coherent analytic sheaves"}
Let $\mathcal{F}$ be a coherent sheaf near a closed box $K \subseteq \mathbb{C}^m$.

1. Finitely many sections near $K$ generate $\mathcal{F}$ near $K$.
2. $H^q(K, \mathcal{F}) = 0$ for all $q \ge 1$.
3. Let $s_1, \dots, s_p$ generate $\mathcal{F}$ near $K$. Then each section $s$ of $\mathcal{F}$ near $K$ has the form $s = \sum_i c_is_i$ near $K$, with functions $c_i$ that are holomorphic near $K$.
:::

::: proof
The plan has four steps.

1. For all closed boxes of dimension at most $d$, let $A_d$ be part 1 and $B_d$ part 2.
2. $A_0$ holds by the definition of a coherent sheaf, and $B_0$ is @lem:stei-slices.
3. $A_{d - 1}$ and $B_{d - 1}$ give $A_d$: we find generators on thin slabs and glue them with Cartan's lemma.
4. $A_d$ gives $B_d$: a resolution by $\mathcal{O}^p$ moves the question from the degree $q$ to the degree $q + 1$.

*Part 3 from part 2.* Let $B_d$ hold and let $K$ have the dimension $d$. The $s_i$ define a surjective map $\mathcal{O}^p \to \mathcal{F}$ near $K$. Its kernel $\mathcal{R}$ is coherent by @cor:ochr-calculus. The sequence $0 \to \mathcal{R} \to \mathcal{O}^p \to \mathcal{F} \to 0$ gives the exact sequence
$$ H^0(K, \mathcal{O}^p) \to H^0(K, \mathcal{F}) \to H^1(K, \mathcal{R}) = 0 . $$ {#eq:stei-lift}
So each section near $K$ comes from a tuple $(c_1, \dots, c_p)$.

*Step 3 of the plan.* Let $d \ge 1$, and let $K$ have the dimension $d$. We cut $K$ by a coordinate $x$ as in the proof of @lem:stei-slices. By $A_{d - 1}$ there are generators near each slice $K_t$, so they generate near a slab around it. Hence we get slabs $S_1, \dots, S_k$ with generators near each of them. Let $L_j = S_1 \cup \dots \cup S_j$. We show by induction on $j$ that finitely many sections generate near $L_j$. For $j = k$ this is $A_d$.

Let $s' = (s'_1, \dots, s'_p)$ generate near $K' = L_{j - 1}$ and $s'' = (s''_1, \dots, s''_r)$ near $K'' = S_j$. The box $K' \cap K''$ is a slice of dimension $d - 1$. By $B_{d - 1}$ and part 3 there are matrices $A$ and $B$, holomorphic near $K' \cap K''$, with
$$ s'' = s'A , \qquad s' = s''B . $$
The matrices need not be square or invertible. So we use $p + r$ sections on both sides. The matrix
$$ T = \begin{pmatrix} I & A \\ 0 & I \end{pmatrix}\begin{pmatrix} I & 0 \\ -B & I \end{pmatrix} = \begin{pmatrix} I - AB & A \\ -B & I \end{pmatrix} $$ {#eq:stei-trick}
is invertible, and $(s', 0)T = (s' - s'AB, s'A) = (0, s'')$, since $s'AB = s''B = s'$. By @lem:stei-cartan we have $T = c'c''$ with invertible $c'$ near $K'$ and $c''$ near $K''$. Hence
$$ (s', 0)c' = (0, s'')(c'')^{-1} \qquad \text{near } K' \cap K'' . $$
The left side is a tuple of $p + r$ sections near $K'$, and the right side is one near $K''$. By @lem:stei-near for $q = 0$ they are the restrictions of $p + r$ sections near $K' \cup K'' = L_j$. They generate $\mathcal{F}$ near $K'$, since $s'$ does and $c'$ is invertible. In the same way they generate it near $K''$.

*Step 4 of the plan.* Let $K$ have the dimension $d$. For $q > d$ we have $H^q(K, \mathcal{G}) = 0$ for each coherent $\mathcal{G}$ near $K$, by @lem:stei-slices. Now let $q \ge 1$, and suppose that $H^{q + 1}(K, \mathcal{G}) = 0$ for each coherent $\mathcal{G}$ near $K$. By $A_d$ there is an exact sequence $0 \to \mathcal{R} \to \mathcal{O}^p \to \mathcal{F} \to 0$ of coherent sheaves near $K$, so
$$ H^q(K, \mathcal{O})^p \to H^q(K, \mathcal{F}) \to H^{q + 1}(K, \mathcal{R}) = 0 $$
is exact. The open boxes $N_r(K)$ are convex, so they are pseudoconvex, and $H^q(N_r(K), \mathcal{O}) = 0$ by @cor:stei-vanishing. Each neighborhood of $K$ contains such a box. So $H^q(K, \mathcal{O}) = 0$ and $H^q(K, \mathcal{F}) = 0$. By descending induction on $q$ this holds for all $q \ge 1$, which is $B_d$.
:::

Both theorems need each other. Generators on two slabs are compared by Theorem B on a slice, and Theorem B on the whole box needs generators there.

::: check chk:stei-box
1. Why does the induction use boxes with sides of length $0$, although we want the theorem for boxes with inner points?
2. Let $\mathcal{F}$ be the sheaf on $\mathbb{C}$ with the stalk $\mathbb{C}$ at $0$ and $0$ elsewhere, as a quotient $\mathcal{O}/z\mathcal{O}$. Let $s' = s'' = 1$. Find $A$, $B$ and $T$.
3. In which step of the proof do we need that the sheaf is coherent, and not only that it has finitely many generators near each point?
:::
