---
title: The greedy algorithm
---

Give each element a weight, and look for a base of largest weight. The greedy algorithm takes the heaviest element that still fits, again and again, and never looks back. This section proves that it always succeeds on a matroid, and that matroids are the only families on which it always succeeds. So the greedy algorithm is a fifth description of matroids.

## The algorithm

Let $E$ be a finite set and let $\mathcal{I}$ be a family of subsets of $E$ with (I1) and (I2). A *weight* is a map $w : E \to \mathbb{R}$, and $w(A) = \sum_{e \in A} w(e)$. A maximal member of $\mathcal{I}$ is again called a base.

::: algorithm alg:mtd-greedy (Greedy algorithm)
Input: a family $\mathcal{I}$ with (I1) and (I2), given by a test of membership, and a weight $w$ on $E = \{e_1, \dots, e_n\}$, with the names chosen so that $w(e_1) \ge w(e_2) \ge \dots \ge w(e_n)$.

1. Put $X = \emptyset$.
2. For $i = 1, 2, \dots, n$: if $X \cup \{e_i\} \in \mathcal{I}$, replace $X$ by $X \cup \{e_i\}$.
3. Return $X$.
:::

The output $X$ is a base: an element $e_i$ that was not taken had $X_i \cup \{e_i\} \notin \mathcal{I}$ for the set $X_i \subseteq X$ of that moment, so $X \cup \{e_i\} \notin \mathcal{I}$ by (I2). The algorithm makes $n$ tests of membership after one sort. When weights are equal, any order among them is allowed.

In Go the algorithm is a few lines. The function `Greedy` of the package `examples/D13/matroid` takes the test of membership as a function and meets elements of equal weight in the order of their numbers.

```go file=examples/D13/matroid/matroid.go region=greedy
order := make([]int, n)
for i := range order {
    order[i] = i
}
slices.SortStableFunc(order, func(i, j int) int { return cmp.Compare(w[j], w[i]) })
var x Set
for _, e := range order {
    if indep(x | 1<<e) {
        x |= 1 << e
    }
}
return x
```

