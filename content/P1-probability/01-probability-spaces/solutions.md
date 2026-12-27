---
title: Solutions
---

## Check yourself

::: answer chk:ps-outcomes-events
1. An outcome is an ordered pair $(c_1, c_2)$ of two different cards. There are $52 \cdot 51 = 2652$ outcomes.
2. The event is $\{(1, 5), (1, 6), (2, 6), (5, 1), (6, 1), (6, 2)\}$, with 6 outcomes, so its probability is $\frac{6}{36} = \frac16$.
3. Exactly one of $A$ and $B$: $(A \cap B^c) \cup (A^c \cap B)$. At least two of $A$, $B$, $C$: $(A \cap B) \cup (A \cap C) \cup (B \cap C)$.
:::

::: answer chk:ps-beyond-finite
1. The first head comes after toss 3 when the first three tosses are tails, with probability $\frac18$. As a sum: $1 - \frac12 - \frac14 - \frac18 = \frac18$.
2. Each point has the probability 0, so the sum would give 0 for every set, also for the whole square, which must have the probability 1. Also, a sum over an uncountable set of positive terms has no meaning as a number.
3. Cut $[0, 1]$ into $n$ pieces of length $\frac1n$. The diagonal lies in the union of $n$ small squares of side $\frac1n$, with total area $n \cdot \frac{1}{n^2} = \frac1n$. So its probability is at most $\frac1n$ for each $n$, and it is 0.
:::

::: answer chk:ps-axioms
1. The atoms are $\{1\}$, $\{2\}$ and $\{3, 4\}$, so the σ-algebra has $2^3 = 8$ members:

   $$ \{\varnothing, \{1\}, \{2\}, \{3, 4\}, \{1, 2\}, \{1, 3, 4\}, \{2, 3, 4\}, \Omega\} . $$
2. No. The set $\mathbb{N}$ itself is not finite, so rule 1 fails. Rule 2 fails as well: the complement of a finite set is infinite.
3. No. The extension by sums gives $\mathbb{P}(\Omega) = 0.5 + 0.3 + 0.3 = 1.1$, not 1.
:::

::: answer chk:ps-rules
1. $\mathbb{P}(A \cap B) = 0.6 + 0.5 - 0.8 = 0.3$, and $\mathbb{P}(A \setminus B) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = 0.3$.
2. No. Inclusion-exclusion would give $\mathbb{P}(A \cup B) = 0.7 + 0.6 - 0.2 = 1.1 > 1$.
3. By inclusion-exclusion and $\mathbb{P}(A \cup B) \le 1$: $\mathbb{P}(A \cap B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cup B) \ge \mathbb{P}(A) + \mathbb{P}(B) - 1$.
:::

::: answer chk:ps-continuity
1. The union is $(0, 1]$. Continuity from below gives $\mathbb{P}((0, 1]) = \lim (1 - \frac1n) = 1$.
2. $\mathbb{P}(D_n) = 2^{-n}$. The events decrease, and their intersection is the event that the whole sequence is $HTHT\ldots$, one outcome. Its probability is $\lim 2^{-n} = 0$.
3. The events are not monotone: $A_1 = [0, \frac12]$ is not a subset of $A_2 = [\frac12, 1]$, and $A_2$ is not a subset of $A_1$. Here $\mathbb{P}(A_n) = \frac12$ for all $n$, but the sets do not approach a limit set.
:::

::: answer chk:ps-discrete
1. $\sum_{k=1}^{\infty} 2^{-3k} = \frac{1/8}{1 - 1/8} = \frac17$.
2. $\sum_{n=0}^{\infty} 3^{-n} = \frac{1}{1 - 1/3} = \frac32$, so $c = \frac23$.
3. The sample space $\{H, T\}^{\mathbb{N}}$ is uncountable, and each outcome has the probability 0. Weights equal to 0 add up to 0, not to 1.
:::

::: answer chk:ps-uniform-interval
1. $\frac13 + \frac14 = \frac{7}{12}$. The first digit is odd on $[0.1, 0.2)$, $[0.3, 0.4)$, $[0.5, 0.6)$, $[0.7, 0.8)$ and $[0.9, 1)$, so the probability is $5 \cdot 0.1 = 0.5$.
2. The interval $[3, 3.5]$ has the probability $\frac{0.5}{4} = \frac18$, and the point 5 has the probability 0. The total is $\frac18$.
3. $\frac{2\ell}{\pi d} = \frac{2}{\pi} \approx 0.637$, which is more than $\frac12$.
:::

