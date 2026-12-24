---
title: Tarski's alternative
---

If a group has no invariant measure, then something must prevent it. Tarski proved that there is only one obstacle, a paradoxical decomposition. We come to it through the coins of Section 7.1.

## A marriage lemma

Let $X$ and $Y$ be sets, and let each $x \in X$ have a set $N(x) \subseteq Y$ of neighbours. For $K \subseteq X$ let $N(K)$ be the union of the sets $N(x)$ with $x \in K$. If each $x$ wants two neighbours for itself, then $|N(K)| \geq 2|K|$ is necessary for each finite $K$. The lemma says that it is also sufficient, as in @fig:amen-marriage.

::: lemma lem:amen-marriage (Two partners for each)
Let all sets $N(x)$ be finite, and let $|N(K)| \geq 2|K|$ for each finite $K \subseteq X$. Then there are injective maps $\alpha, \beta \colon X \to Y$ with disjoint images and with $\alpha(x), \beta(x) \in N(x)$ for all $x$.
:::

::: figure fig:amen-marriage {fig=g17-amen-marriage width=0.8}
The lemma for a finite set. Each of the four points above has a finite set of neighbours below. The points $x_1, x_2, x_3$ together have seven neighbours, which is at least $6$. The thick lines give two partners to each point, and no point below is used twice.
:::

::: proof
*One partner.* We first show: if $|N(K)| \geq |K|$ for each finite $K \subseteq X$, then there is an injective $\alpha$ with $\alpha(x) \in N(x)$. For finite $X$ this is a theorem of Hall, and we prove it by induction on $|X|$. The case $|X| \leq 1$ is clear.

Suppose first that $|N(K)| > |K|$ for each nonempty $K \neq X$. Choose any $x \in X$ and $\alpha(x) \in N(x)$, and remove $\alpha(x)$ from all other sets of neighbours. The condition still holds for $X \setminus \{ x \}$, and we use the induction.

Otherwise there is a nonempty $K \neq X$ with $|N(K)| = |K|$. By induction $K$ has a map $\alpha$ into $N(K)$. For $L \subseteq X \setminus K$ we have
$$ |N(L) \setminus N(K)| = |N(L \cup K)| - |N(K)| \geq |L| + |K| - |K| = |L| . $$
So $X \setminus K$ with the sets $N(x) \setminus N(K)$ satisfies the condition, and by induction it has a map into $Y \setminus N(K)$. The two maps together are injective.

*Infinite sets.* The product $\Pi$ of the finite discrete spaces $N(x)$ is compact (@thm:tych-tychonoff). Its points are the maps $\alpha$ with $\alpha(x) \in N(x)$. For finite $K \subseteq X$ those that are injective on $K$ form a closed set $\Pi_K$, which is not empty by the finite case. Since $\Pi_{K \cup L} \subseteq \Pi_K \cap \Pi_L$, finitely many of these sets have a common point. So all have one, and it is injective on $X$.

