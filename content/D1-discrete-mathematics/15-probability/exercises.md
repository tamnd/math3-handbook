---
title: Exercises
---

::: exercise exr:dp-counting {level=1}
Find each probability by counting in a uniform space. Say what the outcomes are.

1. Three fair dice show three different numbers.
2. A hand of 5 cards from a deck of 52 holds exactly two aces.
3. A random word of length 6 over $\{a, b, c\}$ uses each letter twice.
4. A random permutation of $1, \dots, 10$ puts 1 before 2.
:::

::: exercise exr:dp-dice-events {level=1}
Two fair dice are rolled. Let $A$ be "the red die is even", $B$ "the sum is even" and $C$ "the sum is at least 10".

1. Find $\mathbb{P}(A)$, $\mathbb{P}(B)$, $\mathbb{P}(C)$, $\mathbb{P}(C \mid A)$ and $\mathbb{P}(A \mid C)$.
2. Which of the pairs $A, B$ and $A, C$ and $B, C$ are independent?
3. Let $D$ be "the blue die is even". Are $A$, $B$ and $D$ pairwise independent? Are they independent?
:::

::: exercise exr:dp-expectation-small {level=1}
1. A fair coin is tossed until it shows heads or until it has been tossed 3 times. Find the distribution and the mean of the number of tosses.
2. Let $M$ be the larger of the two numbers on two fair dice. Find $\mathbb{P}(M \le k)$ for $k = 1, \dots, 6$, then $\mathbb{E}[M]$ by @prop:dp-tail-sum.
3. Find the variance of the sum of two fair dice.
:::

::: exercise exr:dp-binomial-small {level=1}
A multiple choice test has 10 questions, each with 4 answers of which one is correct. A student guesses each answer at random.

1. Find the probability of at least 8 correct answers.
2. Find the mean and the variance of the number of correct answers.
3. Use Chebyshev's inequality to bound the probability of at least 8 correct answers, and compare with part 1.
:::

::: exercise exr:dp-bayes-tests {level=2}
In @ex:dp-test, a person with a positive result takes the test a second time, and the two results are independent given the state of health.

1. Find the probability that the person is ill, given two positive results.
2. Show that the probability of illness after the first positive result is the right "prior" for the second test: Bayes's rule with $\mathbb{P}(I \mid T) \approx 0.161$ in place of $0.01$ gives the answer of part 1.
3. How many positive results in a row are needed before the probability of illness passes $0.99$?
:::

::: exercise exr:dp-monty-random {level=2}
Change the Monty Hall game: the host does not know where the car is. He opens one of the two doors that you did not choose at random, with the probability $1/2$ each. Given that he opens a door with a goat, find the probability that switching wins. Explain the difference from @fig:monty-hall.
:::

::: exercise exr:dp-fixed-points {level=2}
A permutation $\sigma$ of $\{1, \dots, n\}$ is chosen uniformly at random. A fixed point is an $i$ with $\sigma(i) = i$.

1. Prove that the expected number of fixed points is 1 for every $n \ge 1$.
2. Prove that its variance is 1 for $n \ge 2$. (Hint: write the square of a sum of indicators as a double sum.)
3. Use Chebyshev's inequality to show that the probability of at least 4 fixed points is at most $1/9$.
4. By @prop:ie-derangement-limit, the probability of no fixed point tends to $1/e \approx 0.368$. Is this consistent with parts 1 and 2?
:::

::: exercise exr:dp-chebyshev-dice {level=2}
Let $S$ be the sum of 100 fair dice.

1. Find $\mathbb{E}[S]$ and $\operatorname{Var}(S)$.
2. Use Chebyshev's inequality to bound $\mathbb{P}(\lvert S - 350 \rvert \ge 50)$.
3. Show that for $n$ dice, the probability that the mean $S/n$ differs from $7/2$ by at least $\varepsilon$ is at most $35/(12 n \varepsilon^2)$.
:::

::: exercise exr:dp-simulate {level=2 compute=true}
Use `examples/D1/simulate`, or write your own program with a seeded generator.

1. Estimate the probability of a shared birthday for $n = 10, 20, 23, 30, 40, 50$ people with $T = 100\,000$ runs each, and compare with @eq:dp-birthday.
2. Estimate $\mathbb{E}[T]$ for the coupon collector with $n = 10, 50, 100$, and compare with $n H_n$.
3. By @eq:dp-simulation-error, how large an error do you expect in part 1? Do your estimates agree?
:::

