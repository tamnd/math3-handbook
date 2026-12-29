---
title: Dominance
---

In the prisoner's dilemma the strategy $D$ is better than $C$ against everything, so a rational player does not play $C$. This section makes the idea exact, with mixed strategies as dominators, and it removes dominated strategies step by step. All games in this section are finite.

## Dominated strategies and beliefs

::: definition def:sgam-dominated (Dominated strategy) {lean="none: no Lean tie is planned"}
Let $s_i \in S_i$ and $\sigma_i \in \Delta(S_i)$. The mixed strategy $\sigma_i$ strictly dominates $s_i$ if $u_i(\sigma_i, s_{-i}) > u_i(s_i, s_{-i})$ for every $s_{-i} \in S_{-i}$. Then $s_i$ is a **strictly dominated strategy**. If $u_i(\sigma_i, s_{-i}) \ge u_i(s_i, s_{-i})$ for every $s_{-i}$, with strict inequality for at least one $s_{-i}$, then $\sigma_i$ weakly dominates $s_i$, and $s_i$ is a **weakly dominated strategy**.
:::

In the prisoner's dilemma $D$ strictly dominates $C$ for each player. The definition tests $\sigma_i$ only against pure profiles $s_{-i}$. The inequalities then hold for each average over $S_{-i}$, as we use now.

A belief of player $i$ is a [[probability-measure]] on the finite set $S_{-i}$, that is, an element $\mu \in \Delta(S_{-i})$. The belief may be correlated: in a game of three or more players, $\mu$ need not be the product of mixed strategies of the other players. For $t \in S_i$ and $\sigma_i \in \Delta(S_i)$ we write
$$ u_i(t, \mu) = \sum_{s_{-i} \in S_{-i}} \mu(s_{-i}) \, u_i(t, s_{-i}) , \qquad u_i(\sigma_i, \mu) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \mu) . $$

