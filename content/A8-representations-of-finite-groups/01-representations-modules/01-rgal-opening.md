---
title: The triangle
---

Put an equilateral triangle in the plane with its center at the origin, the vertex $1$ at $(0, 1)$, and the vertices $2$ and $3$ at the angles $210^\circ$ and $330^\circ$. Let $r$ be the rotation through $120^\circ$, which sends the vertex $1$ to $2$, $2$ to $3$ and $3$ to $1$. Let $s_1$ be the reflection in the vertical axis, which keeps the vertex $1$ and swaps $2$ and $3$. Their matrices in the standard basis are
$$ r = \begin{pmatrix} -\tfrac{1}{2} & -\tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}, \qquad s_1 = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}. $$
The other symmetries are products of these two: $r^2$, $s_2 = s_1 r$ and $s_3 = r s_1$, where $s_i$ keeps the vertex $i$. These six symmetries form the group $S_3$, and @fig:rgal-opening shows all six matrices.

The point is that the product of symmetries matches the product of matrices. To apply $gh$, we apply $h$ and then $g$, and the matrix of a composite of linear maps is the product of their matrices. So $g \mapsto$ (the matrix of $g$) is a homomorphism from $S_3$ to $\mathrm{GL}_2(\mathbb{R})$.

The same group permutes the three vertices. Let $P(g)$ be the $3 \times 3$ matrix with $P(g)e_i = e_{g(i)}$. Then $P(gh)e_i = e_{g(h(i))} = P(g)P(h)e_i$, so $g \mapsto P(g)$ is a second homomorphism, from $S_3$ to $\mathrm{GL}_3(\mathbb{R})$. These are two ways in which one group acts by matrices. The opening question of this book is how many such ways there are.

## Representations

::: definition def:rgal-representation (Representation)
Let $G$ be a group and $k$ a field. A **representation** of $G$ over $k$ is a vector space $V$ over $k$ with a homomorphism $\rho: G \to \mathrm{GL}(V)$ into the group of the invertible linear maps of $V$. The **degree of the representation** is $\dim V$.
:::

::: lean def:rgal-representation
:::

We say that $V$ is a representation when $\rho$ is clear, and we write $gv$ for $\rho(g)v$. A homomorphism gives $\rho(1) = I$ and $\rho(g^{-1}) = \rho(g)^{-1}$ (@exr:rgal-lean-inverse). In this book $G$ is finite and $V$ has finite dimension, unless we say otherwise. A basis $e_1, \dots, e_n$ of $V$ turns each $\rho(g)$ into a matrix, and so gives a homomorphism $G \to \mathrm{GL}_n(k)$, a matrix representation of degree $n$. The triangle gives a representation of $S_3$ of degree $2$, and the vertices give one of degree $3$.

## A change of basis

Another basis gives other matrices for the same linear maps. If $P$ is the matrix that changes the coordinates, then the new matrices are $P\rho(g)P^{-1}$. For the triangle, take the basis $v_1, v_2$ of the plane, where $v_i$ is the vector from the center to the vertex $i$. Then $v_3 = -v_1 - v_2$, and each symmetry permutes $v_1, v_2, v_3$. So
$$ r = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \quad r^2 = \begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}, \quad s_1 = \begin{pmatrix} 1 & -1 \\ 0 & -1 \end{pmatrix}, \quad s_2 = \begin{pmatrix} -1 & 0 \\ -1 & 1 \end{pmatrix}, \quad s_3 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
For example, $r v_1 = v_2$ and $r v_2 = v_3 = -v_1 - v_2$, which are the two columns of $r$. These matrices have integer entries, so they also define a representation of $S_3$ over $\mathbb{Q}$ and over every field. @fig:rgal-matrices shows them beside the permutation matrices $P(g)$.

::: figure fig:rgal-matrices {fig=a8-rgal-matrices width=0.95}
The six elements of $S_3$ twice. The top row shows the $3 \times 3$ permutation matrices of the vertices, with a filled square for each entry $1$. The bottom row shows the $2 \times 2$ matrices in the basis $v_1, v_2$. Under each matrix is its trace: $3, 0, 0, 1, 1, 1$ on top and $2, -1, -1, 0, 0, 0$ below.
:::

The trace does not change with the basis, since $\operatorname{tr}(PAP^{-1}) = \operatorname{tr}(A)$. The figure also gives the traces of the two representations, and they differ by $1$ at each element. @prop:rgal-sign-standard explains this: the representation of degree $3$ is the sum of the plane and a line on which $S_3$ does nothing. In Chapter 3 the function $g \mapsto \operatorname{tr}\rho(g)$ becomes the character of $\rho$, the main tool of the book.

