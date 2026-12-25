---
title: Maschke's theorem
---

The swap of @sec:msk-opening split because we could divide by $|C_2| = 2$. The same division works for every finite group whose order is invertible in $k$. This is **Maschke's theorem**, the first milestone of the book.

::: theorem thm:msk-maschke (Maschke's theorem)
Let $G$ be a finite group and $k$ a field whose characteristic does not divide $|G|$. Let $V$ be a representation of $G$ over $k$ and $W$ a subrepresentation of $V$. Then $W$ has an invariant complement. So every representation of $G$ over $k$ is completely reducible.
:::

::: proof
Since $\operatorname{char} k$ does not divide $|G|$, the element $|G| = 1 + \dots + 1$ of $k$ is not $0$, and $1/|G|$ exists in $k$. Choose any complement $U_0$ of $W$ as a vector space, and let $\pi$ be the projection onto $W$ along $U_0$. Put
$$ \bar{\pi} = \frac{1}{|G|} \sum_{g \in G} \rho(g)\,\pi\,\rho(g)^{-1} . $$ {#eq:msk-average-projection}
First, the image of $\bar{\pi}$ lies in $W$, since $\pi$ maps into $W$ and each $\rho(g)$ maps $W$ into $W$. Second, let $w \in W$. Then $\rho(g)^{-1}w \in W$, so $\pi\rho(g)^{-1}w = \rho(g)^{-1}w$, and each term of the sum sends $w$ to $w$. So $\bar{\pi}w = \frac{1}{|G|} \cdot |G|w = w$. Thus $\bar{\pi}$ is a projection onto $W$. Third, for $h \in G$,
$$ \rho(h)\,\bar{\pi}\,\rho(h)^{-1} = \frac{1}{|G|} \sum_{g \in G} \rho(hg)\,\pi\,\rho(hg)^{-1} = \bar{\pi} , $$
since $hg$ runs over $G$ when $g$ does. So $\bar{\pi}$ is an intertwining map, and $U = \ker\bar{\pi}$ is a subrepresentation by @prop:rgal-kernel-image. Each $v \in V$ is $\bar{\pi}v + (v - \bar{\pi}v)$, with the first part in $W$ and the second in $U$, and $W \cap U = 0$ since $\bar{\pi}$ is the identity on $W$. So $V = W \oplus U$.

For the last claim, use induction on $\dim V$. If $V = 0$, it is the empty sum. Otherwise let $W$ be a nonzero subrepresentation of the smallest dimension, which is irreducible. Then $V = W \oplus U$ with $\dim U < \dim V$, and $U$ is a direct sum of irreducible subrepresentations by induction.
:::

::: lean thm:msk-maschke
:::

In the language of modules, this is the step that A6, @exr:ssm-maschke1899, gives: averaging a projection makes it $k[G]$-linear. The theorem keeps the promise of A6 that this book proves Maschke's theorem.

::: example ex:msk-s3-line (A complement in $k^3$)
Let $S_3$ permute the coordinates of $k^3$, with $\operatorname{char} k \ne 2, 3$, and let $W$ be the line of $(1, 1, 1)$. Take $\pi(x) = x_1(1, 1, 1)$, the projection onto $W$ along the span of $e_2$ and $e_3$. Since $\rho(g)^{-1}x$ has the first coordinate $x_{g(1)}$, and $\rho(g)$ fixes $(1, 1, 1)$, the conjugate $\rho(g)\pi\rho(g)^{-1}$ sends $x$ to $x_{g(1)}(1, 1, 1)$. As $g$ runs over $S_3$, $g(1)$ takes each value $1, 2, 3$ twice. So
$$ \bar{\pi}(x) = \frac{x_1 + x_2 + x_3}{3}\,(1, 1, 1), $$
and the complement $\ker\bar{\pi}$ is the plane $x_1 + x_2 + x_3 = 0$, the standard representation $V_0$. The same computation for $S_n$ gives the complement $V_0$ of the line of $(1, \dots, 1)$ whenever $\operatorname{char} k$ does not divide $n$.
:::

The subspace $W$ must be invariant. If it is not, the average of a projection onto $W$ is still an intertwining map, but it need not be a projection.

::: pitfall
Let $C_4 = \langle R \rangle$ act on $\mathbb{R}^2$ by the rotation $R$ through $90^\circ$, and let $\pi = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix}$ be the projection onto the $x$-axis along the line of $(1, 1)$. The $x$-axis is not invariant. The four conjugates $R^j\pi R^{-j}$ are projections onto the $x$-axis and the $y$-axis in turn (@fig:msk-average), and their average is $\tfrac{1}{2}(I + R)$. It commutes with $R$, but it turns the plane through $45^\circ$ and shrinks it by $1/\sqrt{2}$, so it is not a projection. Indeed this plane has no invariant line at all over $\mathbb{R}$.
:::

::: figure fig:msk-average {fig=a8-msk-average width=0.95}
The projection $\pi$ onto the $x$-axis along the line of $(1, 1)$, and its conjugates by the rotations $R$, $R^2$, $R^3$ of $C_4$. Each panel shows the image line, the kernel line (dashed) and a vector $v$ with its image. The last panel shows the average $\bar{\pi} = \tfrac{1}{2}(I + R)$, which moves $v$ through $45^\circ$ and is not a projection.
:::

## Computing a complement

::: algorithm alg:msk-complement (Invariant complement by averaging)
Input: the matrices $\rho(g)$ of a representation of $G$ on $k^n$ for all $g \in G$, where $k = \mathbb{Q}$ or $k = \mathbb{F}_p$ with $p \nmid |G|$, and a basis $w_1, \dots, w_m$ of a subrepresentation $W$. Output: a basis of an invariant complement of $W$.

1. Extend $w_1, \dots, w_m$ by standard basis vectors to a basis of $k^n$, and let $B$ be the matrix with these columns.
2. Put $\pi = B D B^{-1}$, where $D$ is diagonal with $m$ ones and then zeros.
3. Put $\bar{\pi} = \frac{1}{|G|}\sum_g \rho(g)\pi\rho(g^{-1})$.
4. Return a basis of the null space of $\bar{\pi}$, found by row reduction.
:::

The matrix $\pi$ is the projection onto $W$ along the added standard vectors, so the proof of @thm:msk-maschke shows that the output spans an invariant complement. The cost is $2|G|$ products of $n \times n$ matrices. The program works with exact fractions, and with $p > 0$ it reduces each entry mod $p$.

```go file=examples/A8/maschke/maschke.go region=complement
cols := [][]int{}
cols = append(cols, W...)
for j := 0; j < n && len(cols) < n; j++ {
    e := make([]int, n)
    e[j] = 1
    try := append(append([][]int{}, cols...), e)
    if Rank(FromInt(fingroup.Mat(try), p), p) == len(try) {
        cols = try
    }
}
B := zeros(n, n) // the columns of B are the new basis
for j, v := range cols {
    for i := range v {
        B[i][j] = norm(big.NewRat(int64(v[i]), 1), p)
    }
}
Binv := inverse(B, p)
D := zeros(n, n) // the projection onto W in the new basis
for i := range W {
    D[i][i].SetInt64(1)
}
pi := Mul(Mul(B, D, p), Binv, p)
bar, err := Conjugate(G, mats, pi, p)
if err != nil {
    return nil, err
}
```

The tests run it on three cases. For $S_4$ on $\mathbb{Q}^4$ with $W$ the line of $(1, 1, 1, 1)$, the output is three independent vectors with coordinate sum $0$, a basis of $V_0$. For the swap it is the line of $(1, -1)$. For the shear over $\mathbb{F}_2$ it returns the error "the characteristic divides $|G|$".

## The semisimple group algebra

::: corollary cor:msk-semisimple (The group algebra is semisimple)
If $\operatorname{char} k$ does not divide $|G|$, then $k[G]$ is a semisimple ring. So every $k[G]$-module is semisimple and projective.
:::

::: proof
The regular representation is $k[G]$ as a module over itself, and it has finite dimension $|G|$. By @thm:msk-maschke it is a direct sum of simple submodules, so $k[G]$ is a semisimple ring (A6, @def:ssm-semisimple-ring). The rest is A6, @thm:ssm-ring-modules.
:::

::: lean cor:msk-semisimple
:::

The condition on the characteristic cannot be dropped, for any group.

::: proposition prop:msk-converse (The converse of Maschke's theorem) {lean="none: the proof needs a submodule of the regular module with no complement in characteristic p, which is long and left to a later pass"}
If $\operatorname{char} k$ divides $|G|$, then $k[G]$ is not semisimple. The element $N = \sum_{g \in G} g$ spans a subrepresentation $kN$ of the regular representation with no invariant complement, and $N^2 = 0$.
:::

::: proof
For $h \in G$, $hN = \sum_g hg = N$, so $kN$ is a left ideal, and every $g \in G$ acts on it as the identity. Also $N^2 = \sum_h hN = |G|N = 0$, since $|G| = 0$ in $k$. Suppose that $k[G] = kN \oplus L$ for a left ideal $L$. Write $1 = cN + l$ with $c \in k$ and $l \in L$. Multiply on the left by $N$: $N = cN^2 + Nl = Nl$. Since $L$ is a left ideal, $Nl \in L$, so $N \in kN \cap L = 0$. But $N \neq 0$, as its coefficients are all $1$. So $kN$ has no complement, and $k[G]$ is not semisimple by A6, @thm:ssm-equivalent.
:::

For $C_2$ over $\mathbb{F}_2$, the regular representation in the basis $1 + g, 1$ has the matrix $A$ of the shear, and $N = 1 + g$ is the vector $e_1$ that spans its invariant line (@fig:msk-converse). This is A6, @prop:ssm-f2-c2.

::: figure fig:msk-converse {fig=a8-msk-converse width=0.85}
The element $N = 1 + g$ of $\mathbb{F}_2[C_2]$ acting by left multiplication on the four elements $0, 1, g, 1 + g$. It sends $1$ and $g$ to $1 + g$, and $1 + g$ to $0$. Its image and its kernel are the same line, so $N^2 = 0$.
:::

::: check chk:msk-maschke
1. Where does the proof of @thm:msk-maschke use that $W$ is invariant?
2. Let $G = C_3$ act on $\mathbb{F}_2^3$ by the cyclic shift. Does the line of $(1, 1, 1)$ have an invariant complement?
3. In $\mathbb{F}_3[S_3]$, what is $N^2$, and which representation of $S_3$ does $kN$ carry?
:::