::: answer chk:ps-vitali
1. Yes: $\frac56 - \frac13 = \frac12$ is rational. Yes: $(\sqrt2 - 1) - (\sqrt2 - \frac54) = \frac14$ is rational.
2. "At most one" gives $v = w$ in the proof that the sets $V_r$ are disjoint. "At least one" gives the point $v$ in the class of $y$ in the proof that the union is $[0, 1)$.
3. The points of $[0.7, 0.75)$ go to $[0.95, 1)$, and the points of $[0.75, 0.9)$ go to $[0, 0.15)$. The turned set is $[0, 0.15) \cup [0.95, 1)$, with the length $0.15 + 0.05 = 0.2$, the same as before.
:::

## Exercises

::: solution exr:ps-axioms-compute
1. $\mathbb{P}(A \cup B) = 0.5 + 0.4 - 0.1 = 0.8$.
2. By De Morgan's laws, $A^c \cap B^c = (A \cup B)^c$, so its probability is $1 - 0.8 = 0.2$.
3. $\mathbb{P}(A \setminus B) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = 0.4$, by the difference rule with $A \cap B \subseteq A$.
4. Exactly one occurs on $(A \cup B) \setminus (A \cap B)$, so the probability is $0.8 - 0.1 = 0.7$.
:::

::: solution exr:ps-sigma-check
1. Yes. The complements pair up: $\{1, 2\}$ with $\{3, 4\}$, and $\varnothing$ with $\Omega$. Each union of members is a member.
2. No. Rule 2 fails: the complement $\{3, 4\}$ of $\{1, 2\}$ is missing.
3. Yes. The members are all the unions of the three atoms $\{1\}$, $\{2\}$ and $\{3, 4\}$, and there are $2^3 = 8$ of them. The complement of a union of atoms is the union of the other atoms.
4. No. Rule 2 fails: $\varnothing = \Omega^c$ is missing.
:::

::: solution exr:ps-impossible-values
1. Inclusion-exclusion would give $\mathbb{P}(A \cup B) = 0.6 + 0.7 - 0.2 = 1.1$, but a probability is at most 1.
2. $A \cap B \subseteq A$, so monotonicity gives $\mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0.3$, not $0.4$.
3. $A \subseteq A \cup B$, so $\mathbb{P}(A \cup B) \ge \mathbb{P}(A) = 0.5$, not $0.4$.
:::

::: solution exr:ps-dice-events
1. The larger number is at most 4 for $4 \cdot 4 = 16$ pairs and at most 3 for $9$ pairs. So it is exactly 4 for $16 - 9 = 7$ pairs, with the probability $\frac{7}{36}$.
2. The product is odd only when both numbers are odd, for $3 \cdot 3 = 9$ pairs. By the complement rule, the probability of an even product is $1 - \frac{9}{36} = \frac34$.
3. The sum is 10 for 3 pairs, 11 for 2 pairs and 12 for 1 pair. The probability is $\frac{6}{36} = \frac16$.
4. The pairs $(i, i + 1)$ for $i = 1, \ldots, 5$ and their reverses: 10 pairs, with the probability $\frac{10}{36} = \frac{5}{18}$.
:::

::: solution exr:ps-discrete-weights
1. $\sum_{n=1}^{\infty} 4^{-n} = \frac{1/4}{1 - 1/4} = \frac13$, so $c = 3$.
2. $\sum_{k=0}^{\infty} 3 \cdot 4^{-(2k+1)} = \frac34 \cdot \frac{1}{1 - 1/16} = \frac34 \cdot \frac{16}{15} = \frac45$.
3. $\sum_{n=3}^{\infty} 3 \cdot 4^{-n} = 3 \cdot \frac{4^{-3}}{1 - 1/4} = \frac{1}{16}$. As a check, $1 - \frac34 - \frac{3}{16} = \frac{1}{16}$.
:::

