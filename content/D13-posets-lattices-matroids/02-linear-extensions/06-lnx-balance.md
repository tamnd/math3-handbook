---
title: Sorting with questions
---

We come back to the judge of @sec:lnx-opening. The known facts form a poset $P$, and the true order is one of its linear extensions. A question asks whether $x$ comes before $y$. This section measures how well a question splits the linear extensions, and proves a lower bound for the number of questions.

Choose a linear extension $L$ of $P$ uniformly at random, so that each of the $e(P)$ extensions has the probability $1/e(P)$. All probabilities in this section are of this kind.

::: definition def:lnx-balance (Shares, balanced pairs and the balance constant) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset, and let $x \ne y$ be elements of $P$. The *share* $p(x, y)$ is the number of linear extensions of $P$ with $x$ before $y$, divided by $e(P)$. A pair of incomparable elements $x, y$ is a **balanced pair** when $1/3 \le p(x, y) \le 2/3$. The **balance constant** of $P$ is
$$ \delta(P) = \max_{x \ne y} \min \bigl( p(x, y), p(y, x) \bigr) , $$
with $\delta(P) = 0$ when $P$ has fewer than two elements.
:::

Since each linear extension puts $x$ before $y$ or $y$ before $x$, $p(x, y) + p(y, x) = 1$. So the minimum in the definition is at most $1/2$, and $0 \le \delta(P) \le 1/2$. If $x < y$, then $p(x, y) = 1$ and $p(y, x) = 0$, so comparable pairs add nothing to the maximum. If $x$ and $y$ are incomparable, then $0 < p(x, y) < 1$ by @prop:lnx-szpilrajn, used for both orders of the pair. So $\delta(P) = 0$ exactly when $P$ is a chain. A pair is balanced exactly when $\min(p(x, y), p(y, x)) \ge 1/3$, so $P$ has a balanced pair if and only if $\delta(P) \ge 1/3$.

::: example ex:lnx-shares (Shares of small posets)
For $2 + 1$, with $a < b$, the extensions are $c a b$, $a c b$ and $a b c$. So $p(a, c) = 2/3$ and $p(c, b) = 2/3$. Both incomparable pairs are balanced, and $\delta(2 + 1) = 1/3$.

For $2 + 2$, with $a < b$ and $c < d$, the map that exchanges $a$ with $c$ and $b$ with $d$ is an automorphism of the poset. It turns each extension with $a$ before $c$ into one with $c$ before $a$. So $p(a, c) = 1/2$, and $\delta(2 + 2) = 1/2$. An antichain with at least two elements has $\delta = 1/2$ for the same reason.
:::

The program computes $\delta(P)$ for all posets with at most five elements, with the table of @alg:lnx-count. For the posets with four elements that are not chains, the values are $1/3$, $2/5$ and $1/2$. For five elements, the values are
$$ \tfrac{1}{3}, \quad \tfrac{4}{11}, \quad \tfrac{3}{8}, \quad \tfrac{2}{5}, \quad \tfrac{3}{7}, \quad \tfrac{4}{9}, \quad \tfrac{7}{15}, \quad \tfrac{1}{2} . $$
No value is less than $1/3$. To compute a share, the program counts the linear extensions with $x$ before $y$. These are the linear extensions of the poset $Q$ of the proof of @prop:lnx-szpilrajn:

```go file=examples/D13/linext/linext.go region=share
q, _ := New(p.N, func(u, v int) bool {
    return p.Less(u, v) || (u == x || p.Less(u, x)) && (v == y || p.Less(y, v))
})
return q.Count()
```

Why are they the same? Each linear extension of $Q$ is a linear extension of $P$ with $x$ before $y$, by that proof. Conversely, let $L$ be a linear extension of $P$ with $x$ before $y$, and let $u \le x$ and $y \le v$. Then $L$ puts $u$ no later than $x$, $x$ before $y$, and $y$ no later than $v$. So $L$ respects each relation of $Q$.

This also describes the game with the judge. After the answer "$x$ before $y$", the possible orders are the linear extensions of $Q$, and $Q$ is again a poset. So after each answer the facts form a poset, and the game goes on with it.

::: proposition prop:lnx-information (The information bound) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset. Each strategy of questions that finds an unknown linear extension of $P$ asks at least $\log_2 e(P)$ questions for some linear extension.
:::

