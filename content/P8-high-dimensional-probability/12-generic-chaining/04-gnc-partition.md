---
title: Cutting a set
---

In this section $T$ is a set with a distance $d$ and with a finite diameter $\Delta = \Delta(T)$, and $F$ is a functional that satisfies the growth condition with the constants $c_0$ and $r$. There is no random variable. From $F$ we build partitions whose sum @eq:gnc-partitions is at most a constant times $F(T) + \Delta$.

The plan has three steps.

1. *One cut.* From a set $A$ we take balls of the radius $a$ one after the other. Each time we take the ball in which $F$ is largest near the centre. After $2^{2^n} - 1$ balls we stop. The growth condition then says that near each point of the rest the functional is smaller than $F(A)$ by the order $a 2^{n/2}$.
2. *All cuts.* At each level we cut each part in this way. A point that falls into a ball gets a much smaller part. A point that falls into the rest keeps a large part, but it has paid with a decrease of $F$.
3. *One branch.* We follow the parts that hold a fixed point $t$. The diameters are paid either by a geometric series or by the decrease of $F$, and $F$ can decrease by no more than $F(T)$ in total.

## One cut

::: lemma lem:gnc-cut (A greedy cut) {lean="none: a step of thm:gnc-partition"}
Let $F(T) < \infty$, let $A \subseteq T$ be nonempty, $a > 0$, $n \ge 0$ and $N = 2^{2^n}$. Then $A$ is the union of at most $N$ disjoint nonempty sets of the following two kinds.

