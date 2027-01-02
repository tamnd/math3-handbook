---
title: Partial rejection sampling
---

The resampling algorithm finds a good assignment, but its output is not uniform among the good assignments. This section changes it a little, so that on a class of instances its output has exactly the law of the variables given that no event happens. The method is due to Guo, Jerrum and Liu [@guojerrumliu2019].

We work in the setting of @def:lll-resampling. Let $\mu$ be the law of $(X_1, \dots, X_m)$, a product measure. For an assignment $\sigma$ of values to all variables, let

$$
\operatorname{occ}(\sigma) = \{\, i \in [n] : \sigma \in A_i \,\}
$$

be the set of the events that occur at $\sigma$. For a set $I$ of events let $S(I) = \bigcup_{i \in I} S_i$ be the set of their variables, and let $\Gamma[I] = I \cup \bigcup_{i \in I} \Gamma(i)$ be the set of the events near some event of $I$.

## Extremal instances

::: definition def:alll-extremal (Extremal instance) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
The events $A_1, \dots, A_n$ form an **extremal instance** if $A_i \cap A_j = \emptyset$ for all $i$ and all $j \in \Gamma(i)$: two events that share a variable never occur together.
:::

The ring formula is extremal, as @ex:alll-ring shows. In an extremal instance, $\operatorname{occ}(\sigma)$ is always an independent set of the dependency graph $G$. Then the law of $\operatorname{occ}(\sigma)$ is given by Shearer's numbers of @sec:alll-beyond, with $p_i = \mathbb{P}(A_i)$.

For each $I \subseteq [n]$, $\mu(\operatorname{occ} = I) = q_I$. To see this, write the indicator of the event as a product and expand it:

$$
\begin{aligned} \mathbf{1}[\operatorname{occ}(\sigma) = I] &= \prod_{i \in I} \mathbf{1}_{A_i} \prod_{j \notin I} \big(1 - \mathbf{1}_{A_j}\big) \\ &= \sum_{J \supseteq I} (-1)^{|J| - |I|} \prod_{j \in J} \mathbf{1}_{A_j}. \end{aligned}
$$

Take the mean of each term. If $J$ is not independent, two events of $J$ are neighbours, they never occur together, and the term is $0$. If $J$ is independent, the events of $J$ depend on disjoint sets of variables, so they are independent, and the mean is $\prod_{j \in J} p_j$. The sum is $q_I$. In particular every $q_I$ is at least $0$, and $\mu(\text{no event occurs}) = q_\emptyset$: Shearer's bound @eq:alll-shearer holds with equality. For the ring this is $577/2048$, as in @ex:alll-ring.

## The algorithm

::: algorithm alg:alll-prs (Partial rejection sampling) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Input: an extremal instance. Output: an assignment $\sigma$ at which no event occurs.

1. Draw each $X_v$ from its law, independently.
2. While $I = \operatorname{occ}(\sigma)$ is not empty, draw new values of all $X_v$ with $v \in S(I)$, from their laws and independently of all earlier draws. Each pass is a round.
3. Return $\sigma$.
:::

This is a Las Vegas algorithm: its output is always good, and its number of rounds is random. Guo, Jerrum and Liu call it **partial rejection sampling**, a name due to Cohn, Pemantle and Propp [@guojerrumliu2019]. Plain rejection sampling draws all variables again. This algorithm draws again only the variables of the events that occur. For an extremal instance the set $\operatorname{occ}(\sigma)$ is independent, so a round is the parallel step of @rem:alll-parallel with the largest possible set. In the program, an `Instance` gives the domain of each variable and the events, and `Resample` returns the variables of the events that occur.

```go file=examples/D15/lll/lll.go region=prs
// PRS draws all variables. While some event happens, it draws again all variables of all events that happen.
// It returns the final values, the number of rounds and the number of resampled events.
func PRS(in *Instance, r *rand.Rand) (x []int, rounds, events int) {
    x = make([]int, len(in.Dom))
    for i := range x {
        x[i] = r.IntN(in.Dom[i])
    }
    for {
        vars, bad := in.Resample(x)
        if bad == 0 {
            return x, rounds, events
        }
        rounds++
        events += bad
        for _, i := range vars {
            x[i] = r.IntN(in.Dom[i])
        }
    }
}
```

::: theorem thm:alll-prs-extremal (Exact sampling on extremal instances) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let the events form an extremal instance with $q = \mu(\text{no event occurs}) > 0$, and let $L$ be the number of rounds of @alg:alll-prs. Then $\mathbb{P}(L > t) \le (1 - q)^t$ for all $t \ge 0$, and $\mathbb{E}\,L \le 1/q$. The output has the law $\mu(\,\cdot \mid \text{no event occurs})$, and it is independent of $L$.
:::

The proof has four steps.

1. Split the event $\operatorname{occ} = I$ into a part on the variables $S(I)$ and a part on the other variables.
2. Show that after a round from a state with $\operatorname{occ} = I$, the state has the law $\mu(\,\cdot \mid B_I)$ for an event $B_I$ on the other variables.
3. Show by induction on the rounds that, given the sets of occurring events so far, the state has the law $\mu(\,\cdot \mid \operatorname{occ} = I)$, where $I$ is the last of these sets.
4. Bound the probability that a round is the last one.

