---
title: Games, transport and complexity
---

This section applies the duality theorem to two classic problems, matrix games and transport. Then it asks how many pivots the simplex method needs, and shows a problem on which Dantzig's rule visits every vertex.

## Matrix games

::: definition def:lpsx-matrix-game (Matrix game)
An $m \times n$ matrix $P$ defines a **matrix game**. The row player chooses a row $i$ and the column player a column $j$, at the same time, and the column player pays $P_{ij}$ to the row player. A **mixed strategy** of the row player is a vector $y \in \Delta_m$, the probabilities of the rows, and a mixed strategy of the column player is an $x \in \Delta_n$. When both play mixed strategies, independently, the expected payment is $\langle y, Px \rangle$.
:::

::: lean def:lpsx-matrix-game
:::

Here $\Delta_m = \{ y \in \mathbb{R}^m : y \ge 0 , \ \sum_i y_i = 1 \}$ is the simplex of probability vectors, as in Chapter 4. For a fixed $y$, the function $x \mapsto \langle y, Px \rangle = \langle P^{\mathsf T} y, x \rangle$ is linear on $\Delta_n$, so its minimum is at a vertex: $\min_{x \in \Delta_n} \langle y, Px \rangle = \min_j (P^{\mathsf T} y)_j$. The column player's best answer to a known $y$ is a pure strategy. In the same way $\max_{y \in \Delta_m} \langle y, Px \rangle = \max_i (Px)_i$.

