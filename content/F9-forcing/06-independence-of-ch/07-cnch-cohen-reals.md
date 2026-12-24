---
title: Cohen reals
---

One row of the table is a new real $c$. Which properties does it have? It is not eventually zero, and it is not the sequence of the binary digits of $\pi$, since these are in $M$. It contains the block $0110$ infinitely often. In each case there is a closed set in $M$ that is "thin", and $c$ avoids it. This section makes the list of the thin sets exact. Then it asks what the new real does to the old reals: they become a set of measure zero.

## The definition

In Section 4.5 we wrote $G_x = \{p \in \operatorname{Fn}(\omega, 2) : p \subseteq x\}$ for the filter of a point $x \in 2^\omega$.

::: definition def:cnch-cohen-real (Cohen real)
The poset $\operatorname{Fn}(\omega, 2)$ is called **Cohen forcing**. A point $x \in 2^\omega$ is a **Cohen real** over $M$ if $G_x$ is generic on $\operatorname{Fn}(\omega, 2)$ over $M$. Then we write $M[x]$ for $M[G_x]$.
:::

The model $M[x]$ is the least transitive model of ZF that contains $M$ and the element $x$, by @thm:fnam-extension, since $x$ and $G_x$ can be defined from each other. If $G$ is generic on $\operatorname{Fn}(\omega, 2)$ and $c = \bigcup G$, then $G = G_c$ by @prop:fpos-generic-function. So $c$ is a Cohen real, and $M[c] = M[G]$.

## Closed sets with a code in the model

Let $2^{< \omega}$ be the set of the finite sequences of zeros and ones. A *tree* here is a set $T \subseteq 2^{< \omega}$ that contains with each sequence all its initial pieces. Its set of branches is
$$ [T] = \{x \in 2^\omega : x \restriction n \in T \text{ for each } n\} . $$
A set $C \subseteq 2^\omega$ is closed if and only if $C = [T]$ for the tree of all initial pieces of its elements. So a tree is a *code* for a closed set. The tree is a set of finite objects, and it can be in $M$. Then $M$ and $M[c]$ both have the closed set $[T]$, each with its own points: $M$ sees the points in $[T] \cap M$.

A set is nowhere dense if its closure contains no nonempty open set. For a closed set we can see this in the code.

::: lemma lem:cnch-nowhere-dense (Thin trees)
Let $T \subseteq 2^{< \omega}$ be a tree. The set $[T]$ is nowhere dense in $2^\omega$ if and only if each $s \in 2^{< \omega}$ has an extension $t \supseteq s$ with $t \notin T$. This condition on $T$ is $\Delta_0$. So it has the same truth value in all transitive models of ZFC that contain $T$.
:::

::: proof
For $s \in 2^{< \omega}$ let $N_s = \{x \in 2^\omega : s \subseteq x\}$. These sets are a base of the open sets. If all extensions of $s$ are in $T$, then $N_s \subseteq [T]$, and $[T]$ is not nowhere dense. Now suppose that each $s$ has an extension $t \notin T$. Then $N_t \subseteq N_s$, and no point of $N_t$ is in $[T]$. So the closed set $[T]$ contains no $N_s$.

The quantifiers run over $2^{< \omega}$ and $T$, and $2^{< \omega}$ is the same set in all transitive models of ZFC.
:::

If a tree $T$ satisfies the condition, we call it a *thin tree*. For example, let $T$ be the tree of all sequences that do not contain the block $0110$. It is thin: add $0110$ to $s$. A point avoids $[T]$ if and only if it contains the block.

::: theorem thm:cnch-cohen-real (Which reals are Cohen reals)
For $x \in 2^\omega$ the following are equivalent.

1. $x$ is a Cohen real over $M$.
2. $x \notin [T]$ for each thin tree $T \in M$.
3. $x \notin \bigcup_n [T_n]$ for each sequence $(T_n)_{n \in \omega} \in M$ of thin trees.
:::

::: proof
*From 1 to 2.* Let $T \in M$ be thin, and let
$$ D = \{p \in \operatorname{Fn}(\omega, 2) : \text{some } t \in 2^{< \omega} \text{ with } t \notin T \text{ satisfies } t \subseteq p\} . $$
This set is in $M$. It is dense: let $p$ be a condition. Fill its gaps with zeros, so that it becomes a finite sequence $s \supseteq p$. Some $t \supseteq s$ is not in $T$, and $t \in D$. So $G_x$ meets $D$, and there is a $t \notin T$ with $t \subseteq x$. Hence $x \notin [T]$.

