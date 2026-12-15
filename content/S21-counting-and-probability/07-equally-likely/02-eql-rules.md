---
title: "The rules of probability"
---

A card is drawn from a deck of 52 cards. The probability of a heart is $\frac{13}{52}$, and the probability of a black king is $\frac{2}{52}$. What is the probability of a heart or a black king? No card is both, so we can add: $\frac{15}{52}$. What is the probability of a heart or a king? Here one card, the king of hearts, is both, and a sum of $\frac{13}{52}$ and $\frac{4}{52}$ counts it two times. This section turns these two cases into rules, and proves them from the counts.

## Events that cannot happen together

::: definition def:eql-exclusive (Mutually exclusive events) {lean="none: the school name for disjoint events, events whose intersection is empty"}
Two events $A$ and $B$ are **mutually exclusive** when they cannot happen together, that is, when $A \cap B = \varnothing$. Events $A_1, A_2, \dots, A_k$ are mutually exclusive when each two of them are mutually exclusive.
:::

"A heart" and "a black king" are mutually exclusive. "A heart" and "a king" are not. An event and its complement are always mutually exclusive. Another word for mutually exclusive is disjoint, as for two sets with no common element.

::: theorem thm:eql-addition (The addition rule)
If $A$ and $B$ are mutually exclusive events, then
$$ P(A \cup B) = P(A) + P(B). $$
More generally, if $A_1, \dots, A_k$ are mutually exclusive, then $P(A_1 \cup \dots \cup A_k) = P(A_1) + \dots + P(A_k)$.
:::

::: proof
The sets $A$ and $B$ have no common element, so by the addition principle (@thm:mpr-addition), $|A \cup B| = |A| + |B|$. Divide by $|\Omega|$:
$$ P(A \cup B) = \frac{|A| + |B|}{|\Omega|} = \frac{|A|}{|\Omega|} + \frac{|B|}{|\Omega|} = P(A) + P(B). $$
For $k$ events, the addition principle for $k$ sets with no common elements gives $|A_1 \cup \dots \cup A_k| = |A_1| + \dots + |A_k|$, and we divide by $|\Omega|$ in the same way.
:::

This is the **addition rule** of probability. S13 used it for "red or blue" from one bag. Now it has a proof for every pair of mutually exclusive events.

## The complement

::: theorem thm:eql-complement (The rule of the complement)
For every event $A$, $P(A^c) = 1 - P(A)$.
:::

::: proof
The events $A$ and $A^c$ are mutually exclusive, and $A \cup A^c = \Omega$. By the addition rule and @thm:eql-range, $P(A) + P(A^c) = P(\Omega) = 1$.
:::

The rule of the complement is the tool for "at least one". The event "at least one six in four rolls of a die" has many cases: one six, two sixes, three or four. Its complement "no six in four rolls" has one case.

::: example ex:eql-four-rolls (At least one six in four rolls)
A die is rolled four times. The sample space is the set of the strings of 4 numbers from 1 to 6, so $|\Omega| = 6^4 = 1296$. The event "no six" is the set of strings of 4 numbers from 1 to 5, with $5^4 = 625$ elements. So
$$ P(\text{at least one six}) = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0.518. $$
A player who bets on at least one six in four rolls wins a little more often than he loses. Chapter 9 returns to this bet.
:::

## Events that can happen together

::: theorem thm:eql-union (The probability of a union)
For any two events $A$ and $B$,
$$ P(A \cup B) = P(A) + P(B) - P(A \cap B). $$
:::

::: proof
By the inclusion-exclusion principle for two sets in Chapter 6, $|A \cup B| = |A| + |B| - |A \cap B|$. Divide each term by $|\Omega|$.
:::

The Venn diagram in @fig:eql-venn shows why we subtract. The sum $P(A) + P(B)$ counts the outcomes in the lens $A \cap B$ two times, so we take them away once. When $A$ and $B$ are mutually exclusive, $P(A \cap B) = 0$, and the theorem gives the addition rule again.

::: figure fig:eql-venn {fig=s21-eql-venn width=0.7}
Two events $A$ and $B$ in the sample space $\Omega$, as two circles in a rectangle. The lens in the middle is $A \cap B$. A sum of the two circles covers the lens two times.
:::

::: example ex:eql-heart-king (A heart or a king)
Let $H$ be "a heart" and $K$ be "a king" for one card from 52. Then $P(H) = \frac{13}{52}$, $P(K) = \frac{4}{52}$, and $H \cap K$ is the king of hearts, so $P(H \cap K) = \frac{1}{52}$. By @thm:eql-union,
$$ P(H \cup K) = \frac{13 + 4 - 1}{52} = \frac{16}{52} = \frac{4}{13}. $$
Check by a count: 13 hearts and the 3 kings that are not hearts make 16 cards.
:::

Two more rules follow from the ones above.

::: proposition prop:eql-subset (A smaller event is less likely)
If $A \subseteq B$, then $P(A) \le P(B)$, and $P(B) - P(A)$ is the probability that $B$ happens and $A$ does not.
:::

::: proof
The events $A$ and $B \cap A^c$ are mutually exclusive, and their union is $B$, because each outcome of $B$ is in $A$ or not in $A$. By the addition rule, $P(B) = P(A) + P(B \cap A^c)$, and the last term is at least 0.
:::

::: proposition prop:eql-at-most (A union is at most the sum)
For any two events, $P(A \cup B) \le P(A) + P(B)$.
:::

::: proof
By @thm:eql-union, $P(A) + P(B) - P(A \cup B) = P(A \cap B)$, and $P(A \cap B) \ge 0$.
:::

So the sum $P(A) + P(B)$ is a quick upper bound for the probability of "$A$ or $B$". It is exact when the events are mutually exclusive.

::: pitfall pit:eql-add-always (Adding probabilities that overlap)
Mai says: "The probability of rain on Saturday is 0.5, and on Sunday it is 0.5. So it rains at the weekend for sure, because $0.5 + 0.5 = 1$." The events "rain on Saturday" and "rain on Sunday" can happen together, so the addition rule does not apply. @prop:eql-at-most says only that the probability is at most 1, and the true value depends on the overlap. Before you add two probabilities, ask: can both events happen together?
:::

::: check chk:eql-rules
1. One card is drawn from 52. Find the probability of a red card or an ace.
2. Are "a red card" and "a club" mutually exclusive? Find the probability of a red card or a club.
3. $P(A) = 0.6$, $P(B) = 0.5$ and $P(A \cup B) = 0.8$. Find $P(A \cap B)$.
4. Three coins are tossed. Use the complement to find the probability of at least one head.
:::
