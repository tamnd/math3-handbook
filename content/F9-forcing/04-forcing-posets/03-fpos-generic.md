---
title: Generic filters
---

The construction of Section 4.1 gives a sequence of conditions, and each condition is stronger than the one before it. But the same set $b$ can come from many sequences. This section replaces the sequence by the set of *all* conditions that are true of $b$.

## From a set to a filter

Take $b = \{0, 2, 3\}$ and its function $g: \omega \to 2$ with $g(k) = 1$ if and only if $k \in b$. The conditions of $\operatorname{Fn}(\omega, 2)$ that are true of $b$ form the set $G_b = \{p : p \subseteq g\}$. For example, $\{(0, 1), (1, 0)\} \in G_b$ and $\{(1, 1)\} \notin G_b$. The set $G_b$ has three properties. The condition that says nothing is true. If $p$ is true of $b$, then each weaker condition is true of $b$. And if $p$ and $q$ are true of $b$, then $p \cup q$ is true of $b$ too.

::: definition def:fpos-generic (Filters and generic filters)
Let $\mathbb{P}$ be a forcing poset. A *filter* on $\mathbb{P}$ is a set $G \subseteq \mathbb{P}$ such that

1. $\mathbb{1} \in G$;
2. if $p \in G$ and $p \le q$, then $q \in G$;
3. if $p, q \in G$, then there is an $r \in G$ with $r \le p$ and $r \le q$.

Let $\mathcal{D}$ be a set of dense subsets of $\mathbb{P}$. The filter $G$ is *$\mathcal{D}$-generic* if $G \cap D \ne \emptyset$ for each $D \in \mathcal{D}$.

Let $M$ be a transitive model of ZFC with $\mathbb{P} \in M$. A **generic filter** on $\mathbb{P}$ over $M$ is a filter $G$ on $\mathbb{P}$ with $G \cap D \ne \emptyset$ for each dense subset $D$ of $\mathbb{P}$ with $D \in M$. We also say that $G$ is $\mathbb{P}$-generic over $M$.
:::

::: figure fig:fpos-filter {fig=f9-fpos-filter width=0.8}
A filter, in colour. With $p$ and $q$ it contains a common extension $r$, and with $r$ it contains everything above $r$. The conditions $s$ and $t$ are not in the filter: $s$ is incompatible with $r$, and $t$ is stronger than $r$, but nothing asks for it.
:::

@fig:fpos-filter shows the second and the third property. Note that the common extension $r$ must be *in* $G$. So any two members of a filter are compatible, and a filter has at most one element in common with each antichain.

You know the word filter from F3. A [[set-filter]] on a set $S$ (@def:club-filter) is the same as a filter on the poset of the non-empty subsets of $S$, ordered by inclusion with the largest element $S$.

## What the model can see

In the rest of this chapter $M$ is a [[countable-transitive-model]] of ZFC. As in Section 1.7, this means a model of a finite list of axioms that is long enough for the argument (@rem:absm-finite-list). The poset $\mathbb{P}$ and its order are elements of $M$.

There are two readings of "$D$ is dense": it can be true in $V$ or true in $M$. For $D \in M$ the two are the same. Indeed, "$D$ is dense in $\mathbb{P}$" is the formula
$$ \forall p \in \mathbb{P}\ \exists d \in D\ (d \le p) , $$
where $d \le p$ says that the pair $(d, p)$ is an element of the relation. All quantifiers have a bound, so this is a $\Delta_0$ formula, and it is absolute for $M$ by @thm:absm-delta-zero and @prop:absm-basic-notions. In the same way the notions "forcing poset", "compatible", "antichain", "maximal antichain" (use part 2 of @lem:fpos-maximal-antichain), "predense", "open" and "filter" are absolute. But the *collection* of the dense sets is not. The model has only countably many dense subsets of $\mathbb{P}$, and $V$ can have more.

