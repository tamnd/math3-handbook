---
title: Solutions
---

## Check yourself

::: answer chk:idp-definition
1. "Even" is $\{2, 4, 6\}$ and "at least 5" is $\{5, 6\}$. The intersection $\{6\}$ has probability $\frac{1}{6} = \frac{1}{2} \cdot \frac{1}{3}$. They are independent.
2. "King" and "black": $\frac{2}{52} = \frac{1}{26} = \frac{1}{13} \cdot \frac{1}{2}$, independent. "King" and "face card": every king is a face card, so the intersection has probability $\frac{4}{52} = \frac{1}{13}$, but $\frac{1}{13} \cdot \frac{12}{52} = \frac{3}{169}$. They are dependent.
3. $P(A \cap B) = 0.18$, $P(A \cup B) = 0.3 + 0.6 - 0.18 = 0.72$, and $P(A \cap B^{c}) = 0.3 \cdot 0.4 = 0.12$.
4. $P(\text{both}) = \frac{2}{25} = 0.08$, but $\frac{10}{25} \cdot \frac{10}{25} = 0.16$. They are dependent.
:::

::: answer chk:idp-disjoint
1. Mutually exclusive: $0.3 + 0.4 = 0.7$. Independent: $0.3 + 0.4 - 0.12 = 0.58$.
2. No. They are mutually exclusive with probabilities $\frac{1}{4}$ each, so $P(\text{heart} \cap \text{spade}) = 0$, but the product is $\frac{1}{16}$.
3. No. If they are independent, $P(A \cap B) = 0.42 > 0$, so they can happen together. Also, if they were exclusive, $P(A \cup B)$ would be $0.6 + 0.7 = 1.3 > 1$.
:::

::: answer chk:idp-repeat
1. $1 - \left(\frac{1}{2}\right)^6 = \frac{63}{64}$.
2. All even: $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$. Exactly one six: three paths, each with probability $\frac{1}{6} \cdot \left(\frac{5}{6}\right)^2$, so $3 \cdot \frac{25}{216} = \frac{75}{216} = \frac{25}{72}$.
3. No. @ex:idp-pairwise shows three events that are independent in pairs but not mutually independent.
:::

::: answer chk:idp-systems
1. $0.95^4 \approx 0.815$.
2. $1 - 0.3 \cdot 0.4 = 0.88$.
3. We need $0.5^n \le 0.01$. Since $0.5^6 = \frac{1}{64} \approx 0.016$ and $0.5^7 = \frac{1}{128} \approx 0.0078$, we need 7 parts.
:::

## Exercises

::: solution exr:idp-test-die
(a) "Even" $\cap$ "prime" $= \{2\}$, with probability $\frac{1}{6}$, but $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$: dependent. (b) $\{1, 3, 5\} \cap \{3, 4, 5, 6\} = \{3, 5\}$, with probability $\frac{1}{3} = \frac{1}{2} \cdot \frac{2}{3}$: independent. (c) $\{3, 6\} \cap \{1, 2, 3, 4\} = \{3\}$, with probability $\frac{1}{6}$, but $\frac{1}{3} \cdot \frac{2}{3} = \frac{2}{9}$: dependent.
:::

::: solution exr:idp-cards
(a) $\frac{1}{52} = \frac{1}{13} \cdot \frac{1}{4}$: independent. (b) There are 3 face cards in hearts: $\frac{3}{52} = \frac{12}{52} \cdot \frac{1}{4}$, independent. (c) Every spade is black, so $P(\text{spade} \cap \text{black}) = \frac{1}{4}$, but $\frac{1}{4} \cdot \frac{1}{2} = \frac{1}{8}$: dependent.
:::

::: solution exr:idp-numbers
$P(A \cap B) = 0.2$, $P(A \cup B) = 0.4 + 0.5 - 0.2 = 0.7$, $P(A^{c} \cap B) = 0.6 \cdot 0.5 = 0.3$ by @thm:idp-complement, and $P(A \mid B) = P(A) = 0.4$ by @thm:idp-news.
:::

::: solution exr:idp-check-table
The groups are: both 12, instrument only 28, sport only 18, neither 42. Then $P(\text{both}) = 0.12 = 0.4 \cdot 0.3$, so the events are independent. Also $P(\text{sport} \mid \text{instrument}) = \frac{12}{40} = 0.3$ and $P(\text{sport} \mid \text{no instrument}) = \frac{18}{60} = 0.3$. Both are equal to $P(\text{sport})$, as @thm:idp-news says.
:::

::: solution exr:idp-three-coins
(a) $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$. (b) $1 - \frac{1}{8} = \frac{7}{8}$. (c) The outcomes HHT, HTH and THH each have probability $\frac{1}{8}$, so the answer is $\frac{3}{8}$.
:::

::: solution exr:idp-exclusive-or
(a) $0.4 + 0.3 = 0.7$. (b) $0.4 + 0.3 - 0.12 = 0.58$. The first is larger. Independent events with positive probabilities overlap, and the overlap is counted once, not twice.
:::

::: solution exr:idp-series
$0.98^{20} \approx 0.668$, so the string fails about once in three times. With better lamps, $0.999^{20} \approx 0.980$.
:::

