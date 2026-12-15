---
title: Solutions
---

## Check yourself

::: answer chk:markov-property
1. $P(2, 3) P(3, 2) P(2, 1) = \frac12 \cdot \frac13 \cdot \frac12 = \frac{1}{12}$.
2. Two more sunny days and then a day that is not sunny: $0.7 \cdot 0.7 \cdot 0.3 = 0.147$.
3. The states are 0, 1, 2. The rows are $P(0, 1) = 1$; $P(1, 0) = P(1, 2) = \frac12$; $P(2, 1) = 1$. All other entries are 0.
:::

::: answer chk:markov-n-step
1. $P^2(1, j) = \sum_k P(1, k) P(k, j) = P(2, j)$, since $P(1, 2) = 1$. So the row is $\left(\frac12, 0, \frac12\right)$.
2. $P^2(2, 0) = 0.2 \cdot 0.7 + 0.3 \cdot 0.3 + 0.5 \cdot 0.2 = 0.14 + 0.09 + 0.10 = 0.33$.
3. By @eq:markov-ck with $m = n$, $P^{2n}(i, i) = \sum_k P^n(i, k) P^n(k, i)$. All terms are nonnegative, so the sum is at least its term with $k = j$.
:::

::: answer chk:markov-classes
1. For $0 < p < 1$ the classes are $\{0\}$, $\{1, 2, 3\}$ and $\{4\}$. The classes $\{0\}$ and $\{4\}$ are closed; $\{1, 2, 3\}$ is not, since the chain goes from 1 to 0.
2. The walk $1 \to 2 \to 3 \to 1$ shows that all states communicate, so the chain is irreducible. $P(3, 3) = \frac13 > 0$, so $d(3) = 1$, and all states have period 1 by @prop:markov-period-class.
3. The cycle with 5 vertices is an odd cycle, so it is not bipartite, and the period is 1 by @ex:markov-graph-period. The cycle with 6 vertices is bipartite, and the period is 2.
:::

::: answer chk:markov-hitting
1. The equations are $r_1 = \frac12 r_2 + \frac12$, $r_2 = \frac12 r_1 + \frac12 r_3$, $r_3 = \frac12 r_2$. The middle equation says that $r_1, r_2, r_3$ are in arithmetic progression with $r_0 = 1$ and $r_4 = 0$, so $r_1 = \frac34$. For the length, $k_1 = 1 + \frac12 k_2$, $k_3 = 1 + \frac12 k_2$, and $k_2 = 1 + \frac12 (k_1 + k_3) = 2 + \frac12 k_2$, so $k_2 = 4$.
2. With the state equal to the present run of heads, $k_0 = 1 + \frac12 k_1 + \frac12 k_0$, $k_1 = 1 + \frac12 k_2 + \frac12 k_0$, $k_2 = 1 + \frac12 k_0$, and $k_3 = 0$. The solution is $k_0 = 14$.
3. Let $A = \{\text{sunny}\}$. Then $k_C = 1 + 0.4 k_C + 0.3 k_R$ and $k_R = 1 + 0.3 k_C + 0.5 k_R$. The second gives $k_R = 2 + 0.6 k_C$, and then the first gives $0.42 k_C = 1.6$, so $k_C = \frac{80}{21} \approx 3.81$ days. As a check, the mean return time to sunny is $1 + 0.2 k_C + 0.1 k_R = 1 + \frac{16}{21} + \frac{9}{21} = \frac{46}{21}$, as @eq:markov-kac says.
:::

::: answer chk:markov-recurrence
1. $P^{2n}(0, 0) = a_n$, and the upper bound of @lem:markov-central-binomial gives the claim. $P^4(0, 0) = \binom42 2^{-4} = \frac{6}{16} = \frac38$, below $\frac{1}{\sqrt5} \approx 0.447$.
2. The states 0 and 3 are absorbing, so they are recurrent. The states 1 and 2 form a class that is not closed, so they are transient.
3. By @prop:markov-returns-geometric the mean number of returns is $\frac{3/4}{1/4} = 3$. By @thm:recurrence-criterion, $\sum_{n \ge 0} P^n(i, i) = \frac{1}{1 - 3/4} = 4$: the visit at the time 0 and 3 returns.
:::

