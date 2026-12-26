---
title: Tournaments and kings
---

In a round robin, each two players meet once and one of them wins. Draw the players as points, and for each game draw an arrow from the winner to the loser. The result is a tournament: a set of players with exactly one arrow between each two of them. We write $u \to v$ when $u$ beats $v$. The score $s(v)$ of a player $v$ is the number of players that $v$ beats. Each game gives one win, so the scores of a tournament on $n$ players add up to $\binom{n}{2}$.

The order of the players matters for an arrow, so a tournament is not a graph in the sense of D1. But the same ideas work. In this section a path in a tournament is a list $v_1, v_2, \dots, v_k$ of different players with $v_1 \to v_2 \to \dots \to v_k$. It follows the arrows. A path that contains every player is a ranking: each player in it beats the next one.

## Every tournament has a ranking

If $u \to v$, $v \to w$ and $w \to u$, the three players form a cycle, and no order of them agrees with all three games. A tournament with no such cycle is transitive. In a transitive tournament the players can be listed so that each player beats every later player (@exr:ogr-transitive). In a general tournament we cannot ask for this much. We can still ask for a list in which each player beats the next one.

::: theorem thm:ogr-redei (Rédei)
Every tournament has a path through all of its players.
:::

::: proof
We use induction on the number $n$ of players. A tournament with one player is a path. Let $n \ge 2$, and take a player $v$. By the induction hypothesis the other $n - 1$ players lie on a path $p_1 \to p_2 \to \dots \to p_{n-1}$. We put $v$ into this path.

If $v \to p_1$, then $v, p_1, \dots, p_{n-1}$ is a path. If $p_{n-1} \to v$, then $p_1, \dots, p_{n-1}, v$ is a path. In the remaining case $p_1 \to v$ and $v \to p_{n-1}$. Let $i$ be the largest index with $p_i \to v$. Then $i < n - 1$, and $v$ beats $p_{i+1}$ by the choice of $i$. So $p_1, \dots, p_i, v, p_{i+1}, \dots, p_{n-1}$ is a path through all $n$ players.
:::

::: lean thm:ogr-redei
:::

The proof uses only one place where the arrows change direction: a player $p_i$ that beats $v$, followed by a player $p_{i+1}$ that loses to $v$. Any such place will do, and @fig:ogr-insert finds one by halving.

::: figure fig:ogr-insert {fig=d11-ogr-insert}
Left: a path $p_0 \to \dots \to p_5$ and a new player $v$. The search keeps two indices, one player that beats $v$ and a later one that loses to $v$, and asks about the player halfway between them. The arrows in colour are the games it looks at. Right: $v$ goes in between $p_1$, which beats it, and $p_2$, which it beats.
:::

The search starts with $p_1 \to v$ at the front and $v \to p_k$ at the back of the path. It then looks at the player in the middle. If that player beats $v$, it becomes the new front; if it loses to $v$, it becomes the new back. When the front and the back are next to each other on the path, $v$ goes between them. This needs about $\log_2 k$ questions for a path of $k$ players, instead of up to $k$.

::: algorithm alg:ogr-insertion (A ranking by insertion)
1. start with the empty path
2. take the next player $v$. If the path is empty or $v$ beats its first player, put $v$ at the front
3. otherwise, if the last player of the path beats $v$, put $v$ at the back
4. otherwise set $lo$ to the first and $hi$ to the last position. While $hi - lo > 1$, let $mid$ be halfway between; if the player at $mid$ beats $v$ set $lo = mid$, and otherwise set $hi = mid$. Put $v$ in front of the player at $hi$
5. if a player is left, go to step 2; otherwise return the path
:::

The program examples/D11/tournament keeps the games in a table, where `Beats[u][v]` is true when $u$ beats $v$. The step of the loop that puts one player into the path is the following.

```go file=examples/D11/tournament/tournament.go region=insert
k := len(p)
switch {
case k == 0 || t.Beats[v][p[0]]:
    p = append([]int{v}, p...)
case t.Beats[p[k-1]][v]:
    p = append(p, v)
default:
    lo, hi := 0, k-1 // p[lo] beats v, and v beats p[hi]
    for hi-lo > 1 {
        mid := (lo + hi) / 2
        if t.Beats[p[mid]][v] {
            lo = mid
        } else {
            hi = mid
        }
    }
    p = append(p[:hi], append([]int{v}, p[hi:]...)...)
}
```

The loop keeps the comment true: the player at `lo` beats $v$, and $v$ beats the player at `hi`. So the search ends at a place where the arrows change direction. The whole ranking uses at most about $n \log_2 n$ games, the same order as a good sorting method. The tests of the program check the path on 2000 random tournaments.

L. Rédei proved @thm:ogr-redei in 1934, and he proved more [@redei1934]: the number of paths through all the players is always odd. The tests also check this for every tournament on at most five players. The proof is harder, and we do not give it. In the opening tournament of @fig:ogr-opening the path $4, 0, 1, 2, 3, 5$ is one of an odd number.

## Kings

A ranking does not name a best player: in a cycle $u \to v \to w \to u$, each of the three players heads a ranking. A weaker claim of strength looks at two steps. A player $x$ is a king if for each other player $y$, either $x \to y$, or $x \to z \to y$ for some player $z$. So a king beats each other player directly or through one helper.

::: proposition prop:ogr-king (Landau)
In every tournament, a player with the largest score is a king.
:::

::: proof
Let $x$ have the largest score, and suppose that some player $w$ is not reached from $x$ in at most two steps. Then $w \to x$, since otherwise $x \to w$. Let $z$ be a player that $x$ beats. If $z \to w$, then $x \to z \to w$, which is a route of two steps. So $w \to z$ for each of the $s(x)$ players $z$ that $x$ beats. Together with $w \to x$, this gives $s(w) \ge s(x) + 1$. This contradicts the choice of $x$.
:::

::: lean prop:ogr-king
:::

H. G. Landau found this fact in 1953, in a study of which animals dominate which in a group [@landau1953]. The proof is the [[extremal-principle|extremal principle]] of Chapter 4 at work: we pick the player with the largest score, and a counterexample would give a larger score. @fig:ogr-king shows a king and the proof.

::: figure fig:ogr-king {fig=d11-ogr-king}
Left: the tournament of @fig:ogr-opening. Player 0 has the largest score, 3, and beats players 1, 2 and 3 (arrows in colour). It reaches player 4 through player 2 and player 5 through player 3 (thick arrows). Right: the proof. If a player $w$ beat $x$ and every player that $x$ beats, the score of $w$ would exceed the score of $x$.
:::

A tournament can have several kings, and in @fig:ogr-opening each player with score 3 is a king. If no player beats every other player, then there are at least three kings (@exr:ogr-king-source). A search over all small tournaments shows that the number of kings is never exactly 2.

The scores say more about a tournament. @exr:dbc-tournament counted the cycles of three players by double counting: a tournament on $n$ players has $\binom{n}{3} - \sum_v \binom{s(v)}{2}$ of them. Landau also found which lists of numbers are the scores of some tournament; one half of his condition is @exr:ogr-landau-necessary.

::: check chk:ogr-tournaments
1. Five players have the scores $4, 3, 2, 1, 0$. Show that the tournament is transitive.
2. Put the player $v$ into the path $a \to b \to c$, where $a \to v$, $b \to v$ and $v \to c$.
3. In the cycle $u \to v \to w \to u$, which players are kings?
4. Why can a player that loses every game not be a king, if $n \ge 2$?
:::
