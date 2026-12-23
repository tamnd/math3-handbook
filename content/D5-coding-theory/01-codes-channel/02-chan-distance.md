---
title: Distance and weight
---

The Hamming distance $d(x, y)$ of two words $x = x_1 \cdots x_n$ and $y = y_1 \cdots y_n$ of the same length over an alphabet $A$ is the number of positions where $x$ and $y$ differ:
$$ d(x, y) = \bigl\lvert \{ i : x_i \ne y_i \} \bigr\rvert . $$ {#eq:chan-distance}
For instance $d(10110, 00101) = 3$, since the words differ at the positions 1, 4 and 5. The distance counts the symbols that a channel must change to turn $x$ into $y$.

::: proposition prop:chan-metric (The Hamming distance is a metric)
For all words $x, y, z \in A^n$:

1. $d(x, y) \ge 0$, and $d(x, y) = 0$ exactly when $x = y$;
2. $d(x, y) = d(y, x)$;
3. $d(x, z) \le d(x, y) + d(y, z)$.
:::

::: proof
Let $D(x, y) = \{ i : x_i \ne y_i \}$, so that $d(x, y) = |D(x, y)|$. This count is 0 exactly when $x_i = y_i$ for every $i$, which is part 1. Part 2 holds since $D(x, y) = D(y, x)$.

For part 3, let $i \in D(x, z)$. If $x_i = y_i$ and $y_i = z_i$, then $x_i = z_i$, which is false. So $i$ lies in $D(x, y) \cup D(y, z)$. Thus $D(x, z) \subseteq D(x, y) \cup D(y, z)$, and
$$ d(x, z) \le |D(x, y) \cup D(y, z)| \le |D(x, y)| + |D(y, z)| = d(x, y) + d(y, z) . $$
:::

::: lean prop:chan-metric
:::

A distance with these three properties is called a metric, and a set with a metric is called a metric space. So $A^n$ with the Hamming distance is a metric space with $q^n$ points. Part 3 is the triangle inequality. N3 (Real Analysis) uses the same metric as an example.

The [[hypercube-graph|hypercube]] $Q_n$ of D1 has the binary words of length $n$ as vertices, with an edge between two words that differ in one place.

::: example ex:chan-cube (The distance in the cube)
The [[graph-distance|distance]] of two vertices $x$ and $y$ of $Q_n$ is $d(x, y)$. Flipping the positions of $D(x, y)$ one by one is a path of $d(x, y)$ edges from $x$ to $y$. Each edge changes $d(\cdot, y)$ by 1, so every path from $x$ to $y$ has at least $d(x, y)$ edges. In @fig:chan-cube, $000$ and $111$ are opposite corners at distance 3.
:::

::: figure fig:chan-cube {fig=d5-chan-cube width=0.62}
The cube $Q_3$, with an edge between words at distance 1. The words $000$ and $111$ of the repetition code sit at opposite corners. Their balls of radius 1 (dark and light) share no word and together hold all 8 words.
:::

## The weight of a vector

Over a field we can subtract words, and the distance becomes the size of one vector.

::: definition def:chan-weight (Hamming weight)
Let $F$ be a field. The **Hamming weight** $\operatorname{wt}(x)$ of a vector $x \in F^n$ is the number of its nonzero coordinates: $\operatorname{wt}(x) = |\{ i : x_i \ne 0 \}|$.
:::

::: lean def:chan-weight
:::

So $\operatorname{wt}(0110011) = 4$, and $\operatorname{wt}(x) = d(x, 0)$.

::: proposition prop:chan-weight-distance (Distance is the weight of the difference)
Let $F$ be a field and $x, y \in F^n$. Then $d(x, y) = \operatorname{wt}(x - y)$. In particular $d(x + z, y + z) = d(x, y)$ for every $z \in F^n$.
:::

::: proof
The coordinate $x_i - y_i$ of $x - y$ is 0 exactly when $x_i = y_i$. For the second claim, $(x + z) - (y + z) = x - y$.
:::

::: lean prop:chan-weight-distance
:::

Over $\mathbb{F}_2$ subtraction is addition, so $d(x, y) = \operatorname{wt}(x + y)$. For instance $10110 + 00101 = 10011$ has weight 3. The second claim is the step that let the search of @sec:chan-opening put $000000$ in the code.

## Hamming balls

::: definition def:chan-ball (Hamming ball)
Let $x \in A^n$ and let $r \ge 0$ be an integer. The **Hamming ball** of radius $r$ around $x$ is $B(x, r) = \{ y \in A^n : d(x, y) \le r \}$.
:::

::: lean def:chan-ball
:::

The ball $B(000, 1)$ in $\{0, 1\}^3$ is $\{000, 100, 010, 001\}$, the dark corner of @fig:chan-cube with its neighbours. The size of a ball does not depend on its center.

::: theorem thm:chan-ball-volume (The volume of a Hamming ball)
Let $A$ be an alphabet with $q$ letters, $x \in A^n$ and $0 \le r \le n$. The number of words at distance exactly $i$ from $x$ is $\binom{n}{i} (q - 1)^i$, so
$$ |B(x, r)| = V_q(n, r) = \sum_{i=0}^{r} \binom{n}{i} (q - 1)^i . $$ {#eq:chan-ball-volume}
:::

::: proof
To choose a word $y$ at distance $i$ from $x$, first choose the set $D(x, y)$ of $i$ positions, in $\binom{n}{i}$ ways ([[binomial-coefficient|binomial coefficients]]). Then choose at each position $j$ of this set a letter other than $x_j$, in $(q - 1)^i$ ways in total. Add over $i = 0, \dots, r$.
:::

::: lean thm:chan-ball-volume
:::

For example $V_2(7, 1) = 8$, $V_3(4, 1) = 9$, and $V_2(23, 3) = 2^{11}$, so $2^{12}$ balls of radius 3 could fill $\{0, 1\}^{23}$ exactly. Chapter 3 shows that the Golay code does it.

The program computes $V_q(n, r)$ with big integers, passing from each term to the next by a product and an exact division.

::: algorithm alg:chan-ball (The volume of a Hamming ball)
1. let $v = 0$ and $t = 1$
2. for $i = 0, 1, \dots, r$
3. | let $v \leftarrow v + t$
4. | let $t \leftarrow t \, (n - i)(q - 1)/(i + 1)$
5. return $v$
:::

::: lean alg:chan-ball
:::

```go file=examples/D5/channel/channel.go region=ball
v := new(big.Int)
term := big.NewInt(1) // C(n, i) (q-1)^i, starting at i = 0
for i := 0; i <= min(r, n); i++ {
    v.Add(v, term)
    // C(n, i+1) (q-1)^(i+1) = C(n, i) (q-1)^i (n-i)(q-1)/(i+1), and the division is exact
    term.Mul(term, big.NewInt(int64((n-i)*(q-1))))
    term.Quo(term, big.NewInt(int64(i+1)))
}
return v
```

::: check chk:chan-distance
1. Compute $d(1101001, 0101010)$ and $\operatorname{wt}(1101001 + 0101010)$ in $\mathbb{F}_2^7$.
2. List the words of $B(00, 1)$ in $\{0, 1, 2\}^2$, and check the count with @eq:chan-ball-volume.
3. In the proof of @prop:chan-metric, give an example where $D(x, z)$ is smaller than $D(x, y) \cup D(y, z)$.
:::
