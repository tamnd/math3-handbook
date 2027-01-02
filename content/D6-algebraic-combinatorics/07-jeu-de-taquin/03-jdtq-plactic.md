---
title: The plactic monoid
---

This section answers the question of @sec:jdtq-opening. Two words are Knuth equivalent exactly when they have the same insertion tableau. The proof uses Greene's theorem and one new lemma. Then the Knuth classes form a monoid whose elements match the tableaux.

## Monoids of words

A monoid is a set $M$ with a product $M \times M \to M$ and an element $1 \in M$, such that $(xy)z = x(yz)$ and $1x = x1 = x$ for all $x, y, z \in M$. A group is a monoid in which each element has an inverse, but most monoids in this chapter have no inverses. The words form a monoid $\mathcal{W}$. The product of two words is their concatenation $uv$, and the unit is the empty word. This monoid is free on the letters: each word is a product of letters in exactly one way.

A congruence on a monoid $M$ is an equivalence relation $\sim$ on $M$ such that $x \sim x'$ and $y \sim y'$ imply $xy \sim x'y'$. Then the classes $[x]$ form a monoid with the product $[x][y] = [xy]$. The product does not depend on the choice of $x$ and $y$ in their classes, because $\sim$ is a congruence. The laws of $M$ pass to the classes, and the unit is $[1]$.

Knuth equivalence is a congruence on $\mathcal{W}$. Indeed, an elementary Knuth move changes three adjacent letters of a word (@def:rskc-knuth). If it changes $u$ into $u'$, it also changes $uv$ into $u'v$, and $vu$ into $vu'$. So $u \equiv u'$ implies $uv \equiv u'v$ and $vu \equiv vu'$. Then $u \equiv u'$ and $v \equiv v'$ give $uv \equiv u'v \equiv u'v'$.

::: definition def:jdtq-plactic (The plactic monoid) {lean="none: Mathlib has FreeMonoid and conGen, but no Knuth relations"}
The **plactic monoid** $\operatorname{Pl}$ is the monoid of the Knuth classes of words. Its product is $[u][v] = [uv]$, and its unit is $[\varnothing]$, the class of the empty word. For $m \ge 1$, the plactic monoid $\operatorname{Pl}_m$ is the monoid of the Knuth classes of the words in the letters $1, \dots, m$.
:::

The name comes from Lascoux and Schützenberger [@lascouxschutzenberger1981]. A Knuth move replaces a word by a word with the same letters. So the letters of $u$ with their multiplicities depend only on $[u]$. In particular, a class of $\operatorname{Pl}_m$ is also a class of $\operatorname{Pl}$, and $\operatorname{Pl}_m$ is a submonoid of $\operatorname{Pl}$.

The monoid $\operatorname{Pl}$ is not commutative. The words $1\,2$ and $2\,1$ admit no Knuth move, since a move needs three letters. So the class of each of them has one element, and $[1][2] \ne [2][1]$.

## Restriction to an interval

A set $I$ of positive integers is an interval if $x < y < z$ and $x, z \in I$ imply $y \in I$. Examples are $\{1, \dots, k\}$ and $\{j + 1, j + 2, \dots\}$. For a word $u$ we write $u|_I$ for the subword of the letters in $I$. Chapter 6 wrote $u|_{\le j}$ for $u|_{\{1, \dots, j\}}$, and we also write $u|_{> j}$ for $u|_{\{j + 1, j + 2, \dots\}}$.

::: lemma lem:jdtq-restriction (Knuth moves and intervals) {lean="none: Mathlib has no Knuth relations"}
Let $I$ be an interval. If $u \equiv u'$, then $u|_I \equiv u'|_I$.
:::

::: proof
It suffices to prove the statement for one elementary move. Each move exchanges two adjacent letters $x$ and $z$ with $x < z$, next to a third letter $y$ with $x \le y \le z$. In the move $x\,z\,y \leftrightarrow z\,x\,y$ we have $x \le y < z$, and in the move $y\,x\,z \leftrightarrow y\,z\,x$ we have $x < y \le z$.

