---
title: Unlabelled trees
---

D1 counted the trees on the vertex set $[n]$ by Cayley's formula $n^{n-2}$ (@thm:cayley-formula). There the vertices have names, and two trees with the same shape but different names count twice. This section counts the shapes. The children of a vertex have no order, so a tree is a root with a multiset of trees, and the multiset construction of @sec:smb-multiset gives the count.

## Rooted trees up to isomorphism

Two rooted trees are isomorphic if a bijection between their vertex sets maps the root to the root and the edges to the edges. An **unlabelled rooted tree** is a class of isomorphic rooted trees, or a rooted tree drawn without names on its vertices. The size is the number of vertices. @fig:smb-rooted-trees shows the nine unlabelled rooted trees with 5 vertices.

::: figure fig:smb-rooted-trees {fig=d2-smb-rooted-trees width=1.0}
The 9 unlabelled rooted trees with 5 vertices, with the root at the top. Deleting the root leaves a forest with 4 vertices, a multiset of smaller trees. The subtrees of the root are coloured by their number of vertices, from 1 to 4.
:::

Let $\mathcal{H}$ be the class of unlabelled rooted trees, with $h_n$ trees of size $n$. Delete the root of a tree. The subtrees of the children of the root are rooted trees, and their kinds form a multiset. Two rooted trees are isomorphic exactly when these multisets are equal. Indeed, an isomorphism maps the children of one root to the children of the other and each subtree to an isomorphic subtree. Conversely, isomorphisms of the subtrees, paired up, give an isomorphism of the trees. So
$$ \mathcal{H} \cong \mathcal{Z} \times \operatorname{MSET}(\mathcal{H}) . $$ {#eq:smb-rooted-class}

::: theorem thm:smb-rooted-trees (Rooted trees) {lean="none: needs unlabelled rooted trees as multisets, and `exp`"}
The series $H(x) = \sum_n h_n x^n$ of the unlabelled rooted trees satisfies
$$ H(x) = x \prod_{n \ge 1} \frac{1}{(1 - x^n)^{h_n}} = x \exp \Bigl( \sum_{k \ge 1} \frac{H(x^k)}{k} \Bigr) . $$ {#eq:smb-rooted-trees}
So $h_1 = 1$ and, with $c_k = \sum_{d \mid k} d \, h_d$,
$$ n \, h_{n+1} = \sum_{k=1}^{n} c_k \, h_{n-k+1} \qquad (n \ge 1) . $$ {#eq:smb-rooted-recurrence}
:::

::: proof
The equation follows from @eq:smb-rooted-class by @thm:smb-sum-product and @thm:smb-multiset. Since $h_0 = 0$, the class $\mathcal{H}$ can serve as $\mathcal{B}$ in the multiset construction. The coefficient of $x^n$ in the product depends only on $h_1, \dots, h_n$, so the factor $x$ makes the equation compute $h_{n+1}$ from the earlier values. Then $h_{n+1}$ is the coefficient of $x^n$ in $\operatorname{MSET}(\mathcal{H})$, and line 6 of @alg:smb-polya-exp gives @eq:smb-rooted-recurrence.
:::

From $h_1 = 1$ the recurrence gives $c_1 = 1$ and $h_2 = 1$, then $c_2 = 1 + 2 = 3$ and $2 h_3 = c_1 h_2 + c_2 h_1 = 4$, so $h_3 = 2$. Next $c_3 = 1 + 3 \cdot 2 = 7$ and $3 h_4 = 1 \cdot 2 + 3 \cdot 1 + 7 \cdot 1 = 12$, so $h_4 = 4$. The values continue
$$ 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, \dots $$
and $h_5 = 9$ is the count of @fig:smb-rooted-trees. Cayley found the product in @eq:smb-rooted-trees in 1857 and computed the first values by hand [@cayley1857].

::: algorithm alg:smb-rooted-trees (Unlabelled rooted trees)
1. input: an integer $N \ge 1$
2. $h_1 \gets 1$
3. for $m = 1, \dots, N - 1$:
4. | $c_m \gets \sum_{d \mid m} d \, h_d$
5. | $h_{m+1} \gets \frac{1}{m} \sum_{k=1}^{m} c_k \, h_{m+1-k}$
6. return the numbers $h_1, \dots, h_N$
:::

The value $c_m$ needs $h_m$, which line 5 of the step before has computed. The algorithm uses about $N^2$ operations on integers. In `examples/D2/symbolic` it reads:

```go file=examples/D2/symbolic/symbolic.go region=rooted
h, c := zeros(n), zeros(n)
t := new(big.Int)
if n > 1 {
    h[1].SetInt64(1)
}
for m := 1; m+1 < n; m++ {
    for d := 1; d <= m; d++ { // c_m is the sum of d h_d over d | m
        if m%d == 0 {
            c[m].Add(c[m], t.Mul(big.NewInt(int64(d)), h[d]))
        }
    }
    for k := 1; k <= m; k++ { // m h_{m+1} = c_1 h_m + ... + c_m h_1
        h[m+1].Add(h[m+1], t.Mul(c[k], h[m+1-k]))
    }
    h[m+1].Quo(h[m+1], big.NewInt(int64(m)))
}
return h
```

Its test compares $h_n$ for $n \le 11$ with a search that builds all the trees as nested lists of sorted subtrees, and checks $h_{30} = 354{,}426{,}847{,}597$ against the table of Cayley's numbers in the OEIS, the sequence A000081. The numbers grow like $2.9558^n$ times a power of $n$, by a theorem of Pólya [@polya1937] that Chapter 11 states.

## Free trees

A tree without a root is a free tree. Its unlabelled version is a class of isomorphic trees, and a tree with $n$ vertices gives at most $n$ rooted trees, one for each vertex as the root, fewer when the tree has symmetries. Otter found the exact relation in 1948 [@otter1948].

::: theorem thm:smb-otter (Otter's formula) {lean="none: dissimilarity theorem, long"}
The series $F(x) = \sum_{n \ge 1} f_n x^n$ of the unlabelled [free trees]{.idx} satisfies
$$ F(x) = H(x) - \frac{1}{2} \bigl( H(x)^2 - H(x^2) \bigr) . $$ {#eq:smb-otter}
:::

We state the formula without a proof. Its idea is a count of the vertices and the edges of each tree up to the symmetries of the tree. The first term counts the trees with a marked vertex. An edge cuts the tree into an unordered pair of rooted trees, and $\frac12 (H(x)^2 - H(x^2))$ counts the trees with a marked edge whose two sides are different rooted trees. Otter proved, with the centre of the tree, that for each tree the kinds of vertices outnumber these kinds of edges by exactly 1. The first values are
$$ f_n = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235 \qquad (n = 1, \dots, 11) . $$
For $n = 4$ there are two trees, the path and the star, and $h_4 - \frac12 (h_1 h_3 + h_2 h_2 + h_3 h_1 - h_2) = 4 - \frac12 (2 + 1 + 2 - 1) = 2$.

## Trees in chemistry

An [alkane]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+2}$ is a molecule of $n$ carbon atoms and $2n + 2$ hydrogen atoms, in which the carbon atoms form a tree and each carbon atom has four bonds. The hydrogen atoms fill the bonds that the tree leaves free, so an alkane is a tree with $n$ vertices of degree at most 4. Molecules with the same formula and different trees are isomers. @fig:smb-alkanes shows the three isomers of $\mathrm{C}_5 \mathrm{H}_{12}$.

::: figure fig:smb-alkanes {fig=d2-smb-alkanes width=0.9}
The three alkanes $\mathrm{C}_5 \mathrm{H}_{12}$ as trees of five carbon atoms: the path of pentane, the tree of isopentane with one branch, and the star of neopentane. The carbon atoms are coloured, and the small grey dots are the hydrogen atoms on the free bonds.
:::

Cayley used his trees to count such isomers. The count needs the subtrees of a vertex as a multiset of at most three trees, and the multisets of a fixed size need more than the construction of @thm:smb-multiset. Chapter 10 gets them from the cycle index of the symmetric group, and counts the alkanes there.

::: check chk:smb-trees
1. Continue the recurrence of @thm:smb-rooted-trees to get $h_5 = 9$.
2. Draw the three free trees with 5 vertices, and check $f_5 = 3$ by @eq:smb-otter.
3. How many unlabelled rooted trees with 4 vertices have a root with exactly two children?
:::