::: exercise exr:dp-lean-linearity {level=2 lean=true}
Model a finite probability space in Lean as a type `Ω` with `[Fintype Ω]` and a weight function `p : Ω → ℚ`, and define

```lean
def expect {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (X : Ω → ℚ) : ℚ := ∑ ω, p ω * X ω
```

1. Prove `expect p (X + Y) = expect p X + expect p Y`. (Use `Finset.sum_add_distrib` and `mul_add`.)
2. Prove `expect p (fun ω => c * X ω) = c * expect p X`. (Use `Finset.mul_sum`.)
3. For `A : Finset Ω`, prove that the expectation of the indicator `fun ω => if ω ∈ A then 1 else 0` is `∑ ω ∈ A, p ω`.
4. Which of the three proofs uses the conditions $p \ge 0$ and $\sum p = 1$?
:::

::: lean exr:dp-lean-linearity
:::

::: exercise exr:dp-coupon-tail {level=3}
In the coupon collector with $n$ kinds, let $t = \lceil n \ln n + c n \rceil$ for a number $c > 0$.

1. Show that the probability that kind $i$ is missing after $t$ boxes is $(1 - 1/n)^t \le e^{-t/n}$.
2. Use the union bound to show that the probability that some kind is missing after $t$ boxes is at most $e^{-c}$.
3. For $n = 100$, how many boxes make the probability of a missing kind at most $0.01$? Compare with $\mathbb{E}[T] = 100 H_{100} \approx 519$.
:::

::: exercise exr:dp-cut-greedy {level=3}
1. Start with any set $S$ of vertices of a graph $G$. While some vertex has more neighbours on its own side than on the other side, move it to the other side. Prove that this process stops, and that it ends with a cut that contains at least half of the edges.
2. Deduce that every graph has a bipartite subgraph with at least half of its edges.
3. Prove that $K_{2k}$ has a cut with $k^2$ edges, and that $k^2 / \binom{2k}{2} \to 1/2$. So the constant $1/2$ in @prop:large-cut cannot be improved.
:::

::: exercise exr:dp-independent-order {level=3}
Let $G$ be a graph on $n$ vertices with degrees $d(v)$. Order the vertices uniformly at random, and let $I$ be the set of the vertices that come before all of their neighbours.

1. Prove that $I$ is an independent set.
2. Prove that $\mathbb{P}(v \in I) = 1/(d(v) + 1)$, and deduce that $G$ has an independent set with at least $\sum_v 1/(d(v) + 1)$ vertices.
3. Deduce that a graph with $n$ vertices and average degree $d$ has an independent set with at least $n/(d + 1)$ vertices. (Use that $\sum_v 1/(d(v) + 1) \ge n^2 / \sum_v (d(v) + 1)$, an inequality of Cauchy and Schwarz.)
:::

::: exercise exr:dp-quicksort {level=4}
Randomized quicksort sorts $n$ different numbers $z_1 < z_2 < \dots < z_n$, given in any order. It picks a pivot uniformly at random from its list, compares the pivot with each other element, and sorts the smaller and the larger elements in the same way, with fresh random pivots. Let $C$ be the number of comparisons.

1. Explain why $z_i$ and $z_j$, with $i < j$, are compared at most once, and why they are compared exactly when the first pivot from $\{z_i, z_{i+1}, \dots, z_j\}$ is $z_i$ or $z_j$.
2. Deduce that $z_i$ and $z_j$ are compared with the probability $2/(j - i + 1)$.
3. Prove that $\mathbb{E}[C] = 2(n + 1) H_n - 4n$, and check it for $n = 2$ and $n = 3$.
4. Deduce that $\mathbb{E}[C] = 2n \ln n + O(n)$, with the bounds for $H_n$ of Chapter 16, and compare with the simulation `QuickCompares` in `examples/D1/simulate`.
:::

## Talk about it

- A test with 95 percent accuracy can give a positive result that means illness only one time in six (@ex:dp-test). Discuss how a doctor should explain such a result to a patient, and what extra information the patient needs.
- The probabilistic method proves that good graphs exist but does not show one. Discuss whether a proof of existence without a construction is satisfying, with @prop:dp-random-graph as an example.
- A simulation gives a number with an error, and a formula gives an exact number. Discuss when each is more useful, with the birthday problem and the coupon collector as examples.
