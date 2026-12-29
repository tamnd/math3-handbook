---
title: Perfect hashing
---

With chaining, a single lookup can still be slow. Suppose that the set $S$ is fixed and only lookups come. Can we store $S$ in $O(n)$ cells so that every lookup takes $O(1)$ steps in the worst case? A function $h$ is perfect for $S$ if it is injective on $S$. With a perfect function each cell holds at most one key, and a lookup reads one cell. **Perfect hashing** builds such a function at random. Fredman, Komlós and Szemerédi did it in 1984 with two levels of functions [@fredmankomlosszemeredi1984]. The method is called **FKS perfect hashing**.

One level is not enough with $O(n)$ cells. Put $n$ keys into $m$ cells with a universal function. The expected number of colliding pairs is at most $\binom{n}{2}/m$, which is less than $1$ only if $m > n(n - 1)/2$. This is the birthday problem again (@prop:birthday). The idea of FKS is to accept collisions at the first level, and then to resolve each cell with its own quadratic table.

In this section $p$ is a prime, the keys lie in $\mathbb{F}_p = \{0, \dots, p - 1\}$, and "a function into $s$ cells" means a function $x \mapsto ((ax + b) \bmod p) \bmod s$ with $1 \le a \le p - 1$ and $0 \le b \le p - 1$ drawn uniformly, as in @thm:dst-universal. For $s = 1$ we use the zero function.

::: algorithm alg:hash-fks (Perfect table of Fredman, Komlós and Szemerédi)
Input: a set $S \subseteq \mathbb{F}_p$ of $n \ge 2$ keys, where $p$ is a prime with $p > n^2$.

1. Draw a function $h$ into $n$ cells. Let $S_i = \{x \in S : h(x) = i\}$ and $b_i = |S_i|$ for $i = 0, \dots, n - 1$.
2. If $\sum_i b_i^2 \ge 4n$, go back to step 1.
3. For each $i$ with $b_i \ge 1$:
4. $\quad$ draw a function $h_i$ into $b_i^2$ cells, and put each $x \in S_i$ into slot $h_i(x)$ of a table $T_i$ of $b_i^2$ slots;
5. $\quad$ if two keys of $S_i$ fall into the same slot, clear $T_i$ and go back to step 4.
6. Return $h$, the functions $h_i$ and the tables $T_i$. To look up $x$, compute $i = h(x)$; if $b_i = 0$, answer "no"; otherwise answer "yes" exactly when slot $h_i(x)$ of $T_i$ holds $x$.
:::

Each slot holds a key and its value. Here is the second level in the Go code of the chapter, where `cells[i]` is $S_i$ and the empty slots hold the number $p$, which is not a key.

```go file=examples/D15/hashing/hashing.go region=fks
t.Second = make([]UHash, n)
t.Slots = make([][]uint64, n)
t.Tries2 = make([]int, n)
for i, c := range cells { // second level: draw until there is no collision
    s := uint64(len(c) * len(c))
    if s == 0 {
        continue
    }
    for ok := false; !ok; {
        t.Tries2[i]++
        t.Second[i] = RandomUHash(p, s, rng)
        t.Slots[i] = make([]uint64, s)
        for j := range t.Slots[i] {
            t.Slots[i][j] = p
        }
        ok = true
        for _, x := range c {
            j := t.Second[i].Eval(x)
            if t.Slots[i][j] != p {
                ok = false
                break
            }
            t.Slots[i][j] = x
        }
    }
}
```

::: theorem thm:hash-fks (FKS perfect hashing) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $p$ be a prime, let $n \ge 2$ with $n^2 < p$, and let $S \subseteq \mathbb{F}_p$ have $n$ keys. Run @alg:hash-fks on $S$, with independent draws.

1. Each try of steps 1 and 2 succeeds with probability greater than $\frac{1}{2}$, so the expected number of tries at the first level is less than $2$.
2. For each $i$ with $b_i \ge 2$, each try of steps 4 and 5 succeeds with probability greater than $\frac{1}{2}$, so the expected number of tries for the cell $i$ is less than $2$. For $b_i = 1$ the first try succeeds.
3. The result has $n$ cells at the first level, fewer than $4n$ slots at the second level and $n + 1$ functions. A lookup computes two functions and reads one slot of $T_i$, for every key, in the worst case.
4. If arithmetic modulo $p$ takes one step, the expected running time is $O(n)$.
:::

::: proof
*First level.* The hypotheses of @thm:dst-universal hold with $m = n$, since $2 \le n < n^2 < p$. Let $C$ be the number of pairs $\{x, y\}$ of distinct keys of $S$ with $h(x) = h(y)$. A cell with $b_i$ keys contains $\binom{b_i}{2}$ such pairs, so
$$ \sum_{i=0}^{n-1} b_i^2 = \sum_{i=0}^{n-1} \Bigl(b_i + 2\binom{b_i}{2}\Bigr) = n + 2C . $$
Each pair collides with probability at most $\frac{1}{n}$, by @thm:dst-universal. By linearity of expectation, $\mathbb{E}C \le \binom{n}{2}\frac{1}{n} = \frac{n - 1}{2}$, so $\mathbb{E}\sum_i b_i^2 \le 2n - 1$. Markov's inequality (@thm:markov-inequality) gives
$$ \mathbb{P}\Bigl(\sum_i b_i^2 \ge 4n\Bigr) \le \frac{2n - 1}{4n} < \frac{1}{2} . $$
So each try succeeds with a probability $s > \frac{1}{2}$. The tries are independent, so the number of tries has the geometric law with mean $1/s < 2$.

