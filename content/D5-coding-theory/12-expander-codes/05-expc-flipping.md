---
title: Decoding by flipping bits
---

A binary word $y$ arrives. A check is unsatisfied if the letters of its positions have the sum 1, and satisfied if the sum is 0. A wrong letter spoils its checks, so a position with many unsatisfied checks looks suspicious.

::: definition def:expc-flipping (Bit flipping algorithm)
Let $G$ be a Tanner graph and let $y$ be a binary word. The **bit flipping algorithm** repeats one step: choose a position that has more unsatisfied than satisfied checks, and change its letter in $y$. It stops when no position has this property.
:::

::: lean def:expc-flipping
:::

We call a position with more unsatisfied than satisfied checks ready. The definition does not say which ready position to choose. The program keeps a queue.

::: algorithm alg:expc-flip (Bit flipping with a queue)
1. input: a Tanner graph and a word $y$
2. for each check find whether it is satisfied, and for each position count its unsatisfied checks
3. put all ready positions into a queue
4. while the queue is not empty: take out its first position $i$, and if $i$ is ready:
5. | flip $y_i$, change the state of each check of $i$, and correct the counts of the positions of these checks
6. | put each position that is ready now into the queue, if its count has grown in step 5
7. output: $y$
:::

In the program `odd[j]` says that check $j$ is unsatisfied, and `bad[i]` is the count of position $i$.

```go file=examples/D5/expander/expander.go region=flip
ready := func(i int) bool { return 2*bad[i] > len(g.Left[i]) }
var queue []int
for i := range y {
    if ready(i) {
        queue = append(queue, i)
    }
}
for ; len(queue) > 0; queue = queue[1:] {
    i := queue[0]
    if !ready(i) {
        continue // an earlier flip has changed its checks
    }
    y[i] = !y[i]
    for _, j := range g.Left[i] {
        odd[j] = !odd[j]
        change := -1
        if odd[j] {
            change = 1
        }
        u += change
        for _, k := range g.Right[j] {
            bad[k] += change
            if change == 1 && ready(k) {
                queue = append(queue, k)
            }
        }
    }
    trace = append(trace, u)
}
```

::: theorem thm:expc-flipping (Flipping corrects a fixed fraction of errors) {lean="none: an invariant of the number of the unsatisfied checks for every order of the flips; the proof is long"}
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander with $\alpha \ge 3/4$. Let $y$ differ from a codeword $x \in C(G)$ in at most $\gamma n/2$ positions. Then the bit flipping algorithm ends with $x$, for every choice of the ready positions.
:::

::: proof
Let $u$ be the number of unsatisfied checks. A flip at a ready position turns more than half of its checks from unsatisfied to satisfied, and the others back. So $u$ falls with each flip, and the algorithm stops.

