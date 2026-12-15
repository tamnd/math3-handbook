---
title: "Choosing a good model"
---

Two dice are rolled, and we look at the sum. The sum is one of the 11 numbers from 2 to 12. Is $P(\text{sum } 7) = \frac{1}{11}$? No: a list of the 11 sums is a sample space, but its outcomes are not equally likely. A sum of 2 needs $(1, 1)$, and a sum of 7 has six pairs. The formula $\frac{|A|}{|\Omega|}$ is only as good as the claim that the outcomes are equally likely. This section shows how to check that claim, and what to do when it fails.

## Equally likely outcomes come from symmetry

In each experiment of this chapter, the outcomes are equally likely because of a symmetry. The six faces of a die have the same shape, so no face is favoured. The cards of a well shuffled deck are in a random order, so no hand is favoured. The 36 pairs of two dice are equally likely, because each face of the red die is equally likely and the blue die does not care about the red die. Chapter 9 makes this last reason exact.

The sums are not equally likely. @fig:eql-sums counts the pairs for each sum. The sum $s$ has $6 - |s - 7|$ pairs, so the probabilities rise from $\frac{1}{36}$ for 2 to $\frac{6}{36}$ for 7 and fall again to $\frac{1}{36}$ for 12.

::: figure fig:eql-sums {fig=s21-eql-sums width=0.85}
The number of pairs of two dice for each sum from 2 to 12, as a bar chart. The bars rise from 1 to 6 and fall again to 1. The 11 sums are not equally likely.
:::

::: example ex:eql-three-dice (Nine or ten with three dice)
Three dice are rolled. The sum 9 can be written in six ways as a sum of three numbers from 1 to 6, with the parts in decreasing order: $6 + 2 + 1$, $5 + 3 + 1$, $5 + 2 + 2$, $4 + 4 + 1$, $4 + 3 + 2$ and $3 + 3 + 3$. The sum 10 can also be written in six ways: $6 + 3 + 1$, $6 + 2 + 2$, $5 + 4 + 1$, $5 + 3 + 2$, $4 + 4 + 2$ and $4 + 3 + 3$. Are 9 and 10 equally likely?

No. The equally likely outcomes are the $6^3 = 216$ ordered triples. The way $6 + 2 + 1$ comes from $3! = 6$ triples, the way $5 + 2 + 2$ from 3 triples, and $3 + 3 + 3$ from 1 triple. For the sum 9 the counts are $6 + 6 + 3 + 3 + 6 + 1 = 25$. For 10 they are $6 + 3 + 6 + 6 + 3 + 3 = 27$. So $P(9) = \frac{25}{216}$ and $P(10) = \frac{27}{216}$. Players who roll three dice many times can see that 10 comes a little more often than 9.
:::

::: pitfall pit:eql-unordered (Unordered results are rarely equally likely)
Toss two coins. Mai says: "There are three results: two heads, two tails, or one of each. So the probability of one of each is $\frac{1}{3}$." The three results are not equally likely. With the coins named first and second, the outcomes HH, HT, TH and TT are equally likely, and "one of each" is $\{\mathrm{HT}, \mathrm{TH}\}$, with the probability $\frac{1}{2}$. When the objects look the same, give them names or colours anyway. The coins do not know that we cannot tell them apart.
:::

## Probability models

Some experiments have no symmetry at all. A drawing pin can land point up or point down, and nothing makes these two outcomes equally likely. A loaded die favours one face. In such cases we give each outcome its own probability, from the data of many [[trial|trials]] as in S13, Chapter 8, or from a physical reason.

::: definition def:eql-model (Probability model) {lean="none: the school name for a probability mass function on a finite sample space, a nonnegative weight on each outcome with sum 1"}
A probability model is a finite sample space $\Omega$ together with a number $p(\omega) \ge 0$ for each outcome $\omega$, such that the numbers $p(\omega)$ add up to 1. The probability of an event $A$ is the sum of $p(\omega)$ over the outcomes $\omega$ in $A$:
$$ P(A) = \sum_{\omega \in A} p(\omega). $$
:::

When each of the $N$ outcomes has $p(\omega) = \frac{1}{N}$, the sum has $|A|$ terms equal to $\frac{1}{N}$, so $P(A) = \frac{|A|}{N}$. The definition of @sec:eql-space is the special case of equally likely outcomes.

::: theorem thm:eql-model-rules (The rules in every model)
In every probability model, $0 \le P(A) \le 1$, $P(\varnothing) = 0$ and $P(\Omega) = 1$. The addition rule, the rule of the complement and the rule $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ hold for all events $A$ and $B$.
:::

::: proof
The sum over $\varnothing$ has no terms, so it is 0, and the sum over $\Omega$ is 1 by the definition. Each $p(\omega)$ is at least 0, so $P(A) \ge 0$, and $P(A) \le P(\Omega) = 1$, because the sum over $\Omega$ has all the terms of the sum over $A$ and more terms that are at least 0. If $A$ and $B$ are mutually exclusive, each outcome of $A \cup B$ is in exactly one of them. So the sum over $A \cup B$ splits into the sum over $A$ and the sum over $B$, which is the addition rule. The rule of the complement follows from the addition rule as in @thm:eql-complement. For any $A$ and $B$, the union $A \cup B$ is the union of the mutually exclusive events $A$ and $B \cap A^c$, and $B$ is the union of the mutually exclusive events $A \cap B$ and $B \cap A^c$. So $P(A \cup B) = P(A) + P(B \cap A^c) = P(A) + P(B) - P(A \cap B)$.
:::

So the rules of @sec:eql-rules do not depend on equally likely outcomes. From now on, we use them in every model.

::: example ex:eql-loaded (A loaded die)
A die is loaded so that a six comes with the probability 0.25, and the other five faces are equally likely. Then each other face has the probability $\frac{1 - 0.25}{5} = 0.15$. The probability of an even number is $p(2) + p(4) + p(6) = 0.15 + 0.15 + 0.25 = 0.55$, and the probability of a number at most 4 is $4 \cdot 0.15 = 0.6$.
:::

## Symmetry saves a count

::: example ex:eql-second-card (The second card)
Two cards are dealt from a shuffled deck. What is the probability that the second card is an ace?

A long way: the outcomes are the $52 \cdot 51$ ordered pairs of different cards. If the second card is an ace, it can be any of the 4 aces, and then the first card is any of the other 51 cards. So the probability is $\frac{4 \cdot 51}{52 \cdot 51} = \frac{4}{52} = \frac{1}{13}$.

A short way: a shuffled deck puts each card in the second place with the same probability as in the first place. So the second card is an ace with the probability $\frac{4}{52}$, the same as the first card.
:::

The short way often surprises people. The first card is not seen, so it changes nothing. Chapter 8 asks what happens when we do see the first card.

::: check chk:eql-model
1. Two coins are tossed. Find the probability of exactly one head with a sample space of 4 outcomes.
2. Find the probability that the sum of two dice is 4, and the probability that it is at least 10.
3. A spinner shows 1 with the probability 0.5, 2 with the probability 0.3 and 3 with the probability 0.2. Find the probability of an odd number.
4. Ten cards are dealt from a shuffled deck. Find the probability that the tenth card is a heart.
:::
