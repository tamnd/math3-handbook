---
title: Degeneracy and cycling
---

@thm:lpsx-simplex-finite assumed that every basic variable is positive. Many problems of practice break this assumption, and then a pivot can change the basis without moving the point. This section shows that the method can then return to a basis it has visited, and gives a pivot rule that prevents this.

## Degenerate vertices

::: definition def:lpsx-degenerate (Degenerate basic feasible solution)
A basic feasible solution $x$ of the basis $B$ is a **degenerate basic feasible solution** if $x_{B(i)} = 0$ for some $i$, that is, if $x$ has fewer than $m$ positive entries.
:::

::: lean def:lpsx-degenerate
:::

At a degenerate $x$ more than $n - m$ of the constraints $x_j \ge 0$ are active. Then several bases can name the same point: any $m$ independent columns that contain the columns of the positive entries give a basis with the basic solution $x$. Geometrically, more hyperplanes pass through the vertex than its dimension needs. @fig:lpsx-degenerate shows this in the plane and in space.

::: figure fig:lpsx-degenerate {fig=c4-lpsx-degenerate width=0.95}
Degenerate vertices. (a) The unit square with the extra constraint $x + y \le 2$. Three lines pass through the corner $(1, 1)$, and any two of them fix it. (b) A square pyramid with the apex $(\frac12, \frac12, 1)$. Four planes pass through the apex, and any three of them fix it. In standard form each set of active constraints that fixes the vertex gives a basis, so several bases name one vertex.
:::

At a degenerate basis the ratio test can give $\theta^* = 0$: if $x_{B(i)} = 0$ and $d_i > 0$, then $x_s$ cannot grow at all. The pivot is then a degenerate pivot. It changes the basis, but by @prop:lpsx-ratio-test the point and the cost stay the same. A degenerate pivot is not a waste in general, since the next basis can allow a positive step. But a run of degenerate pivots can also come back to a basis that it has visited. Then a deterministic pivot rule repeats the same pivots forever. This is **cycling**.

## Beale's example

