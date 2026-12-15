---
title: "Exclusive is not independent"
---

The words "mutually exclusive" and "independent" both seem to say that two events "have nothing to do with each other". But they mean different things. Mutually exclusive events cannot happen together. Independent events do not change each other's chances. This section shows that for events with positive probabilities, the two properties never hold together.

## The theorem

::: theorem thm:idp-disjoint (Exclusive events are dependent)
Let $A$ and $B$ be mutually exclusive events with $P(A) > 0$ and $P(B) > 0$. Then $A$ and $B$ are not independent.
:::

::: proof
Because $A$ and $B$ are mutually exclusive, $A \cap B = \emptyset$, so $P(A \cap B) = 0$. Because $P(A) > 0$ and $P(B) > 0$, the product $P(A) \cdot P(B)$ is positive. So $P(A \cap B) \neq P(A) \cdot P(B)$, and the events are not independent.
:::

The proof is short, but the meaning is strong. If $A$ and $B$ are mutually exclusive, then the news "$B$ happened" tells us that $A$ did not happen. So $P(A \mid B) = 0$, although $P(A) > 0$. This news changes the chances of $A$ as much as news can.

@fig:idp-square shows the two situations. Independent events must overlap, and the overlap must have the right size.

::: figure fig:idp-square {fig=s21-idp-square width=0.85}
Two pictures of the unit square, where area is probability. Left: $A$ and $B$ are two strips that do not meet, so $P(A \cap B) = 0$. Right: $A$ is a vertical strip of width $P(A)$ and $B$ a horizontal strip of height $P(B)$. They cross in a rectangle of area $P(A) \cdot P(B)$, so they are independent.
:::

## Examples of both kinds

::: example ex:idp-even-odd (Exclusive and dependent)
A die is rolled. The events "even" and "odd" are mutually exclusive, and each has probability $\frac{1}{2}$. So they are dependent: $P(\text{even} \cap \text{odd}) = 0$, but $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. In fact the news "odd" fixes the answer to "even" completely.
:::

::: example ex:idp-two-sixes (Independent and not exclusive)
Two dice are rolled. The events "the red die shows 6" and "the blue die shows 6" are independent (@ex:idp-red-blue). They are not mutually exclusive, because both happen at the outcome $(6, 6)$.
:::

::: example ex:idp-neither (Neither)
A die is rolled. The events "even" and "at most 3" are not mutually exclusive, because both happen at 2. They are not independent either (@ex:idp-one-die). Many pairs of events are of this kind.
:::

So there are three kinds of pairs with positive probabilities: exclusive (and so dependent), independent (and so not exclusive), and neither. There is no fourth kind.

## Events with probability 0 or 1

The theorem needs positive probabilities. Without them it can fail.

::: proposition prop:idp-trivial (Sure and impossible events)
An event $Z$ with $P(Z) = 0$ is independent of every event $A$. An event $S$ with $P(S) = 1$ is independent of every event $A$.
:::

::: proof
Since $A \cap Z \subseteq Z$, we have $0 \le P(A \cap Z) \le P(Z) = 0$. So $P(A \cap Z) = 0 = P(A) \cdot P(Z)$. For $S$, the complement $S^{c}$ has probability 0, so $A$ and $S^{c}$ are independent. By @thm:idp-complement, $A$ and $S$ are independent.
:::

So the impossible event $\emptyset$ is mutually exclusive with every event and also independent of every event. Two events can be both exclusive and independent only when one of them has probability 0.

## Or and and

The two properties go with two rules of calculation.

- For mutually exclusive events, the addition rule gives the "or": $P(A \cup B) = P(A) + P(B)$.
- For independent events, the product rule gives the "and": $P(A \cap B) = P(A) \cdot P(B)$.

For independent events the "or" needs the general rule of the union:
$$ P(A \cup B) = P(A) + P(B) - P(A) \cdot P(B). $$
Another way is the complement: $A \cup B$ fails exactly when both $A$ and $B$ fail, so $P(A \cup B) = 1 - P(A^{c}) \cdot P(B^{c})$, by @thm:idp-complement.

::: example ex:idp-or (Two shots)
Two players each shoot once at a goal, independently. The first scores with probability 0.6 and the second with probability 0.5. The probability that at least one scores is
$$ 1 - 0.4 \cdot 0.5 = 0.8 = 0.6 + 0.5 - 0.3. $$
The sum $0.6 + 0.5 = 1.1$ is larger than 1, which shows that the addition rule does not apply here.
:::

::: pitfall pit:idp-exclusive (Adding when you should multiply)
Two mistakes are common. The first is to add the probabilities of independent events to get "or". The second is to multiply the probabilities of exclusive events to get "and". The first gives answers that are too large, sometimes larger than 1. The second gives a positive answer where the true answer is 0. Before you use a rule, ask: can both events happen together? Does one event change the chances of the other?
:::

::: check chk:idp-disjoint
1. $P(A) = 0.3$ and $P(B) = 0.4$. Find $P(A \cup B)$ if $A$ and $B$ are mutually exclusive, and if they are independent.
2. A card is drawn. Are "heart" and "spade" independent?
3. Can two independent events with $P(A) = 0.6$ and $P(B) = 0.7$ be mutually exclusive? Give a reason that does not use the theorem.
:::
