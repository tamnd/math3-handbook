---
title: No cardinal is lost
---

Let $G$ be generic on $\operatorname{Fn}(\omega \times \omega, 2)$ over $M$, with rows $g_0, g_1, \dots$. For each $n$ let $f(n)$ be the column of the first $1$ in row $n$. A person in $M$ cannot know the function $f: \omega \to \omega$. But what can this person say about $f(3)$? If the condition $p = \{((3, 0), 0), ((3, 1), 0), ((3, 4), 1)\}$ is in $G$, then $f(3)$ is $2$, $3$ or $4$. These are the values that conditions below $p$ allow. So $M$ has a *set of possible values* for $f(3)$, and one such set for each $n$. The whole list of sets is in $M$, although $f$ is not.

## Few possible values

Now let $f$ be any function in $M[G]$ between sets of $M$. If the poset has the ccc in $M$, then each set of possible values is countable. This is the content of the next lemma, and @fig:cnch-approximation shows it.

::: figure fig:cnch-approximation {fig=f9-cnch-approximation width=0.9}
A new function $f$ and its approximation in $M$. Over each point $a$ stands the countable set $F(a)$ of the possible values. The function $F$ is in $M$. The graph of $f$ takes one element from each set, and only $M[G]$ knows which one.
:::

::: lemma lem:cnch-approximation (Countable approximation)
Let $\mathbb{P} \in M$ have the ccc in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$. Let $A, B \in M$, and let $f \in M[G]$ be a function from $A$ to $B$. Then there is a function $F \in M$ with domain $A$ such that for each $a \in A$ we have

1. $f(a) \in F(a) \subseteq B$, and
2. $F(a)$ is countable in $M$.
:::

