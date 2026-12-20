---
title: Modules over a matrix ring
---

Chapter 3 found the module $k^n$ of columns over $M_n(k)$ (@prop:proj-columns), and Chapter 10 showed that each module over $M_n(k)$ is a sum of copies of it. This section shows more: a module over $M_n(R)$ is a module over $R$, written $n$ times.

## Two copies of one space

Let $S = M_2(k)$ and let $N$ be a left $S$-module. The idempotents $E_{11}$ and $E_{22}$ have sum $1$ and product $0$, so $N = E_{11}N \oplus E_{22}N$. Put $V = E_{11}N$. Since $E_{21}E_{11} = E_{22}E_{21}$, the matrix $E_{21}$ maps $V$ into $E_{22}N$, and $E_{12}$ maps back, with $E_{12}E_{21} = E_{11}$ and $E_{21}E_{12} = E_{22}$. So $N = V \oplus E_{21}V$, and with $w = E_{21}v'$ we write each element as a column $(v, v')$ with $v, v' \in V$. Then
$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} v \\ v' \end{bmatrix} = \begin{bmatrix} av + bv' \\ cv + dv' \end{bmatrix} . $$
The space $V$ fixes $N$, and $N$ is two copies of $V$ (@fig:mrt-columns). For $N = S$, the space $V = E_{11}S$ is the set of matrices with second row $0$, a plane.

::: figure fig:mrt-columns {fig=a6-mrt-columns width=0.85}
A module $N$ over $M_2(k)$ is $V \oplus E_{21}V$ with $V = E_{11}N$. The matrix $E_{21}$ carries the first copy of $V$ onto the second, and $E_{12}$ carries it back. For $N = k^2$ the space $V$ is the line $ke_1$.
:::

## The two passages

Let $R$ be a ring, $n \geq 1$ and $S = M_n(R)$. Write $E_{ij}$ for the matrix units and $rE_{ij}$ for the matrix with the entry $r$ in place $(i, j)$ and $0$ elsewhere. For a left $R$-module $M$, the columns $M^n$ form a left $S$-module with $(Am)_i = \sum_j a_{ij}m_j$. For a left $S$-module $N$, the set $E_{11}N$ is a left $R$-module with $r \cdot x = (rE_{11})x$. This is an element of $E_{11}N$, since $E_{11}(rE_{11}) = rE_{11}$.

::: theorem thm:mrt-matrix (Modules over a matrix ring)
Let $R$ be a ring, $n \geq 1$ and $S = M_n(R)$.

1. For each left $R$-module $M$, the map $m \mapsto (m, 0, \dots, 0)$ is an isomorphism of $R$-modules $M \to E_{11}M^n$.
2. For each left $S$-module $N$, the map
$$ \varphi_N \colon (E_{11}N)^n \to N, \qquad (x_1, \dots, x_n) \mapsto E_{11}x_1 + E_{21}x_2 + \dots + E_{n1}x_n , $$
is an isomorphism of $S$-modules.
3. The maps $L \mapsto L^n$ and $U \mapsto \{m : (m, 0, \dots, 0) \in U\}$ are inverse bijections between the submodules of $M$ and the submodules of $M^n$, and they keep inclusions.

A homomorphism $f \colon M \to M'$ gives the map $f^n$, which applies $f$ to each entry, and an $S$-linear $g \colon N \to N'$ maps $E_{11}N$ into $E_{11}N'$. The isomorphisms of 1 and 2 commute with these maps.
:::

::: proof
1. $E_{11}(m_1, \dots, m_n) = (m_1, 0, \dots, 0)$, so $E_{11}M^n$ is the set of the columns $(m, 0, \dots, 0)$, and $(rE_{11})(m, 0, \dots, 0) = (rm, 0, \dots, 0)$.

2. In $S$, $A E_{j1} = \sum_i a_{ij}E_{i1}$ and $E_{i1}(aE_{11}) = aE_{i1}$. So
$$ A\varphi_N(x) = \sum_{i,j} a_{ij}E_{i1}x_j = \sum_i E_{i1} \sum_j (a_{ij}E_{11})x_j = \varphi_N(Ax) , $$
where $Ax$ is the product in the $S$-module $(E_{11}N)^n$. So $\varphi_N$ is $S$-linear. Let $\psi(y) = (E_{11}y, E_{12}y, \dots, E_{1n}y)$, with entries in $E_{11}N$ since $E_{11}E_{1j} = E_{1j}$. Then $\varphi_N\psi(y) = \sum_j E_{j1}E_{1j}y = \sum_j E_{jj}y = y$. Also $\psi\varphi_N(x)_i = E_{1i}\sum_j E_{j1}x_j = E_{11}x_i = x_i$, since $x_i \in E_{11}N$.

3. $L^n$ is a submodule. Let $U$ be a submodule of $M^n$, and let $L$ be the set of $m$ with $(m, 0, \dots, 0) \in U$. It is a submodule, since $(rE_{11})(m, 0, \dots, 0) = (rm, 0, \dots, 0)$. For $u \in U$, the column $E_{1i}u$ is $(u_i, 0, \dots, 0)$, so $u_i \in L$. Conversely $E_{i1}$ moves $(m, 0, \dots, 0)$ to the column with $m$ in place $i$. So $U = L^n$. Both maps keep inclusions.