*Second level.* Fix the outcome of the first level, and let $b_i \ge 2$. Then $4 \le b_i^2 \le n^2 < p$, so @thm:dst-universal applies with $m = b_i^2$. Let $D$ be the number of pairs of keys of $S_i$ with $h_i(x) = h_i(y)$. Then
$$ \mathbb{E}D \le \binom{b_i}{2}\frac{1}{b_i^2} = \frac{b_i - 1}{2b_i} < \frac{1}{2} , $$
and $\mathbb{P}(D \ge 1) \le \mathbb{E}D < \frac{1}{2}$ by Markov's inequality. So each try succeeds with probability greater than $\frac{1}{2}$, and the expected number of tries is less than $2$. If $b_i = 1$, the table has one slot and the zero function puts the key there.

*Size and lookup.* The first level has $n$ cells, each with $b_i$, the two numbers of $h_i$ and a pointer to $T_i$. The second level has $\sum_i b_i^2 < 4n$ slots by step 2. A lookup computes $h(x)$ and $h_i(x)$ and reads one slot, whatever $x$ and $S$ are.

*Time.* A try at the first level takes at most $c_1 n$ steps for a constant $c_1$, and there are fewer than $2$ tries in expectation. A try for the cell $i$ clears $b_i^2$ slots and places $b_i$ keys, in at most $c_2 b_i^2$ steps. Given the first level, the expected cost for the cell $i$ is at most $2c_2 b_i^2$, and the sum over the cells is less than $8c_2 n$, plus $O(n)$ for the empty cells.
:::

The proof uses only universality, at both levels, for pairs of keys. The hypothesis $p > n^2$ serves only to make $b_i^2 < p$ for every possible cell size $b_i \le n$.

::: example ex:hash-fks-small (Six keys modulo 31)
Fredman, Komlós and Szemerédi illustrate their method with the set $S = \{2, 4, 5, 15, 18, 30\}$ and the prime $p = 31$ [@fredmankomlosszemeredi1984]. Here $n = 6$ and $p < n^2$, but all cells below have $b_i \le 2$ and $b_i^2 = 4 < 31$, which is what the proof needs. Suppose that the first draw is $a = 2$, $b = 0$, so $h(x) = (2x \bmod 31) \bmod 6$. The values are
$$ h(2) = 4,\ h(4) = 2,\ h(5) = 4,\ h(15) = 0,\ h(18) = 5,\ h(30) = 5 , $$
since $2 \cdot 18 = 36 \equiv 5$ and $2 \cdot 30 = 60 \equiv 29 \pmod{31}$. So $S_0 = \{15\}$, $S_2 = \{4\}$, $S_4 = \{2, 5\}$ and $S_5 = \{18, 30\}$, and $\sum_i b_i^2 = 1 + 1 + 4 + 4 = 10 < 24$. The first try succeeds.

Cell $4$ gets a table of $4$ slots. The draw $a = 1$, $b = 0$ gives $h_4(x) = x \bmod 4$, so $2$ goes to slot $2$ and $5$ to slot $1$, with no collision. Cell $5$ also gets $4$ slots. The draw $a = 1$, $b = 0$ sends both $18$ and $30$ to slot $2$. The draw $a = 2$, $b = 0$ sends both to slot $1$. The draw $a = 3$, $b = 0$ gives $54 \equiv 23$ and $90 \equiv 28 \pmod{31}$, so $18$ goes to slot $3$ and $30$ to slot $0$. @fig:hash-fks shows the result, with $10$ slots in all.

A lookup of $5$ computes $h(5) = 4$ and $h_4(5) = 1$, and finds $5$ in slot $1$ of $T_4$. A lookup of $7$ computes $h(7) = 14 \bmod 6 = 2$, and finds $4 \ne 7$ in the only slot of $T_2$, so the answer is "no".
:::

::: figure fig:hash-fks {fig=d15-hash-fks width=0.8}
The perfect table of @ex:hash-fks-small. The first level $h(x) = (2x \bmod 31) \bmod 6$ has six cells. Cells $0$ and $2$ hold $15$ and $4$ in tables of one slot. Cells $4$ and $5$ hold two keys each in tables of four slots, with the second-level functions $(ax \bmod 31) \bmod 4$ for $a = 1$ and $a = 3$. Cells $1$ and $3$ are empty.
:::

The test `TestFKSBuilds` builds $10^4$ tables for one set of $n = 1000$ keys below $p = 2^{31} - 1$, with the generator `rand.NewPCG(2026, 3)` of Go for the keys and the functions. The largest value of $\sum_i b_i^2$ was $2198$, far below $4n = 4000$. The mean $1999.18$ lies within one standard error ($0.447$, over the $10^4$ builds) of the bound $2n - 1 = 1999$. Every first-level try succeeded at once, and the mean number of second-level tries per nonempty cell was $1.155$.

::: pitfall pit:hash-fks-linear (Why the second level is quadratic)
A second table of $b_i$ slots for the $b_i$ keys of a cell does not work: Markov's inequality gives nothing for $(b_i - 1)/2$ expected collisions. For a random function the chance of no collision at all is $b_i!/b_i^{b_i}$, which is less than $0.04$ already for $b_i = 5$. The square $b_i^2$ makes the expected number of collisions less than $\frac{1}{2}$, and the first level keeps the sum of the squares linear.
:::

::: check chk:hash-fks

1. In @ex:hash-fks-small, which slot of which table does a lookup of $18$ read?
2. If the first level puts all $n$ keys into one cell, what is $\sum_i b_i^2$, and does step 2 accept it?
3. Where does the proof of @thm:hash-fks use the hypothesis $p > n^2$?
:::
