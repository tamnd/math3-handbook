---
title: The simplex method
---

Start at the corner $(6, 0)$ of the diet region, where the cost is $18$. Two edges leave it: one along the axis $x_2 = 0$ and one along the line $x_1 + 3x_2 = 6$. Along the axis the cost rises. Along the line it falls, and it keeps falling until the edge ends at the corner $(\frac32, \frac32)$. This section turns such a walk into algebra, for problems in any dimension.

## Reduced costs

Fix a feasible basis $B$ with the basic feasible solution $x$. Every solution $x'$ of $Ax' = b$ is determined by its nonbasic entries, since $A_B x'_B = b - \sum_{j \in N} x'_j A_j$. The cost of $x'$ is then also a function of the nonbasic entries, and its coefficients are the reduced costs.

::: definition def:lpsx-reduced-cost (Reduced cost)
Let $B$ be a basis, and let $y \in \mathbb{R}^m$ solve $A_B^{\mathsf T} y = c_B$. The **reduced cost** of the column $j$ is
$$ \bar c_j = c_j - \langle y, A_j \rangle = c_j - \langle c_B, A_B^{-1} A_j \rangle . $$ {#eq:lpsx-reduced-cost}
The numbers $y_i$ are the simplex multipliers of $B$.
:::

::: lean def:lpsx-reduced-cost
:::

The reduced costs of the basic columns are $0$, since $\langle y, A_{B(i)} \rangle = (A_B^{\mathsf T} y)_i = c_{B(i)}$.

::: proposition prop:lpsx-cost-identity (The cost in terms of the nonbasic variables)
Let $x$ be the basic solution of $B$. For every $x'$ with $Ax' = b$,
$$ \langle c, x' \rangle = \langle c, x \rangle + \sum_{j \in N} \bar c_j x'_j . $$ {#eq:lpsx-cost-identity}
:::

::: proof
Since $\bar c = c - A^{\mathsf T} y$ and $\bar c_B = 0$, we have $\langle c, x' \rangle - \langle y, Ax' \rangle = \langle \bar c, x' \rangle = \sum_{j \in N} \bar c_j x'_j$. Also $\langle y, Ax' \rangle = \langle y, b \rangle = \langle y, A_B x_B \rangle = \langle A_B^{\mathsf T} y, x_B \rangle = \langle c_B, x_B \rangle = \langle c, x \rangle$.
:::

::: lean prop:lpsx-cost-identity
:::

::: proposition prop:lpsx-optimality-test (Test of optimality)
If $x$ is the basic feasible solution of $B$ and $\bar c_j \ge 0$ for all $j$, then $x$ is optimal.
:::

::: proof
For $x' \in P$ all $x'_j \ge 0$, so each term of the sum in @eq:lpsx-cost-identity is $\ge 0$, and $\langle c, x' \rangle \ge \langle c, x \rangle$.
:::

::: lean prop:lpsx-optimality-test
:::

If some $\bar c_s < 0$, then @eq:lpsx-cost-identity says that the cost falls when $x_s$ grows from $0$ and the other nonbasic variables stay at $0$. Let $d = A_B^{-1} A_s$. The points with $x'_s = \theta$ and $x'_j = 0$ for the other $j \in N$ are
$$ x'_B = x_B - \theta d , \qquad x'_s = \theta , \qquad \langle c, x' \rangle = \langle c, x \rangle + \theta \, \bar c_s . $$ {#eq:lpsx-edge}
They stay in $P$ as long as $x_B - \theta d \ge 0$. Geometrically, the points with $\theta \ge 0$ form a ray from $x$ along which all the constraints $x_j = 0$, $j \in N$, $j \ne s$, stay active. These are $n - m - 1$ independent constraints, so the ray follows an edge of $P$ when $x$ is a vertex with exactly $n - m$ zero entries.

::: proposition prop:lpsx-ratio-test (Ratio test) {lean="none: the proof that the new list is a feasible basis needs long matrix algebra that Mathlib does not have"}
Let $B$ be a feasible basis, let $\bar c_s < 0$, and let $d = A_B^{-1} A_s$ have a positive entry. Let
$$ \theta^* = \min \Big\{ \frac{x_{B(i)}}{d_i} : d_i > 0 \Big\} , $$ {#eq:lpsx-ratio}
and let $r$ be an index where the minimum is attained. Then the list $B'$ that has $s$ in place of $B(r)$ is a feasible basis. Its basic solution is the point @eq:lpsx-edge with $\theta = \theta^*$, and its cost is $\langle c, x \rangle + \theta^* \bar c_s$, which is lower than $\langle c, x \rangle$ if $\theta^* > 0$.
:::

::: proof
The columns of $A_B$ are a basis of $\mathbb{R}^m$, and $A_s = A_B d = \sum_i d_i A_{B(i)}$ with $d_r \ne 0$. So $A_{B(r)}$ is a combination of $A_s$ and the other columns of $B$, and the columns of $B'$ also span $\mathbb{R}^m$. Hence $A_{B'}$ is invertible. Let $x'$ be the point @eq:lpsx-edge with $\theta = \theta^*$. For $d_i \le 0$, $x'_{B(i)} = x_{B(i)} - \theta^* d_i \ge 0$. For $d_i > 0$, $\theta^* \le x_{B(i)} / d_i$ gives $x'_{B(i)} \ge 0$, with equality for $i = r$. So $x' \ge 0$, $Ax' = b$, and $x'$ is $0$ off $B'$. By @eq:lpsx-basic it is the basic solution of $B'$.
:::

The rule @eq:lpsx-ratio is the **ratio test**. It chooses the basic variable $x_{B(r)}$ that reaches $0$ first as $x_s$ grows, and this variable leaves the basis. The variable $x_s$ enters. If no entry of $d$ is positive, nothing stops the walk.

::: proposition prop:lpsx-unbounded (Unboundedness)
Let $B$ be a feasible basis, let $\bar c_s < 0$, and let $d = A_B^{-1} A_s \le 0$. Then the points @eq:lpsx-edge lie in $P$ for all $\theta \ge 0$, and $p^* = -\infty$.
:::

::: proof
For $d \le 0$ and $\theta \ge 0$, $x_B - \theta d \ge x_B \ge 0$, and the cost $\langle c, x \rangle + \theta \bar c_s$ tends to $-\infty$.
:::

::: lean prop:lpsx-unbounded
:::

The ray of the proof is a certificate of unboundedness: it is a direction $z$ with $Az = 0$, $z \ge 0$ and $\langle c, z \rangle < 0$.

## The tableau

The **simplex method** repeats one step: test the reduced costs, choose an entering column $s$ with $\bar c_s < 0$, find the leaving row $r$ by the ratio test, and exchange. All the numbers that the step needs fit in one table.

::: definition def:lpsx-tableau (Simplex tableau)
The **simplex tableau** of a feasible basis $B$ is the $(m + 1) \times (n + 1)$ array
$$ \begin{array}{c|c} A_B^{-1} A & A_B^{-1} b \\ \hline \bar c^{\mathsf T} & -\langle c_B, x_B \rangle \end{array} $$
Row $i$ of the top part belongs to the basic variable $x_{B(i)}$, and its last entry is the value of $x_{B(i)}$. The bottom row holds the reduced costs and, in its last place, minus the cost of $x$.
:::

::: lean def:lpsx-tableau
:::

The column $j$ of the top part is $A_B^{-1} A_j$, so the column $s$ is the vector $d$ of the ratio test, and the basic columns form an identity matrix. A pivot on the entry $(r, s)$ is one step of Gauss-Jordan elimination. It divides row $r$ by $d_r$ and subtracts multiples of it from the other rows, the bottom row included, to make the other entries of column $s$ zero.

::: proposition prop:lpsx-pivot (A pivot gives the next tableau) {lean="none: the proof that the pivot gives the new tableau needs long row operation algebra"}
Let $B'$ be the basis of @prop:lpsx-ratio-test. The pivot on the entry $(r, s)$ turns the tableau of $B$ into the tableau of $B'$.
:::

::: proof
The row operations multiply the top part on the left by an invertible matrix $E$, so the new top part is $M [A \mid b]$ with $M = E A_B^{-1}$ invertible. In it the columns of $B'$ are the unit vectors, in the order of $B'$, so $M A_{B'} = I$ and $M = A_{B'}^{-1}$. The bottom row starts as $[c^{\mathsf T} - y^{\mathsf T} A \mid -\langle y, b \rangle]$, and the pivot subtracts a multiple of a combination of the rows of $[A \mid b]$. So it stays of the form $[c^{\mathsf T} - y'^{\mathsf T} A \mid -\langle y', b \rangle]$ for some $y'$. Its entries in the columns of $B'$ are $0$, so $A_{B'}^{\mathsf T} y' = c_{B'}$. This makes $y'$ the vector of simplex multipliers of $B'$, and $\langle y', b \rangle = \langle c_{B'}, x'_{B'} \rangle$ as in the proof of @prop:lpsx-cost-identity.
:::

The rule for the choice of $s$ is called a pivot rule. Dantzig's rule takes the column with the most negative reduced cost. It is the rule of steepest descent per unit of $x_s$. Bland's rule of @sec:lpsx-degeneracy takes the first column with a negative reduced cost.

::: algorithm alg:lpsx-tableau (The tableau simplex method) {lean="none: Mathlib has no simplex method, and a Lean version with a proof of correctness would be long"}
Input: the tableau of a feasible basis $B$, and a pivot rule.
1. if $\bar c_j \ge 0$ for all $j$: stop, $x$ is optimal
2. choose $s$ with $\bar c_s < 0$ by the pivot rule
3. if column $s$ has no positive entry in the top part: stop, $p^* = -\infty$
4. choose $r$ by the ratio test @eq:lpsx-ratio; on a tie, take the row whose basic variable has the smallest index
5. pivot on $(r, s)$, set $B(r) \leftarrow s$, and go to step 1
:::

The package `simplex` stores the tableau in exact rational arithmetic, with the type `big.Rat` of Go, so that the tests can check every entry. The pivot of step 5:

```go file=examples/C4/simplex/simplex.go region=pivot
p := new(big.Rat).Inv(t.T[r][s])
for j := range t.T[r] {
    t.T[r][j].Mul(t.T[r][j], p) // row r divided by the pivot
}
clear := func(row []*big.Rat) { // row − row[s] · (row r)
    f := new(big.Rat).Set(row[s])
    if f.Sign() == 0 {
        return
    }
    for j := range row {
        row[j].Sub(row[j], new(big.Rat).Mul(f, t.T[r][j]))
    }
}
for i := range t.T {
    if i != r {
        clear(t.T[i])
    }
}
clear(t.R)
t.Basis[r] = s
t.Pivots++
```

The choice of the entering column under the two rules, and the ratio test:

```go file=examples/C4/simplex/simplex.go region=entering
s := -1
for j := 0; j < len(t.R)-1; j++ {
    if t.R[j].Sign() >= 0 {
        continue
    }
    if rule == Bland {
        return j // the first negative reduced cost
    }
    if s < 0 || t.R[j].Cmp(t.R[s]) < 0 {
        s = j // the most negative reduced cost
    }
}
return s
```

```go file=examples/C4/simplex/simplex.go region=ratio-test
n := len(t.R) - 1
r := -1
var best *big.Rat
for i := range t.T {
    if t.T[i][s].Sign() <= 0 {
        continue
    }
    ratio := new(big.Rat).Quo(t.T[i][n], t.T[i][s]) // how far x_s can rise before x_Basis[i] reaches 0
    if r < 0 || ratio.Cmp(best) < 0 || (ratio.Cmp(best) == 0 && t.Basis[i] < t.Basis[r]) {
        r, best = i, ratio
    }
}
return r
```

## The diet problem by tableau

Start from the basis $x_1, s_1, s_2$ of the corner $(6, 0)$. Its tableau, with the columns $x_1, x_2, s_1, s_2, s_3$, is
$$ \begin{array}{c|ccccc|c} & x_1 & x_2 & s_1 & s_2 & s_3 & \\ \hline x_1 & 1 & 3 & 0 & 0 & -1 & 6 \\ s_1 & 0 & 5 & 1 & 0 & -2 & 8 \\ s_2 & 0 & 2 & 0 & 1 & -1 & 3 \\ \hline & 0 & -7 & 0 & 0 & 3 & -18 \end{array} $$
The reduced cost of $x_2$ is $-7$: each unit of the second food lowers the cost by $7$, while $x_1$, $s_1$ and $s_2$ adjust to keep the equations and $s_3$ stays $0$. So $x_2$ enters. The ratios in its column are $6/3 = 2$, $8/5$ and $3/2$. The smallest is $\frac32$, in the row of $s_2$, so $s_2$ leaves, and the second demand becomes exact. The pivot gives the corner $(\frac32, \frac32)$ with the cost $18 - 7 \cdot \frac32 = \frac{15}2$. In the new tableau only $s_3$ has a negative reduced cost, $-\frac12$. Its ratios are $3$ and $1$, so $s_1$ leaves, and the walk ends at $(1, 2)$ with the cost $7$. The last bottom row is $(0, 0, 1, 1, 0 \mid -7)$, with no negative entry. @fig:lpsx-tableau shows the three tableaux.

::: figure fig:lpsx-tableau {fig=c4-lpsx-tableau width=0.95}
The three tableaux of the diet problem, from the corner $(6, 0)$ of cost $18$ through $(\frac32, \frac32)$ of cost $\frac{15}2$ to $(1, 2)$ of cost $7$. Each tableau has a row for each basic variable and the row of reduced costs at the bottom. The pivot entries are boxed: $2$ in the column of $x_2$ and $\frac12$ in the column of $s_3$. The last bottom row has no negative entry, so the last basis is optimal.
:::

The walk took two pivots, while the enumeration of @sec:lpsx-geometry solves ten systems. @fig:lpsx-vertices shows a walk in space, on the cube $[0, 1]^3$ cut by $x + y + z \le \frac52$ of @fig:cvxs-polytope, for the maximum of $x + 2y + 3z$.

::: figure fig:lpsx-vertices {fig=c4-lpsx-vertices width=0.95}
The simplex method on the cut cube, from the origin to the maximum of $x + 2y + 3z$ at $(\frac12, 1, 1)$, with the value $\frac{11}2$. Each step runs along an edge. (a) Dantzig's rule raises $z$ first, the variable of the largest coefficient, and takes $3$ pivots. (b) Bland's rule raises $x$ first and takes $4$ pivots.
:::

## Termination

Each pivot with $\theta^* > 0$ lowers the cost. If $\theta^* = 0$, the basis changes but the point stays. This can only happen when some basic variable is $0$.

::: theorem thm:lpsx-simplex-finite (The simplex method ends) {lean="none: the claim is about runs of the simplex method, which has no Lean version in Mathlib"}
Suppose that every basic feasible solution of @eq:lpsx-standard has $x_B > 0$. Then @alg:lpsx-tableau, with any pivot rule, stops after finitely many pivots, either with an optimal basic feasible solution or with a column that proves $p^* = -\infty$.
:::

::: proof
At each pivot $x_{B(r)} > 0$ and $d_r > 0$, so $\theta^* > 0$, and by @prop:lpsx-ratio-test the cost falls strictly. A basis determines its point and its cost, so no basis appears twice. There are at most $\binom{n}{m}$ bases, so the method stops after at most $\binom{n}{m}$ pivots. It stops in step 1, where @prop:lpsx-optimality-test applies, or in step 3, where @prop:lpsx-unbounded applies.
:::

The bound $\binom{n}{m}$ is far above what happens in practice. On the diet problem the method makes $2$ pivots and visits $3$ of the $10$ bases, and @sec:lpsx-applications counts the pivots on larger problems.

::: check chk:lpsx-simplex
In the first diet tableau, suppose that the price of the second food were $5$ in place of $2$. Compute the reduced cost of $x_2$ at the corner $(6, 0)$. Which variable enters now?
:::
