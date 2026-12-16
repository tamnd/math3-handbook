---
title: Exercises
---

::: exercise exr:cho-finite-families {level=1}
Let $\mathcal{F} = \{\{1, 2\}, \{3\}, \{2, 5, 7\}\}$.

1. Write down a choice function for $\mathcal{F}$, as a set of pairs.
2. How many choice functions does $\mathcal{F}$ have?
3. A family of $n$ disjoint sets has sizes $k_1, \dots, k_n \ge 1$. How many choice functions does it have, and how many transversals?
:::

::: exercise exr:cho-maximal-small {level=1}
Find the maximal elements of each partially ordered set, and say whether it has a greatest element.

1. $\{1, 2, \dots, 10\}$ ordered by divisibility.
2. The proper subsets of $\{1, 2, 3\}$, ordered by inclusion.
3. $\mathbb{Z}$ with its usual order.
:::

::: exercise exr:cho-chains-bounds {level=1}
1. In $\mathcal{P}(\omega)$ ordered by inclusion, find the upper bounds of the chain of the sets $\{0, 1, \dots, n\}$ for $n \in \omega$. Which is the least?
2. In the interval $(0, 1)$ with its usual order, does the chain $(0, \tfrac{1}{2})$ have an upper bound? Does the chain $(0, 1)$?
3. Explain why $(0, 1)$ has no maximal element, and which hypothesis of Zorn's lemma fails.
:::

::: exercise exr:cho-forms-proof {level=2}
Prove directly, in ZF, that part 2 of @prop:cho-forms implies part 1, and that part 3 implies part 2. For the second, use the projection from the set of the pairs $(i, a)$ with $a \in A_i$ onto $I$.
:::

::: exercise exr:cho-independent-graph {level=2}
1. Prove with Zorn's lemma, and not with Tukey's lemma, that each graph has a maximal independent set.
2. Let $G$ be the graph on $\omega$ with an edge between $n$ and $n + 1$ for each $n$. Show that the even numbers form a maximal independent set. Find a maximal independent set that contains $1$ and $4$.
:::

::: exercise exr:cho-finite-extension {level=2}
Prove, by induction on the size and with no use of choice, that each partial order on a finite set has a linear extension. Then prove that a finite partial order with exactly one linear extension is a total order.
:::

::: exercise exr:cho-count-extensions {level=2 compute=true}
Use the package `examples/F3/zorn`, or count by hand.

1. Count the linear extensions of the order with no comparable pairs on $n$ points, for $n = 1, \dots, 5$. Give the formula.
2. Count the linear extensions of $\{0, 1\} \times \{0, 1\}$ with the order $(a, b) \le (c, d)$ if $a \le c$ and $b \le d$.
3. Count the linear extensions of the subsets of $\{1, 2, 3\}$ ordered by inclusion.
4. Count the linear extensions of the divisors of $12$, and compare with @fig:cho-szpilrajn.
:::

::: exercise exr:cho-szpilrajn-step {level=3}
Let $M$ be a partial order on $A$, and let $a, b \in A$ be incomparable in $M$. Prove that $M' = M \cup \{(x, y) : x \mathrel{M} a \text{ and } b \mathrel{M} y\}$ is a partial order. This completes the proof of @thm:cho-szpilrajn.
:::

::: exercise exr:cho-zorn-from-hausdorff {level=3}
Prove in ZF that the Hausdorff maximal principle (@prop:cho-hausdorff) implies Zorn's lemma.
:::

::: exercise exr:cho-comparability-choice {level=3}
Prove in ZF that the statement "each set injects into some ordinal" implies the axiom of choice. Then explain how @prop:cho-comparability reduces comparability to this statement, and where its proof uses replacement.
:::

::: exercise exr:cho-tukey-choice {level=3}
Prove in ZF that Tukey's lemma implies the axiom of choice. Show that the partial choice functions of a family $\mathcal{F}$ of nonempty sets, as sets of pairs, form a family of finite character.
:::

::: exercise exr:cho-dc-cc {level=3}
Prove in ZF that dependent choice implies countable choice. Let $(A_n)_{n \in \omega}$ be nonempty sets. Apply $\mathsf{DC}$ to the set of the finite sequences $(a_0, \dots, a_{n-1})$ with $a_i \in A_i$, and the relation "$t$ extends $s$ by one term".
:::

::: exercise exr:cho-total-order {level=3}
1. Prove from @thm:cho-szpilrajn that each set has a total order.
2. Prove that each set $A$ with a total order $\le$ and a function that picks the least element of each nonempty subset is well-ordered by $\le$.
3. Explain why part 1 does not give the well-ordering theorem.
:::

::: exercise exr:cho-zermelo-proofs {level=4 source=zermelo1908b}
Read Zermelo's proof of 1904 [@zermelo1904] and his second proof of 1908 [@zermelo1908b], in van Heijenoort's translation. How does each proof use the choice function, and how does each proof show that the list covers the whole set? Compare both with the proof of @thm:cho-well-ordering, which uses ordinals and Hartogs' theorem.
:::

::: exercise exr:cho-zorn-paper {level=4 source=zorn1935}
Read Zorn's paper of 1935 [@zorn1935]. State his maximum principle in the words of this chapter. Which theorems of algebra does he prove with it, and which step of each proof checks that a chain has an upper bound?
:::

::: exercise exr:cho-kuratowski-paper {level=4 source=kuratowski1922}
Read the part of Kuratowski's paper of 1922 [@kuratowski1922] that states his maximum principle for families of sets. Compare it with Zorn's lemma and with Tukey's lemma. Which hypothesis does it put on the family, and how does the paper prove it?
:::

::: exercise exr:cho-szpilrajn-paper {level=4 source=szpilrajn1930}
Read Szpilrajn's paper of 1930 [@szpilrajn1930]. Which principle of choice does he use to extend a partial order, and how does his step from a partial order to a larger one compare with the order $M'$ of @thm:cho-szpilrajn?
:::
