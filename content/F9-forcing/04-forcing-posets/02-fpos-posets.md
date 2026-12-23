---
title: Conditions
---

In Section 4.1 a piece was a finite function, and a longer piece decided more. This section keeps only what the construction uses: a set of objects, and a relation that says when one of them decides more than another.

## Nine pieces

Take the small case where $b$ is a subset of $2 = \{0, 1\}$. A piece is a finite function from a subset of $\{0, 1\}$ to $\{0, 1\}$. For each of the two places there are three cases: the value 0, the value 1, or no value yet. So there are $3 \cdot 3 = 9$ pieces. We write them as two signs, with a dot for "no value yet". For example, $0{\cdot}$ is the function $\{(0, 0)\}$, and $01$ is the function $\{(0, 0), (1, 1)\}$. @fig:fpos-fn22 shows all nine.

::: figure fig:fpos-fn22 {fig=f9-fpos-fn22 width=0.8}
The nine finite functions from subsets of $\{0, 1\}$ to $\{0, 1\}$. A line goes from a function down to a longer one. The lower function decides more, and in the order of this chapter it is the smaller one. The three conditions in colour are pairwise incompatible, and each other condition is compatible with one of them.
:::

The empty function is at the top, since it decides nothing. The four functions with two values are at the bottom. The pieces $0{\cdot}$ and ${\cdot}1$ have the common extension $01$, so both can be true of the same set $b$. The pieces $0{\cdot}$ and $11$ have no common extension.

## Forcing posets

::: definition def:fpos-poset (Forcing poset)
A **forcing poset** is a triple $(\mathbb{P}, \le, \mathbb{1})$. Here $\mathbb{P}$ is a set, $\le$ is a reflexive and transitive relation on $\mathbb{P}$, and $\mathbb{1} \in \mathbb{P}$ is a largest element: $p \le \mathbb{1}$ for each $p \in \mathbb{P}$. The elements of $\mathbb{P}$ are called *conditions*. If $p \le q$, then $p$ is *stronger* than $q$, and we also say that $p$ *extends* $q$.

Two conditions $p$ and $q$ are **compatible conditions** if there is an $r \in \mathbb{P}$ with $r \le p$ and $r \le q$. If they are not compatible, they are *incompatible*, and we write $p \perp q$. An *antichain* is a set $A \subseteq \mathbb{P}$ in which any two different conditions are incompatible. A forcing poset is *atomless* if each condition has two incompatible extensions.
:::

We write $\mathbb{P}$ for the triple. Three points need attention.

**The order looks down.** The relation $p \le q$ means that $p$ is stronger: $p$ knows more. A condition with more information allows fewer sets $b$, and "fewer" is a reason to call it smaller. A second look at @fig:fpos-fn22 helps: to go down is to decide more.

**Two conditions can be equal in strength.** We do not ask that $p \le q$ and $q \le p$ give $p = q$. So $\le$ need not be a partial order in the strict sense, although the name "poset" is usual. We gain some freedom, and Chapters 7 and 8 use it. The price is small: we say "a largest element" and not "the largest element", and we take care with words such as "minimal".

**Antichains are thinner than you may expect.** In the theory of orders, an [[antichain]] is a set of pairwise incomparable elements. In forcing the word has a stronger meaning. The conditions $0{\cdot}$ and ${\cdot}1$ are incomparable, but they are compatible, so $\{0{\cdot}, {\cdot}1\}$ is not an antichain here. In this volume *antichain* always means pairwise incompatible.

::: example ex:fpos-fn22 (All antichains among nine conditions)
Let us count the antichains in the poset of @fig:fpos-fn22, with the empty set and the sets of one element included. There is 1 empty antichain, and there are 9 with one element. Now the pairs. Two conditions are incompatible if and only if they have different values at a common place. The pairs of this kind are $\{0{\cdot}, 1{\cdot}\}$ and $\{{\cdot}0, {\cdot}1\}$, 8 pairs of a condition with one value and a condition with two values, and the 6 pairs of conditions with two values. This makes 16. An antichain with three elements is one of four sets such as $\{0{\cdot}, 10, 11\}$, or it is one of the four sets of three conditions with two values. This makes 8. The four conditions with two values form the last antichain. The total is $1 + 9 + 16 + 8 + 1 = 35$.

An antichain is *maximal* if no larger set is an antichain. Eight of the 35 are maximal:
$$ \{\mathbb{1}\}, \quad \{0{\cdot}, 1{\cdot}\}, \quad \{{\cdot}0, {\cdot}1\}, \quad \{0{\cdot}, 10, 11\}, \quad \{1{\cdot}, 00, 01\}, \quad \{{\cdot}0, 01, 11\}, \quad \{{\cdot}1, 00, 10\}, \quad \{00, 01, 10, 11\} . $$
Their sizes are 1, 2, 2, 3, 3, 3, 3 and 4. Each of them is a way to ask questions one after the other until $b$ is known as far as we want.
:::

