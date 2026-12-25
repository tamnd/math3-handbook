---
title: Lattice paths and the ballot problem
---

Two candidates stand in an election. Candidate $A$ gets 6 votes and candidate $B$ gets 4. The votes are counted one at a time, in a random order. What is the chance that $A$ leads during the whole count? This is the **ballot problem**, posed by J. Bertrand in 1887. Its answer, $(6 - 4)/(6 + 4) = 1/5$, comes from a count of lattice paths that stay on one side of a line.

## Lattice paths

Chapter 2 counted the lattice paths from $(0, 0)$ by their words in E and N. Here we need paths that start anywhere, and we need their points.

::: definition def:lattice-path (Lattice path)
Let $(a, b)$ and $(c, d)$ be points with integer coordinates, with $a \le c$ and $b \le d$. A **lattice path** from $(a, b)$ to $(c, d)$ is a sequence of points $P_0 = (a, b), P_1, \dots, P_r = (c, d)$ in which each step $P_i - P_{i-1}$ is $(1, 0)$, a step E, or $(0, 1)$, a step N. The path touches a line $L$ if some point $P_i$ lies on $L$.
:::

::: lean def:lattice-path
:::

The number of steps is $r = (c - a) + (d - b)$, since each step adds 1 to one coordinate. A move by $(-a, -b)$ maps the paths from $(a, b)$ to $(c, d)$ one to one onto the paths from $(0, 0)$ to $(c - a, d - b)$. So by @prop:sel-lattice-paths the number of lattice paths from $(a, b)$ to $(c, d)$ is
$$ \binom{(c - a) + (d - b)}{c - a} . $$ {#eq:bin-paths-count}
When $c < a$ or $d < b$ there is no such path, and we count 0.

## The reflection principle

Fix an integer $t$ and the line $L$ with the equation $y = x + t$. The mirror image of a point $(x, y)$ in $L$ is $\sigma(x, y) = (y - t, x + t)$. Applying $\sigma$ twice gives the point back, and $\sigma$ fixes exactly the points of $L$. A point is above $L$ when $y - x > t$ and below $L$ when $y - x < t$, and $\sigma$ exchanges the two sides. The mirror image of a step E is a step N, and the reverse holds too, so $\sigma$ maps a lattice path to a lattice path.

::: theorem thm:reflection-principle (The reflection principle)
Let $L$ be the line $y = x + t$, and let $A$ and $B$ be points with integer coordinates below $L$. Let $A' = \sigma(A)$ be the mirror image of $A$ in $L$. The number of lattice paths from $A$ to $B$ that touch $L$ equals the number of all lattice paths from $A'$ to $B$.
:::

::: proof
Let $P_0, \dots, P_r$ be a path from $A$ to $B$ that touches $L$, and let $P_j$ be the first of its points on $L$. Replace the part before $P_j$ by its mirror image: the new path is $\sigma(P_0), \dots, \sigma(P_j), P_{j+1}, \dots, P_r$. Since $\sigma(P_j) = P_j$ and $\sigma$ maps steps to steps, this is a lattice path from $A'$ to $B$. Call the map $\Phi$.

Now take any lattice path $Q_0, \dots, Q_r$ from $A'$ to $B$. Each step changes $y - x$ by exactly 1. The path starts above $L$ and ends below it, so $y - x$ passes the value $t$ on the way: the path touches $L$. Let $Q_j$ be its first point on $L$, and reflect the part before $Q_j$. This gives a path from $A$ to $B$ that touches $L$, and call this map $\Psi$.

The points before the first touch are off $L$, and $\sigma$ keeps them off $L$. So the first touch of $\Phi(P)$ is still $P_j$, and $\Psi(\Phi(P)) = P$ because $\sigma$ undoes itself. In the same way $\Phi(\Psi(Q)) = Q$. So $\Phi$ is a bijection, and the two sets have the same size.
:::

::: lean thm:reflection-principle
:::

@fig:reflection shows the bijection. The **reflection principle** turns a question about paths that avoid a line into the difference of two counts of all paths, and the count of all paths is @eq:bin-paths-count.

::: figure fig:reflection {fig=d1-reflection width=0.85}
The reflection principle with the line $L$: $y = x + 1$. A path from $A = (0, 0)$ to $B = (7, 5)$ touches $L$ first at $P = (1, 2)$. Its part from $A$ to $P$, drawn solid, has the mirror image from $A' = (-1, 1)$ to $P$, drawn dashed. The rest of the path is shared.
:::

::: corollary cor:bin-paths-below (Paths that stay below the diagonal)
Let $m \ge n \ge 0$. The number of lattice paths from $(0, 0)$ to $(m, n)$ whose points all satisfy $y \le x$ is
$$ \binom{m+n}{n} - \binom{m+n}{n-1} = \frac{m - n + 1}{m + 1} \binom{m+n}{n} . $$
:::

::: proof
A point with integer coordinates has $y > x$ exactly when $y \ge x + 1$, and a path with such a point touches the line $L$: $y = x + 1$. This is because $y - x$ changes in steps of 1 from the value 0 at the start. So the paths we want are all paths minus those that touch $L$. Both $(0, 0)$ and $(m, n)$ are below $L$. By @thm:reflection-principle the paths that touch $L$ match the paths from $\sigma(0, 0) = (-1, 1)$ to $(m, n)$, with $m + 1$ steps E and $n - 1$ steps N, and @eq:bin-paths-count counts them as $\binom{m+n}{n-1}$. For the second form, $\binom{m+n}{n-1} = \frac{n}{m+1}\binom{m+n}{n}$ by @eq:bin-factorial-formula.
:::

::: lean cor:bin-paths-below
:::

For $m = n$ the corollary counts the paths from $(0, 0)$ to $(n, n)$ that never go above the diagonal: there are $\frac{1}{n+1}\binom{2n}{n}$ of them. These are the Catalan numbers $1, 1, 2, 5, 14, 42, \dots$, the subject of Chapter 7. @exr:bin-catalan-paths lists the five paths for $n = 3$.

## The ballot problem

::: theorem thm:ballot (The ballot theorem)
Let $a > b \ge 0$ be integers. In an election, candidate $A$ gets $a$ votes and candidate $B$ gets $b$ votes. Of the $\binom{a+b}{a}$ orders in which the votes can be counted, exactly
$$ \frac{a - b}{a + b} \binom{a + b}{a} $$
have $A$ strictly ahead after each vote.
:::

::: proof
An order of counting is a word of length $a + b$ with $a$ letters A and $b$ letters B. Read it as a lattice path from $(0, 0)$ to $(a, b)$, with a step E for each A and a step N for each B. After $i$ votes the path is at $(x, y)$, where $x$ and $y$ are the votes of $A$ and of $B$ so far. So we must count the paths whose points after the start all satisfy $x > y$, that is, lie below the line $L$: $y = x$.

Such a path must begin with E, to the point $(1, 0)$. After that it is a path from $(1, 0)$ to $(a, b)$ that does not touch $L$. Both points are below $L$, since $b < a$. By @thm:reflection-principle with $t = 0$, the paths from $(1, 0)$ to $(a, b)$ that touch $L$ match all paths from $\sigma(1, 0) = (0, 1)$ to $(a, b)$. By @eq:bin-paths-count the number we want is
$$ \binom{a + b - 1}{a - 1} - \binom{a + b - 1}{a} = \frac{a}{a+b}\binom{a+b}{a} - \frac{b}{a+b}\binom{a+b}{a} = \frac{a - b}{a + b}\binom{a+b}{a} , $$
where the middle step uses @eq:bin-factorial-formula.
:::

::: lean thm:ballot
:::

When all orders of counting are equally likely, the chance that $A$ leads from start to end is $(a - b)/(a + b)$. In the opening election this is $2/10 = 1/5$, and of the $\binom{10}{6} = 210$ orders, 42 keep $A$ ahead. The answer depends only on the margin as a share of all votes: 60 percent against 40 percent gives $1/5$ whether there are 10 voters or ten million. @fig:ballot-paths shows the five good orders for $a = 4$ and $b = 2$, where $\frac{2}{6} \binom{6}{4} = 5$.

::: figure fig:ballot-paths {fig=d1-ballot-paths width=0.95}
The five orders of counting 4 votes for $A$ and 2 for $B$ in which $A$ stays strictly ahead, as lattice paths from $(0, 0)$ to $(4, 2)$. A step right is a vote for $A$, a step up a vote for $B$. After the start, each path stays strictly below the dashed diagonal $y = x$. Under each path is its word.
:::

The tests of `examples/D1/binomial` check @thm:ballot by listing all orders for $a \le 12$, and check the count of paths that touch $y = x + 1$ in @cor:bin-paths-below for $m \le 10$.

::: check chk:bin-paths
1. How many lattice paths go from $(2, 1)$ to $(5, 4)$?
2. What is the mirror image of $(3, 0)$ in the line $y = x + 2$?
3. In an election with 5 votes for $A$ and 3 for $B$, in how many orders of counting is $A$ strictly ahead throughout?
:::
