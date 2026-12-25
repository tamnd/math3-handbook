---
title: Double cosets
---

A left coset $gK$ is an orbit of $K$ acting on $G$ from the right. If a second subgroup $H$ acts from the left at the same time, the orbits become larger, and they are the double cosets of this section. They index the terms of every formula in this chapter.

Throughout the chapter, $G$ is a finite group, $H$ and $K$ are subgroups, and representations are over $\mathbb{C}$ and of finite dimension.

## Definition and sizes

::: definition def:mck-double-coset (Double coset)
Let $H$ and $K$ be subgroups of $G$, and let $g \in G$. The **double coset** of $g$ is the set
$$ HgK = \{hgk : h \in H, \ k \in K\}. $$
The set of all double cosets is written $H \backslash G / K$.
:::

::: lean def:mck-double-coset
:::

The group $H \times K$ acts on $G$ by $(h, k) \cdot g = hgk^{-1}$, and the orbit of $g$ is $HgK$. So two double cosets are equal or disjoint, and $G$ is their disjoint union. A set $S \subseteq G$ that meets each double coset exactly once is a set of representatives, and $G = \bigsqcup_{s \in S} HsK$. If $H = 1$, the double cosets are the left cosets $gK$. If $K = 1$, they are the right cosets $Hg$.

A double coset is a union of left cosets of $K$: $HgK = \bigcup_{h \in H} hgK$. These left cosets form the orbit of $gK$ under $H$ acting on $G/K$ from the left. So the double cosets $H \backslash G/K$ match the orbits of $H$ on $G/K$, and in the same way the orbits of $K$ on $H \backslash G$ from the right.

::: proposition prop:mck-double-coset-size (The size of a double coset) {lean="none: Mathlib has no formula for the size of a double coset, and the proof is left to a later pass"}
For $g \in G$,
$$ |HgK| = \frac{|H|\,|K|}{|H \cap gKg^{-1}|}. $$
:::

::: proof
Let $H$ act on the left cosets of $K$ by $h \cdot xK = hxK$. The double coset $HgK$ is the union of the cosets in the orbit of $gK$. An element $h \in H$ fixes $gK$ exactly when $g^{-1}hg \in K$, that is, when $h \in gKg^{-1}$. So the stabilizer of $gK$ is $H \cap gKg^{-1}$, and by the orbit-stabilizer theorem (A3, @thm:act-orbit-stabilizer) the orbit has $|H|/|H \cap gKg^{-1}|$ cosets. Each coset has $|K|$ elements, and distinct cosets are disjoint.
:::

So the double cosets of $H$ and $K$ can have different sizes, unlike the cosets of one subgroup. Each size lies between $\max(|H|, |K|)$ and $|H|\,|K|$. The size $|H|\,|K|$ occurs when $H$ meets $gKg^{-1}$ only in $1$.

## Two examples

In $S_3$ with $H = K = \{1, (1\ 2)\}$, the double coset of $1$ is $H$, of size $2$. For $g = (1\ 3)$, the conjugate $gHg^{-1} = \{1, (2\ 3)\}$ meets $H$ only in $1$. So $|H(1\ 3)H| = 2 \cdot 2/1 = 4$, and $2 + 4 = 6$ accounts for all of $S_3$. This is the split of @fig:mck-opening.

In $S_4$, let $H = K = Y = \langle (1\ 2), (3\ 4) \rangle$, the Young subgroup $S_2 \times S_2$ of order $4$. Take $1$, $(2\ 3)$ and $(1\ 3)(2\ 4)$. The element $(1\ 3)(2\ 4)$ swaps $\{1, 2\}$ and $\{3, 4\}$, so it normalizes $Y$, and $Y(1\ 3)(2\ 4)Y$ has $4 \cdot 4/4 = 4$ elements. The conjugate $(2\ 3)Y(2\ 3) = \langle (1\ 3), (2\ 4) \rangle$ meets $Y$ only in $1$, so $Y(2\ 3)Y$ has $16$ elements. Since $4 + 16 + 4 = 24$, these are all the double cosets (@fig:mck-double-cosets).

::: figure fig:mck-double-cosets {fig=a8-mck-double-cosets width=0.95}
The $24$ elements of $S_4$ in a $6 \times 6$ grid of cells, with the rows the left cosets $gY$ and the columns the right cosets $Yg$ of $Y = \langle (1\ 2), (3\ 4) \rangle$. A cell holds the elements in both cosets. The double coset $Y$ is one cell with $4$ elements, and so is $Y(1\ 3)(2\ 4)Y$. The double coset $Y(2\ 3)Y$ is a block of $16$ cells with one element each.
:::

The left cosets of $Y$ match the $6$ pairs $\{i, j\} \subseteq \{1, 2, 3, 4\}$, by $gY \mapsto \{g(1), g(2)\}$. The three orbits of $Y$ on these pairs are $\{\{1, 2\}\}$, $\{\{3, 4\}\}$ and the four pairs with one point in each half. So the count $3$ also follows from the orbits.

## Computing double cosets

The package `examples/A8/mackey` lists the double cosets with the multiplication table of `examples/A8/fingroup` from Chapter 1.

::: algorithm alg:mck-double-cosets (Double cosets)
Input: a group $G$ with its multiplication table, and subgroups $H$ and $K$ as lists of elements. Output: the double cosets $HgK$.

1. Mark no element of $G$ as seen.
2. For each $g \in G$ that is not seen, form the products $hgk$ for $h \in H$ and $k \in K$. Mark them as seen, and record the new ones as one double coset.
3. Return the list of the recorded double cosets.
:::

```go file=examples/A8/mackey/mackey.go region=double-cosets
seen := make([]bool, len(G.Elems))
var out [][]int
for g := range G.Elems {
    if seen[g] {
        continue
    }
    var dc []int
    for _, h := range H {
        for _, k := range K {
            x := G.Table[G.Table[h][g]][k]
            if !seen[x] {
                seen[x] = true
                dc = append(dc, x)
            }
        }
    }
    out = append(out, dc)
}
return out
```

The cost is $|H|\,|K|$ steps for each double coset, so $|H|\,|K|\,|H \backslash G/K|$ in all. The tests find the sizes $2, 4$ in $S_3$ and $4, 16, 4$ in $S_4$, and check @prop:mck-double-coset-size for each double coset.

::: check chk:mck-opening
1. Find the double cosets of $C_3 = \langle (1\ 2\ 3) \rangle$ in $S_3$, with $H = K = C_3$. Why are they the cosets?
2. Let $H = S_3$ fix the point $4$ in $S_4$, and $K = Y$. How many elements does each double coset $HgY$ have?
3. Show that $|H \backslash G / K| = 1$ exactly when $G = HK$.
:::
