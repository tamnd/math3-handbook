---
title: Solutions
---

## Check yourself

::: answer chk:cp-conditioning
1. The sum 8 has five outcomes: $(2,6), (3,5), (4,4), (5,3), (6,2)$. Only $(4,4)$ shows the same number twice, so the answer is $1/5$.
2. The condition is $\{\mathrm{GB}, \mathrm{GG}\}$, of probability $1/2$, and the event "both are girls" inside it is $\{\mathrm{GG}\}$. The answer is $(1/4)/(1/2) = 1/2$.
3. By @thm:conditional-is-probability, $\mathbb{P}(\cdot \mid B)$ is a probability measure, and each probability measure gives each event a value at most $\mathbb{P}(\Omega) = 1$. A direct proof: $A \cap B \subseteq B$, so $\mathbb{P}(A \cap B) \le \mathbb{P}(B)$.
:::

::: answer chk:cp-total-bayes
1. With $U_1$ and $U_2$ the two urns and $R$ "the ball is red", $\mathbb{P}(R) = \frac{2}{5} \cdot \frac{1}{2} + \frac{4}{5} \cdot \frac{1}{2} = \frac{3}{5}$.
2. $\mathbb{P}(U_2 \mid R) = \frac{(4/5)(1/2)}{3/5} = \frac{2}{3}$.
3. $\mathbb{P}(D \mid T) = \frac{0.95 \cdot 0.5}{0.95 \cdot 0.5 + 0.05 \cdot 0.5} = 0.95$. The same test now gives a far more reliable answer, because the prior is $0.5$ and not $0.02$. A test result can only update a prior; it does not replace it.
:::

::: answer chk:cp-independence
1. $\mathbb{P}(A \cap B) = 0.4 + 0.5 - 0.7 = 0.2 = 0.4 \cdot 0.5$, so they are independent.
2. $A$ is independent of itself when $\mathbb{P}(A \cap A) = \mathbb{P}(A)^2$, that is $\mathbb{P}(A) = \mathbb{P}(A)^2$. The solutions of $x = x^2$ are $0$ and $1$.
3. No. $B \cap C = \{\mathrm{HH}\}$ has probability $1/4$, and $A \cap (B \cap C) = \{\mathrm{HH}\}$ also has probability $1/4$, but $\mathbb{P}(A) \, \mathbb{P}(B \cap C) = 1/8$. Mutual independence would make $A$ independent of $B \cap C$.
:::

::: answer chk:cp-trials
1. The first three tosses are tails and the fourth is a head: $(1/2)^4 = 1/16$.
2. More than 6 rolls are needed exactly when the first 6 rolls show no six: $(5/6)^6 \approx 0.335$.
3. Put $p = 1/6$ in $1/(2 - p)$: the first player wins with probability $6/11 \approx 0.545$.
:::

::: answer chk:cp-borel-cantelli
1. No. The series $\sum n^{-3/2}$ converges (the p-series of N1, @prop:p-series), so by the first lemma only finitely many of the events happen, with probability 1. Independence is not needed for this.
2. Yes, if the events are independent: $\sum 1/\sqrt{n} = \infty$ by @prop:p-series, so the second lemma applies. Without independence the answer can be no. Take $U$ uniform on $[0, 1]$ and $A_n = \{U < 1/\sqrt{n}\}$. Then $\mathbb{P}(A_n) = 1/\sqrt{n}$, but a point $U > 0$ lies in $A_n$ only for $n < 1/U^2$, so only finitely many $A_n$ happen.
3. $\bigcup_{m=1}^{\infty} \bigcap_{n=m}^{\infty} A_n$: from some index $m$ on, every $A_n$ happens.
:::

::: answer chk:cp-puzzles
1. $2/3$. The case is the same as in @ex:cp-monty-hall with the doors renamed: the door you pick hides the car with probability $1/3$, and the host never changes that.
2. $1/3$. This is the first story of @ex:cp-two-children with girls in place of boys.
3. Now $N = 100000$ and $Nq = 1$, so $\mathbb{P}(\text{guilty} \mid \text{match}) = 1/(1 + 1) = 1/2$.
:::

