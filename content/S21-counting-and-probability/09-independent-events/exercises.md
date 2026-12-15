---
title: Exercises
---

::: exercise exr:idp-test-die {level=1}
A die is rolled. Test each pair of events for independence: (a) "even" and "prime"; (b) "odd" and "at least 3"; (c) "a multiple of 3" and "at most 4".
:::

::: exercise exr:idp-cards {level=1}
A card is drawn from a deck of 52. Test each pair for independence: (a) "queen" and "spade"; (b) "face card" and "heart"; (c) "spade" and "black".
:::

::: exercise exr:idp-numbers {level=1}
The events $A$ and $B$ are independent, with $P(A) = 0.4$ and $P(B) = 0.5$. Find $P(A \cap B)$, $P(A \cup B)$, $P(A^{c} \cap B)$ and $P(A \mid B)$.
:::

::: exercise exr:idp-check-table {level=1}
In a school of 100 pupils, 40 play an instrument, 30 play a sport, and 12 do both. Make a table with the four groups. Are "instrument" and "sport" independent for a pupil chosen at random? Find $P(\text{sport} \mid \text{instrument})$ and $P(\text{sport} \mid \text{no instrument})$.
:::

::: exercise exr:idp-three-coins {level=1}
Three fair coins are tossed. Find the probability of (a) three heads, (b) at least one head, (c) exactly two heads.
:::

::: exercise exr:idp-exclusive-or {level=1}
$P(A) = 0.4$ and $P(B) = 0.3$. Find $P(A \cup B)$ in two cases: (a) $A$ and $B$ are mutually exclusive; (b) $A$ and $B$ are independent. Which answer is larger, and why?
:::

::: exercise exr:idp-series {level=1}
A string of 20 lamps works only when every lamp works. Each lamp works with probability 0.98, independently of the others. Find the probability that the string works. Do it again for lamps that work with probability 0.999.
:::

::: exercise exr:idp-de-mere {level=2}
(a) Find the smallest number of rolls of one die that gives at least one six with a probability greater than $\frac{1}{2}$. (b) Find the smallest number of rolls of two dice that gives at least one double six with a probability greater than $\frac{1}{2}$.
:::

::: exercise exr:idp-complement-proof {level=2}
Let $A$ and $B$ be independent. Use $A^{c} \cap B^{c} = (A \cup B)^{c}$ and the rule of the union to prove that $P(A^{c} \cap B^{c}) = P(A^{c}) \cdot P(B^{c})$.
:::

::: exercise exr:idp-pairwise {level=2}
A card is drawn at random from four cards with the numbers 1, 2, 3 and 4. Let $A = \{1, 2\}$, $B = \{1, 3\}$ and $C = \{1, 4\}$. Show that each pair of these events is independent, but the three events are not mutually independent.
:::

::: exercise exr:idp-trivial {level=2}
Show that an event $A$ is independent of itself exactly when $P(A) = 0$ or $P(A) = 1$.
:::

::: exercise exr:idp-exam {level=2}
A test has 10 questions, each with 4 answers of which one is correct. A pupil guesses every answer at random. Find the probability that (a) every answer is wrong, (b) every answer is correct, (c) at least one answer is correct.
:::

::: exercise exr:idp-parallel {level=2}
A sensor detects a fire with probability 0.8, independently of the other sensors. How many sensors in parallel are needed to detect a fire with probability at least 0.999?
:::

::: exercise exr:idp-dice-sum {level=2}
Two dice, one red and one blue, are rolled. For which sums $s$ is the event "the sum is $s$" independent of the event "the red die shows 6"? Prove that your list is complete.
:::

::: exercise exr:idp-system {level=3}
Four parts each work with probability 0.9, independently. Compare two systems. In system 1, parts 1 and 2 are in series, parts 3 and 4 are in series, and the two chains are in parallel. In system 2, parts 1 and 2 are in parallel, parts 3 and 4 are in parallel, and the two blocks are in series. Which system is more reliable?
:::

::: exercise exr:idp-first-six {level=3}
Ana and Ben roll a die in turn, and Ana rolls first. The first player to roll a six wins. Find the probability that Ana wins.
:::

::: exercise exr:idp-best-of-five {level=3}
Two teams play a match of at most five games, and the first team to win three games wins the match. Team A wins each game with probability 0.6, independently of the other games. Find the probability that team A wins the match.
:::

::: exercise exr:idp-mutual-n {level=4}
Let $A_1, A_2, \ldots, A_n$ be mutually independent. (a) Prove that $A_1^{c}, A_2, \ldots, A_n$ are mutually independent. (b) Deduce that $A_1^{c}, A_2^{c}, \ldots, A_n^{c}$ are mutually independent. (c) Deduce that the probability that at least one of the events happens is $1 - (1 - P(A_1)) (1 - P(A_2)) \cdots (1 - P(A_n))$.
:::

## Talk about it

1. A lottery shows which numbers have not come up for a long time. Some players choose these numbers because they are "due". Others choose the numbers that come up often. Explain what each group believes, and what independence says.
2. Are the sexes of children in one family independent? Is rain on one day independent of rain on the next day? How could you find out from data?
3. An aircraft has two engines, and each fails on a flight with a small probability. Why can the true chance that both fail be much larger than the product? Give examples of a common cause.
4. Project. Toss a coin 100 times and write down the results. Count the heads that come right after a head, and the heads that come right after a tail. Compare the two shares. Do the same with a list of 100 results that a classmate writes down without a coin. Can you tell which list came from the coin?
