---
title: Forcing CH
---

We come from the other side. Let $M$ be a model in which CH is false, say with $2^{\aleph_0} = \aleph_7$. Can an extension of $M$ satisfy CH? We would need a list of all reals with $\omega_1$ entries. $M$ has too many reals for such a list, but a generic filter can write one. The danger is again that the filter does more than we want. If it adds new reals while it lists the old ones, then the list is not complete.

## Conditions that are countable

Take a table with $\omega_1$ rows and $\omega$ columns. We fill it with zeros and ones, but now a condition may decide *countably many* entries. One condition can fill a whole row. Let $x$ be any real of $M$, and let $p$ be a condition. It is countable, so some row is empty in $p$, and we can write $x$ into this row. So it is dense that $x$ occurs as a row. This will be the list. The next lemma says why no new real appears.

To have fewer indices, we put the rows one after the other into one long row of length $\omega_1$. Each ordinal below $\omega_1$ is $\omega \cdot \alpha + n$ for exactly one $\alpha < \omega_1$ and one $n \in \omega$. The poset is
$$ \mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M , $$
the set of all $p \in M$ that are functions from a countable set of ordinals below $\omega_1^M$ to $2$, where "countable" is read in $M$.

::: lemma lem:cnch-union-condition (Countably many steps)
Let $(p_n)_{n \in \omega}$ be a sequence in $M$ of conditions of $\mathbb{P}$ with $p_0 \ge p_1 \ge p_2 \ge \dots$. Then $q = \bigcup_n p_n$ is a condition, and $q \le p_n$ for each $n$.
:::

::: proof
Each $p_{n + 1}$ is a function that extends $p_n$. So $q$ is a function. It is in $M$, since the sequence is. In $M$ its domain is a countable union of countable sets, so it is countable.
:::

For finite conditions this is false. The conditions $\{(0, 0)\}$, $\{(0, 0), (1, 0)\}, \dots$ of $\operatorname{Fn}(\omega, 2)$ have no common extension. We use the lemma as in @fig:cnch-countable-conditions: one condition $q$ decides infinitely many values.

::: figure fig:cnch-countable-conditions {fig=f9-cnch-countable-conditions width=0.92}
A decreasing sequence of countable conditions, drawn as longer and longer pieces of a table row. Each $p_{n + 1}$ decides one more value of the function $f$. The union $q$ is again a condition, and it decides all values. So the whole function $f$ is already in $M$.
:::

## CH in the extension

::: theorem thm:cnch-force-ch (Forcing CH)
Let $M$ be a countable transitive model of ZFC, let $\mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. If $A \in M$ and $f \in M[G]$ is a function from $\omega$ to $A$, then $f \in M$. In particular $M$ and $M[G]$ have the same reals, and $\omega_1^{M[G]} = \omega_1^M$.
2. CH is true in $M[G]$.
:::

::: proof
*Part 1.* Let $\dot{f}$ be a name with the value $f$. By @thm:fnam-truth some $p \in G$ forces "$\dot{f}$ is a function from $\check{\omega}$ to $\check{A}$". Let $D$ be the set of the conditions $q \le p$ for which there is a function $h: \omega \to A$ in $M$ such that $q \Vdash \dot{f} = \check{h}$. By @thm:fnam-definability this set is in $M$. We show that it is dense below $p$.

Let $r \le p$. We work in $M$. Let $p_0 = r$. If $p_n \le p$ is chosen, then $p_n$ forces that $\dot{f}(\check{n})$ is an element of $\check{A}$. The maximum principle (@lem:fnam-maximum) gives a name for this element. By @lem:fnam-decide there are a condition $p_{n + 1} \le p_n$ and an $a_n \in A$ such that $p_{n + 1} \Vdash \dot{f}(\check{n}) = \check{a}_n$. With choice in $M$ we get the two sequences $(p_n)$ and $(a_n)$ in $M$, as in @fig:cnch-countable-conditions. Let $q = \bigcup_n p_n$. By @lem:cnch-union-condition it is a condition below all $p_n$. Let $h(n) = a_n$. Then $h \in M$, and $q$ forces $\dot{f}(\check{n}) = \check{h}(\check{n})$ for each $n \in \omega$. So $q \Vdash \dot{f} = \check{h}$: in each extension with $q$ in the filter, the two functions have the domain $\omega$ and agree at each $n$. Hence $q \in D$ and $q \le r$.

By @prop:fpos-dense-below the filter $G$ meets $D$. So $f = h \in M$.

With $A = 2$ we see that each real of $M[G]$ is in $M$. With $A = \omega_1^M$ we see that a map in $M[G]$ from $\omega$ to $\omega_1^M$ is in $M$, so it is not onto. Hence $\omega_1^M$ is uncountable in $M[G]$. All smaller ordinals are countable in $M$, and so in $M[G]$. So $\omega_1^{M[G]} = \omega_1^M$. We write $\omega_1$ for it.