If $x \notin I$ or $z \notin I$, delete the letters outside $I$ from both words. The two words differ only in the order of $x$ and $z$, and at least one of them is deleted. So $u|_I = u'|_I$. If $x, z \in I$, then $y \in I$, since $I$ is an interval and $x \le y \le z$. Then $u|_I$ and $u'|_I$ differ by the same move on $x$, $y$ and $z$. So $u|_I \equiv u'|_I$.
:::

The lemma fails for sets that are not intervals. Take $I = \{1, 3\}$. The move $1\,3\,2 \leftrightarrow 3\,1\,2$ has $x = 1$, $y = 2$ and $z = 3$. The restrictions are $1\,3$ and $3\,1$, and they are not Knuth equivalent.

## Knuth classes and tableaux

::: theorem thm:jdtq-plactic-classes (Knuth classes are insertion tableaux) {lean="none: Mathlib has no row insertion"}
Let $u$ and $u'$ be words.

1. $u \equiv u'$ if and only if $P(u) = P(u')$.
2. The Knuth class of $u$ contains exactly one reading word of a tableau, namely $w(P(u))$.
3. The map $[u] \mapsto P(u)$ is a bijection from $\operatorname{Pl}$ to the set of tableaux, and its inverse is $T \mapsto [w(T)]$. It maps $\operatorname{Pl}_m$ onto the set of tableaux with entries at most $m$.
:::

The plan of the proof has four steps:

1. If $P(u) = P(u')$, then $u$ and $u'$ are both equivalent to the same reading word.
2. If $u \equiv u'$, then $u|_{\le k} \equiv u'|_{\le k}$ for each $k$, by the lemma.
3. By Greene's theorem, $P(u|_{\le k})$ and $P(u'|_{\le k})$ then have the same shape.
4. These tableaux are $P(u)|_{\le k}$ and $P(u')|_{\le k}$, and their shapes for all $k$ determine $P(u)$ and $P(u')$.