Is $\operatorname{Fn}(I, J)$ in $M$? Let $I, J \in M$. Each finite subset of $I \times J$ is in $M$, since $M$ is closed under pairs and under unions of two sets. So $M$ and $V$ have the same finite partial functions, and $\operatorname{Fn}(I, J)^M = \operatorname{Fn}(I, J)$. For $\kappa > \omega$ this fails in general: $\operatorname{Fn}(I, J, \kappa)^M$ contains only those small partial functions that are elements of $M$.

## Existence

::: lemma lem:fpos-rasiowa-sikorski (Rasiowa and Sikorski)
Let $\mathbb{P}$ be a forcing poset, let $p \in \mathbb{P}$, and let $D_0, D_1, D_2, \dots$ be dense subsets of $\mathbb{P}$. Then there is a filter $G$ on $\mathbb{P}$ with $p \in G$ and with $G \cap D_n \ne \emptyset$ for each $n$.
:::

This is the **Rasiowa-Sikorski lemma**. The proof is the construction of Section 4.1.

::: proof
Let $p_0 = p$. If $p_n$ is chosen, then choose $p_{n + 1} \in D_n$ with $p_{n + 1} \le p_n$. This is possible, since $D_n$ is dense. Infinitely many choices in a row need the principle of dependent choice (@def:cho-dependent-choice). If $\mathbb{P}$ is countable, take the first suitable condition in a fixed list of $\mathbb{P}$, and no choice is needed. We get
$$ p = p_0 \ge p_1 \ge p_2 \ge \cdots . $$
Let $G = \{q \in \mathbb{P} : p_n \le q \text{ for some } n\}$. Then $p \in G$, and $p_{n + 1} \in G \cap D_n$. The set $G$ contains $\mathbb{1}$, and it is closed upward since $\le$ is transitive. If $p_m \le q$ and $p_n \le q'$ with $m \le n$, then $p_n \le p_m \le q$, so $p_n$ is a common extension of $q$ and $q'$ in $G$.
:::

::: corollary cor:fpos-generic-exists (Generic filters exist)
Let $M$ be a countable transitive model of ZFC, let $\mathbb{P} \in M$ be a forcing poset, and let $p \in \mathbb{P}$. Then there is a generic filter $G$ on $\mathbb{P}$ over $M$ with $p \in G$.
:::

::: proof
The set of the dense subsets of $\mathbb{P}$ that are elements of $M$ is a subset of $M$, so it is countable. List it as $D_0, D_1, \dots$ and use @lem:fpos-rasiowa-sikorski.
:::

The list $D_0, D_1, \dots$ exists in $V$. It is not an element of $M$ in general. So this proof does not say that $G$ is in $M$, and we shall see that usually it is not.

::: figure fig:fpos-run {fig=f9-fpos-run width=0.95}
A decreasing sequence of conditions that enters five dense sets. Each oval is one dense set, and the condition $p_n$ is in the first $n$ ovals. The condition $p_4$ is equal to $p_3$, since $p_3$ is in the fourth set already. The generic filter consists of all conditions above some $p_n$.
:::

::: example ex:fpos-run (Five demands)
We work in $\operatorname{Fn}(\omega, 2)$ with these five dense sets: (1) the number 3 is in the domain; (2) the value 1 occurs at a place $\ge 5$; (3) the values 1, 1, 0 occur at three places in a row; (4) the condition is not a part of the function of the set of the even numbers; (5) the value 0 occurs as often as the value 1. We write a condition as a sequence of signs, with a dot at each place without a value.

| $n$ | $p_n$ | Why |
|---|---|---|
| 0 | $\emptyset$ | the start |
| 1 | ${\cdot}{\cdot}{\cdot}0$ | 3 is in the domain |
| 2 | ${\cdot}{\cdot}{\cdot}0{\cdot}1$ | the value at 5 is 1 |
| 3 | $1100{\cdot}1$ | the block 1, 1, 0 starts at the place 0 |
| 4 | $1100{\cdot}1$ | the value at 1 is 1, and 1 is not even |
| 5 | $110001$ | three times 0 and three times 1 |

