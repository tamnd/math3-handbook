---
title: Tournaments with no small dominating set
---

A [[tournament]] on $n$ players records the result of a round robin: for every two players $u \ne v$, exactly one of them beats the other (@def:dig-tournament). In the [[transitive-tournament|transitive tournament]] the players stand in a line and each player beats everyone below it (@def:dig-transitive-tournament). There the top $k$ players beat everyone else together. We ask for the opposite: a tournament in which no $k$ players can claim to be the best $k$.

::: definition def:fmm-property-sk (Property $S_k$)
Let $1 \le k < n$. A tournament $T$ on $n$ players has property $S_k$ if for every set $K$ of $k$ players there is a player outside $K$ who beats every player of $K$. A tournament with property $S_k$ is a **k-paradoxical tournament**.
:::

The cyclic tournament on three players, in which $0$ beats $1$, $1$ beats $2$ and $2$ beats $0$, has property $S_1$: every player loses a game. Property $S_k$ gives $S_j$ for each $j < k$, since we can add players to a set of $j$ players until it has $k$ of them.

Call a set $D$ of players dominating when every player outside $D$ is beaten by some player of $D$. A set $K$ is not dominating exactly when some player outside $K$ beats every player of $K$. So a tournament has property $S_k$ exactly when it has no dominating set of $k$ or fewer players. For $k = 1$ this says that no single player beats everyone. Every tournament has a king, a player who reaches every other player in at most two steps (@thm:dig-landau-king), but with $S_k$ no small group of players beats everyone directly.

## Small cases by computer

For $k = 2$ we can search. A tournament on $n$ players is a choice of a winner in each of $\binom{n}{2}$ games, so there are $2^{\binom{n}{2}}$ of them on fixed players. The test of $S_k$ goes through the $k$-sets in order and keeps, as a bit mask, the players who beat every player chosen so far.

::: algorithm alg:fmm-property-sk (Test property $S_k$)
```go file=examples/D4/tournament/tournament.go region=propertysk
// HasSk reports whether every set of k players of t is beaten by one other
// player. If not, it also returns a set of k players with no common winner.
// The mask w holds the players that beat every player chosen so far.
func HasSk(t Tournament, k int) (bool, []int) {
    beatenBy := make([]uint64, t.N)
    for i := 0; i < t.N; i++ {
        for j := 0; j < t.N; j++ {
            if t.Wins(i, j) {
                beatenBy[j] |= 1 << uint(i)
            }
        }
    }
    set := make([]int, 0, k)
    var grow func(from int, w uint64) bool
    grow = func(from int, w uint64) bool {
        if len(set) == k {
            return w != 0
        }
        for v := from; v < t.N; v++ {
            set = append(set, v)
            if !grow(v+1, w&beatenBy[v]) {
                return false
            }
            set = set[:len(set)-1]
        }
        return true
    }
    if grow(0, ^uint64(0)>>uint(64-t.N)) {
        return true, nil
    }
    return false, set
}
```
:::

::: algorithm alg:fmm-tournament-search (All tournaments on $n$ players)
```go file=examples/D4/tournament/tournament.go region=search
// Search goes through all 2^(n(n-1)/2) tournaments on the players
// 0, ..., n-1, for n <= 7. Bit g of the number code decides the g-th game
// {i, j}, i < j, in the order (0,1), (0,2), ..., (n-2,n-1): i beats j when the
// bit is 1. It returns how many tournaments have S_k, and the first of them.
func Search(n, k int) (int, *Tournament) {
    games := n * (n - 1) / 2
    count := 0
    var first *Tournament
    for code := uint64(0); code < 1<<uint(games); code++ {
        t := Tournament{N: n, Beats: make([]uint64, n)}
        g := 0
        for i := 0; i < n; i++ {
            for j := i + 1; j < n; j++ {
                if code>>uint(g)&1 == 1 {
                    t.set(i, j)
                } else {
                    t.set(j, i)
                }
                g++
            }
        }
        if ok, _ := HasSk(t, k); ok {
            if first == nil {
                first = &t
            }
            count++
        }
    }
    return count, first
}
```
:::

The search over the $2^{15}$ tournaments on 6 players finds none with $S_2$. On 7 players it finds 240 of the $2^{21} = 2\,097\,152$ tournaments. The tournament of @fig:fmm-opening has $S_2$, and its automorphisms are the maps $x \mapsto ax + b$ with $a \in \{1, 2, 4\}$, so 21 of them. It has $7!/21 = 240$ labeled copies, and these are all the tournaments that the search finds. So 7 players are needed for $S_2$, and one tournament does the job (@fig:fmm-tournament-search). A short count in @exr:fmm-size-sk shows that $S_k$ needs at least $2^{k+1} - 1$ players.

::: figure fig:fmm-tournament-search {fig=d4-fmm-tournament-search width=0.95}
Tournaments with property $S_2$. (a) The first tournament on 7 players that @alg:fmm-tournament-search finds; it is a relabeling of the tournament of @fig:fmm-opening. (b) The fraction of random tournaments on $n$ players with $S_2$, from 4000 samples for each $n = 7, \dots, 25$ (numpy seed 1), and the lower bound $1 - \binom{n}{2} (3/4)^{n-2}$ of the union bound, which is positive from $n = 21$ on.
:::

