---
title: The proof
---

## A matrix for a polygon class

First we look at the matrix of the proof in the plane. Let $\mathcal{C}$ be a polygon class, and let $M$ be the matrix @eq:alfe-polygon-matrix, so that $2V(x, y) = x^{\mathsf T} M y$. Row $i$ of $Mx$ is the length of the edge with normal $u_i$, as a linear function of $x$. Fix a polygon $K \in \mathcal{C}$ with $0$ in its interior, and let $c = h(K)$. Then all $c_i > 0$. Let $\ell_i = (Mc)_i$ be the length of edge $i$ of $K$, let $p_i = \ell_i / c_i$, let $P$ be the diagonal matrix with the entries $p_i$, and let $A = P^{-1} M$. Then $Ac = c$, and $\langle x, Ay \rangle_p = x^{\mathsf T} M y = 2V(x, y)$.

For the regular pentagon with $c_i = 1$, each edge has the length $2\tan(\pi/5)$, so $A = M / (2\tan(\pi/5))$. The program below builds $M$, and a Jacobi rotation method finds the eigenvalues of $A$:
$$ 1 , \quad 0 , \quad 0 , \quad -1.618034 , \quad -1.618034 . $$
The negative eigenvalue is $-\varphi$, where $\varphi = (1 + \sqrt 5)/2$. Two eigenvalues are $0$, because the translations $t(z)$ lie in the kernel. Exactly one eigenvalue is positive, so by @lem:alfe-hyperbolic the form $V$ of the class has one positive direction.

```go file=examples/G26/alexandrov/alexandrov.go region=polygonform
// PolygonForm returns the m x m matrix M with 2V(x, y) = x^T M y on the
// class of polygons whose outer normals have the angles phi[0] < ... <
// phi[m-1] (counterclockwise, each gap less than pi). Row i is the edge
// length of the facet with normal i, as a linear function of the numbers.
func PolygonForm(phi []float64) [][]float64 {
    m := len(phi)
    M := make([][]float64, m)
    for i := range M {
        M[i] = make([]float64, m)
    }
    for i := 0; i < m; i++ {
        j := (i + 1) % m
        th := phi[j] - phi[i]
        if j == 0 {
            th += 2 * math.Pi
        }
        // The facets i and j are neighbours at the angle th.
        M[i][j] += 1 / math.Sin(th)
        M[j][i] += 1 / math.Sin(th)
        M[i][i] -= math.Cos(th) / math.Sin(th)
        M[j][j] -= math.Cos(th) / math.Sin(th)
    }
    return M
}
```

For the class of the square with $c = (1, 1, 1, 1)$ the same steps give $A = M/2$, where $M$ is the matrix of the cycle, and the eigenvalues $1$, $0$, $0$ and $-1$. @fig:alfe-spectrum shows these spectra. In each one the eigenvalue $1$ is simple, and no eigenvalue lies strictly between $0$ and $1$. The proof below shows why.

::: figure fig:alfe-spectrum {fig=g26-alfe-spectrum width=0.9}
The eigenvalues of the matrix $A$ for three classes: the square class, the class of the regular pentagon and the class of the cube with $C_3 = [-1, 1]^3$. A bar marks a double or triple eigenvalue. The shaded gap from $0$ to $1$ contains no eigenvalue, and $1$ is simple.
:::

## The inequality for a class

