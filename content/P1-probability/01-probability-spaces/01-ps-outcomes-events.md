---
title: Experiments, outcomes and events
---

A random experiment is an action whose result we cannot predict: a roll of dice, a toss of a coin, a draw from a deck of cards, the time until a bus comes. Before we can speak of chances, we must say what the possible results are. Take the red and the blue die of the opening. A result is a pair $(i, j)$, where $i$ is the number on the red die and $j$ the number on the blue die. There are 36 such pairs, and @fig:ps-sample-space shows them as a grid.

::: definition def:ps-sample-space (Sample space)
The **sample space** of a random experiment is the set $\Omega$ of all its possible results. An element $\omega$ of $\Omega$ is an **outcome**.
:::

::: lean def:ps-sample-space
:::

For the two dice, $\Omega = \{1, \ldots, 6\} \times \{1, \ldots, 6\}$, the [[cartesian-product]] of two copies of $\{1, \ldots, 6\}$. Each run of the experiment gives exactly one outcome. Two different outcomes cannot both occur in one run.

::: example ex:ps-sample-spaces (Sample spaces)
1. One toss of a coin: $\Omega = \{H, T\}$, with $H$ for heads and $T$ for tails.
2. Three tosses of a coin: $\Omega = \{H, T\}^3$, the set of the 8 words of length 3 in the letters $H$ and $T$, such as $HTT$.
3. Toss a coin until the first head: $\Omega = \{1, 2, 3, \ldots\}$, where the outcome $n$ means that the first head comes at toss $n$.
4. The waiting time for a bus, in minutes: $\Omega = [0, \infty)$.
:::

The choice of $\Omega$ is part of the model, and one experiment can have several models. For the two dice we could record only the sum, with $\Omega' = \{2, 3, \ldots, 12\}$. This set is smaller, but its outcomes are not equally likely: the sum 2 comes from one pair, the sum 7 from six pairs. A good sample space records enough detail to answer the questions we ask, and it is often easier when the outcomes are equally likely.

A non-example: for one die, the set $\{1, 2, 3, 4, 5, 6, \text{even}\}$ is not a sample space. A roll that shows 4 would give two results of the list at once, 4 and "even". The outcomes of a sample space must exclude each other.

## Events as sets

A question about the experiment is a statement that is true for some outcomes and false for the others. "The sum is 7" is true for $(1, 6)$ and false for $(2, 2)$. So a statement picks out the set of the outcomes where it is true:
$$ A = \{(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)\} . $$
We call such a set an event, and we say that the event $A$ occurs when the outcome of the experiment lies in $A$. @sec:ps-axioms makes the word precise. In the grid of @fig:ps-sample-space the event $A$ is the shaded diagonal, and the event $B$ "the red die shows 6" is the framed column.

The words of logic become operations on sets, as in the course on proofs. The table lists them.

| In words | As sets |
| --- | --- |
| $A$ or $B$ occurs | the [[union]] $A \cup B$ |
| $A$ and $B$ occur | the [[intersection]] $A \cap B$ |
| $A$ does not occur | the [[complement]] $A^c = \Omega \setminus A$ |
| $A$ and $B$ cannot occur together | $A \cap B = \varnothing$, the events are [[disjoint]] |
| when $A$ occurs, $B$ occurs | $A \subseteq B$ |
| some outcome occurs | $\Omega$, the sure event |
| no outcome occurs | $\varnothing$, the impossible event |

For the two dice, $A \cap B = \{(6, 1)\}$: the sum is 7 and the red die shows 6 only for the pair $(6, 1)$. The event $A^c$ "the sum is not 7" has $36 - 6 = 30$ outcomes. The event $A \cup B$ has $6 + 6 - 1 = 11$ outcomes, because the pair $(6, 1)$ lies in both sets.

## The finite model

In the discrete mathematics course a finite probability space is a finite set $\Omega$ with a weight $p(\omega) \ge 0$ for each outcome, such that the weights add up to 1. The probability of a set $A \subseteq \Omega$ is
$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
When all $n$ outcomes have the same weight $\frac1n$, this is $\mathbb{P}(A) = |A| / n$, the number of good outcomes over the number of all outcomes. For the two dice, $\mathbb{P}(A) = \frac{6}{36} = \frac16$, $\mathbb{P}(B) = \frac16$ and $\mathbb{P}(A \cap B) = \frac{1}{36}$.

In the finite model every subset of $\Omega$ is an event and has a probability. Two rules hold. First, $\mathbb{P}(\Omega) = 1$. Second, if $A$ and $B$ are disjoint, then $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$, because the sum over $A \cup B$ splits into the sum over $A$ and the sum over $B$. The next section shows that these two rules are not enough when $\Omega$ is infinite.

::: example ex:ps-dice-worked (Events of two dice)
Let $C$ be the event "the larger of the two numbers is at most 3". Then $C = \{1, 2, 3\} \times \{1, 2, 3\}$ has 9 outcomes, and $\mathbb{P}(C) = \frac{9}{36} = \frac14$. The event "the larger number is exactly 3" is $C \setminus D$ with $D = \{1, 2\} \times \{1, 2\}$. Since $D \subseteq C$, it has $9 - 4 = 5$ outcomes and the probability $\frac{5}{36}$.
:::

::: pitfall pit:ps-outcome-vs-event (An outcome is not an event)
The outcome $(6, 1)$ is an element of $\Omega$. The event "the result is $(6, 1)$" is the set $\{(6, 1)\}$ with one element. We give probabilities to events, so we write $\mathbb{P}(\{(6, 1)\})$, not $\mathbb{P}((6, 1))$. The difference looks small, but on an infinite $\Omega$ it matters: there, the sets with one element are not always the right building blocks.
:::

::: check chk:ps-outcomes-events
1. Give a sample space for the experiment "draw two cards from a deck of 52, one after the other, without putting the first back". How many outcomes does it have?
2. For two dice, write the event "the two numbers differ by at least 4" as a set, and find its probability.
3. Let $A$, $B$ and $C$ be events. Write "exactly one of $A$ and $B$ occurs" and "at least two of $A$, $B$, $C$ occur" with unions, intersections and complements.
:::