::: answer chk:markov-stationary
1. The equations are $\pi_1 = \frac12 \pi_2 + \frac13 \pi_3$, $\pi_2 = \pi_1 + \frac13 \pi_3$, $\pi_3 = \frac12 \pi_2 + \frac13 \pi_3$. The last gives $\pi_3 = \frac34 \pi_2$, and the first gives $\pi_1 = \frac34 \pi_2$. So $\pi = \frac{1}{10}(3, 4, 3)$, and the mean return time to 1 is $\frac{10}{3}$.
2. $\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right)$. Check: $\pi(0) a = \pi(1) b$, so the flows between the two states balance.
3. $\pi(1) = \frac38$, so the mean return time is $\frac83$.
:::

::: answer chk:markov-convergence
1. $\frac12 (0.3 + 0 + 0.3) = 0.3$, attained by the event $\{1\}$, the first state.
2. $\frac12 \sum_j |P(0, j) - \pi(j)|$. The first state has $0.7 - \frac{21}{46} = \frac{11.2}{46}$, and it is the only state with $P(0, j) > \pi(j)$. By @prop:markov-tv-formula the distance is $\frac{11.2}{46} \approx 0.2435$.
3. The cycle with 6 vertices is bipartite. Colour its vertices black and white; neighbours have different colours. Each step changes the colour of each copy, so the two copies always have different colours, and they are never at the same vertex.
:::

::: answer chk:markov-ergodic
1. Each vertex has degree 2, so the stationary law is uniform, $\frac17$ at each vertex, and the mean return time is 7.
2. $P(3, 1) = \frac13 > 0$, but $P(1, 3) = 0$. Detailed balance would need $\pi(3) \cdot \frac13 = \pi(1) \cdot 0$, so $\pi(3) = 0$. But the stationary law is $\frac{1}{10}(3, 4, 3)$, with $\pi(3) > 0$, and it is the only one.
3. Each square has degree 14, so the stationary law is uniform, and the mean return time is 64 moves.
:::

## Exercises

::: solution exr:markov-weather-paths
1. $P(S, C) P(C, C) P(C, R) = 0.2 \cdot 0.4 \cdot 0.3 = 0.024$.
2. $P^3(0, 2) = 0.57 \cdot 0.1 + 0.25 \cdot 0.3 + 0.18 \cdot 0.5 = 0.057 + 0.075 + 0.09 = 0.222$.
3. Keep only the states sunny and cloudy. Start with $(1, 0)$, and multiply by the rows restricted to these states: $(0.7, 0.2)$, then $(0.7 \cdot 0.7 + 0.2 \cdot 0.3, \ 0.7 \cdot 0.2 + 0.2 \cdot 0.4) = (0.55, 0.22)$, then $(0.451, 0.198)$. The probability is $0.451 + 0.198 = 0.649$.
:::

::: solution exr:markov-two-state
1. For $n = 0$ the formula gives 1. By @eq:markov-n-step, $P^{n+1}(0, 0) = P^n(0, 0)(1 - a) + (1 - P^n(0, 0)) b = b + (1 - a - b) P^n(0, 0)$. Put the formula for $n$ into the right side: $b + (1 - a - b)\frac{b}{a + b} = \frac{b}{a + b}$, and the second term gains one factor $1 - a - b$.
2. The stationary law is $\left(\frac{b}{a + b}, \frac{a}{a + b}\right)$. Since $|1 - a - b| < 1$, $P^n(0, 0) \to \frac{b}{a + b} = \pi(0)$, at the rate $|1 - a - b|^n$.
3. For $a = b = 1$ the chain alternates between 0 and 1. The formula still holds and gives $P^n(0, 0) = \frac12 (1 + (-1)^n)$, which has no limit: the chain has period 2.
:::

