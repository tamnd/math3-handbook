---
title: Supports and nondegenerate games
---

The count of @sec:lmkh-opening needs two facts: the two supports of an equilibrium have the same size, and a pair of supports carries at most one equilibrium. Both facts fail for some games, and this section names the games for which they hold. For a mixed strategy $x \in \Delta_m$ of the row player, let $\mathrm{BR}_2(x) = \{ j : (B^{\mathsf T} x)_j = \max_l \, (B^{\mathsf T} x)_l \}$ be the set of pure best responses of the column player. For $y \in \Delta_n$, let $\mathrm{BR}_1(y) = \{ i : (A y)_i = \max_l \, (A y)_l \}$. The support of $x$ is $\operatorname{supp} x = \{ i : x_i > 0 \}$.

::: definition def:lmkh-nondegenerate (Nondegenerate game) {lean="none: no Lean tie is planned"}
A bimatrix game $(A, B)$ is a **nondegenerate bimatrix game**, or nondegenerate for short, if $|\mathrm{BR}_2(x)| \le |\operatorname{supp} x|$ for every $x \in \Delta_m$ and $|\mathrm{BR}_1(y)| \le |\operatorname{supp} y|$ for every $y \in \Delta_n$. In words: no mixed strategy with a support of size $k$ has more than $k$ pure best responses. A game that is not nondegenerate is degenerate.
:::

For a pure strategy the condition says that the best response is unique. So a game is degenerate if some row of $B$ has two equal largest entries, or some column of $A$ has two equal largest entries. In the game @eq:lmkh-opening-game the rows of $B$ have the largest entries $4$, $4$ and $4$, each once, and the columns of $A$ have $3$, $4$ and $4$, each once. The condition for all mixed strategies is harder to test, and @sec:lmkh-polytopes turns it into a finite test on the vertices of two polytopes. @exr:lmkh-degenerate gives a degenerate game with infinitely many equilibria.

::: proposition prop:lmkh-supports (Supports in a nondegenerate game) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be a nondegenerate $m \times n$ bimatrix game.

1. If $(x, y)$ is an equilibrium, then $|\operatorname{supp} x| = |\operatorname{supp} y|$.
2. Let $I \subseteq [m]$ and $J \subseteq [n]$ with $|I| = |J|$. There is at most one $x \in \Delta_m$ with $\operatorname{supp} x = I$ and $J \subseteq \mathrm{BR}_2(x)$, and at most one $y \in \Delta_n$ with $\operatorname{supp} y = J$ and $I \subseteq \mathrm{BR}_1(y)$.
3. So each pair $(I, J)$ carries at most one equilibrium with these supports, and the game has at most $\sum_{k} \binom{m}{k} \binom{n}{k}$ equilibria, a finite number.
:::

::: proof
Part 1. By @prop:sgam-support, every column in $\operatorname{supp} y$ is a best response to $x$, so $|\operatorname{supp} y| \le |\mathrm{BR}_2(x)| \le |\operatorname{supp} x|$ by nondegeneracy. In the same way $|\operatorname{supp} x| \le |\mathrm{BR}_1(y)| \le |\operatorname{supp} y|$.

Part 2. Let $k = |I| = |J|$, and suppose that $x \ne x'$ both have the support $I$ and both have every column of $J$ among their best responses. Let $v$ and $v'$ be the best payoffs of the column player against $x$ and $x'$. For a real $t$ put
$$ x(t) = x + t (x' - x) , \qquad w(t) = v + t (v' - v) . $$
For each $j \in J$ the payoff $(B^{\mathsf T} x(t))_j$ is affine in $t$ and equals $v$ at $t = 0$ and $v'$ at $t = 1$, so it equals $w(t)$ for all $t$. Let $T$ be the set of $t \ge 1$ such that $x(t) \ge 0$ and $(B^{\mathsf T} x(t))_l \le w(t)$ for all $l \in [n]$. Each of these conditions is affine in $t$, so $T$ is a closed interval, and $1 \in T$. The vector $x' - x$ is not $0$ and its coordinates sum to $0$, so it has a negative coordinate, and $x(t) \ge 0$ fails for large $t$. So $T$ has a largest point $t^*$. For $t \in T$ the vector $x(t)$ has nonnegative coordinates that sum to $1$, so it is a mixed strategy, its support lies in $I$, and the columns of $J$ give it the best payoff $w(t)$.

At $t^*$ some condition holds with equality and fails for every larger $t$. The conditions $x_i(t) \ge 0$ for $i \notin I$, where $x_i(t) = 0$, and the conditions for $l \in J$ hold for all $t$, so they are not this condition. So one of two things happens. Either $x_i(t^*) = 0$ for some $i \in I$. Then $x(t^*)$ has a support of size at most $k - 1$ and at least $k$ best responses, the columns of $J$. Or $(B^{\mathsf T} x(t^*))_l = w(t^*)$ for some $l \notin J$. Then $x(t^*)$ has a support of size at most $k$ and at least $k + 1$ best responses. Both cases contradict nondegeneracy, so $x = x'$. The proof for $y$ is the same with the roles of the players exchanged.

