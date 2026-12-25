---
title: A finite parameter set
---

Let $\Theta = \{\theta_1, \ldots, \theta_k\}$. A prior is then a vector $\pi = (\pi_1, \ldots, \pi_k)$ of numbers $\pi_i \ge 0$ with the sum $1$, and a rule has $k$ risks. So we can draw all rules as points in $\mathbb{R}^k$.

## The risk set

The *risk vector* of a rule $\delta$ is $(R(\theta_1, \delta), \ldots, R(\theta_k, \delta))$. The **risk set** $S$ is the set of the risk vectors of all rules, randomized or not, whose $k$ risks are finite. We suppose that there is at least one such rule, and call it $\delta_0$.

The set $S \subseteq [0, \infty)^k$ is convex. Let $\delta$ and $\delta'$ have the risk vectors $s$ and $s'$, and let $0 \le t \le 1$. The kernel $t \, \delta(x, \cdot) + (1 - t) \, \delta'(x, \cdot)$ is the rule that chooses $\delta$ with the chance $t$ and $\delta'$ with the chance $1 - t$. Its risk vector is $t s + (1 - t) s'$. This is the reason for randomized rules.

The Bayes risk of a rule with the risk vector $s$ is $\langle \pi, s \rangle = \sum_i \pi_i s_i$. If some $\pi_i$ are $0$, a rule with an infinite risk at $\theta_i$ can have a finite Bayes risk, and it has no point in $S$. The next lemma says that this does not matter.

::: lemma lem:dcsn-risk-set (Bayes risks from the risk set) {lean="none: a statement about the risk set, which Mathlib does not have"}
For each prior $\pi$ on $\Theta$ we have $r(\pi) = \inf_{s \in S} \, \langle \pi, s \rangle$.
:::

::: proof
The left side is an infimum over more rules, so it is at most the right side. Let $\delta$ be a rule with $r(\pi, \delta) < \infty$. For $N \ge 1$ let $T_N$ be the set of all $a \in A$ with $\max_i L(\theta_i, a) \le N$. Let $\delta_N$ draw $a$ from $\delta(x, \cdot)$, use it if $a \in T_N$, and otherwise draw a new action from $\delta_0(x, \cdot)$. Then
$$ R(\theta_i, \delta_N) = \int \int_{T_N} L(\theta_i, a) \, \delta(x, da) \, P_{\theta_i}(dx) + \int \delta(x, A \setminus T_N) \int L(\theta_i, a) \, \delta_0(x, da) \, P_{\theta_i}(dx) . $$
This is at most $N + R(\theta_i, \delta_0) < \infty$, so $\delta_N$ has a risk vector in $S$. Let $N \to \infty$. All losses are finite, so the sets $A \setminus T_N$ decrease to the empty set. The first term is at most $R(\theta_i, \delta)$, and the second one tends to $0$ by dominated convergence. Add over the $i$ with $\pi_i > 0$: the limit superior of $r(\pi, \delta_N)$ is at most $r(\pi, \delta)$.
:::

## The minimax theorem

Let $V = \inf_\delta \max_i R(\theta_i, \delta)$ be the smallest largest risk. By @eq:dcsn-prior-bound every prior has $r(\pi) \le V$.

::: theorem thm:dcsn-minimax-finite (Minimax theorem for a finite parameter set) {lean="none: Mathlib has only the inequality ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk"}
Let $\Theta$ be finite, and let some rule have finite risks.

1. There is a prior $\pi^*$ with $r(\pi^*) = V$. So $V = \max_\pi r(\pi)$, and $\pi^*$ is least favorable.
2. If $S$ is closed, then a minimax rule exists. Each minimax rule is a Bayes rule for $\pi^*$.
:::

