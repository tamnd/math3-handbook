---
title: Sunflowers
---

The idea of the proof of @sec:kkc-park-pham first appeared in a different problem, the sunflower problem of Erdős and Rado. In 2019 Alweiss, Lovett, Wu and Zhang made the first large progress on it in sixty years [@alweiss2021]. Their tool was a lemma on spread families, and the proofs of Frankston, Kahn, Narayanan and Park and of Park and Pham grew from it.

::: definition def:kkc-sunflower (Sunflower)
Let $r \ge 1$. A family of $r$ distinct sets $S_1, \dots, S_r$ is a **sunflower** with $r$ petals when all the pairwise intersections $S_i \cap S_j$ with $i \ne j$ are the same set $K$. The set $K$ is the *kernel*, and the sets $S_i \setminus K$ are the *petals*.
:::

::: lean def:kkc-sunflower
:::

The petals of a sunflower are pairwise disjoint, since a point in two petals would lie in an intersection, and so in $K$. Conversely, distinct sets that all contain $K$ and whose parts outside $K$ are pairwise disjoint form a sunflower. Pairwise disjoint sets form a sunflower with the empty kernel. One set is a sunflower with one petal, and any two distinct sets form a sunflower with two petals. @fig:kkc-sunflower shows an example.

::: figure fig:kkc-sunflower {fig=d4-kkc-sunflower width=0.5}
A sunflower with $3$ petals. Each of the sets $S_1$, $S_2$ and $S_3$ has $4$ points. The two larger dots in the center form the kernel $K$, which all three sets contain. The other two points of each set form its petal, and the petals are disjoint.
:::

## The bound of Erdős and Rado

::: theorem thm:kkc-erdos-rado (Erdős and Rado)
Let $w \ge 0$ and $r \ge 1$. A family of more than $w! \, (r - 1)^w$ distinct sets, each of size $w$, holds a sunflower with $r$ petals.
:::

::: proof
For $r = 1$ any one member is a sunflower. Let $r \ge 2$, and use induction on $w$. For $w = 0$ the only set of size $0$ is $\emptyset$, so a family of distinct sets of size $0$ has at most $1 = 0! \, (r - 1)^0$ member, and there is nothing to prove.

Let $w \ge 1$, and let $\mathcal{A}$ be a family of more than $w! \, (r - 1)^w$ distinct sets of size $w$. Choose a largest subfamily $D_1, \dots, D_k$ of pairwise disjoint members. If $k \ge r$, then $D_1, \dots, D_r$ is a sunflower with the empty kernel. Otherwise $k \le r - 1$, and the union $U = D_1 \cup \dots \cup D_k$ has at most $w (r - 1)$ points. Each member of $\mathcal{A}$ meets $U$, since otherwise it could join the disjoint subfamily. So some point $x \in U$ lies in more than
$$ \frac{w! \, (r - 1)^w}{w (r - 1)} = (w - 1)! \, (r - 1)^{w-1} $$
members of $\mathcal{A}$. Remove $x$ from these members. The results are distinct sets of size $w - 1$, more than $(w - 1)! (r - 1)^{w-1}$ of them. By induction, $r$ of them form a sunflower with a kernel $K$. Adding $x$ back gives $r$ distinct members of $\mathcal{A}$ whose pairwise intersections are all $K \cup \{x\}$.
:::

::: lean thm:kkc-erdos-rado
:::

The bound cannot drop below $(r - 1)^w$. Take $w$ disjoint blocks of $r - 1$ points each, and the $(r - 1)^w$ sets with one point in each block. Suppose that $r$ of them form a sunflower. They are distinct, so in some block $B$ they do not all pick the same point. If two of them picked the same point of $B$, that point would lie in the kernel, and then all of them would pick it. So the $r$ sets pick $r$ distinct points of $B$, which has only $r - 1$ points. So the family has no sunflower with $r$ petals. Erdős and Rado conjectured that $C_r^w$ sets suffice, for a constant $C_r$ that depends only on $r$ [@erdosrado1960]. This is the *sunflower conjecture*. A preprint of OpenAI, dated November 24, 2026, claims a proof, with a formal proof in Lean for the statement given here [@openai2026b]. It is not refereed at the time of writing, and this chapter does not use it. The preprint leaves open whether $C_r$ can be of order $r$.

## Searching for a sunflower

A program can find a sunflower in a small family by search. It fixes the first two members of a sunflower, which determine its kernel, and adds members in order.

::: algorithm alg:kkc-sunflower (Search for a sunflower with $r \ge 2$ petals)
1. sort the family and remove repeated sets
2. for each pair $a < b$ of members: set $K = a \cap b$ and the chosen list to $(a, b)$
3. extend the list by members $c$ after the last one chosen, such that $K \subseteq c$ and $c \setminus K$ misses the petals chosen so far; go back when no such $c$ is left
4. stop with the list when it has $r$ members; if every pair fails, report that there is none
:::

