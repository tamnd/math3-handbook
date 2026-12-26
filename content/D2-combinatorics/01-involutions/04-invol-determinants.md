---
title: Determinants as signed sums
---

The formula of A1 for a determinant is a signed sum over the permutations, so the method of this chapter applies to it. This section shows two cases. In the first, A1 already used an involution without the name. In the second, Gessel's proof of the Vandermonde determinant, a signed set of tournaments cancels down to the permutations.

## The formula as a signed set

By @thm:det-formula, the determinant of an $n \times n$ matrix $A = (a_{ij})$ is
$$ \det A = \sum_{\sigma} \operatorname{sgn} \sigma \; a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)} , $$
where $\operatorname{sgn} \sigma = (-1)^{N(\sigma)}$ and $N(\sigma)$ is the number of inversions (@def:permutation-sign). So $\det A$ is the signed sum of the permutations of $[n]$, each with the weight $a_{1\sigma(1)} \cdots a_{n\sigma(n)}$, a product of entries. The proof of @thm:det-formula showed that a matrix with two equal rows $i$ and $k$ has determinant 0. It paired $\sigma$ with $\sigma'$, the permutation with $\sigma(i)$ and $\sigma(k)$ exchanged. This map is an involution with no fixed points. It reverses the sign by @lem:sign-exchange, and it keeps the weight because the rows are equal. So the proof was an application of @thm:invol-signed-sum.

## Tournaments

The [Vandermonde matrix]{.idx} of $x_1, \dots, x_n$ has the rows $(1, x_i, x_i^2, \dots, x_i^{n-1})$. A1 asked you to prove, by row operations and induction, that
$$ \det \bigl( x_i^{\,j-1} \bigr)_{i,j=1}^{n} = \prod_{1 \le i < j \le n} (x_j - x_i) $$ {#eq:invol-vandermonde}
(@exr:vandermonde). Gessel found a proof by an involution [@gessel1979]. Both sides of @eq:invol-vandermonde are signed sums, and we first describe the right side as one.

A [tournament]{.idx} on $[n]$ is a result for each of the $\binom{n}{2}$ games between two players: for each pair $i < j$, either $i$ beats $j$ or $j$ beats $i$. We draw it as an arrow from the winner to the loser. The [score]{.idx} $s_k$ of player $k$ is the number of games that $k$ wins. There are $2^{\binom{n}{2}}$ tournaments on $[n]$. Give a tournament $T$ the sign $(-1)^{e(T)}$, where $e(T)$ is the number of games that the smaller player wins, and the weight $x^{s(T)} = x_1^{s_1} x_2^{s_2} \cdots x_n^{s_n}$.

Expand the product $\prod_{i < j} (x_j - x_i)$. Each term picks $x_j$ or $-x_i$ from each factor. Read the pick of $x_j$ as "$j$ beats $i$" and the pick of $-x_i$ as "$i$ beats $j$". Then each term is a tournament. The variable $x_k$ enters the term once for each game that player $k$ wins, and each win of the smaller player brings a factor $-1$. So
$$ \prod_{1 \le i < j \le n} (x_j - x_i) = \sum_{T} (-1)^{e(T)}\, x^{s(T)} , $$ {#eq:invol-tournament-sum}
the sum over all tournaments on $[n]$. For $n = 3$ the product has $2^3 = 8$ terms. Two of them are $x_1x_2x_3$ and $-x_1x_2x_3$: they come from the two 3-cycles, $1 \to 2 \to 3 \to 1$ and $1 \to 3 \to 2 \to 1$, which both give one win to each player. Such pairs are what the involution cancels.

A tournament is [transitive]{.idx} if its players can be ranked so that each player beats all the players below it in the ranking. Then the scores are $0, 1, \dots, n - 1$ in some order. The converse also holds.

::: lemma lem:invol-distinct-scores (Distinct scores) {lean="none: tournaments are not defined in D2 or Mathlib; the transitivity proof is long"}
A tournament on $[n]$ whose scores are all different is transitive.
:::

::: proof
The scores lie in $\{0, 1, \dots, n - 1\}$ and they are $n$ different numbers, so they are exactly $0, 1, \dots, n - 1$. The player with the score $n - 1$ beats all other players. Remove this player. Each other player lost the game against this player, so the scores of the others do not change, and they are still all different. By induction on $n$ the rest is transitive, and the removed player sits on top of its ranking.
:::

## Gessel's involution

::: theorem thm:invol-vandermonde-tournaments (The Vandermonde determinant by tournaments) {lean="none: this library has only the Vandermonde determinant, not the involution on the tournaments"}
On the tournaments on $[n]$, define $\iota(T)$ as follows. If the scores of $T$ are all different, $\iota(T) = T$. Otherwise let $u < v$ be the first pair, in the order $(1, 2), (1, 3), \dots, (n-1, n)$, with $s_u = s_v$. Then $\iota(T)$ is $T$ with the names $u$ and $v$ exchanged. This $\iota$ is a sign-reversing involution that keeps the weight $x^{s(T)}$, and it proves @eq:invol-vandermonde.
:::

::: proof
Let $\tau$ exchange $u$ and $v$. In $T' = \iota(T)$ the player $\tau(i)$ beats $\tau(j)$ exactly when $i$ beats $j$ in $T$. So the score of $u$ in $T'$ is the score of $v$ in $T$, and conversely, and all other scores stay. Since $s_u = s_v$, the scores of $T'$ are those of $T$. So the weight is kept, $u < v$ is again the first pair with equal scores, and $\iota(T') = T$.

Now count the games that the smaller player wins. Games without $u$ and $v$ do not change. The game between $u$ and $v$ changes its winner, so it changes $e(T)$ by one. Take a third player $w$. If $w < u$ or $w > v$, the two games of $w$ against $u$ and $v$ exchange their results, and in both games $w$ stands on the same side, so their count does not change. If $u < w < v$, let $p = 1$ if $u$ beats $w$ in $T$ and $q = 1$ if $w$ beats $v$, and 0 otherwise. These games add $p + q$ to $e(T)$. In $T'$ they add $(1 - q) + (1 - p)$, which has the same parity. So $e(T') - e(T)$ is odd, and $\iota$ reverses the sign.