::: proof
Let $\dot{f} \in M^{\mathbb{P}}$ be a name with $\dot{f}_G = f$. By @thm:fnam-truth there is a $p \in G$ that forces "$\dot{f}$ is a function from $\check{A}$ to $\check{B}$". For $a \in A$ let
$$ F(a) = \{b \in B : \text{some } q \le p \text{ forces } \dot{f}(\check{a}) = \check{b}\} . $$ {#eq:cnch-possible}
By @thm:fnam-definability this is a definition in $M$. So $F \in M$.

*The right value is there.* Let $b = f(a)$. Some $r \in G$ forces $\dot{f}(\check{a}) = \check{b}$. Let $q \in G$ be a common extension of $p$ and $r$. Then $q \le p$, and $q$ forces $\dot{f}(\check{a}) = \check{b}$. So $b \in F(a)$.

*There are few values.* We work in $M$. Fix $a \in A$, and for each $b \in F(a)$ choose a condition $q_b \le p$ that forces $\dot{f}(\check{a}) = \check{b}$. Let $b \ne b'$. A common extension of $q_b$ and $q_{b'}$ would force that the function $\dot{f}$ has two different values at $\check{a}$. So $q_b \perp q_{b'}$. Hence the $q_b$ are pairwise different, and $\{q_b : b \in F(a)\}$ is an antichain. It is countable by the ccc. So $F(a)$ is countable.
:::

The filter $G$ occurs only in the choice of $p$. After that everything happens in $M$.

::: example ex:cnch-approximation (With and without the ccc)
For the function $f$ at the start of this section, the empty condition forces that $\dot{f}$ is a function, and it leaves $F(n) = \omega$ for each $n$. This is a countable set, as the lemma says.

Now let $g$ be the map from $\omega$ onto $\omega_1^M$ that is given by $\operatorname{Fn}(\omega, \omega_1^M)$. Each condition $p$ is finite, so it leaves $g(n)$ open for almost all $n$. For these $n$ the set of the possible values is the whole of $\omega_1^M$. If there were an $F$ as in the lemma, then $\omega_1^M$ would be the union of the sets $F(n)$. In $M$ this is a countable union of countable sets, which is impossible. So the lemma is false for this poset. It is without the ccc, by part 2 of @prop:cnch-ccc.
:::

## Cardinals and cofinalities stay

Suppose that $M[G]$ had a map from $\omega$ onto $\omega_1^M$. With the lemma, $\omega_1^M$ would be the union of countably many sets $F(n)$, each countable in $M$, and the family of these sets would be in $M$. This is impossible, since $M$ knows that a countable union of countable sets is countable. The proof of the theorem is this argument for all regular cardinals.

::: theorem thm:cnch-ccc-cardinals (Posets with the ccc preserve cardinals)
Let $\mathbb{P} \in M$ have the ccc in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. For each limit ordinal $\lambda \in M$, the cofinality of $\lambda$ is the same in $M$ and in $M[G]$.
2. $M$ and $M[G]$ have the same cardinals, and $\omega_\alpha^{M[G]} = \omega_\alpha^M$ for each ordinal $\alpha \in M$.
:::

::: proof
*Step 1: a regular uncountable cardinal $\kappa$ of $M$ is regular in $M[G]$.* Let $\delta < \kappa$, and let $f \in M[G]$ be a function from $\delta$ to $\kappa$. We show that $f$ is bounded in $\kappa$. Take $F \in M$ as in @lem:cnch-approximation, with $A = \delta$ and $B = \kappa$. We work in $M$. For each $a < \delta$ the set $F(a)$ is a countable subset of $\kappa$. Since $\operatorname{cf} \kappa = \kappa > \omega$, it is bounded, by @lem:cof-bounded. Let $h(a) < \kappa$ be the least ordinal above all its elements. The set $\{h(a) : a < \delta\}$ has fewer than $\kappa$ elements, so it is bounded too, say by $\beta < \kappa$. Now $f(a) \in F(a)$ gives $f(a) < \beta$ for each $a < \delta$.

So in $M[G]$ no function from an ordinal $\delta < \kappa$ to $\kappa$ is cofinal. Hence $\operatorname{cf} \kappa = \kappa$ in $M[G]$. A cofinality is a cardinal (@prop:cof-cof-cof), so $\kappa$ is a regular cardinal in $M[G]$.

*Step 2: part 1.* Let $\lambda \in M$ be a limit ordinal, and let $\kappa = \operatorname{cf} \lambda$ in $M$. There is a strictly increasing cofinal function $h: \kappa \to \lambda$ in $M$. In $M[G]$ it is still such a function. We compare the cofinalities of $\lambda$ and $\kappa$ in $M[G]$, with @lem:cof-any-map. If $c: \delta \to \kappa$ is cofinal in $\kappa$, then $h \circ c$ is cofinal in $\lambda$. If $c: \delta \to \lambda$ is cofinal in $\lambda$, then the map that sends $a$ to the least $\xi$ with $h(\xi) \ge c(a)$ is cofinal in $\kappa$. So the two cofinalities are equal in $M[G]$. In $M$, $\kappa$ is $\omega$ or a regular uncountable cardinal. In both cases $\operatorname{cf} \kappa = \kappa$ in $M[G]$, for $\omega$ since it is $\omega$ in each transitive model, and otherwise by step 1.

*Step 3: part 2.* If $\kappa$ is not a cardinal in $M$, then a map in $M$ shows this, and the map is in $M[G]$. So each cardinal of $M[G]$ is a cardinal of $M$. For the converse let $\kappa$ be a cardinal of $M$. If $\kappa \le \omega$, then it is a cardinal in each transitive model. If $\kappa$ is an uncountable successor cardinal in $M$, then it is regular in $M$ (@thm:cof-successor-regular). By step 1 it is a cardinal in $M[G]$. If $\kappa$ is an uncountable limit cardinal in $M$, then it is the supremum of the successor cardinals of $M$ below it. These are cardinals in $M[G]$, and a supremum of cardinals is a cardinal.

So the infinite cardinals of $M$ and $M[G]$ are the same ordinals in the same order. The number $\alpha$ of an infinite cardinal $\omega_\alpha$ is its place in this order. So $\omega_\alpha^{M[G]} = \omega_\alpha^M$.
:::

For a poset with the ccc in $M$ we can write $\omega_1$ and $\omega_2$ without the model, and $\aleph_\alpha$ too.

::: example ex:cnch-preserved (What stays and what does not)
Let $M[G]$ come from $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. The ordinals $\omega_1^M$ and $\omega_2^M$ are its first two uncountable cardinals, and $\omega_\omega^M$ has cofinality $\omega$ in both models. But the *sizes of power sets* can change. $M$ has a bijection between $\mathcal{P}(\omega) \cap M$ and some cardinal, and $M[G]$ still has it. Only, $\mathcal{P}(\omega) \cap M$ is no longer the set of all subsets of $\omega$.
:::

::: pitfall
The theorem goes in one direction only. A poset without the ccc in $M$ can still preserve all cardinals. In Section 6.6 we meet a poset without the ccc that preserves $\omega_1$, and in the next chapters we find other reasons why cardinals stay.
:::

::: check chk:cnch-cardinals
1. For the function $f$ at the start of this section, let $p = \{((2, 0), 0), ((2, 1), 1), ((5, 3), 1)\}$. Find the sets $F(2)$ and $F(5)$ that @eq:cnch-possible gives for this $p$.
2. In the proof of @lem:cnch-approximation, where do we use the axiom of choice in $M$?
3. Suppose that each antichain of $\mathbb{P}$ in $M$ has at most $\aleph_1$ elements there. Which sizes of $F(a)$ are possible? Does step 1 of the theorem still work for $\kappa = \omega_1^M$, and for $\kappa = \omega_2^M$?
4. Let $\mathbb{P}$ have the ccc in $M$. Can $M[G]$ contain a countable set $X$ of ordinals of $M$ that is not a subset of any set of $M$ that is countable in $M$?
:::
