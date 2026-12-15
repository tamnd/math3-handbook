---
title: "Sample spaces and events"
---

Roll two dice, one red and one blue. In S13 you drew a table of 36 cells for this experiment, one cell for each pair of numbers. The table is a set: the set of all the things that can happen. In this section we give this set a name, and we write each question about the dice as a question about a part of the set.

## The sample space

::: definition def:eql-space (Sample space and outcome) {lean="none: the school name for a finite set of outcomes of an experiment, the carrier of a probability measure on a finite type"}
The **sample space** of an experiment is the set of all its possible results. We write it as $\Omega$, the Greek capital letter omega. Each element of $\Omega$ is an outcome. In this book a sample space is always a finite set, and each time we do the experiment, exactly one outcome happens.
:::

For one die, $\Omega = \{1, 2, 3, 4, 5, 6\}$. For a coin, $\Omega = \{\mathrm{H}, \mathrm{T}\}$. For the red die and the blue die, an outcome is a pair $(r, b)$: the number $r$ on the red die and the number $b$ on the blue die. So
$$ \Omega = \{(r, b) : r, b \in \{1, 2, 3, 4, 5, 6\}\}, $$
and by the multiplication principle (@thm:mpr-product), $|\Omega| = 6 \cdot 6 = 36$.

The sample space must list each possible result exactly once. Two lists do not work. The list $\{1, 2, 3, 4, 5\}$ for a die leaves out 6. The list $\{\text{even}, \text{odd}, 6\}$ has the outcome 6 two times, because 6 is even.

## Events

A question about the experiment, such as "is the sum 8?", has the answer yes for some outcomes and no for the others. The outcomes with the answer yes make a subset of $\Omega$.

::: definition def:eql-event (Event) {lean="none: the school name for a subset of a finite sample space"}
An **event** is a subset of the sample space. An event $A$ happens when the outcome of the experiment is an element of $A$.
:::

For the two dice, the event "the sum is 8" is
$$ A = \{(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)\}, $$
with $|A| = 5$. The event "a double" is $B = \{(1, 1), (2, 2), \dots, (6, 6)\}$, with $|B| = 6$. @fig:eql-dice shows both events in the table of 36 outcomes.

::: figure fig:eql-dice {fig=s21-eql-dice width=0.6}
The 36 outcomes of a red die and a blue die. The event $A$, "the sum is 8", is the diagonal of 5 cells from top right to bottom left. The event $B$, "a double", is the other diagonal of 6 cells. The two events share the cell $(4, 4)$.
:::

Two events are special. The empty set $\varnothing$ is an event that never happens, the [[impossible-event]] of S13. The whole set $\Omega$ is an event that always happens, the [[certain-event]].

## Or, and, not

Words that join events become operations on sets. Let $A$ and $B$ be events.

- The event "$A$ or $B$" happens when $A$ happens, or $B$ happens, or both happen. It is the union $A \cup B$.
- The event "$A$ and $B$" happens when both happen. It is the intersection $A \cap B$.
- The event "not $A$" happens when $A$ does not happen. It is the complement $A^c$, the set of the outcomes of $\Omega$ that are not in $A$. This is the [[complementary-event]] of S13.

In @fig:eql-dice, $A \cap B = \{(4, 4)\}$, the double four. The union $A \cup B$ has $5 + 6 - 1 = 10$ outcomes by the inclusion-exclusion principle of Chapter 6. The complement $B^c$ is the event "the two numbers are different", with $36 - 6 = 30$ outcomes.

In mathematics, "or" always includes "both". "A head or a six" includes a head and a six together. When we mean "one of the two but not both", we say so.

## Probability as a ratio of counts

S13 defined the probability of an event when all outcomes are [[equally-likely-outcomes|equally likely]]: the number of outcomes in the event, divided by the number of all outcomes. With the words of this section, this is a ratio of the sizes of two sets.

::: definition def:eql-probability (Probability with equally likely outcomes) {lean="none: the uniform probability on a finite sample space, the counting measure divided by the size of the space"}
Let $\Omega$ be a sample space whose outcomes are equally likely. The probability of an event $A$ is
$$ P(A) = \frac{|A|}{|\Omega|}. $$
:::

For the dice, $P(A) = \frac{5}{36}$, $P(B) = \frac{6}{36} = \frac{1}{6}$ and $P(A \cap B) = \frac{1}{36}$.

::: theorem thm:eql-range (The range of a probability)
Let $\Omega$ be a sample space with equally likely outcomes, and let $A$ be an event. Then $0 \le P(A) \le 1$. Also $P(\varnothing) = 0$ and $P(\Omega) = 1$.
:::

::: proof
The event $A$ is a subset of $\Omega$, so $0 \le |A| \le |\Omega|$. Divide by $|\Omega|$, which is positive: $0 \le P(A) \le 1$. Also $|\varnothing| = 0$ gives $P(\varnothing) = 0$, and $P(\Omega) = \frac{|\Omega|}{|\Omega|} = 1$.
:::

::: example ex:eql-letters (A card from the word PROBABILITY)
The 11 letters of PROBABILITY are on 11 cards, and one card is drawn at random. Let $V$ be the event "a vowel" and $B$ the event "the letter B".

The sample space is the set of the 11 cards, not the set of the 9 different letters, because the cards are equally likely and the letters are not. The vowels are O, A, I, I, so $|V| = 4$ and $P(V) = \frac{4}{11}$. The letter B is on 2 cards, so $P(B) = \frac{2}{11}$. The two events have no common card, so $V \cap B = \varnothing$, and $P(V \cap B) = 0$.
:::

::: pitfall pit:eql-letters (The different letters are not the outcomes)
Leo writes: "PROBABILITY has 9 different letters, P, R, O, B, A, I, L, T and Y, and one of them is B. So $P(B) = \frac{1}{9}$." The 9 letters are not equally likely, because B and I are on two cards each. Make the outcomes equally likely first: give the two cards with B the names $\mathrm{B}_1$ and $\mathrm{B}_2$, as with the counters of S13.
:::

::: check chk:eql-space
1. A coin is tossed three times. Write the sample space as a set of strings such as HTH. How many outcomes has it?
2. In the experiment of question 1, write the event "exactly two heads" as a set, and find its probability.
3. Two dice are rolled. Let $A$ be "the sum is 7" and $B$ be "the red die shows 1". List $A \cap B$, and find $|A \cup B|$.
4. Write the event "not a double" for two dice in words with "and", and find its probability.
:::
