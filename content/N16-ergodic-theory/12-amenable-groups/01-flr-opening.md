---
title: "Where is the time?"
---

A map $T$ gives one line of time. Now let $S$ and $T$ be invertible maps of $X$ with $ST = TS$. The points $S^iT^jx$ with $i, j \in \mathbb{Z}$ form a grid, and no point is the next one. For an average we must choose finite sets of pairs $(i, j)$, for example squares:
$$ A_n f(x) = \frac{1}{n^2} \sum_{0 \le i, j < n} f(S^iT^jx) . $$ {#eq:flr-square-average}

In Chapter 3 the averages at $x$ and at $Tx$ differed by two terms only. For the square, a step by $S$ moves the index set by $(1, 0)$. One column of $n$ points leaves it, and one new column comes in. The share of these $2n$ points is $\frac2n$. It tends to $0$, so we can hope for an invariant limit.

## A group with a large border

Now let $S$ and $T$ be invertible maps with no relation between them. The times are the words in $S$, $T$ and their inverses. They form the free group $F$ on two letters $a, b$, where $a$ stands for $S$ and $b$ for $T$ (@fig:riem-free-group). A natural finite set is the ball $B_n$ of the reduced words with at most $n$ letters.

::: example ex:flr-free-balls (Balls of the free group)
For $n \ge 1$ there are $4 \cdot 3^{n-1}$ reduced words with exactly $n$ letters. So $\lvert B_n \rvert = 1 + 4(1 + 3 + \dots + 3^{n-1}) = 2 \cdot 3^n - 1$. Multiply all words of $B_n$ by $a$ on the left. A word leaves the ball if it has $n$ letters and does not start with $a^{-1}$. For $n \ge 1$ these are three quarters of the words with $n$ letters, so $3^n$. As many are new in $aB_n$. Let $A \triangle B$ be the set of the points in exactly one of $A$ and $B$. Then $\lvert aB_n \triangle B_n \rvert / \lvert B_n \rvert = 2 \cdot 3^n / (2 \cdot 3^n - 1)$. For $n = 1, 2, 3$ this is $\frac65$, $\frac{18}{17}$ and $\frac{54}{53}$. It tends to $1$ and not to $0$.
:::

In the ball of the free group most points lie on the border (@fig:flr-opening). So the averages of $f$ and of $f \circ S$ over $B_n$ need not be close. We will see that no sequence of finite sets of words has a border that becomes small for both steps.

For which groups can we average? We give three answers: finite sets with a small border, a mean on all bounded functions that no step changes, and probabilities on the group that are almost invariant. They define the same groups (@thm:flr-folner). Then we ask what is left of Chapters 3 and 5.

::: check chk:flr-opening
1. In @eq:flr-square-average replace the square by $0 \le i < n$, $0 \le j < k$. What share do the steps $S$ and $T$ change?
2. List the words of $B_1$ and of $aB_1$. Which words are in both?
:::