*Part 2.* Let $g = \bigcup G$. It is a function from $\omega_1$ to $2$ by @prop:fpos-generic-function, and it is in $M[G]$. For $\alpha < \omega_1$ let $g_\alpha(n) = g(\omega \cdot \alpha + n)$. We show that the map $\alpha \mapsto g_\alpha$ is onto the set of all reals of $M[G]$.

Let $x \in 2^\omega$ be in $M[G]$. By part 1, $x \in M$. Let $D_x$ be the set of the conditions $p$ for which there is an $\alpha < \omega_1$ with $p(\omega \cdot \alpha + n) = x(n)$ for all $n \in \omega$. It is in $M$. It is dense: the domain of a condition $r$ is countable in $M$, so all its elements are smaller than $\omega \cdot \alpha$ for some $\alpha < \omega_1$. Then $r$ decides nothing at the places $\omega \cdot \alpha + n$, and the function $r \cup \{(\omega \cdot \alpha + n, x(n)) : n \in \omega\}$ is a condition in $D_x$. So $G$ meets $D_x$, and $x = g_\alpha$ for some $\alpha$.

So $M[G]$ has a map from $\omega_1$ onto $2^\omega$. Hence $2^{\aleph_0} \le \aleph_1$ in $M[G]$, and CH is true there.
:::

There is no hypothesis about CH in $M$. If CH is true in $M$, then the theorem gives a second proof that it stays true. If it is false, then something else must break.

::: example ex:cnch-collapse-continuum (The price)
Let $2^{\aleph_0} = \aleph_7$ in $M$. In $M$ there is a bijection between $\omega_7^M$ and $2^\omega \cap M$, and it is still a bijection in $M[G]$. But $M[G]$ has a map from $\omega_1$ onto $2^\omega \cap M$, so it has a map from $\omega_1$ onto $\omega_7^M$. The ordinals $\omega_2^M, \dots, \omega_7^M$ all have size $\aleph_1$ in $M[G]$. They are cardinals of $M$, and they are not cardinals of $M[G]$.

So $\mathbb{P}$ does not have the ccc in $M$. We can see this directly. For each $x \in 2^\omega \cap M$ let $p_x$ be the condition with the domain $\omega$ and $p_x(n) = x(n)$. Two of these conditions are incompatible, and there are $2^{\aleph_0}$ of them.
:::

The table compares the two posets of this chapter.

| | $\operatorname{Fn}(\omega_2 \times \omega, 2)$ | $\operatorname{Fn}(\omega_1, 2, \omega_1)$ |
|---|---|---|
| size of a condition | finite | countable |
| antichains | countable | some have size $2^{\aleph_0}$ |
| union of a decreasing sequence $(p_n)$ | not always a condition | always a condition |
| new reals | $\aleph_2$ or more | none |
| $\omega_1$ stays a cardinal, since | antichains are small | sequences have lower bounds |
| CH in $M[G]$ | false | true |

These are the two main ways to protect $\omega_1$. The first controls how many answers a question has. The second lets one condition answer countably many questions. Section 7.4 studies the second way for all cardinals.

## Two proofs that CH is consistent

With @thm:fnam-consistency the theorem gives: *if ZFC is consistent, then ZFC with CH is consistent.* This proof does not use $\mathbf{L}$. The proof of Chapter 3 is stronger in one point: it starts from ZF, and it also gives the axiom of choice. The proof of this section shows something else. *Each* countable transitive model of ZFC, with any value of the continuum, has an extension with the same reals in which CH is true. So the reals of $M$ do not decide CH. What decides it is whether there is a list of them.

Now we can go back and forth. Start with $M$, force CH with countable conditions, then add $\aleph_2$ rows with finite conditions, then force CH again, and so on. Each step is a countable transitive model of ZFC, and the truth value of CH changes at each step.

::: pitfall
"No new reals" does not mean "no new sets". The function $g: \omega_1 \to 2$ is not in $M$, and so $M[G]$ has new subsets of $\omega_1$. The part $g \restriction \beta$ is in $M$ for each $\beta < \omega_1$. The novelty is only in the whole.
:::

::: check chk:cnch-force-ch
1. In the proof of part 2, why is $g_\alpha \in M$ for each $\alpha$? Use part 1, or give a dense set.
2. Find a decreasing sequence of conditions of $\operatorname{Fn}(\omega_1, 2, \omega_1)^M$, of length $\omega_1$, that has no common extension.
3. Let CH be true in $M$. How many conditions does $\mathbb{P}$ have in $M$?
4. What goes wrong in the proof of part 1 for $\operatorname{Fn}(\omega, 2)$?
:::