::: solution exr:markov-doubly-stochastic
For the uniform law $u(i) = \frac{1}{|S|}$, $\sum_i u(i) P(i, j) = \frac{1}{|S|} \sum_i P(i, j) = \frac{1}{|S|}$, because the column of $j$ adds up to 1. For the deck, let $q(\rho)$ be the probability that the shuffle applies the permutation $\rho$. The probability to go from the order $\sigma$ to the order $\tau$ is $q(\rho)$ for the one permutation $\rho$ that takes $\sigma$ to $\tau$. For a fixed $\tau$, each $\rho$ comes from exactly one $\sigma$, so the column of $\tau$ adds up to $\sum_\rho q(\rho) = 1$. The matrix is doubly stochastic, and the uniform law is stationary.
:::

::: solution exr:markov-classes-find
The walks $1 \to 2 \to 1$ and $3 \to 4 \to 5 \to 3$ give the classes $\{1, 2\}$ and $\{3, 4, 5\}$, and 6 is absorbing. No arrow enters 1 or 2 from the other states, and no arrow leaves 6. The closed class is $\{6\}$. The class $\{1, 2\}$ is not closed ($2 \to 3$), and $\{3, 4, 5\}$ is not closed ($5 \to 6$). The states 1 and 2 have period 2. A return to 3, 4 or 5 goes round the cycle $3 \to 4 \to 5 \to 3$, so these states have period 3.
:::

::: solution exr:markov-roulette
Here $\rho = \frac{19}{18}$. The ruin probability is $\frac{\rho^{10} - \rho^{20}}{1 - \rho^{20}} \approx 0.632$, and the mean number of bets is $\frac{10}{q - p} - \frac{20}{q - p} \cdot \frac{1 - \rho^{10}}{1 - \rho^{20}} \approx 97.7$, with $q - p = \frac{1}{37}$. In a fair game the ruin probability is $\frac12$ and the mean is $10 \cdot 10 = 100$ bets. The small edge of $\frac{1}{37}$ per bet raises the ruin probability by $0.13$.
:::

::: solution exr:markov-function
Given $Y_0 = a$ and $Y_1 = a$, the chain had $X_0 = 1$ and $X_1 = 2$, since $2 \to 3$ would make $Y_1 = b$. Then $X_2 = 3$ and $Y_2 = b$. So $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = a) = 0$. Given $Y_0 = b$ and $Y_1 = a$, the chain had $X_0 = 3$, $X_1 = 1$, so $X_2 = 2$ and $Y_2 = a$: the conditional probability is 1. Both conditions have positive probability $\frac13$. The law of $Y_2$ given the past depends on more than $Y_1$, so $(Y_n)$ is not a Markov chain. The state $a$ hides whether the chain is at 1 or at 2.
:::

::: solution exr:markov-patterns
1. Let the state be 0 (no progress) or 1 (the last toss was a head). A head from 0 moves to 1. From 1 a head keeps the state 1, and a tail ends the wait. So $k_0 = 1 + \frac12 k_1 + \frac12 k_0$ and $k_1 = 1 + \frac12 k_1$. Then $k_1 = 2$ and $k_0 = 2 + k_1 = 4$.
2. The equations of @chk:markov-hitting give $k_0 = 2 + k_1$, $k_1 = \frac32 + \frac34 k_0$, so $k_0 = \frac72 + \frac34 k_0$ and $k_0 = 14$.
3. Each pattern occurs at a given pair of times with probability $\frac14$, so in the long run each occurs once in 4 pairs on average. Occurrences of HH can overlap: the tosses HHH hold two of them. So HH comes in clumps, and the gaps between the clumps are longer than 4 on average. Occurrences of HT cannot overlap. In the chain, a failure of HT at the state 1 is a head, which keeps the walk at 1, while a failure of HH at the state 1 is a tail, which sends it back to 0.
:::

