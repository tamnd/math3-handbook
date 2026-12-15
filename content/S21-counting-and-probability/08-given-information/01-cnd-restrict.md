---
title: "Restricting the sample space"
---

A die is rolled behind a screen. The probability of a six is $\frac{1}{6}$. Then a friend looks and says: "The number is even." Now only 2, 4 and 6 are possible, and they are still equally likely. So the probability of a six is now $\frac{1}{3}$. The news did not change the die. It changed what we know, and the probability measures what we know.

## The new sample space

When we learn that an event $B$ has happened, the outcomes outside $B$ are no longer possible. The outcomes in $B$ stay, and nothing in the news makes one of them more likely than another. So if the outcomes of $\Omega$ are equally likely, the outcomes of $B$ are equally likely too, and $B$ becomes the new sample space.

An event $A$ now happens when the outcome lies in $A$ and in $B$. This gives a rule for equally likely outcomes:
$$ P(A \text{ given } B) = \frac{|A \cap B|}{|B|}. $$
We divide by $|B|$ and not by $|\Omega|$, because $B$ is the new sample space.

::: example ex:cnd-dice (A double, when the sum is 8)
Two dice are rolled, and we learn that the sum is 8. What is the probability of a double?

In @sec:eql-space the event "the sum is 8" was $B = \{(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)\}$, with 5 outcomes. The event "a double" has 6 outcomes, and only $(4, 4)$ lies in $B$. So the probability of a double, given that the sum is 8, is $\frac{1}{5}$. Before the news it was $\frac{6}{36} = \frac{1}{6}$. @fig:cnd-restrict shows the count.
:::

::: figure fig:cnd-restrict {fig=s21-cnd-restrict width=0.6}
The news "the sum is 8" keeps 5 of the 36 outcomes of two dice, and greys out the others. Among the 5 cells that stay, one is a double. So the probability of a double becomes $\frac{1}{5}$.
:::

The rest of the table does not matter any more. Only the 5 cells of $B$ count, and one of them is in the event.

The opening question is the same kind of count. The sample space is $\{\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}\}$, with the older child first. Assume that the four families are equally likely. The news is $B = \{\mathrm{BG}, \mathrm{GB}, \mathrm{GG}\}$, and the event "two girls" is $\{\mathrm{GG}\}$. Their intersection has one outcome, so the probability is $\frac{1}{3}$.

::: example ex:cnd-face (A king among the face cards)
A card is drawn from a deck of 52. We learn that it is a face card: a jack, a queen or a king. What is the probability that it is a king?

There are 12 face cards, and 4 of them are kings. The probability is $\frac{4}{12} = \frac{1}{3}$. Before the news it was $\frac{4}{52} = \frac{1}{13}$. Now turn the question around: we learn that the card is a king. What is the probability that it is a face card? Each king is a face card, so the probability is 1.
:::

The last example shows that the order matters. "A king, given a face card" and "a face card, given a king" are different questions, with different answers. @sec:cnd-reverse returns to this.

## Tables of frequencies

The same rule works for a table that counts people. When we choose one person at random from a group, each person is an equally likely outcome. A row or a column of the table is then an event, and the news "the person is in this row" makes the row the new sample space.

::: example ex:cnd-revision (Revision and the test)
A school offered a revision course before a test. Of the 200 pupils who took the test, 80 did the course. The table shows the results.

| | Course | No course | Total |
|---|---:|---:|---:|
| Passed | 72 | 48 | 120 |
| Failed | 8 | 72 | 80 |
| Total | 80 | 120 | 200 |

One pupil is chosen at random. The probability that the pupil passed is $\frac{120}{200} = 0.6$. If we learn that the pupil did the course, only the column of 80 pupils counts, and 72 of them passed. So the probability is $\frac{72}{80} = 0.9$. If we learn that the pupil did not do the course, it is $\frac{48}{120} = 0.4$.
:::

The table does not prove that the course made the pupils pass. Perhaps the pupils who chose the course worked harder in all their subjects. A table of frequencies shows how two events go together. It does not show what causes what.

::: pitfall pit:cnd-older (The news and how it came)
The answer $\frac{1}{3}$ of the opening depends on the exact news. Suppose that we learn instead "the older child is a girl". Then the new sample space is $\{\mathrm{GB}, \mathrm{GG}\}$, and the probability of two girls is $\frac{1}{2}$. The news "at least one is a girl" keeps three families. The news "the older one is a girl" keeps only two. Write the new sample space each time, and do not guess from the words.
:::

::: check chk:cnd-restrict
1. A die is rolled, and we learn that the number is at least 3. Find the probability that it is even.
2. Two coins are tossed, and we learn that at least one shows heads. Find the probability that both show heads.
3. In @ex:cnd-revision, a pupil who passed is chosen at random. Find the probability that this pupil did the course.
4. Two dice are rolled, and we learn that the red die shows 6. Find the probability that the sum is at least 10.
:::
