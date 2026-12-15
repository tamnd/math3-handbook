---
title: "The multiplication rule"
---

Two cards are drawn from a deck, without replacement. What is the probability that both are aces? The first card is an ace with the probability $\frac{4}{52}$. If it is an ace, 51 cards are left, and 3 of them are aces. So the second card is an ace with the probability $\frac{3}{51}$, given that the first was. The answer is the product $\frac{4}{52} \cdot \frac{3}{51} = \frac{1}{221}$. This section shows why such a product is right.

## The rule

Multiply both sides of the definition of $P(B \mid A)$ by $P(A)$.

::: theorem thm:cnd-product (The multiplication rule)
For events $A$ and $B$ with $P(A) > 0$,
$$ P(A \cap B) = P(A) \cdot P(B \mid A). $$
:::

::: proof
By the definition, $P(B \mid A) = \frac{P(B \cap A)}{P(A)}$, and $B \cap A = A \cap B$. Multiply by $P(A)$.
:::

This is the **multiplication rule** of probability. It is useful when the experiment happens in stages. Then $P(A)$ is the probability of the first stage, and $P(B \mid A)$ is the probability of the second stage when we already know the first. Both numbers are often easy to see, and the probability of "$A$ and $B$" is not.

For the two aces, $A$ is "the first card is an ace" and $B$ is "the second card is an ace". We can check the answer by counting, as in Chapter 7. There are $\binom{52}{2} = 1326$ equally likely pairs of cards, and $\binom{4}{2} = 6$ of them are two aces. So the probability is $\frac{6}{1326} = \frac{1}{221}$, the same number.

In S13, @ex:tre-no-multiply took two counters without replacement from a bag with 2 red and 1 blue. The product $\frac{2}{3} \cdot \frac{2}{3}$ was wrong. The multiplication rule gives the right product: after a red counter, 1 of the 2 counters left is red, so $P(\text{two red}) = \frac{2}{3} \cdot \frac{1}{2} = \frac{1}{3}$.

## Tree diagrams

A tree diagram draws the multiplication rule. Each branch of the first stage carries the probability of its result. Each branch of the second stage carries a conditional probability: the probability of its result, given the branch that leads to it. The probability of a path is the product of the numbers on its branches.

::: example ex:cnd-bag (Two counters from a bag)
A bag has 5 red and 3 blue counters. Two are drawn without replacement. @fig:cnd-tree shows the tree.

After a red counter, 4 red and 3 blue are left, so the branches carry $\frac{4}{7}$ and $\frac{3}{7}$. After a blue counter, 5 red and 2 blue are left, so they carry $\frac{5}{7}$ and $\frac{2}{7}$. The four paths give
$$ P(\mathrm{RR}) = \frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56}, \quad P(\mathrm{RB}) = \frac{5}{8} \cdot \frac{3}{7} = \frac{15}{56}, \quad P(\mathrm{BR}) = \frac{3}{8} \cdot \frac{5}{7} = \frac{15}{56}, \quad P(\mathrm{BB}) = \frac{3}{8} \cdot \frac{2}{7} = \frac{6}{56}. $$
The four paths are mutually exclusive and cover all cases, and indeed $20 + 15 + 15 + 6 = 56$.
:::

::: figure fig:cnd-tree {fig=s21-cnd-tree width=0.75}
The tree of two draws without replacement from 5 red and 3 blue counters. The second-stage branches carry conditional probabilities: after a red counter, 4 of the 7 counters left are red. The products at the leaves are $\frac{20}{56}$, $\frac{15}{56}$, $\frac{15}{56}$ and $\frac{6}{56}$.
:::

Some questions need two paths or more. "One counter of each colour" is RB or BR, so its probability is $\frac{15}{56} + \frac{15}{56} = \frac{30}{56} = \frac{15}{28}$. "The second counter is red" is RR or BR, so its probability is $\frac{20}{56} + \frac{15}{56} = \frac{35}{56} = \frac{5}{8}$. This is the same as the probability that the first counter is red. @ex:eql-second-card found the same fact for the second card of a deck, by symmetry.

## Three events or more

Use the rule two times. For three events with $P(A \cap B) > 0$,
$$ P(A \cap B \cap C) = P(A \cap B) \cdot P(C \mid A \cap B) = P(A) \cdot P(B \mid A) \cdot P(C \mid A \cap B). $$
Each factor has all the earlier events as its condition. The same holds for any number of events, and @exr:cnd-chain proves it.

::: example ex:cnd-hearts (Three hearts)
Three cards are drawn without replacement. Find the probability that all three are hearts.

The first card is a heart with the probability $\frac{13}{52}$. Given that, 12 of the 51 cards left are hearts, and given two hearts, 11 of the 50 cards left are hearts. So
$$ P(\text{three hearts}) = \frac{13}{52} \cdot \frac{12}{51} \cdot \frac{11}{50} = \frac{1716}{132\,600} = \frac{11}{850} \approx 0.013. $$
The count $\frac{\binom{13}{3}}{\binom{52}{3}} = \frac{286}{22\,100}$ gives the same number.
:::

The proof of @thm:eql-birthday is also a product of this kind. The second person misses the first birthday with the probability $\frac{364}{365}$. Given that, the third person misses both with the probability $\frac{363}{365}$, and so on. The product of these conditional probabilities is the probability that all the birthdays are different.

::: pitfall pit:cnd-same-factor (The same factor each time)
Without replacement, the factors change from stage to stage, because the bag or the deck changes. A product such as $\frac{13}{52} \cdot \frac{13}{52} \cdot \frac{13}{52}$ is the answer for draws with replacement, when each card goes back before the next draw. It gives $\frac{1}{64} \approx 0.016$ for three hearts, not $0.013$. Before you multiply, ask what is left after each stage.
:::

::: check chk:cnd-product
1. Two cards are drawn without replacement. Find the probability that both are red.
2. In @ex:cnd-bag, find the probability that both counters have the same colour.
3. A box has 10 bulbs, and 2 of them do not work. Three bulbs are taken out without replacement. Find the probability that all three work.
4. $P(A) = 0.4$ and $P(B \mid A) = 0.25$. Find $P(A \cap B)$.
:::