::: solution exr:idp-de-mere
(a) We need $\left(\frac{5}{6}\right)^n < \frac{1}{2}$. Since $\left(\frac{5}{6}\right)^3 \approx 0.579$ and $\left(\frac{5}{6}\right)^4 \approx 0.482$, the answer is 4. (b) We need $\left(\frac{35}{36}\right)^n < \frac{1}{2}$. Since $\left(\frac{35}{36}\right)^{24} \approx 0.509$ and $\left(\frac{35}{36}\right)^{25} \approx 0.494$, the answer is 25.
:::

::: solution exr:idp-complement-proof
$P(A^{c} \cap B^{c}) = 1 - P(A \cup B) = 1 - P(A) - P(B) + P(A) P(B) = (1 - P(A))(1 - P(B)) = P(A^{c}) \cdot P(B^{c})$.
:::

::: solution exr:idp-pairwise
Each event has probability $\frac{2}{4} = \frac{1}{2}$. Each pair meets only in $\{1\}$, so each pair has $P = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2}$. But $A \cap B \cap C = \{1\}$ has probability $\frac{1}{4}$, not $\frac{1}{8}$. So the three events are not mutually independent.
:::

::: solution exr:idp-trivial
Since $A \cap A = A$, the test reads $P(A) = P(A)^2$, that is, $P(A)(1 - P(A)) = 0$. This holds exactly when $P(A) = 0$ or $P(A) = 1$.
:::

::: solution exr:idp-exam
Each answer is wrong with probability $\frac{3}{4}$. (a) $\left(\frac{3}{4}\right)^{10} \approx 0.056$. (b) $\left(\frac{1}{4}\right)^{10} = \frac{1}{1\,048\,576} \approx 0.000\,000\,95$. (c) $1 - 0.056 = 0.944$, by @thm:idp-at-least-one.
:::

::: solution exr:idp-parallel
With $n$ sensors, all fail with probability $0.2^n$. We need $0.2^n \le 0.001$. Since $0.2^4 = 0.0016$ and $0.2^5 = 0.00032$, we need 5 sensors.
:::

::: solution exr:idp-dice-sum
Let $N_s$ be the number of outcomes with the sum $s$, and $A$ the red 6, with $P(A) = \frac{1}{6}$. If $s \le 6$, then $A$ and "sum $s$" cannot both happen, and $P(\text{sum } s) > 0$, so they are dependent by @thm:idp-disjoint. If $7 \le s \le 12$, the intersection is the one outcome $(6, s - 6)$, so independence means $\frac{1}{36} = \frac{1}{6} \cdot \frac{N_s}{36}$, that is, $N_s = 6$. Only $s = 7$ has 6 outcomes. So the only sum is 7.
:::

::: hint exr:idp-system
Find the probability of each block first: a chain of two parts, or a pair of parts in parallel.
:::

::: solution exr:idp-system
System 1: each chain works with probability $0.9^2 = 0.81$, so the system works with probability $1 - 0.19^2 = 1 - 0.0361 = 0.9639$. System 2: each pair works with probability $1 - 0.1^2 = 0.99$, so the system works with probability $0.99^2 = 0.9801$. System 2 is more reliable: it has spares at the level of single parts.
:::

::: hint exr:idp-first-six
Let $a$ be the answer. If neither player rolls a six in the first round, the game starts again, with Ana to roll first.
:::

::: solution exr:idp-first-six
Ana wins in the first roll with probability $\frac{1}{6}$. Both miss in the first round with probability $\frac{5}{6} \cdot \frac{5}{6} = \frac{25}{36}$, and then the game is as at the start, by independence. So
$$ a = \frac{1}{6} + \frac{25}{36} a, \quad \text{so} \quad \frac{11}{36} a = \frac{6}{36}, \quad a = \frac{6}{11} \approx 0.545. $$
Ana has an advantage because she rolls first.
:::

::: hint exr:idp-best-of-five
Sort the wins of team A by the number of games. The last game of the match is always a win of A.
:::

::: solution exr:idp-best-of-five
Write $p = 0.6$ and $q = 0.4$. In 3 games: $p^3 = 0.216$. In 4 games: A wins two of the first three and then the fourth, on 3 paths, so $3 p^3 q = 0.2592$. In 5 games: A wins two of the first four and then the fifth. There are 6 ways to choose the two wins among four games, so $6 p^3 q^2 = 0.20736$. In total, $0.216 + 0.2592 + 0.20736 = 0.68256$. The match favours the better team more than one game does.
:::

::: hint exr:idp-mutual-n
For (a), take a group of the events that contains $A_1^{c}$, and write $B$ for the intersection of the others in the group. Then use $P(A_1^{c} \cap B) = P(B) - P(A_1 \cap B)$. For (b), repeat (a) one event at a time.
:::

::: solution exr:idp-mutual-n
(a) Groups without $A_1^{c}$ satisfy the product rule already. Take a group $A_1^{c}, A_{i_1}, \ldots, A_{i_k}$ with $k \ge 1$, and let $B = A_{i_1} \cap \cdots \cap A_{i_k}$. By mutual independence, $P(B) = P(A_{i_1}) \cdots P(A_{i_k})$ and $P(A_1 \cap B) = P(A_1) P(B)$. So
$$ P(A_1^{c} \cap B) = P(B) - P(A_1) P(B) = P(A_1^{c}) \cdot P(A_{i_1}) \cdots P(A_{i_k}). $$
(b) The order of the events does not matter, so (a) lets us change any one event into its complement. Change them one at a time. (c) None of the events happens exactly when all the complements happen. By (b) this has probability $(1 - P(A_1)) \cdots (1 - P(A_n))$. Take the complement.
:::