::: theorem thm:mtd-greedy (Rado and Edmonds) {lean="none: Mathlib has no greedy algorithm for matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $\mathcal{I}$ be a family of subsets of a finite set $E$ with (I1) and (I2). The following are equivalent.

1. $(E, \mathcal{I})$ is a matroid.
2. For each weight $w : E \to \mathbb{R}$ and each order of equal weights, the greedy algorithm returns a base $X$ with $w(X) \ge w(B)$ for every base $B$.
3. Statement 2 holds for each weight with values in the interval $[0, 1]$.

If $(E, \mathcal{I})$ is a matroid and $w \ge 0$, then also $w(X) \ge w(I)$ for every $I \in \mathcal{I}$.
:::

::: proof
Statement 2 implies statement 3. We prove that 1 implies 2, and that 3 implies 1.

From 1 to 2. Let $E_i = \{e_1, \dots, e_i\}$ for $i = 0, \dots, n$, and write $w_i = w(e_i)$. First we show that $X \cap E_i$ is a base of $E_i$ for each $i$. It is independent. If $e_j \in E_i$ was not taken, then $(X \cap E_{j-1}) \cup \{e_j\}$ is dependent, so $e_j \in \operatorname{cl}(X \cap E_{j-1}) \subseteq \operatorname{cl}(X \cap E_i)$. So $E_i \subseteq \operatorname{cl}(X \cap E_i)$, and $r(E_i) = r(X \cap E_i) = \lvert X \cap E_i \rvert$ by the equation $r(\operatorname{cl}(A)) = r(A)$ from the start of the proof of @thm:mtd-closure. Now let $Y$ be any independent set. Then $\lvert Y \cap E_i \rvert \le r(E_i) = \lvert X \cap E_i \rvert$. We sum by parts: an element $e_k$ of $Y$ lies in $E_i$ exactly for $i \ge k$, and $w_k = \sum_{i=k}^{n-1} (w_i - w_{i+1}) + w_n$. So
$$ w(Y) = \sum_{i=1}^{n-1} (w_i - w_{i+1}) \, \lvert Y \cap E_i \rvert + w_n \lvert Y \rvert . $$ {#eq:mtd-abel}
Subtract this formula for $Y$ from the same formula for $X$:
$$ w(X) - w(Y) = \sum_{i=1}^{n-1} (w_i - w_{i+1}) \bigl( \lvert X \cap E_i \rvert - \lvert Y \cap E_i \rvert \bigr) + w_n \bigl( \lvert X \rvert - \lvert Y \rvert \bigr) . $$
Each factor $w_i - w_{i+1}$ is at least 0, and each bracket is at least 0. If $Y$ is a base, then $\lvert X \rvert = \lvert Y \rvert$ by @prop:mtd-bases, the last term is 0, and $w(X) \ge w(Y)$. If $Y$ is only independent and $w \ge 0$, then $w_n \ge 0$ and $\lvert X \rvert = r(E) \ge \lvert Y \rvert$, and again $w(X) \ge w(Y)$.

From 3 to 1. Suppose that (I3) fails: some $I, J \in \mathcal{I}$ have $\lvert I \rvert < \lvert J \rvert$, and $I \cup \{e\} \notin \mathcal{I}$ for each $e \in J \setminus I$. Since $\lvert I \setminus J \rvert < \lvert J \setminus I \rvert$, we can choose a number $t$ with
$$ \frac{\lvert I \setminus J \rvert}{\lvert J \setminus I \rvert} < t < 1 . $$
Put $w(e) = 1$ for $e \in I$, $w(e) = t$ for $e \in J \setminus I$, and $w(e) = 0$ otherwise. The greedy algorithm first meets the elements of $I$ and takes all of them, by (I2). Then it meets the elements of $J \setminus I$. It takes none of them, since $X \cup \{e\} \supseteq I \cup \{e\}$ is not in $\mathcal{I}$. After that only elements of weight 0 remain. So the output $X$ has $w(X) = \lvert I \rvert$. But $J$ lies in some base $B$, and
$$ w(B) \ge w(J) = \lvert I \cap J \rvert + t \, \lvert J \setminus I \rvert > \lvert I \cap J \rvert + \lvert I \setminus J \rvert = \lvert I \rvert = w(X) . $$
So statement 3 fails for this weight.
:::

In the proof of 3 to 1 the weights are equal inside $I$, inside $J \setminus I$ and outside $I \cup J$. A small change makes them all different, and the proof still works. The theorem goes back to Rado [@rado1957], who proved that the greedy choice is best on a matroid, and to Edmonds [@edmonds1971], who proved the converse and made the algorithm a tool of optimization. A stronger statement, element by element, is due to Gale [@gale1968], and @exr:mtd-greedy-bottleneck proves it.

::: example ex:mtd-greedy-path (Greedy on matchings)
For the matchings @eq:mtd-bad-list of the path $y\,x\,z$, take $w(x) = 3$ and $w(y) = w(z) = 2$. The greedy algorithm takes $x$ and then cannot take $y$ or $z$, so it returns $\{x\}$ with weight 3. The base $\{y, z\}$ has weight 4. The proof of 3 to 1 with $I = \{x\}$ and $J = \{y, z\}$ asks for $1/2 < t < 1$, and gives the same picture.
:::

## Spanning trees

Let $G$ be a connected graph with a weight on its edges. The bases of $M(G)$ are the spanning trees, and $X \cup \{e\}$ is a forest exactly when the ends of $e$ lie in different components of $X$. So the greedy algorithm, applied to $M(G)$, reads: *sort the edges from the heaviest to the lightest, and keep each edge whose ends are not yet joined by the kept edges*. By @thm:mtd-greedy it returns a spanning tree of largest weight. This is Kruskal's algorithm [@kruskal1956], run from the heaviest edge. In D1 (@alg:kruskal) Kruskal's algorithm runs from the lightest edge and finds a [[minimum-spanning-tree|minimum spanning tree]]; @exr:mtd-greedy-min shows that this is the same theorem. If $G$ is not connected, the algorithm returns a spanning tree of largest weight in each component. @fig:mtd-greedy shows a run.

::: figure fig:mtd-greedy {fig=d13-mtd-greedy width=0.85}
Left: a connected graph with five vertices and seven edges, with a weight on each edge. Right: the greedy algorithm for the largest weight. It meets the edges in the order of their weights $8, 7, 6, 5, 4, 3, 2$. It keeps the thick edges $8, 7, 5, 3$ and rejects the dashed edges $6$, $4$ and $2$, since each of them would close a cycle with edges kept before. The tree has weight 23, the largest weight of a spanning tree.
:::

## Jobs with deadlines

One machine must do some jobs, each in one unit of time, in the time slots $1, 2, 3, \dots$. Job $j$ has a deadline $d_j$, a positive integer, and a profit $w_j$ that we earn only if the job is done in a slot $t \le d_j$. Call a set $A$ of jobs *on time* if its jobs can be done in different slots, each by its deadline. For a set $A$ and an integer $t \ge 0$, let $N_t(A)$ be the number of jobs $j \in A$ with $d_j \le t$.

::: proposition prop:mtd-jobs (Jobs with deadlines) {lean="none: Mathlib has no matroid of jobs with deadlines at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
A set $A$ of jobs is on time exactly when $N_t(A) \le t$ for each $t \ge 1$. The sets of jobs that are on time are the independent sets of a matroid.
:::

::: proof
If $A$ is on time, its jobs with deadline at most $t$ use different slots among $1, \dots, t$, so $N_t(A) \le t$. Conversely, let $N_t(A) \le t$ for all $t$. List the jobs of $A$ as $j_1, \dots, j_m$ with $d_{j_1} \le \dots \le d_{j_m}$, and do $j_k$ in slot $k$. The jobs $j_1, \dots, j_k$ all have deadline at most $d_{j_k}$, so $k \le N_{d_{j_k}}(A) \le d_{j_k}$, and $j_k$ is on time.

The condition $N_t(A) \le t$ gives (I1) and (I2) at once, since $N_t$ can only drop when jobs are removed. For (I3), let $I$ and $J$ be on time with $\lvert I \rvert < \lvert J \rvert$. Let $D$ be the largest deadline, and let $k$ be the largest integer in $\{0, 1, \dots, D\}$ with $N_k(J) \le N_k(I)$. It exists since $N_0(J) = N_0(I) = 0$, and $k < D$ since $N_D(J) = \lvert J \rvert > \lvert I \rvert = N_D(I)$. So $N_t(J) > N_t(I)$ for $k < t \le D$, and also for $t > D$. The number of jobs of $J$ with deadline greater than $k$ is $\lvert J \rvert - N_k(J)$, and it exceeds $\lvert I \rvert - N_k(I)$, the number for $I$. So some job $x \in J \setminus I$ has $d_x > k$. Now check $I \cup \{x\}$. For $t < d_x$, $N_t(I \cup \{x\}) = N_t(I) \le t$. For $t \ge d_x$, we have $t > k$, so $N_t(I \cup \{x\}) = N_t(I) + 1 \le N_t(J) \le t$. So $I \cup \{x\}$ is on time.
:::

::: example ex:mtd-jobs (Four jobs)
Four jobs have the deadlines and profits $a$: $(2, 8)$, $b$: $(1, 6)$, $c$: $(2, 5)$, $d$: $(3, 3)$. The greedy algorithm takes $a$, then $b$, since $\{a, b\}$ is on time with $b$ in slot 1 and $a$ in slot 2. It rejects $c$, since $N_2(\{a, b, c\}) = 3 > 2$. It takes $d$, since $\{a, b, d\}$ has $N_1 = 1$, $N_2 = 2$, $N_3 = 3$. The schedule is $b, a, d$ with profit 17. The bases of this matroid are $abd$, $acd$ and $bcd$, with profits 17, 16 and 14, so 17 is the largest, as @thm:mtd-greedy promises. Since $w \ge 0$, no set on time earns more.
:::

::: check chk:mtd-greedy

1. Run the greedy algorithm on the matroid of @sec:mtd-opening with $w(a) = 5$, $w(b) = 4$, $w(c) = 3$, $w(d) = 2$, $w(e) = 1$. Then change $w(c)$ to $6$ and run it again.
2. In @ex:mtd-jobs, change the deadline of $d$ to $2$. Which sets are now on time, and what does the greedy algorithm return?
3. Why does the proof of 1 to 2 need $w \ge 0$ for the comparison with all independent sets, but not for the comparison with bases?
:::