## Exercises

::: solution exr:cp-urn-draws
Let $R_1$ and $R_2$ be "the first ball is red" and "the second ball is red".

1. After a red ball, the urn holds 3 red and 6 blue balls, so $\mathbb{P}(R_2 \mid R_1) = 3/9 = 1/3$.
2. By the multiplication rule, $\mathbb{P}(R_1 \cap R_2) = \frac{4}{10} \cdot \frac{3}{9} = \frac{2}{15}$.
3. $\mathbb{P}(R_2) = \mathbb{P}(R_2 \mid R_1) \, \mathbb{P}(R_1) + \mathbb{P}(R_2 \mid R_1^c) \, \mathbb{P}(R_1^c) = \frac{3}{9} \cdot \frac{4}{10} + \frac{4}{9} \cdot \frac{6}{10} = \frac{36}{90} = \frac{2}{5}$. This is the same as $\mathbb{P}(R_1)$: before you look, the second ball is as likely to be red as the first.
4. $\mathbb{P}(R_1 \mid R_2) = \frac{2/15}{2/5} = \frac{1}{3}$, the same as in part 1. The two draws play symmetric roles.
:::

::: solution exr:cp-cards-given
There are $\binom{52}{2} = 1326$ equally likely pairs. Of these, $\binom{48}{2} = 1128$ have no ace and $\binom{4}{2} = 6$ have two aces.

1. At least one ace: $1326 - 1128 = 198$ pairs. The answer is $6/198 = 1/33$.
2. Given that the first card is the ace of spades, the second card is one of the 51 other cards, each with the same probability, and 3 of them are aces. The answer is $3/51 = 1/17$.

The two conditions are different events. "At least one ace" holds for many pairs with one ace and one other card, and these dilute the pairs with two aces. "The first card is the ace of spades" fixes one card and leaves the other free. This is the difference between the first two stories of @ex:cp-two-children.
:::

::: solution exr:cp-dice-sum
The sum 8 has the five outcomes $(2,6), (3,5), (4,4), (5,3), (6,2)$, and two of them contain a 6. So the first answer is $2/5$. At least one 6 has $36 - 25 = 11$ outcomes, and two of them have the sum 8. So the second answer is $2/11$.
:::

::: solution exr:cp-independent-check
$\mathbb{P}(A \cap B) = 0.3 + 0.5 - 0.65 = 0.15 = 0.3 \cdot 0.5$, so $A$ and $B$ are independent. By @prop:cp-independent-complements, $A$ and $B^c$ are independent too, so $\mathbb{P}(A \mid B^c) = \mathbb{P}(A) = 0.3$. Directly: $\mathbb{P}(A \cap B^c) = 0.3 - 0.15 = 0.15$ and $\mathbb{P}(B^c) = 0.5$.
:::

::: solution exr:cp-disjoint-not-independent
1. $\mathbb{P}(A \cap B) = \mathbb{P}(\emptyset) = 0$, but $\mathbb{P}(A) \, \mathbb{P}(B) > 0$. Disjoint events with positive probabilities exclude each other, so the knowledge that $A$ happened tells us that $B$ did not.
2. If $\mathbb{P}(A) = 0$, then $A \cap B \subseteq A$ gives $0 \le \mathbb{P}(A \cap B) \le 0$, so $\mathbb{P}(A \cap B) = 0 = \mathbb{P}(A) \, \mathbb{P}(B)$. If $\mathbb{P}(A) = 1$, then $\mathbb{P}(A^c) = 0$, so $A^c$ is independent of $B$ by the first case, and $A$ is independent of $B$ by @prop:cp-independent-complements.
:::

