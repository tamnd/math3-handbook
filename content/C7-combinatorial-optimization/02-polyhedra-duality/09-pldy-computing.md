---
title: Computing
---

The ellipsoid method is a tool for proofs. In practice we give the inequalities one by one to the simplex method. The programs compute with exact fractions.

## A new row

Let us maximize $2x_1 + 3x_2$ over the polytope of @fig:pldy-integer-hull. The slacks of the two rows are $s_1 = 3 + x_1 - 2x_2$ and $s_2 = 7 - 2x_1 - x_2$. The simplex method ends with $s_1$ and $s_2$ as nonbasic unknowns:
$$ x_1 = \tfrac{11}{5} + \tfrac{1}{5} s_1 - \tfrac{2}{5} s_2, \qquad x_2 = \tfrac{13}{5} - \tfrac{2}{5} s_1 - \tfrac{1}{5} s_2, \qquad 2x_1 + 3x_2 = \tfrac{61}{5} - \tfrac{4}{5} s_1 - \tfrac{7}{5} s_2 . $$
The coefficients of the last equation are at most 0, so $s_1 = s_2 = 0$ is optimal, with the value $61/5$ at $(11/5, 13/5)$. This point violates $x_1 + x_2 \le 4$, a facet of the integer hull. Give the new row the slack $s_3$ and insert the equations for $x_1$ and $x_2$:
$$ s_3 = 4 - x_1 - x_2 = -\tfrac{4}{5} + \tfrac{1}{5} s_1 + \tfrac{3}{5} s_2 . $$
The value $-4/5$ is negative, so the point is not feasible any more. But the coefficients of the objective function did not change, and they are still at most 0. The solution is *dual feasible*. This is the situation for the dual simplex method of @sec:lpsx-duality. It lets the unknown $s_3$ with the negative value leave the basis. The unknown that enters is $s_1$ or $s_2$. Compare $\frac{4}{5} : \frac{1}{5} = 4$ with $\frac{7}{5} : \frac{3}{5} = \frac{7}{3}$. The smaller quotient keeps all coefficients at most 0, so $s_2$ enters. One exchange gives the new optimum $31/3$ at $(5/3, 7/3)$. We did not start again.

## The loop

::: algorithm alg:pldy-cutting-loop (Loop with violated inequalities) {lean="none: checked by the Go tests"}
Input: a row $c$, a finite family $\mathcal{A}$ of inequalities with a separation routine, and a system $Bx \le d$ of rows, valid for all wanted points, for which $\max \{cx : Bx \le d\}$ is finite.
1. Solve the program $\max \{cx : Bx \le d\}$ with the simplex method. Let $x$ be the optimal solution.
2. Ask the routine for an inequality of $\mathcal{A}$ that $x$ violates. If there is none, return $x$.
3. Add the violated inequality to the system.
4. Solve the new program with the dual simplex method, starting at the old basis. If it is infeasible, stop and say that no point satisfies the first rows and $\mathcal{A}$. We see this when a row says that a sum of nonnegative terms is negative. Otherwise let $x$ be the new optimal solution, and go to 2.
:::

::: proposition prop:pldy-loop-correct (The loop is correct) {lean="none: checked by the Go tests"}
Let $P$ be the set of the points that satisfy $Bx \le d$ at the start and all inequalities of $\mathcal{A}$. @alg:pldy-cutting-loop stops after at most $|\mathcal{A}|$ additions. It returns a point with $cx = \max \{cx : x \in P\}$, or it says correctly that $P$ is empty.
:::

::: proof
The solution $x$ of a round satisfies all rows of its program. So the violated inequality is not among them, and each round adds a new member of $\mathcal{A}$. Hence there are at most $|\mathcal{A}|$ additions. The simplex method and the dual simplex method with the rule of Bland stop (@thm:lpsx-bland; the dual method is the primal method on the dual program).

Each program of the loop has a feasible set that contains $P$. So if a program is infeasible, then $P$ is empty. Otherwise its maximum is at most the first one, so it stays finite. If the last $x$ violates nothing, then $x \in P$. Its value is the maximum over a set that contains $P$, so it is the maximum over $P$.
:::

Each round makes one call of the routine and solves one linear program. The proposition bounds the number of rounds only by $|\mathcal{A}|$, which can be exponential. The ellipsoid method has a polynomial bound. In practice the loop needs far fewer rounds than the bound. The value of each round is an upper bound for the true maximum, so we can stop early with a correct bound.

```go file=examples/C7/polyhedra/cutting.go region=cutting-loop
t, err := Solve(c, start)
var rounds []Round
for err == nil {
    x := t.X()
    rounds = append(rounds, Round{X: x, Value: Dot(c, x), Rows: t.M, Pivots: t.Pivots})
    cut, found := violated(x)
    if !found {
        return rounds, t, nil // x satisfies the whole family
    }
    rounds[len(rounds)-1].Cut = &cut
    t.Add(cut)
    err = t.Dual() // the old tableau still has C ≤ 0
}
return rounds, t, err
```

In @fig:pldy-cutting the family $\mathcal{A}$ has the four slanted, upper and right facets of the integer hull, and the loop used two of them.

::: figure fig:pldy-cutting {fig=c7-pldy-cutting width=0.95}
The loop for $2x_1 + 3x_2$ on the polytope of @fig:pldy-integer-hull. The dashed line has the slope of the objective function and goes through the optimal corner. The dotted line belongs to the violated row. Left: the value is $61/5$, and $x_1 + x_2 \le 4$ is violated. Middle: the value is $31/3$, and $x_2 \le 2$ is violated. Right: the value is 10 at the integer point $(2, 2)$. The other two facets of the integer hull were never needed.
:::

## A family with a million members

Now take the family of Section 2.8 with $n = 20$ coordinates, and random integer coefficients from 1 to 50 in $c$. The start system is $0 \le x_j \le n$. The routine sorts, as in Section 2.8.

| $n$ | inequalities | rounds | rows at the end | exchanges | exchanges if each round starts again |
| --- | --- | --- | --- | --- | --- |
| 4 | 15 | 4 | 7 | 8 | 25 |
| 8 | 255 | 10 | 17 | 21 | 117 |
| 12 | 4095 | 22 | 33 | 51 | 376 |
| 16 | 65535 | 35 | 50 | 77 | 1331 |
| 20 | 1048575 | 55 | 74 | 173 | 2183 |

For $n = 20$ the loop adds 54 of the 1048575 inequalities. The last column shows what the dual simplex method saves. The answer can be checked by hand. It pairs the largest coefficient with 20, the second largest with 19, and so on. Chapter 9 proves that this greedy rule is optimal for such families, with a dual solution like the one in @ex:pldy-nested.

## Exact numbers

The unknowns of a basic solution are quotients of determinants, by the rule of Cramer (@cor:cramer). So the fractions stay of moderate size for small integer data. Exact fractions are slow and safe. A program with floating point numbers is fast, but it must decide if $x_1 + x_2 \le 1$ is violated at a point with the sum $1 + 10^{-12}$.

The tests of the package solve 400 small random programs, and compare the primal value with the dual value each time. They also check the numbers of the tables in this chapter.

::: check chk:pldy-computing
1. Finish the example: write $x_1$, $x_2$ and the objective function after the first exchange in terms of $s_1$ and $s_3$.
2. Why must the first program of the loop have a finite maximum? What could the program return otherwise?
3. In the plane example, which two dual multipliers prove the value 10 at the end?
:::
