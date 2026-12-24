---
title: Starting the method
---

The simplex method needs a feasible basis to start. For the diet problem we found one by looking at the picture. For a problem of the form $Ax \le b$ with $b \ge 0$ the slack variables give one, since $x = 0$ is feasible. In general no feasible point is known, and the problem may have none. This section finds a first basis by solving a second linear program, for which a start is obvious.

## Phase one

Multiply each row of $Ax = b$ with $b_i < 0$ by $-1$. This changes neither the problem nor its feasible set, and now $b \ge 0$. Add one artificial variable $a_i \ge 0$ to each row, and minimize their sum:
$$ \text{minimize } \ \sum_{i=1}^m a_i \quad \text{subject to} \quad Ax + a = b , \quad x \ge 0 , \quad a \ge 0 . $$ {#eq:lpsx-phase-one}
The columns of $a$ form the identity matrix, so the artificial variables are a basis, with the basic feasible solution $x = 0$, $a = b$. The problem @eq:lpsx-phase-one is the phase-one problem.

::: proposition prop:lpsx-phase-one (Phase one) {lean="none: the claim is about runs of the simplex method, which has no Lean version in Mathlib"}
Let $b \ge 0$, and solve @eq:lpsx-phase-one by @alg:lpsx-tableau with Bland's rule, from the basis of the artificial variables. The method stops with an optimal basis, of value $w^* \ge 0$, and with multipliers $y$.

1. If $w^* = 0$, the $x$ part of the final point lies in $P = \{ x : Ax = b , \ x \ge 0 \}$.
2. If $w^* > 0$, then $P$ is empty, and $u = -y$ satisfies $A^{\mathsf T} u \ge 0$ and $\langle b, u \rangle = -w^* < 0$.
:::

::: proof
The cost of @eq:lpsx-phase-one is at least $0$, so step 3 of @alg:lpsx-tableau never stops the method, and by @thm:lpsx-bland it stops in step 1 with an optimal basis. If $x \in P$, then $(x, 0)$ is feasible for @eq:lpsx-phase-one with the cost $0$, so $w^* = 0$. Conversely, if $w^* = 0$, then the final $a$ is $0$, and $Ax = b$, $x \ge 0$. This proves part 1, and it shows that $P$ is empty when $w^* > 0$.

For part 2, the cost vector of @eq:lpsx-phase-one is $0$ on the columns of $x$ and $1$ on the columns of $a$, and the matrix is $[A \mid I]$. The final reduced costs are $\ge 0$. On the column $x_j$ this says $0 - (A^{\mathsf T} y)_j \ge 0$, so $A^{\mathsf T} u \ge 0$. The final cost is $w^* = \langle y, b \rangle$, as in the proof of @prop:lpsx-cost-identity, so $\langle b, u \rangle = -w^* < 0$.
:::

Part 2 is the second system of Farkas's lemma (@thm:cvxs-farkas). So phase one gives a computational proof of one half of the lemma, and when the data are rational it gives a rational certificate. If some rows were multiplied by $-1$ at the start, the entries of $u$ in those rows change sign as well.

At the end of part 1, some artificial variables can still be basic, at the value $0$. Take such an $a_i$ in the row $r$ of the tableau. If the row has a nonzero entry in some column $j$ of $A$, pivot on it. The ratio test is not needed, since $a_i = 0$ and the pivot moves nothing; the entry may be negative. If the row is $0$ in all the columns of $A$, then $w^{\mathsf T} A = 0$ for the nonzero vector $w = A_B^{-\mathsf T} e_r$, so the rows of $A$ are dependent. The row $r$ of the tableau then says $a_i = 0$ and nothing more, and we delete it. This is how phase one finds the redundant row of the transportation problem.

## The two-phase method

::: algorithm alg:lpsx-two-phase (The two-phase method) {lean="none: Mathlib has no simplex method, and a Lean version with a proof of correctness would be long"}
Input: $A$, $b$ and $c$ of @eq:lpsx-standard, and a pivot rule.
1. multiply each row with $b_i < 0$ by $-1$
2. phase one: solve @eq:lpsx-phase-one by @alg:lpsx-tableau from the basis of the artificial variables
3. if $w^* > 0$: stop, the problem is infeasible, with the certificate $u$ of @prop:lpsx-phase-one
4. for each artificial variable that is still basic:
    1. if its row has a nonzero entry in a column of $A$: pivot on that entry
    2. otherwise: delete the row
5. delete the columns of the artificial variables, and compute the bottom row from $c$ for the current basis
6. phase two: solve the problem by @alg:lpsx-tableau from this basis
:::

The **two-phase method** is this algorithm. The listing builds the phase-one problem and reads the certificate when phase one ends with a positive value:

```go file=examples/C4/simplex/simplex.go region=phase-one
aux := make([][]*big.Rat, m) // [A | I] with every b_i ≥ 0
rhs := make([]*big.Rat, m)
sign := make([]int, m)
for i := range A {
    sign[i] = 1
    if b[i].Sign() < 0 {
        sign[i] = -1
    }
    aux[i] = make([]*big.Rat, n+m)
    for j := 0; j < n; j++ {
        aux[i][j] = new(big.Rat).Mul(A[i][j], big.NewRat(int64(sign[i]), 1))
    }
    for k := 0; k < m; k++ {
        aux[i][n+k] = new(big.Rat)
    }
    aux[i][n+i].SetInt64(1)
    rhs[i] = new(big.Rat).Abs(b[i])
}
cost := make([]*big.Rat, n+m) // the sum of the artificial variables
basis := make([]int, m)
for j := range cost {
    cost[j] = new(big.Rat)
    if j >= n {
        cost[j].SetInt64(1)
        basis[j-n] = j
    }
}
t, _ := NewTableau(aux, rhs, cost, basis) // the artificial basis is feasible
t.Solve(rule, limit)
if t.Value().Sign() > 0 { // no x ≥ 0 has Ax = b
    y, _ := Prices(aux, cost, t.Basis)
    for i := range y {
        y[i].Mul(y[i], big.NewRat(int64(-sign[i]), 1))
    }
    return Infeasible, t, t.Pivots, y
}
```

On the diet problem @eq:lpsx-diet-standard, phase one starts at $x = 0$, where the artificial variables are $4$, $3$ and $6$, with the sum $13$. Dantzig's rule brings in $x_2$, and the ratio test stops it at $x_2 = 2$, where the third row is met. Two more pivots bring the sum to $\frac15$ and then to $0$, at the corner $(\frac32, \frac32)$. Phase two starts there with the second tableau of @fig:lpsx-tableau, and one pivot gives $(1, 2)$. @fig:lpsx-phase-one shows the path. The test `TestDietTwoPhase` checks the counts of pivots, $3$ and $1$.

::: figure fig:lpsx-phase-one {fig=c4-lpsx-phase-one width=0.75}
The two-phase method on the diet problem. Phase one goes from the origin to $(0, 2)$, to $(\frac65, \frac85)$ and to $(\frac32, \frac32)$, and the sum of the artificial variables falls from $13$ to $3$, to $\frac15$ and to $0$. The first three points lie outside the region. Phase two then takes one pivot to the optimal corner $(1, 2)$.
:::

Now add the budget of Chapter 1 to the diet problem, as the fourth row $3x_1 + 2x_2 + s_4 = 6$. Phase one ends after three pivots with $w^* = 1$, and its multipliers give
$$ u = (-1, -1, 0, 1) , \qquad A^{\mathsf T} u = (0, 0, 1, 1, 0, 1) \ge 0 , \qquad \langle b, u \rangle = -4 - 3 + 6 = -1 . $$
These are the multipliers of the certificate in @sec:cvxs-farkas, up to the signs of the rows. They say again that the first two demands force $3x_1 + 2x_2 \ge 7$, while the budget allows at most $6$. The test `TestBudgetInfeasible` checks the certificate.

::: corollary cor:lpsx-three-outcomes (Every linear program is decided) {lean="none: the claim is about runs of the simplex method, which has no Lean version in Mathlib"}
The two-phase method with Bland's rule stops after finitely many pivots on every problem @eq:lpsx-standard. It ends in exactly one of three ways: with a certificate that $P$ is empty, with a ray in $P$ along which the cost tends to $-\infty$, or with an optimal basic feasible solution.
:::

::: proof
Phase one stops by @prop:lpsx-phase-one. If $w^* > 0$, the problem is infeasible. Otherwise step 4 gives a feasible basis of the problem with the redundant rows deleted, which has the same feasible set. Phase two then stops by @thm:lpsx-bland, in step 3 with the ray of @prop:lpsx-unbounded or in step 1 with an optimal basis.
:::

The corollary proves both parts of @thm:lpsx-fundamental again, with an algorithm: if $P$ is not empty, phase one finds a basic feasible solution, and if $p^*$ is finite, the minimum is attained at one.

An older way to start is the big-M method. It solves one problem, with the cost $\langle c, x \rangle + M \sum_i a_i$ for a large number $M$. If $M$ is large enough, the artificial variables are $0$ at the optimum whenever $P$ is not empty and $p^*$ is finite. But no one knows in advance how large $M$ must be, and in floating point a large $M$ swamps the true costs and spoils the reduced costs. The two-phase method needs no such number, so codes use it or a variant of it.

::: check chk:lpsx-start
Phase one of a problem ends with $w^* = 0$, but the artificial variable $a_2$ is still basic, in a row with the entry $0$ in every column of $A$. What does this say about the rows of $A$? What should the method do with the row?
:::