::: solution exr:markov-reflecting-walk
By @thm:first-step-analysis, $k_N = 0$, $k_0 = 1 + k_1$, and $k_i = 1 + \frac12 (k_{i-1} + k_{i+1})$ for $0 < i < N$. The sequence $N^2 - i^2$ satisfies these: $1 + \frac12 (2N^2 - (i - 1)^2 - (i + 1)^2) = 1 + N^2 - i^2 - 1$, and $1 + N^2 - 1 = N^2$. The equations fix the solution: $k_0$ and the first equation give $k_1$, and the middle equations give each $k_{i+1}$ from $k_i$ and $k_{i-1}$. So $k_N$ is a linear function of $k_0$, and $k_N = 0$ fixes $k_0$. The solution is finite, so it is the minimal one, and $k_i = N^2 - i^2$.
:::

::: solution exr:markov-period-gcd
The return times are the sums $3a + 5b$ with $a, b \ge 0$ and $a + b \ge 1$. The gcd of 3 and 5 is 1, so the period is 1. The set is $R(i) = \{3, 5, 6, 8, 9, 10, 11, \dots\}$: the numbers 1, 2, 4 and 7 are missing, and $8 = 3 + 5$, $9 = 3 \cdot 3$, $10 = 2 \cdot 5$ give three consecutive members, so each $n \ge 8$ is a member. The smallest $N$ is 8. In @exr:markov-large-returns, $1 = 2 \cdot 3 - 5$ gives $p = 6$ and $q = 5$, and the bound $q^2 = 25$ is much larger than 8. The exact value $ab - a - b + 1$ for two coprime numbers $a$ and $b$ is a theorem of Sylvester.
:::

::: solution exr:markov-biased-walk
1. A return in $2n$ steps has $n$ steps up and $n$ down, so $P^{2n}(0, 0) = \binom{2n}{n} p^n q^n$. Since $\binom{2n}{n} \le 2^{2n}$, this is at most $(4pq)^n$. Also $1 - 4pq = (p + q)^2 - 4pq = (p - q)^2 > 0$.
2. The series $\sum_n (4pq)^n$ converges, so $\sum_n P^n(0, 0) < \infty$ and 0 is transient. The walk is irreducible, so all states are transient.
3. $X_n$ is a sum of independent steps with the mean $p - q \ne 0$. By the strong law, $\frac{X_n}{n} \to p - q$ with probability 1, so $|X_n| \to \infty$, and the walk visits 0 only finitely often.
:::

::: solution exr:markov-king
The king's walk is the random walk on a graph, so $\pi(u) = \frac{\deg u}{2|E|}$ by @ex:markov-graph-walk. The board has 4 corners of degree 3, 24 edge squares of degree 5 and 36 inner squares of degree 8. The degrees add up to $12 + 120 + 288 = 420$. A corner has $\pi = \frac{3}{420} = \frac{1}{140}$, so by @eq:markov-kac the mean return time is 140 moves.
:::

::: solution exr:markov-restart
The event $A$ is a disjoint union of events $\{X_0 = i_0, \dots, X_m = i_m\}$ with $i_m = i$, one for each path in a set $B$ of paths. Sum @eq:markov-path over these paths:
$$ \mathbb{P}(A \cap \{X_{m+1} = j_1, \dots, X_{m+n} = j_n\}) = \sum_{(i_0, \dots, i_m) \in B} \mu(i_0) P(i_0, i_1) \cdots P(i_{m-1}, i) \cdot P(i, j_1) P(j_1, j_2) \cdots P(j_{n-1}, j_n) . $$
The sum of the first factors is $\mathbb{P}(A)$, and the last factors do not depend on the path. So the left side is $\mathbb{P}(A) \, P(i, j_1) \cdots P(j_{n-1}, j_n)$. Divide by $\mathbb{P}(A)$ and use @eq:markov-path for the chain started at $i$.
:::