For $k = 3$ the search space is out of reach: on 15 players there are $2^{105}$ tournaments. We need an argument that does not look at them one by one.

## The theorem of Erdős

Erdős decided every game by a fair coin and bounded the probability that some $k$-set has no common winner.

::: theorem thm:fmm-erdos-tournament (Erdős)
Let $1 \le k < n$. If
$$
\binom{n}{k} \left(1 - 2^{-k}\right)^{n-k} < 1,
$$ {#eq:fmm-tournament-bound}
then some tournament on $n$ players has property $S_k$. For $k \ge 2$ this holds when $n \ge 2k^2 2^k$.
:::

::: proof
Choose a random tournament on the players $1, \dots, n$: each game is won by either player with probability $1/2$, independently. For a set $K$ of $k$ players, let $A_K$ be the event that no player outside $K$ beats every player of $K$.

Fix $K$ and a player $v \notin K$. The player $v$ beats all of $K$ with probability $2^{-k}$, since this event depends on the $k$ games between $v$ and $K$. For distinct players $v, w \notin K$ these sets of games are disjoint, so the events are independent. Hence
$$
P(A_K) = \prod_{v \notin K} \left(1 - 2^{-k}\right) = \left(1 - 2^{-k}\right)^{n-k}.
$$
There are $\binom{n}{k}$ sets $K$. By the union bound (@thm:union-bound),
$$
P\Big(\bigcup_K A_K\Big) \le \sum_K P(A_K) = \binom{n}{k} \left(1 - 2^{-k}\right)^{n-k} < 1.
$$
So with positive probability no event $A_K$ occurs, and some outcome of the coins is a tournament with property $S_k$.

For the second part, use $\binom{n}{k} \le n^k/k!$ and $\ln(1 - x) \le -x$. The natural logarithm of the left side of @eq:fmm-tournament-bound is at most
$$
g(n) = k \ln n - \ln k! - (n - k) 2^{-k}.
$$
The derivative $k/n - 2^{-k}$ is negative for $n > k 2^k$, so $g$ decreases for $n \ge n_0 = 2k^2 2^k$. At $n_0$ we have $k \ln n_0 = k^2 \ln 2 + 2k \ln k + k \ln 2$ and $n_0 2^{-k} = 2k^2$, so
$$
g(n_0) = -(2 - \ln 2) k^2 + 2k \ln k + k \ln 2 + k 2^{-k} - \ln k!.
$$
Now $\ln k \le k/e$, $\ln 2 < 0.694$, $2 - \ln 2 > 1.306$, and $k 2^{-k} \le 1/2$. Hence $g(n_0) \le -0.570 k^2 + 0.694 k + 0.5 - \ln k!$. The quadratic part decreases for $k \ge 1$ and is $-0.392$ at $k = 2$, so $g(n_0) < 0$ for all $k \ge 2$. Then $g(n) < 0$ for all $n \ge n_0$, which gives @eq:fmm-tournament-bound.
:::

So $n = O(k^2 2^k)$ players suffice for property $S_k$. The proof gives no tournament, but it says more than existence: when the bound is small, most tournaments work. @fig:fmm-union shows the bound for $k = 2, 3, 4$.

::: figure fig:fmm-union {fig=d4-fmm-union width=0.95}
The bound $\binom{n}{k} (1 - 2^{-k})^{n-k}$ of @eq:fmm-tournament-bound against $n$, on a logarithmic scale with base 10, for $k = 2, 3, 4$. The dashed line is the level 1. The bound first rises, since $\binom{n}{k}$ grows faster at the start, and then falls below 1 at $n = 21$, $91$ and $311$.
:::

For $k = 2$ the bound needs 21 players, while 7 suffice. The union bound counts a tournament with two failing pairs twice, and for small $n$ most tournaments have many failing pairs. The first values of the least $n$ with @eq:fmm-tournament-bound are 21, 91, 311, 931 and 2581 for $k = 2, \dots, 6$.

## Explicit tournaments

For a prime $p$ with $p \equiv 3 \pmod 4$, the number $-1$ is not a square modulo $p$ (@exr:srg-minus-one). So for $i \ne j$ exactly one of $j - i$ and $i - j$ is a nonzero square. The quadratic residue tournament $Q_p$ on the residues modulo $p$ lets $i$ beat $j$ when $j - i$ is a nonzero square. The tournament of @fig:fmm-opening is $Q_7$. The test of @alg:fmm-property-sk shows that $Q_{11}$ fails $S_3$ and that $Q_{19}$ has it.

::: remark rem:fmm-paley
Graham and Spencer proved that $Q_p$ has property $S_k$ for every prime $p \equiv 3 \pmod 4$ with $p > k^2 4^{k-1}$ [@grahamspencer1971]. Their proof bounds sums of the quadratic character over polynomials, by a theorem of Weil that this volume does not prove. This explicit bound $k^2 4^{k-1}$ is $2^{k-3}$ times the bound $2k^2 2^k$ of @thm:fmm-erdos-tournament. The two are equal at $k = 3$, and the random bound is smaller for every $k \ge 4$.
:::

::: check chk:fmm-opening
1. Does the transitive tournament on $n \ge 2$ players have property $S_1$?
2. In a random tournament on 7 players, what is the probability that a fixed pair has no common winner?
3. Why are the events "$v$ beats all of $K$" for distinct $v \notin K$ independent?
:::