::: solution exr:ps-union-bound-use
1. Let $F_k$ be "test $k$ gives a false alarm". By @thm:union-bound, $\mathbb{P}(F_1 \cup \cdots \cup F_{20}) \le 20 \cdot 0.002 = 0.04$.
2. By De Morgan's laws, $(A_1 \cap \cdots \cap A_n)^c = A_1^c \cup \cdots \cup A_n^c$. The complement rule and the union bound give
$$ \mathbb{P}(A_1 \cap \cdots \cap A_n) = 1 - \mathbb{P}(A_1^c \cup \cdots \cup A_n^c) \ge 1 - \sum_{k=1}^{n} \mathbb{P}(A_k^c) . $$
3. With $A_k = F_k^c$, all tests pass with probability at least $1 - 0.04 = 0.96$.
:::

::: solution exr:ps-first-head-even
1. The event is the disjoint union of the events $\{2k\}$, $k \ge 1$. By countable additivity and the geometric series,
$$ \sum_{k=1}^{\infty} (1 - p)^{2k - 1} p = \frac{p(1 - p)}{1 - (1 - p)^2} = \frac{p(1 - p)}{p(2 - p)} = \frac{1 - p}{2 - p} . $$
2. For $p = \frac12$: $\frac{1/2}{3/2} = \frac13$. Also $\frac{1 - p}{2 - p} < \frac12$ means $2 - 2p < 2 - p$, that is $p > 0$, which holds. In words: group the tosses in pairs $(1, 2)$, $(3, 4)$, and so on. In each pair the first head is more likely at the odd toss than at the even toss, since $(1 - p)^{2k-2} p > (1 - p)^{2k-1} p$.
3. $\sum_{k=1}^{\infty} (1 - p)^{3k - 1} p = \frac{p (1 - p)^2}{1 - (1 - p)^3}$. For $p = \frac12$ this is $\frac{1/8}{7/8} = \frac17$, as in @chk:ps-discrete.
:::

::: solution exr:ps-two-sided-bound
The right inequality is the union bound for three events. For the left one, the formula for three events gives
$$ \mathbb{P}(A \cup B \cup C) = S_1 - S_2 + \mathbb{P}(A \cap B \cap C) \ge S_1 - S_2 , $$
since a probability is nonnegative. The two bounds differ by $S_2$, so they are close when the pairwise intersections have small probabilities. Then the sum $S_1$ is a good estimate of the probability of the union.
:::

::: solution exr:ps-uniform-events
1. $x^2 < \frac12$ means $x < \frac{1}{\sqrt2}$ for $x \ge 0$. The event is $[0, \frac{1}{\sqrt2})$, with the probability $\frac{1}{\sqrt2} \approx 0.707$.
2. The event is the union of the 10 disjoint intervals $[0.00, 0.01)$, $[0.11, 0.12)$, and so on up to $[0.99, 1)$, each of length $0.01$. The probability is $0.1$.
3. For $x \in [0, 1]$, $\sin(\pi x) > \frac12$ means $\frac{\pi}{6} < \pi x < \frac{5\pi}{6}$, so the event is $(\frac16, \frac56)$, with the probability $\frac23$.
4. The intervals $[\frac13, \frac12]$, $[\frac15, \frac14]$, and so on, are pairwise disjoint. Countable additivity gives
$$ \sum_{k=1}^{\infty} \left(\frac{1}{2k} - \frac{1}{2k + 1}\right) = \frac12 - \frac13 + \frac14 - \frac15 + \cdots = 1 - \ln 2 \approx 0.307 . $$
The middle series has the partial sums $1 - (1 - \frac12 + \frac13 - \cdots + \frac{1}{2N + 1})$, which tend to $1 - \ln 2$.
:::

