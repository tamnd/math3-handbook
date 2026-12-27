---
title: From the value to a solution
---

## A routine that tells only a number

Suppose that a company sells a routine for the pairs of @sec:gopt-opening. You send it 28 costs, and it answers with the smallest total: 18. It does not tell the pairs. Can you find them with more calls?

Try it with the four towns of @sec:gopt-instance, with the costs AB 5, AC 6, AH 5, BC 5, BH 4 and CH 9. The routine says 10. Now raise the cost of one element by 1 and ask again. Some optimal solution avoids the element if and only if the value stays 10. In that case keep the higher cost: the element is no longer needed. In the other case take the raise back.

| Element | Costs in the call (AB, AC, AH, BC, BH, CH) | Answer | Decision |
| --- | --- | --- | --- |
| AB | 6, 6, 5, 5, 4, 9 | 10 | keep |
| AC | 6, 7, 5, 5, 4, 9 | 10 | keep |
| AH | 6, 7, 6, 5, 4, 9 | 11 | take back |
| BC | 6, 7, 5, 6, 4, 9 | 11 | take back |
| BH | 6, 7, 5, 5, 5, 9 | 10 | keep |
| CH | 6, 7, 5, 5, 5, 10 | 10 | keep |

The elements whose raise went back are AH and BC, and $\{AH, BC\}$ is an optimal solution. At the start there were two optimal solutions. The raise of AC removed the other one, $\{AC, BH\}$, from the competition.

A raise by 1 looks small. It is enough also for negative costs, and also when one feasible set contains another one.

::: algorithm alg:gopt-self-reduction (From the value to a solution)
Input: a ground set $E = \{e_1, \dots, e_m\}$, costs $c$, and a routine $V$. For each cost function $c'$ on $E$, $V(c')$ is the smallest cost $c'(F)$ of a feasible set $F$, or the message that no set is feasible.

1. call $V(c)$; if no set is feasible, say so and stop; else let $v$ be the answer
2. set $c' = c$ and $S = \emptyset$
3. for $i = 1, \dots, m$:
   1. raise $c'(e_i)$ by 1 and call $V(c')$
   2. if the answer is not $v$, lower $c'(e_i)$ by 1 and put $e_i$ into $S$
4. return $S$
:::

::: theorem thm:gopt-self-reduction (A solution from the value) {lean="none: Math3/C7/Ch01GraphProblems.lean will state it for a family of finite sets"}
@alg:gopt-self-reduction makes at most $\lvert E \rvert + 1$ calls of the routine. If the family is not empty, the set $S$ is an optimal solution for the costs $c$. In all calls the costs lie between $c(e)$ and $c(e) + 1$, and integer costs stay integers.
:::

::: proof
The number of the calls and the bounds for the costs are clear from the steps: the loop runs once for each element, and it raises each cost at most once. So the algorithm stops.

Let $c_i$ be the costs $c'$ after round $i$, with $c_0 = c$, and let $K$ be the set of the elements whose raise was kept until the end. After each round the value is $v$ again: a raise that changes the value goes back. So there is a feasible set $F$ with $c_m(F) = v$. We have
$$
v = c_m(F) = c(F) + \lvert F \cap K \rvert \ge v + \lvert F \cap K \rvert ,
$$
because no feasible set costs less than $v$ for the costs $c$. Hence $F \cap K = \emptyset$ and $c(F) = v$. So $F$ is an optimal solution for $c$ that uses no element of $K$.

We show that $F$ contains each element outside $K$. Let $e_i \notin K$, and suppose that $e_i \notin F$. In round $i$ the routine was called with the costs $c_{i-1}$, and with $e_i$ raised. The set $F$ contains neither $e_i$ nor an element of $K$, so its cost in this call was $c(F) = v$. A raise makes no feasible set cheaper, so the answer was exactly $v$. Then the raise was kept, against $e_i \notin K$.

So $F = E \setminus K = S$, and $S$ is an optimal solution.
:::

The proof uses no property of the family. It also works with every other positive raise, and with a different raise for each element. For maximization, lower the cost of an element instead of raising it, or change the sign of all costs.

In the program the loop is a copy of the algorithm.

```go file=examples/C7/bruteforce/selfreduction.go region=self-reduction
opt, ok := value(c)
if !ok {
    return nil, nil, false // the family is empty
}
answers = append(answers, opt)
for e := range c {
    c[e]++ // raise the cost of e
    v, _ := value(c)
    answers = append(answers, v)
    if v != opt { // each optimal solution that is left contains e
        c[e]--
        solution = append(solution, e)
    }
}
```

@fig:gopt-self-reduction shows the run for the eight towns. The first call and the 28 calls of the loop are 29 calls in total. The best pairs AB, CF, DG and EH lose at the first raise, and AH, BE, CF and DG remain.

::: figure fig:gopt-self-reduction {fig=c7-gopt-self-reduction width=0.95}
The self-reduction for the pairs of the eight towns. Each column is one call, in the alphabetical order from AB to GH. A dot at 18 means that the raise is kept. A square at 19 means that it goes back. This happens for the pairs AH, BE, CF and DG, and they are the solution.
:::

## What the theorem gives

If a problem has a polynomial algorithm for the value, then it has one for a solution. The $\lvert E \rvert + 1$ calls get costs that are at most 1 larger. The size of an integer cost grows by at most one bit, and the size of a fraction at most about doubles. In practice a direct algorithm is better, because it needs no 29 runs.

We can go one step further back. Let a routine answer only the question "Is there a feasible set of cost at most $t$?", and let the costs be integers. Put $C = \sum_{e} \lvert c(e) \rvert$. Each feasible set has a cost between $-C$ and $C$. Ask first with $t = C$. If the answer is "no", the family is empty. Otherwise a binary search finds the value among the $2C + 1$ integers from $-C$ to $C$, with at most $\log_2(2C + 1) + 1$ more calls. This number is at most a polynomial in the size of the input, but it grows with the length of the costs. So the way through "yes" and "no" gives a polynomial algorithm, and not a strongly polynomial one.

D12 has the same idea for cliques (@thm:npc-search-decision). There a vertex leaves the graph, and here a cost goes up. To delete an element can change the kind of the instance. For example, the routine for pairings may insist on a complete graph. A raise leaves the graph as it is.

::: pitfall pit:gopt-special-costs (The routine must accept the raised costs)
A routine for the tour can work only for distances with the triangle inequality, or only for distances of points in the plane. The raised costs may violate such a condition. Then @thm:gopt-self-reduction says nothing. Take three towns with the distances 1, 1 and 2. After a raise of the last distance, the way over the third town is shorter than the direct distance.
:::

::: check chk:gopt-value-to-solution
1. Run @alg:gopt-self-reduction for the four towns in the order AH, BC, AC, BH, AB, CH. Which solution do you get?
2. The feasible sets are $\emptyset$, $\{e\}$ and $\{e, f\}$, with $c(e) = 0$ and $c(f) = 0$. What does the algorithm return?
3. Why does the proof need the answers of the routine for the raised costs, and not only for $c$?
:::
