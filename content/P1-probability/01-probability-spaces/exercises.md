---
title: Exercises
---

::: exercise exr:ps-axioms-compute {level=1}
Let $A$ and $B$ be events with $\mathbb{P}(A) = 0.5$, $\mathbb{P}(B) = 0.4$ and $\mathbb{P}(A \cap B) = 0.1$. Use @thm:probability-properties to find

1. $\mathbb{P}(A \cup B)$;
2. $\mathbb{P}(A^c \cap B^c)$, the probability that neither event occurs;
3. $\mathbb{P}(A \setminus B)$;
4. the probability that exactly one of $A$ and $B$ occurs.
:::

::: exercise exr:ps-sigma-check {level=1}
Let $\Omega = \{1, 2, 3, 4\}$. Which of these families are σ-algebras on $\Omega$? For each family that is not, name a rule of @def:sigma-algebra that fails.

1. $\{\varnothing, \{1, 2\}, \{3, 4\}, \Omega\}$.
2. $\{\varnothing, \{1\}, \{2, 3, 4\}, \{1, 2\}, \Omega\}$.
3. $\{\varnothing, \{1\}, \{2\}, \{1, 2\}, \{3, 4\}, \{1, 3, 4\}, \{2, 3, 4\}, \Omega\}$.
4. $\{\{1\}, \{2, 3, 4\}, \Omega\}$.
:::

::: exercise exr:ps-impossible-values {level=1}
Show that no probability space has events $A$ and $B$ with the given values.

1. $\mathbb{P}(A) = 0.6$, $\mathbb{P}(B) = 0.7$ and $\mathbb{P}(A \cap B) = 0.2$.
2. $\mathbb{P}(A) = 0.3$ and $\mathbb{P}(A \cap B) = 0.4$.
3. $\mathbb{P}(A) = 0.5$, $\mathbb{P}(B) = 0.2$ and $\mathbb{P}(A \cup B) = 0.4$.
:::

::: exercise exr:ps-dice-events {level=1}
Roll a red and a blue die, with the 36 outcomes of @fig:ps-sample-space equally likely. Write each event as a set, or count its outcomes, and find its probability.

1. The larger of the two numbers is 4.
2. The product of the two numbers is even.
3. The sum is at least 10.
4. The two numbers differ by exactly 1.
:::

::: exercise exr:ps-discrete-weights {level=1}
On $\Omega = \{1, 2, 3, \ldots\}$ let $p(n) = c \cdot 4^{-n}$.

1. Find the constant $c$ that makes $p$ a weight function.
2. Find the probability that the outcome is odd.
3. Find the probability that the outcome is at least 3.
:::

::: exercise exr:ps-union-bound-use {level=2}
A test suite has 20 tests. Each test gives a false alarm with probability $0.002$, and the tests may depend on each other in any way.

1. Give an upper bound for the probability of at least one false alarm.
2. Prove that for all events $A_1, \ldots, A_n$,
$$ \mathbb{P}(A_1 \cap \cdots \cap A_n) \ge 1 - \sum_{k=1}^{n} \mathbb{P}(A_k^c) . $$
3. Use part 2 to give a lower bound for the probability that all 20 tests pass.
:::

::: exercise exr:ps-first-head-even {level=2}
A coin shows a head with probability $p \in (0, 1)$ at each toss, and the tosses are independent, so the first head comes at toss $n$ with probability $(1 - p)^{n-1} p$.

1. Show that the first head comes at an even toss with probability $\frac{1 - p}{2 - p}$.
2. Check that this gives $\frac13$ for a fair coin, and that it is less than $\frac12$ for each $p$. Explain the second fact in words.
3. Find the probability that the first head comes at a toss divisible by 3.
:::

::: exercise exr:ps-two-sided-bound {level=2}
Let $A$, $B$ and $C$ be events. Put $S_1 = \mathbb{P}(A) + \mathbb{P}(B) + \mathbb{P}(C)$ and $S_2 = \mathbb{P}(A \cap B) + \mathbb{P}(A \cap C) + \mathbb{P}(B \cap C)$. Prove that
$$ S_1 - S_2 \le \mathbb{P}(A \cup B \cup C) \le S_1 . $$
You may use the formula for three events of @sec:ps-rules. When are the two bounds close?
:::

::: exercise exr:ps-uniform-events {level=2}
A point $x$ is uniform in $[0, 1]$. Find the probability of each event.

1. $x^2 < \frac12$.
2. The first two decimal digits of $x$ are equal.
3. $\sin(\pi x) > \frac12$.
4. $x$ lies in one of the intervals $[\frac{1}{2k + 1}, \frac{1}{2k}]$ for $k = 1, 2, 3, \ldots$. Use that $1 - \frac12 + \frac13 - \frac14 + \cdots = \ln 2$.
:::

::: exercise exr:ps-inclusion-exclusion-three {level=2}
1. Prove the formula for $\mathbb{P}(A \cup B \cup C)$ of @sec:ps-rules from part 4 of @thm:probability-properties.
2. Choose a number uniformly from $\{1, 2, \ldots, 1000\}$. Find the probability that it is divisible by 2, by 3 or by 5.
:::