::: proof
Part 1. Suppose that $P(u) = P(u') = T$. By part 2 of @prop:rskc-knuth-word, $u \equiv w(T)$ and $u' \equiv w(T)$. So $u \equiv u'$.

Conversely, suppose that $u \equiv u'$. Let $k \ge 0$. By @lem:jdtq-restriction with $I = \{1, \dots, k\}$, the words $u|_{\le k}$ and $u'|_{\le k}$ are Knuth equivalent. By step 2 of the proof of @thm:rskc-greene, an elementary Knuth move does not change the numbers $a_j$. So $a_j(u|_{\le k}) = a_j(u'|_{\le k})$ for all $j \ge 1$. By @thm:rskc-greene, the first $j$ rows of $P(u|_{\le k})$ and of $P(u'|_{\le k})$ have the same number of cells for each $j$. So the two tableaux have the same shape. By @lem:rskc-restrict, $P(u|_{\le k}) = P(u)|_{\le k}$ and $P(u'|_{\le k}) = P(u')|_{\le k}$.

So the cells with entries at most $k$ form the same diagram $\lambda^{k}$ in $P(u)$ and in $P(u')$, for every $k \ge 0$. The cells with the entry $k$ are the cells of $\lambda^{k}$ that are not in $\lambda^{k - 1}$, in both tableaux. Hence $P(u) = P(u')$.

Part 2. By part 2 of @prop:rskc-knuth-word, the class of $u$ contains $w(P(u))$. Let $T$ be a tableau with $w(T) \equiv u$. By part 3 of @prop:rskc-knuth-word and by part 1, $T = P(w(T)) = P(u)$. So $w(T) = w(P(u))$.

Part 3. By part 1, the map $[u] \mapsto P(u)$ is well defined and injective. Each tableau $T$ is $P(w(T))$, so the map is onto, and $T \mapsto [w(T)]$ is its inverse. The insertion tableau of $u$ has the same letters as $u$. So a class of words in the letters $1, \dots, m$ goes to a tableau with entries at most $m$. Conversely, a tableau $T$ with entries at most $m$ comes from the class of $w(T)$ in $\operatorname{Pl}_m$.
:::

So Chapter 6 found a reading word in each Knuth class, and the theorem says that it is the only one. To decide whether $u \equiv u'$, we do not search through the moves. We insert both words and compare the tableaux.

## The classes of a small set of words

Take the twelve words with the letters $1, 1, 2, 3$. They fall into five Knuth classes:

$$ \begin{aligned} &\{1\,1\,2\,3\}, && P = 1\,1\,2\,3, \\ &\{1\,1\,3\,2,\ 1\,3\,1\,2,\ 3\,1\,1\,2\}, && P = 1\,1\,2 \mid 3, \\ &\{1\,2\,1\,3,\ 1\,2\,3\,1,\ 2\,1\,1\,3\}, && P = 1\,1\,3 \mid 2, \\ &\{1\,3\,2\,1,\ 3\,1\,2\,1,\ 3\,2\,1\,1\}, && P = 1\,1 \mid 2 \mid 3, \\ &\{2\,1\,3\,1,\ 2\,3\,1\,1\}, && P = 1\,1 \mid 2\,3 . \end{aligned} $$

In each class the last word listed is the reading word of $P$. For example, in the third class the move $1\,2\,1 \to 2\,1\,1$ on the first three letters has $x = y = 1$ and $z = 2$. It takes $1\,2\,1\,3$ to $2\,1\,1\,3$. The move $2\,1\,3 \to 2\,3\,1$ on the last three letters has $x = 1$, $y = 2$ and $z = 3$. It takes $1\,2\,1\,3$ to $1\,2\,3\,1$. The shapes $(4)$, $(3, 1)$, $(3, 1)$, $(2, 1, 1)$ and $(2, 2)$ have $1$, $3$, $3$, $3$ and $2$ standard tableaux. These are the sizes of the classes. This is no accident (@exr:jdtq-class-size).

@fig:jdtq-classes shows the Knuth classes of the permutations of $1, 2, 3, 4$. There are ten of them, one for each standard tableau with four cells.

::: figure fig:jdtq-classes {fig=d6-jdtq-classes width=0.97}
The ten Knuth classes of the permutations of $1, 2, 3, 4$, as graphs. Two words are joined if one elementary Knuth move takes one to the other. Each class is a path, and its insertion tableau is written below it. Some pairs, such as $2\,1\,4\,3$ and $2\,4\,1\,3$, are joined by moves of both kinds. The classes are grouped by the shapes $(4)$, $(3, 1)$, $(2, 2)$, $(2, 1, 1)$ and $(1, 1, 1, 1)$.
:::

Our test program found the Knuth class of each permutation of $1, 2, 3, 4$ and of each rearrangement of $1\,1\,2\,3$ by a search over the moves. It checked that $P$ is constant on each class and different on different classes. Let $\lambda$ be the shape of the insertion tableau of a word. For all words of length at most $6$ in the letters $1, 2, 3$, it checked that the class of the word has $f^\lambda$ elements. It also checked @lem:jdtq-restriction for every elementary move on the words of length at most $6$ in the letters $1, 2, 3, 4$, with every interval in $\{1, 2, 3, 4\}$.

::: check chk:jdtq-plactic
1. Decide whether $3\,1\,2\,4 \equiv 1\,3\,4\,2$ by insertion.
2. Find the reading word in the Knuth class of $1\,3\,2\,2$.
3. Show that $1\,3\,2\,2$ and $3\,1\,2\,2$ are Knuth equivalent, but their restrictions to $\{1, 3\}$ are not.
:::
