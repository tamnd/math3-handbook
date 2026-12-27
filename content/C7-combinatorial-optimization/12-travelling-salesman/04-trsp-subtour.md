---
title: The subtour relaxation
---

## Two short tours

A tour uses exactly two edges at each vertex. This is easy to write with numbers. Let $x_e = 1$ for the edges of the tour and $x_e = 0$ for the others. Then $x(\delta(v)) = 2$ for each vertex $v$, where $x(F)$ is the sum of the $x_e$ with $e \in F$. Now allow all real numbers $x_e \ge 0$ and look for the smallest cost $cx$. What does this linear program do with the map?

It returns the cost 36 with $x_e = 2$ for the four pairs AH, BE, CF and DG, and $x_e = 0$ for the rest. The driver goes from A to H and back, from B to E and back, and so on. All equations hold, but this is not a tour. There are other solutions with whole numbers that are no tours. The two round trips A, B, E, H and C, D, G, F in @fig:trsp-subtours also satisfy each equation.

::: figure fig:trsp-subtours {fig=c7-trsp-subtours width=0.9}
Two round trips, A, B, E, H with 18 km and C, D, G, F with 20 km. Each town has two edges. The dashed curve is the cut of the set $\{A, B, E, H\}$. The roads AC, BC, DE, DH and all other pairs between the two sides are not used, so the cut has the value 0. A tour crosses it at least twice.
:::

What is wrong with them? Nobody ever leaves the set $U = \{A, B, E, H\}$. A tour has to leave it and to come back, so it uses at least two edges of the cut $\delta(U)$. This is one more linear inequality, and there is one for each set of towns.

