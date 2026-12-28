---
title: A theorem on finite trees
---

Play a game for one person. Write down a finite rooted tree, then another one, and so on. The one rule is that no earlier tree may be embeddable in the new one. You may take trees as large as you like. Can you go on for ever? You cannot: this is the **theorem of Kruskal**. We prove it, and then we read each tree as an ordinal below $\Gamma_0$. Then each way down through these ordinals is a way to play the game.

## Orders without infinite bad sequences

A *quasi-order* $\le$ is a relation that is reflexive and transitive. Two different things may be below each other, as $-2$ and $2$ if we compare absolute values.

::: definition def:pdic-well-quasi-order (Well-quasi-orders) {lean="none: planned as a tie to WellQuasiOrdered of Mathlib"}
Let $\le$ be a quasi-order on a set $Q$. A finite or infinite sequence $q_0, q_1, \dots$ in $Q$ is *bad* if there are no $i < j$ with $q_i \le q_j$. If no infinite sequence is bad, then $Q$ with $\le$ is a **well-quasi-order**.
:::

A well-order is one, since in a bad sequence each member is smaller than all earlier ones. A finite set with $=$ is one, because some member comes twice. The pairs of natural numbers with the order in each place are one: this is the lemma of Dickson (@thm:noeth-dickson). The natural numbers with "is a divisor of" are not, because the prime numbers are a bad sequence.

The word already occurs in @sec:noeth-dickson. There it means an order with no infinite falling sequence and no infinite set of members no two of which are comparable. @exr:pdic-not-well shows that both definitions say the same.

In the definition we get one pair $i < j$. We can always have much more.

::: lemma lem:pdic-rising-part (A part that goes up) {lean="none: planned as a tie to WellQuasiOrdered of Mathlib"}
In a well-quasi-order each infinite sequence $(q_i)$ has an infinite part $q_{i_0} \le q_{i_1} \le q_{i_2} \le \dots$ with $i_0 < i_1 < i_2 < \dots$
:::

::: proof
Call $i$ an *end* if there is no $j > i$ with $q_i \le q_j$. The $q_i$ at the ends form a bad sequence, so there are only finitely many ends. Let $i_0$ be larger than all of them. Since $i_0$ is no end, there is an $i_1 > i_0$ with $q_{i_0} \le q_{i_1}$. This is no end either, and so on.
:::

## A smallest bad sequence

Suppose that there is a bad sequence of trees. C. Nash-Williams had the idea to take one whose trees are as small as possible, one after the other [@nashwilliams1963]. Then the *parts* of these trees behave well. We state this for all kinds of things that have a size and parts.

::: lemma lem:pdic-minimal-bad-sequence (A smallest bad sequence) {lean="none: planned as a tie to Set.PartiallyWellOrderedOn.exists_min_bad_of_exists_bad of Mathlib"}
Let $Q$ have a quasi-order $\le$, and let each $q \in Q$ have a size $|q|$ in the natural numbers and a set of *parts* in $Q$, with $p \le q$ and $|p| < |q|$ for each part $p$ of $q$. If $Q$ is not a well-quasi-order, then there is an infinite bad sequence $q_0, q_1, \dots$ such that the set $P$ of all parts of all the $q_i$ is a well-quasi-order.
:::

::: proof
*The choice.* Let $q_0$ have the least size among the first members of infinite bad sequences. If $q_0, \dots, q_{i-1}$ are chosen, look at all infinite bad sequences that begin with them, and let $q_i$ have the least size that occurs at the place $i$. The sequence $q_0, q_1, \dots$ is bad, since each pair $q_i, q_j$ lies together in the beginning of a bad sequence.