## The question of the book

Two matrix representations that differ by a change of basis describe the same action, and @sec:rgal-intertwiners calls them equivalent. The question of this book is to find all the representations of a finite group up to equivalence, and to learn about the group from them. Chapter 2 reduces the question to the irreducible representations, and Chapter 3 shows that the traces decide everything over $\mathbb{C}$.

## Groups and representations by computer

A finite group of permutations is given by a few generators. To test a representation by computer, we list the group with its multiplication table.

::: algorithm alg:rgal-perm-group (Closure of generators)
Input: permutations $g_1, \dots, g_s$ of $\{0, \dots, n - 1\}$. Output: the list of the elements of the group $G$ that they generate, and its multiplication table.

1. Start the list with the identity.
2. For each element $x$ of the list, in order, and each generator $g_k$, compute $g_k x$. If it is new, append it, and record $x$ as its parent and $k$ as its step.
3. When the end of the list is reached, compute the index of $xy$ for each pair $x, y$.
:::

The list holds $1$ and is closed under $x \mapsto g_k x$, so it holds every product of generators. Each $g_k^{-1}$ is a power of $g_k$, so these products form the whole group $G$. The function `Closure` keeps a map `index` from each permutation to its position:

```go file=examples/A8/fingroup/fingroup.go region=perm-group
e := groups.Identity(len(gens[0]))
G.Elems, G.Parent, G.Via = []groups.Perm{e}, []int{-1}, []int{-1}
index[key(e)] = 0
for i := 0; i < len(G.Elems); i++ {
    for k, g := range gens {
        y := groups.Mul(g, G.Elems[i])
        if _, ok := index[key(y)]; !ok {
            index[key(y)] = len(G.Elems)
            G.Elems = append(G.Elems, y)
            G.Parent, G.Via = append(G.Parent, i), append(G.Via, k)
        }
    }
}
G.Table = make([][]int, len(G.Elems))
for i, x := range G.Elems {
    G.Table[i] = make([]int, len(G.Elems))
    for j, y := range G.Elems {
        G.Table[i][j] = index[key(groups.Mul(x, y))]
    }
}
```

::: algorithm alg:rgal-check-rep (Check a representation)
Input: generators $g_1, \dots, g_s$ of $G$, matrices $A_1, \dots, A_s$ over $\mathbb{F}_p$, or over $\mathbb{Z}$ with $p = 0$. Output: whether there is a representation $\rho$ with $\rho(g_k) = A_k$ for all $k$.

1. Build $G$ by @alg:rgal-perm-group. Set $M(1) = I$, and $M(x) = A_k M(y)$ when $y$ is the parent and $k$ the step of $x$.
2. Check that $M(g_k) = A_k$ for each $k$.
3. Check that $M(xy) = M(x)M(y)$ for all $x, y$, with the table.
:::

If a representation $\rho$ with $\rho(g_k) = A_k$ exists, then $\rho(x) = A_k\rho(y)$, so $\rho = M$ and both checks pass. Conversely, if both checks pass, then $M$ is a homomorphism, and $M(x)M(x^{-1}) = M(1) = I$ shows that each $M(x)$ is invertible. Step 2 matters, since a generator can also be reached by another word. The function `CheckRep` returns the matrices $M(x)$ with the answer:

```go file=examples/A8/fingroup/fingroup.go region=check-rep
M := make([]Mat, len(G.Elems))
M[0] = Identity(n)
for i := 1; i < len(G.Elems); i++ {
    M[i] = MulMod(mats[G.Via[i]], M[G.Parent[i]], p)
}
for k, g := range G.Gens {
    if !Equal(M[G.Index(g)], mats[k], p) {
        return M, false
    }
}
for i := range G.Elems {
    for j := range G.Elems {
        if !Equal(M[G.Table[i][j]], MulMod(M[i], M[j], p), p) {
            return M, false
        }
    }
}
```

The tests of the package build $S_4$ from $(0\ 1)$ and $(0\ 1\ 2\ 3)$ and find $24$ elements, and they build $\mathrm{GL}_2(\mathbb{F}_3)$ from three matrices and find $48$.

::: check chk:rgal-opening
1. Compute $s_1 r$ with the matrices in the standard basis, and check that it keeps the vertex $2$.
2. Find the trace of each $3 \times 3$ matrix $P(g)$, and say what it counts.
3. Is $g \mapsto \det P(g)$ a homomorphism $S_3 \to \mathbb{R}^{\times}$? Which values does it take?
:::
