---
title: Independence
---

Throw a red die and a blue die again. Let $A$ be "the red die is even" and $S_7$ be "the sum is 7". Does the knowledge of $A$ change the chance of $S_7$? The event $S_7$ has six outcomes, $(1, 6), (2, 5), \dots, (6, 1)$, so $\mathbb{P}(S_7) = 1/6$. Three of them have an even red die: $(2, 5)$, $(4, 3)$ and $(6, 1)$. So $\mathbb{P}(S_7 \mid A) = (3/36)/(18/36) = 1/6$. The knowledge of $A$ leaves the probability of $S_7$ as it was.

The sum 8 behaves differently. The event $S_8$ has five outcomes, $(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$, so $\mathbb{P}(S_8) = 5/36$. Three of them have an even red die, so $\mathbb{P}(S_8 \mid A) = (3/36)/(18/36) = 1/6$, which is more than $5/36$. An even red die makes a sum of 8 more likely.

The equation $\mathbb{P}(S_7 \mid A) = \mathbb{P}(S_7)$ is the same as $\mathbb{P}(S_7 \cap A) = \mathbb{P}(S_7) \, \mathbb{P}(A)$. The second form is symmetric in the two events, and it makes sense also when one of them has probability $0$. We take it as the definition.

::: definition def:independent-events-general (Independent events)
Two events $A$ and $B$ of a probability space are **independent** when
$$\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B).$$
:::

::: lean def:independent-events-general
:::

When $\mathbb{P}(B) > 0$, divide by $\mathbb{P}(B)$: the events $A$ and $B$ are independent exactly when $\mathbb{P}(A \mid B) = \mathbb{P}(A)$. So in the dice example $A$ and $S_7$ are independent, and $A$ and $S_8$ are not.

::: example ex:cp-independence-examples (Independent and not)
1. Draw a card from a deck. "The card is a king" and "the card is a heart" are independent: $\mathbb{P}(\text{king of hearts}) = 1/52 = \frac{4}{52} \cdot \frac{13}{52}$.
2. An event $A$ with $\mathbb{P}(A) = 0$ or $\mathbb{P}(A) = 1$ is independent of every event $B$. If $\mathbb{P}(A) = 0$, then $\mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0$. If $\mathbb{P}(A) = 1$, then $\mathbb{P}(A^c \cap B) = 0$, so $\mathbb{P}(A \cap B) = \mathbb{P}(B) = \mathbb{P}(A) \, \mathbb{P}(B)$.
3. Two disjoint events $A$ and $B$ with positive probabilities are never independent. Here $\mathbb{P}(A \cap B) = 0$, but $\mathbb{P}(A) \, \mathbb{P}(B) > 0$. If you know that $A$ happened, then you know that $B$ did not.
:::

The third example is worth a second look, because the words mislead. Disjoint events cannot happen together, so each of them tells us much about the other. Independent events can happen together, and the one tells us nothing about the other.

If $A$ tells us nothing about $B$, then "$A$ did not happen" should tell us nothing about $B$ either. The next proposition proves this, for a whole family of events at once. We first need the definition for families.

## Families of events {#sec:cp-families}

For three events $A$, $B$, $C$ we could ask that each pair be independent. That is not enough for most uses, as we see in a moment. We ask for the product rule for each finite subfamily.

::: definition def:mutually-independent (Mutually independent events)
A family $(A_i)_{i \in I}$ of events is **mutually independent** when for every finite nonempty set $J \subseteq I$ of indices
$$\mathbb{P}\Big(\bigcap_{j \in J} A_j\Big) = \prod_{j \in J} \mathbb{P}(A_j).$$
The family is **pairwise independent** when $A_i$ and $A_j$ are independent for all $i \ne j$ in $I$.
:::

::: lean def:mutually-independent
:::

For three events, mutual independence asks for four equations: one for each of the three pairs, and $\mathbb{P}(A \cap B \cap C) = \mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C)$. The family may be infinite, as the tosses of a coin in the next section; the definition still tests only finite subfamilies. When we say that events are independent with no other word, we mean mutually independent.

::: proposition prop:pairwise-not-mutual (Pairwise is not enough)
There are three events that are pairwise independent but not mutually independent.
:::