::: solution exr:cp-test-bayes
Let $D$ be "the person has the disease", and $T_1$, $T_2$ the two positive results.

1. $\mathbb{P}(D \mid T_1) = \frac{0.98 \cdot 0.005}{0.98 \cdot 0.005 + 0.03 \cdot 0.995} = \frac{0.0049}{0.0049 + 0.02985} = \frac{0.0049}{0.03475} \approx 0.141$.
2. Given $D$, the two results are independent, so $\mathbb{P}(T_1 \cap T_2 \mid D) = 0.98^2$, and in the same way $\mathbb{P}(T_1 \cap T_2 \mid D^c) = 0.03^2$. Then
$$\mathbb{P}(D \mid T_1 \cap T_2) = \frac{0.98^2 \cdot 0.005}{0.98^2 \cdot 0.005 + 0.03^2 \cdot 0.995} = \frac{0.004802}{0.004802 + 0.0008955} \approx 0.843.$$
3. Use $\mathbb{P}(\cdot \mid T_1)$ as the new probability measure (@thm:conditional-is-probability). In it $D$ has probability $0.141$, and given $D$ or $D^c$ the second test behaves as before. Bayes's rule with the prior $0.0049/0.03475$ gives $\frac{0.98 \cdot 0.0049}{0.98 \cdot 0.0049 + 0.03 \cdot 0.02985}$, the same number $0.843$.
:::

::: solution exr:cp-gambler
1. Let $H_n$ be "toss $n$ shows a head", and $C = H_1 \cap \dots \cap H_4$. By @prop:cp-independent-complements the events $H_1, \dots, H_4, H_5^c$ are mutually independent, so $\mathbb{P}(C \cap H_5^c) = \mathbb{P}(C) \, \mathbb{P}(H_5^c)$. Divide by $\mathbb{P}(C)$: the answer is $\mathbb{P}(H_5^c) = 1/2$.
2. The complement is "five heads", of probability $1/32$, so the answer is $31/32$.
3. He computed the probability of a tail in five tosses, seen from before the first toss. He asked about the fifth toss after four heads. The four heads have already happened, and they do not change the coin.
:::

::: solution exr:cp-alternate
1. Each round is Ann's roll and then Ben's roll. Ann wins in the first round with probability $1/6$, and the game passes to the next round with probability $\frac{5}{6} \cdot \frac{2}{3} = \frac{5}{9}$. Rounds are independent, so
$$\mathbb{P}(\text{Ann wins}) = \sum_{j=0}^{\infty} \left(\frac{5}{9}\right)^j \frac{1}{6} = \frac{1/6}{1 - 5/9} = \frac{3}{8}.$$
2. Ben must miss his first roll, with probability $2/3$, and then the game is the game of part 1. So Ann wins with probability $\frac{2}{3} \cdot \frac{3}{8} = \frac{1}{4}$.
3. The game lasts more than $j$ rounds with probability $(5/9)^j$. The event that the game never ends lies in each of these events, so its probability is at most $(5/9)^j$ for each $j$, and it is $0$.
:::

::: solution exr:cp-three-cards
There are six sides, and each is the side you see with probability $1/6$. Three of the six sides are red: two on the red card and one on the mixed card. Given that you see a red side, each of these three is equally likely, and for two of them the other side is red. So the answer is $2/3$. The answer $1/2$ comes from the argument "the card is the red card or the mixed card, so each has probability $1/2$". It forgets that the red card shows red with probability 1, and the mixed card only with probability $1/2$. In Bayes's rule, $\mathbb{P}(\text{red card} \mid \text{red side}) = \frac{1 \cdot \frac{1}{3}}{1 \cdot \frac{1}{3} + \frac{1}{2} \cdot \frac{1}{3} + 0 \cdot \frac{1}{3}} = \frac{2}{3}$.
:::

