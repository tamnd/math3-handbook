---
title: Nash equilibrium
---

Dominance often leaves many strategies. In the battle of the sexes it removes nothing. Nash equilibrium asks for less than dominance: a profile at which each player plays a best response to the others.

::: definition def:sgam-nash-equilibrium (Nash equilibrium) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game. A mixed profile $\sigma$ is a **Nash equilibrium** if for each player $i$ and each $\tau_i \in \Delta(S_i)$,
$$ u_i(\sigma_i, \sigma_{-i}) \ge u_i(\tau_i, \sigma_{-i}) . $$
A pure equilibrium is a Nash equilibrium in which each $\sigma_i$ is a point mass.
:::

In this book an equilibrium of a game in strategic form is a Nash equilibrium. A pure profile $s$ is an equilibrium if and only if $u_i(s) \ge u_i(t, s_{-i})$ for each $i$ and each $t \in S_i$, since by @prop:sgam-multilinear a mixed $\tau_i$ cannot do better than the best pure strategy. The next result turns the infinitely many inequalities of the definition into finitely many.

::: proposition prop:sgam-support (Support condition) {lean="none: no Lean tie is planned"}
A mixed profile $\sigma$ of a finite game is a Nash equilibrium if and only if, for each player $i$, each $t \in S_i$ with $\sigma_i(t) > 0$ is a best response to $\sigma_{-i}$. In a bimatrix game, $(x, y)$ is an equilibrium if and only if
$$ x_k > 0 \implies (A y)_k = \max_l \, (A y)_l , \qquad y_k > 0 \implies (B^{\mathsf T} x)_k = \max_l \, (B^{\mathsf T} x)_l . $$ {#eq:sgam-support}
:::

::: proof
By the definition, $\sigma$ is an equilibrium if and only if each $\sigma_i$ maximizes $u_i(\cdot, \sigma_{-i})$ on $\Delta(S_i)$. By part 4 of @prop:sgam-multilinear this holds if and only if each $t$ in the support of $\sigma_i$ maximizes $u_i(\cdot, \sigma_{-i})$ on $S_i$. In a bimatrix game $u_1(k, y) = (A y)_k$ and $u_2(x, k) = (B^{\mathsf T} x)_k$.
:::

So in an equilibrium each player is indifferent between the pure strategies that she uses. This explains the computation of @sec:sgam-opening: in matching pennies the mixture of the column player must leave the row player indifferent, and the other way round.

::: proposition prop:sgam-survive (Equilibria survive elimination) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game with the set $X^\infty$ of @thm:sgam-iterated-elimination.

1. If $\sigma$ is a Nash equilibrium, then each pure strategy in the support of $\sigma_i$ lies in $X^\infty_i$.
2. If $X^\infty$ is a single profile $s$, then $s$ is the only Nash equilibrium of $G$.
:::

::: proof
Part 1. Let $X^0 \supsetneq \dots \supsetneq X^K = X^\infty$ be a maximal sequence. We show by induction that the support of each $\sigma_i$ lies in $X^k_i$. This holds for $k = 0$. Assume it for $k$, and let $\sigma_i(t) > 0$. By @prop:sgam-support, $t$ is a best response in $S_i$ to the product belief of $\sigma_{-i}$, which lives on $X^k_{-i}$. By the first half of @thm:sgam-never-best-response in the game $G_{X^k}$, $t$ is not strictly dominated there, so it lies in $X^{k+1}_i$.

Part 2. By @thm:sgam-iterated-elimination, $s_i$ is a best response in $S_i$ to a belief on $X^\infty_{-i} = \{ s_{-i} \}$, so to $s_{-i}$. So $s$ is a pure equilibrium. By part 1 every equilibrium has its supports in $X^\infty$, so it is $s$.
:::

The equilibria of the three games of @sec:sgam-opening are now easy to find. In the prisoner's dilemma the elimination leaves $(D, D)$, so by part 2 it is the only equilibrium. In matching pennies no pure profile is an equilibrium. If the row player uses a pure strategy, the column player has a unique best response, and the row player's best response to it is the other row. So in an equilibrium the row player mixes. By @prop:sgam-support the column player then makes him indifferent, which forces $q = \frac12$, and in the same way $p = \frac12$. So the fair coins are the only equilibrium, with the payoffs $(0, 0)$.

::: example ex:sgam-bos-support (The mixed equilibrium of the battle of the sexes)
The pure equilibria are $(O, O)$ and $(F, F)$. Look for an equilibrium in which both players mix, with $x = (p, 1 - p)$ and $y = (q, 1 - q)$. By @eq:sgam-support the row player is indifferent: $2 q = 1 - q$, so $q = \frac13$. The column player is indifferent: $p = 2 (1 - p)$, so $p = \frac23$. Each player gets
$$ u_1 = 2 \cdot \tfrac23 \cdot \tfrac13 + \tfrac13 \cdot \tfrac23 = \tfrac23 , \qquad u_2 = \tfrac23 \cdot \tfrac13 + 2 \cdot \tfrac13 \cdot \tfrac23 = \tfrac23 . $$
This is less than each player gets at either pure equilibrium. If exactly one player mixes, the other plays a pure strategy with a unique best response, and the mixing player is not indifferent. So the game has three equilibria.
:::

## Support enumeration

The support condition gives an algorithm for a bimatrix game. Choose a set $I$ of rows and a set $J$ of columns of the same size. Solve the linear equations that make the row player indifferent on $I$ against a $y$ with support $J$, and the column player indifferent on $J$ against an $x$ with support $I$. Keep the pair if $x$ and $y$ are probability vectors and no strategy outside the supports does better. In a nondegenerate game, which Chapter 4 defines, every equilibrium has supports of the same size, so the algorithm finds all equilibria. The function `Supports` does this in exact arithmetic. It finds the three equilibria of the battle of the sexes, with the mixed one at $x = (\frac23, \frac13)$ and $y = (\frac13, \frac23)$.

```go file=examples/C21/strategic/strategic.go region=support
y, v, ok1 := indifferent(I, J, n, func(i, j int) *big.Rat { return g.A[i][j] })
x, w, ok2 := indifferent(J, I, m, func(j, i int) *big.Rat { return g.B[i][j] })
if !ok1 || !ok2 {
    continue
}
best := true // no pure strategy outside the supports may do better
for i := 0; i < m; i++ {
    ai := new(big.Rat)
    for j := 0; j < n; j++ {
        ai.Add(ai, new(big.Rat).Mul(g.A[i][j], y[j]))
    }
    best = best && ai.Cmp(v) <= 0
}
for j := 0; j < n; j++ {
    bj := new(big.Rat)
    for i := 0; i < m; i++ {
        bj.Add(bj, new(big.Rat).Mul(g.B[i][j], x[i]))
    }
    best = best && bj.Cmp(w) <= 0
}
```

The number of pairs of supports grows exponentially with the size of the game. Chapter 4 gives a better method, and it shows why no fast method may exist.

## Existence

Matching pennies has no pure equilibrium, but it has a mixed one. This is general.

::: theorem thm:sgam-nash (Nash's theorem, stated) {lean="none: stated here, proved in Chapter 3"}
Every finite game has a Nash equilibrium.
:::

Nash proved this in 1950 with Kakutani's fixed point theorem [@nash1950]. We state it here and prove it in Chapter 3, with Brouwer's theorem and with Kakutani's theorem. The proof gives no algorithm, and Chapter 4 studies how hard the search is.

::: check chk:sgam-nash
1. Find all equilibria of the game with $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and $B = A$.
2. In an equilibrium of a bimatrix game, the row player uses rows $1$ and $2$ with positive probability. What can you say about $(A y)_1$ and $(A y)_2$?
3. Is the profile $(C, C)$ of the prisoner's dilemma an equilibrium?
:::