```go file=examples/D4/thresholds/thresholds.go region=sunflower
var pick []uint32
var grow func(start int, kernel, petals uint32) bool
grow = func(start int, kernel, petals uint32) bool {
    if len(pick) == r {
        return true
    }
    for k := start; k < len(fam); k++ {
        c := fam[k]
        if c&kernel == kernel && c&petals == 0 { // c meets each chosen set in the kernel
            pick = append(pick, c)
            if grow(k+1, kernel, petals|c&^kernel) {
                return true
            }
            pick = pick[:len(pick)-1]
        }
    }
    return false
}
for i, a := range fam {
    for j := i + 1; j < len(fam); j++ {
        b := fam[j]
        kernel := a & b
        pick = []uint32{a, b}
        if grow(j+1, kernel, (a|b)&^kernel) {
            return pick
        }
    }
}
```

The search is complete. If $S_1 < \dots < S_r$ is a sunflower in the sorted order, the pair $(S_1, S_2)$ gives its kernel, and step 3 can pick $S_3, \dots, S_r$ in order. Its time grows like $|\mathcal{A}|^r$, so it suits small families. The tests check the search on a given family, and that the three edges of a triangle hold no sunflower with $3$ petals. They also check @thm:kkc-erdos-rado for $w = 2$ and $r = 3$ on $100$ random families of $9 > 2! \cdot 2^2$ pairs.

## Spread families and better bounds

The proof of @thm:kkc-erdos-rado loses the factor $w!$ because at each step it can only say that some point lies in many members. Alweiss, Lovett, Wu and Zhang replaced this step by a dichotomy. Either some nonempty set $T$ lies in a large share of the members, and the proof passes to the family $\{ S \setminus T : T \subseteq S \in \mathcal{A} \}$ of smaller sets, as above. Or no such $T$ exists, and $\mathcal{A}$ is spread in the sense of @def:kkc-spread. In the second case, split the ground set into $r$ random parts of equal law. A spread lemma shows that, when the family is spread enough, each part contains a member of $\mathcal{A}$ with probability more than $1 - 1/r$. So with positive probability all $r$ parts contain a member, and these $r$ members are disjoint: a sunflower with the empty kernel.

In its sharpest form, the spread lemma says this. If a family of sets of size $w$ is $\tau$-spread, then a random set of density $C \tau \ln w$, for a large constant $C$, contains a member with probability close to $1$. With probability $1/2$ in place of a probability close to $1$, this is @cor:kkc-fknp, and the proof of @lem:kkc-fragment is a sharper form of the same count.

::: theorem thm:kkc-alwz (Alweiss, Lovett, Wu and Zhang, stated) {lean="none: a cited result, stated without proof in the book"}
There is a constant $C$ such that, for all $r \ge 2$ and $w \ge 3$, a family of more than $(C r^3 \ln w \ln \ln w)^w$ distinct sets of size $w$ holds a sunflower with $r$ petals [@alweiss2021].
:::

A. Rao gave a short proof with the bound $(C r \ln (r w))^w$ [@rao2020], and T. Bell, S. Chueluecha and L. Warnke improved it to $(C r \ln w)^w$ [@bellchueluecha2021]. The sunflower conjecture asks to remove the factor $\ln w$. @fig:kkc-sunflower-bounds compares the growth of these bounds.

::: figure fig:kkc-sunflower-bounds {fig=d4-kkc-sunflower-bounds width=1}
Bounds for sunflowers with $r = 3$ petals, as the $w$-th root of the number of sets, on logarithmic axes. The steep curve is $(w!)^{1/w} (r - 1)$, from @thm:kkc-erdos-rado, and it grows like $w$. The flat line $r - 1$ is the lower example. The dashed curve $r^3 \ln w \ln \ln w$ and the dotted curve $r \ln w$ are the forms of @thm:kkc-alwz and of the bound of Bell, Chueluecha and Warnke with $C = 1$. Their constants are not explicit, so these two curves show only the growth in $w$. With $C = 1$ the dashed curve lies above the steep one for $4 \le w \le 386$, and below it from $w = 387$.
:::

::: check chk:kkc-sunflowers
1. Does the family $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{1, 6, 7\}$, $\{2, 4, 6\}$ hold a sunflower with $3$ petals?
2. Why are the sets in the induction step of @thm:kkc-erdos-rado distinct after $x$ is removed?
3. For $w = 1$, what does @thm:kkc-erdos-rado say, and is the bound best possible?
:::
