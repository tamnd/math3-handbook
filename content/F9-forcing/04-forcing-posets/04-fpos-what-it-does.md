---
title: What a generic object does
---

You choose the poset, and the generic filter gives you an object that you did not have in $M$. This section shows three such objects. Then it gives four forms of the definition, so that you can take the one that fits your proof.

In this section $M$ is a countable transitive model of ZFC. A *real* is here a function from $\omega$ to $2$, or the set $\{n : g(n) = 1\}$ that belongs to such a function $g$.

## The function of a generic filter

Take $\mathbb{P} = \operatorname{Fn}(\omega, 2)$ and the filter $G$ that contains the conditions $\{(0, 1)\}$, $\{(0, 1), (1, 0)\}$, $\{(0, 1), (1, 0), (2, 0)\}$ and so on. Their union is the function $g$ with $g(0) = 1$, $g(1) = 0$, $g(2) = 0, \dots$. So we do not talk about filters, if we do not want to: we talk about the function $\bigcup G$.

::: proposition prop:fpos-generic-function (The function of a generic filter)
Let $I, J \in M$ with $J \ne \emptyset$, and let $\kappa$ be an infinite cardinal of $M$. Let $\mathbb{P} = \operatorname{Fn}(I, J, \kappa)^M$, let $G$ be generic on $\mathbb{P}$ over $M$, and let $g = \bigcup G$.

1. $g$ is a function from $I$ to $J$, and $G = \{p \in \mathbb{P} : p \subseteq g\}$.
2. If $|I| \ge \kappa$ in $M$, then $g$ takes each value $j \in J$.
3. If $|I| \ge \kappa$ in $M$ and $J$ has at least two elements, then $g \notin M$.
:::

::: proof
*Part 1.* Any two members of $G$ are compatible, so they agree at each common place, and $g$ is a function. For each $i \in I$ the set $D_i = \{p \in \mathbb{P} : i \in \operatorname{dom}(p)\}$ is in $M$. It is dense, since we can add a value at $i$. So $G \cap D_i \ne \emptyset$, and $i \in \operatorname{dom}(g)$.

If $p \in G$, then $p \subseteq g$. Now let $p \in \mathbb{P}$ with $p \subseteq g$. The set $\{q \in \mathbb{P} : q \le p \text{ or } q \perp p\}$ is in $M$, and it is dense: a condition that is not incompatible with $p$ has an extension below $p$. Take $q \in G$ in this set. The functions $q$ and $p$ are both parts of $g$, so they are compatible. Hence $q \le p$, and $p \in G$.

*Part 2.* Let $j \in J$. The set $\{p \in \mathbb{P} : p(i) = j \text{ for some } i \in \operatorname{dom}(p)\}$ is in $M$. It is dense, since each condition leaves some $i \in I$ free. So $G$ meets it.

*Part 3.* The poset is atomless, so $G \notin M$ by @prop:fpos-not-in-model. By part 1, $M$ could define $G$ from $g$. So $g \notin M$.
:::

## Three objects

**A new real.** For $I = \omega$ and $J = 2$ we get a function $g: \omega \to 2$ that is not in $M$. It meets each demand of $M$. So $\{n : g(n) = 1\}$ is the set $b$ of Section 4.1.

**A map from $\omega$ onto a large ordinal.** Let $\lambda \in M$ be an infinite ordinal, and take $\operatorname{Fn}(\omega, \lambda)$. A condition is a finite list of values such as $\{(0, \omega + 1), (3, 7)\}$. Part 2 says that $g$ is a map from $\omega$ *onto* $\lambda$. Let $\lambda$ be uncountable in $M$, for example $\lambda = \omega_1^M$. There is no map from $\omega$ onto $\lambda$ in $M$. But in each transitive model that contains the elements of $M$ and $G$, there is such a map, and $\lambda$ is countable there. So the ordinal that $M$ calls $\omega_1$ is not a cardinal in the larger model. We say that $\operatorname{Fn}(\omega, \lambda)$ *collapses* $\lambda$. Finite pieces of information, taken together, can destroy a cardinal.

**A long list of different reals.** Let $\lambda = \omega_2^M$, the ordinal that $M$ calls $\omega_2$, and take $\operatorname{Fn}(\lambda \times \omega, 2)$. A condition decides finitely many entries in a table of zeros and ones, with a row for each $\alpha < \lambda$ and a column for each $n \in \omega$. The generic function $g: \lambda \times \omega \to 2$ fills the table. The row number $\alpha$ is the real $g_\alpha$ with $g_\alpha(n) = g(\alpha, n)$.

Two rows are different. For $\alpha \ne \beta$ consider
$$ D_{\alpha, \beta} = \{p : p(\alpha, n) \ne p(\beta, n) \text{ for some } n \text{ with } (\alpha, n), (\beta, n) \in \operatorname{dom}(p)\} . $$
This set is in $M$. It is dense: a condition $p$ is finite, so there is a column $n$ in which $p$ decides nothing. We add the values $p(\alpha, n) = 0$ and $p(\beta, n) = 1$. So $G$ meets $D_{\alpha, \beta}$, and $g_\alpha \ne g_\beta$. We have a one-to-one map $\alpha \mapsto g_\alpha$ from $\omega_2^M$ into the set of the reals.

::: pitfall
This does not show yet that the [[continuum-hypothesis]] fails in a larger model. The set $\omega_2^M$ is a countable ordinal in $V$. In the larger model it has $\omega_2^M$ many reals, but is $\omega_2^M$ still the second uncountable cardinal there? The example before shows that a generic filter can destroy cardinals. For $\operatorname{Fn}(\lambda \times \omega, 2)$ the answer is good, but this needs a new idea. It comes in Chapter 6.
:::