::: solution exr:markov-large-returns
By the remark after @def:period, finitely many elements $a_1, \dots, a_r$ of $A$ have the greatest common divisor 1. First we find integers $c_1, \dots, c_r$ with $c_1 a_1 + \dots + c_r a_r = 1$, by induction on $r$. For $r = 1$, $a_1 = 1$ and $c_1 = 1$. For $r \ge 2$, let $g$ be the greatest common divisor of $a_1, \dots, a_{r-1}$. By induction, $g$ is an integer combination of $a_1, \dots, a_{r-1}$. Each common divisor of $g$ and $a_r$ divides all of $a_1, \dots, a_r$, so $\gcd(g, a_r) = 1$, and @thm:bezout gives $x g + y a_r = 1$. Put the combination for $g$ into this equation.

Now let $p$ be the sum of the terms $c_k a_k$ with $c_k > 0$, and let $q$ be minus the sum of the terms with $c_k < 0$. Then $p - q = 1$, and $p \in A$ because $A$ is closed under addition. If $q = 0$, then $p = 1 \in A$, and each $n \ge 1$ is a sum of ones, so $N = 1$ works. Else $q \in A$ too. Let $N = q^2$ and $n \ge N$. Divide: $n = aq + b$ with $0 \le b < q$, so $a \ge q > b$. Then
$$ n = aq + b(p - q) = (a - b) q + b p , $$
a sum of $a - b \ge 1$ copies of $q$ and $b \ge 0$ copies of $p$. So $n \in A$.
:::

::: solution exr:markov-mean-time-eq
By the tail formula (@prop:tail-formula), $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$; this holds also when $H_A$ can be $\infty$, with both sides $\infty$. For $i \notin A$, $\mathbb{P}_i(H_A \ge 1) = 1$, and the first step argument gives $\mathbb{P}_i(H_A \ge m + 1) = \sum_j P(i, j) \mathbb{P}_j(H_A \ge m)$. For $j \in A$ and $m \ge 1$ the last factor is 0, so only the $j \notin A$ count. Add over $m \ge 1$:
$$ k_i = 1 + \sum_{m \ge 1} \sum_{j \notin A} P(i, j) \, \mathbb{P}_j(H_A \ge m) = 1 + \sum_{j \notin A} P(i, j) \, k_j . $$
The order of the sums can change because all terms are nonnegative. For minimality, let $(x_i)$ with values in $[0, \infty]$ satisfy @eq:markov-time-eq. The same induction as in the proof of part 1 shows $x_i \ge \sum_{m=1}^{n} \mathbb{P}_i(H_A \ge m)$ for each $n$: for $i \notin A$,
$$ x_i = 1 + \sum_{j \notin A} P(i, j) \, x_j \ge 1 + \sum_{j \notin A} P(i, j) \sum_{m=1}^{n} \mathbb{P}_j(H_A \ge m) = \sum_{m=1}^{n+1} \mathbb{P}_i(H_A \ge m) . $$
Let $n \to \infty$.
:::

::: solution exr:markov-central-binomial
From $\binom{2n}{n} = \binom{2n-2}{n-1} \frac{(2n)(2n-1)}{n^2}$ we get $a_n = a_{n-1} \frac{2n - 1}{2n}$, and $a_1 = \frac12$. So $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. For the upper bound, $(2k - 1)^2 \le (2k - 1)(2k + 1)$ gives $\left(\frac{2k - 1}{2k}\right)^2 \le \frac{2k - 1}{2k + 1}$, and the product of these fractions over $k = 1, \dots, n$ telescopes to $\frac{1}{2n + 1}$. For the lower bound, $(2k - 1)^2 \ge (2k - 2) \cdot 2k$ gives $\left(\frac{2k - 1}{2k}\right)^2 \ge \frac{k - 1}{k}$ for $k \ge 2$, and
$$ a_n^2 = \frac14 \prod_{k=2}^{n} \left(\frac{2k - 1}{2k}\right)^2 \ge \frac14 \prod_{k=2}^{n} \frac{k - 1}{k} = \frac{1}{4n} . $$
:::