1. At most $N - 1$ *pieces*. Each piece lies in an open ball of radius $a$ with its centre in the piece.
2. Possibly one *rest* $D$. For each $t \in D$
$$ F\big( D \cap B(t, a/r) \big) \le F(A) - \tfrac12 c_0 \, a \, 2^{n/2} . $$ {#eq:gnc-cut}
:::

::: proof
Let $D_0 = A$ and $\eta = \frac12 c_0 a 2^{n/2}$. If $D_{l-1} \ne \emptyset$ and $l \le N - 1$, choose $t_l \in D_{l-1}$ with
$$ F\big( D_{l-1} \cap B(t_l, a/r) \big) \ge \sup_{t \in D_{l-1}} F\big( D_{l-1} \cap B(t, a/r) \big) - \eta . $$ {#eq:gnc-greedy}
This is possible, because the supremum is at most $F(A) \le F(T) < \infty$. The set $D_{l-1} \cap B(t_l, a)$ is a piece, and $D_l = D_{l-1} \setminus B(t_l, a)$. If some $D_l$ is empty, there is no rest. Otherwise the rest is $D = D_{N-1}$.

Let $t \in D$ and put $t_N = t$. Each $t_m$ was not in the balls of the points before it, so $d(t_l, t_m) \ge a$ for $l < m \le N$. Put $H_l = D_{l-1} \cap B(t_l, a/r)$ for $l < N$ and $H_N = D \cap B(t, a/r)$. Since $t \in D \subseteq D_{l-1}$, the choice @eq:gnc-greedy gives
$$ F(H_l) \ge F\big( D_{l-1} \cap B(t, a/r) \big) - \eta \ge F(H_N) - \eta . $$
All $H_l$ lie in $A$. By @eq:gnc-growth-condition $F(A) \ge 2 \eta + \min_l F(H_l) \ge \eta + F(H_N)$, and this is @eq:gnc-cut.
:::

@fig:gnc-cut shows such a cut. The rest can be large and can have many points at the distance $a$. The estimate @eq:gnc-cut speaks only about small balls in the rest. So the gain is not visible at once, but only two scales later.

::: figure fig:gnc-cut {fig=p8-gnc-cut width=0.72}
A greedy cut of a set $A$ of $900$ points in the plane with $N = 4$. The three pieces are the points in the circles of the radius $a$ that no earlier circle holds. Each piece has another grey, and the numbers give the order. The small points outside the circles form the rest. For the choice of the centres $F(H)$ is the number of points of $H$; the figure shows only the form of the cut.
:::

## The partitions

::: theorem thm:gnc-partition (Partitions from the growth condition) {lean="none: a tie is possible later; the statement has no probability in it"}
Let $\Delta(T) < \infty$, and let $F$ satisfy the growth condition with the constants $c_0$ and $r$ and with $F(T) < \infty$. Then $T$ has an admissible sequence of partitions with
$$ \sup_{t \in T} \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le \frac{120 \, r}{c_0} F(T) + 6 \, \Delta(T) . $$ {#eq:gnc-partition}
:::

::: proof
If $\Delta = 0$, take $\mathcal{A}_n = \{T\}$ for all $n$. Let $\Delta > 0$ and $s = 2r \ge 4$.

*Construction.* Each part gets an index $k \in \{0, 1, 2, \ldots\}$, and
$$ \text{a part with the index } k \ge 1 \text{ lies in an open ball of radius } \tfrac12 \Delta s^{-k} . $$ {#eq:gnc-index}
So its diameter is at most $\Delta s^{-k}$, and this also holds for $k = 0$. Let $\mathcal{A}_0 = \{T\}$, where $T$ has the index $0$. Given $\mathcal{A}_n$, cut each part $A$ of the index $k$ by @lem:gnc-cut with
$$ a = \tfrac12 \Delta s^{-k-1} , \qquad N = 2^{2^n} . $$
The pieces get the index $k + 1$, and the rest keeps the index $k$. All these sets form $\mathcal{A}_{n+1}$. Then @eq:gnc-index holds again, and $\lvert \mathcal{A}_{n+1} \rvert \le 2^{2^n} \cdot 2^{2^n} = 2^{2^{n+1}}$.

*The runs of a branch.* Fix $t \in T$ and write $A_n = A_n(t)$. From a level to the next the index of $A_n$ stays the same or grows by $1$. Let $n_k, n_k + 1, \ldots, m_k$ be the levels at which it is $k$. We call them the run $k$. So $n_0 = 0$ and $n_{k+1} = m_k + 1$. If $n_k < m_k$, then $A_{m_k}$ is the rest in a cut of $A_{m_k - 1}$ with $a = \frac12 \Delta s^{-k-1}$, and @eq:gnc-cut gives
$$ F\big( A_{m_k} \cap B(t, a/r) \big) \le F(A_{m_k - 1}) - \tfrac14 c_0 \, \Delta s^{-k-1} \, 2^{(m_k - 1)/2} . $$ {#eq:gnc-run}
A run cannot be endless. Otherwise the same inequality would hold with each large $m$ in place of $m_k$, and then $F(T) \ge \frac14 c_0 \Delta s^{-k-1} 2^{(m-1)/2}$ for all large $m$.

Put $b_k = \Delta s^{-k} \, 2^{m_k/2}$. The levels of the run $k$ add at most
$$ \Delta s^{-k} \sum_{n \le m_k} 2^{n/2} \le (2 + \sqrt2) \, b_k $$ {#eq:gnc-run-sum}
to the sum in @eq:gnc-partition. So we have to bound $\sum_k b_k$.

*Long runs.* Let $n_k < m_k$. In @eq:gnc-run the radius is $a/r = \frac{1}{2r} \Delta s^{-k-1} = \Delta s^{-k-2}$. The part $A_{n_{k+2}}$ has the index $k + 2$. By @eq:gnc-index each of its points has a distance less than $\Delta s^{-k-2}$ from $t$. So $A_{n_{k+2}} \subseteq A_{m_k} \cap B(t, a/r)$, and
$$ F(A_{m_k - 1}) - F(A_{n_{k+2}}) \ge \frac{c_0}{4s} \, \Delta s^{-k} \, 2^{(m_k - 1)/2} = \frac{c_0}{8 \sqrt2 \, r} \, b_k . $$ {#eq:gnc-long}
Let $k$ and $k'$ be long runs of the same parity with $k < k'$. Then $n_{k+2} \le n_{k'} \le m_{k'} - 1$. So the intervals from $m_k - 1$ to $n_{k+2}$ do not overlap for the long runs of one parity. Since $F(A_n)$ decreases in $n$ and is at least $0$, the left sides of @eq:gnc-long add up to at most $F(T)$ for each parity. Hence
$$ \sum_{k \text{ long}} b_k \le \frac{16 \sqrt2 \, r}{c_0} F(T) . $$

*Short runs.* Let $n_k = m_k$. If $k = 0$, then $b_0 = \Delta$. If $k \ge 1$, then $m_k = m_{k-1} + 1$, so $b_k = \frac{\sqrt2}{s} b_{k-1} \le \frac{\sqrt2}{4} b_{k-1}$.

*The sum.* For each $M$
$$ \sum_{k \le M} b_k \le \frac{16 \sqrt2 \, r}{c_0} F(T) + \Delta + \frac{\sqrt2}{4} \sum_{k \le M} b_k . $$
Solve for the sum, let $M \to \infty$ and multiply by $2 + \sqrt2$ from @eq:gnc-run-sum. The factor of $r F(T)/c_0$ is $(2 + \sqrt2) \, 16 \sqrt2 / (1 - \sqrt2/4) < 120$, and the factor of $\Delta$ is $(2 + \sqrt2)/(1 - \sqrt2/4) < 6$.
:::

A branch is a list of the two events "ball" and "rest", as @fig:gnc-tree shows. If a ball comes at each level, then the diameters decrease by the factor $s$, and the weights $2^{n/2}$ increase only by $\sqrt2$. If the rest comes many times in a row, then the weight increases at a fixed diameter, and $F$ has to pay for the last term.

::: figure fig:gnc-tree {fig=p8-gnc-tree width=0.95}
The first five levels of a tree of partitions. At each node the thick line to the right leads to the rest, and the other lines lead to the pieces. Only some pieces are shown. The branch of one point $t$ is in colour, and the number at a node is its index. This branch has the runs $0$ (levels $0$ to $2$), $1$ (level $3$) and $2$ (from level $4$).
:::

Why do we need two scales? A piece lies in a ball of radius $a$, but @eq:gnc-cut speaks about balls of radius $a/r$. Only after two more balls the part is small enough to lie in such a ball. This is the reason for the sum over each parity.

::: check chk:gnc-partition
1. Why does the greedy choice take the largest value of $F$ first? Where does the proof fail for any choice of $t_l$?
2. Let $T$ be finite. What do the parts look like for large $n$, and why is the sum in @eq:gnc-partition finite?
3. Which step uses $F(T) < \infty$, and which step uses $\Delta(T) < \infty$?
:::
