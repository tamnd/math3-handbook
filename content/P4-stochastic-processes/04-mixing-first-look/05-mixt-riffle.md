---
title: The riffle shuffle
---

A riffle shuffle cuts the deck into two packets and lets them fall into each other. We need a model that says how likely each result is. The one in use was proposed by Edgar Gilbert and Claude Shannon and, independently, by Jim Reeds [@levin2017].

::: definition def:mixt-riffle (Riffle shuffle)
A **riffle shuffle** of $n$ cards gives each place of the new deck a fair bit, independently. If $M$ of the bits are $0$, the top $M$ cards of the old deck are the first packet. They go to the places with the bit $0$, and the other $n - M$ cards go to the places with the bit $1$. Inside each packet the order does not change.
:::

::: lean def:mixt-riffle
:::

So the size of the top packet has the binomial law with the parameters $n$ and $\frac12$, and given this size all ways to interleave the packets are equally likely (@fig:mixt-riffle). Each of the $2^n$ lists of bits has the probability $2^{-n}$. The chain on the $n!$ orders is irreducible, since one shuffle can exchange any two neighbours and leave the rest. It is aperiodic, since the bits $0 \cdots 0 1 \cdots 1$ change nothing. It is a random walk on the group of permutations, so the uniform law is stationary.

::: figure fig:mixt-riffle {fig=p4-mixt-riffle width=1.0}
One riffle shuffle of 8 cards, with the bits $0, 1, 0, 0, 1, 1, 0, 1$. The cards 1 to 4 go to the places with the bit $0$, and the cards 5 to 8 to the places with the bit $1$. Read from bottom to top, the picture is the inverse shuffle.
:::

## The inverse shuffle

The inverse of a riffle shuffle is easier to follow. Give each card of the deck a fair bit, move the cards with the bit $0$ to the top, and keep the order inside the two groups. With the same list of bits this undoes the riffle. The inverse shuffle is a different chain, but it mixes at the same speed.

::: lemma lem:mixt-inverse (A shuffle and its inverse) {lean="none: this library has not stated the law of the inverse of a product of steps yet"}
Let $g_1, g_2, \ldots$ be independent random permutations with the same law. Then for each $t$ the products $g_1 g_2 \cdots g_t$ and $g_1^{-1} g_2^{-1} \cdots g_t^{-1}$ have the same total variation distance to the uniform law on the permutations, and the same separation distance.
:::

::: proof
The second product is the inverse of $h = g_t \cdots g_2 g_1$. As the $g_i$ are independent with the same law, $h$ has the law of $g_1 g_2 \cdots g_t$. So the second product has the law of $(g_1 \cdots g_t)^{-1}$. The map $g \mapsto g^{-1}$ is a bijection of the $n!$ permutations. It permutes the terms $|\mu(g) - \frac{1}{n!}|$ of the total variation distance, and the ratios $n! \, \mu(g)$ of the separation. So neither distance changes.
:::

A shuffle applies a random permutation of the places to the deck. After $t$ shuffles the deck is the first deck, moved by a product of $t$ independent permutations with the same law. The order in which we multiply does not matter for the law. From another start the products are multiplied by a fixed permutation, and this is again a bijection. So $d(t)$ and $s(t)$ are the distances in the lemma, for the riffle and for its inverse.

::: proposition prop:mixt-riffle-sst (Riffle shuffles of $n$ cards) {lean="none: the proof needs the full mixing bound by a strong stationary time, which is not in Lean yet"}
Write the bits that a card gets in the inverse shuffles $1, \ldots, t$ as a string of length $t$. Let $\tau$ be the first time at which the $n$ strings are different. Then $\tau$ is a strong stationary time for the inverse shuffle. For the riffle shuffle and for its inverse, and for $n \ge 2$,
$$ d(t) \le s(t) = \mathbb{P}(\tau > t) = 1 - \prod_{k = 1}^{n - 1} \Big( 1 - \frac{k}{2^t} \Big)^+ \le \binom n2 2^{-t} . $$
:::

::: proof
Plan: the inverse shuffles sort the cards by their strings, and strings at random sort the deck at random.