::: definition def:sgam-best-response (Best response) {lean="none: no Lean tie is planned"}
A strategy $t \in S_i$ is a **best response** to the belief $\mu \in \Delta(S_{-i})$ if $u_i(t, \mu) \ge u_i(t', \mu)$ for every $t' \in S_i$. We write $\mathrm{BR}_i(\mu)$ for the set of these $t$. A strategy $s_i$ is a **never-best response** if no belief $\mu \in \Delta(S_{-i})$ has $s_i \in \mathrm{BR}_i(\mu)$. For a mixed profile $\sigma_{-i}$ we write $\mathrm{BR}_i(\sigma_{-i})$ for $\mathrm{BR}_i(\mu)$ with the product belief $\mu(s_{-i}) = \prod_{j \ne i} \sigma_j(s_j)$.
:::

The set $\mathrm{BR}_i(\mu)$ is never empty, since $S_i$ is finite. Here is a strategy that is a never-best response, although no pure strategy dominates it. The row player has the rows $T$, $M$ and $B$, and the column player has the columns $L$ and $R$:
$$ u_1(T, \cdot) = (3, 0) , \qquad u_1(M, \cdot) = (1, 1) , \qquad u_1(B, \cdot) = (0, 3) . $$
Let $q = \mu(L)$. Then $T$ gives $3q$, $M$ gives $1$ and $B$ gives $3 - 3q$. So $M$ is a best response only if $q \le \frac13$ and $q \ge \frac23$, which is impossible. The row $T$ does not dominate $M$, since $0 < 1$ at $R$, and $B$ does not, since $0 < 1$ at $L$. But the mixed strategy $\frac12 T + \frac12 B$ gives $\frac32 > 1$ at both columns. @fig:sgam-dominance shows the three lines and the mixture.

::: figure fig:sgam-dominance {fig=c21-sgam-dominance width=0.7}
The payoffs of the rows $T$, $M$ and $B$ against the belief that puts the probability $q$ on $L$. The line of $M$ lies below the upper envelope of the other two lines for every $q$, and the dashed line of $\frac12 T + \frac12 B$ lies above it.
:::

::: theorem thm:sgam-never-best-response (Never-best responses are dominated) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game, $i$ a player and $s_i \in S_i$. Then $s_i$ is strictly dominated if and only if $s_i$ is a never-best response.
:::

::: proof
Let $\sigma_i$ strictly dominate $s_i$, and let $\mu$ be a belief. Average the inequalities of the definition with the weights $\mu(s_{-i})$ to get $u_i(\sigma_i, \mu) > u_i(s_i, \mu)$. The left side is a weighted mean of the numbers $u_i(t, \mu)$, so some $t$ has $u_i(t, \mu) > u_i(s_i, \mu)$. So $s_i$ is not a best response to $\mu$.

Conversely, let $s_i$ be a never-best response. Then $S_i$ has a second element, since a single strategy is a best response to each belief. Let $T = S_i \setminus \{ s_i \}$, and define the matrix $P$ with the rows $t \in T$ and the columns $c \in S_{-i}$ by
$$ P_{t c} = u_i(t, c) - u_i(s_i, c) . $$
We use the letters of C4. In the matrix game $P$ the row player chooses $t \in T$, and a mixed strategy $x \in \Delta(S_{-i})$ of the column player is a belief of player $i$, with $(P x)_t = u_i(t, x) - u_i(s_i, x)$. Since $s_i$ is not a best response to $x$, some $t \in T$ has $(P x)_t > 0$. So $\max_t (P x)_t > 0$ for every $x$. By @thm:lpsx-minimax there are $y^* \in \Delta(T)$, $x^*$ and $v$ with
$$ \min_c \, (P^{\mathsf T} y^*)_c = v = \max_t \, (P x^*)_t > 0 . $$
Put $\sigma_i(t) = y^*_t$ for $t \in T$ and $\sigma_i(s_i) = 0$. For each $c \in S_{-i}$,
$$ u_i(\sigma_i, c) - u_i(s_i, c) = \sum_{t \in T} y^*_t P_{t c} \ge v > 0 , $$
since the weights $y^*_t$ sum to $1$. So $\sigma_i$ strictly dominates $s_i$.
:::

The proof follows [@osborne1994, Lemma 60.1], which uses a strictly competitive game in the same way; Osborne and Rubinstein credit the result to [@pearce1984]. The proof is also an algorithm: the strategy $s_i$ is strictly dominated if and only if the value $v$ of the matrix game $P$ is positive. The function `Dominated` builds $P$ and computes its value and an optimal $y^*$ with a small simplex method, `Value`, in exact rational arithmetic. For the game of @fig:sgam-dominance it finds $v = \frac12$ and the dominator $(\frac12, 0, \frac12)$.

```go file=examples/C21/strategic/strategic.go region=dominated
var P [][]*big.Rat // the zero-sum game M(t, c) = U[t][c] - U[s][c] for t ≠ s
var rows []int
for t := range U {
    if t != s {
        row := make([]*big.Rat, len(U[t]))
        for c := range row {
            row[c] = new(big.Rat).Sub(U[t][c], U[s][c])
        }
        P, rows = append(P, row), append(rows, t)
    }
}
v, y := Value(P)
if v.Sign() <= 0 {
    return false, nil // some belief makes s a best response
}
```

::: remark rem:sgam-independent-beliefs (Independent beliefs)
The theorem uses correlated beliefs. In a game of two players each belief is a mixed strategy of the other player, so nothing changes. In a game of three players, a player who believes that the other two choose independently has fewer beliefs. Then a strategy can be a best response to some correlated belief, and so not strictly dominated, but a best response to no product belief. @exr:sgam-three-player-belief gives such a game.
:::

## Iterated elimination

A strictly dominated strategy is never played by a rational player. If the other players know this, they can remove it, and then new strategies can become dominated. For sets $X_i \subseteq S_i$ with $X_i \neq \emptyset$, let $X = X_1 \times \dots \times X_n$, and let $G_X$ be the game with the strategy sets $X_i$ and the payoffs $u_i$ restricted to $X$. In $G_X$ a dominator of a strategy of player $i$ is a mixed strategy on $X_i$.

::: definition def:sgam-elimination (Iterated elimination) {lean="none: no Lean tie is planned"}
An elimination sequence is a finite sequence $S = X^0 \supsetneq X^1 \supsetneq \dots \supsetneq X^K$ of products of nonempty sets such that $X^{k+1}$ arises from $X^k$ by the removal of some strategies, each strictly dominated in $G_{X^k}$. It is maximal if no strategy is strictly dominated in $G_{X^K}$. The **iterated elimination of strictly dominated strategies** is the passage from $S$ to the last set of a maximal sequence.
:::

A step may remove several strategies, of one player or of several players. A step never removes all of $X^k_i$: a best response in $X^k_i$ to a belief on $X^k_{-i}$ is not strictly dominated in $G_{X^k}$, by the easy half of @thm:sgam-never-best-response. The game is finite, so maximal sequences exist. Different sequences remove strategies in different orders, and the next theorem says that the order does not matter.

::: theorem thm:sgam-iterated-elimination (Order independence) {lean="none: no Lean tie is planned"}
Let $G$ be a finite game. All maximal elimination sequences end at the same set $X^\infty$. Each $x_i \in X^\infty_i$ is a best response, among all strategies in $S_i$, to some belief $\mu \in \Delta(X^\infty_{-i})$.
:::

The plan of the proof:

1. at the end $Z$ of one maximal sequence, each strategy is a best response in $G_Z$, by @thm:sgam-never-best-response;
2. a best response in $S_i$ to a belief on $Z_{-i}$ is never removed, so the best responses of step 1 are best responses in $S_i$;
3. by induction, $Z$ lies inside each set of any other elimination sequence;
4. two maximal sequences then end at the same set.

::: proof
Step 1. Let $Z$ be the last set of a maximal sequence $X^0 \supsetneq \dots \supsetneq X^K$. No strategy is strictly dominated in $G_Z$, so by @thm:sgam-never-best-response applied to $G_Z$, each $z_i \in Z_i$ is a best response in $Z_i$ to some belief $\mu \in \Delta(Z_{-i})$.

Step 2. Fix such $z_i$ and $\mu$, and let $t^*$ maximize $u_i(\cdot, \mu)$ on $S_i$. We show $t^* \in Z_i$. If not, $t^*$ was removed at some step $k$, as strictly dominated in $G_{X^k}$ by some $\sigma$ on $X^k_i$. The belief $\mu$ lives on $Z_{-i} \subseteq X^k_{-i}$, so the averaging of the first half of the proof of @thm:sgam-never-best-response gives a $t \in X^k_i$ with $u_i(t, \mu) > u_i(t^*, \mu)$, against the choice of $t^*$. So $t^* \in Z_i$, and $u_i(z_i, \mu) \ge u_i(t^*, \mu) = \max_{S_i} u_i(\cdot, \mu)$. This proves the second claim of the theorem for $Z$.

Step 3. Let $Y^0 \supsetneq Y^1 \supsetneq \dots$ be any elimination sequence. We show $Z \subseteq Y^l$ by induction on $l$. For $l = 0$ this holds, since $Y^0 = S$. Let $Z \subseteq Y^l$ and $z_i \in Z_i$. By step 2, $z_i$ is a best response in $S_i$ to a belief on $Z_{-i} \subseteq Y^l_{-i}$. By the first half of @thm:sgam-never-best-response, now in the game $G_{Y^l}$, the strategy $z_i$ is not strictly dominated there. So it is not removed, and $z_i \in Y^{l+1}_i$.

Step 4. Let $Z'$ be the last set of a second maximal sequence. By step 3, $Z \subseteq Z'$, and with the roles exchanged, $Z' \subseteq Z$. So $Z = Z'$.
:::

The proof follows that of [@osborne1994, Proposition 61.2], and the remark after it there gives the order independence. Here is a game in which the elimination needs a mixed dominator. The rows are $T$, $M$ and $B$, and the columns $L$, $C$ and $R$:
$$ A = \begin{pmatrix} 4 & 0 & 0 \\ 1 & 1 & 3 \\ 0 & 4 & 0 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 3 & 1 \\ 3 & 0 & 2 \\ 1 & 2 & 0 \end{pmatrix} . $$ {#eq:sgam-elimination-game}
No row is dominated at the start, since $M$ is the only good row against $R$. The column $R$ is strictly dominated by $L$. In the game that is left, the row $M$ has the payoffs $(1, 1)$, and the mixture $\frac12 T + \frac12 B$ gives $(2, 2)$; neither $T$ nor $B$ dominates $M$ by itself. Then $L$ is dominated by $C$, and last $T$ by $B$. The game ends at $(B, C)$, with the payoffs $(4, 2)$. The function `Eliminate` removes one strategy at a time, with the test `Dominated`, and it ends at $(B, C)$ whether it looks first at the rows or at the columns, as the theorem says.

```go file=examples/C21/strategic/strategic.go region=eliminate
for {
    removed := false
    for pass := 0; pass < 2 && !removed; pass++ {
        player := pass
        if colsFirst {
            player = 1 - pass
        }
        own, other := rows, cols
        if player == 1 {
            own, other = cols, rows
        }
        U := make([][]*big.Rat, len(own)) // the payoffs of the player in the game that is left
        for a, s := range own {
            U[a] = make([]*big.Rat, len(other))
            for b, t := range other {
                if player == 0 {
                    U[a][b] = g.A[s][t]
                } else {
                    U[a][b] = g.B[t][s]
                }
            }
        }
        for a := range own {
            if d, sigma := Dominated(U, a); d {
                mix := map[int]*big.Rat{}
                for b, p := range sigma {
                    if p.Sign() > 0 {
                        mix[own[b]] = p
                    }
                }
                steps = append(steps, Step{player, own[a], mix})
                own = append(append([]int{}, own[:a]...), own[a+1:]...)
                removed = true
                break
            }
        }
        if player == 0 {
            rows = own
        } else {
            cols = own
        }
    }
    if !removed {
        break
    }
}
```

## Weak dominance depends on the order

The theorem fails for weak dominance. Take the game of [@osborne1994, Section 4.3]:

|  | $L$ | $R$ |
| --- | --- | --- |
| $T$ | $(1, 1)$ | $(0, 0)$ |
| $M$ | $(1, 1)$ | $(2, 1)$ |
| $B$ | $(0, 0)$ | $(2, 1)$ |

The row $M$ weakly dominates both $T$ and $B$. If we remove $T$ first, then $R$ weakly dominates $L$, and the game ends with the rows $M$ and $B$ against $R$, where every payoff is $(2, 1)$. If we remove $B$ first, then $L$ weakly dominates $R$, and the game ends with $T$ and $M$ against $L$, where every payoff is $(1, 1)$. So the order changes the payoffs at the end (@fig:sgam-weak-order).

::: figure fig:sgam-weak-order {fig=c21-sgam-weak-order width=0.9}
(a) The removal of $T$ and then of $L$ leaves the shaded cells, with the payoffs $(2, 1)$. (b) The removal of $B$ and then of $R$ leaves the shaded cells, with the payoffs $(1, 1)$.
:::

::: check chk:sgam-dominance
1. Let $u_1(T, \cdot) = (4, 0)$, $u_1(M, \cdot) = (1, 1)$ and $u_1(B, \cdot) = (0, 4)$ against $L$ and $R$. Find all $p$ for which $p T + (1 - p) B$ strictly dominates $M$.
2. Run the elimination of @eq:sgam-elimination-game starting with the rows. Which strategy goes first?
3. Can a strategy that is weakly dominated be a best response to some belief?
:::
