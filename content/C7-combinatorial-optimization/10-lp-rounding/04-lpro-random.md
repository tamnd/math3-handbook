---
title: Rounding with a coin
---

Take two switches $x$ and $y$ and four wishes: "$x$ or $y$", "$x$ or not $y$", "not $x$ or $y$", "not $x$ or not $y$". Each position of the switches breaks exactly one wish. If both are on, the last wish fails. So at most three of the four wishes can be satisfied, and every position satisfies three. For hundreds of switches and thousands of wishes, how do we find a good position?

::: definition def:lpro-max-sat (Maximum satisfiability) {lean="none: Mathlib has no optimization problem for formulas"}
Given are Boolean variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$ with weights $w_1, \dots, w_m \ge 0$. A clause is a nonempty set of literals $x_i$ or $\neg x_i$, joined by "or", in which no variable occurs twice. The **maximum satisfiability problem** asks for truth values such that the satisfied clauses have the largest total weight.
:::

The condition on the clauses is only for order. A clause with $x_i$ and $\neg x_i$ is always true, so we count its weight and delete it. An empty clause is never true, and we delete it too. If all clauses can be true together, the formula is satisfiable, and to decide this is NP-complete.

## A fair coin

Throw a fair coin for each variable. A clause with $k$ literals is false only if all $k$ coins fall against it. This has the probability $2^{-k}$. So the clause is true with the probability $1 - 2^{-k}$, which is at least $\frac12$. The expected value of a sum is the sum of the expected values (@thm:linearity-expectation-finite). So the expected weight of the true clauses is
$$ \sum_{j=1}^{m} w_j \bigl( 1 - 2^{-k_j} \bigr) \ge \frac12 \sum_{j=1}^{m} w_j , $$ {#eq:lpro-fair}
where $k_j$ is the number of literals of $C_j$. The coin does not look at the clauses at all, and it reaches the ratio $\frac12$ in the expected value. Long clauses are easy for it. A clause with a single literal is the bad case.

## The program as a coin

Let $P_j$ be the set of the $i$ for which $x_i$ is in $C_j$, and $N_j$ the set of the $i$ for which $\neg x_i$ is in $C_j$. The program has a number $y_i$ for each variable and a number $z_j$ for each clause:
$$ \max \sum_{j} w_j z_j \quad \text{subject to} \quad \sum_{i \in P_j} y_i + \sum_{i \in N_j} (1 - y_i) \ge z_j , \quad 0 \le y_i \le 1, \quad 0 \le z_j \le 1 . $$ {#eq:lpro-sat-program}
Truth values give a feasible point: put $y_i = 1$ for true, $y_i = 0$ for false, and $z_j = 1$ for a true clause. So the value $L$ of the program is an *upper* bound for the optimum. For the four wishes the program chooses $y = (\frac12, \frac12)$ and $z = (1, 1, 1, 1)$. Its value is 4, and the optimum is 3.

Rounding with a border at $\frac12$ would be a bad idea here, because nothing speaks for one of the two sides. Instead we read $y_i$ as a probability. Let $x_i$ be true with the probability $y_i$, independently for all $i$. If the program is sure and says $y_i = 1$, the coin always says true. If the program hesitates, the coin decides. This is called **randomized rounding**.

How good is this coin for a clause with $k$ literals? Let $q_1, \dots, q_k$ be the probabilities that its literals are true, which are $y_i$ or $1 - y_i$. The program has $q_1 + \dots + q_k \ge z_j$. If $z_j = 1$ and $k = 1$, the clause is true for sure. If $k = 2$, the worst case is $q = (\frac12, \frac12)$ with the probability $\frac34$. For large $k$ the worst case has $q_l = \frac1k$, and the probability is near $1 - \frac1e \approx 0.632$. Short clauses are easy for this coin. So the two coins have opposite strengths, as the table and @fig:lpro-coins show.

| $k$ | Fair coin | Coin of the program | Mean |
| ---: | ---: | ---: | ---: |
| 1 | 0.5000 | 1.0000 | 0.7500 |
| 2 | 0.7500 | 0.7500 | 0.7500 |
| 3 | 0.8750 | 0.7037 | 0.7894 |
| 4 | 0.9375 | 0.6836 | 0.8105 |
| 5 | 0.9688 | 0.6723 | 0.8205 |

::: figure fig:lpro-coins {fig=c7-lpro-coins width=0.9}
Lower bounds for the probability that a clause with $k$ literals is true, for $z_j = 1$. The dashed line with squares is the fair coin, $1 - 2^{-k}$. The dotted line with triangles is the coin of the program, $1 - (1 - \frac1k)^k$. The solid line with circles is the mean of both. It is never below the thin line at $\frac34$.
:::

::: theorem thm:lpro-max-sat (The better of two coins) {lean="none: Mathlib has no optimization problem for formulas; checked by the Go tests"}
Let $C_1, \dots, C_m$ be clauses as in @def:lpro-max-sat, with weights $w_j \ge 0$. Let $(y, z)$ be an optimal solution of @eq:lpro-sat-program, and $L$ its value.

1. With fair coins, the expected weight of the true clauses is at least $\frac12 \sum_j w_j \ge \frac12 L$.
2. With the probabilities $y_i$, a clause with $k$ literals is true with a probability of at least $\bigl( 1 - (1 - \frac1k)^k \bigr) z_j$. The expected weight of the true clauses is at least $(1 - \frac1e) L$.
3. One of these two expected values is at least $\frac34 L$. If we run both and keep the better result, the expected weight is at least $\frac34 L$.
:::

::: proof
*Part 1* is @eq:lpro-fair, together with $z_j \le 1$.

*Part 2.* The coins are independent and the clause has $k$ different variables. So it is false with the probability $\prod_{l} (1 - q_l)$. The geometric mean of numbers that are not negative is at most the arithmetic mean, and $\sum_l q_l \ge z_j$. Hence
$$ \prod_{l=1}^{k} (1 - q_l) \le \Bigl( \frac1k \sum_{l=1}^{k} (1 - q_l) \Bigr)^k \le \Bigl( 1 - \frac{z_j}{k} \Bigr)^k . $$
The function $g(z) = 1 - (1 - \frac zk)^k$ is concave on $[0, 1]$, because its derivative $(1 - \frac zk)^{k-1}$ does not increase. A concave function lies above the chord between two of its points. With $g(0) = 0$ this says $g(z) \ge z \, g(1)$, which is the first claim. For the second one, $1 - t \le e^{-t}$ gives $(1 - \frac1k)^k \le e^{-1}$. Now add over all clauses.

*Part 3.* Let $a_k = 1 - 2^{-k}$ and $b_k = 1 - (1 - \frac1k)^k$. The mean of the two expected values is at least $\sum_j w_j \frac{a_k + b_k}{2} z_j$ with $k = k_j$, where we used $a_k \ge a_k z_j$. For $k = 1$ we have $a_1 + b_1 = \frac12 + 1 = \frac32$, and for $k = 2$ we have $a_2 + b_2 = \frac34 + \frac34 = \frac32$. For $k \ge 3$ we have $a_k + b_k \ge \frac78 + 1 - \frac1e > 1.5$. So the mean is at least $\frac34 L$, and the larger one of the two values is at least the mean. The weight of the better result is in each case at least the mean of the two weights, so its expected value is at least $\frac34 L$ too.
:::

The four wishes show that $\frac34$ is the limit for a proof against $L$: there $\operatorname{opt} = 3 = \frac34 L$.

## Without the coin

An expected value is not a promise for one run. A bad day is possible. We can throw again, and after some runs a result near the expected value is likely. But there is a method that needs no luck. It uses only this: *some* outcome is at least as good as the expected value, and we can compute expected values.

Let $\mathbb{E}(p)$ be the expected weight if $x_i$ is true with the probability $p_i$, independently. We have a formula for it, with $q_l = p_i$ or $q_l = 1 - p_i$ for the literals of the clause $C_j$:
$$ \mathbb{E}(p) = \sum_{j=1}^{m} w_j \Bigl( 1 - \prod_{l \in C_j} (1 - q_l) \Bigr) . $$ {#eq:lpro-expected}
Now decide $x_1$. Compute $\mathbb{E}$ for $p_1 = 1$ and for $p_1 = 0$, take the larger one, and go on with $x_2$.

```go file=examples/C7/approx/sat.go region=decide
q := append([]*big.Rat(nil), p...)
for v := range q {
    q[v] = rat(1)
    yes := Expected(clauses, q)
    q[v] = rat(0)
    no := Expected(clauses, q)
    if yes.Cmp(no) >= 0 {
        q[v] = rat(1)
    }
    values = append(values, q[v].Sign() > 0)
}
```

::: proposition prop:lpro-derandomize (Removing the coin) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Let $p_1, \dots, p_n \in [0, 1]$. The method above ends with truth values whose clauses have at least the weight $\mathbb{E}(p)$. If we recompute only the clauses that contain the variable, it needs $O(n + \sum_j k_j)$ operations on numbers. For rational $p_i$ and $w_j$, exact arithmetic runs in polynomial time.
:::

::: proof
The formula @eq:lpro-expected is linear in each single $p_i$, since no variable occurs twice in a clause. So with the other probabilities fixed,
$$ \mathbb{E}(p) = p_i \mathbb{E}(p \text{ with } p_i = 1) + (1 - p_i) \mathbb{E}(p \text{ with } p_i = 0) . $$
These two numbers are the conditional expected values for "$x_i$ is true" and "$x_i$ is false". Their weighted mean is $\mathbb{E}(p)$, so the larger one is at least $\mathbb{E}(p)$. The value never goes down. After $n$ steps all $p_i$ are 0 or 1, and $\mathbb{E}$ is the weight of the true clauses.

*The time.* For each clause keep the product of the factors of all literals that are already decided, and the product of the others from right to left in the order of the variables. These products take $O(\sum_j k_j)$ operations. When $x_i$ is decided, each clause with $x_i$ needs a constant number of operations. A product of rational numbers has at most as many digits as its factors together, up to a constant factor. So all numbers stay polynomially long.
:::

With the fair coin this gives an algorithm that uses no program and no luck, and it always reaches $\frac12 \sum_j w_j$. If we also solve @eq:lpro-sat-program exactly, use its $y$ as probabilities, and keep the better one of the two results, we always reach $\frac34 L$. The listing recomputes all clauses in each step, which is slower and shorter to read.

::: example ex:lpro-four-clauses (The four wishes)
Start with $p = (\frac12, \frac12)$ and $\mathbb{E}(p) = 4 \cdot \frac34 = 3$. If $x$ is true, the first two clauses are true, and the others are true with the probability $\frac12$. This gives $1 + 1 + \frac12 + \frac12 = 3$, and "$x$ is false" gives 3 too. Take $x$ true. Then $y$ true gives $1 + 1 + 1 + 0 = 3$. We end with three true clauses.
:::

The method works whenever the conditional expected values can be computed, or replaced by bounds that behave in the same way. Set cover has a coin too: throw the coins with the probabilities $x_i$ about $\ln n$ times, and repair what is still not covered (@exr:lpro-set-coins). For many paths in one network, the coin gives small loads on all arcs at the same time (@exr:lpro-routing).

::: check chk:lpro-random
1. Three clauses are given: $x$, $\neg x$ and "$x$ or $y$", with the weights 2, 1, 1. Find the optimum, the value of the fair coin, and the program's value $L$.
2. A formula has seven clauses with three literals each. Use the fair coin to show that all seven can be true together.
3. In part 2 of the proof, where do we need that the coins are independent?
4. All clauses have at least two literals. Which ratio does the fair coin have?
:::