The map $f^n$ commutes with matrices since $f$ is $R$-linear, and $g$ commutes with each matrix, so it maps $E_{11}N$ into $E_{11}N'$ and $g\varphi_N = \varphi_{N'}g^n$.
:::

So a module $N$ over $M_n(R)$ is determined by the $R$-module $E_{11}N$. By part 3, $M$ is simple exactly when $M^n$ is simple. If $m_1, \dots, m_k$ generate $M$, then the columns $(m_i, 0, \dots, 0)$ generate $M^n$, since $E_{j1}$ moves an entry to place $j$. The function `Glue` of `examples/A6/morita` computes $\varphi_N$ for modules given by matrices (@alg:mrt-columns).

::: example ex:mrt-lattices (Two lattices of submodules)
For $R = k$ and $M = k$, the column module $M^n = k^n$ over $M_n(k)$ has two submodules, as $k$ has, and it is simple, as in @prop:ssm-matrix-simple. For $M = k^2$ and $n = 2$, the module $M^2$ is the set of $2 \times 2$ matrices whose rows lie in $k^2$, with $A$ acting by $X \mapsto AX$. So $M^2 = M_2(k)$, the ring as a left module over itself. Its submodules are $L^2$ for the subspaces $L$ of $k^2$: the matrices whose rows lie in $L$. Over $\mathbb{F}_q$ there are $q + 1$ lines, so $M_2(\mathbb{F}_q)$ has $q + 3$ left ideals. This is @prop:artw-left-ideals again (@fig:mrt-lattices).
:::

::: figure fig:mrt-lattices {fig=a6-mrt-lattices width=0.95}
Matched lattices over $\mathbb{F}_2$. Left: the submodules of $\mathbb{F}_2^2$ over $M_2(\mathbb{F}_2)$ and of $\mathbb{F}_2$ over $\mathbb{F}_2$, two each. Right: the five left ideals of $M_2(\mathbb{F}_2)$ and the five subspaces of $\mathbb{F}_2^2$. A line $L$ goes to the left ideal $L^2$ of the matrices with rows in $L$.
:::

::: algorithm alg:mrt-columns (The two passages for modules given by matrices)
Input: a prime $p$, $n \geq 1$, and a module $N = \mathbb{F}_p^D$ over $M_n(R)$, $R = \mathbb{F}_p\langle t_1, \dots, t_s \rangle$, given by matrices for the $E_{ij}$ and the $t_kI$. Output: the module $E_{11}N$ and the matrix of $\varphi_N$.

1. check that $E_{ij}E_{kl}$ is $E_{il}$ for $j = k$ and $0$ otherwise, that $\sum_i E_{ii} = 1$, and that each $t_kI$ commutes with each $E_{ij}$
2. let $B$ be a matrix whose columns are a basis of the image of $E_{11}$; for each $k$, solve $BT_k = t_kB$ for the action $T_k$ of $t_k$ on $E_{11}N$
3. put the blocks $E_{j1}B$, $j = 1, \dots, n$, side by side to form $\Phi$
4. check that $\Phi$ is invertible and that it carries the action on $(E_{11}N)^n$ to the action on $N$; return $T_1, \dots, T_s$ and $\Phi$
:::

```go file=examples/A6/morita/morita.go region=glue
// Glue returns the matrix of (x_1, ..., x_n) -> E_11 x_1 + E_21 x_2 + ... +
// E_n1 x_n from (E_11 N)^n to N, with x_j written in the basis B of Corner.
// It checks that the matrix is invertible and that it carries the action of
// M_n(R) on the columns to the action on N.
func Glue(m MatModule) (Mat, error) {
    c, b, err := Corner(m)
    if err != nil {
        return nil, err
    }
    d := c.D
    if m.N*d != m.D {
        return nil, fmt.Errorf("morita: dim N = %d is not %d dim E_11 N", m.D, m.N)
    }
    phi := Zero(m.D, m.D)
    for j := range m.N {
        col := Mul(m.P, m.E[j][0], b) // the image of block j
        for r := range m.D {
            copy(phi[r][j*d:j*d+d], col[r])
        }
    }
    if err := IsoCheck(Columns(c, m.N), m, phi); err != nil {
        return nil, err
    }
    return phi, nil
}
```

The equation in step 2 has a solution, since $t_k$ commutes with $E_{11}$ and so maps the image of $E_{11}$ into itself. The tests move $M^n$ by a random change of basis, so that $E_{11}N$ is not spanned by unit vectors, and check $\Phi$ without the check of step 4. They also feed in a wrong $E_{12}$, a $t_k$ that does not commute with $E_{12}$, and a wrong $\Phi$, and see each check fail.

::: check chk:mrt-matrices
1. Which $R$-module gives the column module $R^3$ over $M_3(R)$?
2. How many left ideals has $M_2(\mathbb{F}_3)$?
3. Which module over $M_2(R)$ comes from $R \oplus R$?
:::