*The deck is sorted.* After $t$ inverse shuffles the cards are sorted by their strings, where the last bit is compared first, then the last but one, and so on. Cards with equal strings are in their first order. This follows by induction: the shuffle $t$ puts the cards with the last bit $0$ first and keeps the order that the earlier bits have given inside each group.

*A strong stationary time.* The strings after $t$ steps are $n$ independent uniform elements of $\{0, 1\}^t$. Let us exchange the strings between the cards by a fixed permutation. This does not change their joint law. It also does not change the event $\{\tau = t\}$, which asks only whether the strings are different at $t$, and not before. On this event the strings decide the order of the deck, and exchanging them exchanges the cards in the same way. So on $\{\tau = t\}$ all $n!$ orders have the same probability. This is @eq:mixt-sst, for the filtration of the bits. As $t \to \infty$ all strings are different with probability tending to 1, by the bound below. So $\tau$ is finite almost surely.

*The tail.* Given that the first $k$ strings are different, the next one differs from them with probability $1 - \frac{k}{2^t}$. This is the birthday problem of D1 with $2^t$ days (@prop:birthday). The product is the probability of different strings, and it is $0$ if $2^t < n$. There are $\binom n2$ pairs of cards, and each has equal strings with probability $2^{-t}$, so the union bound gives the last inequality.

*Equality in the separation.* By @thm:mixt-sst-bound, $s(t) \le \mathbb{P}(\tau > t)$. For the converse look at the deck in reversed order. Cards with equal strings are in their first order, so the reversed deck needs $n$ different strings. By @eq:mixt-after-tau it has the probability $\mathbb{P}(\tau \le t) \frac{1}{n!}$. So its ratio to the uniform law is exactly $\mathbb{P}(\tau \le t)$, and $s(t) \ge \mathbb{P}(\tau > t)$. The two chains have the same distances by @lem:mixt-inverse.
:::

For $n = 52$ there are $1326$ pairs. The bound $1326 \cdot 2^{-t}$ is $0.324$ for $t = 12$ and $0.162$ for $t = 13$. So 13 shuffles bring the distance below $\frac14$. The exact product gives $0.278$ and $0.150$ and does not change this answer. In general the bound is at most $\varepsilon$ for $t \ge 2 \log_2 n + \log_2 \frac{1}{2 \varepsilon}$.

By the proposition, 13 is also the first $t$ with $s(t) \le \frac14$. So in separation the deck needs all 13 shuffles: after 10 of them the reversed deck still has only $0.27$ times its fair chance. In total variation the table of Section 4.1 says 8. The rare orders that are far too unlikely after 8 shuffles have little weight together.

## Counting rising sequences

Why do the first four shuffles seem to do nothing? A rising sequence of a deck is a longest run of cards $a, a + 1, \ldots, b$ that stand in this order from top to bottom, not necessarily next to each other. The deck $1, 5, 2, 3, 6, 7, 4, 8$ of @fig:mixt-riffle has two, $1, 2, 3, 4$ and $5, 6, 7, 8$. Each order has one or more rising sequences, and they divide the cards.

One riffle at most doubles the number of rising sequences, because it cuts each of them into at most two. So after 4 shuffles there are at most 16. But in a uniform deck of 52 cards the numbers $c$ and $c + 1$ are in the wrong order with probability $\frac12$, so there are $26.5$ rising sequences on average. The share of the orders with at most 16 is $4.67 \cdot 10^{-7}$. Hence $d(4) > 0.999999$. The number of rising sequences is a full record of what the shuffles have done:

::: proposition prop:mixt-bayer-diaconis (Bayer and Diaconis) {lean="none: the Bayer-Diaconis formula needs the count of orders by rising sequences, a long combinatorial proof that is not in Lean yet"}
After $k$ riffle shuffles of $n$ cards, each order with $r$ rising sequences has the probability
$$ \frac{1}{2^{nk}} \binom{2^k + n - r}{n} . $$
If $a(n, r)$ is the number of orders of $n$ cards with $r$ rising sequences, then
$$ d(k) = \frac12 \sum_{r = 1}^{n} a(n, r) \, \Big| \frac{1}{2^{nk}} \binom{2^k + n - r}{n} - \frac{1}{n!} \Big| . $$ {#eq:mixt-bd-distance}
:::

We state this result without proof. It is the main theorem of the paper of Bayer and Diaconis [@bayerdiaconis1992]. The book of Levin, Peres and Wilmer has it as Exercise 8.10 and Remark 8.14 [@levin2017]. @exr:mixt-bayer-diaconis leads through a short proof with the inverse shuffle. For $n = 3$ and one shuffle the formula gives $\frac{4}{8}$ for the first order and $\frac18$ for each of the four orders with two rising sequences. The reversed order has probability $0$. These add up to 1, and $d(1) = \frac12 (\frac13 + 4 \cdot \frac1{24} + \frac16) = \frac13$.

The numbers $a(n, r)$ obey a short recursion. Take a deck of $n - 1$ cards and put a new card at the bottom, with any number $c$ from 1 to $n$. The old cards with a number at least $c$ go up by one. For some values of $c$ this gives one more rising sequence, and for the others the number stays. The count in @exr:mixt-eulerian gives
$$ a(n, r) = r \, a(n - 1, r) + (n - r + 1) \, a(n - 1, r - 1) . $$ {#eq:mixt-eulerian}

::: algorithm alg:mixt-riffle (The exact distance after $k$ riffle shuffles)
The sum @eq:mixt-bd-distance has only $n$ terms. Its terms are products of huge and tiny numbers, so the program uses exact fractions, and it rounds only the final result.

```go file=examples/P4/mixing/mixing.go region=riffle
// Eulerian returns a[r], the number of orders of n cards with exactly r rising sequences, for r = 1, ..., n.
func Eulerian(n int) []*big.Int {
    a := []*big.Int{big.NewInt(0), big.NewInt(1)}
    for m := 2; m <= n; m++ {
        b := make([]*big.Int, m+1)
        b[0] = big.NewInt(0)
        for r := 1; r <= m; r++ {
            b[r] = new(big.Int).Mul(big.NewInt(int64(m-r+1)), a[r-1])
            if r < m {
                b[r].Add(b[r], new(big.Int).Mul(big.NewInt(int64(r)), a[r]))
            }
        }
        a = b
    }
    return a
}

// RiffleTV returns the exact total variation distance between n cards after k riffle shuffles and the uniform law.
// Each order with r rising sequences has the probability C(2^k + n - r, n) / 2^(nk).
func RiffleTV(n, k int) *big.Rat {
    uniform := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).MulRange(1, int64(n)))
    all := new(big.Int).Lsh(big.NewInt(1), uint(n*k))
    sum := new(big.Rat)
    for r, count := range Eulerian(n) {
        if r == 0 {
            continue
        }
        ways := new(big.Int)
        if top := int64(1)<<k + int64(n-r); top >= int64(n) {
            ways.Binomial(top, int64(n))
        }
        q := new(big.Rat).SetFrac(ways, all)
        q.Sub(q, uniform).Abs(q)
        sum.Add(sum, q.Mul(q, new(big.Rat).SetInt(count)))
    }
    return sum.Mul(sum, big.NewRat(1, 2))
}
```
:::

::: lean alg:mixt-riffle
:::

With $n = 52$ this gives the table of Section 4.1. Its test compares the function with the full matrices of the shuffles of 4 and of 5 cards, for the forward and the inverse shuffle. The abstract of the paper says that $\frac32 \log_2 n + \theta$ shuffles are necessary and sufficient to mix up $n$ cards [@bayerdiaconis1992]. For $n = 52$ the first term is $8.55$. So for large $n$ the distance stays near 1 before this time and falls to near 0 in a window of bounded width around it. Such a sudden drop has a theory of its own, and P14 continues with it.

::: check chk:mixt-riffle
1. How many riffle shuffles make $s(t) \le 0.01$ sure for 52 cards, by the bound with pairs?
2. How many rising sequences has the deck $3, 1, 4, 2, 5$?
3. Why must a deck of 52 cards be shuffled at least 6 times before every order is possible?
:::
