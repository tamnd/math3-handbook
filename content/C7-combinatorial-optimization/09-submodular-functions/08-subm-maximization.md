---
title: The largest value
---

A chain may open two shops. The shop A would serve the blocks 1 and 2, the shop B the blocks 1 and 3, and the shop C the blocks 2 and 4. Which two shops serve the most blocks? The chain takes the best shop first. All three serve two blocks, so let it be A. Then B and C each add one block, and the result is three blocks. But B and C together serve all four. The greedy choice reaches $\tfrac34$ of the optimum.

Is this bad luck, or can it be worse? In general, let $f$ be a monotone submodular function with $f(\emptyset) = 0$, and let $k \ge 1$ be an integer. We look for a set with at most $k$ elements and the largest value. The number of served blocks is such a function, by @ex:subm-families. A smallest value we can find fast, for each submodular function. The largest value is a different matter.

::: proposition prop:subm-coverage-hard (Coverage is hard) {lean="none: needs the NP-completeness of the vertex cover problem"}
Given finite sets $C_1, \dots, C_n$ and integers $k$ and $t$, are there $k$ of the sets whose union has at least $t$ elements? This decision problem is [[np-complete|NP-complete]].
:::

::: proof
It is in NP, because the $k$ sets are a certificate that we check by counting. We reduce the vertex cover problem to it, which is NP-complete by @cor:ckl-clique-cover. Let a graph $G$ with the vertices $1, \dots, n$ and a number $k \le n$ be given. Let $C_v$ be the set of the edges with the end $v$, and let $t = \lvert E(G) \rvert$. Then $k$ of the sets have a union with $t$ elements if and only if each edge has an end among the $k$ vertices. This says that they are a vertex cover.
:::

So we ask for a set with a proved part of the optimum, as in Section 1.6. The *greedy choice* starts with $S_0 = \emptyset$. In the step $i$ it adds to $S_{i-1}$ an element $e \notin S_{i-1}$ with the largest $f(S_{i-1} + e)$, and calls the result $S_i$. It stops after $k$ steps, or earlier if no element is left.

::: theorem thm:subm-greedy-max (Nemhauser, Wolsey and Fisher: the greedy choice) {lean="none: not in Mathlib; checked by the Go tests"}
Let $f$ be a monotone submodular function on the subsets of $E$ with $f(\emptyset) = 0$ and $\lvert E \rvert = n$. Let $1 \le k \le n$, and let $\operatorname{opt}$ be the largest $f(S)$ with $\lvert S \rvert \le k$. The greedy choice satisfies
$$ \operatorname{opt} - f(S_i) \le \Bigl( 1 - \frac1k \Bigr)^i \operatorname{opt} \qquad (0 \le i \le k) . $$ {#eq:subm-greedy-rate}
In particular $f(S_k) \ge \bigl( 1 - (1 - \tfrac1k)^k \bigr) \operatorname{opt} \ge (1 - \tfrac1e) \operatorname{opt}$. The choice asks at most $kn$ questions, and it does a constant number of other steps for each question.
:::

::: proof
Let $O$ be a set with $\lvert O \rvert \le k$ and $f(O) = \operatorname{opt}$. Let $o_1, \dots, o_m$ be the elements of $O \setminus S_i$, so $m \le k$. Since $f$ is monotone, $f(O) \le f(S_i \cup O)$. Add the elements $o_1, \dots, o_m$ one by one to $S_i$. By @prop:subm-diminishing the extra value of $o_j$ is at most its extra value for the smaller set $S_i$. For $i < k$ this one is at most $f(S_{i+1}) - f(S_i)$, by the greedy choice. So
$$ \operatorname{opt} \le f(S_i) + \sum_{j=1}^{m} \bigl( f(S_i + o_j) - f(S_i) \bigr) \le f(S_i) + k \bigl( f(S_{i+1}) - f(S_i) \bigr) . $$ {#eq:subm-greedy-step}
The last step uses that $f(S_{i+1}) - f(S_i) \ge 0$. Let $d_i = \operatorname{opt} - f(S_i)$. Then @eq:subm-greedy-step says $d_i \le k (d_i - d_{i+1})$, so $d_{i+1} \le (1 - \tfrac1k) d_i$. With $d_0 = \operatorname{opt}$ this gives @eq:subm-greedy-rate. From $1 + t \le e^t$ with $t = -\tfrac1k$ we get $(1 - \tfrac1k)^k \le e^{-1}$.

There are at most $k$ steps with at most $n$ questions each. For each answer we compare it with the best one so far. So the choice stops.
:::

For $k = 2$ the bound is $1 - \tfrac14 = \tfrac34$, and the chain with three shops attains it. As $k$ grows, the bound falls to $1 - \tfrac1e = 0.632\dots$ @fig:subm-greedy-max shows an example in which the greedy choice is much better than its bound.

::: figure fig:subm-greedy-max {fig=c7-subm-greedy-max width=0.8}
The part of the optimum that is still missing after $i$ steps. The solid line is the greedy choice for the ten places of Section 9.9 with $k = 6$. The dashed line is the bound $(5/6)^i$, and the dotted line is the height $1/e$.
:::

The proof does not need that the greedy choice finds the *best* element in each step. If each step reaches at least the part $\alpha$ of the best extra value, then @eq:subm-greedy-step has $k/\alpha$ in the place of $k$, and the result is $1 - e^{-\alpha}$. This helps if the values come from estimates.

## Can another algorithm do better?

We state three answers with their sources, and no proof of this volume uses them.

- *For questions.* Nemhauser and Wolsey proved in 1978 that $1 - \tfrac1e$ is the best possible factor for all methods that ask only polynomially many questions about $f$ [@nemhauserwolsey1978].
- *For given sets.* In a coverage problem we see the sets, and not only the answers. But here too, for each $\varepsilon > 0$, no polynomial algorithm reaches $1 - \tfrac1e + \varepsilon$ if $\mathrm{P} \neq \mathrm{NP}$. Feige proved this in 1998 [@feige1998].
- *Not monotone.* For cuts, and for other $f \ge 0$ that are not monotone, the best set over *all* subsets is already a problem. A random set that takes each element with the probability $\tfrac12$ has on average at least $\tfrac14$ of the optimum (@exr:subm-random-quarter). Feige, Mirrokni and Vondrák proved this, and they showed that a factor above $\tfrac12$ needs exponentially many questions [@feigemirrokni2011]. The factor $\tfrac12$ itself is possible, and Buchbinder and Feldman reach it without random numbers [@buchbinderfeldman2018].

The hard problem from Section 1.6 fits here. A vertex cover asks for few vertices that touch all edges, and coverage asks for many edges with few vertices. A fixed number $k$ is not the only useful limit: if the elements have costs and there is a budget, a small change of the greedy choice still has a constant factor (@exr:subm-costs).

::: check chk:subm-maximization
1. The greedy choice for $k = 3$ has reached the value 19. What is the largest possible optimum by the theorem?
2. Let $f$ be modular with entries at least 0. How good is the greedy choice?
3. Which inequality in the proof fails if $f$ is not monotone?
4. Let $f$ be the rank function of a matroid of rank $r$, and let $k = r$. What does the greedy choice find?
:::
