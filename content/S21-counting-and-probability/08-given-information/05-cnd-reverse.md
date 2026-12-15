---
title: "Turning the condition around"
---

Suppose that a report says: most car accidents happen close to home. Does this mean that the roads close to home are the most dangerous? Not at all. Most driving happens close to home, so most accidents happen there too. The news report gives $P(\text{close to home} \mid \text{accident})$. A driver who wants to know the risk of a road needs $P(\text{accident} \mid \text{close to home})$. These are different numbers. This section shows how far apart they can be, and how to find one from the other.

## Two different questions

We have met several pairs of this kind already:

- For two dice, $P(\text{double} \mid \text{sum } 8) = \frac{1}{5}$, but $P(\text{sum } 8 \mid \text{double}) = \frac{1}{6}$, because only one of the 6 doubles has the sum 8.
- For one card, $P(\text{king} \mid \text{face card}) = \frac{1}{3}$, but $P(\text{face card} \mid \text{king}) = 1$.
- In @ex:cnd-revision, $P(\text{passed} \mid \text{course}) = 0.9$, but $P(\text{course} \mid \text{passed}) = \frac{72}{120} = 0.6$.

Both conditional probabilities have the same top, $P(A \cap B)$. They have different bottoms: $P(B)$ for $P(A \mid B)$, and $P(A)$ for $P(B \mid A)$. @fig:cnd-reverse shows the reason. The intersection can be most of a small event and a small part of a large event.

::: figure fig:cnd-reverse {fig=s21-cnd-reverse width=0.6}
A small event $A$ and a large event $B$. Most of $A$ lies in $B$, so $P(B \mid A)$ is large. The same intersection is only a small part of $B$, so $P(A \mid B)$ is small.
:::

::: theorem thm:cnd-swap (Turning the condition around)
Let $P(A) > 0$ and $P(B) > 0$. Then
$$ P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A). $$
So $P(A \mid B) = P(B \mid A)$ exactly when $P(A) = P(B)$, or when $P(A \cap B) = 0$.
:::

::: proof
By the multiplication rule, both sides are equal to $P(A \cap B)$. Now suppose that $P(A \mid B) = P(B \mid A) = c$. If $c > 0$, the equation $c \cdot P(B) = c \cdot P(A)$ gives $P(B) = P(A)$. If $c = 0$, then $P(A \cap B) = c \cdot P(B) = 0$. Conversely, if $P(A) = P(B)$, the two quotients $\frac{P(A \cap B)}{P(B)}$ and $\frac{P(A \cap B)}{P(A)}$ are equal, and if $P(A \cap B) = 0$, both are 0.
:::

The theorem gives the second conditional probability from the first:
$$ P(B \mid A) = \frac{P(A \mid B) \cdot P(B)}{P(A)}. $$
We need the two probabilities $P(A)$ and $P(B)$ as well. Without them the turn is not possible.

::: example ex:cnd-which-bag (Which bag?)
In @ex:cnd-two-bags, a red counter was taken. What is the probability that it came from bag 1?

We know $P(\text{red} \mid \text{bag } 1) = \frac{3}{4}$, $P(\text{bag } 1) = \frac{1}{3}$, and the law of total probability gave $P(\text{red}) = \frac{17}{36}$. So
$$ P(\text{bag } 1 \mid \text{red}) = \frac{\frac{3}{4} \cdot \frac{1}{3}}{\frac{17}{36}} = \frac{\frac{1}{4}}{\frac{17}{36}} = \frac{9}{17} \approx 0.53. $$
Bag 1 is chosen with the probability $\frac{1}{3}$ only, but a red counter raises the probability to $\frac{9}{17}$, because bag 1 has more red counters.
:::

The same steps answer the question for the bolts: if a bolt is faulty, how likely is it to come from machine 3? The path through machine 3 has the probability 0.010 of the 0.029 that end in "faulty", so the answer is $\frac{0.010}{0.029} \approx 0.34$. Machine 3 makes only 20% of the bolts, but about 34% of the faulty ones.

These questions go from a result back to its cause: from a red counter back to the bag, from a faulty bolt back to the machine. Chapter 10 writes the steps as one formula, Bayes' rule, and uses it for the most important case: a medical test.

::: pitfall pit:cnd-prosecutor (The rare blood type)
Blood found at a crime has a type that 1 person in 1000 has. A man has this type. A lawyer says: "The probability that an innocent man has this type is $\frac{1}{1000}$. So the probability that this man is innocent is $\frac{1}{1000}$." The first number is $P(\text{this type} \mid \text{innocent})$. The second claim is about $P(\text{innocent} \mid \text{this type})$. In a city of 200 000 people, about 200 have this type, and at most one of them left the blood. So the blood type by itself is weak evidence.
:::

::: check chk:cnd-reverse
1. In a class, 12 of the 30 pupils play football, and 8 of the 12 are boys. The class has 15 boys. Find $P(\text{boy} \mid \text{football})$ and $P(\text{football} \mid \text{boy})$.
2. $P(A) = 0.2$, $P(B) = 0.5$ and $P(A \mid B) = 0.3$. Find $P(B \mid A)$.
3. In @ex:cnd-bolts, find the probability that a faulty bolt comes from machine 1.
4. Explain in words why $P(\text{has four legs} \mid \text{is a dog})$ and $P(\text{is a dog} \mid \text{has four legs})$ are far apart.
:::
