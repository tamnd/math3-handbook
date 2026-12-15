---
title: "Counting the outcomes"
---

With equally likely outcomes, every probability is a fraction $\frac{|A|}{|\Omega|}$. So every problem becomes two counting problems: count the sample space, and count the event. The tools of Chapters 1 to 3 do both. The main rule is to count the top and the bottom of the fraction in the same way. If the sample space counts ordered lists, the event must count ordered lists too.

## Hands of cards

A hand of 5 cards from 52 is a selection: the order in which the cards come does not change the hand. So the sample space is the set of all 5-element subsets of the deck, and
$$ |\Omega| = \binom{52}{5} = 2\,598\,960. $$
When the cards are well shuffled, each hand is equally likely.

::: example ex:eql-two-aces (Exactly two aces)
To make a hand with exactly two aces, choose 2 of the 4 aces, and then 3 of the 48 cards that are not aces. By the multiplication principle there are
$$ \binom{4}{2}\binom{48}{3} = 6 \cdot 17\,296 = 103\,776 $$
such hands. So $P(\text{exactly two aces}) = \frac{103\,776}{2\,598\,960} \approx 0.040$. About one hand in 25 has exactly two aces.
:::

::: example ex:eql-flush (A flush)
A flush is a hand of 5 cards of the same suit. Choose the suit in 4 ways, then 5 of its 13 cards in $\binom{13}{5} = 1287$ ways. So there are $4 \cdot 1287 = 5148$ flushes, and the probability is $\frac{5148}{2\,598\,960} \approx 0.002$, about one hand in 500.
:::

::: example ex:eql-at-least-ace (At least one ace)
The complement of "at least one ace" is "no ace", a hand of 5 cards from the 48 cards that are not aces. So
$$ P(\text{at least one ace}) = 1 - \frac{\binom{48}{5}}{\binom{52}{5}} = 1 - \frac{1\,712\,304}{2\,598\,960} \approx 0.341. $$
:::

::: pitfall pit:eql-ace-twice (Choose an ace, then any four)
Leo counts the hands with at least one ace as "choose an ace in 4 ways, then 4 more cards from the other 51 in $\binom{51}{4}$ ways". This gives $4 \cdot 249\,900 = 999\,600$ hands, and a probability of about 0.385, too large. A hand with the ace of spades and the ace of hearts is counted two times: once with the spade chosen first, and once with the heart chosen first. A hand with more aces is counted even more often. The complement in @ex:eql-at-least-ace avoids the problem.
:::

## Committees and lotteries

::: example ex:eql-committee (A committee by lot)
A class has 12 girls and 8 boys. A committee of 4 is chosen by lot, so each set of 4 pupils is equally likely. What is the probability of 2 girls and 2 boys?

There are $\binom{20}{4} = 4845$ committees. The committees with 2 girls and 2 boys number $\binom{12}{2}\binom{8}{2} = 66 \cdot 28 = 1848$. So the probability is $\frac{1848}{4845} \approx 0.381$.
:::

::: example ex:eql-lottery (A lottery of 6 from 49)
A ticket in a lottery is a set of 6 numbers from 1 to 49, and the draw is also a set of 6 numbers. There are $\binom{49}{6} = 13\,983\,816$ possible draws, so one ticket wins the top prize with the probability $\frac{1}{13\,983\,816}$, about 1 in 14 million. To match exactly 3 numbers, the draw must contain 3 of your 6 numbers and 3 of the other 43. The probability is
$$ \frac{\binom{6}{3}\binom{43}{3}}{\binom{49}{6}} = \frac{20 \cdot 12\,341}{13\,983\,816} \approx 0.018. $$
:::

## Ordered outcomes

In some experiments the order is part of the outcome. Then the sample space counts lists, and we use permutations and powers.

::: example ex:eql-seats (Two friends in a row)
Six people, among them Ana and Ben, sit down in a row of 6 seats in a random order. What is the probability that Ana and Ben sit next to each other?

The sample space is the set of the $6! = 720$ orders. Glue Ana and Ben into one block. The block and the other 4 people make 5 things in a row, in $5! = 120$ orders, and the block itself has 2 orders. So $|A| = 2 \cdot 120 = 240$, and $P(A) = \frac{240}{720} = \frac{1}{3}$.

A shorter count gives the same answer. Only the two seats of Ana and Ben matter. There are $\binom{6}{2} = 15$ pairs of seats, equally likely, and 5 of them are next to each other. So the probability is $\frac{5}{15} = \frac{1}{3}$.
:::

The two counts in @ex:eql-seats use different sample spaces, one with 720 outcomes and one with 15. Both are right, because in each of them the outcomes are equally likely. Choose the smallest sample space that still answers the question.

## The birthday problem

We can now answer the question of the opening. Assume that each person is born on one of 365 days, each day equally likely, and that the birthdays of different people do not depend on each other. We leave out 29 February.

::: theorem thm:eql-birthday (Shared birthdays)
In a group of $n$ people, with $n \le 365$, the probability that at least two have the same birthday is
$$ p_n = 1 - \frac{365 \cdot 364 \cdots (365 - n + 1)}{365^n}. $$
:::

::: proof
An outcome is the list of the $n$ birthdays, in the order of the people. Each birthday has 365 choices, so $|\Omega| = 365^n$. The complement of the event is "all $n$ birthdays are different". For such a list, the first person has 365 choices, the second 364, and so on, and the person number $n$ has $365 - n + 1$ choices. By the multiplication principle, the complement has $365 \cdot 364 \cdots (365 - n + 1)$ outcomes. The rule of the complement gives $p_n$.
:::

For $n = 23$ the fraction is about 0.493, so $p_{23} \approx 0.507$. For $n = 30$, $p_{30} \approx 0.706$. These are the values in @fig:eql-opening.

Why is the probability so large? A group of 23 has $\binom{23}{2} = 253$ pairs of people, and each pair can share a birthday. The question "does someone share my birthday?" is a different question. It looks at only 22 pairs, the ones that contain me, and its probability in a group of 23 is $1 - \left(\frac{364}{365}\right)^{22} \approx 0.06$.

::: check chk:eql-counting
1. Find the probability that a hand of 5 cards has 5 hearts.
2. Three letters are chosen at random from the 26 letters of the alphabet, with no letter two times, and written in a row. Find the probability that the row is the word CAT.
3. A box has 5 good bulbs and 3 bad bulbs. Two bulbs are taken at random. Find the probability that both are good.
4. Find the probability that 4 people have 4 different birthdays.
:::
