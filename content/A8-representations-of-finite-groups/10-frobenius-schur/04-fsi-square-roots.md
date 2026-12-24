---
title: Counting square roots
---

## The count of square roots

For $g \in G$ let $r(g)$ be the number of $x \in G$ with $x^2 = g$. Then $r(1) - 1$ is the number of elements of order $2$. Frobenius and Schur found that the indicators give $r$ [@frobeniusschur1906].

::: theorem thm:fsi-square-roots (Counting square roots) {lean="none: the proof rests on the theorem that the Frobenius-Schur indicator gives the type, which is left to a later pass"}
For each $g \in G$,
$$ r(g) = \sum_{\chi \in \operatorname{Irr}(G)} \nu(\chi)\,\chi(g). $$
:::

::: proof
If $x^2 = g$, then $(hxh^{-1})^2 = hgh^{-1}$. So conjugation by $h$ maps the square roots of $g$ one to one onto those of $hgh^{-1}$, and $r$ is a class function. By @thm:chor-basis, $r = \sum_\chi \langle r, \chi \rangle\chi$. Each $x \in G$ is a square root of exactly one $g$, namely $g = x^2$. So
$$ \langle r, \chi \rangle = \frac{1}{|G|}\sum_{g \in G} r(g)\overline{\chi(g)} = \frac{1}{|G|}\sum_{x \in G}\overline{\chi(x^2)} = \overline{\nu(\chi)} . $$
By @thm:fsi-indicator, $\nu(\chi)$ is an integer, so $\overline{\nu(\chi)} = \nu(\chi)$.
:::

At $g = 1$ the theorem gives $r(1) = \sum_\chi \nu(\chi)\chi(1) \le \sum_\chi \chi(1)$, with equality exactly when all the types are real.

For $Q_8$ the indicators are $1, 1, 1, 1, -1$, so $r(1) = 1 + 1 + 1 + 1 - 2 = 2$ and $r(-1) = 1 + 1 + 1 + 1 + 2 = 6$. @fig:fsi-squares shows the squaring map of $Q_8$. For $D_4$ all indicators are $1$, so $r(1) = 1 + 1 + 1 + 1 + 2 = 6$ and $r(r^2) = 4 - 2 = 2$, for the square roots $r$ and $r^3$ of $r^2$.

::: figure fig:fsi-squares {fig=a8-fsi-squares width=0.8}
The squaring map of $Q_8$: six elements have the square $-1$, and $\pm 1$ have the square $1$. So $r(1) = 2$, $r(-1) = 6$, and $r = 0$ at the other elements.
:::

## Checking the count

::: algorithm alg:fsi-count-roots (Square roots against the indicators)
Input: a group $G$ of permutations, its table and the indicators $\nu(\chi)$. Output: a check of @thm:fsi-square-roots at each class.

1. For each class, put $r = 0$. For each $x \in G$, compute $x^2$, and if it is the representative of its class, add $1$ to $r$ of that class.
2. For each class $C_t$, compute $\sum_\chi \nu(\chi)\chi(g_t)$ and compare it with $r(g_t)$.
:::

```go file=examples/A8/indicator/indicator.go region=count-roots
for c := range cl.Rep {
    s := characters.Int(T[0][0].M, 0)
    for n, chi := range T {
        s = s.Add(chi[c].Scale(big.NewRat(nu[n], 1)))
    }
    if !characters.Equal(s, characters.Int(T[0][0].M, r[c])) {
        return fmt.Errorf("class %d: %d square roots, but the sum is %v", c, r[c], s.Reduce())
    }
}
```

For the eleven groups of the book the test finds agreement at every class. For example, $\mathrm{GL}_2(\mathbb{F}_3)$ has $r(1) = 14$, and its rows with $\nu = 0$ are the two rows with the values $\pm i\sqrt 2$ of @sec:ctab-limits.

## Involutions in the symmetric group

Section 8.6 found that $\sum_\lambda f^\lambda$ is $1, 2, 4, 10, 26$ for $n = 1, \dots, 5$, with $f^\lambda$ the number of paths to $\lambda$ in Young's lattice (@sec:symr-lattice). This section uses two facts from Chapter 9. By @cor:ytab-rational, every irreducible character of $S_n$ is the character of a representation over $\mathbb{Q}$. By @cor:ytab-dimension, $\chi^\lambda(1) = f^\lambda$.

::: corollary cor:fsi-symmetric-involutions (Involutions and Young's lattice) {lean="none: the proof rests on the theorem that the Frobenius-Schur indicator gives the type, which is left to a later pass"}
The number of permutations $\sigma \in S_n$ with $\sigma^2 = 1$ is $\sum_\lambda f^\lambda$, with the sum over the partitions $\lambda$ of $n$.
:::

::: proof
A representation over $\mathbb{Q}$ is a representation by real matrices. So each $\chi^\lambda$ has real type, and $\nu(\chi^\lambda) = 1$ by @thm:fsi-indicator. By @thm:fsi-square-roots, @thm:symr-irreducibles and @cor:ytab-dimension, $r(1) = \sum_\lambda \chi^\lambda(1) = \sum_\lambda f^\lambda$.
:::

@exr:fsi-young-real proves the real type without Chapter 9. A permutation with $\sigma^2 = 1$ either fixes $n$ or swaps $n$ with one of the other $n - 1$ points. So the counts $a_n$ satisfy $a_n = a_{n-1} + (n - 1)a_{n-2}$, and they are $1, 2, 4, 10, 26, 76, 232, 764$ for $n = 1, \dots, 8$. @fig:fsi-involutions compares the two sides up to $n = 10$, and the tests check them for $n \le 8$.

::: figure fig:fsi-involutions {fig=a8-fsi-involutions width=0.9}
The permutations of $n$ points with square $1$ (bars) and $\sum_\lambda f^\lambda$ (dots), on a log scale for $n = 1, \dots, 10$. Both are $1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496$.
:::

::: check chk:fsi-square-roots
1. Use @thm:fsi-square-roots to find the number of elements of order $2$ in $S_3$.
2. Find $r(g)$ for each element $g$ of $C_4$, and compare with the indicators of its four characters.
3. Show that $\sum_{g \in G} r(g) = |G|$.
:::