::: solution exr:markov-geometric-tail
For each $i$ choose $m_i$ with $P^{m_i}(i, k) > 0$. Let $m$ be the largest $m_i$, at least 1, and let $\varepsilon$ be the smallest $P^{m_i}(i, k)$. Then $\mathbb{P}_i(H_k \le m) \ge \mathbb{P}_i(X_{m_i} = k) \ge \varepsilon$ for each $i$. Now induct on $t$. The event $\{H_k > tm\}$ is the disjoint union of the events $A_l = \{H_k > tm, X_{tm} = l\}$, and each $A_l$ depends only on $X_0, \dots, X_{tm}$. Given $A_l$, the chain starts again at $l$ by @prop:markov-restart, and it avoids $k$ for $m$ more steps with probability at most $1 - \varepsilon$. So
$$ \mathbb{P}_i(H_k > (t + 1) m) \le \sum_l \mathbb{P}_i(A_l) (1 - \varepsilon) = \mathbb{P}_i(H_k > tm) (1 - \varepsilon) . $$
By the tail formula, $\mathbb{E}_i[H_k] = \sum_{s \ge 0} \mathbb{P}_i(H_k > s)$. Group the $s$ in blocks of $m$: the block $tm \le s < (t + 1) m$ adds at most $m (1 - \varepsilon)^t$, and the geometric series (@prop:ser-geometric) gives the bound $\frac{m}{\varepsilon}$. Finally, by first step analysis, $\mathbb{E}_k[T_k] = 1 + \sum_j P(k, j) \mathbb{E}_j[H_k] \le 1 + \frac{m}{\varepsilon}$.
:::

::: solution exr:markov-tv-formula
Let $B$ be an event. The points of $B$ outside $B^*$ have $\mu(i) - \nu(i) \le 0$, and the points of $B^*$ outside $B$ have $\mu(i) - \nu(i) > 0$. So
$$ \mu(B) - \nu(B) \le \sum_{i \in B \cap B^*} (\mu(i) - \nu(i)) \le \sum_{i \in B^*} (\mu(i) - \nu(i)) = \mu(B^*) - \nu(B^*) . $$
The same argument with the roles of $\mu$ and $\nu$ exchanged gives $\nu(B) - \mu(B) \le \nu(C) - \mu(C)$ for the complement $C$ of $B^*$. Both laws have the total mass 1, so $\nu(C) - \mu(C) = \mu(B^*) - \nu(B^*)$. This proves the first equality, and the event $B^*$ attains the maximum. For the second, $\sum_i |\mu(i) - \nu(i)|$ is the sum over $B^*$ of $\mu(i) - \nu(i)$ plus the sum over $C$ of $\nu(i) - \mu(i)$, and these two sums are equal.
:::

::: solution exr:markov-lean
The set `rowStochastic ℝ n` is a submonoid, so it is closed under products and powers. The general lemmas `mul_mem` and `pow_mem` for submonoids do the work:

```lean
open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (P Q : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (hQ : Q ∈ rowStochastic ℝ n) :
    P * Q ∈ rowStochastic ℝ n :=
  mul_mem hP hQ

example {n : Type*} [Fintype n] [DecidableEq n] (P : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (k : ℕ) :
    P ^ k ∈ rowStochastic ℝ n :=
  pow_mem hP k
```

The second example says that $P^k$ is a transition matrix, as shown after @eq:markov-n-step. Mathlib proves it by induction on $k$: $P^0$ is the identity, which is row stochastic, and $P^{k+1} = P^k P$ is a product of two row stochastic matrices, which is the first example. The proof of the first example is the computation $\sum_j \sum_l P(i, l) Q(l, j) = \sum_l P(i, l) = 1$ after @eq:markov-n-step.
:::