E. Beale found a problem with $7$ variables and $3$ equations on which the rule of Dantzig cycles [@beale1955]. We use the form of [@bertsimas1997]:
$$ \begin{aligned} \text{minimize } \ & -\tfrac34 x_4 + 20 x_5 - \tfrac12 x_6 + 6 x_7 \\ \text{subject to } \ & x_1 + \tfrac14 x_4 - 8 x_5 - x_6 + 9 x_7 = 0 , \\ & x_2 + \tfrac12 x_4 - 12 x_5 - \tfrac12 x_6 + 3 x_7 = 0 , \\ & x_3 + x_6 = 1 , \qquad x \ge 0 . \end{aligned} $$ {#eq:lpsx-beale}
The basis $x_1, x_2, x_3$ has the basic feasible solution $x = (0, 0, 1, 0, 0, 0, 0)$. It is degenerate, since $x_1 = x_2 = 0$.

::: proposition prop:lpsx-beale-cycles (Beale's example cycles) {lean="none: the claim is about a run of the simplex method, which has no Lean version in Mathlib"}
Start @alg:lpsx-tableau on @eq:lpsx-beale from the basis $x_1, x_2, x_3$, with Dantzig's rule for the entering variable and the smallest index on a tie in the ratio test. Then the six pivots

| Pivot | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Enters | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $x_1$ | $x_2$ |
| Leaves | $x_1$ | $x_2$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ |

are all degenerate, and they bring the basis back to $x_1, x_2, x_3$. So the method cycles.
:::

::: proof
Each step is a computation with the tableau. At the start the reduced costs are the costs, since $c_B = 0$. The most negative one is $-\frac34$, so $x_4$ enters. Its column has the entries $\frac14$ and $\frac12$ in the rows of $x_1$ and $x_2$, both with the ratio $0$, and the tie goes to $x_1$. The other five pivots are found in the same way. In each of them the leaving variable has the value $0$, so $\theta^* = 0$, and the point stays at $x$. The test `TestBeale` of the package checks all six tableaux in exact arithmetic.
:::

The cost never moves from $0$, while the optimal value is $-\frac54$, at the point $(\frac34, 0, 0, 1, 0, 1, 0)$. The point $x$ is not optimal, and still the method never leaves it.

## Bland's rule

::: definition def:lpsx-bland (Bland's rule)
**Bland's rule** chooses the entering variable $x_s$ with the smallest index $s$ among those with $\bar c_s < 0$. In the ratio test it chooses, among the rows that attain the minimum, the row whose basic variable has the smallest index.
:::

::: lean def:lpsx-bland
:::

The rule is due to R. Bland [@bland1977]. It is the rule of steps 2 and 4 of @alg:lpsx-tableau with the smallest index in both places. On Beale's example it makes the same first three pivots as Dantzig's rule. At the fourth basis it brings in $x_1$, where Dantzig's rule brings in $x_7$, and it ends after six pivots at the optimal point.

::: theorem thm:lpsx-bland (Bland's rule does not cycle) {lean="none: the claim is about runs of the simplex method, which has no Lean version in Mathlib"}
With Bland's rule, @alg:lpsx-tableau never visits a basis twice. So it stops after at most $\binom{n}{m}$ pivots, with an optimal basic feasible solution or with a proof that $p^* = -\infty$.
:::

The proof has three steps. First, a cycle stays at one point, and the variables that enter or leave in the cycle are $0$ there. Second, take the largest index $q$ of such a variable, and compare the basis where $q$ leaves with the basis where $q$ enters. A direction of the first basis and the reduced costs of the second give a sum with a known sign. Third, the sign forces a smaller index that ties with $q$ in the ratio test, and Bland's rule would have chosen it.

::: proof
Suppose that the method visits a basis twice. Since the rule is deterministic, the bases between the two visits form a cycle $B^0, B^1, \dots, B^k = B^0$. The cost never rises and comes back to its start, so every pivot of the cycle has $\theta^* = 0$, and all the bases of the cycle have the same basic solution $x$. Call a variable fickle if it enters at some pivot of the cycle. Each fickle variable is nonbasic at some basis of the cycle, so $x_j = 0$ for every fickle $j$. Let $q$ be the largest fickle index.

The variable $x_q$ enters at some pivot of the cycle, and the cycle comes back to the basis before that pivot, where $x_q$ is nonbasic. So $x_q$ also leaves at some pivot. Let $B$ be a basis of the cycle at which $x_q$ leaves, and let $x_s$ be the variable that enters there. Then $s$ is fickle and $s \ne q$, so $s < q$. Let $B'$ be a basis of the cycle at which $x_q$ enters, with the reduced costs $\bar c'$. Since Bland's rule chose $q$ at $B'$,
$$ \bar c'_q < 0 \quad \text{and} \quad \bar c'_j \ge 0 \ \text{for all } j < q . $$ {#eq:lpsx-bland-choice}

Let $d = A_B^{-1} A_s$, and define $z \in \mathbb{R}^n$ by $z_s = 1$, $z_{B(i)} = -d_i$, and $z_j = 0$ for the other $j$. Then $Az = A_s - A_B d = 0$. For any vector $y$, $\langle c - A^{\mathsf T} y, z \rangle = \langle c, z \rangle$. With the multipliers of $B$ this gives $\langle c, z \rangle = \bar c_s$, since the reduced costs of $B$ are $0$ on $B$. With the multipliers of $B'$ it gives
$$ \sum_{j} \bar c'_j z_j = \bar c_s < 0 . $$ {#eq:lpsx-bland-sum}

Look at the terms of @eq:lpsx-bland-sum. For $j = s$ the term is $\bar c'_s \ge 0$, by @eq:lpsx-bland-choice and $s < q$. For $j = q$, let $x_q$ be in row $r$ of $B$. Since $q$ leaves at $B$, $d_r > 0$, so $z_q = -d_r < 0$ and the term $\bar c'_q z_q$ is positive. So some other term is negative: there is a $j \ne s, q$ with $\bar c'_j z_j < 0$. Since $z_j \ne 0$, $j$ is basic at $B$. Since $\bar c'_j \ne 0$, $j$ is nonbasic at $B'$. So $x_j$ leaves at some pivot between $B$ and $B'$. Since the cycle comes back to $B$, $x_j$ enters again at a later pivot. So $j$ is fickle and $j < q$. By @eq:lpsx-bland-choice $\bar c'_j \ge 0$, so $\bar c'_j > 0$ and $z_j < 0$. In the row $i$ of $x_j$ at $B$ this means $d_i > 0$. Since $j$ is fickle, $x_j = 0$, and the ratio of row $i$ is $0 = \theta^*$. So the rows of $x_j$ and $x_q$ tie in the ratio test at $B$, and Bland's rule takes the smaller index $j$, not $q$. This contradiction shows that no basis is visited twice.

There are at most $\binom{n}{m}$ bases. So the method stops after at most $\binom{n}{m}$ pivots, in step 1 or in step 3 of @alg:lpsx-tableau.
:::

Bland's rule pays for its safety with speed. It ignores the size of the reduced costs, and on most problems it takes more pivots than Dantzig's rule, as @sec:lpsx-applications shows. Two other ways out are older. The lexicographic rule of Dantzig, Orden and Wolfe breaks the ties of the ratio test by the rows of $A_B^{-1}$, each divided by its $d_i$ and compared entry by entry. This has the effect of a perturbation of $b$ by $(\varepsilon, \varepsilon^2, \dots, \varepsilon^m)$ for a tiny $\varepsilon > 0$ [@dantzig1963]. It also never cycles and leaves the choice of the entering variable free. Codes in floating point do not test for an exact $0$ anyway: they perturb $b$ by small random amounts, and cycling is then rare in practice. But long runs of degenerate pivots, called stalling, are common on large problems.

::: check chk:lpsx-degeneracy
Write the square of @fig:lpsx-degenerate (a) in standard form with the slack variables $s_1$, $s_2$, $s_3$ of $x \le 1$, $y \le 1$ and $x + y \le 2$. List the bases that name the corner $(1, 1)$, and show that each is degenerate.
:::
