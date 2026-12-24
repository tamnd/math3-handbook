---
title: The Frobenius-Schur indicator
---

## The indicator

Section 4.8 noted that the table misses the power map, the map that sends the class of $g$ to the class of $g^2$ (@sec:ctab-limits). The following number uses the table together with the squaring map.

::: definition def:fsi-indicator (Frobenius-Schur indicator)
Let $\chi$ be a character of $G$. Its **Frobenius-Schur indicator** is
$$ \nu(\chi) = \frac{1}{|G|}\sum_{g \in G}\chi(g^2). $$
:::

::: lean def:fsi-indicator
:::

With the classes $C_1, \dots, C_r$ and $g_t \in C_t$, $\nu(\chi) = \frac{1}{|G|}\sum_t |C_t|\,\chi(g_t^2)$, and $\chi(g_t^2)$ is the entry in the column of the class of $g_t^2$.

::: theorem thm:fsi-indicator (The indicator gives the type) {lean="none: the proof needs the invariant bilinear forms on an irreducible representation and Schur's lemma for them, which is long and left to a later pass"}
Let $\chi$ be an irreducible character of $G$. Then
$$ \nu(\chi) = \begin{cases} 1 & \text{if } \chi \text{ has real type,} \\ 0 & \text{if } \chi \text{ has complex type,} \\ -1 & \text{if } \chi \text{ has quaternionic type.} \end{cases} $$
:::

::: proof
Let $V$ have the character $\chi$, and let $a$ and $b$ be the dimensions of the spaces of invariant symmetric and alternating forms on $V$. A form $B$ is a linear map $\beta : V \otimes V \to \mathbb{C}$ with $\beta(u \otimes v) = B(u, v)$. It is invariant exactly when $\beta$ is an intertwining map to the trivial representation, with $g(u \otimes v) = gu \otimes gv$.

The form $B$ is symmetric exactly when $\beta$ vanishes on the tensors $u \otimes v - v \otimes u$, which span $\mathrm{Alt}$. By A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$, and both parts are subrepresentations, since the swap commutes with $g$. So the invariant symmetric forms correspond to the intertwining maps $\mathrm{Sym} \to \mathbb{C}$. As $\mathrm{Sym} \cong S^2 V$, @prop:chor-hom-dim gives $a = \langle \chi_{S^2 V}, 1 \rangle$. In the same way $b = \langle \chi_{\Lambda^2 V}, 1 \rangle$. By @prop:chor-sym-alt,
$$ a - b = \frac{1}{|G|}\sum_{g \in G}\bigl(\chi_{S^2 V}(g) - \chi_{\Lambda^2 V}(g)\bigr) = \frac{1}{|G|}\sum_{g \in G}\chi(g^2) = \nu(\chi). $$
By @prop:fsi-form-type, the pair $(a, b)$ is $(0, 0)$, $(1, 0)$ or $(0, 1)$. By @prop:fsi-self-dual it is $(0, 0)$ exactly when $\chi$ has complex type. By @thm:fsi-real-realizable it is $(1, 0)$ for real type and $(0, 1)$ for quaternionic type.
:::

@fig:fsi-types puts the three cases side by side. A representation of quaternionic type is a module over $\mathbb{H}$, so its degree is even (@exr:fsi-quaternionic-even). So a real valued irreducible character of odd degree has real type.

::: figure fig:fsi-types {fig=a8-fsi-types width=0.95}
The three types, with examples from $D_4$, $C_3$ and $Q_8$. Real: $\nu = 1$ and a symmetric form. Complex: $\nu = 0$ and no form. Quaternionic: $\nu = -1$, an alternating form and an action of $\mathbb{H}$.
:::

## The algorithm

The algorithm of @sec:ctab-dixon gives the table and the squaring map, and then $\nu$ is a sum.

::: algorithm alg:fsi-indicator (The Frobenius-Schur indicator from a table)
Input: the classes $C_t$ with their sizes, the class of $g_t^2$ for each $t$, and a character $\chi$. Output: $\nu(\chi)$.

1. Put $s = 0$.
2. For each class $C_t$, add $|C_t|$ times the value of $\chi$ on the class of $g_t^2$ to $s$.
3. Return $s / |G|$.
:::

```go file=examples/A8/indicator/indicator.go region=indicator
s := characters.Int(chi[0].M, 0)
for c, size := range cl.Size {
    s = s.Add(chi[cl.Square(c)].Scale(big.NewRat(int64(size), 1)))
}
s = s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
```

The values are exact numbers of $\mathbb{Q}(\zeta_e)$, as in @alg:ctab-dixon. The tests check that $\nu$ is an integer for each group of the book, and that it is $0$ exactly on the rows that are not real.

## Five tables

For $S_3$ the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$ have the sizes $1$, $3$, $2$, and the squares lie in the classes of $1$, $1$ and $(1\ 2\ 3)$. So
$$ \nu(\chi) = \tfrac{1}{6}\bigl(4\chi(1) + 2\chi((1\ 2\ 3))\bigr) , $$
which is $1$ for each of the three irreducible characters. For $D_4$ the squares of $1$, $r^2$, $r$, $s$, $rs$ are $1$, $1$, $r^2$, $1$, $1$. So $\nu(\chi) = \frac{1}{8}(6\chi(1) + 2\chi(r^2))$, and every irreducible character of $D_4$ has $\nu = 1$. For $Q_8$ the squares of $1$, $-1$, $i$, $j$, $k$ are $1$, $1$, $-1$, $-1$, $-1$. So $\nu(\chi) = \frac{1}{8}(2\chi(1) + 6\chi(-1))$. This is $1$ for the four linear characters and $\frac{1}{8}(4 - 12) = -1$ for $\psi$.

For $A_4$ (@sec:ctab-small), $(1\ 2)(3\ 4)$ has the square $1$, and $(1\ 2\ 3)$ has the square $(1\ 3\ 2)$. So $\nu(\chi) = \frac{1}{12}(4\chi(1) + 4\chi((1\ 2\ 3)) + 4\chi((1\ 3\ 2)))$. This gives $1$, $0$, $0$, $1$ for the characters $1$, $\chi_2$, $\chi_3$ and $\psi$, since $1 + \omega + \omega^2 = 0$. For $A_5$ every irreducible character has $\nu = 1$ (@exr:fsi-a5). @fig:fsi-indicator-tables shows the five tables with the column $\nu$.

::: figure fig:fsi-indicator-tables {fig=a8-fsi-indicator-tables width=0.95}
The tables of $S_3$, $D_4$, $Q_8$, $A_4$ and $A_5$, with the squaring map under the classes and $\nu$ on the right. Here $\varphi = (1 + \sqrt 5)/2$ and $\varphi' = 1 - \varphi$.
:::

::: check chk:fsi-indicator
1. Compute $\nu(1)$ for the trivial character of any group.
2. Show that $\nu(\overline{\chi}) = \nu(\chi)$.
3. For $\chi$ irreducible, show that $\sum_g \chi(g^2)$ is $|G|$, $0$ or $-|G|$.
:::
