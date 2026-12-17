---
title: Paradoxical decompositions
---

The Vitali set breaks countable additivity. In three dimensions finite additivity breaks too: a ball can be cut into finitely many pieces that move rigidly into two balls of the same size. We first see the mechanism on a tree of words, where it can be drawn.

## Words in two letters

Take the letters $a$, $b$ and their inverses $a^{-1}$, $b^{-1}$. A reduced word is a finite string of these letters in which no letter stands next to its inverse, such as $a b^{-1} a a$; the empty word is $e$. Two words are multiplied by writing them one after the other and cancelling the pairs such as $b b^{-1}$ that meet, as in $(a b) \cdot (b^{-1} a) = a a$. The reduced words with this product form the free group $F$ on $a$ and $b$, with identity $e$; the inverse of a word is the word read backwards with each letter inverted. @fig:riem-free-group draws the words as a tree, with each word joined to the words one letter longer.

::: figure fig:riem-free-group {fig=n6-riem-free-group width=0.95}
The reduced words of length at most $4$ as a tree: from $w$ the edge to $wa$ goes right, to $w a^{-1}$ left, to $wb$ up and to $w b^{-1}$ down. Left: the words that start with $a$, $a^{-1}$, $b$ and $b^{-1}$ form the four pieces $W(a)$, $W(a^{-1})$, $W(b)$, $W(b^{-1})$ around the empty word $e$. Right: multiplying $W(a^{-1})$ on the left by $a$ gives $a W(a^{-1})$, every word that does not start with $a$; with $W(a)$ it is the whole tree.
:::

Let $W(x)$ be the set of reduced words that start with the letter $x$. Then $F$ is the disjoint union
$$ F = \{e\} \cup W(a) \cup W(a^{-1}) \cup W(b) \cup W(b^{-1}) . $$
Now multiply the piece $W(a^{-1})$ on the left by $a$. A word $a^{-1} w$ becomes $w$, and $w$ is any reduced word that does not start with $a$, including $e$. So $a W(a^{-1})$ is the set of all words that do not start with $a$, and
$$ F = W(a) \cup a W(a^{-1}) = W(b) \cup b W(b^{-1}) , $$ {#eq:riem-free-halves}
the second in the same way. The group has been doubled by cutting it in four and moving two of the pieces.

## Paradoxical sets

The same pattern can occur in any set on which a group acts. Let $X$ be a set and $G$ a group of bijections of $X$, that is, a set of bijections that contains the inverse of each of its members and the composite of any two.

::: definition def:riem-paradoxical (Paradoxical decomposition)
A set $E \subseteq X$ has a **paradoxical decomposition** under $G$ if there are disjoint sets $A_1, \dots, A_n, B_1, \dots, B_k \subseteq E$ and maps $g_1, \dots, g_n, h_1, \dots, h_k \in G$ with
$$ E = g_1 A_1 \cup \dots \cup g_n A_n = h_1 B_1 \cup \dots \cup h_k B_k . $$
The set $E$ is then called paradoxical.
:::

By @eq:riem-free-halves the free group $F$ is paradoxical under the left multiplications by its own elements. A paradoxical set has no reasonable size.

::: proposition prop:riem-paradox-no-measure (Paradoxical sets have no size)
Let $m$ be defined on all subsets of $X$ with values in $[0, \infty]$, finitely additive, and invariant under $G$: $m(gA) = m(A)$ for all $g \in G$ and $A \subseteq X$. If $E$ is paradoxical under $G$, then $m(E) = 0$ or $m(E) = \infty$.
:::

::: proof
Finite additivity gives monotonicity, as in @prop:riem-wish-consequences, and $m(C \cup D) \le m(C) + m(D)$ for all $C$ and $D$, since $C \cup D$ is the disjoint union of $C$ and $D \setminus C$. With the sets of @def:riem-paradoxical,
$$ m(E) \ge \sum_{i=1}^{n} m(A_i) + \sum_{j=1}^{k} m(B_j) = \sum_{i=1}^{n} m(g_i A_i) + \sum_{j=1}^{k} m(h_j B_j) \ge m(E) + m(E) . $$
So $m(E) \ge 2 m(E)$, which leaves only $0$ and $\infty$.
:::

## The theorem of Banach and Tarski

Hausdorff found in 1914 two rotations of space that behave like $a$ and $b$: no nonempty reduced word in them is the identity rotation [@hausdorff1914]. As for the Vitali set, the [[axiom-of-choice|axiom of choice]] picks one point from each orbit of the rotations on the sphere, and each orbit is cut as the tree is cut. Banach and Tarski passed from the sphere to the ball in 1924 [@banachtarski1924].

::: theorem thm:riem-banach-tarski (Banach-Tarski)
The closed unit ball of $\mathbb{R}^3$ has a paradoxical decomposition under the group of rigid motions, the rotations and translations of $\mathbb{R}^3$ and their composites. Five pieces suffice.
:::

We do not prove it; [@tomkowiczwagon2016] gives a full proof. With @prop:riem-paradox-no-measure it gives a form of @thm:riem-vitali in space with less assumed.

::: corollary cor:riem-no-volume-on-all-sets (No volume on all subsets of space)
No finitely additive function on all subsets of $\mathbb{R}^3$ that is invariant under rigid motions gives the unit ball a size in $(0, \infty)$.
:::

On the line and in the plane the situation is different. Banach showed in 1923 that there is a finitely additive function on all subsets of $\mathbb{R}$, and one on all subsets of $\mathbb{R}^2$, that is invariant under rigid motions and extends length and area [@banach1923]. The difference lies in the groups: the translations of the line commute and $ab \ne ba$, so they contain no copy of $F$, while the rotations of space do, by Hausdorff's theorem.

So in $\mathbb{R}^3$ not even finite additivity survives on all subsets, and from Chapter 2 on we work with measurable sets only.

::: check chk:riem-paradoxes
1. Compute $(a b^{-1} a) \cdot (a^{-1} b a)$ and its inverse.
2. List the words of $b W(b^{-1})$ of length at most $1$, and say why $b W(b^{-1})$ and $W(b)$ are disjoint.
3. In @eq:riem-free-halves, which of the five sets $\{e\}$, $W(a)$, $W(a^{-1})$, $W(b)$, $W(b^{-1})$ is not used? Does that matter for @def:riem-paradoxical?
:::
