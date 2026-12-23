---
title: Computing the factors
---

For $SL(n, \mathbb{R})$ we find all factors with rotations in two coordinates. Such a rotation keeps the lengths of columns, so it does not make rounding errors larger.

::: algorithm alg:ncss-factor (Three factorizations)
**Input:** $g \in SL(n, \mathbb{R})$. **Output:** $g = kan$, $g = k_1Dk_2$ with $D$ in $\overline{A^+}$, and $g = kp$ with $p$ positive.

1. Let $r = g$ and $q = 1$. For $j = 1, \dots, n - 1$ and $i = j + 1, \dots, n$ multiply $r$ and $q$ from the left by the rotation of the coordinates $j$ and $i$ that makes $r_{ij} = 0$ and $r_{jj} \ge 0$. At the end $k = q^T$, $a$ is the diagonal of $r$, and $n = a^{-1}r$.
2. Let $h = g$ and $v = 1$. While two columns of $h$ are not orthogonal, multiply $h$ and $v$ from the right by the rotation of these two coordinates that makes them orthogonal.
3. Sort the columns of $h$, and those of $v$ in the same way, so that the lengths of the columns of $h$ decrease. These lengths are the diagonal of $D$. Let $k_1$ be $h$ with columns of length $1$, and let $k_2 = v^T$. If $\det k_2 = -1$, change the sign of the first column of $k_1$ and of the first row of $k_2$.
4. Let $k = k_1k_2$ and $p = k_2^TDk_2$.
:::

Step 1 is correct because $qg = r$ at each time, and zeros that are there stay there. The last entry $r_{nn}$ is positive since $\det g = 1$. In step 2 we have $h = gv$ at each time. One rotation lowers the sum of the squares of the inner products of different columns, by the square of the product that it removes. With a small tolerance a few rounds are enough in the tests.

```go file=examples/G12/decompositions/factor.go region=iwasawa
func Iwasawa(g Matrix) (k Matrix, a []float64, n Matrix) {
    n, q := Mul(g, Identity(len(g))), Identity(len(g)) // always qg = n
    for j := range n {
        for i := j + 1; i < len(n); i++ {
            if s := math.Hypot(n[j][j], n[i][j]); s > 0 {
                cos, sin := n[j][j]/s, n[i][j]/s
                rotate(n[j], n[i], cos, sin)
                rotate(q[j], q[i], cos, sin)
                n[i][j] = 0
            }
        }
        a = append(a, n[j][j])
        for l := range n[j] {
            n[j][l] /= a[j]
        }
    }
    return Transpose(q), a, n
}
```

The function `KAK` in the same file does steps 2 and 3. The tests repeat the numbers of @ex:ncss-three. They also factor $1000$ random matrices of $SL(4, \mathbb{R})$ and multiply the factors again. All entries agree up to $10^{-10}$.

The permutation of @thm:ncss-bruhat is another kind of result. It jumps if an entry changes from $0$ to $10^{-16}$, so rounding is not allowed.

::: algorithm alg:ncss-bruhat (The permutation of a matrix)
**Input:** a matrix $g$ of determinant $1$ with rational entries. **Output:** the permutation $w$ with $g \in BwB$.

1. Compute the ranks $r_{ij}$ of the lower left corners of $g$ by exact elimination.
2. For each column $j$ let $w(j)$ be the row $i$ in which @eq:ncss-corners holds.
:::

This is the function `Permutation` in the file `bruhat.go`. A test checks that $w$ does not change if we multiply $g$ on both sides by upper triangular matrices.

*Restricted roots.* For $H \in \mathfrak{a}$ the matrix of $\operatorname{ad} H$ in an orthonormal basis is symmetric. Its eigenvalues are the numbers $\alpha(H)$ with the multiplicities $m_\alpha$, together with $0$. If all $\alpha(H)$ are different, one $H$ is enough. For $\mathfrak{su}(3, 2)$ and $t = (1, 4)$ the program finds the positive eigenvalues $1, 4, 3, 5$ with multiplicity $2$ and $2, 8$ with multiplicity $1$. These are $t_1$, $t_2$, $t_2 - t_1$, $t_1 + t_2$, $2t_1$ and $2t_2$.

::: check chk:ncss-computing
1. Which eigenvalues does $\operatorname{ad} H$ have in $\mathfrak{su}(3, 2)$ for $t = (1, 2)$? Why does this $H$ not show the roots?
2. The matrices $\begin{pmatrix} 1 & 0 \\ \varepsilon & 1 \end{pmatrix}$ converge to $1$ for $\varepsilon \to 0$. What happens to $w$ and to the factors $k, a, n$?
:::
