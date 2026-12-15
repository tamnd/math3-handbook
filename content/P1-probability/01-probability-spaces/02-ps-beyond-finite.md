---
title: Why finite is not enough
---

Three experiments show where the finite model stops. Each one is simple to describe, and each one asks for a new rule.

## Toss until the first head

Toss a fair coin until the first head comes. The outcome is the number $n$ of the toss with the first head, so $\Omega = \{1, 2, 3, \ldots\}$. The first head comes at toss $n$ when the first $n - 1$ tosses show tails and toss $n$ shows a head. In the finite model of $n$ tosses, this outcome is the word $T \cdots T H$ with $n - 1$ letters $T$, and it has probability $2^{-n}$. So we want
$$ \mathbb{P}(\{n\}) = 2^{-n} \quad \text{for } n = 1, 2, 3, \ldots $$
These numbers add up to 1, by the geometric series of the calculus course: $\frac12 + \frac14 + \frac18 + \cdots = 1$.

Now ask: what is the chance that the first head comes at an even toss? The event is $E = \{2, 4, 6, \ldots\}$, an infinite union of the disjoint events $\{2\}, \{4\}, \{6\}, \ldots$. The natural answer is the sum
$$ \mathbb{P}(E) = \frac14 + \frac{1}{16} + \frac{1}{64} + \cdots = \frac{1/4}{1 - 1/4} = \frac13 . $$
The rule "the probability of a disjoint union is the sum" for two sets gives it for finitely many sets, by induction. It says nothing about infinitely many sets. So the model needs the rule for countably many disjoint events as an axiom. This is the axiom of countable additivity in @sec:ps-axioms.

## Infinitely many tosses

Toss a fair coin infinitely often. An outcome is an infinite sequence of letters, such as $HTTHHTH\ldots$, so $\Omega = \{H, T\}^{\mathbb{N}}$. @fig:ps-coin-tree draws $\Omega$ as an infinite binary tree: each toss splits each branch in two, and an outcome is a path that goes down forever.

::: figure fig:ps-coin-tree {fig=p1-coin-tree-infinite width=0.85}
The first four tosses of an infinite sequence of coin tosses as a binary tree. Each level is one toss, and each branch splits into $H$ and $T$. The path $TTHT$ is drawn in the accent. Each of the 16 paths of length 4 has probability $\frac{1}{16}$, and an infinite path lies inside paths of all lengths.
:::

This $\Omega$ is uncountable. The proof is the diagonal argument that shows that $\mathbb{R}$ is uncountable (@thm:reals-uncountable). Suppose that $\omega^{(1)}, \omega^{(2)}, \ldots$ is a list of sequences. Build the sequence $\eta$ whose $k$-th letter is the other letter than the $k$-th letter of $\omega^{(k)}$. Then $\eta$ differs from each $\omega^{(k)}$ in place $k$, so $\eta$ is not in the list.

What is the chance of one given outcome $\omega$? The outcome $\omega$ lies in the event "the first $n$ tosses agree with $\omega$", which has probability $2^{-n}$. So $\mathbb{P}(\{\omega\}) \le 2^{-n}$ for each $n$, and therefore $\mathbb{P}(\{\omega\}) = 0$. Every outcome has the probability 0, and yet some outcome occurs. So the probability of an event cannot be the sum of the probabilities of its outcomes. The finite recipe, which adds up weights, fails here completely.

## A dart on a square

Throw a dart at the unit square $\Omega = [0, 1] \times [0, 1]$, so that no region is preferred. A fair model says that the chance of a region $D$ is its area. In @fig:ps-dart the region is a disc of radius $0.3$, with the area $\pi \cdot 0.09 \approx 0.28$. Of the 400 simulated darts in the figure, 105 land in it, a fraction of about $0.26$.

::: figure fig:ps-dart {fig=p1-dart-board width=0.9}
A point uniform in the unit square. (a) 400 random darts; the probability of the disc $D$ is its area, about $0.28$, and about that fraction of the darts lands in $D$. (b) A single point $\omega$ lies in a small square of side $\varepsilon$, so its probability is at most $\varepsilon^2$ for each $\varepsilon > 0$, and it is 0.
:::

Again each single point has the probability 0: a point $\omega$ lies in a small square of side $\varepsilon$, whose area is $\varepsilon^2$, and $\varepsilon$ can be as small as we like. But the area of a disc is positive. The probability lives on regions, not on points.

## What the examples teach

The three examples give three lessons.

1. We need additivity for countably many disjoint events, not only for two.
2. On an uncountable $\Omega$, the probability of an event is not a sum over its outcomes. It must be a function on sets, given directly.
3. A function such as "area" works well on discs, rectangles and the sets that we build from them. @sec:ps-vitali shows that such a function cannot work on all subsets, even for length on $[0, 1)$.

So the model gives probabilities to a family of subsets of $\Omega$, and this family must be closed under the operations that we use: complements and countable unions. The next section makes this precise.

::: example ex:ps-never-head (The chance of no head at all)
In the infinite tosses, let $N$ be the event "no toss shows a head". It lies inside the event "the first $n$ tosses are tails", which has probability $2^{-n}$. So $\mathbb{P}(N) \le 2^{-n}$ for each $n$, and $\mathbb{P}(N) = 0$. The event $N$ is not empty: the sequence $TTT\ldots$ lies in it. So an event of probability 0 can occur in principle.
:::

::: pitfall pit:ps-zero-impossible (Probability 0 is not impossible)
In a finite model with positive weights, $\mathbb{P}(A) = 0$ means $A = \varnothing$. In the dart model, each point has the probability 0, and the dart still hits some point. So "probability 0" and "impossible" are different things once $\Omega$ is infinite. In the same way, probability 1 does not mean "sure": we say "almost sure".
:::

::: check chk:ps-beyond-finite
1. With the weights $2^{-n}$, what is the probability that the first head comes after toss 3?
2. Why can we not define $\mathbb{P}(A)$ as $\sum_{\omega \in A} \mathbb{P}(\{\omega\})$ in the dart model?
3. In the dart model, what is the probability that the dart lands on the diagonal $\{(x, x) : 0 \le x \le 1\}$? Give a reason with small rectangles.
:::