::: definition def:trsp-subtour-lp (Subtour relaxation) {lean="none: Mathlib has no linear programs over graphs"}
Let $V$ be a set of $n \ge 3$ vertices, let $E$ be the set of all pairs of $V$, and let $c \in \mathbb{R}^E$. The **subtour relaxation** is the linear program
$$ \min cx \quad \text{subject to} \quad x(\delta(v)) = 2 \ (v \in V), \qquad x(\delta(U)) \ge 2 \ (\emptyset \neq U \subsetneq V), \qquad x \ge 0 . $$ {#eq:trsp-subtour}
Its value is $\operatorname{sub}$, and the set of its solutions is the *subtour polytope*.
:::

A set $U$ and its complement give the same inequality. For $\lvert U \rvert = 1$ the inequality follows from the equation. So there are $2^{n-1} - 1 - n$ inequalities left. For eight towns these are 119.

The incidence vector of a tour is a solution, because a tour crosses each cut at least twice. So the program is a relaxation (@def:gopt-relaxation), and $\operatorname{sub} \le \operatorname{opt}$. The polytope is bounded, since the inequalities also give $x_e \le 1$ (@exr:trsp-upper-bound). So the minimum exists.

*The solutions with whole numbers are exactly the tours.* If $x$ has integer entries, then each entry is 0 or 1, and each vertex has two edges with $x_e = 1$. So these edges form disjoint cycles. If there are two or more cycles, the vertices of one cycle are a set $U$ with $x(\delta(U)) = 0$, which is not allowed. So there is one cycle, and it is a tour.

## The value for the map

Give each vertex a price $p_v$ of any sign, and give each cut with $2 \le \lvert U \rvert \le n - 2$ a number $y_U \ge 0$. The dual program is
$$ \max \ 2 \sum_{v} p_v + 2 \sum_{U} y_U \quad \text{subject to} \quad p_u + p_v + \sum_{U \,:\, uv \in \delta(U)} y_U \le c(uv) \ \text{ for each pair } uv . $$ {#eq:trsp-dual}
Here we take one set of each complementary pair. Now read Section 12.1 again. The radii of the disks are the prices, the width of the moat is $y_{\{C, F\}} = 1$, and the condition that we checked for the 28 pairs is the constraint of @eq:trsp-dual. The value is $2 \cdot 18 + 2 \cdot 1 = 38$.

::: example ex:trsp-map-value (The relaxation finds the best tour)
The tour ABCFGDEH is a solution of @eq:trsp-subtour with $cx = 38$, and the disks and the moat are a dual solution of the value 38. By the weak part of @prop:pldy-duality both are optimal, and $\operatorname{sub} = 38 = \operatorname{opt}$.

Without the inequalities of the cuts the value was 36. The disks without the moat are a dual solution of this smaller program with the value 36, and so 36 is its true value. One inequality is enough to go from 36 to 38. The best solutions are not unique: all three best tours and all their mixtures have the value 38.
:::

By complementary slackness (@prop:pldy-slackness) each best solution uses only pairs with equality in @eq:trsp-dual, and these are the 12 roads. It also has $x(\delta(\{C, F\})) = 2$. So a dual solution helps to find all best tours.

In general the prices can be negative, and then the picture with disks fails. A town that lies on the way between many others can get a negative price. And the value can be smaller than $\operatorname{opt}$. Section 12.7 has examples.

## Find the violated inequality

For 40 towns there are more than $5 \cdot 10^{11}$ cut inequalities. No computer writes them all down. But it does not have to. Take a vector $x \ge 0$ that satisfies all degree equations. Think of $x_e$ as the capacity of the edge $e$. Then the inequalities of the cuts say one thing: *the smallest cut of the graph with the capacities $x$ is at least 2.* Chapter 4 finds a smallest cut quickly.

::: proposition prop:trsp-separation (Separation for the subtour relaxation) {lean="none: rests on a theorem that is stated with its source"}
Let $n \ge 3$ and $x \in \mathbb{Q}^E$.

1. An algorithm with $O(n^3)$ steps says that $x$ is in the subtour polytope, or it returns a constraint of @eq:trsp-subtour that $x$ violates.
2. For rational costs, a best solution of the subtour relaxation and its value can be found in polynomial time.
:::

::: proof
*Part 1.* Look at all entries of $x$ and at all sums $x(\delta(v))$. This needs $O(n^2)$ steps. If some $x_e < 0$ or some $x(\delta(v)) \neq 2$, return this constraint. Otherwise all capacities are at least 0, and the algorithm of Stoer and Wagner finds a set $U$ with $\emptyset \neq U \subsetneq V$ and the smallest value $x(\delta(U))$ in $O(n^3)$ steps (@thm:fcut-stoer-wagner). If this value is less than 2, the inequality of $U$ is violated. If it is at least 2, then all of them hold.

*Part 2.* All constraints have the coefficients 0 and 1 and the right sides 0 and 2. So each of them has a size of $O(n^2)$ bits, and the class of all subtour polytopes satisfies the assumptions of @thm:pldy-gls. Part 1 solves the separation problem in polynomial time. So the theorem gives a best solution in polynomial time. The polytope is not empty, because it contains the tours, and it is bounded.
:::

Section 2.8 states @thm:pldy-gls with its source and does not prove it. So the words "in polynomial time" in part 2 rest on this theorem, as in Section 9.5. No other proof of this chapter uses part 2.

In practice one uses the loop of Section 2.9. Start with the degree equations, solve the program, and ask for a smallest cut. If its value is below 2, add its inequality and solve again. By @prop:pldy-loop-correct the loop stops with the right value, because there are finitely many inequalities. Nobody has a polynomial bound for its number of rounds, but on real maps it is small.

```go file=examples/C7/tour/relax.go region=separation
q := big.NewInt(1) // a common denominator
for _, v := range x {
    q.Mul(q, new(big.Int).Div(v.Denom(), new(big.Int).GCD(nil, nil, q, v.Denom())))
}
var edges []flows.Edge
for i, v := range x {
    if v.Sign() > 0 {
        c := new(big.Int).Mul(v.Num(), new(big.Int).Div(q, v.Denom()))
        edges = append(edges, flows.Edge{U: p.Pairs[i][0], V: p.Pairs[i][1], Cap: int(c.Int64())})
    }
}
value, side, _ := flows.StoerWagner(p.N, edges)
if int64(value) >= 2*q.Int64() {
    return polyhedra.Row{}, false
}
p.Sets = append(p.Sets, side)
return p.cutRow(side), true
```

The capacities are fractions. The program multiplies them with a common denominator $q$, so the smallest cut is computed with whole numbers and without errors. The next lines start the loop. The loop maximizes, so the costs get a minus sign.

```go file=examples/C7/tour/relax.go region=relax
p := &Program{N: len(d), Pairs: pairs}
c := make([]*big.Rat, len(pairs)) // the loop maximizes, so the costs get a minus sign
for i, e := range pairs {
    c[i] = big.NewRat(int64(-d[e[0]][e[1]]), 1)
}
rounds, t, err := polyhedra.CuttingLoop(c, p.Degrees(), p.Violated)
```

On the map the loop needs one cut. The first solution has $x_e = 2$ on AH, BE, CF and DG. The routine returns the set $U = \{D, G\}$ with $x(\delta(U)) = 0$. With this inequality the next solution is the tour ACFGDEBH, and no cut is violated. The dual solution of the program is not ours. It has the prices 3, 2, 3, 1, 2, 2, 3, 2 for A to H and the width 1 for $\{D, G\}$, and its value is $2 \cdot 18 + 2 = 38$ too.

This is the method of Dantzig, Fulkerson and Johnson from 1954. They proved by hand that a tour through 49 cities of the United States was the shortest one [@dantzigfulkersonjohnson1954]. They did not write down all inequalities. They added only those that they needed.

::: check chk:trsp-subtour
1. For four vertices, let $x_e = \frac23$ for all six pairs. Is $x$ in the subtour polytope?
2. Write the vector $x$ of question 1 as a mixture of tours.
3. A program for the map contains only the degree equations. Is the vector $x$ with $x_e = 1$ on the edges of the two short tours a corner solution with the smallest cost?
4. Check the dual solution of the program with the prices 3, 2, 3, 1, 2, 2, 3, 2 and the set $\{D, G\}$ for the pairs AC, DE, CD and FG.
:::
