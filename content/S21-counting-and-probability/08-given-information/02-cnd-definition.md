---
title: "The definition of conditional probability"
---

The rule $\frac{|A \cap B|}{|B|}$ needs equally likely outcomes. Divide the top and the bottom by $|\Omega|$:
$$ \frac{|A \cap B|}{|B|} = \frac{|A \cap B| / |\Omega|}{|B| / |\Omega|} = \frac{P(A \cap B)}{P(B)}. $$
The right side uses only probabilities. So it makes sense in every model, also when the outcomes are not equally likely. We take it as the definition.

## The definition

::: definition def:cnd-conditional (Conditional probability) {lean="none: the school form of ProbabilityTheory.cond, the measure restricted to B and scaled by the inverse of P(B)"}
Let $A$ and $B$ be events, with $P(B) > 0$. The **conditional probability** of $A$ given $B$ is
$$ P(A \mid B) = \frac{P(A \cap B)}{P(B)}. $$
We read $P(A \mid B)$ as "the probability of $A$ given $B$". The event $B$ is the condition.
:::

The vertical bar is not a division. It separates the event that we ask about, on the left, from the event that we know, on the right. The definition needs $P(B) > 0$. We cannot learn that an impossible event has happened.

When the outcomes are equally likely, the definition gives back the count of @sec:cnd-restrict: $P(A \mid B) = \frac{|A \cap B|}{|B|}$. For a table of frequencies, it is the count in the cell divided by the count in the row or the column of the condition.

::: example ex:cnd-numbers (From three probabilities)
For two events, $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cap B) = 0.1$. Then
$$ P(A \mid B) = \frac{0.1}{0.4} = 0.25, \qquad P(B \mid A) = \frac{0.1}{0.5} = 0.2. $$
The news "$B$ happened" lowers the probability of $A$ from 0.5 to 0.25.
:::

::: example ex:cnd-loaded (A loaded die)
In @ex:eql-loaded, a loaded die showed six with the probability 0.25 and each other number with the probability 0.15. We learn that the number is even. The event "even" has the probability $0.15 + 0.15 + 0.25 = 0.55$, so
$$ P(\text{six} \mid \text{even}) = \frac{P(\text{six})}{P(\text{even})} = \frac{0.25}{0.55} = \frac{5}{11} \approx 0.45. $$
Here we cannot count outcomes, because they are not equally likely. The definition still works. For a fair die the answer would be $\frac{1}{3}$.
:::

## Conditional probabilities obey the rules

Fix an event $B$ with $P(B) > 0$. For each event $A$ we now have a number $P(A \mid B)$. These numbers obey the rules of Chapter 7, with $B$ in the place of $\Omega$.

::: theorem thm:cnd-rules (The rules given B)
Let $P(B) > 0$. Then:

1. $0 \le P(A \mid B) \le 1$ for each event $A$, and $P(B \mid B) = 1$;
2. if $A_1$ and $A_2$ are mutually exclusive, then $P(A_1 \cup A_2 \mid B) = P(A_1 \mid B) + P(A_2 \mid B)$;
3. $P(A^{c} \mid B) = 1 - P(A \mid B)$.
:::

::: proof
(1) The event $A \cap B$ is a subset of $B$, so $0 \le P(A \cap B) \le P(B)$. Divide by $P(B)$. Also $P(B \mid B) = \frac{P(B)}{P(B)} = 1$.

(2) The events $A_1 \cap B$ and $A_2 \cap B$ are mutually exclusive, and their union is $(A_1 \cup A_2) \cap B$. By the addition rule,
$$ P((A_1 \cup A_2) \cap B) = P(A_1 \cap B) + P(A_2 \cap B). $$
Divide by $P(B)$.

(3) The events $A$ and $A^{c}$ are mutually exclusive, and their union is $\Omega$. By (2), $P(A \mid B) + P(A^{c} \mid B) = P(\Omega \mid B) = \frac{P(B)}{P(B)} = 1$.
:::

So all the rules of probability hold after the news, as long as each probability has the same condition. For example, in @ex:cnd-revision the probability that a pupil of the course failed is $1 - 0.9 = 0.1$, and indeed $\frac{8}{80} = 0.1$.

::: example ex:cnd-two-sixes (At least one six, given different numbers)
Two dice are rolled, and we learn that they show different numbers. Find the probability of at least one six.

The condition $B$ has $36 - 6 = 30$ outcomes. The event "no six" has $5 \cdot 5 = 25$ outcomes, and 5 of them are doubles, so $|\text{no six} \cap B| = 20$. By the rule of the complement given $B$,
$$ P(\text{at least one six} \mid B) = 1 - \frac{20}{30} = \frac{1}{3}. $$
Without the news the probability is $\frac{11}{36} \approx 0.31$, a little less than $\frac{1}{3}$.
:::

## Saying it in words

Most mistakes with conditional probability are mistakes of language. Each of the following phrases names a condition, the event after the bar:

- "the probability of $A$ given $B$", "the probability of $A$ if $B$";
- "the share of the $B$ that are also $A$";
- "of those who did $B$, how many did $A$?".

In @ex:cnd-revision, "the share of the pupils of the course who passed" is $P(\text{passed} \mid \text{course}) = 0.9$. "The share of the pupils who did the course and passed" is $P(\text{passed} \cap \text{course}) = \frac{72}{200} = 0.36$. The first has the 80 pupils of the course as its whole. The second has all 200 pupils as its whole.

::: pitfall pit:cnd-and-given (Given is not and)
$P(A \mid B)$ and $P(A \cap B)$ are different numbers. The first divides by $P(B)$, so it is at least as large as the second: $P(A \cap B) = P(B) \cdot P(A \mid B) \le P(A \mid B)$. Before you compute, ask: what is the whole? If the whole is the group of $B$, the probability is conditional. If the whole is everybody, it is the probability of the intersection.
:::

::: check chk:cnd-definition
1. For two events, $P(A) = 0.6$, $P(B) = 0.5$ and $P(A \cap B) = 0.2$. Find $P(A \mid B)$ and $P(B \mid A)$.
2. Use @ex:cnd-revision to find $P(\text{failed} \mid \text{no course})$ and $P(\text{no course} \mid \text{failed})$.
3. A spinner shows 1 with the probability 0.5, 2 with 0.2, 3 with 0.2 and 4 with 0.1. Find $P(1 \mid \text{odd})$.
4. Why does $P(A \mid B)$ have no meaning when $P(B) = 0$?
:::