*Two partners.* Use the first part for $X \times \{ 1, 2 \}$ with $N(x, i) = N(x)$. A finite set $K'$ of such pairs lies over a set $K \subseteq X$ with $|K'| \leq 2|K| \leq |N(K)| = |N(K')|$. The injective map for the pairs gives $\alpha$ and $\beta$.
:::

## Two coins for each

::: theorem thm:amen-two-to-one (Moving coins)
Let $G$ be a finitely generated group with the word metric of $S$. Then $G$ is not amenable exactly if there are a number $k$ and a map $\varphi \colon G \to G$ with $d(y, \varphi(y)) \leq k$ for all $y$ that takes each value at least twice.
:::

::: proof
*Not amenable gives a map.* Let $h = h(G, S) > 0$. By @lem:amen-thick each finite nonempty $F$ has $|N_1(F)| \geq (1 + h/|S|) |F|$. We use this for $F$, $N_1(F)$, $N_2(F)$ and so on, and get $|N_k(F)| \geq (1 + h/|S|)^k |F|$. Choose $k$ with $(1 + h/|S|)^k \geq 2$. The set of the points at a distance of at most $k$ from $x$ is finite, and we take it as $N(x)$. Then $N(F) = N_k(F)$ has at least $2|F|$ points for each finite nonempty $F$. Let $\alpha$ and $\beta$ be the maps of @lem:amen-marriage for $X = Y = G$. Put $\varphi(\alpha(x)) = \varphi(\beta(x)) = x$, and $\varphi(y) = y$ for all points $y$ that are in neither image.

*A map gives a boundary.* Let $\varphi$ be as in the theorem, and let $F$ be finite and nonempty. The set $\varphi^{-1}(F)$ has at least $2|F|$ points, and it lies in $N_k(F)$. So $|N_k(F) \setminus F| \geq |F|$, and @lem:amen-thick gives $|\partial F| \geq |F| / b(k)$. Hence $h(G, S) \geq 1/b(k) > 0$.
:::

::: example ex:amen-two-to-one (The free group)
In $F_2$ let $\varphi(1) = 1$, and let $\varphi(y)$ be the reduced word $y$ without its last letter. Each point moves by at most $1$. A word $x \neq 1$ is the value for the three longer words $xs$, and $1$ is the value for five words. @fig:amen-two-to-one marks two arrows into each vertex. So $F_2$ is not amenable, and the proof gives $h \geq 1/b(1) = \frac15$. The true value is $2$.
:::

::: figure fig:amen-two-to-one {fig=g17-amen-two-to-one width=0.8}
The map that removes the last letter. An arrow goes from $y$ to $\varphi(y)$. Two arrows into each vertex are thick, and these are enough for the theorem.
:::

## Paradoxical groups

::: definition def:amen-paradoxical (Paradoxical group)
A **paradoxical group** is a group $G$ with pairwise disjoint subsets $A_1, \dots, A_m, B_1, \dots, B_n$ and elements $g_1, \dots, g_m, h_1, \dots, h_n$ such that
$$ G = g_1A_1 \cup \dots \cup g_mA_m = h_1B_1 \cup \dots \cup h_nB_n . $$ {#eq:amen-paradox}
The sets $A_i$ and $B_j$ are the *pieces*, and there are $m + n$ of them.
:::

This is @def:riem-paradoxical for the action of $G$ on itself from the left. The pieces need not cover $G$, and the moved pieces may overlap.

::: example ex:amen-pieces (Four pieces)
For a letter $s$ let $W(s)$ be the set of the reduced words in $F_2$ that begin with $s$. The four sets $W(a)$, $W(a^{-1})$, $W(b)$ and $W(b^{-1})$ are disjoint. A reduced word $w$ that does not begin with $a$ is $a \cdot a^{-1}w$, and $a^{-1}w$ is reduced. So
$$ F_2 = W(a) \cup a \, W(a^{-1}) = W(b) \cup b \, W(b^{-1}) , $$
and $F_2$ is paradoxical with four pieces (@fig:amen-pieces). The word $1$ is in no piece.
:::

::: figure fig:amen-pieces {fig=g17-amen-pieces width=1.0}
Four pieces of $F_2$. On the left the four sets $W(s)$ are the four branches of the tree. On the right the two horizontal branches cover the group after $a$ moves $W(a^{-1})$: the moved branch is all that does not begin with $a$.
:::

::: theorem thm:amen-tarski (Tarski)
A group is not amenable exactly if it is paradoxical.
:::

::: proof
*A paradoxical group is not amenable.* Suppose that @eq:amen-paradox holds and $\mu$ is an invariant measure. Then $1 = \mu(G) \leq \sum \mu(g_iA_i) = \sum \mu(A_i)$, and in the same way $1 \leq \sum \mu(B_j)$. The pieces are disjoint, so $2 \leq \sum \mu(A_i) + \sum \mu(B_j) \leq \mu(G) = 1$, a contradiction.

*Finitely generated groups.* Let $G$ be finitely generated and not amenable, and let $\varphi$ and $k$ be as in @thm:amen-two-to-one. For each $x$ choose two different points $\alpha(x)$ and $\beta(x)$ with $\varphi(\alpha(x)) = \varphi(\beta(x)) = x$. Then $\alpha(x) = xw$ with $w \in B(k)$. The factor $w$ stands on the right, and the pieces must be moved from the left. So we take inverses. For $w \in B(k)$ let
$$ A_w = \{ \alpha(x)^{-1} : x \in G, \ \alpha(x) = xw \} , \qquad B_w = \{ \beta(x)^{-1} : x \in G, \ \beta(x) = xw \} . $$
The map $\varphi$ recovers $x$ from $\alpha(x)$ or $\beta(x)$. So $\alpha$ and $\beta$ are injective, and $\alpha(x) = \beta(x')$ would give $x = x'$, which is excluded. Hence all these sets are disjoint. From $\alpha(x)^{-1} = w^{-1}x^{-1}$ we get $wA_w = \{ x^{-1} : \alpha(x) = xw \}$. Each $x$ belongs to one $w$, so the sets $wA_w$ with $w \in B(k)$ cover $G$. The same holds for the sets $wB_w$.

*All groups.* Let $G$ not be amenable. By @prop:amen-local it has a finitely generated subgroup $H$ that is not amenable. So $H$ is paradoxical, with pieces $A_i, B_j \subseteq H$. Choose a set $R$ with one element in each coset $Hx$. Then each element of $G$ is $yr$ with unique $y \in H$ and $r \in R$. So the sets $A_iR$ and $B_jR$ are disjoint. The sets $g_iA_iR$ cover $HR = G$, and so do the sets $h_jB_jR$.
:::

So for each group exactly one of two things exists: a measure that all elements keep, or a finite set of pieces that makes two groups from one. @prop:riem-paradox-no-measure showed that the two exclude each other. The new part is that nothing lies between them.

::: check chk:amen-tarski
1. Let $\varphi$ be a map on $\mathbb{Z}$ with $|\varphi(y) - y| \leq k$. Show directly that some value is taken at most once.
2. In the lemma let $X = \{ 1, 2, 3, \dots \}$, let $N(1) = Y$ be infinite, and let the sets $N(x)$ for $x \geq 2$ be pairs that cover $Y$ and are disjoint. Which hypothesis fails? Does the conclusion hold?
3. How many pieces does the proof of @thm:amen-tarski give at most for a map with the bound $k$?
:::