## Four forms of the definition

::: proposition prop:fpos-equivalent (Which sets must a generic filter meet?)
Let $\mathbb{P} \in M$ be a forcing poset, and let $G$ be a filter on $\mathbb{P}$. The following are equivalent.

1. $G$ meets each dense set $D \in M$, so $G$ is generic over $M$.
2. $G$ meets each open dense set $D \in M$.
3. $G$ meets each predense set $D \in M$.
4. $G$ meets each maximal antichain $A \in M$.
:::

::: proof
*From 1 to 2.* An open dense set is dense.

*From 2 to 3.* Let $D \in M$ be predense. Its downward closure $\mathord{\downarrow} D$ is in $M$, and it is open dense (Section 4.2). Take $q \in G \cap \mathord{\downarrow} D$. Then $q \le d$ for some $d \in D$, and $d \in G$ since $G$ is closed upward.

*From 3 to 4.* A maximal antichain is predense by part 2 of @lem:fpos-maximal-antichain.

*From 4 to 1.* Let $D \in M$ be dense. The axiom of choice is true in $M$, and so @lem:fpos-maximal-antichain is true in $M$. Its part 3 gives a set $A \in M$ with $A \subseteq D$ that is a maximal antichain in $M$. The notion is absolute, so $A$ is a maximal antichain. Take $p \in G \cap A$. Then $p \in G \cap D$.
:::

Only the last step uses choice in $M$. For the first three forms, a model of ZF is enough.

The fourth form explains the word "decision". A maximal antichain $A \in M$ is a question with one answer for each $a \in A$. A generic filter contains *exactly one* element of $A$: at least one by the proposition, and at most one since two members of $A$ are incompatible. For example, the conditions $\{(5, 0)\}$ and $\{(5, 1)\}$ are the two answers to the question "what is $g(5)$?".

## Dense below a condition

Often a set is dense only below some condition that we know to be in $G$. This is enough.

::: proposition prop:fpos-dense-below (Dense below a member)
Let $G$ be generic on $\mathbb{P}$ over $M$, and let $E \in M$ with $E \subseteq \mathbb{P}$.

1. If $E$ is dense below some $p \in G$, then $G \cap E \ne \emptyset$.
2. Either $G \cap E \ne \emptyset$, or there is a $q \in G$ that is incompatible with each $e \in E$.
3. If $G'$ is a filter on $\mathbb{P}$ with $G \subseteq G'$, then $G' = G$.
:::

::: proof
*Part 1.* Let $D = E \cup \{q \in \mathbb{P} : q \perp p\}$. This set is in $M$. It is dense: let $q \in \mathbb{P}$. If $q \perp p$, then $q \in D$. If not, take $r \le p$ with $r \le q$, and then $e \in E$ with $e \le r$. So $G$ meets $D$. No member of $G$ is incompatible with $p$, so $G$ meets $E$.

*Part 2.* Let $D$ be the set of the conditions $q$ such that $q \le e$ for some $e \in E$, or $q \perp e$ for all $e \in E$. It is in $M$ and dense: a condition that is not of the second kind is compatible with some $e \in E$, so it has an extension of the first kind. Take $q \in G \cap D$. If $q \le e$ with $e \in E$, then $e \in G \cap E$. If not, then $q$ is as we want.

*Part 3.* Let $p \in G'$. If $p \notin G$, then part 2 for $E = \{p\}$ gives a $q \in G$ with $q \perp p$. But $q$ and $p$ are both in the filter $G'$. This is a contradiction.
:::

::: example ex:fpos-generic-ultrafilter (Sides taken by a generic filter)
Let $\mathbb{P}$ be the poset of the infinite subsets of $\omega$ that are in $M$, ordered by inclusion, and let $G$ be generic over $M$. Suppose that the set $a$ of the even numbers is in $G$. The set
$$ E = \{x \in \mathbb{P} : x \subseteq a \text{ and either } 4 \mid n \text{ for all } n \in x, \text{ or } 4 \nmid n \text{ for all } n \in x\} $$
is dense below $a$, since one of the two parts of an infinite set of even numbers is infinite. So $G$ contains some $x \in E$, and with $x$ it contains the set of the multiples of 4 or the set of the even numbers that are not multiples of 4. In the same way, for each $X \in M$ with $X \subseteq \omega$, the filter $G$ contains exactly one of the sets $X$ and $\omega \setminus X$.
:::

Part 3 says that a generic filter cannot be made larger. So different generic filters are never comparable by inclusion.

::: check chk:fpos-what-it-does
1. Let $g: \omega \to 2$ be the function of a generic filter on $\operatorname{Fn}(\omega, 2)$. Show that $g(n) = g(n + 1) = g(n + 2)$ for infinitely many $n$.
2. Let $\lambda = \omega_1^M$, and let $g: \omega \to \lambda$ be given by a generic filter on $\operatorname{Fn}(\omega, \lambda)$. Show that for each $\alpha < \lambda$ there is an $n$ with $g(n) = \alpha$ and $g(n + 1) = \alpha + 1$.
3. In the table with the rows $g_\alpha$, let $\alpha \ne \beta$. Show that $g_\alpha(n) = g_\beta(n)$ for infinitely many $n$.
4. Let $E \in M$ be a subset of $\mathbb{P}$ such that $G \cap E = \emptyset$. Can $E$ be predense?
:::