::: solution exr:cp-birthdays
1. Let $A_k$ be "person $k$ has a birthday that differs from those of persons $1, \dots, k - 1$". Given $A_1 \cap \dots \cap A_k$, the first $k$ birthdays are $k$ different days, and person $k + 1$ avoids them with probability $1 - k/365$. The multiplication rule gives the product.
2. The product is about $0.524$ for $n = 22$ and about $0.493$ for $n = 23$. So $n = 23$ is the smallest number with a shared birthday of probability more than $1/2$.
3. Each factor is at most $e^{-k/365}$, so the product is at most $e^{-(1 + 2 + \dots + (n-1))/365} = e^{-n(n-1)/730}$.
:::

::: solution exr:cp-bayes-lean
In Mathlib, `cond_eq_inv_mul_cond_mul hms hmt μ` proves `μ[t | s] = (μ s)⁻¹ * μ[s | t] * μ t`. Here $t$ is $A$ and $s$ is $B$, so the measurability proof of $B$ comes first:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    (A B : Set Ω) (hA : MeasurableSet A) (hB : MeasurableSet B) :
    μ[A | B] = (μ B)⁻¹ * μ[B | A] * μ A := by
  exact cond_eq_inv_mul_cond_mul hB hA μ
```

The statement keeps $\mu(B)$ in the denominator. @thm:bayes goes one step further and writes $\mathbb{P}(B)$ with the law of total probability, as $\mathbb{P}(B \mid A) \, \mathbb{P}(A) + \mathbb{P}(B \mid A^c) \, \mathbb{P}(A^c)$. The Lean statement also needs no hypothesis $\mu(B) > 0$: when $\mu(B) = 0$, the conditioned measure is the zero measure, and both sides are $0$.
:::

::: solution exr:cp-secretary-sim
The program below draws a random order with the Go package `math/rand/v2` and plays the rule. The rank $n - 1$ stands for the best candidate. The function returns the share of the orders in which the rule accepts the best candidate.

```go file=examples/P1/secretary/secretary.go region=simulate
wins := 0
perm := make([]int, n)
for t := 0; t < trials; t++ {
    for i := range perm {
        perm[i] = i // the ranks 0, ..., n-1; n-1 is the best candidate
    }
    rng.Shuffle(n, func(i, j int) { perm[i], perm[j] = perm[j], perm[i] })
    best := -1 // the best rank among the first r candidates
    for i := 0; i < r; i++ {
        best = max(best, perm[i])
    }
    for i := r; i < n; i++ {
        if perm[i] > best { // the first candidate better than each earlier one
            if perm[i] == n-1 {
                wins++
            }
            break
        }
    }
}
return float64(wins) / float64(trials)
```

With $n = 100$ and $10^6$ orders for each $r$, the estimates for $r = 10, 20, \dots, 90$ are about $0.23$, $0.33$, $0.36$, $0.37$, $0.35$, $0.31$, $0.25$, $0.18$ and $0.10$. The best of these is $r = 40$, near $r = 37$. The exact formula of @exr:cp-secretary gives $P_{100}(37) \approx 0.3710$, the largest value over all $r$, and $P_{100}(40) \approx 0.3695$. With $10^6$ orders the error of an estimate is about $0.0005$, so the simulation cannot tell $r = 36$, $37$ and $38$ apart: their exact values differ by less than $0.0003$.
:::

::: hint exr:cp-blocks
1. Take finitely many indices $k_1 < \dots < k_m$. The intersection $F_{k_1} \cap \dots \cap F_{k_m}$ is the intersection of the $E_i$ for $i$ in the union of the sets $I_{k_j}$. The union is disjoint, so the product rule for the $E_i$ splits into one product for each $k_j$, and each of these is $\mathbb{P}(F_{k_j})$.
2. The events $\{\text{keystroke } i = c\}$ for different keystrokes are mutually independent by the model. Each $A_k$ is $F_k$ for the block $I_k = \{4k - 3, \dots, 4k\}$.
3. Toss two fair coins, let $E_i$ be "coin $i$ shows a head", and take $I_1 = \{1\}$ and $I_2 = \{1, 2\}$. Then $F_2 \subseteq F_1$, and $\mathbb{P}(F_1 \cap F_2) = 1/4 \ne 1/8$.
:::

::: hint exr:cp-runs
1. Cut the tosses into disjoint blocks of 10. The events "block $k$ is all heads" are mutually independent by @exr:cp-blocks, each with probability $2^{-10}$, and their sum is infinite.
2. $\mathbb{P}(B_n) = 2^{-n}$, a convergent geometric series. Use the first lemma. Independence is not needed.
3. Yes. The blocks are disjoint, because $n^2 + \log_2 n < (n + 1)^2$. And $\mathbb{P}(C_n) = 2^{-\lfloor \log_2 n \rfloor} \ge 1/n$, so the sum diverges by comparison with the harmonic series.
:::

::: hint exr:cp-triple-product
1. Try $A = \{1, 2, 3, 4\}$, $B = \{1, 2, 3, 5\}$ and $C = \{1, 6, 7, 8\}$.
2. For "if", fix a subfamily, and sum the product rule over the choices $A_i$ or $A_i^c$ for the indices outside it. Each such sum of products factors, and each factor $\mathbb{P}(A_i) + \mathbb{P}(A_i^c)$ is 1. For "only if", use @prop:cp-independent-complements.
:::

::: hint exr:cp-conditional-independence
1. By the law of total probability, $\mathbb{P}(H_1) = \mathbb{P}(H_2) = (p + q)/2$ and $\mathbb{P}(H_1 \cap H_2) = (p^2 + q^2)/2$.
2. $\frac{p^2 + q^2}{2} - \left(\frac{p + q}{2}\right)^2 = \left(\frac{p - q}{2}\right)^2$.
3. $\mathbb{P}(H_2 \mid H_1) = 0.53/0.7 \approx 0.757$, more than $0.7$. A head is evidence for the coin that shows heads more often.
:::

::: hint exr:cp-limsup-bounds
1. $\omega$ lies in $\bigcap_{k \ge n} A_k$ when it lies in every $A_k$ from $n$ on. For the complement, use the laws of De Morgan twice.
2. $\bigcap_{k \ge n} A_k \subseteq A_n$, and the sets $\bigcap_{k \ge n} A_k$ increase to $\liminf A_n$. Use continuity from below for the first inequality, and the complements for the last.
3. With $U$ uniform on $[0, 1]$, let $A_n = \{U \le 1/2\}$ for even $n$ and $A_n = \{U \ge 1/4\}$ for odd $n$. The four numbers are $1/4$, $1/2$, $3/4$ and $1$.
:::

::: hint exr:cp-secretary
1. The rule accepts the first candidate after place $r$ who beats all earlier candidates. If the best candidate is at place $i > r$, the rule reaches place $i$ only if no candidate at places $r + 1$ to $i - 1$ beats all before it. That holds exactly when the best of the first $i - 1$ is among the first $r$.
2. The best candidate is at place $i$ with probability $1/n$. Given this, the best of the first $i - 1$ is at each of those $i - 1$ places with the same probability, so it is among the first $r$ with probability $r/(i-1)$.
3. $P_4(1) = \frac{1}{4}(1 + \frac{1}{2} + \frac{1}{3}) = \frac{11}{24}$, $P_4(2) = \frac{10}{24}$, $P_4(3) = \frac{6}{24}$, and the rule with $r = 0$ wins with probability $\frac{6}{24}$.
4. The sum $\sum_{i=r+1}^{n} \frac{1}{i-1}$ is a Riemann sum for $\int_{x}^{1} \frac{dt}{t} = -\ln x$. The derivative of $-x \ln x$ is $-\ln x - 1$, which is zero at $x = 1/e$, and the value there is $1/e$.
5. Ferguson's survey [@ferguson1989] gives the argument by backward induction.
:::
