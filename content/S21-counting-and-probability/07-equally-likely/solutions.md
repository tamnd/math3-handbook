---
title: Solutions
---

## Check yourself

::: answer chk:eql-space
1. $\Omega = \{\mathrm{HHH}, \mathrm{HHT}, \mathrm{HTH}, \mathrm{HTT}, \mathrm{THH}, \mathrm{THT}, \mathrm{TTH}, \mathrm{TTT}\}$, with $2^3 = 8$ outcomes.
2. $\{\mathrm{HHT}, \mathrm{HTH}, \mathrm{THH}\}$, with the probability $\frac{3}{8}$.
3. $A \cap B = \{(1, 6)\}$. Also $|A| = 6$ and $|B| = 6$, so $|A \cup B| = 6 + 6 - 1 = 11$.
4. "The red die shows one number and the blue die shows another number." Its probability is $\frac{30}{36} = \frac{5}{6}$.
:::

::: answer chk:eql-rules
1. 26 red cards and the 2 black aces: $\frac{28}{52} = \frac{7}{13}$.
2. Yes, no club is red. The probability is $\frac{26 + 13}{52} = \frac{3}{4}$.
3. $P(A \cap B) = 0.6 + 0.5 - 0.8 = 0.3$.
4. $1 - P(\mathrm{TTT}) = 1 - \frac{1}{8} = \frac{7}{8}$.
:::

::: answer chk:eql-counting
1. $\frac{\binom{13}{5}}{\binom{52}{5}} = \frac{1287}{2\,598\,960} \approx 0.0005$.
2. There are $26 \cdot 25 \cdot 24 = 15\,600$ equally likely rows, and one of them is CAT. The probability is $\frac{1}{15\,600}$.
3. $\frac{\binom{5}{2}}{\binom{8}{2}} = \frac{10}{28} = \frac{5}{14}$.
4. $\frac{365 \cdot 364 \cdot 363 \cdot 362}{365^4} \approx 0.984$.
:::

::: answer chk:eql-model
1. $\{\mathrm{HT}, \mathrm{TH}\}$ out of 4 outcomes: $\frac{1}{2}$.
2. The sum 4 has 3 pairs, so $\frac{3}{36} = \frac{1}{12}$. The sums 10, 11 and 12 have $3 + 2 + 1 = 6$ pairs, so $\frac{6}{36} = \frac{1}{6}$.
3. $0.5 + 0.2 = 0.7$.
4. By symmetry the tenth card is like the first: $\frac{13}{52} = \frac{1}{4}$.
:::

## Exercises

::: solution exr:eql-coin-die
$\Omega = \{(\mathrm{H}, 1), \dots, (\mathrm{H}, 6), (\mathrm{T}, 1), \dots, (\mathrm{T}, 6)\}$, with $2 \cdot 6 = 12$ outcomes. The event is $\{(\mathrm{H}, 2), (\mathrm{H}, 4), (\mathrm{H}, 6)\}$, and its probability is $\frac{3}{12} = \frac{1}{4}$.
:::

::: solution exr:eql-banana
$P(\mathrm{A}) = \frac{3}{6} = \frac{1}{2}$, $P(\mathrm{N}) = \frac{2}{6} = \frac{1}{3}$ and $P(\mathrm{B}) = \frac{1}{6}$. The three different letters are not equally likely, so the answer is not $\frac{1}{3}$. The equally likely outcomes are the six cards.
:::

::: solution exr:eql-card-rules
(a) Mutually exclusive: $\frac{4 + 4}{52} = \frac{2}{13}$. (b) 26 red cards and 12 face cards, of which 6 are red: $\frac{26 + 12 - 6}{52} = \frac{32}{52} = \frac{8}{13}$. (c) $1 - \frac{13}{52} = \frac{3}{4}$. (d) A heart or an ace has the probability $\frac{13 + 4 - 1}{52} = \frac{16}{52}$, so the answer is $\frac{36}{52} = \frac{9}{13}$.
:::

::: solution exr:eql-two-dice
(a) The sums 2, 3 and 4 have $1 + 2 + 3 = 6$ pairs: $\frac{6}{36} = \frac{1}{6}$. (b) No six has $5 \cdot 5 = 25$ pairs, so $1 - \frac{25}{36} = \frac{11}{36}$. (c) The product is odd only when both numbers are odd, in $3 \cdot 3 = 9$ pairs. So the answer is $1 - \frac{9}{36} = \frac{3}{4}$.
:::

::: solution exr:eql-numbers
(a) $0.45 + 0.3 - 0.1 = 0.65$. (b) $1 - 0.65 = 0.35$. (c) $P(A) - P(A \cap B) = 0.45 - 0.1 = 0.35$, by @prop:eql-subset with the events $A \cap B \subseteq A$.
:::

::: solution exr:eql-red-hand
(a) $\frac{\binom{26}{5}}{\binom{52}{5}} = \frac{65\,780}{2\,598\,960} \approx 0.025$. (b) The fifth card is one of the other 48 cards, so $\frac{48}{2\,598\,960} \approx 0.000\,018$.
:::

::: solution exr:eql-teachers
Only students: $\frac{\binom{7}{3}}{\binom{12}{3}} = \frac{35}{220} = \frac{7}{44} \approx 0.16$. At least one teacher: $1 - \frac{7}{44} = \frac{37}{44}$.
:::

::: solution exr:eql-full-house
Choose the rank of the three cards in 13 ways and the three cards in $\binom{4}{3} = 4$ ways. Then choose the rank of the pair among the other 12 ranks and its two cards in $\binom{4}{2} = 6$ ways. So there are $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ full houses, and the probability is $\frac{3744}{2\,598\,960} \approx 0.0014$.
:::