::: solution exr:ps-inclusion-exclusion-three
1. Apply the rule for two events to $A \cup B$ and $C$:
$$ \mathbb{P}(A \cup B \cup C) = \mathbb{P}(A \cup B) + \mathbb{P}(C) - \mathbb{P}((A \cup B) \cap C) . $$
Here $(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$, and the rule for two events gives its probability $\mathbb{P}(A \cap C) + \mathbb{P}(B \cap C) - \mathbb{P}(A \cap B \cap C)$. Expand $\mathbb{P}(A \cup B)$ as well, and collect the terms.
2. Let $D_k$ be "divisible by $k$". Then $\mathbb{P}(D_k) = \lfloor 1000/k \rfloor / 1000$, and $D_2 \cap D_3 = D_6$, and so on. The count is
$$ 500 + 333 + 200 - 166 - 100 - 66 + 33 = 734 , $$
so the probability is $0.734$.
:::

::: solution exr:ps-lean-union-bound
The theorem of Mathlib applies directly:

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (A : ℕ → Set Ω) : P (⋃ n, A n) ≤ ∑' n, P (A n) :=
  measure_iUnion_le A
```

The Lean statement does not ask that the sets `A n` be measurable, that is, events. A measure in Mathlib gives a value to every subset, through its outer measure, and the union bound holds for all subsets. The values lie in $[0, \infty]$, so the sum always exists. The instance `IsProbabilityMeasure P` is not needed either.
:::

::: solution exr:ps-buffon-simulation
1. With $\pi \approx 3.14159$, the errors are $0.510$, $0.157$, $0.017$, $0.008$ and $0.004$. They do not shrink by a factor of 10 at each step. Over the four steps they shrink by a factor of about 120, near $\sqrt{10}^4 = 100$, so the error behaves like $1/\sqrt{n}$, with random ups and downs.
2. The fractions lie near $\frac{2}{\pi} \approx 0.6366$, and for $n = 10^6$ they differ from it by about $0.0005$ from seed to seed.
3. Replace the line `s := Direction(rng)` by `s := rng.Float64()`. With $\ell = d = 1$ the fraction approaches $\frac{\ell}{2d} = 0.5$, not $\frac{2}{\pi}$.
:::

::: hint exr:ps-continuity-full
1. Given disjoint $A_1, A_2, \ldots$, let $B_n = A_1 \cup \cdots \cup A_n$. The events $B_n$ increase to $\bigcup_k A_k$, and finite additivity gives $\mathbb{P}(B_n) = \sum_{k \le n} \mathbb{P}(A_k)$.
2. Let $C_n = \bigcup_{k > n} A_k$. The events $C_n$ decrease to $\varnothing$, and $\mathbb{P}(\bigcup_k A_k) = \sum_{k \le n} \mathbb{P}(A_k) + \mathbb{P}(C_n)$.
:::

::: hint exr:ps-generated-partition
1. Show that the family of all unions of atoms is a σ-algebra, and that each σ-algebra that contains the atoms contains all these unions. Different choices of atoms give different unions, since the atoms are disjoint and not empty.
2. For a finite σ-algebra $\mathcal{F}$ and $\omega \in \Omega$, let $C(\omega)$ be the intersection of all members of $\mathcal{F}$ that contain $\omega$. Show that the distinct sets $C(\omega)$ form a partition and generate $\mathcal{F}$.
:::

::: hint exr:ps-countable-null
1. The intervals have total length at most $\sum_k \varepsilon 2^{-k} = \varepsilon$.
2. After $n$ steps, $2^n$ closed intervals of length $3^{-n}$ remain; call their union $K_n$. Each $K_n$ is a finite union of intervals, so it is a Borel set, and $K = \bigcap_n K_n$. Use continuity from above.
3. Write the points in base 3. The points of $K$ are those with a base 3 expansion that uses only the digits 0 and 2. Compare with the coin sequences of @sec:ps-beyond-finite.
:::

::: hint exr:ps-atoms-countable
For each $n \ge 1$, there are at most $n$ outcomes with $\mathbb{P}(\{\omega\}) > \frac1n$, since otherwise $n + 1$ of them would have a total probability above 1. The set of the outcomes with positive probability is the union over $n$ of these finite sets.
:::

::: hint exr:ps-buffon
1. Draw the right triangle with the half needle as its hypotenuse and the perpendicular to the lines as one leg. A needle with $\ell \le d$ crosses two lines only if it lies across the lines with $\theta = \frac{\pi}{2}$ and $x = \frac{d}{2} = \frac{\ell}{2}$, a set of area 0.
2. Compute the area of the region $x \le \frac{\ell}{2} \sin\theta$ in the rectangle, as in @sec:ps-uniform-interval, and divide by $\frac{\pi d}{4}$.
3. Solve $\frac{h}{n} \approx \frac{2\ell}{\pi d}$ for $\pi$.
4. The needle crosses when $x \le \min(\frac{\ell}{2} \sin\theta, \frac{d}{2})$. Split the integral at $\theta_0 = \arcsin(d/\ell)$. The answer is
$$ \frac{2\ell}{\pi d}\left(1 - \sqrt{1 - d^2/\ell^2}\right) + 1 - \frac{2}{\pi} \arcsin\frac{d}{\ell} . $$
:::