## The main family

The most important posets of this volume consist of small partial functions.

::: definition def:fpos-fn (The posets of partial functions)
Let $I$ and $J$ be sets with $J \ne \emptyset$, and let $\kappa$ be an infinite cardinal. $\operatorname{Fn}(I, J, \kappa)$ is the set of all functions $p$ with $\operatorname{dom}(p) \subseteq I$, with values in $J$ and with $|p| < \kappa$. The order is $p \le q \iff p \supseteq q$, and the largest element is $\mathbb{1} = \emptyset$. We write $\operatorname{Fn}(I, J)$ for $\operatorname{Fn}(I, J, \omega)$. So $\operatorname{Fn}(I, J)$ consists of the finite partial functions from $I$ to $J$.
:::

The pieces of Section 4.1 are the conditions of $\operatorname{Fn}(\omega, 2)$, and the nine pieces above form $\operatorname{Fn}(2, 2)$. Two conditions $p, q \in \operatorname{Fn}(I, J, \kappa)$ are compatible if and only if $p(i) = q(i)$ for each $i$ in both domains. In this case $p \cup q$ is a function with fewer than $\kappa$ elements. It is a common extension, and each other common extension contains it. So $p \cup q$ is the *greatest* common extension. In other posets two compatible conditions need not have a greatest common extension (@exr:fpos-no-meet).

