---
title: Independence
---

Two events are independent when the knowledge that one happens does not change the probability of the other. Independence is the property that makes long experiments computable: for independent events the probability of "all of them" is a product.

## Independent events

If $\mathbb{P}(B) > 0$, the condition $\mathbb{P}(A \mid B) = \mathbb{P}(A)$ says that $B$ tells nothing about $A$. Multiply by $\mathbb{P}(B)$ to get a form that is symmetric in $A$ and $B$ and needs no condition on $\mathbb{P}(B)$.

::: definition def:independent-events (Independent events)
Two events $A$ and $B$ are **independent** when $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. Events $A_1, \dots, A_k$ are independent when
$$ \mathbb{P}(A_{i_1} \cap \dots \cap A_{i_m}) = \mathbb{P}(A_{i_1}) \cdots \mathbb{P}(A_{i_m}) $$
for every choice of indices $i_1 < \dots < i_m$ with $m \ge 2$. They are pairwise independent when this holds for $m = 2$.
:::

::: lean def:independent-events
:::

Independence is a property of the numbers, and it can hold for events that look connected. For two dice, let $A$ be "the red die shows 6" and $S$ "the sum is 7". Then $A \cap S = \{(6, 1)\}$, so $\mathbb{P}(A \cap S) = 1/36 = \frac{1}{6} \cdot \frac{1}{6}$, and $A$ and $S$ are independent. For the sum 12 in place of 7 they are not: $\mathbb{P}(A \cap \{\text{sum } 12\}) = 1/36$, but the product is $\frac{1}{6} \cdot \frac{1}{36}$.

::: proposition prop:dp-independent-complement (Complements keep independence)
If $A$ and $B$ are independent, then so are $A$ and $B^c$, $A^c$ and $B$, and $A^c$ and $B^c$.
:::

::: proof
$A$ is the disjoint union of $A \cap B$ and $A \cap B^c$, so $\mathbb{P}(A \cap B^c) = \mathbb{P}(A) - \mathbb{P}(A) \, \mathbb{P}(B) = \mathbb{P}(A) \, \mathbb{P}(B^c)$ by @prop:dp-rules. This is the first claim. The second claim is the first with $A$ and $B$ swapped. Apply the first claim to $A^c$ and $B$ for the third.
:::

::: lean prop:dp-independent-complement
:::

::: example ex:dp-pairwise (Pairwise but not independent)
Toss two fair coins. Let $A$ be "the first coin shows heads", $B$ "the second coin shows heads" and $C$ "the two coins agree". Each event has the probability $1/2$, and each intersection of two of them is the single outcome $HH$, with the probability $1/4$. So the three events are pairwise independent. But $A \cap B \cap C = \{HH\}$ has the probability $1/4$ and not $1/8$. Any two of the events decide the third, so the three events together are not independent.
:::

## Independent trials

An experiment repeated under the same conditions, with no influence of one run on another, gives a product space. Its outcomes are the sequences of outcomes of the single runs, and the weight of a sequence is the product of the weights of its entries.

::: definition def:dp-product-space (Product of finite spaces)
Let $(\Omega_1, p_1), \dots, (\Omega_n, p_n)$ be finite probability spaces. Their product is the space $\Omega = \Omega_1 \times \dots \times \Omega_n$ with the weights
$$ p(\omega_1, \dots, \omega_n) = p_1(\omega_1) \, p_2(\omega_2) \cdots p_n(\omega_n) . $$
:::

::: lean def:dp-product-space
:::

The weights of the product add up to 1, since the sum of the products is the product of the sums $\sum_{\omega_i} p_i(\omega_i) = 1$. The product of $n$ copies of the space $\{0, 1\}$ with the weights $p(1) = q$ and $p(0) = 1 - q$ is the model of $n$ independent trials, each with the success probability $q$. Section 6 counts the successes in it.

::: proposition prop:dp-product-independent (Different coordinates are independent)
In the product space, let $A_i$ be an event that depends on the coordinate $i$ only: $A_i = \{\omega : \omega_i \in E_i\}$ for a subset $E_i \subseteq \Omega_i$. Then the events $A_1, \dots, A_n$ are independent, and $\mathbb{P}(A_i) = \mathbb{P}_i(E_i)$.
:::

::: proof
Take indices $i_1 < \dots < i_m$, and put $E_i = \Omega_i$ for each other index $i$. The intersection $A_{i_1} \cap \dots \cap A_{i_m}$ is the box $E_1 \times \dots \times E_n$. The sum of the product weights over a box is the product of the sums:
$$ \sum_{\omega_1 \in E_1} \cdots \sum_{\omega_n \in E_n} p_1(\omega_1) \cdots p_n(\omega_n) = \prod_{i=1}^{n} \mathbb{P}_i(E_i) . $$
The factors with $E_i = \Omega_i$ equal 1. For $m = 1$ this gives $\mathbb{P}(A_i) = \mathbb{P}_i(E_i)$, and in general it gives the product formula of @def:independent-events.
:::

::: lean prop:dp-product-independent
:::

The two dice of @fig:sample-space-dice are the product of two uniform spaces on $\{1, \dots, 6\}$. So every event about the red die is independent of every event about the blue die.

::: example ex:dp-series (A chain of parts)
A machine works when all of its 4 parts work. Each part works with the probability $0.95$, independently of the others. Then the machine works with the probability $0.95^4 \approx 0.815$. A spare copy of each part, used in parallel, fails only when both copies fail, with the probability $0.05^2 = 0.0025$. The machine with spares works with the probability $0.9975^4 \approx 0.990$.
:::

::: check chk:dp-independence
1. One card is drawn from a deck of 52. Are the events "a heart" and "an ace" independent?
2. Show that an event $A$ with $\mathbb{P}(A) = 0$ is independent of every event.
3. Two disjoint events $A$ and $B$ have positive probabilities. Can they be independent?
:::
