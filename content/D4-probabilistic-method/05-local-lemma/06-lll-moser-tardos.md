---
title: The algorithm of Moser and Tardos
---

The bound @eq:lll-product is often exponentially small in the number $n$ of events. If the probability of a good point is that small, then random trials until success take exponentially long on average. J. Beck gave the first fast algorithm in 1991, under a stronger condition than that of the lemma [@beck1991]. In 2010 R. A. Moser and G. Tardos found an algorithm that works under the condition of @thm:lll-general itself [@mosertardos2010].

## The resampling algorithm

The algorithm works in the setting of @lem:lll-variables: the events depend on independent variables.

::: definition def:lll-resampling (Setting of the resampling algorithm) {lean="none: the resampling algorithm is a random process, which is not modeled"}
Let $X_1, \dots, X_m$ be independent random variables, each with finitely many values. For each $i \in [n]$ let $S_i \subseteq [m]$ be nonempty, and let $A_i$ be an event determined by the $X_v$ with $v \in S_i$. Let $\Gamma(i)$ be the set of the $j \ne i$ with $S_j \cap S_i \ne \emptyset$. The **Moser-Tardos algorithm**, or resampling algorithm, is @alg:lll-resample below. Each pass through its step 2 is a resampling of the chosen event.
:::

::: algorithm alg:lll-resample (The resampling algorithm)
1. draw each $X_v$ from its law, independently
2. while some $A_i$ holds, choose one such $i$ by a fixed rule, and draw new values of the $X_v$ with $v \in S_i$ from their laws, independently of all earlier draws
3. return the values of $X_1, \dots, X_m$
:::

The rule may look at the past of the run; the program takes the event that comes first in its list. @alg:lll-hypergraph-coloring and @alg:lll-ksat are the cases of edges and of clauses. In the program the variables are uniform on $\{0, \dots, q - 1\}$, and `maxSteps` stops a run that is too long.

```go file=examples/D4/locallemma/locallemma.go region=resample
x := make([]int, n)
for v := range x {
    x[v] = rng.IntN(q)
}
steps := 0
for {
    bad := -1
    for i, e := range events {
        if e.Holds(x) {
            bad = i // the first event that holds
            break
        }
    }
    if bad < 0 {
        return x, steps, true
    }
    if steps >= maxSteps {
        return x, steps, false
    }
    for _, v := range events[bad].Vars {
        x[v] = rng.IntN(q) // a new value, independent of the past
    }
    steps++
}
```

@fig:lll-resampling shows a run of @alg:lll-ksat on a formula of 3-SAT with four clauses.

::: figure fig:lll-resampling {fig=d4-lll-resampling width=0.8}
The resampling algorithm (@alg:lll-ksat, seed 1) on the formula $C_1 = x_1 \lor x_2 \lor \neg x_3$, $C_2 = \neg x_2 \lor x_3 \lor x_4$, $C_3 = x_3 \lor \neg x_4 \lor x_5$, $C_4 = \neg x_1 \lor \neg x_3 \lor \neg x_5$. Row $t$ is the assignment after $t$ resamplings, with the first violated clause at the right. Boxes mark the values that were drawn again. After the 4 resamplings of $C_1$, $C_4$, $C_2$ and $C_1$, the assignment $0, 1, 1, 1, 1$ satisfies all clauses.
:::

In @fig:lll-resampling all four clauses contain $x_3$, so $d = 3$ and $e \cdot 2^{-3} \cdot 4 \approx 1.36 > 1$. The theorem below does not apply, and the run still ends. The theorem bounds the mean length of every run in which the condition holds.

