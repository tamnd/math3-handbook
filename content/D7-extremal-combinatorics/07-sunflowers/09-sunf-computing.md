---
title: Computing
---

## Finding a sunflower

How do we find a sunflower in a family that surely has one? The search in D4 (@alg:kkc-sunflower) tries all pairs as a start and always gives the right answer, but its time grows like the $r$-th power of the number of members. The proof of Erdős and Rado gives a fast method for large families.

::: algorithm alg:sunf-find (A sunflower in a large family)
Input: a finite family $\mathcal{F}$ of $w$-sets and a number $r \ge 2$. Start with $K = \emptyset$.

1. If $\mathcal{F}$ is empty or $\mathcal{F} = \{\emptyset\}$, stop without a result.
2. Go through $\mathcal{F}$ once and collect pairwise disjoint members: take a member if it is disjoint from all members taken before. Let $U$ be the union of the members taken.
3. If at least $r$ members were taken, add $K$ to $r$ of them. They are a sunflower with the kernel $K$. Stop.
4. Find a point $x \in U$ that lies in the largest number of members. Replace $\mathcal{F}$ by the link of $\{x\}$, and put $x$ into $K$. Go to step 1.
:::

The result of step 3 is right: the sets are pairwise disjoint members of the link of $K$, so with $K$ they form a sunflower in the first family. Each round lowers the size of the members by 1, so there are at most $w + 1$ rounds. A round needs one pass for the disjoint members and one pass for the counts of the at most $(r-1)w$ points of $U$. With sets as machine words and $m$ members the time is at most of order $r w^2 m$.

::: proposition prop:sunf-find (When the search succeeds)
If $\lvert \mathcal{F} \rvert > w! \, (r-1)^w$, then @alg:sunf-find finds a sunflower with $r$ petals.
:::

::: proof
We use induction on $w$. For $w = 0$ there is no family with more than one member. Let $w \ge 1$, and suppose that step 2 takes at most $r - 1$ members. Then $1 \le \lvert U \rvert \le (r-1) w$. Every member of $\mathcal{F}$ meets $U$, since otherwise step 2 would take it. So some $x \in U$ lies in at least $\frac{\lvert \mathcal{F} \rvert}{(r-1)w} > (w-1)! \, (r-1)^{w-1}$ members. The link of $\{x\}$ is $(w-1)$-uniform and has so many members. By induction the search finds a sunflower in it.
:::

The program keeps the kernel in the variable `kernel` and shrinks the family `fam` in each round.

```go file=examples/D7/sunflowers/sunflowers.go region=find
kernel := Set(0)
for len(fam) > 0 {
    var flower []Set // pairwise disjoint members, none can be added
    var union Set
    for _, a := range fam {
        if a&union == 0 {
            flower, union = append(flower, a), union|a
        }
    }
    if len(flower) >= r {
        for i := range flower {
            flower[i] |= kernel
        }
        return flower[:r]
    }
    if union == 0 { // the family is {empty set}
        return nil
    }
    x, best := Set(0), 0
    for u := union; u != 0; u &= u - 1 { // the most popular point of the union
        p, count := u&-u, 0
        for _, a := range fam {
            if a&p != 0 {
                count++
            }
        }
        if count > best {
            x, best = p, count
        }
    }
    var link []Set
    for _, a := range fam {
        if a&x != 0 {
            link = append(link, a&^x)
        }
    }
    fam, kernel = link, kernel|x
}
```

In one test we take $3! \cdot 2^3 + 1 = 49$ random triples of the 56 in $[8]$, 200 times, and the program always finds three petals, as it must. For smaller families it may fail, although a sunflower exists.

::: pitfall pit:sunf-greedy (No result does not mean no sunflower)
Let $r = 3$, and give the program the pairs $23$, $12$, $34$, $56$ in this order. It takes $23$ and $56$ and no other pair. Then it goes to the link of the point 2 or 3, which has two members, and stops without a result. But $12$, $34$, $56$ are pairwise disjoint. Only the bound of @prop:sunf-find gives a guarantee. For a small family use the complete search.
:::

## Largest families

For small ground sets a program can find the largest families without a sunflower. It decides for one set after the other whether the set is in the family. It goes back if the new set closes a sunflower, or if the sets that remain cannot beat the record.

```go file=examples/D7/sunflowers/sunflowers.go region=largest
var fam []Set
var try func(rest []Set)
try = func(rest []Set) {
    if len(fam)+len(rest) < len(best) {
        return // not even all other sets would reach the record
    }
    if len(rest) == 0 {
        if len(fam) > len(best) {
            best, count = slices.Clone(fam), 0
        }
        count++
        return
    }
    if !closes(fam, rest[0], r) {
        fam = append(fam, rest[0])
        try(rest[1:])
        fam = fam[:len(fam)-1]
    }
    try(rest[1:])
}
try(pool)
```

The function `closes(fam, a, r)` tells whether `a` forms a sunflower with $r - 1$ sets of `fam`. The program also counts the largest families. For three petals it gives:

| Members | $n = 3$ | $n = 4$ | $n = 5$ | $n = 6$ | $n = 7$ |
| --- | --- | --- | --- | --- | --- |
| pairs in $[n]$ | 3 | 4 | 5 | 6 | 6 |
| triples in $[n]$ | 1 | 4 | 6 | exercise | |
| all subsets of $[n]$ | 5 | 8 | | | |

For $n = 4$ and $n = 5$ a cycle through all points is best, for $n = 6$ and $n = 7$ two triangles. The time grows fast, since the number of families is exponential in the number of sets. For triples in $[7]$ this simple program is too slow.

## Union-closed families

There are 2479 union-closed families of subsets of $[4]$ that contain $\emptyset$ and a nonempty set. The program tests them all, and in each of them some point has a frequency of at least $\frac 12$, as the conjecture says. A family without $\emptyset$ stays union-closed when we add $\emptyset$, and this only lowers the frequencies.

What does a typical union-closed family look like? The next table is for the closures of 8 random subsets of $[12]$: all unions of one or more of them. Each point lies in each of the 8 sets with probability $p$, independently. There are 1000 random closures for each $p$, without those that are $\{\emptyset\}$. The word "top" stands for the largest frequency in the closure.

| $p$ | mean number of members | mean of top | least top |
| --- | --- | --- | --- |
| 0.05 | 12.8 | 0.557 | 0.500 |
| 0.10 | 35.6 | 0.676 | 0.500 |
| 0.20 | 64.5 | 0.806 | 0.500 |
| 0.30 | 64.7 | 0.877 | 0.675 |
| 0.50 | 40.5 | 0.938 | 0.828 |

Random closures are far above $\frac 12$, except when the 8 sets are nearly disjoint. Such experiments cannot decide the conjecture. They show that the difficult families are special ones, close to the power sets.

::: check chk:sunf-computing
1. Run @alg:sunf-find by hand for $r = 3$ on the family $12$, $13$, $14$, $25$. Which $x$ does it choose?
2. The program `Largest` stops a branch if the sets chosen so far and all sets that remain are fewer than the record. Why does it not stop when they are equal in number?
3. How many members can the closure of 8 sets have at most? Why is the mean in the table so much smaller for $p = 0.5$?
:::
