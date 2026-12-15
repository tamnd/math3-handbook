---
title: "When the news changes nothing"
---

Roll a red die and a blue die. The news "the red die shows 6" does not change the chances of the blue die: the probability that the blue die shows 6 is still $\frac{1}{6}$. In the language of Chapter 8, $P(\text{blue } 6 \mid \text{red } 6) = P(\text{blue } 6)$. Such events are called independent. This section gives the definition and shows how to test it.

## The definition

If $P(A \mid B) = P(A)$, the multiplication rule gives $P(A \cap B) = P(B) \cdot P(A \mid B) = P(A) \cdot P(B)$. We take this product form as the definition. It is symmetric in $A$ and $B$, and it needs no condition $P(B) > 0$.

::: definition def:idp-independent (Independent events) {lean="none: the school form of ProbabilityTheory.IndepSet for two events of a finite probability space"}
Two events $A$ and $B$ are **independent** when
$$ P(A \cap B) = P(A) \cdot P(B). $$
Events that are not independent are dependent.
:::

::: theorem thm:idp-news (Independence and the news)
Let $P(B) > 0$. Then $A$ and $B$ are independent exactly when $P(A \mid B) = P(A)$.
:::

::: proof
By the definition of Chapter 8, $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$. This is equal to $P(A)$ exactly when $P(A \cap B) = P(A) \cdot P(B)$.
:::

So independence means: the news that $B$ has happened does not change the probability of $A$. By symmetry, if also $P(A) > 0$, the news of $A$ does not change the probability of $B$.

## Testing independence

To test two events, compute the three numbers $P(A)$, $P(B)$ and $P(A \cap B)$, and compare $P(A \cap B)$ with the product. Our feeling for the story is not a test. Some events that seem linked are independent, and some that seem separate are not.

::: example ex:idp-red-blue (Two dice)
Let $A$ be "the red die shows 6" and $B$ "the blue die shows 6". Then $P(A) = P(B) = \frac{6}{36} = \frac{1}{6}$, and $A \cap B = \{(6, 6)\}$, so $P(A \cap B) = \frac{1}{36} = \frac{1}{6} \cdot \frac{1}{6}$. The events are independent.
:::

::: example ex:idp-sum-seven (The sum 7 and a red six)
Let $A$ be "the red die shows 6" and $S_7$ "the sum is 7". Both dice take part in the sum, so we may expect a link. But $P(S_7) = \frac{6}{36} = \frac{1}{6}$, and $A \cap S_7 = \{(6, 1)\}$, so
$$ P(A \cap S_7) = \frac{1}{36} = \frac{1}{6} \cdot \frac{1}{6} = P(A) \cdot P(S_7). $$
The events are independent (@fig:idp-grid). Whatever the red die shows, exactly one number of the blue die makes the sum 7. Now take $S_8$, "the sum is 8", with $P(S_8) = \frac{5}{36}$. Then $A \cap S_8 = \{(6, 2)\}$, and $\frac{1}{36}$ is not $\frac{1}{6} \cdot \frac{5}{36} = \frac{5}{216}$. These events are dependent: a red 1 makes the sum 8 impossible, and a red 6 does not.
:::

::: figure fig:idp-grid {fig=s21-idp-grid width=0.55}
The red six is the right column of 6 cells. The sum 7 is the diagonal of 6 cells, and the sum 8 is the diagonal of 5 cells. The column meets each diagonal in one cell. One cell is $\frac{1}{6}$ of the diagonal of 7, the same as the share of the column in the table, but $\frac{1}{5}$ of the diagonal of 8.
:::

In the table of outcomes, for $S_7$, the column takes the same share of the event as of the whole table. For $S_8$ it takes a larger share.

::: example ex:idp-one-die (Two events of one die)
A die is rolled. Let $E$ be "even" $= \{2, 4, 6\}$ and $L$ "at most 4" $= \{1, 2, 3, 4\}$. Then $E \cap L = \{2, 4\}$ and
$$ P(E \cap L) = \frac{2}{6} = \frac{1}{3} = \frac{1}{2} \cdot \frac{2}{3} = P(E) \cdot P(L). $$
So $E$ and $L$ are independent, although they come from one roll. For "at most 3" $= \{1, 2, 3\}$ the test fails: $P(E \cap \{1, 2, 3\}) = \frac{1}{6}$, but $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$.
:::

::: example ex:idp-cards (Aces and hearts)
A card is drawn from a deck of 52. The events "ace" and "heart" are independent: $P(\text{ace of hearts}) = \frac{1}{52} = \frac{1}{13} \cdot \frac{1}{4}$. In words, the share of aces among the hearts, $\frac{1}{13}$, is the same as the share of aces in the deck.
:::

## Independence in a table

For a table of frequencies, the test compares the share of a cell with the product of the shares of its row and its column.

::: example ex:idp-table (Glasses and left hands)
In a school of 200 pupils, 60 wear glasses, 20 are left-handed, and 6 do both. A pupil is chosen at random. Then
$$ P(\text{glasses}) \cdot P(\text{left}) = \frac{60}{200} \cdot \frac{20}{200} = 0.3 \cdot 0.1 = 0.03 = \frac{6}{200} = P(\text{glasses} \cap \text{left}). $$
The two events are independent. In words: 30% of the left-handed pupils wear glasses, the same share as in the whole school.
:::

Real data almost never give an exact product. If a survey finds 7 pupils with both, not 6, we would not claim a link from one pupil. To decide when a difference is too large to be chance is a question of statistics.

## Complements

If $A$ and $B$ are independent, then the news "$B$ did not happen" should not change the chances of $A$ either. The next theorem says this.

::: theorem thm:idp-complement (Independence and complements)
If $A$ and $B$ are independent, then $A$ and $B^{c}$ are independent, $A^{c}$ and $B$ are independent, and $A^{c}$ and $B^{c}$ are independent.
:::

::: proof
The events $A \cap B$ and $A \cap B^{c}$ are mutually exclusive, and their union is $A$. So
$$ P(A \cap B^{c}) = P(A) - P(A \cap B) = P(A) - P(A) \cdot P(B) = P(A) \cdot (1 - P(B)) = P(A) \cdot P(B^{c}). $$
So $A$ and $B^{c}$ are independent. The same argument with the roles of $A$ and $B$ swapped shows that $A^{c}$ and $B$ are independent. Apply the first step to the independent pair $A^{c}$ and $B$ to get $A^{c}$ and $B^{c}$.
:::

::: pitfall pit:idp-story (Independence is a fact about numbers)
"The events come from different dice, so they are independent" is a good reason to choose a model. But in a given model, independence is a fact about three numbers, and only the test decides it. @ex:idp-sum-seven and @ex:idp-one-die show independent events that seem linked. When a problem gives you probabilities, test them. When a problem tells you that the events are independent, you may multiply.
:::

::: check chk:idp-definition
1. A die is rolled. Are "even" and "at least 5" independent?
2. A card is drawn. Are "king" and "black" independent? Are "king" and "face card" independent?
3. $A$ and $B$ are independent, with $P(A) = 0.3$ and $P(B) = 0.6$. Find $P(A \cap B)$, $P(A \cup B)$ and $P(A \cap B^{c})$.
4. In a class of 25, 10 pupils play an instrument, 10 do a sport, and 2 do both. Are the two events independent for a pupil chosen at random?
:::