::: solution exr:markov-pagerank-compute
The test `TestPageRankDamping` of the Go package gives these results.

| $d$ | steps | PageRank of the pages 0 to 5 |
| --- | --- | --- |
| $0.5$ | 25 | $0.2389, 0.1532, 0.2502, 0.1220, 0.1138, 0.1220$ |
| $0.85$ | 52 | $0.3347, 0.1747, 0.3381, 0.0526, 0.0473, 0.0526$ |
| $0.99$ | 73 | $0.3949, 0.1978, 0.3951, 0.0042, 0.0038, 0.0042$ |

The pages 3, 4 and 5 get no links from the pages 0, 1 and 2. The surfer reaches them only by a jump, and she then soon follows links back to 0 and 2. As $d$ grows, jumps are rarer, and the share of these pages falls from $0.358$ to $0.012$. The number of steps grows with $d$, but more slowly than the bound $d^n$ of @exr:markov-pagerank-rate suggests: for this web the second largest eigenvalue of $G$ has the modulus about $0.71 d$.
:::

::: solution exr:markov-return-compute
With the seeds of the test `TestReturnFraction`, the fractions are $0.9919$, $0.7351$ and $0.3388$ for $d = 1, 2, 3$. Other seeds give other values within about $0.01$. For $d = 3$ the fraction is close to $0.3405$: a walk in space that comes back usually does so early, and the chance of a first return after $10^4$ steps is small. For $d = 2$ it is far below 1, because the chance of no return by the time $n$ falls only like $\frac{\pi}{\ln n}$. For $d = 1$, a walk of $2m$ steps has no return with the probability $a_m$ (see @exr:markov-biased-walk for the method). With $m = 5000$, $a_{5000} \approx \frac{1}{\sqrt{5000 \pi}} \approx 0.0080$, and the simulation gives $1 - 0.9919 = 0.0081$.
:::

::: solution exr:markov-excursions
Induction on $r$. For $r = 1$ the claim is $\mathbb{P}_k(\tau_1 = l_1) = \mathbb{P}_k(T_k = l_1)$, which is the definition. Let $m = l_1 + \dots + l_r$, and let $A$ be the event $\{L_1 = l_1, \dots, L_r = l_r\}$. It depends only on $X_0, \dots, X_m$, and $A \subset \{X_m = k\}$. If $\mathbb{P}_k(A) > 0$, then by @prop:markov-restart the chain after the time $m$ is the chain started at $k$, so $\mathbb{P}_k(L_{r+1} = l \mid A) = \mathbb{P}_k(T_k = l)$. Multiply by $\mathbb{P}_k(A)$ and use the induction hypothesis. If $\mathbb{P}_k(A) = 0$, both sides of the claim for $r + 1$ are 0.
:::

::: solution exr:markov-coupling-glue
1. $Z_0 = Y_0$, since $T = 0$ means $X_0 = Y_0$, so $Z_0 \sim \nu$. Fix a history $h$ of the pair up to the time $n$. It decides whether $T \le n$. If $T \le n$, then $Z_n = X_n$ and $Z_{n+1} = X_{n+1}$, which has the law $P(X_n, \cdot)$ given $h$. If $T > n$, then $Z_n = Y_n$, and $Z_{n+1} = Y_{n+1}$: if $T = n + 1$, then $X_{n+1} = Y_{n+1}$ anyway. Given $h$, $Y_{n+1}$ has the law $P(Y_n, \cdot)$. So in both cases $\mathbb{P}(Z_{n+1} = z \mid h) = P(Z_n, z)$. Add over the histories $h$ that give the path $z_0, \dots, z_n$ to $Z$: $\mathbb{P}(Z_0 = z_0, \dots, Z_{n+1} = z_{n+1}) = \mathbb{P}(Z_0 = z_0, \dots, Z_n = z_n) P(z_n, z_{n+1})$. By induction this is @eq:markov-path, and $Z$ is a chain from $\nu$ by @prop:markov-path.
2. $(X_n, Z_n)$ is a coupling of $\mu P^n$ and $\nu P^n$, and $X_n \ne Z_n$ only if $n < T$. By @lem:coupling-inequality, $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$.
:::