::: proof
*Part 1.* Let $Q = \{y \in \mathbb{R}^k : y_i < V \text{ for all } i\}$. This set is open, convex and not empty. It does not meet $S$, because no rule has a largest risk below $V$. By @thm:hahn-separation-open there are a vector $w \ne 0$ and a number $c$ with
$$ \langle w, y \rangle < c \le \langle w, s \rangle \qquad \text{for all } y \in Q , \ s \in S . $$ {#eq:dcsn-separate}
A coordinate of $y \in Q$ can go to $-\infty$ while the others stay fixed. So no $w_i$ is negative. Divide by $\sum_i w_i > 0$. Then $w$ is a prior $\pi^*$. Let $y \to (V, \ldots, V)$ in @eq:dcsn-separate. This gives $V \le c \le \langle \pi^*, s \rangle$ for all $s \in S$, and $r(\pi^*) \ge V$ by @lem:dcsn-risk-set.

*Part 2.* Choose $s^{(1)}, s^{(2)}, \ldots$ in $S$ with $\max_i s^{(m)}_i \to V$. These points lie in a bounded part of $[0, \infty)^k$. By @thm:bolzano-weierstrass-rn a subsequence converges, and its limit $s$ lies in $S$ with $\max_i s_i = V$. A rule with the risk vector $s$ is minimax. If $\delta$ is any minimax rule, then $r(\pi^*, \delta) \le \max_i R(\theta_i, \delta) = V = r(\pi^*)$, so $\delta$ is a Bayes rule for $\pi^*$.
:::

If $\mathcal{X}$ and $A$ are finite, then a randomized rule is a finite table of probabilities. The tables form a compact convex set, and the risk vector is a linear function of the table. So $S$ is compact, and it is the convex hull of the risk vectors of the finitely many nonrandomized rules. In general $S$ need not be closed, and then a minimax rule can be missing (@exr:dcsn-not-closed).

::: example ex:dcsn-coin (Two coins, three tosses)
A coin has the chance $\frac13$ or $\frac23$ of heads. We toss it three times, count the heads $X$, and name one of the two. A wrong answer costs $1$. A Bayes rule compares the two likelihoods, so it says $\frac23$ if $X$ is large. The rules "say $\frac23$ if $X \ge m$" for $m = 0, 1, 2, 3, 4$ have the risk vectors
$$ (1, 0) , \quad \Big( \frac{19}{27}, \frac{1}{27} \Big) , \quad \Big( \frac{7}{27}, \frac{7}{27} \Big) , \quad \Big( \frac{1}{27}, \frac{19}{27} \Big) , \quad (0, 1) . $$
These are the corners on the lower left side of $S$ in @fig:dcsn-risk-set (a). The rule with $m = 2$ has equal risks, and it is the Bayes rule for the prior $(\frac12, \frac12)$. By @thm:dcsn-minimax it is minimax, and the value is $V = \frac{7}{27}$.

Now let the two chances be $\frac12$ and $\frac34$. The rule with $m = 2$ has the risks $(\frac12, \frac{10}{64})$, and the rule with $m = 3$ has $(\frac18, \frac{37}{64})$. No nonrandomized rule of this kind has equal risks. The segment between the two points meets the diagonal, as in @fig:dcsn-risk-set (b). The minimax rule uses $m = 3$ with the chance $\frac{22}{51}$ and $m = 2$ otherwise. Both risks are $\frac{23}{68} = 0.338$. The line through the segment is orthogonal to $\pi^* = (\frac{9}{17}, \frac{8}{17})$, the least favorable prior.
:::

::: figure fig:dcsn-risk-set {fig=p7-dcsn-risk-set width=1.0 panels=2}
The risk set $S$ (shaded) for two coins and three tosses. The square below the value touches $S$, and a line separates the two sets. (a) The chances $\frac13$ and $\frac23$: they touch at the corner $(\frac{7}{27}, \frac{7}{27})$. (b) The chances $\frac12$ and $\frac34$: they touch at the point $(\frac{23}{68}, \frac{23}{68})$ inside an edge, so the minimax rule is randomized.
:::

## Every admissible rule is a Bayes rule

A set $\mathcal{C}$ of rules is a **complete class** if for every rule outside $\mathcal{C}$ there is a better rule in $\mathcal{C}$. Then we can forget all rules outside $\mathcal{C}$. A complete class is *minimal* if no smaller part of it is complete. Every complete class contains all admissible rules, because no rule is better than an admissible one.

::: theorem thm:dcsn-complete-class (Complete class theorem for a finite parameter set) {lean="none: Mathlib has no admissible rules and no risk set"}
Let $\Theta$ be finite.

1. Each admissible rule with finite risks is a Bayes rule for some prior.
2. Suppose that all rules have finite risks and that $S$ is closed. Then the admissible rules form a complete class, which is minimal. So the Bayes rules form a complete class too.
:::

::: proof
*Part 1.* Let $\delta$ be admissible with the risk vector $s \in S$, and let $Q = \{y : y_i < s_i \text{ for all } i\}$. A point of $Q \cap S$ would belong to a better rule. So the two sets are disjoint. As in the last proof there is a prior $\pi$ with $\langle \pi, s \rangle \le \langle \pi, s' \rangle$ for all $s' \in S$. By @lem:dcsn-risk-set $\delta$ is a Bayes rule for $\pi$.

*Part 2.* Let $\delta$ be inadmissible with the risk vector $s$. The set $K = \{s' \in S : s'_i \le s_i \text{ for all } i\}$ is closed, bounded and not empty. So the sum of the coordinates has a least value on $K$, at some $s^*$ (@thm:bolzano-weierstrass-rn). Let $\delta^*$ have the risk vector $s^*$. A better rule than $\delta^*$ would have its risk vector in $K$ with a smaller sum, which is impossible. So $\delta^*$ is admissible. Then $s^* \ne s$, since $\delta$ is not admissible, and $\delta^*$ is better than $\delta$. This proves that the admissible rules form a complete class. Every complete class contains them, so it is minimal. The last statement follows from part 1.
:::

The converse of part 1 is false for priors with zeros.

::: example ex:dcsn-zero-prior (A Bayes rule that is not admissible)
On three points let $P_1 = (\frac12, \frac12, 0)$ and $P_2 = (0, \frac12, \frac12)$, with the loss $0$ or $1$. For the prior $(1, 0)$ the rule that always says $1$ is a Bayes rule. Its risk vector is $(0, 1)$. The rule that says $2$ only at the third point has the risk vector $(0, \frac12)$, so it is better. If all $\pi_i$ are positive, a Bayes rule with a finite Bayes risk is admissible, because a better rule has a smaller Bayes risk.
:::

The first theorems of this kind are due to Abraham Wald [@wald1949]. For an infinite $\Theta$ the statement needs limits of Bayes rules or measures with infinite mass, as for the mean of normal data.

::: check chk:dcsn-finite
1. In @ex:dcsn-coin (a), find a prior for which the rules with $m = 2$ and $m = 3$ are both Bayes rules.
2. Where in the picture are the rules with $S$-points on the upper right side of $S$? Which rule belongs to the point $(1, 1)$?
3. Two laws $P_1 \ne P_2$ have disjoint supports. What are $S$, $V$ and the least favorable priors for the loss $0$ or $1$?
:::