::: proof
Toss two fair coins, so that the four outcomes $\mathrm{HH}, \mathrm{HT}, \mathrm{TH}, \mathrm{TT}$ have probability $1/4$ each. Let $A$ be "the first coin shows a head", $B$ be "the second coin shows a head", and $C$ be "the two coins agree". Then $A = \{\mathrm{HH}, \mathrm{HT}\}$, $B = \{\mathrm{HH}, \mathrm{TH}\}$ and $C = \{\mathrm{HH}, \mathrm{TT}\}$, each with probability $1/2$. Each two of them meet in the single outcome $\mathrm{HH}$, so
$$\mathbb{P}(A \cap B) = \mathbb{P}(A \cap C) = \mathbb{P}(B \cap C) = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2},$$
and the three pairs are independent. But $A \cap B \cap C = \{\mathrm{HH}\}$ too, so $\mathbb{P}(A \cap B \cap C) = 1/4$, while $\mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C) = 1/8$.
:::

::: lean prop:pairwise-not-mutual
:::

@fig:cp-pairwise-independent shows the four outcomes and the three events. One of the events says nothing about another one, but two of them together decide the third: if both coins show heads, they agree. So two of the events give full knowledge of the third, and the family is not mutually independent.

::: figure fig:cp-pairwise-independent {fig=p1-pairwise-independent width=1}
The three events of @prop:pairwise-not-mutual on the four outcomes of two coins. (a) $A$: the first coin is a head. (b) $B$: the second coin is a head. (c) $C$: the coins agree. Any two of the events share exactly one outcome, $\mathrm{HH}$, so each pair is independent. All three also share only $\mathrm{HH}$, and $1/4 \ne 1/8$.
:::

Mutual independence survives when we replace some of the events by their complements. We use this in @sec:cp-borel-cantelli.

::: proposition prop:cp-independent-complements (Complements of independent events)
Let $(A_i)_{i \in I}$ be a mutually independent family. For each $i$, let $E_i$ be $A_i$ or $A_i^c$. Then $(E_i)_{i \in I}$ is mutually independent.
:::

::: proof
It is enough to replace one event at a time. If the family stays independent when we replace one event by its complement, then it stays independent after any finite number of such steps. The definition looks only at finite subfamilies.

So let $k \in I$, and let $J \subseteq I$ be finite. If $k \notin J$, nothing changes in the equation for $J$. If $k \in J$, put $C = \bigcap_{j \in J, j \ne k} A_j$, an intersection of the other events of $J$ (with $C = \Omega$ when $J = \{k\}$). The set $C$ is the disjoint union of $C \cap A_k$ and $C \cap A_k^c$, so
$$\mathbb{P}(C \cap A_k^c) = \mathbb{P}(C) - \mathbb{P}(C \cap A_k) = \prod_{j \ne k} \mathbb{P}(A_j) - \mathbb{P}(A_k) \prod_{j \ne k} \mathbb{P}(A_j) = \mathbb{P}(A_k^c) \prod_{j \ne k} \mathbb{P}(A_j),$$
where the products run over $j \in J$, and we used the independence of the old family twice. This is the product rule for $J$ with $A_k^c$ in place of $A_k$.
:::

::: lean prop:cp-independent-complements
:::

::: example ex:cp-reliability (Series and parallel)
A machine has three parts, and each part works with probability $0.9$, independently of the others. If the machine needs all three parts (the parts are in series), it works with probability $0.9^3 = 0.729$. If it needs only one of them (the parts are in parallel), it fails only when all three fail. By @prop:cp-independent-complements the failures are independent, so the machine fails with probability $0.1^3 = 0.001$ and works with probability $0.999$.
:::

::: pitfall
Independence is a property of the probability measure, not of the sets only, and you cannot see it in a picture of the sets. Disjoint events are the opposite of independent events, not an example of them. Check the product rule with numbers. For three or more events, check it for every subfamily: three true equations for the pairs do not give the fourth.
:::

::: check chk:cp-independence
1. Events $A$ and $B$ have $\mathbb{P}(A) = 0.4$, $\mathbb{P}(B) = 0.5$ and $\mathbb{P}(A \cup B) = 0.7$. Are they independent?
2. Show that an event $A$ is independent of itself exactly when $\mathbb{P}(A)$ is $0$ or $1$.
3. In @prop:pairwise-not-mutual, is the pair $A$, $B \cap C$ independent?
:::