*The parts.* Suppose that $p_0, p_1, \dots$ is an infinite bad sequence in $P$. Let $p_j$ be a part of $q_{n(j)}$. Choose $j$ with the least $n(j)$, and put $n = n(j)$. We claim that
$$ q_0, \dots, q_{n - 1}, \; p_j, p_{j + 1}, p_{j + 2}, \dots $$ {#eq:pdic-smaller-sequence}
is bad. In @fig:pdic-bad-sequence you see this for $n = 2$. Two of the $q$ make no good pair, and two of the $p$ make none. If $q_i \le p_l$ with $i < n$ and $l \ge j$, then $q_i \le p_l \le q_{n(l)}$ and $i < n \le n(l)$, against the choice of the $q$. So the sequence is bad. It begins with $q_0, \dots, q_{n-1}$, and at the place $n$ it has $p_j$, which is smaller than $q_n$. This is against the choice of $q_n$.
:::

::: figure fig:pdic-bad-sequence {fig=f13-pdic-bad-sequence width=0.95}
The step of the proof, with $n = 2$. Above is the smallest bad sequence, and below it are parts that are supposed to be bad. A dashed line joins a part with the member that it belongs to. The path that keeps $q_0$ and $q_1$ and then goes down to the parts is a bad sequence with a smaller member at the place 2.
:::

The choice of $q_i$ looks at all infinite bad sequences at once, and it is made infinitely often. This is ordinary mathematics, but it is strong. At the end of this section we shall see that the theory $\mathsf{ATR}_0$ of Chapter 10 does not prove the theorem of Kruskal. The definition is not predicative either: the sequence is chosen among all sequences, itself included.

The first use is about words. A word $u$ *embeds* in a word $v$ if we can find the letters of $u$ in $v$, in their order, each one or a larger one: $u = a_1 \dots a_m$, $v = b_1 \dots b_n$, and $a_i \le b_{j_i}$ for places $j_1 < \dots < j_m$.

::: lemma lem:pdic-higman (The lemma of Higman) {lean="none: Mathlib has it in another form, with sets of lists"}
If the letters are a well-quasi-order $Q$, then the finite words over $Q$ with the embedding of words are a well-quasi-order.
:::

::: proof
The size of a word is its length. A word $a w$ with the first letter $a$ has the one part $w$, and the empty word has no part. If the claim is false, @lem:pdic-minimal-bad-sequence gives a bad sequence $w_0, w_1, \dots$ whose parts are a well-quasi-order. No $w_i$ is empty, since the empty word embeds in each word. So $w_i = a_i v_i$. By @lem:pdic-rising-part there are $i_0 < i_1 < \dots$ with $a_{i_0} \le a_{i_1} \le \dots$ The words $v_{i_0}, v_{i_1}, \dots$ are parts. So there are $k < l$ such that $v_{i_k}$ embeds in $v_{i_l}$. Together with $a_{i_k} \le a_{i_l}$ this embeds $w_{i_k}$ in $w_{i_l}$, and the sequence is not bad.
:::

This is the **lemma of Higman**. G. Higman proved it in 1952, in a more general form [@higman1952]. We shall use it with trees as letters.

## Trees

The next definition is also in @sec:indp-outlook, and we give it here in full. For nodes $x$ and $y$ of a finite rooted tree let $x \wedge y$ be the last common node of the paths from the root to $x$ and to $y$. A tree $S$ is embeddable in $T$ if there is an injective $f$ from the nodes of $S$ to those of $T$ with $f(x \wedge y) = f(x) \wedge f(y)$. The children of a node have no order. A *child subtree* of $T$ is the tree at a child of the root.

::: lemma lem:pdic-embedding-children (Embeddings by the children) {lean="none: Mathlib does not have the theorem of Kruskal"}
$S$ is embeddable in $T$ exactly if one of these holds:

1. $S$ is embeddable in a child subtree of $T$;
2. the child subtrees of $S$ can be sent to *different* child subtrees of $T$ such that each one is embeddable in its image.
:::

::: proof
In case 1 an embedding into the child subtree is one into $T$. In case 2 send the root to the root and use the given embeddings on the child subtrees. If $x$ and $y$ lie in one child subtree of $S$, the condition holds there. If not, then $x \wedge y$ is the root of $S$. Their images do not lie in one child subtree of $T$, so $f(x) \wedge f(y)$ is the root of $T$.

Now let $f$ be an embedding and $r$ the root of $S$. For each node $x$ we have $f(r) = f(r \wedge x) = f(r) \wedge f(x)$. So all images lie in the subtree at $f(r)$. If $f(r)$ is not the root of $T$, we have case 1.

Let $f(r)$ be the root. If $c$ is a child of $r$, then by the same argument $f$ sends the child subtree at $c$ into the subtree at $f(c)$. This lies in some child subtree $T_c$ of $T$, since $f(c)$ is not the root. If $c'$ is another child, then $c \wedge c' = r$, so $f(c) \wedge f(c')$ is the root, and $T_c$ and $T_{c'}$ are different. This is case 2.
:::

@fig:pdic-kruskal shows which of the small trees are embeddable in which.

::: figure fig:pdic-kruskal {fig=f13-pdic-kruskal width=0.95}
The eight trees with at most four nodes, by size. A line goes from a tree up to each next larger one in which it is embeddable. The path with three nodes is not embeddable in the star with three leaves. The star with two leaves is not embeddable in the path with four nodes.
:::

::: theorem thm:pdic-kruskal (The theorem of Kruskal) {lean="none: Mathlib does not have the theorem of Kruskal"}
The finite rooted trees with embeddability are a well-quasi-order. So each infinite sequence $T_0, T_1, \dots$ of finite rooted trees has $i < j$ such that $T_i$ is embeddable in $T_j$.
:::

::: proof
The size of a tree is the number of its nodes, and its parts are its child subtrees. They are smaller and embeddable in the tree. Suppose that the theorem is false. Then @lem:pdic-minimal-bad-sequence gives a bad sequence $T_0, T_1, \dots$ such that all child subtrees of all $T_i$ form a well-quasi-order $P$.

Write the child subtrees of $T_i$ one after the other, in any order. This is a word $w_i$ over $P$. By @lem:pdic-higman some $w_i$ embeds in some $w_j$ with $i < j$. So the child subtrees of $T_i$ go to different child subtrees of $T_j$, in which they are embeddable. This is case 2 of @lem:pdic-embedding-children, so $T_i$ is embeddable in $T_j$, and the sequence is not bad.
:::

## The ordinal of a tree

In Chapter 6 a tree was a sum of powers of $\omega$, and all trees together gave the ordinals below $\varepsilon_0$. An embedding could not make the ordinal smaller. We want the same with $\Gamma_0$, so sums and all functions $\varphi_{\alpha}$ must come from the shape of a tree. The *number of children* can say which operation is meant.

Let $a_1 \ge a_2 \ge \dots$ be the ordinals of the child subtrees of $T$, by size and with repetitions. The *ordinal* $h(T)$ is $F_i(a_1, a_2)$, where $i$ is the number of children, but at most 4, and a missing value is 0.

| children | $h(T) = F_i(a_1, a_2)$ |
| --- | --- |
| 0 | $F_0 = 0$ |
| 1 | $F_1 = a_1$ |
| 2 | $F_2 = a_1 + a_2$ |
| 3 | $F_3 = \varphi_{a_2}(a_1)$, but $F_3 = a_1 + a_2$ in the *special case* $\varphi_{a_2}(a_1) = a_1$ |
| 4 or more | $F_4 = \varphi_{a_1}(a_2)$ |

Three leaves at a root give $\varphi_0(0) = 1$. This is the only tree with at most four nodes that has an ordinal other than 0. If the children have the ordinals $1, 0, 0$, then the tree has 7 nodes and the ordinal $\varphi_0(1) = \omega$. One more leaf at the root gives 8 nodes and $\varphi_1(0) = \varepsilon_0$. In Chapter 6 no tree had this ordinal.

::: theorem thm:pdic-kruskal-gamma (Trees and the ordinals below Γ₀) {lean="none: Mathlib does not have the theorem of Kruskal"}

1. If $S$ is embeddable in $T$, then $h(S) \le h(T)$.
2. Each ordinal below $\Gamma_0$ is $h(T)$ for some finite tree $T$, and all $h(T)$ are below $\Gamma_0$.
3. So the theorem of Kruskal implies that there is no infinite falling sequence of codes, that is, that $\Gamma_0$ is well-ordered.
:::

::: proof
All values are below $\Gamma_0$ by @prop:pdic-gamma-closed. We use that values of $\varphi$ are powers of $\omega$, so a sum of two smaller ordinals stays smaller, and that $\varphi$ does not fall if we make the index or the argument larger. We also use $a < \varphi_a(0)$, which is true below $\Gamma_0$. Steps 1 and 2 prepare step 3, which is part 1.

*Step 1. Each $F_i$ is monotone:* if $a_1 \le b_1$ and $a_2 \le b_2$, where $a_1 \ge a_2$ and $b_1 \ge b_2$, then $F_i(a_1, a_2) \le F_i(b_1, b_2)$. Only $F_3$ is not clear. If neither pair is special, use the monotonicity of $\varphi$. If both are special, use that of the sum. There are two mixed cases.

- Only $b$ is special. Then $\varphi_{a_2}(a_1) \le \varphi_{b_2}(b_1) = b_1 \le b_1 + b_2$.
- Only $a$ is special. Then $a_2 \le a_1 \le b_1 < \varphi_{b_2}(b_1)$, so $a_1 + a_2 < \varphi_{b_2}(b_1)$.

*Step 2. More children do not make the value smaller:* $F_0 \le F_1 \le F_2 \le F_3 \le F_4$ for the same $a_1 \ge a_2$. The first two are clear. $F_2 \le F_3$: in the special case they are equal, and if not, then $a_2 \le a_1 < \varphi_{a_2}(a_1)$, so the sum is below this power of $\omega$. $F_3 \le F_4$: let $v = \varphi_{a_1}(a_2)$. We have $a_1 < \varphi_{a_1}(0) \le v$. In the special case also $a_1 + a_2 < v$. If the case is not special and $a_1 = a_2$, then $F_3 = F_4$. If it is not special and $a_2 < a_1$, then $\varphi_{a_2}(a_1) < \varphi_{a_2}(v) = v$, since $\varphi_{a_2}$ does not move the values of $\varphi_{a_1}$.

*Step 3. Embeddings.* We use induction on the number of nodes of $S$ and $T$ together, with the two cases of @lem:pdic-embedding-children. By step 2, $h(T) \ge a_1$. So $h(T)$ is at least the ordinal of each child subtree, and case 1 follows from the hypothesis. In case 2 each child subtree of $S$ has an ordinal that is at most the one of its image, and the images are different. So the largest ordinal at $S$ is at most the largest at $T$, and the second at most the second. $T$ has at least as many children as $S$. Steps 1 and 2 give $h(S) \le h(T)$.

*Step 4. Each ordinal occurs.* We use induction on the size of the code. The code 0 belongs to the tree with one node. For a sum of two or more terms, take trees for the sum without its last term and for the last term. A root with these two children has the ordinal $F_2$, which is the whole sum. Now take one term $\varphi_a(b)$. In a code $b < \varphi_a(b)$. If $b \ge a$, take three children with the ordinals $b, a, 0$. The case is not special, so $F_3 = \varphi_a(b)$. If $b < a$, take four children with the ordinals $a, b, 0, 0$. Then $F_4 = \varphi_a(b)$.

*Part 3.* Let $c_0 > c_1 > c_2 > \dots$ be codes. Step 4 gives trees with $h(T_i) = c_i$. By the theorem of Kruskal $T_i$ is embeddable in $T_j$ for some $i < j$. By part 1 then $c_i \le c_j$, against $c_i > c_j$.
:::

The code of @fig:pdic-codes gets a tree with 32 nodes in this way. The special case looks strange, but without it part 1 is false (@exr:pdic-special-case).

## What the theorem needs

Look at what the proof of part 3 needs besides the theorem of Kruskal. The trees are finite, and all the rest are facts on codes: their order is linear, sums and $\varphi$ are monotone, and the codes below a value of $\varphi$ are closed under sums. Here we have them from the ordinals. But each one is a statement about finite codes, and it can be proved by induction on their *size*. No induction along $\Gamma_0$ is hidden in the proof. H. Friedman saw that the implication from the theorem of Kruskal to "$\Gamma_0$ is well-ordered" can be proved in $\mathsf{ACA}_0$ ([@gallier1991, Section 10], and [@simpson1985]).

So a theory that contains $\mathsf{ACA}_0$ and does not prove that $\Gamma_0$ is well-ordered cannot prove the theorem of Kruskal. The theory $\mathsf{ATR}_0$ is one, which fits its ordinal in @thm:pdic-atr. Hence $\mathsf{ATR}_0$ *does not prove the theorem of Kruskal*. The one step that we did not prove here is that $\mathsf{ATR}_0$ does not prove that $\Gamma_0$ is well-ordered. Gallier states it in the same section, as a result of Friedman, K. McAloon and Simpson.

::: check chk:pdic-kruskal

1. Is the path with three nodes embeddable in a tree in which the root has two children, and each child has one child? How many different embeddings are there?
2. Find the ordinals of these two trees: a root with five leaves, and a root with two children that are both roots of three leaves.
3. Where does the proof of @thm:pdic-kruskal use that the child subtrees of *all* $T_i$ together are a well-quasi-order, and not only those of one tree?
:::
