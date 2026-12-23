---
title: Decoding by majority vote
---

A word of $\operatorname{RM}(r, m)$ is sent, and some letters arrive wrong. Reed's decoder does not search for a codeword. It finds the coefficients one after the other, each by a vote.

## Many sums for one coefficient

By @lem:rmc-sum the sum of $c$ over the whole space is the coefficient of $x_1 x_2 \cdots x_m$. The same works on a subcube. For $S \subseteq \{1, \dots, m\}$ and a point $b$ with $b_i = 0$ for all $i \in S$, let
$$ Q_S(b) = \{ x \in \mathbb{F}_2^m : x_i = b_i \text{ for all } i \notin S \} . $$ {#eq:rmc-subcube}
The coordinates in $S$ are free, so $Q_S(b)$ has $2^{|S|}$ points. There are $2^{m - |S|}$ choices of $b$. The sets $Q_S(b)$ for these $b$ are disjoint and cover all points.

::: proposition prop:rmc-votes (The votes) {lean="none: needs the sums of monomials over the subcubes; the proof is long"}
Let $c$ be the word of the reduced polynomial $\sum_T a_T x_T$. Let $S$ be a set such that $a_T = 0$ for every $T$ that contains $S$ and is larger than $S$. Then for each of the $2^{m - |S|}$ points $b$
$$ \sum_{x \in Q_S(b)} c(x) = a_S . $$ {#eq:rmc-votes}
:::

::: proof
On $Q_S(b)$ the variables outside $S$ are constants. So $c$ is there a polynomial in the variables $x_i$ with $i \in S$. A term $a_T x_T$ gives a multiple of $x_S$ only if $T$ contains $S$, and by the hypothesis only $T = S$ is left. So the coefficient of $x_S$ in this polynomial is $a_S$. Apply @lem:rmc-sum to it, with $|S|$ variables.
:::

The hypothesis holds for every $S$ with $|S| = r$, if $c$ lies in $\operatorname{RM}(r, m)$. It can fail for a smaller $S$, so the decoder starts with the largest degree.

Now let $y$ be the received word. We compute the sums @eq:rmc-votes with $y$ in place of $c$, and call each sum a vote. The subcubes are disjoint, so a wrong letter spoils exactly one vote.

## Reed's algorithm

The first round finds $a_S$ for all $S$ with $|S| = r$. Then we subtract these monomials from $y$. If their coefficients were right, the rest is a word of $\operatorname{RM}(r - 1, m)$ with the same errors, and we go on with degree $r - 1$. This is **majority logic decoding**.

::: algorithm alg:rmc-majority (Reed's algorithm)
1. input: a word $y$ of length $2^m$ and the order $r$
2. for $s = r, r - 1, \dots, 0$:
3. | for each $S$ with $|S| = s$: compute the $2^{m-s}$ votes $\sum_{x \in Q_S(b)} y(x)$
4. | for each $S$ with $|S| = s$: $a_S \leftarrow 1$ if more than half of its votes are 1, else $a_S \leftarrow 0$
5. | $y \leftarrow y - {}$ the word of $\sum_{|S| = s} a_S x_S$
6. output: the coefficients $a_S$ with $|S| \le r$
:::

A tie counts as 0. In the program, `Votes(y, S)` lists the votes.

```go file=examples/D5/reedmuller/reedmuller.go region=majority
for s := r; s >= 0; s-- {
    top := make([]int, len(y)) // the part of degree s
    for S := range y {
        if bits.OnesCount(uint(S)) != s {
            continue
        }
        ones := 0
        for _, v := range Votes(y, S) {
            ones += v
        }
        if 2*ones > 1<<(m-s) {
            a[S], top[S] = 1, 1
        }
    }
    for x, v := range Encode(top) { // subtract this part
        y[x] ^= v
    }
}
```

::: theorem thm:rmc-majority (Reed's algorithm corrects up to half the distance) {lean="none: rests on prop:rmc-votes"}
Let $0 \le r < m$, and let $c \in \operatorname{RM}(r, m)$. If $y$ differs from $c$ in at most $2^{m-r-1} - 1$ positions, then @alg:rmc-majority returns the coefficients of $c$.
:::

::: proof
Let $e \le 2^{m-r-1} - 1$ be the number of wrong positions. We show by induction on the rounds: at the start of the round for $s$, the word $y$ differs in $e$ positions from the word of the terms of $c$ with degree at most $s$. For $s = r$ this is the hypothesis.

In the round for $s$ let $|S| = s$. The word of the terms of degree at most $s$ satisfies the hypothesis of @prop:rmc-votes, so without errors all $2^{m-s}$ votes are $a_S$. At most $e$ votes are spoiled, and $e < 2^{m-r-1} \le 2^{m-s-1}$. So fewer than half of the votes are wrong, and the majority is $a_S$. This holds for every $S$ with $|S| = s$. The subtraction then removes exactly the terms of degree $s$ of $c$, and the $e$ errors stay where they are.
:::

No decoder can correct every pattern of $2^{m-r-1}$ errors (@exr:rmc-beyond).

::: example ex:rmc-vote (One error in $\operatorname{RM}(2, 4)$)
The code has $d = 4$ and corrects one error. Send the word $0001 \; 1110 \; 0100 \; 1011$ of $x_1 x_2 + x_1 x_4 + x_3$. Let the letter at $x = (0, 1, 1, 0)$ be wrong, so the receiver has $0001 \; 1100 \; 0100 \; 1011$. For $S = \{1, 2\}$ the four subcubes are the blocks of four letters (@fig:rmc-majority). Their sums are $1, 0, 1, 1$, so $a_{\{1,2\}} = 1$ by three votes to one.

For $S = \{1, 4\}$ the votes are $1, 1, 1, 0$. Each other pair has three votes 0 and one vote 1. We subtract $x_1 x_2 + x_1 x_4$. Now each variable has 8 votes. For $x_3$ seven of them are 1, and for each other variable only one. We subtract $x_3$. One letter 1 is left among 16, so $a_{\varnothing} = 0$.
:::

::: figure fig:rmc-majority {fig=d5-rmc-majority width=1}
The votes for the coefficient of $x_1 x_2$ in @ex:rmc-vote. The four parallel subcubes $Q_S(b)$ with $S = \{1, 2\}$ are squares, one for each pair $(x_3, x_4)$. A filled point is a received 1. The wrong letter spoils the vote of its own square.
:::

## What the program shows

The code $\operatorname{RM}(2, 5)$ has $d = 8$. There are $\binom{32}{3} = 4960$ patterns of 3 errors. The program corrects all of them, as @thm:rmc-majority says. For 4 errors the theorem says nothing. In each of the 35,960 patterns some coefficient has a tie or a wrong majority, so the result can be wrong, and nothing in the output shows it.

The votes of one coefficient use each letter of $y$ once. So all votes together need fewer than $k \, 2^m$ additions, where $k$ is the dimension. A search compares $y$ with $2^k$ codewords.

::: check chk:rmc-majority
1. Take the code $\operatorname{RM}(1, 4)$. How many votes does each $x_i$ have, how many points does each vote use, and how many errors does @thm:rmc-majority allow?
2. Why can the algorithm not find $a_{\{1\}}$ of a word of $\operatorname{RM}(2, 4)$ first?
3. Show with $S = \{1, 2\}$ that two errors in $\operatorname{RM}(2, 4)$ can make a tie.
:::