*From 2 to 1.* The set $G_x$ is a filter. Let $D \in M$ be dense in $\operatorname{Fn}(\omega, 2)$, and let
$$ T = \{s \in 2^{< \omega} : \text{no } p \in D \text{ satisfies } p \subseteq s\} . $$
This is a tree in $M$. It is thin: a sequence $s$ is a condition, so there is a $p \in D$ with $p \supseteq s$. Fill the gaps of $p$ to get a sequence $t \supseteq p$. Then $t \supseteq s$ and $t \notin T$. By 2, $x \notin [T]$. So $x \restriction n \notin T$ for some $n$, and there is a $p \in D$ with $p \subseteq x \restriction n$. This $p$ is in $G_x \cap D$.

*2 and 3.* Each member of the sequence is in $M$. Conversely, take the constant sequence.
:::

::: figure fig:cnch-nowhere-dense {fig=f9-cnch-nowhere-dense width=0.85}
A thin tree $T$ (thick lines) inside the tree of all finite sequences. The Cohen real $c$ follows the coloured path. At some finite step the path leaves $T$. From this step on, no extension comes back, and $c$ is not in the closed set $[T]$.
:::

In words: a Cohen real is a point that is in no meagre set with a code in $M$. This is the form of the genericity from Section 4.5 that analysts use. As @fig:cnch-nowhere-dense shows, a finite piece of $c$ is enough to leave a given thin set.

::: example ex:cnch-rows-are-cohen (Each row is a Cohen real)
Let $G$ be generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$. Then each row $g_\alpha$ is a Cohen real over $M$. Let $T \in M$ be a thin tree. For a condition $p$ let $p_\alpha$ be its part in row $\alpha$. As in the proof above, we can extend $p_\alpha$ to a sequence $t \notin T$ and leave the other rows of $p$ as they are. So $G$ has a member whose row $\alpha$ contains a sequence $t \notin T$, and $g_\alpha \notin [T]$. Now use @thm:cnch-cohen-real.

So Cohen's model of the last sections contains $\kappa$ different Cohen reals over $M$.
:::

## The old reals have measure zero

The set $N_s$ has the measure $2^{-|s|}$: it is the probability that $|s|$ tosses of a coin give $s$. We say that $X \subseteq 2^\omega$ has *measure zero* if for each $\varepsilon > 0$ there are finite sequences $s_0, s_1, \dots$ with $X \subseteq \bigcup_i N_{s_i}$ and $\sum_i 2^{-|s_i|} < \varepsilon$. The map $x \mapsto \sum_n x(n) 2^{-n-1}$ sends $N_s$ onto a closed interval of length $2^{-|s|}$. So it sends sets of measure zero to subsets of $[0, 1]$ that have measure zero in the sense of @def:leb-measure-zero.

::: proposition prop:cnch-ground-null (The old reals become small)
Let $c$ be a Cohen real over $M$. In $M[c]$ the set $2^\omega \cap M$ has measure zero.
:::

::: proof
Cut $\omega$ into blocks $I_0, I_1, I_2, \dots$, one after the other, such that $I_n$ has $n + 1$ elements. So $I_0 = \{0\}$, $I_1 = \{1, 2\}$ and $I_2 = \{3, 4, 5\}$. In $M[c]$ let
$$ E_n = \{x \in 2^\omega : x \restriction I_n = c \restriction I_n\} , \qquad H_m = \bigcup_{n \ge m} E_n . $$
Let $k$ be the number of the places before $I_n$. The set $E_n$ is the union of $2^k$ sets $N_s$ with $|s| = k + n + 1$: the places before $I_n$ are free, and the places in $I_n$ are given by $c$. Their measures add up to $2^k \cdot 2^{-(k + n + 1)} = 2^{-(n + 1)}$. So $H_m$ is covered by countably many sets $N_s$ whose measures have the sum
$$ \sum_{n \ge m} 2^{-(n + 1)} = 2^{-m} . $$
We show that $2^\omega \cap M \subseteq H_m$ for each $m$. Then the claim follows, since $2^{-m}$ is as small as we want.

Let $x \in 2^\omega \cap M$. The set of the conditions $p$ for which there is an $n \ge m$ with $I_n \subseteq \operatorname{dom}(p)$ and $p \restriction I_n = x \restriction I_n$ is in $M$. It is dense: a condition is finite, so it decides nothing in some block $I_n$ with $n \ge m$, and there we copy $x$. So $G_c$ meets this set, and $x \in E_n$ for some $n \ge m$.
:::