::: theorem thm:alfe-polytopes (The inequality for a class of polytopes) {lean="none: Mathlib has no mixed volumes"}
Let $n \ge 2$, let $\mathcal{C}$ be a class in $\mathbb{R}^n$ with the cone $H$, and let $C_3, \dots, C_n \in \mathcal{C}$. For all $x \in \mathbb{R}^m$ and $y \in H$,
$$ V(x, y, C_3, \dots, C_n)^2 \ge V(x, x, C_3, \dots, C_n) \, V(y, y, C_3, \dots, C_n) . $$ {#eq:alfe-polytopes}
In particular @eq:alfe-af holds for all $K, L, C_3, \dots, C_n \in \mathcal{C}$.
:::

The plan of the proof has four steps.

1. Move $C_3$ so that its facet numbers $c$ are positive, and build a matrix $A$ with $Ac = c$ and $\langle x, Ay \rangle_p = nV(x, y, C_3, \dots, C_n)$.
2. The inequality in dimension $n - 1$, applied to the facets, gives $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$, so no eigenvalue lies in $(0, 1)$.
3. The entries of $A$ off the diagonal are $\ge 0$ and positive for neighbours, so by the facet graph and @lem:alfe-perron the eigenvalue $1$ is the largest one, and it is simple.
4. So $A$ has exactly one positive eigenvalue, and @lem:alfe-hyperbolic gives @eq:alfe-polytopes.

::: proof
We use induction on $n$, for all classes at once. Write $C = (C_3, \dots, C_n)$, and let $Q(x, y) = V(x, y, C)$. For $y \in H$ we have $y = h(L)$ with $L \in \mathcal{C}$, and $Q(y, y) > 0$ by @prop:mixv-positive, since all members have interior points.

*The case $n = 2$.* Here $C$ is empty. Let $x \in \mathbb{R}^m$ and $y \in H$. Since $H$ is open, $y + \varepsilon x \in H$ for a small $\varepsilon > 0$, so $y = h(K)$ and $y + \varepsilon x = h(L)$ with $K, L \in \mathcal{C}$. By @eq:alfe-plane, $V(y, y + \varepsilon x)^2 \ge V(y, y) \, V(y + \varepsilon x, y + \varepsilon x)$. By @eq:alfe-gram with $u = y$ and $v = y + \varepsilon x$, the difference of the two sides is $\varepsilon^2 (V(x, y)^2 - V(x, x) V(y, y))$. So this number is $\ge 0$.

*Step 1.* Let $n \ge 3$, and assume the theorem in dimension $n - 1$. By @prop:alfe-multilinear we can move $C_3$ by a vector $z$ without a change of $Q$. So we may assume that $0$ is an interior point of $C_3$. Then $c = h(C_3)$ has all entries $c_i > 0$. For each facet $i$ write $F^i = (L_i h(C_4), \dots, L_i h(C_n))$, the list of the vectors of facet numbers of the $n - 3$ members $\pi_i F_i(C_4), \dots, \pi_i F_i(C_n)$ of $\mathcal{C}_i$ (@lem:alfe-facets, part 3). Define the $m \times m$ matrix $M$ by
$$ (Mx)_i = V_i(L_i x, L_i c, F^i) . $$
By @eq:alfe-facet-formula with $x_n = y$, $y^{\mathsf T} M x = nV(x, c, C_4, \dots, C_n, y) = nQ(x, y)$. So $M$ is symmetric. The number $(Mc)_i$ is the mixed volume of the facets $F_i(C_3), F_i(C_3), F_i(C_4), \dots, F_i(C_n)$ in $u_i^\perp$. These facets have interior points in $u_i^\perp$, so $(Mc)_i > 0$ by @prop:mixv-positive. Let $p_i = (Mc)_i / c_i > 0$, let $P$ be diagonal with the entries $p_i$, and let $A = P^{-1} M$. Then
$$ Ac = c , \qquad \langle x, Ay \rangle_p = x^{\mathsf T} M y = nQ(x, y) . $$ {#eq:alfe-matrix}

*Step 2.* Let $x \in \mathbb{R}^m$. In the class $\mathcal{C}_i$ in $u_i^\perp$ we apply the theorem in dimension $n - 1$ to the vectors $L_i x$ and $L_i c \in H_i$, where $H_i$ is the cone of the class $\mathcal{C}_i$ (@lem:alfe-strong-space), and to the list $F^i$:
$$ (Mx)_i^2 = V_i(L_i x, L_i c, F^i)^2 \ge V_i(L_i x, L_i x, F^i) \, V_i(L_i c, L_i c, F^i) = V_i(L_i x, L_i x, F^i) \, p_i c_i . $$
Divide by $p_i$, add over $i$, and use @eq:alfe-facet-formula with $x_n = c$:
$$ \langle Ax, Ax \rangle_p = \sum_i \frac{(Mx)_i^2}{p_i} \ge \sum_i c_i V_i(L_i x, L_i x, F^i) = nV(x, x, C_4, \dots, C_n, c) = \langle x, Ax \rangle_p . $$
By the remark after @lem:alfe-perron, $A$ is symmetric for $\langle \cdot, \cdot \rangle_p$, so it has real eigenvalues. If $Ax = \lambda x$ with $x \ne 0$, this gives $\lambda^2 \ge \lambda$. So each eigenvalue is $\ge 1$ or $\le 0$.

*Step 3.* Let $i \ne j$. If $j \notin J(i)$, the entry $x_j$ does not occur in $L_i x$, so $M_{ij} = 0$. Let $j \in J(i)$. Then $L_i e_j = e'_j / \sin\theta_{ij}$, where $e'_j$ is the unit vector of $\mathbb{R}^{J(i)}$ for $j$. Apply @eq:alfe-facet-formula in the class $\mathcal{C}_i$ of dimension $n - 1 \ge 2$, with $e'_j$ in the last slot. Only the facet $j$ of $\pi_i F_i$ contributes:
$$ M_{ij} = \frac{V_{ij}(G_3, \dots, G_n)}{(n - 1) \sin\theta_{ij}} , $$
where $V_{ij}$ is the mixed volume in the space of dimension $n - 2$ of the ridge, and $G_k$ is the ridge of $C_k$ for $u_i$ and $u_j$, moved into that space. The ridges have dimension $n - 2$, so $M_{ij} > 0$ by @prop:mixv-positive. For $n = 3$ the number $V_{ij}(G_3)$ is the length of the edge of $C_3$. So the graph of $M$ is the facet graph of $P_0$, which is connected by @cor:fltc-facet-graph. Let $S = P^{-1/2} M P^{-1/2}$. It is symmetric and irreducible, its entries off the diagonal are $\ge 0$, and $P^{1/2} c$ is a positive eigenvector of $S$ for the eigenvalue $1$. By @lem:alfe-perron, $1$ is the largest eigenvalue of $S$, and it is simple.

*Step 4.* The matrices $A$ and $S$ have the same eigenvalues. By Steps 2 and 3, exactly one of them is positive. The form $nQ(x, y) = x^{\mathsf T} M y$ is $(P^{1/2} x)^{\mathsf T} S (P^{1/2} y)$, so by condition 5 of @lem:alfe-hyperbolic and the remark on changes of variables after it, $Q$ has one positive direction. For $y \in H$ we have $Q(y, y) > 0$, and condition 4 gives @eq:alfe-polytopes.
:::

This proof follows the sketch for polytopes of Shenfeld and van Handel [@shenfeldvanhandel2019, Section 5]. Their main proof uses smooth bodies, and Alexandrov's first proof used polytopes. The induction does not give @eq:alfe-polytopes directly. It gives the weaker statement that no eigenvalue of $A$ lies in $(0, 1)$, and Perron's lemma does the rest.

## The class of the cube

Let $\mathcal{C}$ be the class of the cube, with the normals $e_1, -e_1, e_2, -e_2, e_3, -e_3$, and let $n = 3$ and $C_3 = [-1, 1]^3$. Then $c = (1, \dots, 1)$. Two normals are neighbours unless they are opposite, and all angles are $\pi/2$. By Step 3, $M_{ij}$ is the length $2$ of an edge divided by $2$, so $M_{ij} = 1$ for neighbours. The diagonal entries are $0$, since $(L_i e_i)_j = -\cot\theta_{ij} = 0$. So $M$ is the matrix of the graph of the octahedron. Each row has four entries $1$, so $p_i = 4$ and $A = M/4$. The eigenvalues of $M$ are $4$, $0$ three times and $-2$ twice, so those of $A$ are
$$ 1 , \quad 0 , \quad 0 , \quad 0 , \quad -\tfrac12 , \quad -\tfrac12 . $$
Again $1$ is simple, and the three zeros come from the translations. As a check, $c^{\mathsf T} M c = 24 = 3 \operatorname{vol}(C_3)$. The program also builds $M$ for a box $C_3$ of sides $2$, $4$ and $6$, where $M_{ij}$ is half the length of the common edge, and it scales $M$ as in Step 1. It finds the same six eigenvalues of $A$.

```go file=examples/G26/alexandrov/alexandrov.go region=scaled
// ScaledForm returns S = P^(-1/2) M P^(-1/2), where p_i = (Mh)_i / h_i
// for the vector h of the body C_3 (all h_i > 0). Then Ah = h for
// A = P^(-1) M, and S has the same eigenvalues as A.
func ScaledForm(M [][]float64, h []float64) [][]float64 {
    m := len(M)
    p := make([]float64, m)
    for i := 0; i < m; i++ {
        for j := 0; j < m; j++ {
            p[i] += M[i][j] * h[j]
        }
        p[i] /= h[i]
    }
    S := make([][]float64, m)
    for i := range S {
        S[i] = make([]float64, m)
        for j := range S[i] {
            S[i][j] = M[i][j] / math.Sqrt(p[i]*p[j])
        }
    }
    return S
}
```

::: check chk:alfe-proof

1. In the proof for $n = 2$, why do we need $y \in H$ and not only $Q(y, y) > 0$?
2. For the class of the cube with $C_3 = [-1, 1]^3$, compute $(Mx)_1$ for $x$ the first and for $x$ the third unit vector of $\mathbb{R}^6$, with the normals in the order $e_1, -e_1, e_2, -e_2, e_3, -e_3$.
3. Which step of the proof uses that the facet graph is connected, and what goes wrong without it?
:::
