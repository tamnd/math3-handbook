---
title: Computing
---

Two parts of this chapter are finite, and a program can check them: the search for a Δ-system in a finite family, and the density argument for two rows. The programs are in `examples/F9/cohen`. The infinite parts, the ccc and the preservation of cardinals, are not visible in any finite poset. There each antichain is finite.

## Find a Δ-system

How do we find three sets with a common root among many sets? We could test all triples of sets. But a Δ-system is known as soon as two of its members are known: their intersection is the root. So we go through the pairs.

::: algorithm alg:cnch-delta (Find a Δ-system)
Input: a finite list $F$ of different finite sets, and a number $k \ge 2$. Output: $k$ members of $F$ that form a Δ-system, or the answer "none".

1. For each pair $A, B$ of different members of $F$:
   1. let $R = A \cap B$;
   2. let $F_R$ be the list of the members of $F$ that contain $R$;
   3. look for $k$ members of $F_R$ whose rests $X \setminus R$ are pairwise disjoint: pick members one after the other, skip each member whose rest meets the points that are used, and go back when no member is left;
   4. if there are such members, give them out and stop.
2. Give out "none".
:::

*Why it is correct.* If step 1.4 gives out $k$ sets, then all contain $R$, and their rests are pairwise disjoint. So the intersection of any two is $R$. Conversely, let $k$ members of $F$ form a Δ-system with the root $S$. When the pair $A, B$ consists of two of them, then $R = S$. All $k$ sets are in $F_R$, and their rests are disjoint. The search in step 1.3 goes through all choices, so it finds these sets or others.

In the program a set of points among $0, \dots, 63$ is a number of 64 bits. The intersection is one operation `&`. Below, the first loop is step 1 and the function `petals` is step 1.3. Its argument `used` holds the root and all points of the sets that are picked.

```go file=examples/F9/cohen/cohen.go region=delta
// Delta looks for k members of the family that form a Δ-system. The members of the family must be
// pairwise different, and k is at least 2. It returns the members and true, or nil and false.
func Delta(family []Set, k int) ([]Set, bool) {
    for i, a := range family {
        for _, b := range family[i+1:] {
            root := a & b
            var with []Set
            for _, s := range family {
                if s&root == root {
                    with = append(with, s)
                }
            }
            if found, ok := petals(with, root, root, k); ok {
                return found, true
            }
        }
    }
    return nil, false
}

// petals picks k sets from the list whose rests outside the root are pairwise disjoint.
// The set used contains the root and all points of the sets that are already picked.
func petals(list []Set, root, used Set, k int) ([]Set, bool) {
    if k == 0 {
        return nil, true
    }
    for i, s := range list {
        if s&used != root {
            continue
        }
        if rest, ok := petals(list[i+1:], root, used|s, k-1); ok {
            return append(rest, s), true
        }
    }
    return nil, false
}
```

Finding pairwise disjoint sets is a hard problem in general, and step 1.3 can take exponential time in $k$. For the small $k$ in this section this does not matter.

## How large can a family be?

For pairs of points the first page of Section 6.2 gave the answer by hand: six pairs can be without a Δ-system of three members, and seven cannot. The program confirms both. For the two triangles it answers "none". For seven pairs it builds all families step by step, up to the names of the points, and it stops when three members form a Δ-system. No family reaches seven pairs.

For triples the largest number is $20$, and here is a family of this size. Take these ten triples on the points $0, \dots, 5$:
$$ 012,\ 013,\ 024,\ 035,\ 045,\ 125,\ 134,\ 145,\ 234,\ 235 . $$ {#eq:cnch-ten}

::: example ex:cnch-twenty (Twenty triples)
We check by hand that three of these ten triples never form a Δ-system.

- *Empty root.* Any two of the ten triples meet: the complement of $012$ is $345$, and it is not in the list. The same is true for the other nine.
- *Root with one point.* The triples that contain $0$ have the rests $12, 13, 24, 35, 45$. They are the edges of the cycle $1 - 2 - 4 - 5 - 3 - 1$. Among any three edges of a cycle with five points, two meet. The same happens at each other point.
- *Root with two points.* Each pair of points is in exactly two of the ten triples: $10 \cdot 3 = 30 = 2 \cdot 15$.

Now take a second copy of the ten triples on six new points. Three of the $20$ triples have two in the same copy, and these two meet. So the root is not empty, and then all three are in the same copy. So the family of $20$ triples has no Δ-system of three members, and the program agrees. If we add any other triple, there is one.
:::

That $20$ is the largest number was proved by Abbott and Gardner [@abbottgardner1969]. For general $k$ and sets of size $w$ there is a bound by Paul Erdős and Richard Rado: more than $w!\,(k - 1)^w$ sets of size $w$ contain a Δ-system with $k$ members [@erdosrado1960]. Its proof is the finite form of our Cases 1 and 2. For $w = 2$ and $k = 3$ the bound is $8$, and for $w = 3$ it is $48$. The exact numbers $6$ and $20$ are smaller.

## Conditions that see a difference

Consider the poset $\operatorname{Fn}(n \times m, 2)$ of the conditions on $n$ rows and $m$ columns, with $n \ge 2$. At each place there are three possibilities: $0$, $1$ or nothing. So it has $3^{nm}$ conditions. How many of them decide that rows $0$ and $1$ are different?

We count the others. In one column the two rows have $3 \cdot 3 = 9$ possible states. Only the two states $(0, 1)$ and $(1, 0)$ show a difference. The condition shows no difference if each of the $m$ columns has one of the other $7$ states. The other rows are free. So the number that we want is
$$ (9^m - 7^m) \cdot 3^{(n - 2) m} , $$ {#eq:cnch-count}
and it is the part $1 - (7 / 9)^m$ of all conditions.

| columns $m$ | conditions for $n = 2$ | they decide $g_0 \ne g_1$ | part |
|---:|---:|---:|---:|
| 1 | 9 | 2 | 0.222 |
| 2 | 81 | 32 | 0.395 |
| 10 | 3486784401 | 3204309152 | 0.919 |

The program compares the formula with a count of all conditions for small $n$ and $m$. As $m$ grows, the part goes to $1$. But it is never $1$: the empty condition decides nothing, for each $m$.

::: pitfall
"Most conditions decide that the rows differ" and "the conditions that decide it are dense" are two different statements. The second says that *each* condition has an extension of this kind. For a finite number of columns it is false: a condition can fill the two rows completely with the same values. Only with infinitely many columns is there always a free one.
:::

::: check chk:cnch-computing
1. Run @alg:cnch-delta by hand for $k = 3$ and the list $\{1, 2\}, \{1, 3\}, \{2, 3\}, \{1, 4\}$. At which pair does it stop?
2. In @eq:cnch-ten, write the rests of the triples that contain the point $5$ as a cycle.
3. How many conditions of $\operatorname{Fn}(3 \times 2, 2)$ decide $g_0 \ne g_1$?
4. How many conditions of $\operatorname{Fn}(2 \times m, 2)$ have no extension in the same poset that decides $g_0 \ne g_1$?
:::
