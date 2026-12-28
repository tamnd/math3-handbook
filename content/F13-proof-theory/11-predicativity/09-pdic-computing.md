---
title: Computing with codes and trees
---

How many codes are there up to a given size, and in which order do they stand? A program that makes all lists of terms and keeps those that are codes gives this table.

| size | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| codes | 1 | 1 | 3 | 9 | 32 | 117 | 463 |

Here are the 14 codes of a size of at most 3, sorted with @alg:pdic-compare:
$$ \begin{gathered} 0, \; 1, \; 2, \; 3, \; \omega, \; \omega + 1, \; \omega^2, \; \omega^{\omega}, \\ \varepsilon_0, \; \varepsilon_0 + 1, \; \varepsilon_1, \; \varphi_2(0), \; \varphi_{\omega}(0), \; \varphi_{\varepsilon_0}(0) . \end{gathered} $$
The size says little about the place in the order. The last code has three signs $\varphi$, and it is larger than each code in which all indices are finite. The tests sort all 626 codes up to size 6 and compare every pair again with the sorted list.

For trees the main question is whether $S$ is embeddable in $T$. To try all maps of the nodes takes too long, but @lem:pdic-embedding-children gives a fast way.

::: algorithm alg:pdic-embedding (Is S embeddable in T?) {lean="none: Mathlib does not have the theorem of Kruskal"}
Input: finite rooted trees $S$ and $T$. Output: yes or no.

1. Number the nodes of $S$ and those of $T$ such that each node comes after its children.
2. Go through all pairs of a node $x$ of $S$ and a node $y$ of $T$ in this order, and fill in $E(x, y)$. It is *yes* if $E(x, d)$ is yes for some child $d$ of $y$, or if the children $c$ of $x$ can go to different children $d$ of $y$ with $E(c, d)$. If not, it is *no*.
3. Return $E$ at the two roots.
:::

By the lemma $E(x, y)$ says whether the subtree at $x$ is embeddable in the subtree at $y$. The second half of step 2 is the problem to seat guests at places, where each guest likes only some places. One seats them one by one. If a guest finds the place taken, one tries to move the other guest to a free place, and so on. The function `match` does this. The number of steps grows only like a power of the number of nodes.

```go file=examples/F13/trees/trees.go region=embeds
// Embeds tells if s embeds in t (alg:pdic-embedding). It fills a table for all
// pairs of nodes x of s and y of t, from the leaves up:
// table[x][y] says if the subtree at x embeds in the subtree at y.
func Embeds(s, t Tree) bool {
    var a, b numbered
    rootS, rootT := a.add(s), b.add(t)
    table := make([][]bool, len(a))
    for x := range a {
        table[x] = make([]bool, len(b))
        for y := range b {
            inChild := slices.ContainsFunc(b[y], func(d int) bool { return table[x][d] })
            table[x][y] = inChild || match(a[x], b[y], table)
        }
    }
    return table[rootS][rootT]
}
```

The program compares this with the definition of an embedding for all pairs of trees with at most 6 nodes. It also checks @thm:pdic-kruskal-gamma for small trees. Among the 85 trees with at most 7 nodes there are 941 pairs with an embedding of the first in the second, and in no pair is the first ordinal larger. All 46 codes up to size 4 come back from their trees. Such tests find mistakes in a program or in a definition. They are no proof.

::: check chk:pdic-computing

1. Which of the 14 codes are fixed points of $\varphi_0$?
2. Why must the nodes of $S$ *and* those of $T$ be numbered with the children first?
3. Find two trees with four nodes each for which a wrong answer comes out if each child of $x$ takes the first free child of $y$ and never moves.
:::
