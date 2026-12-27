---
title: Recognizing the giants
---

Give a computer two permutations of 1000 points. Do they generate $A_{1000}$ or $S_{1000}$? A stabilizer chain answers the question, but its orbits have up to 1000 points on each of about 1000 levels. There is a much faster way. The theorem of Jordan says that one element of the right shape proves the answer. And in $A_n$ and $S_n$ such elements are not rare.

## Long prime cycles

::: lemma lem:prim-long-cycle (A long prime cycle) {lean="none: checked by the Go tests"}
Let $G$ be a transitive permutation group of degree $n$, and let $g \in G$ have a cycle of prime length $p$ with $p > n/2$. Then $G$ is primitive, and a power of $g$ is a cycle of length $p$. If also $p \le n - 3$, then $G \ge A_n$.
:::

::: proof
All other cycles of $g$ together have $n - p < p$ points, so their lengths are smaller than $p$. Let $e$ be the least common multiple of these lengths. Then $p$ does not divide $e$, so $c = g^e$ is a cycle of length $p$ and fixes all other points.

Suppose that $G$ has a block system with $k$ blocks of size $b$, with $k, b \ge 2$. Then $kb = n$, and so $k \le n/2 < p$ and $b \le n/2 < p$. The permutation that $c$ induces on the $k$ blocks has order 1 or $p$. A permutation of fewer than $p$ points has no order $p$, so $c$ fixes every block. For the same reason $c$ fixes every point of each block. But $c \ne 1$. So $G$ is primitive. The last statement is @thm:prim-jordan-prime.
:::

How often does a random permutation have such a cycle?

::: proposition prop:prim-giant (The share of the long prime cycles) {lean="none: checked by the Go tests"}
Let $n/2 < p \le n - 2$ with a prime $p$. The proportion of the permutations with a cycle of length $p$ is exactly $1/p$, in $S_n$ and also in $A_n$.
:::

::: proof
A permutation cannot have two cycles of length $p$, because $2p > n$. So choose the $p$ points of the cycle, one of the $(p - 1)!$ cycles on them, and any permutation of the other $n - p$ points. The number of permutations with such a cycle is
$$
\binom{n}{p} (p - 1)! \, (n - p)! = \frac{n!}{p} .
$$
There are at least two other points. Fix two of them, $u$ and $v$ for each choice of the $p$ points. Multiplication by $(u\ v)$ changes the permutation of the $n - p$ other points and exchanges the even and the odd permutations of our set. So half of them are even, and this is the share $1/p$ of $A_n$.
:::

For two different primes above $n/2$ the events exclude each other. So the share $\beta(n)$ of the elements with a cycle of a prime length $p$ with $n/2 < p \le n - 3$ is the sum of $1/p$ over these primes. Such primes exist for every $n \ge 8$. This follows from the postulate of Bertrand, which Chebyshev proved: for each integer $m > 3$ there is a prime $p$ with $m < p < 2m - 2$. Take $m = \lfloor n/2 \rfloor$. @fig:prim-giant and the table show the size of $\beta(n)$.

| $n$ | primes $p$ with $n/2 < p \le n - 3$ | $\beta(n)$ | $\log 2 / \log n$ | trials for $\varepsilon = 1/1000$ |
| --- | --- | --- | --- | --- |
| 8 | 5 | 0.2000 | 0.3333 | 35 |
| 12 | 7 | 0.1429 | 0.2789 | 49 |
| 20 | 11, 13, 17 | 0.2267 | 0.2314 | 31 |
| 100 | 10 primes from 53 to 97 | 0.1412 | 0.1505 | 49 |
| 1000 | 73 primes from 503 to 997 | 0.1014 | 0.1003 | 69 |
| 10000 | 560 primes from 5003 to 9973 | 0.0779 | 0.0753 | 89 |

The column with $\log 2/\log n$ is the value that the prime number theorem predicts for large $n$. So the share goes to 0, but slowly. Even for 10000 points one element in 13 is good.

::: figure fig:prim-giant {fig=a15-prim-giant width=0.9}
The share $\beta(n)$ of the elements of $S_n$ or $A_n$ that have a cycle of prime length $p$ with $n/2 < p \le n - 3$, for $8 \le n \le 200$. The points jump when a prime enters or leaves the range. The dashed curve is $\log 2/\log n$. The share stays above 0.09 in the whole picture.
:::

## The test

::: algorithm alg:prim-giant (A random test for the alternating and the symmetric group) {lean="none: checked by the Go tests"}
Input: a transitive permutation group $G$ of degree $n \ge 8$, a source of random elements of $G$, and a number $\varepsilon > 0$. Output: "yes, $G \ge A_n$", or "probably not".

1. Compute $\beta(n)$, the sum of $1/p$ over the primes with $n/2 < p \le n - 3$. Let $t$ be the smallest integer with $(1 - \beta(n))^t \le \varepsilon$.
2. Take a random element $g$ of $G$ and find the lengths of its cycles. If one of them is a prime $p$ with $n/2 < p \le n - 3$, stop with the answer "yes".
3. Repeat step 2 until $t$ elements are tested. Then stop with the answer "probably not".
:::