::: solution exr:eql-two-pairs
Choose the two ranks of the pairs as a set, in $\binom{13}{2} = 78$ ways, the two cards of each pair in $\binom{4}{2}^2 = 36$ ways, and the fifth card from the 44 cards of other ranks. This gives $78 \cdot 36 \cdot 44 = 123\,552$ hands, and the probability $\frac{123\,552}{2\,598\,960} \approx 0.048$. The count in the question chooses a first pair and a second pair. It counts the hand with two kings and two fives once with the kings first and once with the fives first, so it is two times too large.
:::

::: solution exr:eql-letter
Name the letters so that all are different: there are $6! = 720$ orders. Glue $\mathrm{T}_1$ and $\mathrm{T}_2$ into a block. The block and the other 4 letters have $5!$ orders, and the block has 2 orders, so 240 orders have the T next to each other. The probability is $\frac{240}{720} = \frac{1}{3}$. The same answer comes from the 15 pairs of places for the two T, of which 5 are next to each other.
:::

::: solution exr:eql-round-table
Seat Ana first. Ben takes one of the other 7 chairs, each equally likely, and 2 of them are next to Ana. The probability is $\frac{2}{7} \approx 0.29$. In the row of 6 seats of @ex:eql-seats it was $\frac{1}{3}$. In a row of 8 seats it is $\frac{7}{28} = \frac{1}{4}$, smaller than $\frac{2}{7}$, because at a round table each chair has two neighbours, but in a row the two end seats have only one.
:::

::: solution exr:eql-months
All five months are different with the probability $\frac{12 \cdot 11 \cdot 10 \cdot 9 \cdot 8}{12^5} = \frac{95\,040}{248\,832} \approx 0.382$. So at least two name the same month with the probability about 0.618.
:::

::: solution exr:eql-divisible
Let $A$, $B$ and $C$ be the multiples of 2, 3 and 5. Then $|A| = 50$, $|B| = 33$, $|C| = 20$, $|A \cap B| = 16$, $|A \cap C| = 10$, $|B \cap C| = 6$ and $|A \cap B \cap C| = 3$. By inclusion-exclusion for three sets, the union has $50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$ numbers. The probability is 0.74.
:::

::: solution exr:eql-lower-bound
By @thm:eql-union, $P(A \cap B) = P(A) + P(B) - P(A \cup B)$, and $P(A \cup B) \le 1$. So $P(A \cap B) \ge P(A) + P(B) - 1$. For the survey, at least $0.7 + 0.6 - 1 = 0.3$, so at least 30% like both. This is possible: if all pupils like music or sport, exactly 30% like both.
:::

::: hint exr:eql-socks
Count the complement: four socks of four different colours. First choose the four colours, then one sock of each.
:::

::: solution exr:eql-socks
There are $\binom{12}{4} = 495$ sets of 4 socks. With no pair, choose 4 of the 6 colours in $\binom{6}{4} = 15$ ways and one of the 2 socks of each colour in $2^4 = 16$ ways: 240 sets. So the probability of at least one pair is $1 - \frac{240}{495} = \frac{255}{495} = \frac{17}{33} \approx 0.52$.
:::

::: hint exr:eql-your-birthday
With $n$ other people, nobody has your birthday with the probability $\left(\frac{364}{365}\right)^n$. Try values of $n$ with a calculator.
:::

::: solution exr:eql-your-birthday
We need $1 - \left(\frac{364}{365}\right)^n > \frac{1}{2}$, that is, $\left(\frac{364}{365}\right)^n < \frac{1}{2}$. A calculator gives $\left(\frac{364}{365}\right)^{252} \approx 0.5009$ and $\left(\frac{364}{365}\right)^{253} \approx 0.4995$, so $n = 253$ other people. In the birthday problem any two people may share a birthday, and 23 people make 253 pairs. Here only the pairs that contain you count, and you need 253 of them. In both cases we need about 253 chances for a match.
:::

::: hint exr:eql-ranks
Choose 5 different ranks as a set, then one of the 4 cards of each rank.
:::

::: solution exr:eql-ranks
There are $\binom{13}{5} = 1287$ sets of 5 ranks, and $4^5 = 1024$ ways to choose a card of each rank. So $1287 \cdot 1024 = 1\,317\,888$ hands have 5 different ranks. This is more than half of $2\,598\,960$, because $2 \cdot 1\,317\,888 = 2\,635\,776 > 2\,598\,960$. The probability is about 0.507.
:::

::: hint exr:eql-more-heads
Ann has one coin more than Bob. Show that exactly one of the events "Ann has more heads than Bob" and "Ann has more tails than Bob" happens. Then change heads and tails on all coins.
:::

::: solution exr:eql-more-heads
Let Ann have $a$ heads and Bob $b$ heads. Then Ann has $n + 1 - a$ tails and Bob $n - b$ tails. Ann has more tails exactly when $n + 1 - a > n - b$, that is, when $a \le b$. So "more heads" ($a > b$) and "more tails" ($a \le b$) are complements: exactly one of them happens. Now change each head into a tail and each tail into a head, on all $2n + 1$ coins. This matches the outcomes one to one, and the coins are fair, so the matched outcomes have the same probability. It takes each outcome where Ann has more heads to an outcome where she has more tails, and back. So the two events have the same probability, and since they are complements, each has the probability $\frac{1}{2}$.
:::
