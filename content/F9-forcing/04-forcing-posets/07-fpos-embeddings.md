---
title: When two posets do the same work
---

Two posets can look different and still give the same generic objects. This section says how to compare them.

## The same four ends

Compare $\operatorname{Fn}(2, 2)$ with the tree of all sequences of zeros and ones of length at most 2. The first poset has nine conditions, the second has seven. The tree lacks the conditions ${\cdot}0$ and ${\cdot}1$, since it decides the place 0 first. But below each condition of both posets there is one of the four conditions $00$, $01$, $10$ and $11$. A generic filter contains one of these four, and then we know the whole filter. @fig:fpos-embedding shows the common part.

::: figure fig:fpos-embedding {fig=f9-fpos-embedding width=0.98}
Two posets with the same dense part, in colour. Left: $\operatorname{Fn}(2, 2)$. Right: the tree of the sequences of length at most 2. The other conditions are different, but each generic filter is fixed by its element in the coloured part.
:::

## Two kinds of maps

::: definition def:fpos-embedding (Dense and complete embeddings)
Let $\mathbb{P}$ and $\mathbb{Q}$ be forcing posets. A map $i: \mathbb{P} \to \mathbb{Q}$ is a *complete embedding* if for all $p, p' \in \mathbb{P}$ and $q \in \mathbb{Q}$:

1. if $p \le p'$, then $i(p) \le i(p')$;
2. if $p \perp p'$, then $i(p) \perp i(p')$;
3. there is a condition $r \in \mathbb{P}$ such that $i(r')$ is compatible with $q$ for each $r' \le r$. Such an $r$ is called a *reduction* of $q$ to $\mathbb{P}$.

The map $i$ is a **dense embedding** if it has the properties 1 and 2, and for each $q \in \mathbb{Q}$ there is an $r \in \mathbb{P}$ with $i(r) \le q$.
:::

Property 1 gives also the converse of property 2: if $r$ is a common extension of $p$ and $p'$, then $i(r)$ is one of $i(p)$ and $i(p')$. We do not ask that $i$ is one-to-one, or that $i(p) \le i(p')$ gives $p \le p'$. A dense embedding is complete: if $i(r) \le q$, then $i(r') \le i(r) \le q$ for all $r' \le r$. The map $e: \mathbb{P} \to \operatorname{RO}(\mathbb{P})^+$ of @thm:fpos-completion is a dense embedding.

::: example ex:fpos-embeddings (Dense, complete, or neither)
*Dense.* The inclusion of $2^{<\omega}$ in $\operatorname{Fn}(\omega, 2)$. A finite partial function can be extended until its domain is a number $n$. Two sequences that are incompatible in the tree have different values at a common place, so they are incompatible in $\operatorname{Fn}(\omega, 2)$ too.

*Complete but not dense.* The inclusion of $\operatorname{Fn}(E, 2)$ in $\operatorname{Fn}(\omega, 2)$, where $E$ is the set of the even numbers. No condition with an even domain is below $\{(1, 0)\}$. But each $q \in \operatorname{Fn}(\omega, 2)$ has the reduction $r = q \restriction E$. If $r' \in \operatorname{Fn}(E, 2)$ and $r' \supseteq r$, then $r' \cup q$ is a condition.

*Not complete.* Let $p = \{(0, 0)\}$, and take the inclusion of $\{\mathbb{1}, p\}$ in $\operatorname{Fn}(\omega, 2)$. The condition $q = \{(0, 1)\}$ has no reduction: $p$ is an extension of $\mathbb{1}$ and of $p$, and $p \perp q$. The small poset does not know that there is something besides $p$.
:::

## Generic filters move along

::: lemma lem:fpos-dense-embedding (Embeddings and generic filters)
Let $\mathbb{P}$, $\mathbb{Q}$ and the map $i: \mathbb{P} \to \mathbb{Q}$ be elements of $M$. For $G \subseteq \mathbb{P}$ let $G^* = \{q \in \mathbb{Q} : i(p) \le q \text{ for some } p \in G\}$.

1. Let $i$ be a complete embedding. If $H$ is generic on $\mathbb{Q}$ over $M$, then $i^{-1}[H]$ is generic on $\mathbb{P}$ over $M$.
2. Let $i$ be a dense embedding. If $G$ is generic on $\mathbb{P}$ over $M$, then $G^*$ is generic on $\mathbb{Q}$ over $M$.
3. Let $i$ be a dense embedding. The maps $G \mapsto G^*$ and $H \mapsto i^{-1}[H]$ between the generic filters on $\mathbb{P}$ and those on $\mathbb{Q}$ are inverse to each other. A transitive model of ZF that contains $M$ as a subset contains $G$ if and only if it contains $G^*$.
:::

::: proof
*Part 1.* Let $G = i^{-1}[H]$. We first show that $G \cap D \ne \emptyset$ for each dense $D \in M$ of $\mathbb{P}$. The set $i[D]$ is in $M$, and it is predense in $\mathbb{Q}$: let $q \in \mathbb{Q}$ have the reduction $r$, and let $d \le r$ with $d \in D$. Then $i(d)$ is compatible with $q$. By @prop:fpos-equivalent, $H$ contains some $i(d)$ with $d \in D$, and $d \in G \cap D$.

Now we show that $G$ is a filter. It is closed upward by property 1 of $i$. It is not empty, since it meets the dense set $\mathbb{P}$, so $\mathbb{1} \in G$. Let $p, p' \in G$. The set
$$ D = \{r \in \mathbb{P} : r \perp p, \text{ or } r \perp p', \text{ or both } r \le p \text{ and } r \le p'\} $$
is in $M$ and dense. Take $r \in G \cap D$. If $r \perp p$, then $i(r) \perp i(p)$, but both are in $H$. So this is impossible, and $r \perp p'$ is impossible too. Hence $r$ is a common extension of $p$ and $p'$ in $G$.

*Part 2.* $G^*$ is closed upward and contains $\mathbb{1}$. If $i(p) \le q$ and $i(p') \le q'$ with $p, p' \in G$, then $i(r)$ is a common extension of $q$ and $q'$ in $G^*$, where $r \in G$ is a common extension of $p$ and $p'$. Now let $D \in M$ be an open dense set of $\mathbb{Q}$. By @prop:fpos-equivalent it is enough to meet such sets. Let $E = \{p \in \mathbb{P} : i(p) \in D\}$. We show that $E$ is dense. Given $p$, take $d \in D$ with $d \le i(p)$, and $p'$ with $i(p') \le d$. Then $i(p') \in D$, since $D$ is open. The conditions $p$ and $p'$ are compatible, since $i(p') \le i(p)$. A common extension $r$ has $i(r) \le i(p')$, so $r \in E$ and $r \le p$. So there is a $p \in G \cap E$, and $i(p) \in G^* \cap D$.

*Part 3.* $G \subseteq i^{-1}[G^*]$, and both sets are generic filters by parts 1 and 2. So they are equal by part 3 of @prop:fpos-dense-below. In the same way $(i^{-1}[H])^* \subseteq H$, since $H$ is closed upward, and so the two are equal. Each of $G$ and $G^*$ can be computed from the other with the map $i \in M$.
:::

So for the inclusion of $2^{<\omega}$ in $\operatorname{Fn}(\omega, 2)$ we can use the one or the other poset for a new real. A generic filter on the tree is a branch.

## One countable poset

There are very many countable posets. But if each condition has two incompatible extensions, then all of them do the same work.

::: theorem thm:fpos-countable-atomless (The countable atomless posets)
Let $\mathbb{P}$ be a countable forcing poset in which each condition has two incompatible extensions. Then there is a dense embedding of the tree $\omega^{<\omega}$ into $\mathbb{P}$.
:::

::: proof
*Step 1.* We claim: for each open dense set $D$ and each $q \in \mathbb{P}$ there is an infinite set $A \subseteq D$ of pairwise incompatible extensions of $q$ such that each extension of $q$ is compatible with some $a \in A$.

Let $r_0, s_0$ be incompatible extensions of $q$, let $r_1, s_1$ be incompatible extensions of $s_0$, and so on. Then $r_0, r_1, r_2, \dots$ are pairwise incompatible, since $r_m \perp s_m$ and $r_n \le s_m$ for $m < n$. Choose $d_n \le r_n$ with $d_n \in D$. The set $\{d_0, d_1, \dots\}$ is an infinite antichain in $D$ below $q$. Extend it to an antichain $A$ that is maximal among all antichains of elements of $D$ below $q$. If $r \le q$ were incompatible with all $a \in A$, then we could add an extension $d \le r$ with $d \in D$ to $A$. So $A$ is as we want.

*Step 2.* Let $\mathbb{P} = \{p_0, p_1, p_2, \dots\}$, where repetitions are allowed. The set $D_n = \{q : q \le p_n \text{ or } q \perp p_n\}$ is open and dense. We define $j: \omega^{<\omega} \to \mathbb{P}$ by recursion on the length. Let $j(\emptyset) = \mathbb{1}$. If $s$ has length $n$ and $j(s)$ is defined, take a set $A_s \subseteq D_n$ as in Step 1 for $q = j(s)$, and let $j(s^\frown 0), j(s^\frown 1), \dots$ be a list of $A_s$ without repetition.

*Step 3.* The map $j$ is a dense embedding. If $t$ extends $s$, then $j(t) \le j(s)$ by construction. If $s$ and $t$ are incompatible, then there are a sequence $u$ and numbers $k \ne l$ such that $s$ extends $u^\frown k$ and $t$ extends $u^\frown l$. Since $j(u^\frown k) \perp j(u^\frown l)$, also $j(s) \perp j(t)$.

For the last property we show by induction on $n$ that each $p \in \mathbb{P}$ is compatible with $j(s)$ for some $s$ of length $n$. This is clear for $n = 0$. If $r$ is a common extension of $p$ and $j(s)$, then $r$ is compatible with some element of $A_s$, so $p$ is compatible with some $j(s^\frown k)$. Now let $p = p_n$, and take $s$ of length $n + 1$ such that $j(s)$ is compatible with $p_n$. Since $j(s) \in D_n$, we get $j(s) \le p_n$.
:::

If $\mathbb{P} \in M$ is countable in $M$, then the theorem is true in $M$, and $M$ has such a map $j$. With @lem:fpos-dense-embedding we see that every such poset gives the same extensions as $\omega^{<\omega}$. So a new real from $\operatorname{Fn}(\omega, 2)$ and a new function from $\operatorname{Fn}(\omega, \omega)$ come together: from one of them you can compute one of the other kind.

::: example ex:fpos-tree-code (From natural numbers to bits)
For $\mathbb{P} = 2^{<\omega}$ we can write down a dense embedding. Let
$$ j(k_0, k_1, \dots, k_{m - 1}) = 0^{k_0}\, 1\, 0^{k_1}\, 1 \cdots 0^{k_{m - 1}}\, 1 , $$
where $0^k$ stands for $k$ zeros. For example, $j(2, 0, 3) = 00110001$. The values are the empty sequence and all sequences that end with 1. Each $s$ has the extension $s^\frown 1$ of this kind, so the image is dense. If two sequences of numbers differ first at the place $m$, then the two values differ at the first place where one of them has the next 1 and the other one still has 0.
:::

::: pitfall
A dense subset must be dense in the *larger* poset with its own order, and incompatible conditions must stay incompatible. If you keep a subset and forget some of its order, both can fail. And two posets can give the same generic objects without a dense embedding from one to the other. Then compare their completions.
:::

::: check chk:fpos-embeddings
1. Let $E$ be the set of the even numbers and $q = \{(0, 1), (1, 0), (4, 0)\}$. Find two reductions of $q$ to $\operatorname{Fn}(E, 2)$.
2. In @ex:fpos-tree-code, compute $j(0, 0, 2)$ and find $s$ with $j(s) = 0101$. Which infinite sequences of bits do not come from a function $\omega \to \omega$?
3. Let $i: \mathbb{P} \to \mathbb{Q}$ be a dense embedding, and let $\mathbb{P}$ be atomless. Show that $\mathbb{Q}$ is atomless.
:::