The answer "yes" is a proof, by @lem:prim-long-cycle. The answer "probably not" can be wrong. If $G \ge A_n$ and the elements are independent and uniform, then each trial misses with the probability $1 - \beta(n)$. So the wrong answer has at most the probability $\varepsilon$. The errors are on one side only. The cost is small: a trial reads one permutation, and $t$ is about $\log(1/\varepsilon)/\beta(n)$.

```go file=examples/A15/permgroup/giant.go region=giant
for t := Trials(n, eps); t > 0; t-- {
    if LongCycle(random()) > 0 {
        return true // by the theorem of Jordan
    }
}
return false
```

For the group of the two shuffles, $n = 12$ and $p = 7$ is the only prime in the range. The order 95040 is not a multiple of 7, so the test never says "yes". Our program needs 49 trials for the answer "probably not" with $\varepsilon = 1/1000$. For two random permutations of 1000 points a "yes" comes after about ten trials.

Where do the random elements come from? From a stabilizer chain you can draw them uniformly, by a random choice on each level. But a chain is what the test wants to avoid. In practice one keeps a short list of elements of $G$ and again and again multiplies a random entry by another one. After a warm-up the entries look random. For this method the bound $\varepsilon$ rests on experience and not on a proof [@seress2003, Chapter 2]. The answer "yes" stays a proof.

How often do two random permutations generate a giant at all? Dixon proved that the probability goes to 1 [@dixon1969]. The main obstacle is a common fixed point: it has a probability of about $1/n$. @exr:prim-random-pairs asks you to count for $n = 12$.

## How many primitive groups are there?

Every degree $n \ge 3$ has the primitive groups $A_n$ and $S_n$. Which other ones exist depends on $n$ in an irregular way. This table counts the primitive groups of degree $n$ up to conjugation in $S_n$, with $A_n$ and $S_n$ included.

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| groups | 1 | 2 | 2 | 5 | 4 | 7 | 7 | 11 | 9 | 8 | 6 |

The numbers are from the online encyclopedia of integer sequences [@oeisa000019]. All primitive groups of degree less than 4096 are known [@coutts2011]. For most degrees there are only two, by a theorem of Cameron, Neumann and Teague that uses the classification [@cameron1982]. The first lists for small degrees were made by hand, and the theorems of the last section exclude many cases there. You can check the entry for $n = 6$ in part with this chapter: $A_6$, $S_6$, $\mathrm{PGL}_2(5)$, and its subgroup of index 2.

A primitive group that is not a giant is not only rare, it is also small. One of the oldest bounds is this one.

*Theorem of Bochert.* Let $G$ be a primitive group of degree $n$ that does not contain $A_n$. Then $|S_n : G| \ge \lfloor (n + 1)/2 \rfloor!$ [@bochert1889].

@exr:prim-bochert proves it from @thm:prim-jordan-three. For $n = 6$ the bound says that the index is at least 6, and $\mathrm{PGL}_2(5)$ has exactly this index. For $n = 12$ the bound is $6! = 720$, and the shuffle group has the index $5040$. For large $n$ the bound is weak, and the truth is much smaller. Maróti proved the following with the classification of the finite simple groups. We state it without proof and use it nowhere. If $G$ is primitive of degree $n$, then

$$
|G| \le n \prod_{i = 0}^{\lfloor \log_2 n \rfloor - 1} (n - 2^i) < n^{1 + \lfloor \log_2 n \rfloor} ,
$$ {#eq:prim-maroti}

with two kinds of exceptions [@maroti2002]. The first kind consists of the groups between $(A_m)^r$ and $S_m \wr S_r$ that act on the sequences of $r$ subsets of $\{1, \dots, m\}$ with $k$ elements each. For $r = k = 1$ they are the giants themselves. The second kind has four 4-transitive groups, of the degrees 11, 12, 23 and 24. The one of degree 12 is our shuffle group. The bound for $n = 12$ is $12 \cdot 11 \cdot 10 \cdot 8 = 10560$, and $95040$ is nine times as large. If $n = 2^d$, then the bound is the order of $\mathrm{AGL}(\mathbb{F}_2^d)$, so equality occurs.

This answers the question of the opening in a general form. A transitive group of twelve cards either respects a division of the cards, or it contains all even permutations, or it is one of four small groups. The shuffle group is the largest of these four.

::: check chk:prim-computing
1. A transitive group of degree 20 contains an element of the cycle type $13 \cdot 4 \cdot 2 \cdot 1$. What do you know about the group? What if the type is $13 \cdot 6 \cdot 1$?
2. Compute $\beta(9)$ and the number of trials for $\varepsilon = 1/100$.
3. The test says "probably not" for a group $G$ of degree 30. Which statements are proved?
:::
