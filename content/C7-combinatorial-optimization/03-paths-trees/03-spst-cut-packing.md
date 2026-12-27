---
title: Packing cuts
---

A group of police officers closes roads around A. On each of the next 15 evenings they draw a closed curve that has A inside and G outside, and they check all cars that cross it. Each way from A to G crosses each curve. If the road AC is on at most 6 of the 15 curves, AB on at most 5, and so on, then a way of length $\ell$ meets at most $\ell$ curves. So each way has at least 15 km. Can we find 15 such curves?

## Layers of equal distance

Take the distances from A again, and draw for $i = 1, \dots, 15$ the set $U_i$ of the towns at a distance smaller than $i$.

| $i$ | 1 to 5 | 6 | 7 to 9 | 10, 11 | 12 to 15 |
| --- | --- | --- | --- | --- | --- |
| $U_i$ | A | A, B, H | A, B, C, H | A, B, C, E, H | all but G |
| times | 5 | 1 | 3 | 2 | 4 |

The road AC leaves $U_1, \dots, U_6$ and no other set. That is six times, and AC has 6 km. The road FG leaves only the last four sets, and it has 6 km. No road is used more often than its length allows. So 15 cuts fit into the lengths, and this proves again that no way is shorter than 15 km. @fig:spst-cuts shows the five different sets.

::: figure fig:spst-cuts {fig=c7-spst-cuts width=0.7}
The cuts of the table on the map. Each closed curve has A inside and G outside, and the number on it says how often it is used. The thick way A, C, D, G crosses each curve exactly once: AC crosses the curves with 5 and 1, CD those with 3 and 2, and DG the one with 4.
:::

For a set $U$ of vertices of a digraph let $\delta^+(U)$ be the set of the arcs that leave $U$, so $\delta^+(U) = \{(v, w) \in A : v \in U, \ w \notin U\}$. Let $\delta^-(U) = \delta^+(V \setminus U)$ be the set of the arcs that enter $U$. For $s \in U$ and $t \notin U$ the set $\delta^+(U)$ is an *$s$-$t$ cut*. We say that $k$ cuts, with repetitions allowed, *fit into* the costs $c$ if each arc $a$ is in at most $c(a)$ of them.

::: theorem thm:spst-cut-packing (Paths and packed cuts) {lean="none: Mathlib has no cuts of digraphs with costs; checked by the Go tests"}
Let the costs of $D$ be nonnegative integers, and let $t \ne s$ be reachable from $s$. Then the smallest cost of a path from $s$ to $t$ is equal to the largest number of $s$-$t$ cuts that fit into $c$. The cuts $\delta^+(U_i)$ with
$$ U_i = \{ v \in V : \delta(s, v) < i \}, \quad i = 1, \dots, \delta(s, t) , $$ {#eq:spst-layers}
attain the maximum.
:::

::: proof
Let $k$ cuts fit into $c$, and let $P$ be a path from $s$ to $t$. For each of the cuts, $P$ starts inside of $U$ and ends outside. So $P$ has an arc in it. We count the pairs of a cut and an arc of $P$ in it. There are at least $k$ pairs, and at most $\sum_{a \in P} c(a) = c(P)$. So $k \le c(P)$.

Now let $k = \delta(s, t)$, and take the sets @eq:spst-layers. For $1 \le i \le k$ we have $s \in U_i$, since $\delta(s, s) = 0 < i$, and $t \notin U_i$. An arc $a = (v, w)$ leaves $U_i$ if and only if $\delta(s, v) < i \le \delta(s, w)$. The number of these $i$ with $i \le k$ is
$$ \max \bigl( 0, \ \min(\delta(s, w), k) - \min(\delta(s, v), k) \bigr) . $$
If $\delta(s, v) \ge k$, this is 0. Otherwise $v$ is reachable, and $\delta(s, w) \le \delta(s, v) + c(a)$, so the number is at most $c(a)$. Hence the $k$ cuts fit into $c$.
:::

The sets are nested, $U_1 \subseteq U_2 \subseteq \dots \subseteq U_k$. So there are at most $n - 1$ different ones. An arc of cost 0 is in no cut of a packing. And an arc that *enters* a set $U_i$ does not count, so a one-way road from $t$ back to $s$ has no influence, however short it is.

The theorem has the form of the theorem of Menger with the roles exchanged. In @thm:flw-menger-arcs the cut is small and the paths are packed. Here the path is short and the cuts are packed.

## The third linear program

The cuts are the dual solutions of a program with many constraints:
$$ \min cx \quad \text{subject to} \quad x \ge 0, \quad x(\delta^+(U)) \ge 1 \ \text{ for each } U \text{ with } s \in U, \ t \notin U . $$ {#eq:spst-cut-program}
By @prop:pldy-duality a dual solution gives each set a weight $y_U \ge 0$, such that the weights of the cuts through each arc $a$ have a sum of at most $c(a)$. The objective is $\sum_U y_U$. So @thm:spst-cut-packing says that for nonnegative integer costs both programs have optimal solutions with integers, and that a path is one of them. For nonnegative real costs we take the different values $0 = d_0 < d_1 < \dots < d_r = \delta(s, t)$ among the numbers $\min(\delta(s, v), \delta(s, t))$. The set $\{v : \delta(s, v) < d_j\}$ gets the weight $d_j - d_{j-1}$, and the count in the proof becomes a sum of lengths. If $t$ is not reachable, then the set of all reachable vertices has an empty cut. The empty cut fits any number of times, and the program @eq:spst-cut-program is infeasible.

Compare this with the potentials of @def:spst-potential. If the feasible potential $\pi$ has integer values and $\pi(s) = 0$, then the sets $\{v : \pi(v) < i\}$ for $i = 1, \dots, \pi(t)$ are such cuts. So a potential is a packing in a compressed form: $n$ numbers instead of up to $\delta(s, t)$ sets. For costs that can be negative only the potential is left.

::: check chk:spst-cut-packing
1. Find 9 cuts between A and E on the map that fit into the lengths.
2. All lengths are halved. How many cuts between A and G fit now? What is the largest sum of real weights?
3. Which cuts do you get from the potential with the values $0, 3, 6, 11, 7, 9, 15, 3$ for A to H? How often does each appear?
:::
