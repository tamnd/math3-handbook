---
title: "Independent events"
---

In a letter of July 1654, Blaise Pascal told Pierre de Fermat about two bets of the gambler Chevalier de Méré [@fermat1679, p. 181]. The first bet is on at least one six in 4 rolls of a die. The second is on at least one double six in 24 rolls of two dice. De Méré reasoned that the two bets must be equally good: one die has 6 faces and two dice have 36, and $4 : 6 = 24 : 36$. But he knew that the first bet wins more often than it loses, and the second loses more often than it wins. Who is right, the proportion or the dice?

::: figure fig:idp-opening {fig=s21-idp-opening width=0.9}
The probability of at least one six in $n$ rolls of one die, and of at least one double six in $n$ rolls of two dice, for $n = 1$ to 30. The first passes $\frac{1}{2}$ at $n = 4$, with about 0.518. The second is still below $\frac{1}{2}$ at $n = 24$, with about 0.491, and passes it at $n = 25$.
:::

@fig:idp-opening gives the answer: the dice. In four rolls, the probability of at least one six is about 0.518. In 24 rolls of two dice, the probability of a double six is only about 0.491. To find these numbers we multiply: the probability of no six in four rolls is $\left(\frac{5}{6}\right)^4$. This product is right because each roll does not care about the other rolls. This chapter makes that idea exact. It is called independence.

::: note {for=teachers}
@sec:idp-definition defines independence by the product rule $P(A \cap B) = P(A) \cdot P(B)$, shows that it means $P(A \mid B) = P(A)$, and tests it on dice, cards and tables. @sec:idp-disjoint proves that two mutually exclusive events with positive probabilities are never independent. Students confuse the two words more than any other pair in the volume, so the section gives examples of each kind. @sec:idp-repeat defines independent trials and solves the problem of de Méré. @sec:idp-systems applies the product rule to machines in series and in parallel. The usual mistakes are to multiply probabilities of events that are not independent, and to believe that a coin "remembers" its streak.
:::

## Goals

After this chapter you can:

1. test two events for independence with $P(A \cap B) = P(A) \cdot P(B)$, from counts, from probabilities or from a table;
2. explain why independence means that the news of one event does not change the probability of the other;
3. prove that mutually exclusive events with positive probabilities are not independent, and give examples of both kinds;
4. find probabilities for independent trials, such as "at least one success in $n$ trials";
5. find the probability that a system of independent parts in series or in parallel works.

## What you need

From Chapter 7 you need [[event-school|events]], [[mutually-exclusive-events|mutually exclusive]] events and the rule of the complement. From Chapter 8 you need the [[conditional-probability-school|conditional probability]] $P(A \mid B)$ and the [[multiplication-rule-probability|multiplication rule]]. From S13 you need the idea of a [[trial]] and a [[streak]] of equal results.
