---
title: Solutions
---

## Check yourself

::: answer chk:dp-spaces
1. The numbers agree in 6 of the 36 outcomes, so they differ with the probability $30/36 = 5/6$. The sums 2, 3 and 4 come from $1 + 2 + 3 = 6$ outcomes, with the probability $1/6$.
2. $p(c) = 1 - 1/2 - 1/3 = 1/6$, and $\mathbb{P}(\{a, c\}) = 1/2 + 1/6 = 2/3$.
3. By part 5 of @prop:dp-rules, $\mathbb{P}(A \cap B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cup B) \ge 0.6 + 0.7 - 1 = 0.3$.
:::

::: answer chk:dp-conditional
1. The sum 8 comes from the 5 outcomes $(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$, so the answer is $1/5$.
2. $\mathbb{P}(\text{red}_1 \mid \text{red}_2) = (6/20) / (3/5) = 1/2$.
3. $\mathbb{P}(I \mid T) = 0.095 / (0.095 + 0.045) \approx 0.679$.
:::

::: answer chk:dp-independence
1. Yes: $\mathbb{P}(\text{heart}) = 1/4$, $\mathbb{P}(\text{ace}) = 1/13$, and the ace of hearts has the probability $1/52 = \frac{1}{4} \cdot \frac{1}{13}$.
2. $0 \le \mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0$, so $\mathbb{P}(A \cap B) = 0 = \mathbb{P}(A) \, \mathbb{P}(B)$.
3. No. $\mathbb{P}(A \cap B) = 0$, but $\mathbb{P}(A) \, \mathbb{P}(B) > 0$.
:::

::: answer chk:dp-expectation
1. $0 \cdot \frac14 + 1 \cdot \frac12 + 2 \cdot \frac14 = 1$.
2. By linearity, $10 \cdot \frac16 = \frac53$.
3. $\mathbb{E}[X^2] = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6 \approx 15.17$, and $\mathbb{E}[X]^2 = 49/4 = 12.25$. They differ; the difference is the variance.
:::

::: answer chk:dp-variance
1. $100 \cdot \frac12 \cdot \frac12 = 25$.
2. $\mathbb{P}(X \ge 10) \le 2/10 = 1/5$.
3. We need $1/(4T \cdot 0.005^2) \le 0.05$, so $T \ge 200\,000$.
:::

::: answer chk:dp-trials
1. $\binom{6}{3}/2^6 = 20/64 = 5/16$, and $1 - 2^{-6} = 63/64$.
2. We need $\binom{n}{2} \ge 365$, so $n(n - 1) \ge 730$. Since $27 \cdot 26 = 702$ and $28 \cdot 27 = 756$, the answer is $n = 28$.
3. $4 H_4 = 4 \cdot \frac{25}{12} = \frac{25}{3} \approx 8.33$.
:::

::: answer chk:dp-method
1. $K_4$ has 6 edges, so some cut has at least 3. The set $S$ of two vertices gives a cut with 4 edges.
2. $\binom{4}{4} \, 2^{1 - 6} = 1/32$.
3. If all values were at most 2, the mean would be at most 2 by @def:expectation-finite.
:::

## Exercises

::: solution exr:dp-counting
1. The outcomes are the $6^3 = 216$ triples. Three different numbers occur in $6 \cdot 5 \cdot 4 = 120$ of them, so the probability is $5/9$.
2. The outcomes are the $\binom{52}{5}$ hands. Choose 2 of the 4 aces and 3 of the 48 other cards: $\binom{4}{2} \binom{48}{3} / \binom{52}{5} = 103\,776 / 2\,598\,960 \approx 0.040$.
3. The outcomes are the $3^6 = 729$ words. By @thm:multinomial-count, $6!/(2!\,2!\,2!) = 90$ words use each letter twice, so the probability is $90/729 = 10/81$.
4. Swapping the values 1 and 2 is a bijection between the permutations with 1 before 2 and those with 2 before 1. So the probability is $1/2$.
:::

::: solution exr:dp-dice-events
1. $\mathbb{P}(A) = \mathbb{P}(B) = 1/2$. The sums 10, 11, 12 come from $3 + 2 + 1 = 6$ outcomes, so $\mathbb{P}(C) = 1/6$. The event $A \cap C$ is $\{(4, 6), (6, 4), (6, 5), (6, 6)\}$, so $\mathbb{P}(C \mid A) = (4/36)/(1/2) = 2/9$ and $\mathbb{P}(A \mid C) = 4/6 = 2/3$.
2. $A \cap B$ is "both dice even", with $9/36 = 1/4 = \mathbb{P}(A) \, \mathbb{P}(B)$: independent. $\mathbb{P}(A \cap C) = 4/36$, but the product is $3/36$: not independent. $B \cap C$ is "the sum is 10 or 12", with the probability $4/36$, against the product $3/36$: not independent.
3. Each of $A \cap B$, $A \cap D$ and $B \cap D$ is "both dice even", with the probability $1/4$, so the three events are pairwise independent. $A \cap B \cap D$ is also "both dice even", with $1/4 \ne 1/8$, so they are not independent.
:::

::: solution exr:dp-expectation-small
1. The number $N$ of tosses has $\mathbb{P}(N = 1) = 1/2$, $\mathbb{P}(N = 2) = 1/4$ and $\mathbb{P}(N = 3) = 1/4$, since the third toss happens after two tails whatever it shows. So $\mathbb{E}[N] = 1/2 + 2/4 + 3/4 = 7/4$.
2. $M \le k$ when both dice show at most $k$, so $\mathbb{P}(M \le k) = k^2/36$. By @prop:dp-tail-sum, $\mathbb{E}[M] = \sum_{k=0}^{5} (1 - k^2/36) = 6 - 55/36 = 161/36 \approx 4.47$.
3. The two dice are independent, each with the variance $35/12$, so the sum has the variance $35/6$ by @prop:dp-variance-rules.
:::

::: solution exr:dp-binomial-small
1. The number $X$ of correct answers is binomial with $n = 10$ and $q = 1/4$. So $\mathbb{P}(X \ge 8) = \bigl(\binom{10}{8} 3^2 + \binom{10}{9} 3 + 1\bigr)/4^{10} = 436/1\,048\,576 \approx 0.00042$.
2. The mean is $10/4 = 2.5$ and the variance is $10 \cdot \frac14 \cdot \frac34 = 1.875$.
3. $X \ge 8$ implies $\lvert X - 2.5 \rvert \ge 5.5$, so Chebyshev gives $\mathbb{P}(X \ge 8) \le 1.875/5.5^2 \approx 0.062$. The bound is true, but about 150 times too large.
:::

::: solution exr:dp-bayes-tests
1. Given the state of health, the two results are independent, so $\mathbb{P}(TT \mid I) = 0.95^2$ and $\mathbb{P}(TT \mid I^c) = 0.05^2$. By @thm:bayes-finite, $\mathbb{P}(I \mid TT) = 0.009025/(0.009025 + 0.002475) \approx 0.785$.
2. With the prior $0.161$, Bayes's rule gives $0.95 \cdot 0.161 / (0.95 \cdot 0.161 + 0.05 \cdot 0.839) \approx 0.785$ again.
3. Divide Bayes's rule for $I$ by Bayes's rule for $I^c$. The odds $\mathbb{P}(I \mid \cdot)/\mathbb{P}(I^c \mid \cdot)$ start at $1/99$, and each positive result multiplies them by $0.95/0.05 = 19$. The probability passes $0.99$ when the odds pass 99, so when $19^k > 9801$. Since $19^3 = 6859$ and $19^4 = 130\,321$, four positive results are needed.
:::

::: solution exr:dp-monty-random
Say that you choose door 1. Each of the six pairs (place of the car, door opened) with the opened door 2 or 3 has the probability $\frac13 \cdot \frac12 = \frac16$. The host shows a goat in four of them: the car behind door 1 (two cases), behind door 2 with door 3 opened, and behind door 3 with door 2 opened. Switching wins in the last two. So the answer is $(2/6)/(4/6) = 1/2$. In @fig:monty-hall the host never opens the door with the car, so his choice carries information. Here the host might have shown the car. The goat behind his door rules out the two cases in which he would have, and in both of them the car was not behind your door.
:::

::: solution exr:dp-fixed-points
1. Let $A_i$ be the event $\sigma(i) = i$. There are $(n - 1)!$ permutations that fix $i$, so $\mathbb{P}(A_i) = 1/n$. By @eq:dp-count-mean the mean is $n \cdot \frac1n = 1$.
2. Let $X = \sum_i \chi_{A_i}$. Then $X^2 = \sum_i \chi_{A_i} + \sum_{i \ne j} \chi_{A_i \cap A_j}$, since $\chi_{A_i}^2 = \chi_{A_i}$. For $i \ne j$ there are $(n - 2)!$ permutations that fix $i$ and $j$, so $\mathbb{E}[X^2] = 1 + n(n - 1) \cdot \frac{(n-2)!}{n!} = 2$. By @prop:dp-variance-rules, $\operatorname{Var}(X) = 2 - 1 = 1$.
3. $X \ge 4$ implies $\lvert X - 1 \rvert \ge 3$, which has the probability at most $1/3^2 = 1/9$ by @thm:chebyshev-finite.
4. Yes. A random variable with the mean 1 and the variance 1 can be 0 with a probability near $0.37$; the values of $X$ at least 2 balance the zeros.
:::

::: solution exr:dp-chebyshev-dice
1. By linearity $\mathbb{E}[S] = 100 \cdot \frac72 = 350$. The dice are independent, so $\operatorname{Var}(S) = 100 \cdot \frac{35}{12} \approx 291.7$.
2. $\mathbb{P}(\lvert S - 350 \rvert \ge 50) \le 291.7/2500 \approx 0.117$.
3. $S/n$ has the mean $7/2$ and the variance $\frac{1}{n^2} \cdot n \cdot \frac{35}{12} = \frac{35}{12 n}$ by @prop:dp-variance-rules. Apply @thm:chebyshev-finite with $t = \varepsilon$.
:::

::: solution exr:dp-simulate
A run with the seed 1 gave the following numbers; yours will differ a little.

1. For $n = 10, 20, 23, 30, 40, 50$ the estimates were $0.1168$, $0.4117$, $0.5078$, $0.7058$, $0.8909$ and $0.9700$. The exact values from @eq:dp-birthday are $0.1169$, $0.4114$, $0.5073$, $0.7063$, $0.8912$ and $0.9704$.
2. With 10000 runs each, the means were $29.37$, $224.61$ and $518.04$, against $n H_n = 29.29$, $224.96$ and $518.74$.
3. The estimate has the variance $p(1 - p)/T \le 1/(4T)$, so its standard deviation is at most $0.0016$ for $T = 100\,000$. Chebyshev's inequality says that an error of $0.007$ or more has the probability at most $0.052$. All the errors in part 1 are below $0.001$.
:::

::: solution exr:dp-lean-linearity
1. Unfold the definition, distribute the product over the sum and split the sum:

```lean
theorem expect_add {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (X Y : Ω → ℚ) :
    expect p (X + Y) = expect p X + expect p Y := by
  simp [expect, mul_add, Finset.sum_add_distrib]
```

2. Take the constant out of the sum with `Finset.mul_sum` and compare the terms:

```lean
theorem expect_smul {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (c : ℚ) (X : Ω → ℚ) :
    expect p (fun ω => c * X ω) = c * expect p X := by
  unfold expect
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro ω _
  ring
```

3. The term $p(\omega) \cdot 1$ survives on $A$ and the term $p(\omega) \cdot 0$ vanishes off $A$:

```lean
theorem expect_indicator {Ω : Type} [Fintype Ω] [DecidableEq Ω] (p : Ω → ℚ) (A : Finset Ω) :
    expect p (fun ω => if ω ∈ A then 1 else 0) = ∑ ω ∈ A, p ω := by
  unfold expect
  simp only [mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_mem, Finset.univ_inter]
```

4. None of them. Linearity is a fact about finite sums, and it holds for every weight function. The conditions $p \ge 0$ and $\sum p = 1$ matter for $\mathbb{P}(\Omega) = 1$ and for inequalities such as @prop:dp-markov.
:::

::: hint exr:dp-coupon-tail
Each box misses kind $i$ with the probability $1 - 1/n$, independently, and $1 - x \le e^{-x}$. For part 2, add the $n$ bounds: $n e^{-t/n} \le n e^{-\ln n - c} = e^{-c}$. For part 3, take $c = \ln 100$, which gives $t = \lceil 200 \ln 100 \rceil = 922$ boxes, almost twice the mean.
:::

::: hint exr:dp-cut-greedy
Each move adds at least one edge to the cut, and the cut has at most $m$ edges, so the process stops. At the end each vertex has at least half of its edges in the cut. Add over all vertices: the sum counts each cut edge twice and gives $2 \lvert \text{cut} \rvert \ge \sum_v d(v)/2 = m$. For part 3, a set $S$ with $s$ vertices of $K_{2k}$ gives a cut with $s(2k - s) \le k^2$ edges.
:::

::: hint exr:dp-independent-order
If $u$ and $v$ are adjacent and both lie in $I$, each comes before the other. For part 2, among $v$ and its $d(v)$ neighbours, each is first with the same probability. Then use @eq:dp-count-mean and part 1 of @prop:dp-first-moment.
:::

::: hint exr:dp-quicksort
Until a pivot from $\{z_i, \dots, z_j\}$ is chosen, these numbers stay together in one list. If the first such pivot lies strictly between $z_i$ and $z_j$, it separates them for good. Each of the $j - i + 1$ numbers is equally likely to be this first pivot. For part 3, group the pairs by $d = j - i + 1$: there are $n - d + 1$ pairs with a given $d$, and $\sum_{d=2}^{n} (n + 1 - d) \cdot \frac{2}{d} = 2(n + 1)(H_n - 1) - 2(n - 1)$. A run of `QuickCompares` with 2000 trials for $n = 1000$ gave the mean $10\,987.0$, against $2 \cdot 1001 \cdot H_{1000} - 4000 \approx 10\,985.9$.
:::