Part 3. Let $(x, y)$ and $(x', y')$ be equilibria with the supports $I$ and $J$. By @prop:sgam-support, $J \subseteq \mathrm{BR}_2(x) \cap \mathrm{BR}_2(x')$ and $I \subseteq \mathrm{BR}_1(y) \cap \mathrm{BR}_1(y')$, and $|I| = |J|$ by part 1. By part 2, $x = x'$ and $y = y'$. There are $\binom{m}{k} \binom{n}{k}$ pairs with $|I| = |J| = k$.
:::

The proof gives a little more. If $(I, J)$ carries an equilibrium $(x, y)$ with $|I| = |J| = k$, then the $k + 1$ linear equations
$$ \sum_{i \in I} B_{ij} x_i = v \ \ (j \in J) , \qquad \sum_{i \in I} x_i = 1 $$ {#eq:lmkh-indifference}
in the $k + 1$ unknowns $x_i$ ($i \in I$) and $v$ have exactly one solution. Otherwise the solutions form a line or more, and the columns of $J$ tie at each of its points. By nondegeneracy $\mathrm{BR}_2(x) = J$, so the columns outside $J$ are strictly worse at $x$. The points of the line near $x$ have the support $I$ and, by continuity, no best response outside $J$. They contradict part 2. The same holds for the equations of the column player. So an algorithm can skip a pair whose equations have no unique solution.

::: algorithm alg:lmkh-support-enumeration (Support enumeration) {lean="none: the algorithm is not formalized"}
Input: a nondegenerate $m \times n$ bimatrix game $(A, B)$ with rational entries.
1. for $k = 1, \dots, \min(m, n)$, and for each $I \subseteq [m]$ and $J \subseteq [n]$ with $|I| = |J| = k$:
2. | solve @eq:lmkh-indifference for $x$ and $v$, and the same equations with $A$ for $y$ and $u$
3. | if both solutions are unique, $x_i > 0$ on $I$, $y_j > 0$ on $J$, $\max_l (A y)_l = u$ and $\max_l (B^{\mathsf T} x)_l = v$:
4. | | output $(x, y)$
:::

By @prop:sgam-support each output is an equilibrium, and by @prop:lmkh-supports each equilibrium is output exactly once. So @alg:lmkh-support-enumeration lists all equilibria of a nondegenerate game, and it shows again that their number is finite. We call this method **support enumeration**. The program of this chapter has it in exact rational arithmetic, and the body of its loop is short.

```go file=examples/C21/lemke/lemke.go region=support
xI, ok1 := mix(I, J, func(i, j int) *big.Rat { return g.B[i][j] })
yJ, ok2 := mix(J, I, func(j, i int) *big.Rat { return g.A[i][j] })
if !ok1 || !ok2 {
    continue
}
e := Equilibrium{make([]*big.Rat, m), make([]*big.Rat, n)}
for i := range e.X {
    e.X[i] = new(big.Rat)
}
for j := range e.Y {
    e.Y[j] = new(big.Rat)
}
for c, i := range I {
    e.X[i].Set(xI[c])
}
for c, j := range J {
    e.Y[j].Set(yJ[c])
}
if IsEquilibrium(g, e) { // no strategy outside the supports does better
    out = append(out, e)
}
```

The cost depends on the model. Take an $n \times n$ game with integer entries, and count arithmetic operations on rationals. A pair of size $k$ costs two systems of $k + 1$ equations, which Gaussian elimination solves with $O(k^3)$ operations, and the test in step 3 costs $O(n^2)$ more. By @sec:lmkh-opening there are $\binom{2n}{n} - 1 \ge 4^n / (2n + 1) - 1$ pairs, and the algorithm tries each one. A version that stops at the first equilibrium tries them all too if the only equilibrium has the last supports of the loop, and @exr:lmkh-late-support asks for such a game. So in the worst case the cost is of the order of $4^n$ linear systems, up to a factor polynomial in $n$. The numbers in the systems stay small: by Cramer's rule each solution is a ratio of determinants of the entries, with a polynomial number of bits.

::: check chk:lmkh-supports
1. Is the game with $A = B = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ nondegenerate?
2. In a nondegenerate $2 \times 3$ game, which pairs of supports can carry an equilibrium, and how many are there?
3. Why can an equilibrium of a nondegenerate game not have the supports $\{ 1, 2 \}$ and $\{ 3 \}$?
:::