Let $V$ be the set of wrong positions at some time, and $v = |V|$. The checks are satisfied by $x$. So a check is unsatisfied exactly when it has an odd number of edges to $V$. All unique neighbours of $V$ are unsatisfied. By @thm:expc-unique with $2\alpha - 1 \ge 1/2$,
$$ u > \frac{cv}{2} \quad \text{if } 0 < v \le \gamma n . $$ {#eq:expc-unsatisfied}

*The algorithm does not stop too early.* Let $0 < v \le \gamma n$. Each unsatisfied check has an edge to $V$. So there are at least $u > cv/2$ such edges, and some position of $V$ has more than $c/2$ of them. This position is ready.

*There are never too many errors.* A flip may choose a right position and make it wrong. So $v$ can grow, but only by 1 in a step. Let $k = \lfloor \gamma n \rfloor$, and let $v_0$ and $u_0$ be the values at the start. If $v_0 = 0$, then $y = x$ and no position is ready. Let $v_0 \ge 1$. The integer $2v_0$ is at most $\gamma n$, so $v_0 \le k/2$. Suppose that $v > k$ at some time. Then $v = k$ at an earlier time, and there $u > ck/2$ by @eq:expc-unsatisfied. But at the start each wrong position has $c$ checks, so $u_0 \le cv_0 \le ck/2$, and $u$ never grows. This is a contradiction.

So $v \le \gamma n$ at all times, and at the end $v = 0$.
:::

So the graph of @ex:expc-lines corrects every pattern of 3 errors, because $\gamma n = 6$. The program tests all $\binom{169}{3} = 790{,}244$ patterns of 3 errors, and those of 1 and 2 errors. A larger part of the distance is within reach for $\alpha > 3/4$ (@exr:expc-larger-radius).

## Linear time

::: proposition prop:expc-linear-time (The cost of flipping) {lean="none: the count of the operations of the algorithm; the module has no model of its cost"}
Let $G$ be a Tanner graph with $n$ positions of degree $c \ge 1$ and with $m$ checks of degree at most $d$. For every word $y$, @alg:expc-flip makes at most $m$ flips. It takes $O(cn + cdm)$ operations. For fixed $c$ and $d$ and $m \le cn$ this is $O(n)$.
:::

::: proof
Each operation reads, writes, adds or compares numbers of at most $cn$, which have $O(\log n)$ bits. Steps 2 and 3 use each edge a fixed number of times, so they take $O(cn + m)$ operations.

Each flip lowers the number of unsatisfied checks, so there are at most $u_0 \le m$ flips. One flip changes $c$ checks, and each of them has at most $d$ positions. So it changes at most $cd$ counts and puts at most $cd$ positions into the queue. At most $n + cdm$ positions enter the queue in total, and each is taken out once.

No ready position is missed. A position becomes ready only when its count grows, and then step 6 puts it into the queue. After its own flip it is not ready. So when the queue is empty, no position is ready, as @def:expc-flipping requires.
:::

If each check has a position, then $m \le cn$. So the codes of @prop:expc-good answer the question of Section 12.1. They have rate at least $R$, and one decoder corrects every pattern of at most $\gamma n/2$ errors in $O(n)$ operations.

## What the program shows

We test the decoder with random errors: two runs in @fig:expc-flip, and many in @fig:expc-success. The run with 25 errors starts with 87 unsatisfied checks. They fall to 0 in 51 flips. So 13 flips made a right letter wrong, and 38 flips corrected a wrong one.

::: figure fig:expc-flip {fig=d5-expc-flip width=0.85}
The number of unsatisfied checks after each flip, for two runs on $G_{1000}$. With 25 errors the run ends at the codeword that was sent. With 50 errors it stops with 50 unsatisfied checks and 82 wrong letters.
:::

::: figure fig:expc-success {fig=d5-expc-success width=0.9}
An experiment on the one graph $G_{1000}$. For each number of errors the program decodes 1000 words with random error positions, seed 1. The curve shows the fraction of words that are corrected.
:::

The experiment corrects 978 of 1000 words with 20 errors, 527 with 30 errors, and 22 with 40 errors. It measures random errors on one graph. It does not bound the worst case. For the worst case the theorem gives nothing here: $G_{1000}$ is no expander with $\alpha = 3/4$ and $\gamma n \ge 2$, so $\gamma n/2 < 1$.

::: pitfall pit:expc-single (One error can be too many)
In $G_{1000}$ the positions 710 and 862 have three common checks. If only position 862 is wrong, both positions are ready. The queue takes 710 first and flips it. Then 4 checks are unsatisfied, no position is ready, and the algorithm stops with two wrong letters. Every other single error is corrected. In an expander with $\alpha \ge 3/4$ and $\gamma n \ge 2$ two positions have fewer than $c/2$ common checks.
:::

::: check chk:expc-flipping
1. A graph is a $(5, 1/50, 3/4)$ bipartite expander with 1000 positions. How many errors does @thm:expc-flipping, which needs $\alpha \ge 3/4$, correct in the worst case?
2. All positions have degree 4, and a position has two unsatisfied checks. Is it ready?
3. The algorithm stops, and some checks are unsatisfied. The graph satisfies the hypothesis of @thm:expc-flipping with $\alpha \ge 3/4$. What do you know about the number of errors?
:::