If $|I| \ge \kappa$ and $J$ has at least two elements, then $\operatorname{Fn}(I, J, \kappa)$ is atomless: a condition $p$ has fewer than $\kappa$ places, so there is an $i \in I \setminus \operatorname{dom}(p)$, and $p \cup \{(i, j)\}$ and $p \cup \{(i, j')\}$ are incompatible for $j \ne j'$. The poset $\operatorname{Fn}(2, 2)$ is not atomless. The condition $01$ has no other extension than itself.

::: example ex:fpos-tree (A tree turned upside down)
Let $2^{<\omega}$ be the set of all finite sequences of zeros and ones. For $s, t \in 2^{<\omega}$ let $s \le t$ if $t$ is an initial part of $s$. The empty sequence is the largest element. We draw the tree with its root at the top, and it grows down, as @fig:fpos-dense shows.

A finite sequence of length $n$ is a function from $n = \{0, \dots, n - 1\}$ to $2$. So the conditions of $2^{<\omega}$ are those conditions of $\operatorname{Fn}(\omega, 2)$ that decide the numbers in their order, without gaps. In the tree, two sequences are compatible if and only if one of them is an initial part of the other. In the same way each set $T$ of finite sequences that contains all initial parts of its members is a forcing poset. For example, $\omega^{<\omega}$ is the poset of all finite sequences of natural numbers.
:::

::: example ex:fpos-infinite-sets (Infinite sets of natural numbers)
Let $[\omega]^\omega$ be the set of all infinite subsets of $\omega$, with $a \le b$ if $a \subseteq b$. The largest element is $\omega$. A condition $a$ promises that something, which we do not name yet, happens inside $a$. A smaller set is a stronger promise.

Two conditions $a$ and $b$ are compatible if and only if $a \cap b$ is infinite. The set of the even numbers and the set of the odd numbers form a maximal antichain, since each infinite set has infinite intersection with one of them. But $\{0, 2, 4, \dots\}$ and the set of the primes are also incompatible, although they have the common element 2. The poset is atomless, since each infinite set splits into two infinite sets.
:::

There is a second natural order on the same set: $a \le^* b$ if $a \setminus b$ is finite. It is reflexive and transitive, and two sets are compatible for $\le^*$ if and only if they are compatible for $\subseteq$. But $\omega \le^* \omega \setminus \{0\}$ and $\omega \setminus \{0\} \le^* \omega$. Here two different conditions are equal in strength.

## Dense sets

A demand was a set of pieces that can be reached from each piece.

::: definition def:fpos-dense (Dense, open dense and predense sets)
Let $\mathbb{P}$ be a forcing poset. A **dense subset of the poset** $\mathbb{P}$ is a set $D \subseteq \mathbb{P}$ such that for each $p \in \mathbb{P}$ there is a $d \in D$ with $d \le p$.

- $D$ is *open* if $q \le p$ and $p \in D$ give $q \in D$. An *open dense* set is a set that is open and dense.
- $D$ is *predense* if each $p \in \mathbb{P}$ is compatible with some $d \in D$.
- Let $p \in \mathbb{P}$. $D$ is *dense below* $p$ if for each $q \le p$ there is a $d \in D$ with $d \le q$.
:::

In words: a set is dense if you can enter it from everywhere. It is open if you cannot leave it when you go on to stronger conditions. A dense set is predense, since $d \le p$ shows that $d$ and $p$ are compatible.

::: example ex:fpos-dense (Dense or not)
We look at six sets of conditions in $\operatorname{Fn}(\omega, 2)$.

- $\{p : n \in \operatorname{dom}(p)\}$, for a fixed $n$, is open dense. If $p$ has no value at $n$, we add one.
- $\{p : p(k) \ne a(k) \text{ for some } k \in \operatorname{dom}(p)\}$, for a fixed function $a: \omega \to 2$, is open dense. This is the demand to be different from $a$.
- $\{p : |p| \text{ is even}\}$ is dense but not open (@exr:fpos-even-size).
- $\{p : |p| = 1\}$ is predense but not dense. A condition with two elements has no extension in it. But each condition is compatible with a condition of one element.
- $\{p : p(0) = 1\}$ is open but not predense, since the condition $\{(0, 0)\}$ is incompatible with all its members. It is dense below $\{(0, 1)\}$.
- $\{p : 0 \notin \operatorname{dom}(p)\}$ is predense, since it contains $\mathbb{1}$. It is not dense.
:::

::: figure fig:fpos-dense {fig=f9-fpos-dense width=0.98}
Two sets of nodes in the tree $2^{<\omega}$, in colour. Left: the sequences that contain a 0 with a 1 directly after it. From each node a way leads down into the set, so it is dense. Right: the sequences with a 1 in one of the first two places. The node $00$, with a ring, has no extension in the set, so the set is not dense.
:::

If a set is not open, we can make it open without a real change. For $D \subseteq \mathbb{P}$ let
$$ \mathord{\downarrow} D = \{q \in \mathbb{P} : q \le d \text{ for some } d \in D\} $$
be the *downward closure* of $D$. It is open. It is dense if and only if $D$ is predense: "$p$ is compatible with some $d \in D$" says exactly that some extension of $p$ is below some $d \in D$. So predense sets are the sets whose downward closure is open dense.

The next lemma connects dense sets with antichains.

::: lemma lem:fpos-maximal-antichain (Maximal antichains)
Let $\mathbb{P}$ be a forcing poset.

1. Each antichain is a subset of a maximal antichain.
2. An antichain is maximal if and only if it is predense.
3. Each dense set $D$ contains a set $A \subseteq D$ that is a maximal antichain of $\mathbb{P}$.
:::

::: proof
*Part 1.* Let $A$ be an antichain. Order the antichains that contain $A$ by inclusion. If $\mathcal{K}$ is a non-empty chain of such antichains, then $\bigcup \mathcal{K}$ is an antichain, since any two of its members lie in one set of the chain. By Zorn's lemma (@thm:cho-zorn) there is a maximal one.

*Part 2.* Let $A$ be an antichain. If a condition $p$ is incompatible with each $a \in A$, then $p \notin A$, since $p$ is compatible with itself. So $A \cup \{p\}$ is a larger antichain. If there is no such $p$, then no condition can be added to $A$.

*Part 3.* As in part 1, there is a set $A$ that is maximal among the antichains contained in $D$. We show that $A$ is predense. Let $p \in \mathbb{P}$, and take $d \in D$ with $d \le p$. If $d$ were incompatible with each $a \in A$, then $A \cup \{d\} \subseteq D$ would be a larger antichain. So some $r$ satisfies $r \le d$ and $r \le a$ with $a \in A$. Then $r \le p$, so $p$ is compatible with $a$.
:::

The proof uses the axiom of choice. For a countable poset we do not need it. We go through a list of the conditions, and we take a condition if it is incompatible with all that we took before.

::: pitfall
Do not read "dense" as "large in number". In $2^{<\omega}$ the set of the sequences that contain a million ones in a row is dense, although it has no member of length less than a million. And the set of all sequences that do not start with 00 contains three quarters of the sequences of each length $n \ge 2$, but it is not dense. What counts is that you can enter the set from everywhere.
:::

::: check chk:fpos-posets
1. In $\operatorname{Fn}(\omega, 2)$ let $p = \{(0, 1), (3, 0)\}$, $q = \{(3, 0), (5, 1)\}$ and $r = \{(5, 0)\}$. Which of the three pairs are compatible? Give the greatest common extensions.
2. Is $\{p \in \operatorname{Fn}(\omega, 2) : |p| = 3\}$ dense? Is it predense? What is its downward closure?
3. Show that the sequences $1, 01, 001, 0001, \dots$ form a maximal antichain in $2^{<\omega}$.
4. Let $X \subseteq \omega$. Show that the infinite sets $a$ such that $a \subseteq X$ or $a \cap X = \emptyset$ form an open dense set in $[\omega]^\omega$.
:::