::: proof
Step 1. Let $I$ be a nonempty independent set, put $U = S(I)$, and let $W$ be the set of the other variables. Write $\sigma = (\sigma_U, \sigma_W)$. Let $E_I$ be the event that all $A_i$ with $i \in I$ occur; it depends only on $\sigma_U$. Let $B_I$ be the event that no $A_j$ with $j \notin \Gamma[I]$ occurs. Such a $j$ shares no variable with the events of $I$, so $B_I$ depends only on $\sigma_W$. We claim that $\{\operatorname{occ} = I\} = E_I \cap B_I$. If $\sigma \in E_I \cap B_I$, the events of $I$ occur and no event outside $\Gamma[I]$ occurs. An event $j \in \Gamma[I] \setminus I$ is a neighbour of some $i \in I$, and $A_i$ occurs, so $A_j$ does not occur, since the instance is extremal. So $\operatorname{occ}(\sigma) = I$. The other inclusion is clear from the definitions.

Step 2. Since $\mu$ is a product measure and $E_I$ and $B_I$ depend on disjoint sets of variables, $\mu(\,\cdot \mid E_I \cap B_I)$ is the product of $\mu_U(\,\cdot \mid E_I)$ and $\mu_W(\,\cdot \mid B_I)$. Suppose that the state has this law. The round draws $\sigma_U$ again from $\mu_U$, independently, and it keeps $\sigma_W$. So the new state has the law $\mu_U \otimes \mu_W(\,\cdot \mid B_I) = \mu(\,\cdot \mid B_I)$.

Step 3. Let $\sigma_0, \sigma_1, \dots$ be the states at the start and after each round, and let $I_\ell = \operatorname{occ}(\sigma_\ell)$. We show by induction on $\ell$: given $I_0, \dots, I_\ell$, the state $\sigma_\ell$ has the law $\mu(\,\cdot \mid \operatorname{occ} = I_\ell)$. For $\ell = 0$ this holds, since $\sigma_0$ has the law $\mu$. Let it hold for $\ell$, with $I = I_\ell \ne \emptyset$. By step 2, given $I_0, \dots, I_\ell$, the state $\sigma_{\ell+1}$ has the law $\mu(\,\cdot \mid B_I)$. Every $\sigma \in B_I$ has $\operatorname{occ}(\sigma) \subseteq \Gamma[I]$. So for each $J$ that can occur next, $J \subseteq \Gamma[I]$ and $\{\operatorname{occ} = J\} \subseteq B_I$. Hence $\mu(\,\cdot \mid B_I)$, given $\operatorname{occ} = J$, is $\mu(\,\cdot \mid \operatorname{occ} = J)$. This is the claim for $\ell + 1$. When the algorithm stops, the last set is empty. So given any history, the output has the law $\mu(\,\cdot \mid \operatorname{occ} = \emptyset)$. This law does not depend on the history, so the output is independent of the history, and in particular of $L$.

Step 4. Given $I_0, \dots, I_\ell$ with $I = I_\ell \ne \emptyset$, the next round is the last one with the probability

$$
\mu(\operatorname{occ} = \emptyset \mid B_I) = \frac{\mu(\operatorname{occ} = \emptyset)}{\mu(B_I)} = \frac{q}{\mu(B_I)} \ge q,
$$

since $\{\operatorname{occ} = \emptyset\} \subseteq B_I$. So $\mathbb{P}(L > 0) = 1 - q$, and $\mathbb{P}(L > t + 1 \mid L > t) \le 1 - q$ for every history. By induction $\mathbb{P}(L > t) \le (1 - q)^t$, and $\mathbb{E}\,L = \sum_{t \ge 0} \mathbb{P}(L > t) \le 1/q$.
:::

The bound on $L$ is the bound of plain rejection sampling, which also succeeds with the probability $q$ in each try. The gain is in the work per round, which is small when few events occur. Guo, Jerrum and Liu also find the exact mean of this work.

::: theorem thm:alll-prs-time (The mean number of resampled events) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let the events form an extremal instance with $q_\emptyset > 0$. Then the mean of the total number of resampled events, $\sum_{\ell} |I_\ell|$ over all rounds, is exactly $\sum_{i=1}^{n} q_i / q_\emptyset$.
:::

This is Theorem 13 of [@guojerrumliu2019]; we do not prove it. So on extremal instances the bound of @thm:alll-kolipaka-szegedy is the exact cost of partial rejection sampling.

::: example ex:alll-ring-uniform (Uniform solutions of the ring)
Run @alg:alll-prs on the ring formula. In each round it draws new values for the variables of all false clauses at once. By @thm:alll-prs-extremal the output is uniform on the $18464$ satisfying assignments. The number of rounds has $\mathbb{P}(L > t) \le (1471/2048)^t$ and $\mathbb{E}\,L \le 2048/577 \approx 3.55$. By @thm:alll-prs-time the mean number of resampled clauses is exactly $956/577 \approx 1.657$.
:::

The program `TestPRSLaw` checks @thm:alll-prs-extremal without simulation on small instances. For a finite instance it computes the exact law of the output by a linear system over the rationals, and it compares this law with the uniform law on the good assignments. @sec:alll-sink-free gives the instances.

::: check chk:alll-prs

1. Is the formula $(x_1 \vee x_2) \wedge (\neg x_2 \vee x_3)$ an extremal instance, with the events "the clause is false"? Is $(x_1 \vee x_2) \wedge (x_2 \vee x_3)$ one?
:::