::: solution exr:markov-pagerank-rate
1. $\mu U(j) = \sum_i \mu(i) \frac1m = \frac1m$ for each law $\mu$. So $\mu U = \nu U$, and $\mu G - \nu G = (1 - d)(\mu U - \nu U) + d (\mu - \nu) Q = d (\mu - \nu) Q$. The rows of $G$ for pages with no links are uniform, and they fit this form with a uniform row of $Q$.
2. $\sum_j \left|\sum_i (\mu(i) - \nu(i)) Q(i, j)\right| \le \sum_j \sum_i |\mu(i) - \nu(i)| Q(i, j) = \sum_i |\mu(i) - \nu(i)|$, by the triangle inequality and the row sums of $Q$.
3. By parts 1 and 2, $\sum_j |\mu G(j) - \nu G(j)| \le d \sum_i |\mu(i) - \nu(i)|$. Apply this $n$ times with $\nu = \pi$, $\pi G = \pi$: $d_{TV}(\mu G^n, \pi) \le d^n \, d_{TV}(\mu, \pi) \le d^n$.
:::

::: solution exr:markov-tree-reversible
Fix a root $r$ and set $\pi(r) = 1$. For a vertex $v \ne r$, let $u$ be the vertex before $v$ on the unique path from $r$ to $v$, and set $\pi(v) = \pi(u) \frac{P(u, v)}{P(v, u)}$, which is positive. Then @eq:markov-detailed-balance holds for each edge of the tree, by the construction. For a pair $i \ne j$ that is not an edge, $P(i, j) = P(j, i) = 0$, and both sides are 0. For $i = j$ the two sides are equal. Divide by $\sum_v \pi(v)$ to get a law. It satisfies detailed balance, so the chain is reversible. The gambler's ruin and the Ehrenfest chain are examples: their graph is a path, which is a tree.
:::

::: solution exr:markov-polya-three
1. The term for $(i - 1, j + 1, k)$ divided by the term for $(i, j, k)$ is $\frac{i}{j + 1}$, which is larger than 1 if $i \ge j + 2$. So a largest term has its three numbers within 1 of each other.
2. Take $n = 3m$ first. By Stirling's formula, $\frac{(3m)!}{(m!)^3} 3^{-3m} \sim \frac{\sqrt{2\pi \cdot 3m}}{(2\pi m)^{3/2}} = \frac{\sqrt3}{2\pi m}$, so $n Q_n \to \frac{3\sqrt3}{2\pi}$ along $n = 3m$. For $n = 3m + 1$ the largest term is at $(m + 1, m, m)$, and it is the term for $3m$ times $\frac{3m + 1}{3(m + 1)}$. For $n = 3m + 2$ it is at $(m + 1, m + 1, m)$, and it is the term for $3m$ times $\frac{(3m + 1)(3m + 2)}{9 (m + 1)^2}$. Both factors tend to 1. So $n Q_n$ converges along each class of $n$ modulo 3, and it is bounded: $Q_n \le \frac{c}{n}$.
3. $P^{2n}(0, 0) \le a_n Q_n \le \frac{1}{\sqrt{2n + 1}} \cdot \frac{c}{n} \le \frac{c}{n^{3/2}}$, and $\sum n^{-3/2}$ converges (@prop:p-series).
4. On $\mathbb{Z}^4$, $P^{2n}(0, 0) = \sum_{i+j+k+l=n} \frac{(2n)!}{(i! j! k! l!)^2} 8^{-2n} = a_n \sum \left(\frac{n!}{i! j! k! l!} 4^{-n}\right)^2$. The largest term of the four-box law is of the order $n^{-3/2}$ by the same argument, so $P^{2n}(0, 0) \le c \, n^{-2}$, and the series converges.
:::