By @thm:invol-signed-sum and @eq:invol-tournament-sum, the product is the signed sum over the fixed points, the tournaments with distinct scores. By @lem:invol-distinct-scores these are the transitive tournaments. A transitive tournament has the scores $s_k = \sigma(k) - 1$ for one permutation $\sigma$ of $[n]$, and each $\sigma$ gives one. Player $i$ beats $j$ exactly when $\sigma(i) > \sigma(j)$. So for $i < j$ the smaller player wins exactly when $(i, j)$ is an inversion of $\sigma$, and $(-1)^{e(T)} = \operatorname{sgn} \sigma$. The sum over the fixed points is
$$ \sum_{\sigma} \operatorname{sgn} \sigma \; x_1^{\sigma(1) - 1} \cdots x_n^{\sigma(n) - 1} = \det \bigl( x_i^{\,j-1} \bigr) $$
by @thm:det-formula.
:::

@fig:invol-tournament shows one pair of the involution for $n = 4$. Of the $2^6 = 64$ tournaments on $[4]$, the $4! = 24$ transitive ones survive, and the other 40 cancel in 20 pairs.

::: figure fig:invol-tournament {fig=d2-invol-tournament width=0.8}
A tournament on four players with the scores $1, 2, 1, 2$ (left), and its partner (right). The first pair with equal scores is $u = 1$, $v = 3$, and the partner exchanges these two names. The three coloured games among 1, 2 and 3 change direction. The weights agree and the signs are opposite.
:::

The choice of the pair $u < v$ is not the only one that works. Any rule that picks a pair with equal scores from the scores and nothing else gives an involution, since the scores do not change. What matters is the pattern: the place where we change $T$ depends only on data that the change keeps.

The function `Swap` in `examples/D2/involution` implements the involution. The test runs it on all tournaments for $n \le 6$ and checks with `Check` that it is a sign-reversing involution that keeps the scores. It also compares the signed sum over the transitive tournaments with the expanded product $\prod_{i<j}(x_j - x_i)$.

```go file=examples/D2/involution/tournament.go region=swap
for u := 0; u < t.N; u++ {
    for v := u + 1; v < t.N; v++ {
        if s[u] != s[v] {
            continue
        }
        name := func(i int) int { // the transposition (u v)
            switch i {
            case u:
                return v
            case v:
                return u
            }
            return i
        }
        w := Tournament{N: t.N, Beats: make([][]bool, t.N)}
        for i := range w.Beats {
            w.Beats[i] = make([]bool, t.N)
        }
        for i := 0; i < t.N; i++ {
            for j := 0; j < t.N; j++ {
                w.Beats[name(i)][name(j)] = t.Beats[i][j]
            }
        }
        return w
    }
}
```

::: check chk:invol-determinants
1. List the 8 tournaments on $[3]$ with their signs and weights, and add them up. Which two pairs does $\iota$ match?
2. A tournament on $[4]$ has the scores $(2, 1, 2, 1)$. Which names does $\iota$ exchange?
:::