::: theorem thm:lpsx-minimax (Minimax theorem)
For every real $m \times n$ matrix $P$ there are $y^* \in \Delta_m$, $x^* \in \Delta_n$ and a number $v$ with
$$ \min_j \, (P^{\mathsf T} y^*)_j = v = \max_i \, (P x^*)_i . $$ {#eq:lpsx-minimax}
Hence $\max_{y \in \Delta_m} \min_{x \in \Delta_n} \langle y, Px \rangle = v = \min_{x \in \Delta_n} \max_{y \in \Delta_m} \langle y, Px \rangle$.
:::

::: proof
The column player wants the least $s$ with $Px \le s \mathbf 1$ for some $x \in \Delta_n$, and the row player the largest $t$ with $P^{\mathsf T} y \ge t \mathbf 1$ for some $y \in \Delta_m$:
$$ \begin{aligned} & \text{minimize } s \quad \text{subject to} \quad s \mathbf 1 - Px \ge 0 , \quad \textstyle\sum_j x_j = 1 , \quad x \ge 0 , \quad s \text{ free} ; \\ & \text{maximize } t \quad \text{subject to} \quad t \mathbf 1 - P^{\mathsf T} y \le 0 , \quad \textstyle\sum_i y_i = 1 , \quad y \ge 0 , \quad t \text{ free} . \end{aligned} $$
By the table of @sec:lpsx-duality the second problem is the dual of the first. The $m$ constraints $\ge$ of the first get the dual variables $y_i \ge 0$, and its equation gets the free variable $t$. The column of $x_j \ge 0$ gives the constraint $t - (P^{\mathsf T} y)_j \le 0$, and the free variable $s$ gives the equation $\sum_i y_i = 1$. Both problems are feasible: take any $x \in \Delta_n$ with $s = \max_i (Px)_i$, and any $y \in \Delta_m$ with $t = \min_j (P^{\mathsf T} y)_j$. So the first has a finite value, bounded below by the value of any feasible $t$. By @thm:lpsx-duality both have optimal solutions $(x^*, s^*)$ and $(y^*, t^*)$ with $s^* = t^* =: v$, and at the optimum $s^* = \max_i (Px^*)_i$ and $t^* = \min_j (P^{\mathsf T} y^*)_j$. This is @eq:lpsx-minimax. Then
$$ \max_y \min_x \langle y, Px \rangle \ge \min_j (P^{\mathsf T} y^*)_j = v = \max_i (P x^*)_i \ge \min_x \max_y \langle y, Px \rangle , $$
and @prop:ldual-minimax-inequality gives the other inequality.
:::

::: lean thm:lpsx-minimax
:::

The **minimax theorem** is @thm:ldual-von-neumann, now proved by linear programming, and the pair $(y^*, x^*)$ is a saddle point of $\langle y, Px \rangle$ as in @def:ldual-saddle-point. The number $v$ is the value of the game. The row player can secure $v$ by playing $y^*$, and the column player can hold the payment to $v$ by playing $x^*$.

To solve a game by the simplex method, first add a constant $k$ to all payoffs, so that $P + k$ has entries $\ge 1$. This adds $k$ to the value, which becomes $\ge 1$. Then substitute $u = x / s$: the column player's problem becomes "maximize $\sum_j u_j$ subject to $(P + k) u \le \mathbf 1$, $u \ge 0$", with the slack basis at $u = 0$ feasible. At the optimum $\sum_j u_j = 1 / s^*$, $x^* = s^* u$, and the value of $P$ is $s^* - k$. The row player's strategy comes from the multipliers.

::: algorithm alg:lpsx-game (Solving a matrix game) {lean="none: the routine runs the simplex method, which has no Lean version in Mathlib"}
Input: an $m \times n$ matrix $P$ of integers.
1. choose $k$ with $P_{ij} + k \ge 1$ for all $i, j$
2. solve "minimize $-\sum_j u_j$ subject to $(P + k) u + w = \mathbf 1$, $u, w \ge 0$" by @alg:lpsx-tableau with Bland's rule, from the basis of $w$
3. let $\sigma = \sum_j u_j$ at the optimum, and let $\pi$ be the multipliers of the last basis
4. return the value $1 / \sigma - k$, the strategy $x = u / \sigma$ of the column player and the strategy $y = -\pi / \sigma$ of the row player
:::

The program:

```go file=examples/C4/simplex/simplex.go region=game
k := int64(1)
for _, row := range P {
    for _, p := range row {
        if 1-p > k {
            k = 1 - p // now every payoff p + k is at least 1
        }
    }
}
A := make([][]*big.Rat, m) // [P + k | I]
b := make([]*big.Rat, m)
for i := range A {
    A[i] = make([]*big.Rat, n+m)
    for j := 0; j < n; j++ {
        A[i][j] = big.NewRat(P[i][j]+k, 1)
    }
    for l := 0; l < m; l++ {
        A[i][n+l] = new(big.Rat)
    }
    A[i][n+i].SetInt64(1)
    b[i] = big.NewRat(1, 1)
}
c := make([]*big.Rat, n+m) // minimize −Σu
basis := make([]int, m)
for j := range c {
    c[j] = new(big.Rat)
    if j < n {
        c[j].SetInt64(-1)
    }
}
for i := range basis {
    basis[i] = n + i
}
t, _ := NewTableau(A, b, c, basis)
t.Solve(Bland, 1<<20)
total := new(big.Rat).Neg(t.Value()) // Σu, which is positive
```

The multipliers $\pi$ of step 3 are $\le 0$, since the reduced costs of the slack columns are $-\pi_i \ge 0$, and the dual of the problem of step 2 says $\sum_i (-\pi_i) = \sigma$. So $y = -\pi / \sigma$ lies in $\Delta_m$.

Take the game with the rows $(3, -1, 2)$ and $(-2, 2, 0)$. If the row player plays the first row with probability $q$, the three columns pay $5q - 2$, $2 - 3q$ and $2q$. The column player takes the least of the three, and the row player maximizes this lower envelope. Its highest point is at $q = \frac12$, where $5q - 2 = 2 - 3q = \frac12$. So the value is $\frac12$ and $y^* = (\frac12, \frac12)$. The column player mixes the first two columns as $x^* = (\frac38, \frac58, 0)$, which gives $Px^* = (\frac12, \frac12)$. The third column pays $1$ against $y^*$, more than the value, so by complementary slackness $x^*_3 = 0$. @fig:lpsx-game shows the envelope.

::: figure fig:lpsx-game {fig=c4-lpsx-game width=0.75}
The game with the rows $(3, -1, 2)$ and $(-2, 2, 0)$. The three lines are the payments $5q - 2$, $2 - 3q$ and $2q$ of the columns when the row player plays the first row with probability $q$. The thick accent curve is their lower envelope. Its highest point is at $q = \frac12$, with the value $\frac12$, where the lines of the first two columns cross. The line of the third column passes above it.
:::

In rock-paper-scissors each player shows rock, paper or scissors. Paper beats rock, scissors beat paper, and rock beats scissors, and the loser pays $1$. With the order rock, paper, scissors,
$$ P = \begin{pmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ -1 & 1 & 0 \end{pmatrix} . $$
The matrix is skew-symmetric, $P^{\mathsf T} = -P$, so $\langle y, Py \rangle = 0$ for every $y$. If the row player plays $y^*$, the column player can answer with $x = y^*$ and pay $0$, so $v \le 0$. In the same way $v \ge 0$. So the value is $0$, as for every game with a skew-symmetric matrix. The strategy $(\frac13, \frac13, \frac13)$ is optimal for both players, since $P \mathbf 1 = 0$ and $P^{\mathsf T} \mathbf 1 = 0$: it holds the payment to $0$ against every answer. The test `TestGames` checks both games.

## Transport

::: proposition prop:lpsx-transport-dual (The dual of the transportation problem) {lean="none: the optimality test needs the duality theorem, which Mathlib does not have"}
The dual of the transportation problem @eq:lpsx-transport is
$$ \text{maximize } \ \sum_j d_j v_j - \sum_i s_i w_i \quad \text{subject to} \quad v_j - w_i \le c_{ij} \ \text{for all } i, j . $$ {#eq:lpsx-transport-dual}
A plan $x$ and prices $(v, w)$, both feasible, are optimal if and only if $x_{ij} > 0$ only on routes with $v_j - w_i = c_{ij}$.
:::

::: proof
The variable $x_{ij}$ appears in the supply equation of plant $i$ and in the demand equation of market $j$, both with the coefficient $1$. Give the supply equations the dual variables $-w_i$ and the demand equations the variables $v_j$. Then @def:lpsx-dual gives the objective $\sum_j d_j v_j - \sum_i s_i w_i$ and the constraint $-w_i + v_j \le c_{ij}$ for the column of $x_{ij}$. The second statement is @prop:lpsx-complementary-slackness.
:::

The dual has a reading as a market. A trader buys the goods at plant $i$ at the price $w_i$ and sells them at market $j$ at the price $v_j$. The constraint says that the trader's margin on no route exceeds the cost of transport, so the company has no reason to ship on its own. The trader maximizes the income, and by the duality theorem the best income equals the least cost of transport. The prices are fixed only up to a common constant, since the equations have one redundant row, so we may set $w_1 = 0$.

For the example of @sec:lpsx-programs, the two-phase method finds the plan $x_{11} = 20$, $x_{13} = 10$, $x_{22} = 25$ and $x_{23} = 15$, with the cost $4 \cdot 20 + 9 \cdot 10 + 3 \cdot 25 + 7 \cdot 15 = 350$. Phase one deletes the redundant row. The prices
$$ w = (0, 2) , \qquad v = (4, 5, 9) $$
satisfy $v_j - w_i = c_{ij}$ on the four used routes, and $v_2 - w_1 = 5 \le 6$ and $v_1 - w_2 = 2 \le 5$ on the other two. The dual value is $20 \cdot 4 + 25 \cdot 5 + 25 \cdot 9 - 40 \cdot 2 = 350$. The test `TestTransport` checks the plan.

The transportation problem has a useful property: if the supplies and demands are integers, then every basic feasible solution is an integer vector. The reason is that every square submatrix of its matrix has the determinant $0$ or $\pm 1$. The same holds for the problem of the maximum flow in a network. Its dual is the problem of the minimum cut, and the duality theorem with integer optimal solutions gives the max-flow min-cut theorem of L. Ford and D. Fulkerson [@ford1956]: the largest flow from a source to a sink equals the least capacity of a set of edges whose removal separates them. C7 proves it and its algorithms.

## How many pivots?

@thm:lpsx-bland bounds the number of pivots by the number of bases, $\binom{n}{m}$, which grows exponentially. V. Klee and G. Minty showed that Dantzig's rule can come close to this bound [@klee1972]. In the form of V. Chvátal [@chvatal1983, Chapter 4], their problem is
$$ \text{maximize } \sum_{j=1}^n 10^{n-j} x_j \quad \text{subject to} \quad 2 \sum_{j < i} 10^{i-j} x_j + x_i \le 100^{i-1} \ (i = 1, \dots, n) , \quad x \ge 0 . $$ {#eq:lpsx-klee-minty}
Each constraint $i$ gives $x_i \le 100^{i-1}$. So at a point with $x_i = 0$ the left side of the constraint $i$ is at most $2 \sum_{j < i} 10^{i-j} \, 100^{j-1} < \frac29 \, 100^{i-1}$, and the constraint $i$ and the constraint $x_i \ge 0$ are never both active. A vertex has $n$ active constraints, so it has exactly one of each pair. Conversely, each of the $2^n$ choices of one constraint from each pair gives a vertex, found by forward substitution. The feasible set is a squeezed cube, the **Klee-Minty cube**. Its optimum is $x = (0, \dots, 0, 100^{n-1})$, with the value $100^{n-1}$.

::: proposition prop:lpsx-klee-minty (Klee-Minty cube) {lean="none: the claim is about runs of the simplex method, which has no Lean version in Mathlib"}
On @eq:lpsx-klee-minty, from the vertex $x = 0$, the simplex method with Dantzig's rule takes $2^n - 1$ pivots and visits all $2^n$ vertices.
:::

::: proof
We sketch the induction of [@chvatal1983, Chapter 4]. The constraints $1, \dots, n - 1$ do not contain $x_n$. With $x_n = 0$ the method first runs as on the problem of size $n - 1$, and it takes $2^{n-1} - 1$ pivots to the best vertex of the facet $x_n = 0$. Then $x_n$ enters. On the facet where the constraint $n$ is active, the cost of the first $n - 1$ variables has the opposite sign, and the next $2^{n-1} - 1$ pivots run the path of size $n - 1$ backwards. In all there are $2 (2^{n-1} - 1) + 1 = 2^n - 1$ pivots. The cost coefficients $10^{n-j}$ are chosen so that Dantzig's rule makes exactly these choices, and the cited chapter checks them. The test `TestKleeMinty` checks the count for $n = 3, \dots, 10$.
:::

For $n = 3$ the values along the path are $0$, $100$, $900$, $1000$, $9000$, $9100$, $9900$ and $10000$. Bland's rule takes fewer pivots on these problems: $5, 9, 15, 25, 41, 67, 109$ and $177$ for $n = 3, \dots, 10$. These counts satisfy $a_n = a_{n-1} + a_{n-2} + 1$, so they also grow exponentially, like the powers of the golden ratio. @fig:lpsx-klee-minty shows the path and the counts. Other squeezed cubes defeat other rules, and no pivot rule is known whose count of pivots is bounded by a polynomial in $m$ and $n$ on every problem.

::: figure fig:lpsx-klee-minty {fig=c4-lpsx-klee-minty width=0.95}
(a) The Klee-Minty cube for $n = 3$, squeezed for the drawing. Dantzig's rule runs along $7$ edges from the origin and visits all $8$ vertices before it stops at the top vertex. (b) The numbers of pivots for $n = 3, \dots, 10$ on a logarithmic scale. Dantzig's rule, in accent, takes $2^n - 1$ pivots, from $7$ to $1023$. Bland's rule, in black, takes $5$ to $177$.
:::

In practice the simplex method is fast. On random problems it takes few pivots, as @fig:lpsx-pivots shows, and on problems of industry the count is a small multiple of $m$. The test `TestRandomPivots` solves 20 random problems of size $20 \times 40$ with Bland's rule, and the largest count is $26$, while the number of bases is near $\binom{40}{20} \approx 1.4 \cdot 10^{11}$.

::: figure fig:lpsx-pivots {fig=c4-lpsx-pivots width=0.75}
Mean numbers of pivots of the simplex method on random problems with $m$ rows and $2m$ columns, for $m = 5, 10, \dots, 40$, ten problems for each $m$. Dantzig's rule, in accent, stays below $10$, and Bland's rule, in black, rises to about $23$. Both grow slowly, roughly in proportion to $m$, while the number of bases at $m = 40$ is about $10^{23}$.
:::

Three results explain the gap between the bound and the practice. In 1979 L. Khachiyan showed that the ellipsoid method solves linear programs in a time bounded by a polynomial in the number of bits of the data [@khachiyan1979]. It was the first polynomial algorithm, but it is slow in practice. In 1984 N. Karmarkar found a polynomial interior point method that is also fast in practice [@karmarkar1984]. Interior point methods move through the inside of $P$, not along its edges, and Chapter 9 builds them. In 2004 D. Spielman and S.-H. Teng proved that if the data of any problem are perturbed by small random amounts, then the expected number of pivots of a version of the simplex method is bounded by a polynomial [@spielman2004]. This smoothed analysis helps to explain why bad cases such as the Klee-Minty cube are rare in practice.

::: check chk:lpsx-applications
Solve the game with the matrix $P = \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$: find the value and the optimal strategies of both players.
:::