::: example ex:cnch-block (The set $E_2$)
Let $c$ start with $1, 0, 1, 1, 0, 0$. Then $c \restriction I_2$ has the values $1, 0, 0$ at the places $3, 4, 5$. The set $E_2$ consists of the $x$ with $x(3) = 1$ and $x(4) = x(5) = 0$. The places $0, 1, 2$ are free, so $E_2$ is a union of $8$ sets $N_s$ with $|s| = 6$. The measure is $8 / 64 = 1 / 8$. The proposition says: each old real agrees with $c$ on infinitely many of the blocks.
:::

If CH is true in $M$, the old reals are a set of size $\aleph_1$ in $M[G]$. So in Cohen's model with $\aleph_2$ rows, some set of $\aleph_1$ reals has measure zero. Must every set of $\aleph_1$ reals have this property, when CH fails? Chapter 9 comes back to such questions.

## Growth

For functions $f, h: \omega \to \omega$ we say that $h$ *dominates* $f$ if $f(n) \le h(n)$ for all but finitely many $n$. A Cohen real gives a function that no old function dominates. But it does not give a function that dominates all old ones.

::: proposition prop:cnch-no-dominating (Unbounded and not dominating)
Let $c$ be a Cohen real over $M$.

1. There is a function $d: \omega \to \omega$ in $M[c]$ that is dominated by no $f \in M$.
2. No function $h: \omega \to \omega$ in $M[c]$ dominates all functions $f: \omega \to \omega$ in $M$.
:::

::: proof
*Part 1.* The real $c$ has infinitely many ones, since it is in no set $[T]$ for the thin tree of the sequences with at most $k$ ones. So we can read $c$ as
$$ c = 0^{d(0)}\, 1\, 0^{d(1)}\, 1\, 0^{d(2)}\, 1 \dots , $$
where $0^{j}$ is a block of $j$ zeros. This defines $d \in M[c]$. Let $f \in M$ and $m \in \omega$. We extend a condition to a finite sequence $s$ that ends with $1$ and has $n \ge m$ ones. Then we add $f(n) + 1$ zeros and a $1$. If the new condition is in $G_c$, then $d(n) = f(n) + 1$. So by density there is an $n \ge m$ with $d(n) > f(n)$. This is true for each $m$, and $f$ does not dominate $d$.

*Part 2.* Let $h = \dot{h}_G$ with $G = G_c$, and let $p \in G$ force that $\dot{h}$ is a function from $\check{\omega}$ to $\check{\omega}$. In $M$ there are only countably many conditions. Let $(p_i)_{i \in \omega}$ be a list in $M$ of those below $p$. For $i, n \in \omega$ let $v(i, n)$ be the least number $v$ such that some $q \le p_i$ forces $\dot{h}(\check{n}) = \check{v}$. By @thm:fnam-definability the function $v$ is in $M$. So $M$ contains the function
$$ f(n) = 1 + \max \{v(i, n) : i \le n\} . $$ {#eq:cnch-escape}
Let $m \in \omega$, and let $D$ be the set of the $q \le p$ that force $\dot{h}(\check{n}) < \check{f}(\check{n})$ for some $n \ge m$. We show that $D$ is dense below $p$. A condition below $p$ is $p_i$ for some $i$. Let $n$ be the larger one of $i$ and $m$. Some $q \le p_i$ forces $\dot{h}(\check{n}) = \check{v}$ with $v = v(i, n) < f(n)$, and $q \in D$. So $G$ meets $D$. Hence for each $m$ there is an $n \ge m$ with $h(n) < f(n)$, and $h$ does not dominate $f$.
:::

The proof of part 2 uses that Cohen forcing is countable. The function $f$ looks at the first $n$ conditions when it chooses $f(n)$. So each condition has almost all places at which it can keep $\dot{h}$ under $f$.

::: pitfall
"$c$ is a Cohen real" is a relation between $c$ and a model. Each $c \in 2^\omega$ is an element of some countable transitive model, if one exists that is large enough, and it is not a Cohen real over that model. In $\mathbf{V}$ there is no real that avoids *all* nowhere dense closed sets, since $\{x\}$ is one of them.
:::

::: check chk:cnch-cohen-reals
1. Which of these sets of sequences are thin trees: the sequences with at most three ones; the sequences that start with $0$, and the empty one; the sequences in which each $1$ is followed by a $0$, except at the end?
2. Let $c$ be a Cohen real over $M$. Is $c'$ with $c'(n) = c(2n)$ a Cohen real over $M$? And $c''$ with $c''(2n) = c(n)$ and $c''(2n + 1) = 0$?
3. In the proof of @prop:cnch-ground-null, what is the measure of the set $E_5$, and how many sets $N_s$ does the proof use for it?
4. Let $h \in M[c]$ be a function $\omega \to \omega$. Use part 2 to show that some $f \in M$ satisfies $f(n) > h(n)$ for infinitely many $n$.
:::
