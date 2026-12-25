---
title: Trees for analytic sets
---

An analytic set is given by a tree. So a question about the set becomes a question about finite sequences, and those we can handle one after another. This section uses ZF with countable choice.

## The tree over a point

Let $T$ be a tree on $\omega \times \omega$. For $x \in \mathcal{N}$ we keep only the second coordinates that fit to $x$:

$$ T_x = \{t \in \omega^{<\omega} : (x \restriction \operatorname{len}(t), \, t) \in T\} . $$ {#eq:dsdt-section-tree}

This is a tree on $\omega$. A tree is called *well-founded* if it has no branch. This is the same as saying that the relation "$t$ properly extends $s$" on the tree is well-founded: an infinite chain of extensions is a branch.

::: lemma lem:dsdt-tree-form (Normal form)
A set $A \subseteq \mathcal{N}$ is $\Sigma^1_1(a)$ if and only if there is a tree $T$ on $\omega \times \omega$ that is decidable from $a$ with
$$ x \in A \iff T_x \text{ has a branch} . $$ {#eq:dsdt-tree-form}
So $A$ is $\Pi^1_1(a)$ if and only if there is such a tree with: $x \in A$ exactly if $T_x$ is well-founded. For the boldface classes the same is true with arbitrary trees.
:::

::: proof
A real $y$ is a branch of $T_x$ exactly if $(x \restriction n, y \restriction n) \in T$ for all $n$, so exactly if $(x, y) \in [T]$. This is @def:dsdt-lightface.
:::

::: example ex:dsdt-trees (Two trees)
*A closed set.* Let $F \subseteq \mathcal{C}$ be the set of the sequences of bits without two consecutive ones. A look at finitely many bits shows that a sequence is not in $F$, so $F$ is closed. Its tree consists of the finite sequences without the block $1, 1$. On the levels $0$ to $4$ it has $1, 2, 3, 5, 8$ nodes. These are Fibonacci numbers: a node that ends in $0$ has two children, and a node that ends in $1$ has one.

*Infinitely many ones.* The set $P$ of @ex:dsdt-infinitely-many is not closed. We need witnesses. Let $y$ be a list of places with a one: $y_0 < y_1 < \dots$ and $x(y_i) = 1$ for all $i$. The tree $T$ contains a pair $(s, t)$ of length $n$ if $t_0 < t_1 < \dots < t_{n - 1}$, and $s(t_i) = 1$ for each $i$ with $t_i < n$. If $x$ has infinitely many ones, then $T_x$ has a branch. If $x$ has no one after the place $m$, then $T_x$ has no branch $y$, since $y_{m + 1} > m$ is a claim that is false. But $T_x$ is infinite. It contains $(n, n + 1, \dots, 2n - 1)$ for each $n$, because these claims are not checked yet at the length $n$. So the tree over a point outside $P$ can have arbitrarily long nodes and still be well-founded.
:::

## Well-founded trees and well-orders

Well-founded trees can be turned into well-orders. For $s, t \in \omega^{<\omega}$ let $s <_{\mathrm{KB}} t$ if $s$ properly extends $t$, or if $s$ and $t$ differ at some place $i < \operatorname{len}(s), \operatorname{len}(t)$ and $s_i < t_i$ at the first such place. This is the *Kleene-Brouwer order*. It is a linear order of $\omega^{<\omega}$. The empty sequence is its greatest element.

::: lemma lem:dsdt-kb (Kleene and Brouwer)
A tree $T$ on $\omega$ is well-founded if and only if $<_{\mathrm{KB}}$ is a well-order of $T$.
:::

::: proof
If $x$ is a branch, then $x \restriction 0, x \restriction 1, \dots$ is a decreasing sequence. Conversely, let $t^0 >_{\mathrm{KB}} t^1 >_{\mathrm{KB}} \dots$ in $T$. From $t^1$ on the sequences are not empty, and their first terms do not increase. So from some point on the first term is constant, say $x_0$. After this point at most one of the sequences is $(x_0)$ itself. So from some point on there are second terms, they do not increase, and they become constant, say $x_1$. We go on in this way. For each $n$ almost all $t^i$ extend $(x_0, \dots, x_{n - 1})$, so this sequence is in $T$. So $x$ is a branch of $T$.
:::

::: proposition prop:dsdt-wo (Codes of well-orders)
For $x \in \mathcal{N}$ let $m <_x n$ mean $x(\langle m, n \rangle) = 1$. The set
$$ \mathrm{WO} = \{x \in \mathcal{N} : \ <_x \text{ is a well-order of } \omega\} $$ {#eq:dsdt-wo}
is $\Pi^1_1$. Each coanalytic set of reals is $f^{-1}(\mathrm{WO})$ for some continuous $f : \mathcal{N} \to \mathcal{N}$. So $\mathrm{WO}$ is not analytic, and it is not Borel.
:::

::: proof
"$<_x$ is a linear order of $\omega$" is arithmetical. It is a well-order if also for all $y \in \mathcal{N}$ there is an $n$ such that $y(n + 1) <_x y(n)$ is false. By @prop:dsdt-closure this is $\Pi^1_1$.

Let $A$ be coanalytic, with the tree $T$ from @lem:dsdt-tree-form. Let $s_0, s_1, \dots$ be a list of $\omega^{<\omega}$ without repetition. For $x \in \mathcal{N}$ we order $\omega$: first come the numbers $m$ with $s_m \in T_x$, in the order $<_{\mathrm{KB}}$ of the sequences $s_m$. After them come all other numbers in their usual order. Let $f(x)$ be the code of this order. It is a well-order exactly if $T_x$ is well-founded, so exactly if $x \in A$. To find one value of $f(x)$ we need only finitely many terms of $x$, so $f$ is continuous.

If $\mathrm{WO}$ were analytic, then each coanalytic set would be analytic. The complement of the set $D$ of @thm:dsdt-analytic-not-borel is not.
:::

So this natural set is as complicated as a coanalytic set can be. To check that $x$ codes a well-order, we must look at all sequences of numbers, and no countable combination of finite checks replaces this.

## Separation

::: theorem thm:dsdt-lusin-separation (Lusin's separation theorem)
Let $A$ and $B$ be disjoint analytic sets of reals. Then there is a Borel set $C$ with $A \subseteq C$ and $B \cap C = \emptyset$.
:::

::: proof
We say that $C$ *separates* $A'$ from $B'$ if $A' \subseteq C$ and $B' \cap C = \emptyset$. Let $S$ and $T$ be trees for $A$ and $B$ as in @lem:dsdt-tree-form. For $(s, u) \in \omega^{<\omega} \times \omega^{<\omega}$ of the same length let $A_{s, u}$ be the set of the $x \in [s]$ for which there is a branch $(x, y)$ of $S$ with $u \subseteq y$. Define $B_{s, u}$ in the same way with $T$.

*Pieces.* Suppose that $A' = \bigcup_i A'_i$ and $B' = \bigcup_j B'_j$ are countable unions, and that a Borel set $C_{i, j}$ separates $A'_i$ from $B'_j$ for all $i, j$. Then $\bigcup_i \bigcap_j C_{i, j}$ separates $A'$ from $B'$. So if no Borel set separates $A'$ from $B'$, then no Borel set separates a certain $A'_i$ from a certain $B'_j$.

*Two branches.* Suppose that no Borel set separates $A$ from $B$. We have $A = A_{\emptyset, \emptyset}$, and $A_{s, u}$ is the union of the sets $A_{s^\frown k, u^\frown m}$ for $k, m \in \omega$. The same holds for $B$. So step by step we find $x, y, x', y' \in \mathcal{N}$ such that for each $n$ no Borel set separates $A_{x \restriction n, y \restriction n}$ from $B_{x' \restriction n, y' \restriction n}$. None of these pieces is empty, since $\emptyset$ or $\mathcal{N}$ would separate them. A nonempty piece $A_{s, u}$ has $(s, u) \in S$. So $(x, y)$ is a branch of $S$, and $x \in A$. In the same way $x' \in B$.

*The end.* As $A \cap B = \emptyset$, we have $x \ne x'$. Let $n$ be so large that $x \restriction n \ne x' \restriction n$. Then the open and closed set $[x \restriction n]$ separates $A_{x \restriction n, y \restriction n}$ from $B_{x' \restriction n, y' \restriction n}$. This is a contradiction.
:::

::: figure fig:dsdt-separation {fig=f9-dsdt-separation width=0.85}
A Borel set $C$ with the disjoint analytic sets $A$ inside and $B$ outside. If there were no such $C$, two shrinking pieces would remain that nothing separates. They shrink to points $x \ne x'$, and two disjoint basic sets around these points separate them.
:::

::: theorem thm:dsdt-suslin (Suslin's theorem)
A set of reals is Borel if and only if it is both analytic and coanalytic.
:::

::: proof
A Borel set is $\mathbf{\Delta}^1_1$ by @prop:dsdt-closure. Let $A$ and its complement be analytic. A Borel set $C$ that separates them contains $A$ and no point of the complement. So $C = A$.
:::

This is **Suslin's theorem**. A description of a set by countably many steps from below is the same thing as two searches for a witness, one for "yes" and one for "no". Compare this with computable sets: a set of numbers is computable exactly if the set and its complement can be listed by programs.

## Perfect sets

A set $P \subseteq \mathcal{N}$ is *perfect* if it is closed and not empty and has no isolated points. A set of reals has the **perfect set property** if it is countable or has a perfect subset.

Let $f : \mathcal{C} \to \mathcal{N}$ be continuous and injective. The space $\mathcal{C}$ is compact (@def:tych-cantor-cube). So $f$ is a homeomorphism from $\mathcal{C}$ to a closed set, and this set is perfect. Conversely, each perfect set contains such an image, since we can split each piece $P \cap [s]$ into two smaller ones again and again. So a set with a perfect subset has $2^{\aleph_0}$ elements.

::: theorem thm:dsdt-perfect-set (Perfect set theorem)
Each uncountable analytic set of reals has a perfect subset.
:::

::: proof
Let $A$ be uncountable, with a tree $T$ and the pieces $A_{s, u}$ of the last proof. A node $(s, u) \in T$ is *big* if $A_{s, u}$ is uncountable. The empty node is big.

*Splitting.* Let $(s, u)$ be big. We show that two big nodes $(s', u')$ and $(s'', u'')$ of the same length extend it, with $s' \ne s''$. There are only countably many nodes. So the union $N$ of all countable pieces $A_{t, v}$ is countable. As $A_{s, u}$ is uncountable, there are two different points $x, x'$ in $A_{s, u} \setminus N$. Let $(x, y)$ and $(x', y')$ be branches of $T$ with $u \subseteq y$ and $u \subseteq y'$. Let $n > \operatorname{len}(s)$ be so large that $x \restriction n \ne x' \restriction n$. The node $(x \restriction n, y \restriction n)$ is big, since its piece contains $x$ and $x \notin N$. The same holds for $(x' \restriction n, y' \restriction n)$.

*The perfect tree.* We choose big nodes $p_e = (s_e, u_e)$ for all finite sequences $e$ of bits. Let $p_\emptyset$ be the empty node. If we have $p_e$, let $p_{e^\frown 0}$ and $p_{e^\frown 1}$ be the first pair, in a fixed list of all pairs of nodes, that splits $p_e$ as above. For $z \in \mathcal{C}$ the nodes $p_{z \restriction n}$ extend each other, and their union is a branch $(x, y)$ of $T$. Let $f(z) = x$. So $f(z) \in A$. If $z$ and $z'$ differ first at the place $n$, then $s_{z \restriction (n + 1)}$ and $s_{z' \restriction (n + 1)}$ are different sequences of the same length, so $f(z) \ne f(z')$. The first $n$ bits of $z$ fix at least $n$ terms of $f(z)$, so $f$ is continuous. So $f(\mathcal{C})$ is a perfect subset of $A$.
:::

::: figure fig:dsdt-perfect {fig=f9-dsdt-perfect width=0.85}
A perfect tree in the shadow. Each big node splits into two big nodes with different first coordinates. The first coordinates of the branches give a copy of the Cantor space in $A$. The thin nodes have countable pieces, and the proof never enters them.
:::

So no analytic set is a counterexample to the continuum hypothesis. An uncountable set of reals with fewer than $2^{\aleph_0}$ elements must have a more complicated definition, or no definition at all.

::: check chk:dsdt-trees
1. Draw the tree of the closed set $\{x \in \mathcal{C} : x_{n + 1} \ge x_n \text{ for all } n\}$ up to the level $3$. How many nodes has the level $n$?
2. Put the sequences $(0)$, $(0, 5)$, $(1)$, $(0, 2, 7)$ and $\emptyset$ in the order $<_{\mathrm{KB}}$.
3. The sets $A$ and $B$ are coanalytic and disjoint. Which step of the proof of @thm:dsdt-lusin-separation fails for them?
4. In the proof of @thm:dsdt-perfect-set, where do we use that countable unions of countable sets are countable?
:::