::: exercise exr:ps-lean-union-bound {level=2 lean=true}
In Mathlib a probability space is a type `Ω` with a `MeasurableSpace` and a measure `P` with `IsProbabilityMeasure P`. The union bound for a sequence of sets is the theorem `MeasureTheory.measure_iUnion_le`. Complete the proof.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (A : ℕ → Set Ω) : P (⋃ n, A n) ≤ ∑' n, P (A n) := by
  sorry
```

Here `⋃ n, A n` is the union of the sequence, and `∑' n` is the sum of a series. Compare the statement with @thm:union-bound. Which hypothesis of the theorem does the Lean statement not need?
:::

::: lean exr:ps-lean-union-bound
:::

::: exercise exr:ps-buffon-simulation {level=2 compute=true}
Use the Go package `examples/P1/buffon` of @sec:ps-uniform-interval, or write your own program after @alg:buffon.

1. From the table of @sec:ps-uniform-interval, compute the error of each estimate of $\pi$. Does the error shrink by a factor of 10 when $n$ grows by a factor of 10?
2. Run the simulation with $\ell = d = 1$ for $n = 10^6$ needles and several seeds. Compare the fraction of crossings with $\frac{2}{\pi}$.
3. Change the program so that $\sin\theta$ is uniform in $[0, 1]$, as in @pit:ps-uniform-which. Check that the fraction of crossings approaches $\frac{\ell}{2d}$.
:::

::: exercise exr:ps-continuity-full {level=3}
Let $\mathcal{F}$ be a σ-algebra on $\Omega$, and let $\mathbb{P} : \mathcal{F} \to [0, 1]$ satisfy $\mathbb{P}(\Omega) = 1$ and $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$ for disjoint $A$ and $B$.

1. Suppose that $\mathbb{P}(A_n) \to \mathbb{P}(A)$ for each increasing sequence of events with union $A$. Prove that $\mathbb{P}$ is countably additive.
2. Suppose instead that $\mathbb{P}(A_n) \to 0$ for each decreasing sequence of events with $\bigcap_n A_n = \varnothing$. Prove that $\mathbb{P}$ is countably additive.

Together with @thm:continuity-of-probability, this shows that countable additivity is the same as continuity.
:::

::: exercise exr:ps-generated-partition {level=3}
Let $\Omega$ be a set and let $C_1, \ldots, C_k$ be a partition of $\Omega$ into $k$ nonempty sets.

1. Prove that $\sigma(\{C_1, \ldots, C_k\})$ is the family of all unions of some of the sets $C_i$, and that it has exactly $2^k$ members.
2. Prove that each finite σ-algebra on $\Omega$ arises in this way. So the number of members of a finite σ-algebra is a power of 2.
:::

::: exercise exr:ps-countable-null {level=3}
Let $\mathbb{P}$ be the uniform probability on $[0, 1]$.

1. Let $C = \{x_1, x_2, \ldots\} \subseteq [0, 1]$ be countable and let $\varepsilon > 0$. Cover $x_k$ by an interval of length $\varepsilon 2^{-k}$, and use the union bound to show $\mathbb{P}(C) \le \varepsilon$. This proves $\mathbb{P}(C) = 0$ without the value of $\mathbb{P}$ on points.
2. Remove the open middle third $(\frac13, \frac23)$ from $[0, 1]$, then the open middle thirds of the two pieces that remain, and so on. Let $K$ be the set of the points that are never removed. Show that $K$ is a Borel set and that $\mathbb{P}(K) = 0$.
3. Show that $K$ is uncountable. So a set of probability 0 need not be countable.
:::

::: exercise exr:ps-atoms-countable {level=3}
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space in which each set $\{\omega\}$ is an event. Prove that the set of the outcomes $\omega$ with $\mathbb{P}(\{\omega\}) > 0$ is countable. Conclude that the dart model of @sec:ps-beyond-finite cannot be a discrete probability space for any choice of weights.
:::

::: exercise exr:ps-buffon {level=4 source=buffon1777}
This is the problem of Buffon, from 1777. Parallel lines lie at the distance $d$ apart, and a needle of length $\ell \le d$ falls at random, in the model of @sec:ps-uniform-interval.

1. Explain why the needle crosses a line if and only if $x \le \frac{\ell}{2} \sin\theta$, where $x$ is the distance from the centre to the nearest line and $\theta$ is the acute angle with the lines. Why does $\ell \le d$ ensure that the needle crosses at most one line, except with probability 0?
2. Prove that the crossing probability is $\frac{2\ell}{\pi d}$.
3. In $n$ throws there are $h$ crossings. Explain how $h$ gives an estimate of $\pi$, and what goes wrong when $h = 0$.
4. Now let $\ell > d$. Find the crossing probability. Check that your answer tends to 1 as $\ell / d \to \infty$.
:::

## Talk about it

- Explain to a friend why each single dart position has probability 0, while the dart lands somewhere. Use @fig:ps-dart.
- Discuss with a partner: is "probability 0" the same as "impossible"? Find an example from daily life where the answer matters.
- The axioms of Kolmogorov say nothing about what probability means. Is a probability a frequency, a degree of belief, or something else? Collect arguments for each view.
- Many people say "pick a random whole number". Explain to a group why this has no meaning without more information, with the argument of @sec:ps-discrete.
- Small project: drop a stick on a floor with parallel lines, such as floorboards, 100 times. Count the crossings, compute your estimate of $\pi$, and show your data and the formula to others.