@fig:fpos-run shows the run. The set (5) is dense but not open. A later step can destroy the balance, but this does not matter: the filter contains $p_5$, and this is all that the lemma promises.
:::

::: example ex:fpos-misses-one (Three dense sets, and a fourth one)
Let $r = \{(0, 1), (1, 0), (2, 1)\}$ and $G = \{p : p \subseteq r\}$. This is a filter on $\operatorname{Fn}(\omega, 2)$ with 8 elements. It meets the dense sets $D_n = \{p : n \in \operatorname{dom}(p)\}$ for $n = 0, 1, 2$, and it misses $D_3$. So it is $\{D_0, D_1, D_2\}$-generic and not $\{D_0, D_1, D_2, D_3\}$-generic.

Now let $a$ be the function of the set of the even numbers and $G_a = \{p : p \subseteq a\}$. This filter meets each $D_n$. But it misses the dense set of the conditions that differ from $a$ at some place. Since $a \in M$, this dense set is in $M$, and $G_a$ is not generic over $M$.
:::

## Is the generic filter in the model?

::: example ex:fpos-three-conditions (A poset with nothing to decide twice)
Let $\mathbb{P} = \{\mathbb{1}, a, b\}$ with $a \perp b$. A dense set must contain $a$ and $b$, since $a$ is the only extension of $a$. So the dense sets are $\{a, b\}$ and $\mathbb{P}$. There are three filters: $\{\mathbb{1}\}$, $\{\mathbb{1}, a\}$ and $\{\mathbb{1}, b\}$. The first misses the dense set $\{a, b\}$. The other two are generic over $M$, and both are elements of $M$. Such a poset adds nothing to $M$.
:::

The conditions $a$ and $b$ end the search: below them there is no choice left. If there is always a choice, then the result is different.

::: proposition prop:fpos-not-in-model (A generic filter is new)
Let $\mathbb{P} \in M$ be a forcing poset in which each condition has two incompatible extensions, and let $G$ be generic on $\mathbb{P}$ over $M$. Then $G \notin M$.
:::

::: proof
Suppose that $G \in M$. Then the set $D = \mathbb{P} \setminus G$ is in $M$. It is dense: let $p \in \mathbb{P}$, and let $q, r$ be incompatible extensions of $p$. The two members of a filter are always compatible, so $q$ and $r$ are not both in $G$. Hence $q \in D$ or $r \in D$. Now $G$ is generic over $M$, so $G \cap D \ne \emptyset$. But $G$ and $\mathbb{P} \setminus G$ have no common element. This is a contradiction.
:::

The demand $D$ says "be different from $G$", as the demand $D_b$ did in Section 4.1. The proof also shows that no filter on such a poset meets *all* dense subsets in $V$: take $V$ in place of $M$.

The hypothesis is needed exactly where the search can end. Suppose that $p \in \mathbb{P}$ has no two incompatible extensions, and let $G_p$ be the set of the conditions that are compatible with $p$. Then $G_p \in M$, and $G_p$ is a filter that meets all dense sets (@exr:fpos-minimal shows the main case).

::: pitfall
"$G$ meets all dense sets" is not the definition. For an atomless poset no filter does this. A generic filter over $M$ meets the dense sets *that are elements of $M$*. If you use genericity in a proof, you must first check that your dense set is in $M$. For this it is enough to define the set in $M$ from elements of $M$.
:::

::: check chk:fpos-generic
1. How many filters are there on $\operatorname{Fn}(2, 2)$, and how many of them are generic over $M$?
2. Let $G$ be generic on $\operatorname{Fn}(\omega, 2)$ over $M$. Is there a $p \in G$ with exactly 1000 elements? Is there a $p \in G$ in which the value 1 occurs at 1000 places in a row?
3. Let $D \in M$ be dense and open, and let $G$ be generic over $M$. Show that $G \cap D$ has infinitely many elements if $\mathbb{P}$ is atomless.
:::