::: theorem thm:lll-moser-tardos (Moser and Tardos) {lean="none: rests on def:lll-resampling"}
In the setting of @def:lll-resampling, let $x_1, \dots, x_n$ in $[0, 1)$ satisfy @eq:lll-general. Then for each $i$ the mean number of resamplings of $A_i$ is at most $x_i/(1 - x_i)$. So the mean number of all resamplings is at most
$$ \sum_{i=1}^{n} \frac{x_i}{1 - x_i} , $$ {#eq:lll-moser-tardos}
the algorithm stops with probability 1, and its output avoids all the events $A_i$.
:::

In the symmetric case of @cor:lll-symmetric with $d \ge 1$ the weights $x_i = 1/(d + 1)$ give the bound $n/d$. For the ring of @ex:lll-ring-weights the bound is $8 \cdot (1/3)/(2/3) = 4$. The proof records why each resampling happened.

## Witness trees

Run the algorithm, and let $C(t)$ be the event resampled at step $t = 1, 2, \dots$. The sequence $C(1), C(2), \dots$ is the log of the run. Call $A_i$ and $A_j$ near when $j \in \Gamma(i) \cup \{i\}$.

::: definition def:lll-witness-tree (Witness tree) {lean="none: rests on runs of the resampling algorithm"}
Let $t$ be a step of a run. The witness tree $\tau(t)$ is a [[rooted-tree|rooted tree]] whose vertices carry events as labels. It starts as one root with the label $C(t)$. Then take $s = t - 1, t - 2, \dots, 1$ in turn. If some vertex of the tree has a label near $C(s)$, add a child with the label $C(s)$ to such a vertex of the largest depth, the first one in a fixed order. Otherwise skip the step $s$.
:::

::: example ex:lll-witness (A witness tree)
In @fig:lll-witness-tree the events $A_1, \dots, A_4$ depend on the variables $\{x_i, x_{i+1}\}$, so $A_i$ and $A_j$ are near when $|i - j| \le 1$. The log is $A_1, A_3, A_2, A_4, A_1, A_2, A_1, A_3$. The tree $\tau(8)$ has the root $A_3$. Step 7 resamples $A_1$, which is not near $A_3$, so it is skipped. Step 6 adds $A_2$ below the root, and step 5 adds $A_1$ below this $A_2$. Step 4 adds $A_4$ below the root, the only vertex near $A_4$. Step 3 adds $A_2$ at depth 3, below $A_1$, the deepest vertex near it. Steps 2 and 1 add $A_3$ and $A_1$ below this $A_2$, at depth 4.
:::

::: figure fig:lll-witness-tree {fig=d4-lll-witness-tree width=1}
(a) A log of 8 resamplings of the events $A_1, \dots, A_4$, where $A_i$ depends on $x_i$ and $x_{i+1}$. Step 7 (gray) is skipped in $\tau(8)$. (b) The witness tree $\tau(8)$, with the step of each vertex at its left. It has depth 4, and two vertices at the same depth have labels with no common variable.
:::

Two facts follow from @def:lll-witness-tree.

1. Distinct steps $s < t$ have distinct witness trees. If $C(s) \ne C(t)$ the roots differ. If $C(s) = C(t) = A_i$, then every resampling of $A_i$ up to step $t$ is near the root of $\tau(t)$, so it gets a vertex. So $\tau(t)$ has more vertices labeled $A_i$ than $\tau(s)$.
2. Two vertices at the same depth have labels that are not near. When the later of the two was added, the other was already in the tree, and a near label would have put the new vertex deeper.

By fact 2 the children of a vertex have different labels, so a witness tree is determined by its labels, up to the order of children. Call a labeled rooted tree a *proper tree* when the children of each vertex have different labels, all near the label of the vertex. Every witness tree is a proper tree. We say that a proper tree $\tau$ occurs in the log when $\tau = \tau(t)$ for some $t$.

::: lemma lem:lll-witness-tree (Probability of a witness tree) {lean="none: rests on def:lll-witness-tree"}
For every proper tree $\tau$,
$$ \mathbb{P}(\tau \text{ occurs in the log}) \le \prod_{u \in \tau} \mathbb{P}(A_{[u]}) , $$
where $A_{[u]}$ is the label of the vertex $u$.
:::

::: proof
Draw the randomness in advance. For each variable $X_v$ take independent copies $X_v^{(0)}, X_v^{(1)}, \dots$ with the law of $X_v$, all independent. Let the algorithm use $X_v^{(0)}$ at the start and $X_v^{(r)}$ at the $r$-th resampling that involves $v$. The run has the same law as before, since each new value is independent of the past.

Suppose that $\tau = \tau(t)$, and let $u$ be a vertex of $\tau$ added for the step $s$, with the label $A_i = C(s)$. Let $v \in S_i$. A step $s' < s$ that resamples an event with the variable $v$ has a label near $A_i$. When $s'$ was processed, $u$ was in the tree, so $s'$ got a vertex deeper than $u$. Conversely, a vertex $w$ deeper than $u$ whose label has $v$ was added after $u$, since otherwise the rule of the largest depth would put $u$ below $w$. So it comes from a step before $s$. Hence at step $s$ the variable $v$ has the value $X_v^{(r)}$, where $r = r(u, v)$ is the number of vertices of $\tau$ deeper than $u$ whose labels have $v$. This number depends on $\tau$ only.

Let $E_u$ be the event that $A_i$ holds when each $X_v$ with $v \in S_i$ takes the value $X_v^{(r(u, v))}$. Then $\tau = \tau(t)$ implies that every $E_u$ happens, since $A_i$ held at step $s$. The event $E_u$ has probability $\mathbb{P}(A_i)$. Two vertices whose labels share a variable $v$ are at different depths by fact 2, and the deeper one has the smaller value of $r(\cdot, v)$. So distinct vertices use distinct copies, the events $E_u$ are mutually independent, and
$$ \mathbb{P}(\tau \text{ occurs}) \le \mathbb{P}\Big( \bigcap_{u \in \tau} E_u \Big) = \prod_{u \in \tau} \mathbb{P}(A_{[u]}) . \qquad \square $$
:::

## Proof of the theorem

::: proof
Let $N_i$ be the number of resamplings of $A_i$. By fact 1, $N_i$ is the number of distinct proper trees with the root label $A_i$ that occur in the log. Let $T_i$ be the set of proper trees with the root label $A_i$. Write $x'_j = x_j \prod_{l \in \Gamma(j)} (1 - x_l)$, so $\mathbb{P}(A_j) \le x'_j$. By @lem:lll-witness-tree,
$$ \mathbb{E} N_i = \sum_{\tau \in T_i} \mathbb{P}(\tau \text{ occurs}) \le \sum_{\tau \in T_i} \prod_{u \in \tau} x'_{[u]} . $$
If $x_i = 0$, then $x'_i = 0$ and $\mathbb{E} N_i = 0$. Let $x_i > 0$.

To bound the sum, grow a random tree as a [[branching-process|branching process]]. Start with a root labeled $A_i$. Each vertex with the label $A_j$ gets, for each $l \in \Gamma(j) \cup \{j\}$, a child labeled $A_l$ with probability $x_l$, independently. Fix $\tau \in T_i$. A vertex $u$ with the label $A_j$ and the set $W_u$ of child labels has exactly these children with the probability
$$ \prod_{l \in W_u} x_l \prod_{l \in (\Gamma(j) \cup \{j\}) \setminus W_u} (1 - x_l) = \prod_{l \in W_u} \frac{x_l}{1 - x_l} \cdot (1 - x_j) \prod_{l \in \Gamma(j)} (1 - x_l) . $$
Multiply over all vertices $u$ of $\tau$. Each vertex other than the root is a child once, so the probability that the process gives $\tau$ is
$$ p_\tau = \frac{1 - x_i}{x_i} \prod_{u \in \tau} x'_{[u]} . $$
The events "the process gives $\tau$" are disjoint for distinct $\tau$, so $\sum_{\tau \in T_i} p_\tau \le 1$. Hence
$$ \mathbb{E} N_i \le \frac{x_i}{1 - x_i} \sum_{\tau \in T_i} p_\tau \le \frac{x_i}{1 - x_i} . $$
Summing over $i$ gives @eq:lll-moser-tardos. The total number of resamplings has a finite mean, so it is finite with probability 1. The run stops only when no $A_i$ holds.
:::

The theorem gives a second proof that some point avoids all events, in the setting of variables. @thm:lll-general needs no variables, and it gives the lower bound @eq:lll-product for the probability. @fig:lll-resample-count compares the bound with the mean number of resamplings on random hypergraphs.

::: figure fig:lll-resample-count {fig=d4-lll-resample-count width=1}
The mean number of resamplings of @alg:lll-hypergraph-coloring over 100 runs (seeds 1 to 100). For each $m = 100, 200, 400, 800, 1600$ there is one random 8-uniform hypergraph with $m$ edges on $2m$ vertices (seed $m$), in which each vertex lies in at most 6 edges. Each edge meets $d \le 40$ others, so $e \cdot 2^{-7} (d + 1) \le 1$. The solid line is the bound $m/d$ of @thm:lll-moser-tardos, with $d = 34, 36, 38, 39, 40$. The dashed line is $m \cdot 2^{-7}$, the mean number of monochromatic edges at the start. The means are 0.90, 1.55, 3.21, 6.48 and 13.35.
:::

In @fig:lll-resample-count the means are close to the number of bad edges at the start: most bad edges are repaired by one resampling. The bound $m/d$ is about three times larger.

::: check chk:lll-moser-tardos
1. A hypergraph satisfies @eq:lll-property-b with $d = 20$ and has 5000 edges. What does @thm:lll-moser-tardos say about the mean number of resamplings?
2. In @ex:lll-witness, change $C(7)$ to $A_4$. Where does step 7 go in $\tau(8)$?
3. Why do two vertices at the same depth of a witness tree have different labels?
:::