::: proof
A strategy is a [[decision-tree|decision tree]]. Its root is the first question, and each answer leads to the next question or to a leaf, where the strategy names the linear extension. Let $d$ be the largest number of questions on a path from the root to a leaf. A binary tree in which each path has at most $d$ questions has at most $2^d$ leaves. Two different linear extensions cannot end at the same leaf, since the strategy names only one there. So $e(P) \le 2^d$, and $d \ge \log_2 e(P)$.
:::

For an antichain with $n$ elements, this is the classical bound $\log_2 n!$ for sorting by comparisons. For $2 + 1$, it gives at least $\log_2 3 \approx 1.58$ questions, so at least two, as in @sec:lnx-opening.

A balanced pair gives a good question: each answer leaves at most two thirds of the linear extensions. A pair with a share near $0$ or $1$ is a bad question, since one answer leaves nearly all of them. The question is whether a good pair always exists.

To find candidates, we look at the average positions. For $x \in P$, let
$$ \overline{r}(x) = \frac{1}{e(P)} \sum_{L} r_L(x) $$
be the average position of $x$, with the sum over all linear extensions $L$ of $P$. For $2 + 1$, the positions of $a$ in $c a b$, $a c b$ and $a b c$ are $2, 1, 1$, so $\overline{r}(a) = 4/3$. In the same way $\overline{r}(b) = 8/3$ and $\overline{r}(c) = 2$.

::: proposition prop:lnx-average-heights (Two close average positions) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Let $P$ be a finite poset that is not a chain. Then $P$ has two incomparable elements $x$ and $y$ with $\lvert \overline{r}(x) - \overline{r}(y) \rvert < 1$.
:::

::: proof
If $x < y$, then $r_L(y) \ge r_L(x) + 1$ in each linear extension $L$, so $\overline{r}(y) - \overline{r}(x) \ge 1$. Assume that also each incomparable pair has average positions at least $1$ apart. We show that $P$ is a chain.

Under this assumption, the average positions of any two different elements differ by at least $1$. Sort the elements as $x_1, \dots, x_n$ with $\overline{r}(x_1) < \dots < \overline{r}(x_n)$. Each position lies between $1$ and $n$, so each average does too. So $\overline{r}(x_i) \ge \overline{r}(x_1) + (i - 1) \ge i$, and $\overline{r}(x_i) \le \overline{r}(x_n) - (n - i) \le i$. So $\overline{r}(x_i) = i$ for each $i$.

Now we show by induction on $i$ that each linear extension puts $x_i$ in the position $i$. Let this hold for $x_1, \dots, x_{i-1}$. Then the positions $1, \dots, i - 1$ are taken, so $r_L(x_i) \ge i$ in each $L$. The average of these positions is $i$, so each of them is $i$. Hence all linear extensions are the same list $x_1, \dots, x_n$, and $e(P) = 1$. By @cor:lnx-intersection, $P$ is a chain.
:::

For $2 + 1$, both incomparable pairs $a, c$ and $c, b$ have average positions $2/3$ apart. Close average positions do not prove that a pair is balanced. But they give a bound on one share: if $\overline{r}(x) \le \overline{r}(y)$, then $p(x, y) \ge 1/e$. The bound says nothing on $p(y, x)$: for $2 + 1$ we have $p(b, c) = 1/3 < 1/e$. When $\overline{r}(x) = \overline{r}(y)$, both shares are at least $1/e > 1/3$, so the pair is balanced. J. Kahn and N. Linial proved the bound with volumes in 1991 and stated it for pairs with equal average positions [@kahnlinial1991]. The preprint [@aireschanpakpanova2026, Lemma 2.1] notes that their proof covers the general case. @exr:lnx-centroid proves the bound with an inequality of B. Grünbaum on convex bodies.

::: check chk:lnx-balance

1. Let $P$ have the relations $a < c$, $b < c$ and $b < d$ only. Its linear extensions are $a b c d$, $a b d c$, $b a c d$, $b a d c$ and $b d a c$. Compute $p(x, y)$ for each incomparable pair, and $\delta(P)$.
2. For the same poset, compute the four average positions. Which incomparable pairs have average positions less than $1$ apart?
3. Show that each method needs at least $5$ comparisons, in the worst case, to sort four different numbers. Use @prop:lnx-information.
:::
